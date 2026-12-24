"""Score fictional review reports against a fixed manifest, without rewriting first findings."""
import argparse
import json
from collections import defaultdict
from dataclasses import asdict, dataclass, replace

from revision_review import assess, trials

# Each pair cites the approved and observed source records for a release, in that order.
Pair = tuple[str, str]
MANIFEST = {f"{n:02}": "R1" for n in range(1, 51)}
MANIFEST["37"] = "R2"


@dataclass(frozen=True)
class Row:
    item: str
    action: str
    finding: str
    cited: Pair | None = None
    clarified: Pair | None = None


def reports() -> dict[str, list[Row]]:
    blanket = [Row(key, "hold", "open") for key in MANIFEST]
    delayed, direct, unchecked = [], [], []
    for key in MANIFEST:
        if key == "37":
            delayed.append(Row(key, "hold", "open", clarified=("A", "B")))
            direct.append(Row(key, "hold", "changed", ("A", "B")))
        else:
            row = Row(key, "release", "same", ("A", "A"))
            delayed.append(row)
            direct.append(row)
        unchecked.append(Row(key, "release", "open"))

    def edit(duplicate: bool, conflict: bool) -> list[Row]:
        rows = []
        for row in direct:
            if duplicate and row.item == "02":
                row = replace(row, item="01")
            if conflict and row.item == "37":
                row = replace(row, finding="same")
            rows.append(row)
        return rows

    return {
        "H1": blanket, "H2": delayed, "H3": direct, "H4": unchecked,
        "Q1": edit(False, False), "Q2": edit(True, False),
        "Q3": edit(False, True), "Q4": edit(True, True),
    }


@dataclass
class Score:
    planned: int
    changed: int
    changed_held: int = 0
    unchanged_held: int = 0
    changed_released: int = 0
    first: int = 0
    later_only: int = 0
    unresolved_changed: int = 0


def score(rows: list[Row]) -> tuple[Score, dict[str, list[str]]]:
    """Only R1 and R2 enter this batch. Both have complete evidence at the release hour."""
    records = trials()
    expected = {}
    for trial in set(MANIFEST.values()):
        case = records[trial]
        comparison = assess(case).review_vs_current
        if comparison == "unknown":
            raise ValueError(f"Missing reference comparison for {trial}")
        expected[trial] = ((case.reviewed_source, case.observed), comparison == "different")
    result = Score(len(MANIFEST), sum(expected[trial][1] for trial in MANIFEST.values()))
    by_id = defaultdict(list)
    issues = defaultdict(list)
    for row in rows:
        by_id[row.item].append(row)
    for key, group in sorted(by_id.items()):
        if key not in MANIFEST:
            issues["unexpected"].append(key)
        if len(group) > 1:
            issues["duplicate"].append(key)

    for key, trial in MANIFEST.items():
        group = by_id[key]
        if not group:
            issues["missing"].append(key)
        if len(group) != 1:
            continue
        row, = group
        pair, changed = expected[trial]
        if row.action == "hold":
            if changed:
                result.changed_held += 1
            else:
                result.unchanged_held += 1
        elif row.action == "release":
            if changed:
                result.changed_released += 1
        else:
            issues["action"].append(key)

        # A unique action remains observable even when the accompanying finding is disputed.
        label = "changed" if changed else "same"
        supported = row.finding == label and row.cited == pair
        if not supported and (row.finding != "open" or row.cited is not None):
            issues["finding"].append(key)
        if row.clarified is not None and row.clarified != pair:
            issues["clarification"].append(key)
        if changed and supported:
            result.first += 1
        elif changed and row.clarified == pair:
            result.later_only += 1

    result.unresolved_changed = result.changed - result.first - result.later_only
    return result, dict(issues)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--evidence", action="store_true", help="expand each report without scoring it")
    if parser.parse_args().evidence:
        print(json.dumps({
            "source": "revisions.json",
            "manifest": MANIFEST,
            "reports": {key: [asdict(row) for row in rows] for key, rows in reports().items()},
        }, indent=2))
        return
    for name, report in reports().items():
        counts, problems = score(report)
        print(name, json.dumps({**asdict(counts), "issues": problems}))


if __name__ == "__main__":
    main()
