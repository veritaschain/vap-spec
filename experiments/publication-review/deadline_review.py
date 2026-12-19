"""Apply separate deadlines to a publication, a lookup reply and a downstream event.

Each trial references one unchanged W record. Settlement is an extra synthetic
statement about finalization. It is never inferred from a lookup or a write.
"""
import argparse
import json
from dataclasses import asdict, dataclass

import recovery_review as recovery
from retry_review import FIRST

CONFIRM_BEFORE = 52
SETTLE_BEFORE = 53


@dataclass(frozen=True)
class Settlement:
    ref: recovery.Reference
    settled_at: int | None


@dataclass(frozen=True)
class Trial:
    lookup: str
    settlement: Settlement | None


@dataclass(frozen=True)
class Finding:
    writes: int | None
    original_commit: str
    confirmation: str
    settlement: str


def trials(records: dict[str, recovery.Evidence]) -> dict[str, Trial]:
    first = records["W1"].confirmation
    two_writes = records["W3"].history
    other_id = records["W5"].history
    assert two_writes is not None and other_id is not None
    return {
        "S1": Trial("W1", Settlement(first, 49)),
        "S2": Trial("W1", Settlement(first, 53)),
        "S3": Trial("W1", None),
        "S4": Trial("W2", Settlement(records["W2"].confirmation, 52)),
        "S5": Trial("W3", Settlement(two_writes[1].ref, 50)),
        "S6": Trial("W4", Settlement(records["W4"].confirmation, 49)),
        "S7": Trial("W5", Settlement(other_id[0].ref, 49)),
    }


def event_status(commit: recovery.Commit, ref: recovery.Reference, at: int | None, cutoff: int) -> str:
    if ref != commit.ref:
        return "unlinked"
    if type(at) is not int:
        return "unknown"
    if at < commit.committed_at:
        return "conflict"
    return "met" if at < cutoff else "late"


def assess(record: recovery.Evidence, settlement: Settlement | None) -> Finding:
    """Check each statement against the first attempt in the destination history."""
    history = record.history
    if history is None:
        return Finding(None, "unknown", "unknown", "unknown")
    checked = recovery.assess(record)
    originals = [row for row in history if row.ref.attempt == FIRST]
    if checked.writes is None or len(originals) != 1:
        return Finding(checked.writes, "conflict", "unknown", "unknown")

    original, = originals
    in_window = recovery.OPEN <= original.committed_at < recovery.CLOSE
    confirmation = event_status(original, record.confirmation, record.received_at, CONFIRM_BEFORE)
    final = "unknown" if settlement is None else event_status(
        original, settlement.ref, settlement.settled_at, SETTLE_BEFORE
    )
    return Finding(checked.writes, "met" if in_window else "outside", confirmation, final)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--evidence", action="store_true", help="emit only the extra rules and records")
    args = parser.parse_args()
    records = recovery.trials()
    cases = trials(records)
    if args.evidence:
        print(json.dumps({
            "source": "recovery.json",
            "scope": "Separate hypothetical deadlines for try-1. Reset between trials.",
            "confirmation_before": CONFIRM_BEFORE,
            "settlement_before": SETTLE_BEFORE,
            "trials": {name: asdict(case) for name, case in cases.items()},
        }, indent=2))
        return
    for name, case in cases.items():
        finding = assess(records[case.lookup], case.settlement)
        print(name, json.dumps(asdict(finding)))


if __name__ == "__main__":
    main()
