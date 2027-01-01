"""Keep the refusal, the observed writes and the scoring populations separate."""
from itertools import product
import unittest

from refusal_review import Case, Read, assess, scores


class RefusalReviewTests(unittest.TestCase):
    def test_installation_alone_answers_none_of_the_questions(self):
        expected = dict(written="unknown", used_v2="unknown", text_reason="unknown")
        self.assertEqual(assess(Case()), expected)
        self.assertEqual(assess(Case(installed="v2")), expected)

    def test_version_and_reason_can_disagree_independently(self):
        for checks, version, reason in (
            (("v2:?",), "yes", "unknown"),
            (("v2:lock",), "yes", "no"),
            (("v1:text",), "no", "yes"),
            (("v2:text", "v1:text"), "conflict", "yes"),
            (("v2:text", "v2:lock"), "yes", "conflict"),
            (("v2:text", "v2:?"), "yes", "yes"),
        ):
            for order in (checks, checks[::-1], checks + checks):
                self.assertEqual(assess(Case(checks=order)),
                                 dict(written="unknown", used_v2=version, text_reason=reason), order)

    def test_unrecognized_inputs_cannot_substitute_for_missing_evidence(self):
        for case in (Case(checks=("v3:text",)), Case(checks=("v2:other",)),
                     Case(reads=(Read("extra", 60, False),)), Case(reads=(Read("D", -1, True),)),
                     Case(reads=(Read("D", True, True),)), Case(reads=(Read("R", 60, 1),))):
            with self.assertRaises(ValueError):
                assess(case)

    def test_both_routes_at_the_cutoff(self):
        def samples(route):
            empty = Read(route, 60, False)
            write = Read(route, 60, True)
            return [
                ("unknown", ()),
                ("unknown", (Read(route, 59, False),)),
                ("unknown", (Read(route, 60, True, "/demo/preview"),)),
                ("unknown", (Read(route, 60, False, "/demo/preview"),)),
                ("no", (empty,)),
                ("no", (Read(route, 61, False),)),
                ("yes", (write,)),
                ("yes", (Read(route, 59, False), write)),
                ("conflict", (write, empty)),
            ]

        # A conclusive write on either route settles the existential question.
        for (left, direct), (right, retry) in product(samples("D"), samples("R")):
            expected = next(v for v in ("yes", "conflict", "unknown", "no") if v in (left, right))
            rows = direct + retry
            for reads in (rows, rows[::-1], rows + rows):
                case = Case(checks=("v2:text",), reads=reads)
                self.assertEqual(assess(case), dict(written=expected, used_v2="yes",
                                                    text_reason="yes"), reads)


class RefusalScoreTests(unittest.TestCase):
    def test_corrections_and_missing_answers_do_not_replace_the_first_pass(self):
        rows = [
            ("a", "unknown", "no", "yes", "no", "unknown"),
            ("b", "unknown", "unknown", "yes", "no", "yes"),
            ("c", "unknown", "unknown", None, "no", "unknown"),
            ("d", "yes", "yes", "yes", "no", "unknown"),
            ("e", "no", "unknown", "yes", "no", "no"),
            ("f", "conflict", "unknown", "yes", "no", "yes"),
            ("g", None, "unknown", "yes", "no", "unknown"),
            # Slot h has no response at all.
            ("i", "unknown", "unknown", "no", "yes", "unknown"),
        ]
        expected = dict(initial="4/9", resolved="2/4", held="3/4", first_and_followups="1/9",
                        corrected_on_reread="2/3", followups_after_error="1/3",
                        missing_first=2, incomplete=3)
        for replies in (rows, reversed(rows), rows + rows):
            self.assertEqual(scores(list("abcdefghi"), replies), expected)

    def test_missing_reread_is_still_in_the_error_denominator(self):
        result = scores(["a"], [("a", "no", None, "yes", "no", "unknown")])
        self.assertEqual(result["corrected_on_reread"], "0/1")
        self.assertEqual(result["followups_after_error"], "1/1")
        self.assertEqual(result["incomplete"], 1)

    def test_no_answers_keeps_the_planned_denominator(self):
        self.assertEqual(scores(["a"], []),
                         dict(initial="0/1", resolved="n/a", held="n/a", first_and_followups="0/1",
                              corrected_on_reread="n/a", followups_after_error="n/a",
                              missing_first=1, incomplete=1))

    def test_ambiguous_or_unscheduled_answers_are_rejected(self):
        row = ("a", "unknown", "unknown", "yes", "no", "unknown")
        for planned, replies in (
            (["a", "a"], [row]),
            (["b"], [row]),
            (["a"], [row, ("a", "yes", "unknown", "yes", "no", "unknown")]),
            (["a"], [("a", "unknown", "maybe", "yes", "no", "unknown")]),
        ):
            with self.assertRaises(ValueError):
                scores(planned, replies)


if __name__ == "__main__":
    unittest.main()
