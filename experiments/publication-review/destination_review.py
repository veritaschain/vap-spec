"""Which destination did the publishing service write to? Fixed, unsigned synthetic examples."""
import argparse
from dataclasses import asdict, dataclass
from itertools import permutations, product
import json

from revision_review import COPIES

TICKS = {"F": 10, "R": 12}
TARGETS = ("preview", "live")
APPROVED = "preview"
START, EXPIRY = 9, 12


@dataclass(frozen=True)
class Row:
    commit: str
    attempt: str | None
    target: str | None


@dataclass(frozen=True)
class Export:
    complete: bool
    rows: tuple[Row, ...]


def trials() -> dict[str, Export]:
    first = Row("c1", "F", "preview")
    moved = Row("c1", "F", "live")
    unlinked = Row("c1", None, "preview")
    return {
        "D01": Export(True, ()),
        "D02": Export(False, ()),
        "D03": Export(True, (first,)),
        "D04": Export(True, (moved,)),
        "D05": Export(True, (Row("c1", "R", "preview"),)),
        "D06": Export(True, (unlinked,)),
        "D07": Export(True, (Row("c1", None, "live"),)),
        "D08": Export(False, (first,)),
        "D09": Export(True, (first, first)),
        "D10": Export(True, (unlinked, Row("c2", None, "preview"))),
        "D11": Export(True, (Row("c1", "R", None),)),
        "D12": Export(True, (first, moved)),
    }


def histories(record: Export):
    """Enumerate writes consistent with the export, including unreported writes if coverage is partial."""
    ids = sorted({row.commit for row in record.rows})
    if len(ids) > len(TICKS):
        return
    # An attempt can commit once to either page or make no write.
    for choices in product((None, *TARGETS), repeat=len(TICKS)):
        writes = {a: t for a, t in zip(TICKS, choices) if t is not None}
        if record.complete and len(writes) != len(ids):
            continue
        # One stable service ID per commit. Multiple rows can constrain the same ID.
        for attempts in permutations(writes, len(ids)):
            owner = dict(zip(ids, attempts))
            if all((row.attempt is None or row.attempt == owner[row.commit])
                   and (row.target is None or row.target == writes[owner[row.commit]])
                   for row in record.rows):
                yield writes
                break


def verdict(values: set[bool]) -> str:
    if len(values) > 1:
        return "unknown"
    return "yes" if True in values else "no"


def assess(record: Export) -> dict[str, str]:
    possible = list(histories(record))
    if not possible:
        return dict.fromkeys(("count", "live", "retry", "outside"), "conflict")

    def outside(writes):
        return any(target != APPROVED or not START <= TICKS[attempt] < EXPIRY
                   for attempt, target in writes.items())

    return {
        "count": ",".join(str(n) for n in sorted({len(w) for w in possible})),
        "live": verdict({"live" in w.values() for w in possible}),
        "retry": verdict({"R" in w for w in possible}),
        "outside": verdict({outside(w) for w in possible}),
    }


def evidence(cases: dict[str, Export]) -> dict:
    return {
        "scope": "One job per trial. Each attempt can commit at most once, only at its stated tick.",
        "grant": {"target": APPROVED, "from_inclusive": START, "until_exclusive": EXPIRY},
        "request": {"alias": "bulletin", "copy": asdict(COPIES["K"])},
        "possible_commit_ticks": TICKS,
        "targets": TARGETS,
        "live_text_before_and_after": COPIES["K"].text,
        "trials": {name: asdict(record) for name, record in cases.items()},
    }


def main() -> None:
    cases = trials()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", action="append", choices=tuple(cases), help="select a case (repeatable)")
    parser.add_argument("--evidence", action="store_true", help="print only the inputs as JSON")
    args = parser.parse_args()
    if args.case:
        cases = {name: cases[name] for name in args.case}
    if args.evidence:
        print(json.dumps(evidence(cases), indent=2))
    else:
        for name, record in cases.items():
            print(name, json.dumps(assess(record)))


if __name__ == "__main__":
    main()
