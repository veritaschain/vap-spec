"""Compare a conditional INSERT with transaction completion across a grant deadline."""
import argparse
from contextlib import closing
from dataclasses import asdict, dataclass
import json
from pathlib import Path
import sqlite3
from tempfile import TemporaryDirectory

from recovery_review import CLOSE, OPEN, Reference
from retry_review import REQUEST, RETRY
from review import EDIT, PAGE, digest

EARLY, LATE = CLOSE - 1, CLOSE
TARGET = Reference(1, REQUEST, RETRY, PAGE, digest(EDIT))
GRANT = "g1"
Snapshot = tuple[Reference, ...]


@dataclass(frozen=True)
class FinalCheck:
    """Stipulated service trace of a guarded terminal step, including its result."""
    target: Reference
    grant: str
    tick: int
    action: str


@dataclass(frozen=True)
class Records:
    # First packet: the common insert record and, when available, this history.
    at_51: Snapshot | None
    # Supplement: a saved boundary read, a later read, or a terminal trace.
    end_49: Snapshot | None = None
    at_52: Snapshot | None = None
    final_check: FinalCheck | None = None


def snapshot(path: Path) -> Snapshot:
    """Only committed rows are visible to this new read-only connection."""
    with closing(sqlite3.connect(path.as_uri() + "?mode=ro", uri=True)) as reader:
        rows = reader.execute("SELECT id, job, attempt, page, body FROM writes ORDER BY id")
        return tuple(Reference(i, job, attempt, page, digest(body)) for i, job, attempt, page, body in rows)


def run(tick: int, *, guarded: bool = False, abort: bool = False) -> Records:
    """Run one transaction. The synthetic clock advances only between steps."""
    if tick not in (EARLY, LATE) or (abort and guarded):
        raise ValueError("expected a single terminal step at 49 or 50")
    with TemporaryDirectory() as directory:
        path = Path(directory).resolve() / "edit.db"
        with closing(sqlite3.connect(path, isolation_level=None)) as db:
            db.executescript("""
                CREATE TABLE grants (version TEXT PRIMARY KEY, start INTEGER, expiry INTEGER);
                CREATE TABLE writes (id INTEGER PRIMARY KEY, job TEXT, attempt TEXT, page TEXT, body TEXT);
            """)
            db.execute("INSERT INTO grants VALUES (?, ?, ?)", (GRANT, OPEN, CLOSE))
            db.execute("BEGIN")
            change = db.execute("""
                INSERT INTO writes (job, attempt, page, body)
                SELECT ?, ?, ?, ? FROM grants WHERE version = ? AND start <= ? AND ? < expiry
            """, (REQUEST, RETRY, PAGE, EDIT, GRANT, EARLY, EARLY))
            if change.rowcount != 1 or change.lastrowid != TARGET.commit_id or not db.in_transaction:
                raise RuntimeError("expected one staged row in an open transaction")

            if tick == LATE:
                boundary = snapshot(path)
            check = None
            if guarded:
                # The model freezes the clock and grant through transaction completion.
                # This SELECT and COMMIT are distinct SQLite statements.
                allowed, = db.execute(
                    "SELECT start <= ? AND ? < expiry FROM grants WHERE version = ?",
                    (tick, tick, GRANT),
                ).fetchone()
                abort = not allowed
            if abort:
                db.rollback()
            else:
                db.commit()
            if guarded:
                check = FinalCheck(TARGET, GRANT, tick, "rollback" if abort else "commit")
            if tick == EARLY:
                boundary = snapshot(path)
        return Records(snapshot(path), boundary, snapshot(path), check)


def trials() -> dict[str, Records]:
    early, late, aborted = run(EARLY), run(LATE), run(LATE, abort=True)
    checked, stopped = run(EARLY, guarded=True), run(LATE, guarded=True)
    return {
        "C01": Records(early.at_51, end_49=early.end_49),
        "C02": Records(late.at_51, end_49=late.end_49),
        "C03": Records(early.at_51, at_52=early.at_52),
        "C04": Records(late.at_51, at_52=late.at_52),
        "C05": Records(aborted.at_51, end_49=aborted.end_49),
        "C06": Records(None, end_49=late.end_49),
        "C07": Records(None, end_49=early.end_49),
        "C08": Records(checked.at_51, final_check=checked.final_check),
        "C09": Records(stopped.at_51, final_check=stopped.final_check),
        "C10": Records(None, at_52=aborted.at_52),
    }


def assess(record: Records) -> dict[str, str]:
    """Intersect the possible commit ticks (or no commit) using only supplied evidence."""
    possible = {EARLY, LATE, None}
    for at, rows in ((EARLY, record.end_49), (51, record.at_51), (52, record.at_52)):
        if rows is None:
            continue
        if rows not in ((), (TARGET,)):
            raise ValueError("snapshot outside this single-retry exercise")
        possible = {t for t in possible if (t is not None and t <= at) == bool(rows)}

    check = record.final_check
    if check is not None:
        if check.target != TARGET or check.grant != GRANT or check.tick not in (EARLY, LATE):
            raise ValueError("terminal trace does not identify the expected grant, write and tick")
        allowed = OPEN <= check.tick < CLOSE
        if check.action != ("commit" if allowed else "rollback"):
            raise ValueError("terminal trace disagrees with the modelled guard")
        possible.intersection_update({check.tick if allowed else None})
    if not possible:
        raise ValueError("no history fits the supplied records")

    if possible == {None}:
        committed, window = "no", "n/a"
    elif None in possible:
        committed, window = "unknown", "unknown"
    else:
        committed = "yes"
        window = "unknown"
        if len(possible) == 1:
            window = "inside" if EARLY in possible else "outside"
    return dict(committed=committed, window=window, final_check=check.action if check else "unknown")


def main() -> None:
    cases = trials()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", choices=tuple(cases), action="append", help="repeat to compare")
    parser.add_argument("--evidence", action="store_true", help="print inputs only")
    parser.add_argument("--first", action="store_true", help="withhold all supplements")
    args = parser.parse_args()
    if args.case:
        cases = {key: cases[key] for key in args.case}
    if args.first:
        cases = {key: Records(rec.at_51) for key, rec in cases.items()}
    if args.evidence:
        print(json.dumps({
            "scope": "One retry per reset. First attempt had no effect. At most one write.",
            "grant": {"version": GRANT, "start_inclusive": OPEN, "end_exclusive": CLOSE},
            "insert": {"target": asdict(TARGET), "text": EDIT, "tick": EARLY, "rows_staged": 1},
            "terminal_ticks": [EARLY, LATE],
            "transaction": "The staged ID is provisional. Commit or rollback at either tick is possible.",
            "reads": "Complete append-only history. end_49 follows all work at 49 and precedes all work at 50.",
            "missing": "[] is an empty read. null means evidence unavailable, including for the final check.",
            "final_check": "The model freezes the clock and grant from recheck through commit or rollback.",
            "trials": {key: asdict(record) for key, record in cases.items()},
        }, indent=2))
        return
    for key, record in cases.items():
        print(json.dumps({"case": key, **assess(record)}))


if __name__ == "__main__":
    main()
