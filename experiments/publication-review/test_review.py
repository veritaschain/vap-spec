"""Regression checks for the offline publication exercise."""
import json
import unittest
from dataclasses import replace

from review import (
    DECIDED_AT, EARLIER, EDIT, LATER, OBSERVED_AT, ORIGINAL, PAGE,
    Capture, Check, Decision, Receipt, Reference, digest, evidence, examples, replay, review, rule_at,
)


class PublicationReviewTests(unittest.TestCase):
    def setUp(self):
        self.cases = examples()
        self.approved = self.cases["C"]

    def test_export_keeps_the_raw_records_and_omits_the_review(self):
        data = json.loads(json.dumps(evidence(self.cases)))
        self.assertEqual([r["max_age"] for r in data["rules"]], [24, 48])
        cases = data["cases"]
        self.assertEqual(list(cases), list("ABCDEFGHI"))
        for row in cases.values():
            self.assertEqual(set(row), {"attempt", "requested", "approved_hash", "check",
                                        "decision", "receipt", "capture"})
        self.assertIsNone(cases["D"]["capture"])
        self.assertNotEqual(cases["E"]["attempt"], cases["E"]["receipt"]["ref"]["attempt"])
        self.assertEqual(cases["H"]["decision"]["policy"], "v2")
        self.assertIsNone(cases["I"]["check"])

    def test_same_hold_and_receipt_can_accompany_different_pages(self):
        held = self.cases["A"]
        visible = self.cases["B"]
        self.assertEqual(replace(held, capture=visible.capture), visible)
        self.assertEqual(review(held), ("hold", "hold", "held", "prior"))
        self.assertEqual(review(visible), ("hold", "hold", "held", "requested"))
        self.assertEqual(review(self.cases["F"]), ("hold", "hold", "posted", "requested"))

    def test_new_approval_covers_only_the_exact_text(self):
        self.assertEqual(review(self.approved), ("allow", "allow", "posted", "requested"))
        for text in (ORIGINAL, EDIT + "\n", EDIT.replace(" ", "\u00a0")):
            with self.subTest(text=text):
                changed = replace(self.approved, approved_hash=digest(text))
                self.assertEqual(review(changed), ("hold", "allow", "posted", "requested"))

    def test_unchanged_page_alone_cannot_identify_an_attempt(self):
        ref = Reference("request-1", PAGE, digest(ORIGINAL))
        same = replace(
            self.approved, requested=ORIGINAL, approved_hash=digest(ORIGINAL),
            decision=Decision(ref, "v1", "allow"), receipt=Receipt(ref, "posted"),
            capture=Capture(PAGE, OBSERVED_AT, ORIGINAL),
        )
        self.assertEqual(review(same), ("allow", "allow", "posted", "requested"))
        self.assertEqual(review(replace(same, receipt=None)), ("allow", "allow", "unknown", "requested"))

    def test_missing_or_unrelated_capture_leaves_the_page_open(self):
        self.assertEqual(review(self.cases["D"]), ("hold", "hold", "held", "unknown"))
        capture = self.approved.capture
        for patch in ({"hour": DECIDED_AT}, {"hour": OBSERVED_AT + 1}, {"page": "/elsewhere"}):
            changed = replace(self.approved, capture=replace(capture, **patch))
            self.assertEqual(review(changed), ("allow", "allow", "posted", "out of scope"))
        other = replace(self.approved, capture=replace(capture, text="Temporarily unavailable"))
        self.assertEqual(review(other)[3], "other")

    def test_each_reference_must_match_the_request_separately(self):
        self.assertEqual(review(self.cases["E"]), ("allow", "allow", "unlinked", "requested"))
        trial = self.approved
        for patch in ({"page": "/elsewhere"}, {"attempt": "retry"}, {"text_hash": digest(ORIGINAL)}):
            with self.subTest(patch=patch):
                ref = replace(trial.decision.ref, **patch)
                gate = replace(trial, decision=replace(trial.decision, ref=ref))
                self.assertEqual(review(gate), ("allow", "unlinked", "posted", "requested"))
                both = replace(gate, receipt=replace(trial.receipt, ref=ref))
                self.assertEqual(review(both), ("allow", "unlinked", "unlinked", "requested"))
        self.assertEqual(review(replace(trial, decision=None)), ("allow", "unknown", "posted", "requested"))

    def test_blank_attempt_ids_cannot_establish_a_link(self):
        trial = self.approved
        ref = replace(trial.decision.ref, attempt="")
        empty = replace(trial, attempt="", decision=replace(trial.decision, ref=ref),
                        receipt=replace(trial.receipt, ref=ref))
        self.assertEqual(review(empty), ("allow", "unlinked", "unlinked", "requested"))

    def test_later_policy_does_not_rewrite_the_decision(self):
        stale = self.cases["G"]
        self.assertFalse(stale.check.match)
        self.assertEqual(DECIDED_AT - stale.check.published_at, 30)
        self.assertEqual(rule_at(49), EARLIER)
        self.assertEqual(rule_at(50), LATER)
        self.assertEqual(replay(stale, LATER), "allow")
        self.assertEqual(review(stale), ("hold", "hold", "held", "prior"))
        self.assertEqual(review(self.cases["H"]), ("hold", "allow (v2!)", "posted", "requested"))

    def test_freshness_limit_is_inclusive_and_a_match_still_blocks(self):
        for age, expected in ((0, "allow"), (24, "allow"), (25, "hold")):
            check = Check("sample", DECIDED_AT - age, False)
            self.assertEqual(replay(replace(self.approved, check=check), EARLIER), expected)
            matched = replace(self.approved, check=replace(check, match=True))
            self.assertEqual(replay(matched, EARLIER), "hold")

    def test_unknown_check_does_not_erase_the_observed_outcome(self):
        expected = ("unknown", "allow", "posted", "requested")
        self.assertEqual(review(self.cases["I"]), expected)
        for patch in ({"published_at": DECIDED_AT + 1}, {"version": " "}, {"version": None}, {"match": None}):
            check = replace(self.approved.check, **patch)
            self.assertEqual(review(replace(self.approved, check=check)), expected)
        # A known scope mismatch suffices for a hold, even with no list evidence.
        self.assertEqual(review(replace(self.cases["A"], check=None))[0], "hold")

    def test_missing_or_unusable_issue_time_preserves_the_other_three_observations(self):
        for hour in (None, True, False, "36", -1, float("nan"), float("inf")):
            with self.subTest(published_at=hour):
                check = replace(self.approved.check, published_at=hour)
                trial = replace(self.approved, check=check)
                self.assertEqual(review(trial), ("unknown", "allow", "posted", "requested"))

    def test_fractional_hours_are_not_rounded_at_the_freshness_boundary(self):
        for age, result in ((23.5, "allow"), (24.5, "hold")):
            check = replace(self.approved.check, published_at=DECIDED_AT - age)
            self.assertEqual(review(replace(self.approved, check=check))[0], result)

    def test_export_without_check_cannot_distinguish_fresh_stale_or_absent(self):
        # Keep the reported allow and post fixed, even when the replay disagrees.
        stale = replace(self.approved, check=self.cases["G"].check)
        missing = self.cases["I"]
        for trial, expected in ((self.approved, "allow"), (stale, "hold"), (missing, "unknown")):
            with self.subTest(expected=expected):
                self.assertEqual(review(trial)[0], expected)
                exported = replace(trial, check=None)
                self.assertEqual(exported, missing)
                self.assertEqual(review(exported), ("unknown", "allow", "posted", "requested"))


if __name__ == "__main__":
    unittest.main()
