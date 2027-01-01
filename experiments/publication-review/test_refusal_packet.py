"""Keep the two passes, the worked tables and the offline review in sync."""
import json
from pathlib import Path
import re
import subprocess
import sys
import unittest

from refusal_review import Case, EXAMPLE, PAGE, PLANNED, Read, assess, trials

HERE = Path(__file__).resolve().parent
SHEET = HERE / "for-review/refusals.md"
NOTE = HERE.parents[1] / "disclosures/2027-01-01-vap-refusal-review.md"


def cli(*args):
    return subprocess.check_output([sys.executable, str(HERE / "refusal_review.py"), *args],
                                   encoding="utf-8")


def rows(path, pattern):
    return [[cell.strip() for cell in line.strip("|").split("|")]
            for line in path.read_text(encoding="utf-8").splitlines()
            if re.match(r"^\| (" + pattern + r") \|", line)]


class RefusalPacketTests(unittest.TestCase):
    def test_first_pass_excludes_supplements_and_findings(self):
        first = json.loads(cli("--first"))
        self.assertEqual(set(first), {"report", "cutoff"})
        self.assertEqual(first["cutoff"], 60)
        self.assertEqual(first["report"], dict(
            job="edit-8", page="/demo/plan", direct="D", queued_retry="R", signer="S",
            reported_gate="G", attempt="D", at=40, reported_policy="v2",
            reported_decision="refuse", reported_reason="text"))
        self.assertEqual(rows(SHEET, "first|reread"),
                         [[label, "", "", "", ""] for label in ("first", "reread")])

    def test_published_evidence_and_worksheet(self):
        raw = cli("--evidence")
        self.assertEqual(raw, SHEET.with_suffix(".json").read_text(encoding="utf-8"))
        data = json.loads(raw)
        cases = data.pop("cases")
        self.assertEqual(data, json.loads(cli("--first")))
        self.assertEqual(list(cases), [f"X{i:02d}" for i in range(1, 13)])

        def observation(read):
            label = "write" if read["written"] else "empty"
            page = "" if read["page"] == PAGE else " " + read["page"]
            return f"{label}@{read['through']}{page}"

        expected = []
        for key, case in cases.items():
            self.assertEqual(set(case), {"installed", "checks", "reads"})
            row = [key, case["installed"] or "—", " + ".join(case["checks"]) or "—"]
            for route in ("D", "R"):
                matches = (observation(r) for r in case["reads"] if r["route"] == route)
                row.append(" + ".join(matches) or "—")
            expected.append(row)
        self.assertEqual(rows(SHEET, r"X\d+"), expected)

    def test_results_and_score_key_match_the_exercise(self):
        results = json.loads(cli())
        self.assertEqual(list(results), ["first", *trials()])
        columns = ("D", "R", "written", "used_v2", "text_reason")
        self.assertEqual(rows(NOTE, r"first|X\d+"),
                         [[key, *(r[c] for c in columns)] for key, r in results.items()])
        self.assertEqual([results[key]["written"] for key in ("first", "X01", "X02", "X03")],
                         ["unknown", "yes", "no", "unknown"])

    def test_score_table_includes_the_nonresponse(self):
        examples = {slot: answers for slot, *answers in EXAMPLE}
        expected = [[slot, *(a or "—" for a in examples.get(slot, [None] * 5))]
                    for slot in PLANNED]
        self.assertEqual(rows(NOTE, "[A-H]"), expected)
        self.assertEqual(json.loads(cli("--scores")), dict(
            initial="3/8", resolved="2/3", held="2/3", first_and_followups="1/8",
            corrected_on_reread="1/3", followups_after_error="2/3",
            missing_first=2, incomplete=3))

    def test_shorter_history_can_still_contradict_an_observed_commit(self):
        for at, expected in ((58, "conflict"), (59, "conflict"), (60, "yes"), (61, "unknown")):
            records = (Read("R", 59, False), Read("R", at, True))
            self.assertEqual(assess(Case(reads=records))["written"], expected)


if __name__ == "__main__":
    unittest.main()
