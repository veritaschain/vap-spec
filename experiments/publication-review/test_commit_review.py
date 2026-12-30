"""Check the transaction histories and both passes of the bilingual worksheet."""
from dataclasses import asdict, replace
from itertools import product
import json
from pathlib import Path
import subprocess
import sys
import unittest

from commit_review import EARLY, GRANT, LATE, TARGET, FinalCheck, Records, assess, run, trials

HERE = Path(__file__).resolve().parent
SHEET = HERE / "for-review/commits.md"
NOTE = HERE.parents[1] / "disclosures/2026-12-30-vap-commit-window.md"


def cli(*args):
    return subprocess.check_output(
        [sys.executable, "-B", str(HERE / "commit_review.py"), *args], encoding="utf-8"
    )


def table(path, prefix):
    lines = path.read_text(encoding="utf-8").splitlines()
    start = next(i for i, line in enumerate(lines) if line.startswith(prefix))
    rows = []
    for line in lines[start + 2:]:
        if not line.startswith("|"):
            break
        rows.append([cell.strip() for cell in line.strip("|").split("|")])
    return rows


class CommitReviewTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cases = trials()

    def test_open_transaction_invisible_to_another_reader(self):
        early, late = run(49), run(50)
        self.assertEqual(early.end_49, (TARGET,))
        self.assertEqual(late.end_49, ())
        self.assertEqual(early.at_51, late.at_51)
        self.assertEqual(late.at_51, (TARGET,))

    def test_successful_insert_can_roll_back(self):
        self.assertEqual(run(50, abort=True), Records((), (), ()))
        self.assertEqual(assess(self.cases["C05"]), {
            "committed": "no", "window": "n/a", "final_check": "unknown"
        })

    def test_same_first_read_three_different_conclusions(self):
        cases = [self.cases[key] for key in ("C01", "C02", "C03")]
        self.assertEqual({r.at_51 for r in cases}, {(TARGET,)})
        self.assertEqual([assess(r)["window"] for r in cases], ["inside", "outside", "unknown"])
        self.assertEqual({assess(r)["final_check"] for r in cases}, {"unknown"})

    def test_repeat_read_cannot_recover_order(self):
        self.assertEqual(self.cases["C03"], self.cases["C04"])
        self.assertEqual(assess(self.cases["C03"]), assess(Records((TARGET,))))

    def test_missing_history_differs_from_empty(self):
        self.assertEqual([assess(self.cases[k])["committed"] for k in ("C06", "C07", "C10")],
                         ["unknown", "yes", "no"])

    def test_guard_at_exclusive_expiry(self):
        self.assertEqual(run(EARLY, guarded=True).at_51, (TARGET,))
        self.assertEqual(run(LATE, guarded=True).at_51, ())
        self.assertEqual(assess(self.cases["C08"])["final_check"], "commit")
        self.assertEqual(assess(self.cases["C09"])["final_check"], "rollback")

    def test_removing_trace_preserves_history(self):
        for key in ("C08", "C09"):
            case = self.cases[key]
            without = assess(replace(case, final_check=None))
            self.assertEqual(without["committed"], assess(case)["committed"])
            self.assertEqual(without["final_check"], "unknown")
        self.assertEqual(assess(Records((TARGET,)))["window"], "unknown")

    def test_compare_all_read_subsets_against_three_complete_histories(self):
        row = (TARGET,)
        # Histories ordered by observation, independent of the implementation's tick filter.
        histories = {"inside": (row, row, row), "outside": ((), row, row), "n/a": ((), (), ())}
        checks = (None, FinalCheck(TARGET, GRANT, 49, "commit"), FinalCheck(TARGET, GRANT, 50, "rollback"))
        for reads, trace in product(product((None, (), row), repeat=3), checks):
            case = Records(at_51=reads[1], end_49=reads[0], at_52=reads[2], final_check=trace)
            fits = {key for key, seq in histories.items()
                    if all(r is None or r == s for r, s in zip(reads, seq))}
            if trace:
                fits &= {"inside"} if trace.action == "commit" else {"n/a"}
            if not fits:
                with self.assertRaises(ValueError):
                    assess(case)
                continue
            wrote = {key != "n/a" for key in fits}
            expected = dict(
                committed="unknown" if len(wrote) == 2 else ("yes" if True in wrote else "no"),
                window=next(iter(fits)) if len(fits) == 1 else "unknown",
                final_check=trace.action if trace else "unknown",
            )
            self.assertEqual(assess(case), expected, case)

    def test_mislinked_rows_and_traces_are_rejected(self):
        good = self.cases["C08"]
        for field in ("request", "attempt", "commit_id", "page", "text_hash"):
            bad = replace(TARGET, **{field: 2 if field == "commit_id" else "other"})
            for case in (Records((bad,)), replace(good, final_check=replace(good.final_check, target=bad))):
                with self.assertRaises(ValueError):
                    assess(case)
        with self.assertRaises(ValueError):
            assess(Records((TARGET, TARGET)))

    def test_inconsistent_terminal_records_are_rejected(self):
        for check in (FinalCheck(TARGET, "other", 49, "commit"), FinalCheck(TARGET, GRANT, 48, "commit"),
                      FinalCheck(TARGET, GRANT, 50, "commit"), FinalCheck(TARGET, GRANT, 50, "rollback")):
            with self.assertRaises(ValueError):
                assess(Records((TARGET,), final_check=check))

    def test_review_packet_and_both_input_tables(self):
        raw = cli("--evidence")
        self.assertEqual(raw, SHEET.with_suffix(".json").read_text(encoding="utf-8"))
        data = json.loads(raw)
        self.assertEqual(data["insert"]["target"], asdict(TARGET))
        self.assertEqual(data["terminal_ticks"], [49, 50])
        self.assertEqual(list(data["trials"]), [f"C{i:02}" for i in range(1, 11)])
        first, second = [], []
        for name, rec in data["trials"].items():
            def label(key):
                rows = rec[key]
                return "—" if rows is None else "1" if rows else "[]"
            first.append([name, label("at_51")])
            c = rec["final_check"]
            guard = f'{c["grant"]}@{c["tick"]} {c["action"]}' if c else "—"
            second.append([name, label("end_49"), label("at_52"), guard])
        self.assertEqual(table(SHEET, "| ID | Read at 51"), first)
        self.assertEqual(table(SHEET, "| ID | End of 49"), second)

    def test_first_packet_excludes_supplements_and_all_answers(self):
        raw = cli("--first", "--evidence", "--case", "C02", "--case", "C08")
        packet = json.loads(raw)["trials"]
        self.assertEqual(list(packet), ["C02", "C08"])
        expected = {"at_51": [asdict(TARGET)], "end_49": None, "at_52": None, "final_check": None}
        self.assertEqual(list(packet.values()), [expected, expected])

    def test_both_passes_match_published_results(self):
        def results(*args):
            return [list(json.loads(line).values()) for line in cli(*args).splitlines()]
        first, later = results("--first"), results()
        self.assertEqual([row[0] for row in first], list(self.cases))
        self.assertEqual([row[0] for row in later], list(self.cases))
        rows = [a + b[1:] for a, b in zip(first, later)]
        self.assertEqual(table(NOTE, "| ID | Commit 1"), rows)


if __name__ == "__main__":
    unittest.main()
