"""Controls for synthetic records only. Run with unittest discovery."""

import copy
import unittest

from review import load_cases, order, payment, recovery, review


class ReviewTests(unittest.TestCase):
    def setUp(self):
        self.data = load_cases()
        self.results = review(self.data)
        self.p = self.data["payments"]
        self.r = self.data["recovery"]

    def test_all_payment_outcomes(self):
        expected = {
            "P1": ("unknown", False), "P2": ("unknown", True),
            "P3": (">=1", False), "P4": ("1", False),
            "P5": ("2", True), "P6": ("1", False),
            "P7": ("conflict", True), "P8": ("0", False),
        }
        self.assertEqual(expected, {
            k: (v["postings"], v["booking_confirmed"])
            for k, v in self.results["payments"].items()
        })

    def test_missing_coverage_only_allows_lower_bound(self):
        for case, expected in (("P4", ">=1"), ("P5", ">=2"), ("P8", "unknown")):
            row = dict(self.p["cases"][case], complete=None)
            self.assertEqual(payment(self.p["request"], row)["postings"], expected)

    def test_payment_scope_and_identifier(self):
        for i, value in ((0, ""), (2, "V2"), (3, "EUR"), (4, 12499)):
            row = copy.deepcopy(self.p["cases"]["P6"])
            row["posted"][0][i] = value
            self.assertEqual(payment(self.p["request"], row)["postings"], "conflict")

    def test_booking_must_reference_both_ids(self):
        row = dict(self.p["cases"]["P2"], confirmation=["B7", "pay-99"])
        self.assertFalse(payment(self.p["request"], row)["booking_confirmed"])

    def test_receipt_order_and_repeated_delivery(self):
        for name in ("P4", "P5", "P7"):
            row = self.p["cases"][name]
            row["posted"] = row["posted"][::-1] * 3
            self.assertEqual(payment(self.p["request"], row), self.results["payments"][name])

    def test_all_order_outcomes(self):
        expected = {
            "A1": ("same", "allow", "written", False),
            "A2": ("changed", "block", "absent", False),
            "A3": ("same", "block", "absent", False),
            "A4": ("changed", "allow", "written", False),
            "A5": ("changed", "block", "unknown", False),
            "A6": ("changed", "block", "written", True),
            "A7": ("changed", "unknown", "absent", False),
            "A8": ("unknown", "block", "absent", False),
        }
        self.assertEqual(expected, {
            k: (v["revision"], v["decision"], v["ledger"], v["write_observed_despite_block"])
            for k, v in self.results["orders"].items()
        })

    def test_decision_denominators_and_missing_evidence(self):
        rows = self.results["decision_counts"]
        self.assertEqual(rows["changed"], {
            "cases": 5, "decisions": 4, "blocks": 3, "ledger_unknown": 1,
            "writes_observed_despite_block": 1,
        })
        self.assertEqual((rows["same"]["blocks"], rows["same"]["decisions"]), (1, 2))
        self.assertEqual(rows["unknown"]["cases"], 1)

    def test_lost_approval_removes_both_denominators(self):
        self.data["orders"]["approved_revision"] = None
        rows = review(self.data)["decision_counts"]
        self.assertEqual((rows["same"]["cases"], rows["changed"]["cases"]), (0, 0))
        self.assertEqual(rows["unknown"]["cases"], 8)

    def test_bad_decision_or_ledger_label(self):
        for key in ("decision", "ledger"):
            with self.assertRaises(ValueError):
                order(3, dict(self.data["orders"]["cases"]["A1"], **{key: "typo"}))

    def test_all_recovery_outcomes(self):
        expected = {
            "R1": (True, "build-7", "none observed"),
            "R2": (True, "build-7", "unknown"),
            "R3": (True, "build-7", "observed"),
            "R4": (False, "unknown", "none observed"),
            "R5": (True, "unknown", "unknown"),
            "R6": (False, "unknown", "observed"),
        }
        self.assertEqual(expected, {
            k: (v["completion_observed"], v["build"], v["outbound"])
            for k, v in self.results["recovery"].items()
        })

    def test_coverage_union_and_gaps_at_either_edge(self):
        for coverage, outcome in (
            ([[4, 12], [-2, 6], [1, 2]], "none observed"),
            ([[1, 12]], "unknown"), ([[0, 9]], "unknown"),
            ([[2, 12], [2, 12]], "unknown"),
        ):
            row = dict(self.r["cases"]["R1"], coverage=coverage)
            self.assertEqual(recovery("J1", [0, 10], row)["outbound"], outcome)

    def test_empty_windows_rejected(self):
        with self.assertRaises(ValueError):
            recovery("J1", [3, 3], self.r["cases"]["R1"])
        with self.assertRaises(ValueError):
            recovery("J1", [0, 10], dict(self.r["cases"]["R1"], coverage=[[9, 8]]))

    def test_review_preserves_fixtures(self):
        self.assertEqual(self.data, load_cases())
        self.assertEqual(review(self.data), self.results)


if __name__ == "__main__":
    unittest.main()
