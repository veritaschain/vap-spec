"""Review a timed-out edit. Reassigning an investigation does not reissue the edit."""
import argparse
from contextlib import closing
from dataclasses import asdict, dataclass, replace
import json
import sqlite3

from retry_review import FIRST, REQUEST, RETRY
from review import EDIT, PAGE, digest

CUTOFF = 60


@dataclass(frozen=True)
class Target:
    operation: str
    attempt: str
    page: str
    text_hash: str


OLD = Target(REQUEST, FIRST, PAGE, digest(EDIT))
NEW = replace(OLD, attempt=RETRY)


@dataclass(frozen=True)
class Report:
    target: Target
    state: str


@dataclass(frozen=True)
class Grant:
    target: Target
    start: int
    end: int


@dataclass(frozen=True)
class Packet:
    # Alternative supplements to the same timeout. All service reads are as of CUTOFF.
    reports: tuple[Report, ...] = ()
    grant: Grant | None = None
    worker_note: str | None = None


def run(*actions: str) -> Report:
    """One destination row. A committed transition to written IS the modelled effect."""
    with closing(sqlite3.connect(":memory:", isolation_level=None)) as db:
        db.execute("CREATE TABLE destination (attempt TEXT PRIMARY KEY, state TEXT NOT NULL)")
        db.execute("INSERT INTO destination VALUES (?, 'queued')", (OLD.attempt,))
        for action in actions:
            if action not in ("written", "closed"):
                raise ValueError("unknown transition")
            # Each statement commits separately. Neither terminal state can be overwritten.
            db.execute("UPDATE destination SET state=? WHERE attempt=? AND state='queued'",
                       (action, OLD.attempt))
        state, = db.execute("SELECT state FROM destination WHERE attempt=?", (OLD.attempt,)).fetchone()
        return Report(OLD, state)


def trials() -> dict[str, Packet]:
    written = run("written", "closed")
    closed = run("closed", "written")
    queued = run()
    empty = Report(OLD, "empty")
    fresh = Grant(NEW, 55, 65)
    other = replace(closed, target=replace(OLD, page="/demo/preview"))
    return {
        "H01": Packet((written,)),
        "H02": Packet((closed,)),
        "H03": Packet(worker_note="lease expired"),
        "H04": Packet((empty,), fresh),
        "H05": Packet((queued,), fresh),
        "H06": Packet((closed,), fresh),
        "H07": Packet((other,), fresh),
        "H08": Packet((closed, written), fresh),
        "H09": Packet((closed,), replace(fresh, end=CUTOFF)),
        "H10": Packet((empty,), fresh, "cancellation requested"),
    }


def assess(packet: Packet) -> dict[str, str]:
    """Restrict possible destination states using matching evidence only."""
    possible = {"written", "closed", "queued"}
    for report in packet.reports:
        if report.target != OLD:
            continue
        if report.state == "empty":  # Complete write history through the cutoff.
            possible.discard("written")
        elif report.state in ("written", "closed", "queued"):
            possible.intersection_update({report.state})
        else:
            raise ValueError("unknown destination report")

    grant = packet.grant
    authority = "unknown"
    if grant is not None and grant.target == NEW:
        authority = "current" if grant.start <= CUTOFF < grant.end else "outside"

    if not possible:
        prior, later, action = "conflict", "conflict", "investigate"
    elif possible == {"written"}:
        prior, later, action = "yes", "no", "recover"
    elif possible == {"closed"}:
        prior, later = "no", "no"
        action = "consider" if authority == "current" else "check grant"
    else:
        prior = "unknown" if "written" in possible else "no"
        later = "yes" if possible == {"queued"} else "unknown"
        action = "reconcile"
    return dict(written=prior, can_write_later=later, grant=authority, action=action)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--first", action="store_true", help="only the common first pass")
    parser.add_argument("--evidence", action="store_true", help="records without findings")
    args = parser.parse_args()
    packets = {"first": Packet()}
    if not args.first:
        packets.update(trials())
    if args.evidence:
        print(json.dumps({
            "cutoff": CUTOFF, "first_attempt": asdict(OLD), "replacement": asdict(NEW),
            "text": EDIT, "initial": "timeout, destination unreachable, investigation reassigned",
            "cases": {key: asdict(value) for key, value in packets.items()},
        }, indent=2))
    else:
        print(json.dumps({key: assess(value) for key, value in packets.items()}, indent=2))


if __name__ == "__main__":
    main()
