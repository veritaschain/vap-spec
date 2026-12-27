"""Checks for the cached-summary packet, its worked table and the simulated reports."""
import json
from dataclasses import astuple, replace
from pathlib import Path
import subprocess
import sys
import unittest

import hold_review as batch
import revision_review as rev

HERE = Path(__file__).resolve().parent


def table(path, header):
    lines = (HERE / path).read_text(encoding="utf-8").splitlines()
    start = next(i for i, line in enumerate(lines) if line.startswith(f"| {header} |"))
    rows = []
    for line in lines[start + 2:]:
        if not line.startswith("|"):
            break
        rows.append([cell.strip() for cell in line.strip("|").split("|")])
    return rows


def export(script, *args):
    return subprocess.check_output([sys.executable, str(HERE / script), "--evidence", *args], text=True)


class ReuseTests(unittest.TestCase):
    def test_evidence_and_worksheet(self):
        raw = export("revision_review.py")
        self.assertEqual((HERE / "for-review/revisions.json").read_text(encoding="utf-8"), raw)
        records = json.loads(raw)
        self.assertEqual(set(records["trials"]), {f"R{i}" for i in range(1, 13)})
        rows = [[key, *["—" if v is None else str(v) for v in case.values()]]
                for key, case in records["trials"].items()]
        self.assertEqual(table("for-review/revisions.md", "ID"), rows)
        records_table = []
        for key, item in records["sources"].items():
            records_table.append([key, f'{item["document"]}, {item["revision"]}', item["text"]])
        for key, item in records["copies"].items():
            records_table.append([key, item["cache_id"], item["text"]])
        self.assertEqual(table("for-review/revisions.md", "Key"), records_table)

    def test_worked_table(self):
        rows = [[key, *astuple(rev.assess(case))] for key, case in rev.trials().items()]
        self.assertEqual(table("revisions.md", "ID"), rows)

    def test_two_case_sheet_matches_input_records(self):
        packet = json.loads((HERE / "for-review/revisions.json").read_text(encoding="utf-8"))
        a, k = packet["sources"]["A"], packet["copies"]["K"]
        path = "for-review/r1-r9.md"
        self.assertEqual(table(path, "Record / 記録"), [
            ["A", f'{a["document"]}, {a["revision"]}', a["text"]],
            ["K", k["cache_id"], k["text"]],
        ])
        self.assertIn("| Field / 項目 | R1 | R9 |", (HERE / path).read_text(encoding="utf-8").splitlines())
        fields = table(path, "Field / 項目")
        rows = [[label.split("`")[1], left, right] for label, left, right in fields]
        r1, r9 = (packet["trials"][case] for case in ("R1", "R9"))
        self.assertEqual(rows, [[key, str(value), str(r9[key])] for key, value in r1.items()])
        self.assertEqual(r9, {**r1, "observed_at": 9})

    def test_selected_evidence_only_contains_inputs(self):
        selected = json.loads(export("revision_review.py", "--case", "R1", "--case", "R9"))
        packet = json.loads((HERE / "for-review/revisions.json").read_text(encoding="utf-8"))
        packet["trials"] = {key: packet["trials"][key] for key in ("R1", "R9")}
        self.assertEqual(selected, packet)

    def test_selected_replay_matches_full_output_and_comparison(self):
        cmd = [sys.executable, str(HERE / "revision_review.py")]
        full = subprocess.check_output(cmd, text=True).splitlines()
        self.assertEqual([line.split()[0] for line in full], list(rev.trials()))
        selected = subprocess.check_output(cmd + ["--case", "R1", "--case", "R9"], text=True).splitlines()
        self.assertEqual(selected, [line for line in full if line.split()[0] in {"R1", "R9"}])
        rows = []
        for line in selected:
            key, result = line.split(" ", 1)
            finding = json.loads(result)
            rows.append([key, str(rev.trials()[key].observed_at), finding["review_vs_current"], finding["replay"]])
        self.assertEqual(table("revisions.md", "Case"), rows)

    def test_selection_preserves_first_request_order_without_duplicates(self):
        raw = export("revision_review.py", "--case", "R12", "--case", "R2", "--case", "R12")
        self.assertEqual(list(json.loads(raw)["trials"]), ["R12", "R2"])

    def test_invalid_case_rejects_the_entire_request(self):
        for mode in ([], ["--evidence"]):
            cmd = [sys.executable, str(HERE / "revision_review.py"), *mode, "--case", "R1", "--case", "R99"]
            result = subprocess.run(cmd, capture_output=True, text=True)
            self.assertEqual(result.returncode, 2)
            self.assertIn("R99", result.stderr)
            self.assertEqual(result.stdout, "")

    def test_correction_and_fresh_review_share_the_same_run(self):
        base, old, fresh = (rev.assess(rev.trials()[key]) for key in ("R1", "R2", "R3"))
        self.assertEqual([base.replay, old.replay, fresh.replay], ["eligible", "hold", "eligible"])
        self.assertEqual(old.input_vs_current, "different")
        self.assertEqual(fresh, replace(old, review_vs_current="match", replay="eligible"))

    def test_source_needs_document_revision_and_exact_bytes(self):
        a = rev.SOURCES["A"]
        for changed in (replace(a, document="resolution-8"), replace(a, revision="B"),
                        replace(a, text=a.text + "\n"), rev.SOURCES["Alt"]):
            self.assertEqual(rev.compare(a, changed), "different")
        self.assertEqual(rev.compare(None, None), "unknown")
        self.assertEqual(rev.assess(rev.trials()["R5"]).replay, "hold")

    def test_candidate_needs_both_links(self):
        for key in ("R6", "R8", "R12"):
            self.assertEqual(rev.assess(rev.trials()[key]).replay, "hold")
        moved = rev.assess(rev.Trial(candidate="X", reviewed_copy="X"))
        self.assertEqual((moved.generated_vs_candidate, moved.reviewed_vs_candidate), ("different", "match"))
        self.assertEqual(moved.replay, "hold")

    def test_new_approval_does_not_repair_original_input(self):
        result = rev.assess(rev.trials()["R7"])
        self.assertEqual((result.run_input, result.review_vs_current, result.replay), ("different", "match", "hold"))

    def test_unknown_inputs_do_not_erase_a_known_conflict(self):
        for field in rev.Trial.__dataclass_fields__:
            self.assertEqual(rev.assess(rev.Trial(**{field: None})).replay, "unknown", field)
        self.assertEqual(rev.assess(rev.Trial(observed=None, candidate="X")).replay, "hold")
        self.assertEqual(rev.assess(rev.Trial(model_input="unlisted")).replay, "unknown")

    def test_time_boundaries(self):
        for observed_at in (9, 11, True, 10.0):
            self.assertEqual(rev.assess(rev.Trial(observed_at=observed_at)).replay, "unknown")
        for hour, status in ((2, "hold"), (3, "eligible"), (10, "eligible"), (11, "hold"), (True, "unknown")):
            self.assertEqual(rev.assess(rev.Trial(reviewed_at=hour)).replay, status)
        self.assertEqual(rev.assess(rev.trials()["R11"]).replay, "hold")


class ReportTests(unittest.TestCase):
    def test_expanded_inputs(self):
        packet = json.loads(export("hold_review.py"))
        self.assertEqual(packet["manifest"], batch.MANIFEST)
        self.assertEqual(len(packet["reports"]), 8)
        for rows in packet["reports"].values():
            self.assertEqual(len(rows), 50)
            self.assertEqual(set(rows[0]), set(batch.Row.__dataclass_fields__))

    def test_worksheet_totals_and_partition(self):
        rows = []
        for key, report in batch.reports().items():
            counts, issues = batch.score(report)
            self.assertEqual((counts.planned, counts.changed), (50, 1))
            self.assertEqual(counts.first + counts.later_only + counts.unresolved_changed, 1)
            if key.startswith("H"):
                self.assertFalse(issues)
                rows.append([key, *map(str, astuple(counts)[2:])])
        self.assertEqual(table("revisions.md", "Report"), rows)

    def test_holds_and_identification_are_separate(self):
        h1, h2, h3, h4 = (batch.score(batch.reports()[f"H{i}"])[0] for i in range(1, 5))
        self.assertEqual((h1.changed_held, h1.unchanged_held, h1.first, h1.later_only), (1, 49, 0, 0))
        self.assertEqual((h2.first, h2.later_only, h2.unchanged_held), (0, 1, 0))
        self.assertEqual((h3.first, h3.later_only, h3.unchanged_held), (1, 0, 0))
        self.assertEqual((h4.changed_released, h4.unresolved_changed), (1, 1))

    def test_coverage_and_finding_issues_can_coexist(self):
        coverage = {"duplicate": ["01"], "missing": ["02"]}
        conflict = {"finding": ["37"]}
        for i, expected in enumerate(({}, coverage, conflict, coverage | conflict), 1):
            counts, issues = batch.score(batch.reports()[f"Q{i}"])
            self.assertEqual(issues, expected)
            self.assertEqual(counts.changed_held, 1)
            self.assertEqual(counts.first, int(i < 3))

    def test_duplicates_missing_and_extra_cannot_supply_a_detection(self):
        report = batch.reports()["H3"]
        changed = next(row for row in report if row.item == "37")
        for rows in ([], [changed, changed], [replace(changed, item="99")]):
            counts, issues = batch.score(rows)
            self.assertEqual((counts.planned, counts.first, counts.unresolved_changed), (50, 0, 1))
            self.assertTrue(issues)
        _, issues = batch.score([replace(changed, item="99")])
        self.assertEqual(issues["unexpected"], ["99"])

    def test_unsupported_citation_and_no_double_counting(self):
        for pair in (None, ("B", "A"), ("A", "A"), ("A", "Alt")):
            counts, issues = batch.score([batch.Row("37", "hold", "changed", pair)])
            self.assertEqual((counts.first, issues["finding"]), (0, ["37"]))
        match = ("A", "B")
        row = batch.Row("37", "release", "changed", match, match)
        counts, _ = batch.score([row])
        self.assertEqual((counts.first, counts.later_only, counts.changed_released), (1, 0, 1))
        bad = replace(row, action="?", clarified=("A", "A"))
        _, issues = batch.score([bad])
        self.assertEqual((issues["action"], issues["clarification"]), (["37"], ["37"]))
