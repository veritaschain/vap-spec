"""Check event timing, reference identity and single-use limits separately."""
import unittest
from dataclasses import replace

import recovery_review as recovery
from deadline_review import Finding, assess, trials


class DeadlineTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.records = recovery.trials()
        cls.cases = trials(cls.records)

    def result(self, name):
        case = self.cases[name]
        return assess(self.records[case.lookup], case.settlement)

    def test_same_lookup_supports_three_different_settlement_findings(self):
        for case, status in (("S1", "met"), ("S2", "late"), ("S3", "unknown")):
            with self.subTest(case=case):
                self.assertEqual(self.cases[case].lookup, "W1")
                self.assertEqual(self.result(case), Finding(1, "met", "late", status))

    def test_receipt_and_settlement_cutoffs_are_exclusive_and_independent(self):
        for received, confirmation in ((51, "met"), (52, "late")):
            record = replace(self.records["W1"], received_at=received)
            for settled, status in ((52, "met"), (53, "late")):
                with self.subTest(received=received, settled=settled):
                    item = replace(self.cases["S1"].settlement, settled_at=settled)
                    self.assertEqual(assess(record, item), Finding(1, "met", confirmation, status))

    def test_on_time_settlement_cannot_cure_late_write(self):
        self.assertEqual(self.result("S4"), Finding(1, "outside", "late", "met"))

    def test_settlement_for_retry_leaves_first_unresolved_and_both_writes_visible(self):
        self.assertEqual(self.result("S5"), Finding(2, "met", "late", "unlinked"))

    def test_missing_history_cannot_be_replaced_by_two_matching_statements(self):
        self.assertEqual(self.cases["S6"].settlement.ref, self.records["W4"].confirmation)
        self.assertEqual(self.result("S6"), Finding(None, "unknown", "unknown", "unknown"))

    def test_unlinked_reply_does_not_erase_separately_matched_settlement(self):
        self.assertEqual(self.result("S7"), Finding(1, "met", "unlinked", "met"))

    def test_every_reference_field_must_match(self):
        record = self.records["W1"]
        item = self.cases["S1"].settlement
        for field in ("request", "attempt", "page", "text_hash", "commit_id"):
            with self.subTest(field=field):
                wrong = replace(item.ref, **{field: 2 if field == "commit_id" else "other"})
                self.assertEqual(assess(record, replace(item, ref=wrong)).settlement, "unlinked")
                self.assertEqual(assess(replace(record, confirmation=wrong), item).confirmation, "unlinked")

    def test_impossible_or_missing_finalization_time_cannot_pass(self):
        for tick, status in ((47, "conflict"), (48, "met"), (None, "unknown"), (True, "unknown")):
            with self.subTest(tick=tick):
                item = replace(self.cases["S1"].settlement, settled_at=tick)
                self.assertEqual(assess(self.records["W1"], item), Finding(1, "met", "late", status))

    def test_conflicting_or_ambiguous_history_does_not_choose_a_convenient_write(self):
        base = self.records["W1"]
        row, = base.history
        other = replace(row, ref=replace(row.ref, commit_id=2))
        for history, writes in (((row, row), None), ((row, other), 2), ((), 0)):
            with self.subTest(writes=writes):
                result = assess(replace(base, history=history), self.cases["S1"].settlement)
                self.assertEqual(result, Finding(writes, "conflict", "unknown", "unknown"))


if __name__ == "__main__":
    unittest.main()
