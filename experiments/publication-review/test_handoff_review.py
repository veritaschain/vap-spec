"""Check the handoff model and both sides of the bilingual review exercise."""
from dataclasses import replace
from itertools import product
import json
from pathlib import Path
import re
import subprocess
import sys
import unittest

from handoff_review import CUTOFF, NEW, OLD, Grant, Packet, Report, assess, run, trials

HERE = Path(__file__).resolve().parent
SHEET = HERE / "for-review/handoff.md"
NOTE = HERE.parents[1] / "disclosures/2026-12-31-vap-handoff.md"


def cli(*args):
    return subprocess.check_output(
        [sys.executable, "-B", str(HERE / "handoff_review.py"), *args], encoding="utf-8"
    )


def rows(path):
    return [[cell.strip() for cell in line.strip("|").split("|")]
            for line in path.read_text(encoding="utf-8").splitlines()
            if re.match(r"^\| (first|H\d+) \|", line)]


class HandoffReviewTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cases = trials()

    def test_first_transition_wins_even_with_late_duplicates(self):
        self.assertEqual(run(), Report(OLD, "queued"))
        for actions in product(("written", "closed"), repeat=4):
            self.assertEqual(run(*actions), Report(OLD, actions[0]))

    def test_unknown_transitions_and_reports_rejected(self):
        with self.assertRaises(ValueError):
            run("cancel requested")
        with self.assertRaises(ValueError):
            assess(Packet((Report(OLD, "missing"),)))

    def test_worker_notes_do_not_settle_the_original(self):
        self.assertEqual(assess(Packet()), dict(written="unknown", can_write_later="unknown",
                                                grant="unknown", action="reconcile"))
        self.assertEqual(assess(self.cases["H03"]), assess(Packet()))
        self.assertEqual(assess(self.cases["H10"]), assess(self.cases["H04"]))

    def test_only_matching_identity_counts(self):
        closed = Report(OLD, "closed")
        grant = Grant(NEW, 55, 65)
        for field in ("operation", "attempt", "page", "text_hash"):
            wrong = replace(OLD, **{field: "other"})
            self.assertEqual(assess(Packet((Report(wrong, "closed"),), grant)),
                             assess(Packet(grant=grant)))
            wrong = replace(NEW, **{field: "other"})
            self.assertEqual(assess(Packet((closed,), replace(grant, target=wrong))),
                             assess(Packet((closed,))))
        self.assertEqual(assess(Packet((closed,), replace(grant, target=OLD)))["grant"], "unknown")

    def test_half_open_window_needs_terminal_closure(self):
        for start, end, expected in ((60, 61, "current"), (59, 60, "outside"), (61, 62, "outside")):
            grant = Grant(NEW, start, end)
            self.assertEqual(assess(Packet(grant=grant))["action"], "reconcile")
            result = assess(Packet((Report(OLD, "closed"),), grant))
            self.assertEqual(result["grant"], expected)
            self.assertEqual(result["action"], "consider" if expected == "current" else "check grant")

    def test_report_sequences_against_possible_histories(self):
        # A complete empty write history is compatible with either non-writing state.
        histories = {"written": {"written"}, "closed": {"closed", "empty"},
                     "queued": {"queued", "empty"}}
        labels = {frozenset(): "conflict", frozenset({True}): "yes",
                  frozenset({False}): "no", frozenset({True, False}): "unknown"}
        for seq in product((None, "written", "closed", "queued", "empty"), repeat=3):
            reports = tuple(Report(OLD, s) for s in seq if s)
            fits = [state for state, allowed in histories.items() if set(seq) - {None} <= allowed]
            result = assess(Packet(reports, Grant(NEW, 55, 65)))
            for field, state in (("written", "written"), ("can_write_later", "queued")):
                self.assertEqual(result[field], labels[frozenset(s == state for s in fits)], seq)
            self.assertEqual(result["action"] == "consider", fits == ["closed"], seq)
            self.assertEqual(result["action"] == "investigate", not fits, seq)

    def test_first_pass_hides_supplements_and_findings(self):
        first = json.loads(cli("--first", "--evidence"))
        self.assertEqual(set(first), {"cutoff", "first_attempt", "replacement", "text", "initial", "cases"})
        self.assertEqual(first["cutoff"], CUTOFF)
        self.assertEqual(first["cases"], {"first": {"reports": [], "worker_note": None, "grant": None}})
        self.assertEqual(json.loads(cli("--first")), {"first": assess(Packet())})

    def test_published_records_match_export(self):
        self.assertEqual(cli("--evidence"), SHEET.with_suffix(".json").read_text(encoding="utf-8"))
        self.assertEqual(list(self.cases), [f"H{i:02d}" for i in range(1, 11)])

    def test_worksheet_matches_inputs(self):
        expected = []
        for key, case in self.cases.items():
            states = [r.state if r.target == OLD else f"{r.state} @ {r.target.page}"
                      for r in case.reports]
            grant = case.grant
            interval = f"[{grant.start},{grant.end})" if grant else "—"
            expected.append([key, " + ".join(states) or "—", case.worker_note or "—", interval])
        self.assertEqual(rows(SHEET), expected)

    def test_worked_table_and_cli_match_findings(self):
        results = {key: assess(case) for key, case in {"first": Packet(), **self.cases}.items()}
        self.assertEqual(json.loads(cli()), results)
        fields = ("written", "can_write_later", "grant", "action")
        self.assertEqual(rows(NOTE), [[key] + [result[f] for f in fields]
                                      for key, result in results.items()])


if __name__ == "__main__":
    unittest.main()
