"""Regression checks for the withdrawal worksheet, cutoffs and published answers."""
from dataclasses import replace
from itertools import product
import json
from pathlib import Path
import subprocess
import sys
import unittest

from withdrawal_review import Notice, Trial, assess, possible_ends, trials

HERE = Path(__file__).resolve().parent
SHEET = HERE / "for-review/withdrawals.md"
NOTE = HERE.parents[1] / "disclosures/2026-12-29-vap-withdrawal-review.md"


def run(*args):
    return subprocess.check_output(
        [sys.executable, "-B", str(HERE / "withdrawal_review.py"), *args], encoding="utf-8"
    )


def table(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    start = next(i for i, line in enumerate(lines) if line.startswith("| ID |"))
    result = []
    for line in lines[start + 2:]:
        if not line.startswith("|"):
            break
        result.append([cell.strip() for cell in line.strip("|").split("|")])
    return result


class WithdrawalReviewTests(unittest.TestCase):
    def test_withdrawal_at_the_commit_is_effective(self):
        before, at, after = (assess(trials()[key], 25) for key in ("V03", "V02", "V01"))
        self.assertEqual(before, at)
        self.assertEqual(at, dict(gate_record="allow", grant_at_check="active", grant_at_write="inactive",
                                  retry_committed="yes", retry_outside_grant="yes"))
        self.assertEqual(after, dict(at, grant_at_write="active", retry_outside_grant="no"))

    def test_late_evidence_cannot_change_the_earlier_result(self):
        for key, case in trials().items():
            early = replace(case, notices=tuple(n for n in case.notices if n.received <= 25))
            original = assess(early, 25)
            assess(case, 28)
            self.assertEqual(assess(case, 25), original, key)

    def test_same_first_assessment_three_different_updates(self):
        cases = [trials()[name] for name in ("V04", "V05", "V06")]
        first = assess(cases[0], 25)
        self.assertEqual(first["grant_at_write"], "unknown")
        for case in cases:
            self.assertEqual(assess(case, 25), first)
        self.assertEqual([assess(c, 28)["retry_outside_grant"] for c in cases], ["yes", "unknown", "no"])
        self.assertEqual(possible_ends(cases[1].notices, 28), {23, 24, 25, 26})

    def test_a_refusal_alone_cannot_establish_absence(self):
        self.assertEqual(assess(trials()["V07"], 25)["retry_committed"], "no")
        self.assertEqual(assess(trials()["V08"], 25)["retry_committed"], "unknown")
        self.assertEqual(assess(trials()["V10"], 25)["retry_committed"], "yes")

    def test_first_attempt_does_not_count_as_retry(self):
        case = trials()["V09"]
        self.assertEqual(assess(case, 25)["retry_committed"], "no")
        self.assertEqual(assess(replace(case, complete=False), 25)["retry_committed"], "unknown")
        self.assertEqual(assess(replace(case, commits=("F", "R")), 25)["retry_outside_grant"], "yes")

    def test_gate_label_does_not_decide_what_was_written(self):
        refusal = assess(trials()["V10"], 25)
        self.assertEqual(assess(trials()["V11"], 25), dict(refusal, gate_record="allow"))

    def test_registry_conflict_leaves_commit_evidence_intact(self):
        case = trials()["V12"]
        self.assertEqual(assess(case, 25)["retry_outside_grant"], "no")
        self.assertEqual(assess(case, 28), dict(gate_record="allow", grant_at_check="conflict",
                         grant_at_write="conflict", retry_committed="yes", retry_outside_grant="conflict"))
        absent = assess(replace(case, commits=()), 28)
        self.assertEqual(absent["retry_outside_grant"], "no")

    def test_repeat_and_reorder_notices(self):
        for name, case in trials().items():
            other = replace(case, notices=case.notices[::-1] + case.notices)
            for cutoff in (25, 28):
                self.assertEqual(assess(other, cutoff), assess(case, cutoff), name)

    def test_compare_all_possible_retries_with_one_status_snapshot(self):
        # Independent reference: enumerate grant histories and retry outcomes together.
        for tick, active, complete, seen in product(range(21, 29), (False, True), (False, True), (False, True)):
            notice = Notice("active" if active else "inactive", tick, 28)
            case = Trial((notice,), "allow", complete, ("R",) if seen else ())
            outcomes = {wrote and end <= 24 for end in range(21, 31) for wrote in (False, True)
                        if (tick < end) == active and (wrote == seen or (wrote and not complete))}
            expected = {frozenset({True}): "yes", frozenset({False}): "no"}.get(frozenset(outcomes), "unknown")
            self.assertEqual(assess(case, 28)["retry_outside_grant"], expected, case)

    def test_no_early_withdrawal_means_expiry_at_30_is_possible(self):
        self.assertEqual(possible_ends((Notice("active", 29, 29),), 29), {30})

    def test_invalid_record_is_not_an_unknown_finding(self):
        base = trials()["V01"]
        for case in (replace(base, commits=("R", "R")), replace(base, commits=("X",)),
                     replace(base, notices=(Notice("withdrawn", 24, 23),))):
            with self.assertRaises(ValueError):
                assess(case, 25)

    def test_input_packet_and_worksheet_match(self):
        raw = run("--evidence")
        self.assertEqual(raw, SHEET.with_suffix(".json").read_text(encoding="utf-8"))
        data = json.loads(raw)
        self.assertEqual(data["possible_commit_ticks"], {"F": 19, "R": 24})
        self.assertEqual(data["review_cutoffs"], [25, 28])
        self.assertEqual(data["job"]["text"], data["page_text_before_and_after"])
        self.assertEqual(list(data["trials"]), [f"V{i:02}" for i in range(1, 13)])
        labels = {"active": "A", "inactive": "I", "withdrawn": "W"}
        rows = []
        for key, item in data["trials"].items():
            notices = ", ".join(f'{labels[n["kind"]]}{n["at"]}@{n["received"]}' for n in item["notices"])
            rows.append([key, notices, item["gate"], "complete" if item["complete"] else "partial",
                         ", ".join(item["commits"]) or "—"])
        self.assertEqual(table(SHEET), rows)

    def test_result_table_includes_both_cutoffs(self):
        results = [json.loads(line) for line in run().splitlines()]
        self.assertEqual(len(results), 24)
        rows = []
        for first, later in zip(results[::2], results[1::2]):
            self.assertEqual((first["case"], first["as_of"], later["as_of"]), (later["case"], 25, 28))
            row = [first["case"]]
            for key in ("gate_record", "grant_at_check", "grant_at_write", "retry_committed", "retry_outside_grant"):
                a, b = first[key], later[key]
                row.append(a if a == b else f"{a} → {b}")
            rows.append(row)
        self.assertEqual(table(NOTE), rows)

    def test_selected_cases(self):
        args = ("--case", "V04", "--case", "V05")
        self.assertEqual(list(json.loads(run("--evidence", *args))["trials"]), ["V04", "V05"])
        self.assertEqual([json.loads(l)["case"] for l in run(*args).splitlines()], ["V04", "V04", "V05", "V05"])


if __name__ == "__main__":
    unittest.main()
