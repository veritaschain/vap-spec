"""Check which conclusions survive loss or substitution of a destination record."""
import json
import subprocess
import sys
import unittest
from dataclasses import replace
from pathlib import Path

from review import EDIT, ORIGINAL, digest
from timeout_review import FIRST, RETRY, SCHEDULES, Revision, run, timing


class TimeoutReviewTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.runs = {case: run(case) for case in SCHEDULES}

    def test_same_caller_and_stored_text_for_all_five_histories(self):
        self.assertEqual(set(self.runs), {"T1", "T2", "T3", "T4", "T5"})
        self.assertEqual({(o.caller, o.final_text) for o in self.runs.values()}, {("timeout", EDIT)})
        self.assertEqual({o.final for o in self.runs.values()},
                         {(Revision(1, FIRST),), (Revision(1, RETRY),)})

    def test_fresh_readers_distinguish_committed_from_uncommitted_writes(self):
        early, late = self.runs["T1"], self.runs["T4"]
        self.assertEqual(early.before, early.after)
        self.assertEqual(early.after, (Revision(1, FIRST),))
        self.assertEqual((late.before, late.after), ((), ()))
        self.assertEqual(early.final, late.final)
        self.assertEqual(timing(early), "before")
        self.assertEqual(timing(late), "after")

    def test_opposite_orders_inside_the_gap_leave_identical_evidence(self):
        left, right = self.runs["T2"], self.runs["T3"]
        self.assertLess(SCHEDULES["T2"].index("commit"), SCHEDULES["T2"].index("timeout"))
        self.assertGreater(SCHEDULES["T3"].index("commit"), SCHEDULES["T3"].index("timeout"))
        self.assertEqual(left, right)
        self.assertEqual(left.before, ())
        self.assertEqual(left.after, (Revision(1, FIRST),))
        self.assertEqual(timing(left), "unknown")

    def test_retry_commits_identical_text_with_a_different_attempt(self):
        late, retry = self.runs["T4"], self.runs["T5"]
        self.assertEqual(replace(late, final=retry.final), retry)
        self.assertEqual(retry.final, (Revision(1, RETRY),))
        self.assertEqual(replace(RETRY, attempt=FIRST.attempt), FIRST)
        self.assertEqual(timing(retry), "absent through final read")

    def test_missing_read_is_not_an_empty_read(self):
        early, late, retry = self.runs["T1"], self.runs["T4"], self.runs["T5"]
        self.assertEqual(replace(early, before=None), replace(self.runs["T2"], before=None))
        self.assertEqual(replace(late, after=None), replace(self.runs["T3"], after=None))
        for obs in (replace(early, before=None), replace(late, after=None),
                    replace(retry, final=None), replace(early, caller="unknown")):
            self.assertEqual(timing(obs), "unknown")
        self.assertEqual(timing(replace(early, after=None, final=None)), "before")
        self.assertEqual(timing(replace(late, before=None)), "after")

    def test_rewritten_or_inconsistent_snapshots_block_a_conclusion(self):
        early = self.runs["T1"]
        for obs in (replace(early, after=()), replace(early, final=self.runs["T5"].final),
                    replace(early, final_text=ORIGINAL), replace(early, final=early.final * 2),
                    replace(early, final=early.final + (Revision(2, FIRST),))):
            self.assertEqual(timing(obs), "conflict")

    def test_wrong_revision_attempt_page_or_text_cannot_establish_timing(self):
        late = self.runs["T4"]
        for row in (Revision(2, FIRST), Revision(1, replace(FIRST, attempt="")),
                    Revision(1, replace(FIRST, page="/other")),
                    Revision(1, replace(FIRST, text_hash=digest(ORIGINAL)))):
            self.assertEqual(timing(replace(late, final=(row,))), "conflict")
        retry = self.runs["T5"]
        self.assertEqual(timing(replace(retry, before=retry.final, after=retry.final)), "conflict")

    def test_export_supplies_evidence_without_the_schedule_or_conclusion(self):
        script = Path(__file__).with_name("timeout_review.py")
        data = json.loads(subprocess.check_output([sys.executable, str(script), "--evidence"]))
        self.assertEqual(data["order"], ["before", "caller", "after", "final"])
        trials = data["trials"]
        self.assertEqual(set(trials), set(self.runs))
        for row in trials.values():
            self.assertEqual(set(row), {"caller", "before", "after", "final", "final_text"})
        self.assertEqual(trials["T2"], trials["T3"])
        self.assertEqual(trials["T5"]["final"][0]["ref"], data["retry"])


if __name__ == "__main__":
    unittest.main()
