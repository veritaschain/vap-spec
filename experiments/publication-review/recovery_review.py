"""Which commit does a late confirmation identify?

The clean run commits once, discards the acknowledgment and reads the result
through a read-only SQLite connection. Times are stipulated ticks. The other
records are controlled variations of the export, outside the database.
"""
import argparse
import json
import sqlite3
from contextlib import closing
from dataclasses import asdict, dataclass, replace
from pathlib import Path
from tempfile import TemporaryDirectory

from review import EDIT, PAGE, digest
from retry_review import FIRST, REQUEST, RETRY

OPEN, CLOSE = 40, 50


@dataclass(frozen=True)
class Reference:
    commit_id: int
    request: str
    attempt: str
    page: str
    text_hash: str

    def for_edit(self) -> bool:
        return self.request == REQUEST and self.page == PAGE and self.text_hash == digest(EDIT)


@dataclass(frozen=True)
class Commit:
    ref: Reference
    committed_at: int


@dataclass(frozen=True)
class Evidence:
    confirmation: Reference
    received_at: int
    history: tuple[Commit, ...] | None


@dataclass(frozen=True)
class Finding:
    link: str
    writes: int | None
    outside_window: tuple[int, ...] | None
    received_at_or_after_close: bool


def create_destination(db: sqlite3.Connection) -> None:
    db.execute(f"""CREATE TABLE revisions (
        commit_id INTEGER PRIMARY KEY, request TEXT NOT NULL UNIQUE, attempt TEXT NOT NULL,
        page TEXT NOT NULL, body TEXT NOT NULL,
        tick INTEGER NOT NULL CHECK (tick >= {OPEN} AND tick < {CLOSE})
    )""")


def publish(db: sqlite3.Connection, attempt: str, tick: int) -> None:
    db.execute("INSERT INTO revisions (request, attempt, page, body, tick) VALUES (?, ?, ?, ?, ?)",
               (REQUEST, attempt, PAGE, EDIT, tick))


def lookup(reader: sqlite3.Connection) -> Reference:
    row = reader.execute("SELECT commit_id, request, attempt, page, body FROM revisions WHERE request = ?",
                         (REQUEST,)).fetchone()
    if row is None:
        raise LookupError("No stored revision for this request")
    number, request, attempt, page, body = row
    return Reference(number, request, attempt, page, digest(body))


def observe() -> Evidence:
    with TemporaryDirectory() as directory:
        path = Path(directory).resolve() / "destination.sqlite"
        with closing(sqlite3.connect(path, isolation_level=None)) as writer:
            create_destination(writer)
            publish(writer, FIRST, 48)
            # No acknowledgment reaches the caller. Recovery has only the request ID.
        with closing(sqlite3.connect(path.as_uri() + "?mode=ro", uri=True)) as reader:
            confirmation = lookup(reader)
            rows = reader.execute("SELECT commit_id, request, attempt, page, body, tick FROM revisions")
            history = tuple(Commit(Reference(n, req, attempt, page, digest(body)), tick)
                            for n, req, attempt, page, body, tick in rows)
        return Evidence(confirmation, 52, history)


def trials() -> dict[str, Evidence]:
    base = observe()
    assert base.history is not None
    original, = base.history
    second = Commit(replace(original.ref, commit_id=2, attempt=RETRY), 49)
    return {
        "W1": base,
        "W2": replace(base, history=(replace(original, committed_at=51),)),
        "W3": replace(base, history=(original, second)),
        "W4": replace(base, history=None),
        "W5": replace(base, confirmation=replace(original.ref, commit_id=2)),
    }


def assess(record: Evidence) -> Finding:
    """Compare the confirmation with a complete destination export for this edit."""
    late = record.received_at >= CLOSE
    ref = record.confirmation
    targets_first = ref.for_edit() and ref.attempt == FIRST
    if record.history is None:
        return Finding("unknown" if targets_first else "conflict", None, None, late)

    commits = {}
    for row in record.history:
        key = row.ref
        if key.commit_id in commits or not key.for_edit() or row.committed_at > record.received_at:
            return Finding("conflict", None, None, late)
        commits[key.commit_id] = row

    original = commits.get(ref.commit_id)
    linked = targets_first and original is not None and original.ref == ref
    outside = tuple(sorted(n for n, row in commits.items() if not OPEN <= row.committed_at < CLOSE))
    return Finding("matched" if linked else "conflict", len(commits), outside, late)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--evidence", action="store_true", help="print observations without findings")
    args = parser.parse_args()
    records = trials()
    if args.evidence:
        print(json.dumps({
            "request": REQUEST, "original_attempt": FIRST, "page": PAGE, "text": EDIT,
            "clock": "Exact simulated ticks. History is complete through receipt or null.",
            "rule": "At most one write per request. The window governs the commit tick.",
            "write_window": {"start_inclusive": OPEN, "end_exclusive": CLOSE},
            "trials": {name: asdict(record) for name, record in records.items()},
        }, indent=2))
        return
    for name, record in records.items():
        print(name, json.dumps(asdict(assess(record))))


if __name__ == "__main__":
    main()
