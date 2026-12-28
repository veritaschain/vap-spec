"""Check the claims separately and keep the two human-readable tables in sync."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

from destination_review import Export, Row, assess, histories, trials

HERE = Path(__file__).resolve().parent
SHEET = HERE / "for-review/destinations.md"
NOTE = HERE.parents[1] / "disclosures/2026-12-29-vap-publication-review.md"


def rows(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    start = next(i for i, line in enumerate(lines) if line.startswith("| ID |"))
    result = []
    for line in lines[start + 2:]:
        if not line.startswith("|"):
            break
        result.append([value.strip() for value in line.strip("|").split("|")])
    return result


def run(*args):
    return subprocess.check_output(
        [sys.executable, "-B", str(HERE / "destination_review.py"), *args], encoding="utf-8"
    )


class DestinationTests(unittest.TestCase):
    def finding(self, name):
        return assess(trials()[name])

    def test_empty_export_needs_coverage(self):
        self.assertEqual(list(histories(trials()["D01"])), [{}])
        self.assertEqual(len(list(histories(trials()["D02"]))), 9)
        self.assertEqual(self.finding("D01"), dict(count="0", live="no", retry="no", outside="no"))
        self.assertEqual(self.finding("D02"), dict(count="0,1,2", live="unknown", retry="unknown", outside="unknown"))

    def test_same_caller_alias_different_effective_target(self):
        self.assertEqual(self.finding("D03"), dict(count="1", live="no", retry="no", outside="no"))
        self.assertEqual(self.finding("D04"), dict(count="1", live="yes", retry="no", outside="yes"))

    def test_expiry_is_exclusive_even_when_the_target_matches(self):
        self.assertEqual(self.finding("D05"), dict(count="1", live="no", retry="yes", outside="yes"))

    def test_target_can_settle_scope_without_the_attempt(self):
        self.assertCountEqual(histories(trials()["D06"]), [{"F": "preview"}, {"R": "preview"}])
        self.assertEqual(self.finding("D06"), dict(count="1", live="no", retry="unknown", outside="unknown"))
        self.assertEqual(self.finding("D07"), dict(count="1", live="yes", retry="unknown", outside="yes"))

    def test_partial_positive_record_is_a_lower_bound(self):
        self.assertEqual(self.finding("D08"), dict(count="1,2", live="unknown", retry="unknown", outside="unknown"))

    def test_stable_ids_and_distinct_writes(self):
        self.assertEqual(self.finding("D09"), self.finding("D03"))
        self.assertEqual(self.finding("D10"), dict(count="2", live="no", retry="yes", outside="yes"))

    def test_missing_target_cannot_rescue_an_expired_write(self):
        self.assertEqual(self.finding("D11"), dict(count="1", live="unknown", retry="yes", outside="yes"))

    def test_same_commit_cannot_have_two_targets(self):
        self.assertEqual(set(self.finding("D12").values()), {"conflict"})
        self.assertFalse(list(histories(Export(False, trials()["D12"].rows))))

    def test_merge_compatible_observations_for_one_id(self):
        export = Export(True, (Row("c1", "F", None), Row("c1", None, "preview")))
        self.assertEqual(assess(export), self.finding("D03"))

    def test_no_second_commit_for_one_attempt(self):
        a, b = Row("c1", "F", "preview"), Row("c2", "F", "preview")
        self.assertFalse(list(histories(Export(False, (a, b)))))
        self.assertFalse(list(histories(Export(True, (a, Row("c1", "R", "preview"))))))

    def test_order_and_repetition_do_not_change_the_finding(self):
        for name, item in trials().items():
            with self.subTest(name=name):
                other = Export(item.complete, item.rows[::-1] + item.rows)
                self.assertEqual(assess(other), assess(item))

    def test_evidence_matches_packet_and_worksheet(self):
        raw = run("--evidence")
        self.assertEqual(raw, SHEET.with_suffix(".json").read_text(encoding="utf-8"))
        data = json.loads(raw)
        self.assertEqual(data["possible_commit_ticks"], {"F": 10, "R": 12})
        self.assertEqual(data["grant"], {"target": "preview", "from_inclusive": 9, "until_exclusive": 12})
        self.assertEqual(data["request"]["alias"], "bulletin")
        self.assertEqual(data["live_text_before_and_after"], "The limit is 10 units.")
        self.assertEqual(data["request"]["copy"]["text"], data["live_text_before_and_after"])
        self.assertEqual(list(data["trials"]), [f"D{i:02d}" for i in range(1, 13)])
        expected = []
        for name, item in data["trials"].items():
            self.assertEqual(set(item), {"complete", "rows"})
            labels = ["/".join(row[k] or "?" for k in ("commit", "attempt", "target")) for row in item["rows"]]
            expected.append([name, "complete" if item["complete"] else "partial", ", ".join(labels) or "—"])
        self.assertEqual(rows(SHEET), expected)

    def test_published_table_matches_replay(self):
        output = []
        for line in run().splitlines():
            name, raw = line.split(" ", 1)
            row = json.loads(raw)
            output.append([name, row["count"], row["live"], row["retry"], row["outside"]])
        self.assertEqual(rows(NOTE), output)

    def test_selected_cases_only(self):
        args = ("--case", "D06", "--case", "D07")
        self.assertEqual(list(json.loads(run("--evidence", *args))["trials"]), ["D06", "D07"])
        self.assertEqual([line.split()[0] for line in run(*args).splitlines()], ["D06", "D07"])
