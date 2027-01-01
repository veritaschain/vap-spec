"""Offline review of a synthetic refusal report, two write routes and a fixed cutoff."""
import argparse
from dataclasses import asdict, dataclass
import json

PAGE = "/demo/plan"
CUTOFF = 60
ROUTES = ("D", "R")
REPORT = {
    "job": "edit-8", "page": PAGE, "direct": "D", "queued_retry": "R",
    "signer": "S", "reported_gate": "G", "attempt": "D", "at": 40,
    "reported_policy": "v2", "reported_decision": "refuse", "reported_reason": "text",
}


@dataclass(frozen=True)
class Read:
    route: str
    through: int
    written: bool  # A commit at this tick, or complete absence through it.
    page: str = PAGE


@dataclass(frozen=True)
class Case:
    checks: tuple[str, ...] = ()  # Records of the destination's one local check on D.
    reads: tuple[Read, ...] = ()
    installed: str | None = None  # Inventory alone cannot identify the version used.


def trials() -> dict[str, Case]:
    direct = Read("D", 60, False)
    retry = Read("R", 60, False)
    posted = Read("R", 58, True)
    both = (direct, retry)
    text = ("v2:text",)
    return {
        "X01": Case(text, (direct, posted)),
        "X02": Case(text, both),
        "X03": Case(text, (direct,)),
        "X04": Case((), both, installed="v2"),
        "X05": Case(("v1:text",), both, installed="v2"),
        "X06": Case(("v2:lock",), both),
        "X07": Case(("v2:?",), both),
        "X08": Case(text, (direct, Read("R", 59, False))),
        "X09": Case(text, (direct, Read("R", 60, False, "/demo/preview"))),
        "X10": Case(text, (Read("D", 52, True),)),
        "X11": Case(text, (*both, posted)),
        "X12": Case(("v1:text", "v2:text"), both),
    }


def finding(values: set[bool]) -> str:
    if len(values) == 2:
        return "conflict"
    if not values:
        return "unknown"
    return "yes" if True in values else "no"


def route_findings(reads: tuple[Read, ...]) -> dict[str, str]:
    """An observed write is a witness. Absence needs full coverage up to the cutoff."""
    first_write = {}
    empty_through = dict.fromkeys(ROUTES, -1)
    for read in reads:
        if read.route not in ROUTES or type(read.through) is not int or read.through < 0:
            raise ValueError("invalid route or tick")
        if type(read.written) is not bool:
            raise ValueError("expected a Boolean observation")
        if read.page != PAGE:
            continue
        route, tick = read.route, read.through
        if read.written:
            if tick <= CUTOFF:
                first_write[route] = min(tick, first_write.get(route, tick))
        else:
            empty_through[route] = max(tick, empty_through[route])

    results = {}
    for route, end in empty_through.items():
        if route in first_write:
            results[route] = "conflict" if first_write[route] <= end else "yes"
        else:
            results[route] = "no" if end >= CUTOFF else "unknown"
    return results


def assess(case: Case) -> dict[str, str]:
    versions, reasons = set(), set()
    for check in case.checks:
        version, _, reason = check.partition(":")
        if version not in ("v1", "v2") or reason not in ("text", "lock", "?"):
            raise ValueError("unknown check")
        versions.add(version == "v2")
        if reason != "?":
            reasons.add(reason == "text")

    routes = set(route_findings(case.reads).values())
    if "yes" in routes:
        written = "yes"
    elif "conflict" in routes:
        written = "conflict"
    elif routes == {"no"}:
        written = "no"
    else:
        written = "unknown"
    return dict(written=written, used_v2=finding(versions), text_reason=finding(reasons))


# Invented response slots. Missing answers remain in the planned denominator.
PLANNED = tuple("ABCDEFGH")
EXAMPLE = [
    # slot, first, same evidence again, X01, X02, X03
    ("A", "unknown", "unknown", "yes", "no", "unknown"),
    ("B", "unknown", "unknown", "yes", "no", "no"),
    ("C", "unknown", "unknown", "yes", None, "unknown"),
    ("D", "no", "no", "yes", "no", "unknown"),
    ("E", "yes", "unknown", "yes", "no", "yes"),
    ("F", "conflict", "no", "yes", "no", "unknown"),
    ("G", None, "unknown", "yes", "no", "unknown"),
]


def scores(planned, replies) -> dict[str, str | int]:
    """Score the write question only. Never substitute the second reading for the first."""
    slots = tuple(planned)
    if len(set(slots)) != len(slots):
        raise ValueError("duplicate planned slot")
    answers = {}
    for slot, first, again, x1, x2, x3 in replies:
        row = (first, again, x1, x2, x3)
        if slot not in slots or any(a not in ("yes", "no", "unknown", "conflict", None) for a in row):
            raise ValueError("unknown slot or answer")
        if answers.setdefault(slot, row) != row:
            raise ValueError("different answers for the same slot")
    rows = [answers.get(slot, (None,) * 5) for slot in slots]
    initial = [r for r in rows if r[0] == "unknown"]
    wrong = [r for r in rows if r[0] in ("yes", "no", "conflict")]
    expected = ("yes", "no", "unknown")

    def fraction(n, group):
        return f"{n}/{len(group)}" if group else "n/a"

    return {
        "initial": fraction(len(initial), rows),
        "resolved": fraction(sum(r[2:4] == expected[:2] for r in initial), initial),
        "held": fraction(sum(r[4] == "unknown" for r in initial), initial),
        "first_and_followups": fraction(sum(r[2:] == expected for r in initial), rows),
        "corrected_on_reread": fraction(sum(r[1] == "unknown" for r in wrong), wrong),
        "followups_after_error": fraction(sum(r[2:] == expected for r in wrong), wrong),
        "missing_first": sum(r[0] is None for r in rows),
        "incomplete": sum(None in r for r in rows),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--first", action="store_true", help="initial report only")
    mode.add_argument("--evidence", action="store_true", help="include the twelve alternatives")
    mode.add_argument("--scores", action="store_true", help="score invented answers")
    args = parser.parse_args()
    if args.first or args.evidence:
        output = dict(report=REPORT, cutoff=CUTOFF)
        if args.evidence:
            output["cases"] = {key: asdict(case) for key, case in trials().items()}
    elif args.scores:
        output = scores(PLANNED, EXAMPLE)
    else:
        output = {key: {**route_findings(case.reads), **assess(case)}
                  for key, case in {"first": Case(), **trials()}.items()}
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
