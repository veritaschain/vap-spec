"""Review a fixed synthetic publication job at two evidence cutoffs, offline."""
import argparse
from dataclasses import asdict, dataclass
import json
from typing import Literal

START, ACCEPT, CHECK, WRITE, EXPIRY = 18, 20, 22, 24, 30
FIRST_REVIEW, LATER_REVIEW = 25, 28
ATTEMPTS = {"F": 19, "R": WRITE}
TEXT = "Doors open at noon."


@dataclass(frozen=True)
class Notice:
    kind: Literal["active", "inactive", "withdrawn"]
    at: int  # Snapshot time, or exact effective time for a withdrawal.
    received: int  # When the reviewer obtained it.


@dataclass(frozen=True)
class Trial:
    notices: tuple[Notice, ...]
    gate: Literal["allow", "refuse"]
    complete: bool
    commits: tuple[str, ...]  # Attempt IDs for this job, at most one commit per attempt.


def trials() -> dict[str, Trial]:
    early = Notice("active", CHECK, FIRST_REVIEW)
    withdrawn = Notice("withdrawn", 21, FIRST_REVIEW)
    late = Notice("withdrawn", 23, LATER_REVIEW)
    retry = ("R",)
    return {
        "V01": Trial((Notice("withdrawn", 25, 25),), "allow", True, retry),
        "V02": Trial((Notice("withdrawn", 24, 25),), "allow", True, retry),
        "V03": Trial((Notice("withdrawn", 23, 25),), "allow", True, retry),
        "V04": Trial((early, late), "allow", True, retry),
        "V05": Trial((early, Notice("inactive", 26, 28)), "allow", True, retry),
        "V06": Trial((early, Notice("active", 24, 28)), "allow", True, retry),
        "V07": Trial((withdrawn,), "refuse", True, ()),
        "V08": Trial((withdrawn,), "refuse", False, ()),
        "V09": Trial((withdrawn,), "refuse", True, ("F",)),
        "V10": Trial((withdrawn,), "refuse", True, retry),
        "V11": Trial((withdrawn,), "allow", True, retry),
        "V12": Trial((Notice("active", 24, 25), late), "allow", True, retry),
    }


def possible_ends(notices: tuple[Notice, ...], cutoff: int) -> set[int]:
    """The grant was active at acceptance. Expiry represents no earlier withdrawal."""
    ends = set(range(ACCEPT + 1, EXPIRY + 1))
    for note in notices:
        if note.received > cutoff:
            continue
        if not START <= note.at < EXPIRY or note.at > note.received:
            raise ValueError("invalid event or receipt time")
        if note.kind == "withdrawn":
            ends.intersection_update({note.at})
        elif note.kind == "active":
            ends = {end for end in ends if end > note.at}
        elif note.kind == "inactive":
            ends = {end for end in ends if end <= note.at}
        else:
            raise ValueError("unrecognized notice")
    return ends


def status(ends: set[int], tick: int) -> str:
    if not ends:
        return "conflict"
    if tick < START:
        return "inactive"
    if tick < min(ends):
        return "active"
    if tick >= max(ends):
        return "inactive"
    return "unknown"


def assess(case: Trial, cutoff: int) -> dict[str, str]:
    """Keep the gate claim, the service export and the registry independent."""
    if cutoff not in (FIRST_REVIEW, LATER_REVIEW):
        raise ValueError("review only at the two declared cutoffs")
    if any(a not in ATTEMPTS for a in case.commits) or len(set(case.commits)) != len(case.commits):
        raise ValueError("expected at most one commit per known attempt")
    ends = possible_ends(case.notices, cutoff)
    grant = status(ends, WRITE)
    committed = "yes" if "R" in case.commits else "no" if case.complete else "unknown"

    # A confirmed absence or a grant covering every possible retry rules out
    # an out-of-scope write even if the other question remains unresolved.
    if committed == "no" or grant == "active":
        outside = "no"
    elif grant == "conflict":
        outside = "conflict"
    elif committed == "yes" and grant == "inactive":
        outside = "yes"
    else:
        outside = "unknown"
    return {
        "gate_record": case.gate,
        "grant_at_check": status(ends, CHECK),
        "grant_at_write": grant,
        "retry_committed": committed,
        "retry_outside_grant": outside,
    }


def evidence(cases: dict[str, Trial]) -> dict:
    return {
        "scope": "One fictional job per case. All records in a case refer to its one grant and job.",
        "job": {"operation": "notice-6", "page": "/hours", "text": TEXT},
        "grant": {"id": "g6", "from_inclusive": START, "until_exclusive": EXPIRY,
                  "active_at_acceptance": True, "reinstatement": False},
        "retry_accepted_at": ACCEPT,
        "retry_gate_at": CHECK,
        "possible_commit_ticks": ATTEMPTS,
        "service_export_through": FIRST_REVIEW,
        "page_text_before_and_after": TEXT,
        "review_cutoffs": [FIRST_REVIEW, LATER_REVIEW],
        "trials": {key: asdict(case) for key, case in cases.items()},
    }


def main() -> None:
    cases = trials()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", choices=tuple(cases), action="append", help="select a case (repeatable)")
    parser.add_argument("--evidence", action="store_true", help="print only the inputs as JSON")
    args = parser.parse_args()
    if args.case:
        cases = {key: cases[key] for key in args.case}
    if args.evidence:
        print(json.dumps(evidence(cases), indent=2))
        return
    for key, case in cases.items():
        for cutoff in (FIRST_REVIEW, LATER_REVIEW):
            print(json.dumps({"case": key, "as_of": cutoff, **assess(case, cutoff)}))


if __name__ == "__main__":
    main()
