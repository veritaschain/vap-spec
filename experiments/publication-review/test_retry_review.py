"""Distinguish receipt delivery, committed revisions and missing observations."""
import sqlite3
import unittest
from dataclasses import replace

from retry_review import FIRST, RETRY, observe, reconcile, trials


class RetryReviewTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.records = trials()

    def test_duplicate_receipt_leaves_the_write_count_unchanged(self):
        repeated = self.records["R1"]
        single = observe((RETRY,), (RETRY,))
        self.assertEqual(repeated, replace(single, receipts=(RETRY, RETRY)))
        self.assertEqual(reconcile(repeated), "1 committed, last try-2")
        self.assertEqual(reconcile(single), reconcile(repeated))

    def test_same_arrivals_allow_opposite_commit_orders(self):
        early, late = self.records["R2"], self.records["R3"]
        self.assertEqual(early.receipts, (RETRY, FIRST))
        self.assertEqual(early.receipts, late.receipts)
        self.assertEqual(early.final_text, late.final_text)
        self.assertEqual(reconcile(early), "2 committed, last try-2")
        self.assertEqual(reconcile(late), "2 committed, last try-1")

    def test_missing_history_hides_both_count_and_last_writer(self):
        partial = self.records["R4"]
        for writes in ((RETRY,), (RETRY, FIRST)):
            with self.subTest(writes=writes):
                self.assertEqual(partial, observe(writes, (RETRY, RETRY), export_history=False))
        self.assertEqual(reconcile(partial), "1 or 2 committed, last unknown")
        self.assertEqual(reconcile(replace(partial, history=())), "conflict")

    def test_receipts_for_distinct_attempts_establish_both_commits(self):
        for key in ("R2", "R3"):
            partial = replace(self.records[key], history=None)
            self.assertEqual(reconcile(partial), "2 committed, last unknown")
            self.assertEqual(reconcile(replace(partial, receipts=())), "unknown")

    def test_conflicts_are_flagged_before_reporting_a_count(self):
        record = self.records["R1"]
        for change in (
            {"history": (FIRST,)},
            {"history": (RETRY, RETRY)},
            {"history": (RETRY, "other")},
            {"receipts": ("other",), "history": None},
            {"final_text": "unexpected"},
        ):
            with self.subTest(change=change):
                self.assertEqual(reconcile(replace(record, **change)), "conflict")

    def test_simulator_requires_a_commit_for_each_receipt(self):
        with self.assertRaises(ValueError):
            observe((FIRST,), (RETRY,), export_history=False)

    def test_database_enforces_one_commit_per_attempt(self):
        with self.assertRaises(sqlite3.IntegrityError):
            observe((RETRY, RETRY), (RETRY,))


if __name__ == "__main__":
    unittest.main()
