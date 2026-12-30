"""Check the reply exercise, the input-only worksheet and the worked answers."""
from dataclasses import asdict, replace
from itertools import product
import json
from pathlib import Path
import subprocess
import sys
import unittest

from reply_review import ORIGINAL, SECOND, Statement, assess, observe, trials

HERE = Path(__file__).resolve().parent
SHEET = HERE / "for-review/replies.md"
NOTE = HERE.parents[1] / "disclosures/2026-12-29-vap-retry-replies.md"


def run(*args):
    return subprocess.check_output(
        [sys.executable, "-B", str(HERE / "reply_review.py"), *args], encoding="utf-8"
    )


def table(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    start = next(i for i, line in enumerate(lines) if line.startswith("| ID |"))
    rows = []
    for line in lines[start + 2:]:
        if not line.startswith("|"):
            break
        rows.append([cell.strip() for cell in line.strip("|").split("|")])
    return rows


class ReplyReviewTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cases = trials()

    def test_same_reference_three_write_findings(self):
        examples = [self.cases[key] for key in ("L01", "L02", "L03")]
        self.assertEqual({r.source for r in examples}, {ORIGINAL})
        self.assertEqual([assess(r)["second_write"] for r in examples], ["no", "unknown", "yes"])

    def test_precheck_and_write_at_same_tick(self):
        plain, checked = self.cases["L04"], self.cases["L05"]
        self.assertEqual(plain, replace(checked, statement=None))
        self.assertEqual(assess(plain)["retry_check"], "unknown")
        self.assertEqual(assess(checked)["retry_check"], "current")
        self.assertEqual(assess(plain)["retry_window"], "inside")

    def test_expiry_and_stale_version(self):
        plain, stopped, stale = (self.cases[k] for k in ("L06", "L07", "L09"))
        self.assertEqual(plain.writes, stale.writes)
        self.assertEqual(stopped.statement, Statement("g1", 50, None))
        self.assertEqual(stale.statement, Statement("g0", 50, 2))
        self.assertEqual(assess(stale)["retry_check"], "stale")
        self.assertEqual(assess(plain)["retry_check"], "unknown")
        for case in (plain, stale):
            self.assertEqual(assess(case)["retry_window"], "outside")

    def test_zero_rows_on_one_path(self):
        examples = [self.cases[k] for k in ("L07", "L08", "L14")]
        self.assertEqual({r.statement for r in examples}, {Statement("g1", 50, None)})
        self.assertEqual([assess(r)["second_write"] for r in examples], ["no", "unknown", "yes"])
        self.assertEqual(assess(examples[-1])["retry_check"], "unknown")
        self.assertEqual(assess(examples[-1])["retry_window"], "outside")

    def test_fallback_only_after_zero_rows(self):
        for tick, version in product((49, 50), ("g1", "g0")):
            record = observe(tick, version=version, plain=True)
            self.assertEqual(len(record.writes), 2)
            self.assertEqual(record.statement.inserted_id is None, (tick, version) == (50, "g1"))

    def test_mislinked_claim_preserves_separate_evidence(self):
        good = self.cases["L05"]
        expected = dict(assess(good), source="conflict")
        self.assertEqual(assess(self.cases["L10"]), expected)
        for field in ("request", "page", "text_hash", "attempt", "commit_id"):
            bad = replace(SECOND, **{field: 1 if field == "commit_id" else "other"})
            self.assertEqual(assess(replace(good, source=bad)), expected, field)

    def test_a_reply_cannot_fill_a_gap_in_history(self):
        partial, full = self.cases["L11"], self.cases["L12"]
        self.assertEqual(replace(partial, complete=True), full)
        self.assertEqual(assess(partial)["source"], "unknown")
        self.assertEqual(assess(full)["source"], "conflict")
        self.assertEqual(assess(partial)["second_write"], "unknown")

    def test_missing_time_cannot_be_taken_from_precheck_or_reply(self):
        self.assertEqual(assess(self.cases["L13"]), dict(
            source="retry", second_write="yes", retry_window="unknown", retry_check="unknown"))

    def test_visible_second_write_survives_partial_export_and_reordering(self):
        for case in self.cases.values():
            if len(case.writes) == 2:
                partial = replace(case, complete=False, writes=case.writes[::-1])
                self.assertEqual(assess(partial), assess(case))

    def test_invalid_inputs_rejected(self):
        base = self.cases["L05"]
        first, second = base.writes
        for rows in ((second,), (first, first), (first, replace(second, tick=51)),
                     (first, replace(second, ref=replace(SECOND, request="other")))):
            with self.assertRaises(ValueError):
                assess(replace(base, writes=rows))
        for log in (Statement("g1", 50, 2), Statement("g1", 49, 1), Statement("g0", 50, 2),
                    Statement("g1", 49, None), Statement("other", 49, 2)):
            with self.assertRaises(ValueError):
                assess(replace(base, statement=log))

    def test_input_and_bilingual_worksheet_match(self):
        raw = run("--evidence")
        self.assertEqual(raw, SHEET.with_suffix(".json").read_text(encoding="utf-8"))
        data = json.loads(raw)
        self.assertEqual(data["expiry_exclusive"], {"g1": 50, "g0": 51})
        self.assertEqual(data["reply_to"], "try-2")
        self.assertEqual(data["retry_precheck"], {"version": "g1", "tick": 49, "decision": "allow"})

        def label(ref):
            attempt = {"try-1": "A", "try-2": "B"}[ref["attempt"]]
            return f'{ref["commit_id"]}/{attempt}'

        rows = []
        for key, case in data["trials"].items():
            self.assertEqual(set(case), {"source", "complete", "writes", "statement"})
            self.assertEqual(case["writes"][0], {"ref": asdict(ORIGINAL), "tick": 44})
            extra = [f'{label(w["ref"])}@{w["tick"] or "?"}' for w in case["writes"][1:]]
            check = case["statement"]
            trace = f'{check["version"]}@{check["tick"]}→{check["inserted_id"] or 0}' if check else "—"
            rows.append([key, label(case["source"]), "complete" if case["complete"] else "partial",
                         ", ".join(extra) or "—", trace])
        self.assertEqual(len(rows), 14)
        self.assertEqual(table(SHEET), rows)

    def test_published_answers_and_case_selection(self):
        columns = ["case", "source", "second_write", "retry_window", "retry_check"]
        results = [json.loads(line) for line in run().splitlines()]
        self.assertEqual(table(NOTE), [[r[k] for k in columns] for r in results])
        selected = run("--case", "L07", "--case", "L14")
        self.assertEqual([json.loads(line) for line in selected.splitlines()], [results[6], results[13]])


if __name__ == "__main__":
    unittest.main()
