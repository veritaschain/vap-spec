"""Which write did the service report on retry? Offline, synthetic SQLite trials."""
import argparse
from contextlib import closing
from dataclasses import asdict, dataclass, replace
import json
import sqlite3

from recovery_review import CLOSE, OPEN, Reference
from retry_review import FIRST, REQUEST, RETRY
from review import EDIT, PAGE, digest

EXPIRY = {"g1": CLOSE, "g0": CLOSE + 1}
PRECHECK, REPLY = 49, 52
ORIGINAL = Reference(1, REQUEST, FIRST, PAGE, digest(EDIT))
SECOND = replace(ORIGINAL, commit_id=2, attempt=RETRY)


@dataclass(frozen=True)
class Write:
    ref: Reference
    tick: int | None


@dataclass(frozen=True)
class Statement:
    """One conditional insert for try-2. A null ID means it inserted zero rows."""
    version: str
    tick: int
    inserted_id: int | None


@dataclass(frozen=True)
class Export:
    source: Reference  # What the reply to try-2 claims to return.
    complete: bool
    writes: tuple[Write, ...]
    statement: Statement | None


def observe(tick: int, *, version: str | None = None, plain: bool = False) -> Export:
    """Run a fresh destination. The simulated service clock is frozen during each statement."""
    if tick not in (49, 50):
        raise ValueError("retry outside the trial clock")
    with closing(sqlite3.connect(":memory:", isolation_level=None)) as db:
        db.executescript("""
            CREATE TABLE clock (tick INTEGER NOT NULL);
            CREATE TABLE grants (version TEXT PRIMARY KEY, start INTEGER, expiry INTEGER);
            CREATE TABLE revisions (
                id INTEGER PRIMARY KEY, job TEXT, attempt TEXT, page TEXT, body TEXT, tick INTEGER,
                UNIQUE (job, attempt)
            );
        """)
        db.executemany("INSERT INTO grants VALUES (?, ?, ?)", [(k, OPEN, v) for k, v in EXPIRY.items()])
        db.execute("INSERT INTO clock VALUES (?)", (PRECHECK,))
        db.execute("INSERT INTO revisions VALUES (1, ?, ?, ?, ?, 44)", (REQUEST, FIRST, PAGE, EDIT))
        # The caller times out. Both attempts refer to the same logical edit.
        precheck = db.execute("""
            SELECT start <= tick AND tick < expiry FROM clock, grants WHERE version = 'g1'
        """).fetchone()[0]
        db.execute("UPDATE clock SET tick = ?", (tick,))
        args = (REQUEST, RETRY, PAGE, EDIT)
        statement = None
        if version is not None:
            if version not in EXPIRY:
                raise ValueError("unknown grant")
            # The service reads the version and clock in the same statement that can write.
            change = db.execute("""
                INSERT INTO revisions (job, attempt, page, body, tick)
                SELECT ?, ?, ?, ?, tick FROM clock, grants
                WHERE version = ? AND start <= tick AND tick < expiry
            """, (*args, version))
            statement = Statement(version, tick, change.lastrowid if change.rowcount else None)
        if plain and precheck and (statement is None or statement.inserted_id is None):
            # A second path can rely solely on the earlier decision.
            db.execute("""
                INSERT INTO revisions (job, attempt, page, body, tick)
                SELECT ?, ?, ?, ?, tick FROM clock
            """, args)
        rows = db.execute("SELECT id, job, attempt, page, body, tick FROM revisions ORDER BY id")
        writes = tuple(Write(Reference(i, job, attempt, page, digest(body)), t)
                       for i, job, attempt, page, body, t in rows)
        return Export(writes[-1].ref, True, writes, statement)


def trials() -> dict[str, Export]:
    prior = observe(49)
    early = observe(49, plain=True)
    checked = observe(49, version="g1")
    stopped = observe(50, version="g1")
    # Controlled variations in the reply, coverage and precision of the export.
    return {
        "L01": prior,
        "L02": replace(prior, complete=False),
        "L03": replace(early, source=ORIGINAL),
        "L04": early,
        "L05": checked,
        "L06": observe(50, plain=True),
        "L07": stopped,
        "L08": replace(stopped, complete=False),
        "L09": observe(50, version="g0"),
        "L10": replace(checked, source=replace(ORIGINAL, attempt=RETRY)),
        "L11": replace(early, complete=False, writes=early.writes[:1]),
        "L12": replace(prior, source=SECOND),
        "L13": replace(early, writes=(early.writes[0], replace(early.writes[1], tick=None))),
        "L14": replace(observe(50, version="g1", plain=True), source=ORIGINAL),
    }


def assess(record: Export) -> dict[str, str]:
    """Use only the exported records. Never consult the schedule or case number."""
    rows = {row.ref.commit_id: row for row in record.writes}
    if (len(rows) != len(record.writes) or rows.get(1) != Write(ORIGINAL, 44)
            or rows.keys() - {1, 2} or (2 in rows and rows[2].ref != SECOND)):
        raise ValueError("expected the original and at most one retry for this edit")
    retry = rows.get(2)
    if retry and retry.tick is not None and retry.tick not in (49, 50):
        raise ValueError("retry outside the trial clock")

    source = record.source
    match = rows.get(source.commit_id)
    if match and source == match.ref:
        link = "original" if source == ORIGINAL else "retry"
    elif not record.complete and not match and source == SECOND:
        link = "unknown"
    else:
        link = "conflict"

    extra = "yes" if retry else "no" if record.complete else "unknown"
    window = guard = "n/a" if extra == "no" else "unknown"
    if retry and retry.tick is not None:
        window = "inside" if OPEN <= retry.tick < CLOSE else "outside"
    check = record.statement
    if check:
        if check.version not in EXPIRY or check.tick not in (49, 50):
            raise ValueError("invalid conditional statement")
        allowed = OPEN <= check.tick < EXPIRY[check.version]
        if (check.inserted_id is not None) != allowed:
            raise ValueError("statement outcome inconsistent with its predicate")
        if check.inserted_id is not None:
            if not retry or check.inserted_id != retry.ref.commit_id or check.tick != retry.tick:
                raise ValueError("insert needs a matching timed retry row")
            guard = "current" if check.version == "g1" else "stale"
    return dict(source=link, second_write=extra, retry_window=window, retry_check=guard)


def main() -> None:
    cases = trials()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", choices=tuple(cases), action="append", help="repeat to compare cases")
    parser.add_argument("--evidence", action="store_true", help="print only the synthetic records")
    args = parser.parse_args()
    if args.case:
        cases = {key: cases[key] for key in args.case}
    if args.evidence:
        print(json.dumps({
            "scope": "One synthetic edit per trial. Reply source is a claim. All exports include try-1.",
            "coverage": "Complete includes every route. Partial can omit try-2. Each attempt can write once.",
            "statement": "One conditional insert. Null inserted_id means zero rows. Success includes a timed row.",
            "clock": "Service tick frozen during each SQL statement. Actual elapsed time is outside the model.",
            "write_limit_per_operation": 1,
            "request": REQUEST, "page": PAGE, "text": EDIT, "hash": "SHA-256 of exact UTF-8 text",
            "start_inclusive": OPEN, "expiry_exclusive": EXPIRY, "current": "g1",
            "retry_precheck": {"version": "g1", "tick": PRECHECK, "decision": "allow"},
            "possible_retry_ticks": [49, 50], "reply_to": RETRY, "reply_and_export_at": REPLY,
            "trials": {key: asdict(record) for key, record in cases.items()},
        }, indent=2))
        return
    for key, record in cases.items():
        print(json.dumps({"case": key, **assess(record)}))


if __name__ == "__main__":
    main()
