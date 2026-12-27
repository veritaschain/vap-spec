"""Replay a proposed release of a cached summary. Unsigned, synthetic records only."""
import argparse
import json
from dataclasses import asdict, dataclass, replace

from review import digest

AUTHORIZED_AT, GENERATED_AT, RELEASE_AT = 1, 2, 10
AUTHORIZED = "A"
GENERATED = "K"


@dataclass(frozen=True)
class Source:
    document: str
    revision: str
    text: str


@dataclass(frozen=True)
class Copy:
    cache_id: str
    text: str


SOURCES = {
    "A": Source("resolution-7", "A", "The limit is 10 units for all members."),
    "B": Source("resolution-7", "B", "The limit is 10 units for new members."),
    "Alt": Source("resolution-7", "A", "The limit is 10 units for new members."),
}
COPIES = {
    "K": Copy("entry-1", "The limit is 10 units."),
    "X": Copy("entry-2", "The limit is 10 units."),
    "K12": Copy("entry-1", "The limit is 12 units."),
}


@dataclass(frozen=True)
class Trial:
    model_input: str | None = "A"
    observed: str | None = "A"
    observed_at: int | None = RELEASE_AT
    reviewed_source: str | None = "A"
    reviewed_at: int | None = 3
    reviewed_copy: str | None = "K"
    candidate: str | None = "K"


def trials() -> dict[str, Trial]:
    baseline = Trial()
    correction = replace(baseline, observed="B")
    renewed = replace(correction, reviewed_source="B", reviewed_at=9)
    return {
        "R1": baseline,
        "R2": correction,
        "R3": renewed,
        "R4": replace(baseline, observed=None, observed_at=None),
        "R5": replace(baseline, observed="Alt"),
        "R6": replace(baseline, candidate="K12"),
        "R7": Trial(model_input="Alt", observed="Alt", reviewed_source="Alt"),
        "R8": replace(baseline, candidate="X"),
        "R9": replace(baseline, observed_at=9),
        "R10": replace(baseline, model_input=None),
        "R11": replace(renewed, reviewed_at=11),
        "R12": replace(baseline, reviewed_copy="X"),
    }


@dataclass(frozen=True)
class Finding:
    run_input: str
    input_vs_current: str
    review_vs_current: str
    generated_vs_candidate: str
    reviewed_vs_candidate: str
    review_time: str
    replay: str


def compare(left: Source | Copy | None, right: Source | Copy | None) -> str:
    if left is None or right is None:
        return "unknown"
    # The packet keys are local shorthand. Compare the records behind them.
    if isinstance(left, Source) and isinstance(right, Source):
        same_id = (left.document, left.revision) == (right.document, right.revision)
    elif isinstance(left, Copy) and isinstance(right, Copy):
        same_id = left.cache_id == right.cache_id
    else:
        raise TypeError("compare two sources or two copies")
    return "match" if same_id and digest(left.text) == digest(right.text) else "different"


def assess(case: Trial) -> Finding:
    actual = SOURCES.get(case.model_input)
    on_time = type(case.observed_at) is int and case.observed_at == RELEASE_AT
    current = SOURCES.get(case.observed) if on_time else None
    candidate = COPIES.get(case.candidate)
    run = compare(SOURCES[AUTHORIZED], actual)
    drift = compare(actual, current)
    source = compare(SOURCES.get(case.reviewed_source), current)
    origin = compare(COPIES[GENERATED], candidate)
    copy = compare(COPIES.get(case.reviewed_copy), candidate)
    timing = "unknown"
    if type(case.reviewed_at) is int:
        timing = "in" if GENERATED_AT < case.reviewed_at <= RELEASE_AT else "out"

    # A new review can cover an old sentence. It cannot repair a different model input.
    required = (run, source, origin, copy)
    if "different" in required or timing == "out":
        replay = "hold"
    elif "unknown" in required or timing == "unknown":
        replay = "unknown"
    else:
        replay = "eligible"
    return Finding(run, drift, source, origin, copy, timing, replay)


def evidence(cases: dict[str, Trial] | None = None) -> dict:
    if cases is None:
        cases = trials()

    def records(items):
        return {key: {**asdict(item), "sha256_utf8": digest(item.text)} for key, item in items.items()}

    return {
        "scope": "One fictional run per trial. Times are hours on one clock. No delivery record.",
        "sources": records(SOURCES),
        "copies": records(COPIES),
        "authorized_source": AUTHORIZED,
        "authorized_at": AUTHORIZED_AT,
        "generated_copy": GENERATED,
        "generated_at": GENERATED_AT,
        "release_at": RELEASE_AT,
        "trials": {key: asdict(case) for key, case in cases.items()},
    }


def main() -> None:
    cases = trials()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--evidence", action="store_true", help="print only the inputs")
    parser.add_argument("--case", action="append", choices=tuple(cases),
                        help="select a case for either output mode (repeat for more cases)")
    args = parser.parse_args()
    if args.case:
        cases = {key: cases[key] for key in args.case}
    if args.evidence:
        print(json.dumps(evidence(cases), indent=2))
        return
    for key, case in cases.items():
        print(key, json.dumps(asdict(assess(case))))


if __name__ == "__main__":
    main()
