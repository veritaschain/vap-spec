"""How many writes did one edit produce when the caller retried it?

SQLite commits are real. The timeout, receipt delivery and loss of a history
export are simulated. Each run concerns a single edit in a fresh database.
"""
import argparse
import json
import sqlite3
from contextlib import closing
from dataclasses import asdict, dataclass

from review import EDIT, PAGE, digest

REQUEST = "edit-7"
FIRST, RETRY = "try-1", "try-2"


@dataclass(frozen=True)
class Evidence:
    receipts: tuple[str, ...]  # Arrival order. The same receipt can arrive again.
    history: tuple[str, ...] | None  # All committed revisions in order, if available.
    final_text: str


def observe(commits: tuple[str, ...], deliveries: tuple[str, ...], *, export_history: bool = True) -> Evidence:
    """Deliver receipts for committed attempts after the simulated timeout."""
    with closing(sqlite3.connect(":memory:", isolation_level=None)) as db:
        db.execute("""CREATE TABLE writes (
            revision INTEGER PRIMARY KEY, request TEXT NOT NULL, attempt TEXT NOT NULL,
            page TEXT NOT NULL, body TEXT NOT NULL, UNIQUE (request, attempt)
        )""")
        for attempt in commits:
            db.execute("INSERT INTO writes (request, attempt, page, body) VALUES (?, ?, ?, ?)",
                       (REQUEST, attempt, PAGE, EDIT))
        rows = db.execute(
            "SELECT attempt, body FROM writes WHERE request = ? AND page = ? ORDER BY revision",
            (REQUEST, PAGE),
        ).fetchall()
    history = tuple(attempt for attempt, _ in rows)
    if not rows or not set(deliveries).issubset(history):
        raise ValueError("A simulated receipt needs a committed write")
    return Evidence(deliveries, history if export_history else None, rows[-1][1])


def trials() -> dict[str, Evidence]:
    return {
        "R1": observe((RETRY,), (RETRY, RETRY)),
        "R2": observe((FIRST, RETRY), (RETRY, FIRST)),
        "R3": observe((RETRY, FIRST), (RETRY, FIRST)),
        "R4": observe((RETRY, FIRST), (RETRY, RETRY), export_history=False),
    }


def reconcile(record: Evidence) -> str:
    """Count writes through the final read using only the exported observations."""
    receipts = set(record.receipts)
    if not receipts.issubset({FIRST, RETRY}) or record.final_text != EDIT:
        return "conflict"
    rows = record.history
    if rows is None:
        # A receipt attests to one attempt. Arrival order cannot settle commit order.
        if len(receipts) == 2:
            return "2 committed, last unknown"
        if receipts:
            return "1 or 2 committed, last unknown"
        return "unknown"
    attempts = set(rows)
    if not rows or len(attempts) != len(rows) or not attempts.issubset({FIRST, RETRY}):
        return "conflict"
    if not receipts.issubset(attempts):
        return "conflict"
    return f"{len(rows)} committed, last {rows[-1]}"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--evidence", action="store_true", help="export only the synthetic observations")
    args = parser.parse_args()
    records = trials()
    if args.evidence:
        print(json.dumps({
            "scope": "One edit per trial. Receipts are in arrival order. History is complete in commit order or null.",
            "request": REQUEST, "page": PAGE, "text": EDIT, "sha256_utf8": digest(EDIT),
            "first": FIRST, "retry_after_timeout": RETRY,
            "trials": {key: asdict(record) for key, record in records.items()},
        }, indent=2))
        return
    for key, record in records.items():
        print(f"{key}  {reconcile(record)}")


if __name__ == "__main__":
    main()
