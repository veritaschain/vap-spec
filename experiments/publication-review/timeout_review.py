"""Can a reviewer place a publication commit before or after a caller timeout?

The SQLite writes and reads are real. The timeout is a simulated event between
two observations. Each run resets the same page in a temporary local database.
"""
import argparse
import json
import sqlite3
from contextlib import closing
from dataclasses import asdict, dataclass
from pathlib import Path
from tempfile import TemporaryDirectory

from review import EDIT, ORIGINAL, PAGE, Reference, digest

FIRST = Reference("request-1", PAGE, digest(EDIT))
RETRY = Reference("request-2", PAGE, digest(EDIT))

# Each tuple orders the actual operations. Only the observations go to the reviewer.
SCHEDULES = {
    "T1": ("commit", "before", "timeout", "after"),
    "T2": ("before", "commit", "timeout", "after"),
    "T3": ("before", "timeout", "commit", "after"),
    "T4": ("before", "timeout", "after", "commit"),
    "T5": ("before", "timeout", "after", "rollback and retry"),
}


@dataclass(frozen=True)
class Revision:
    number: int
    ref: Reference


Snapshot = tuple[Revision, ...]


@dataclass(frozen=True)
class Observations:
    caller: str
    before: Snapshot | None
    after: Snapshot | None
    final: Snapshot | None
    final_text: str


def read_history(path: Path) -> Snapshot:
    # A fresh reader cannot inherit a snapshot from an earlier observation.
    with closing(sqlite3.connect(path.as_uri() + "?mode=ro", uri=True)) as reader:
        rows = reader.execute("SELECT revision, attempt, page, body FROM writes ORDER BY revision")
        return tuple(
            Revision(n, Reference(attempt, page, digest(body))) for n, attempt, page, body in rows
        )


def run(case: str) -> Observations:
    schedule = SCHEDULES[case]
    with TemporaryDirectory() as directory:
        path = Path(directory).resolve() / "page.sqlite"
        observations = {}
        with closing(sqlite3.connect(path, isolation_level=None)) as writer:
            writer.execute("""CREATE TABLE writes (
                revision INTEGER PRIMARY KEY, attempt TEXT UNIQUE NOT NULL,
                page TEXT NOT NULL, body TEXT NOT NULL
            )""")
            insert = "INSERT INTO writes (attempt, page, body) VALUES (?, ?, ?)"
            writer.execute("BEGIN")
            writer.execute(insert, (FIRST.attempt, PAGE, EDIT))
            for step in schedule:
                if step == "commit":
                    writer.commit()
                elif step == "rollback and retry":
                    writer.rollback()
                    writer.execute(insert, (RETRY.attempt, PAGE, EDIT))  # Autocommit.
                elif step == "timeout":
                    observations["caller"] = "timeout"
                elif step in ("before", "after"):
                    observations[step] = read_history(path)
                else:
                    raise ValueError(step)
            if writer.in_transaction:
                raise RuntimeError("Unfinished trial transaction")

        # Reopen after closing the writer. The newest revision supplies the stored text.
        with closing(sqlite3.connect(path.as_uri() + "?mode=ro", uri=True)) as reader:
            text, = reader.execute("SELECT body FROM writes ORDER BY revision DESC LIMIT 1").fetchone()
        return Observations(**observations, final=read_history(path), final_text=text)


def timing(obs: Observations) -> str:
    """Classify the first attempt using complete, append-only snapshots when available."""
    if obs.caller != "timeout":
        return "unknown"
    previous = ()
    for rows in (obs.before, obs.after, obs.final):
        if rows is None:
            continue
        if rows[:len(previous)] != previous:
            return "conflict"
        seen = set()
        for number, row in enumerate(rows, 1):
            if row.number != number or row.ref not in (FIRST, RETRY) or row.ref in seen:
                return "conflict"
            seen.add(row.ref)
        previous = rows

    if obs.final is not None:
        last_hash = obs.final[-1].ref.text_hash if obs.final else digest(ORIGINAL)
        if digest(obs.final_text) != last_hash:
            return "conflict"

    def includes_first(rows: Snapshot) -> bool:
        return any(row.ref == FIRST for row in rows)

    if obs.before and any(row.ref == RETRY for row in obs.before):
        return "conflict"
    if obs.before is not None and includes_first(obs.before):
        return "before"
    if obs.final is not None:
        if not includes_first(obs.final):
            return "absent through final read"
        if obs.after is not None and not includes_first(obs.after):
            return "after"
    return "unknown"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--evidence", action="store_true", help="print only the observations and scope as JSON")
    args = parser.parse_args()
    trials = {key: run(key) for key in SCHEDULES}
    if args.evidence:
        print(json.dumps({
            "scope": "Local simulation. Each available snapshot covers all committed writes since reset.",
            "order": ["before", "caller", "after", "final"],
            "prior_text": ORIGINAL, "hash": "SHA-256 of exact UTF-8 text",
            "first": asdict(FIRST), "retry": asdict(RETRY),
            "trials": {key: asdict(obs) for key, obs in trials.items()},
        }, indent=2))
        return
    for key, obs in trials.items():
        print(f"{key}  {obs.caller}  {timing(obs):26} {obs.final_text}")


if __name__ == "__main__":
    main()
