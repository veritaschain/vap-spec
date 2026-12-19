"""Keep the browser-readable exercises aligned with their evidence exports."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

from review import EDIT, ORIGINAL, PAGE, digest
from retry_review import FIRST, REQUEST, RETRY


HERE = Path(__file__).resolve().parent
PACKET = HERE / "for-review"


class ReviewPacketTests(unittest.TestCase):
    def export(self, script, filename):
        output = subprocess.check_output([sys.executable, str(HERE / script), "--evidence"])
        text = (PACKET / filename).read_text(encoding="utf-8")
        self.assertEqual(text, output.decode("utf-8").replace("\r\n", "\n"))
        return json.loads(text)

    def table(self, heading, directory=PACKET):
        lines = (directory / "README.md").read_text(encoding="utf-8").splitlines()
        start = next(i for i, line in enumerate(lines) if line.startswith(f"| {heading} |"))
        rows = []
        for line in lines[start + 2:]:
            if not line.startswith("|"):
                break
            rows.append([cell.strip() for cell in line.strip("|").split("|")])
        return rows

    def test_publication_records(self):
        data = self.export("review.py", "publication.json")
        plans = {digest(ORIGINAL): "3", digest(EDIT): "5"}
        rows = []
        for case, record in data["cases"].items():
            check, gate = record["check"], record["decision"]
            receipt, capture = record["receipt"], record["capture"]
            if check is not None:
                self.assertIs(check["match"], False)
            rows.append([
                case, plans[record["approved_hash"]],
                str(check["published_at"]) if check is not None else "—",
                f'{gate["policy"]} {gate["result"]}',
                f'{receipt["ref"]["attempt"]} {receipt["action"]}',
                plans[digest(capture["text"])] if capture is not None else "—",
            ])
        self.assertEqual(self.table("Case"), rows)

    def test_timeout_records(self):
        data = self.export("timeout_review.py", "timeout.json")
        rows = []
        for trial, record in data["trials"].items():
            self.assertEqual(record["final_text"], EDIT)
            row = [trial]
            for key in ("before", "after", "final"):
                snapshot = record[key]
                self.assertIsInstance(snapshot, list)
                row.append(", ".join(r["ref"]["attempt"] for r in snapshot) or "[]")
            rows.append(row)
        self.assertEqual(self.table("Trial"), rows)

    def test_retry_records(self):
        data = self.export("retry_review.py", "retry.json")
        self.assertEqual((data["request"], data["first"], data["retry_after_timeout"]), (REQUEST, FIRST, RETRY))
        self.assertEqual(data["text"], EDIT)
        self.assertEqual(data["sha256_utf8"], digest(data["text"]))
        rows = []
        for trial, record in data["trials"].items():
            self.assertEqual(set(record), {"receipts", "history", "final_text"})
            self.assertEqual(record["final_text"], EDIT)
            history = record["history"]
            rows.append([trial, ", ".join(record["receipts"]), "—" if history is None else ", ".join(history)])
        self.assertEqual(self.table("Run"), rows)

    def test_recovery_records(self):
        data = self.export("recovery_review.py", "recovery.json")
        self.assertEqual((data["request"], data["original_attempt"]), (REQUEST, FIRST))
        self.assertEqual((data["page"], data["text"]), (PAGE, EDIT))
        self.assertEqual(data["write_window"], {"start_inclusive": 40, "end_exclusive": 50})

        def label(ref):
            self.assertEqual((ref["request"], ref["page"], ref["text_hash"]), (REQUEST, PAGE, digest(EDIT)))
            return f'{ref["commit_id"]} / {ref["attempt"]}'

        rows = []
        for trial, record in data["trials"].items():
            self.assertEqual(set(record), {"confirmation", "received_at", "history"})
            history = record["history"]
            commits = "—" if history is None else ", ".join(
                f'{label(row["ref"])} @ {row["committed_at"]}' for row in history
            )
            rows.append([trial, label(record["confirmation"]), str(record["received_at"]), commits])
        self.assertEqual(self.table("Lookup"), rows)

    def test_deadline_supplement_matches_the_worksheet_and_original_lookups(self):
        data = self.export("deadline_review.py", "deadlines.json")
        self.assertEqual(set(data), {"source", "scope", "confirmation_before", "settlement_before", "trials"})
        self.assertEqual(data["source"], "recovery.json")
        self.assertEqual((data["confirmation_before"], data["settlement_before"]), (52, 53))
        source = json.loads((PACKET / data["source"]).read_text(encoding="utf-8"))
        rows = []
        for name, case in data["trials"].items():
            self.assertEqual(set(case), {"lookup", "settlement"})
            self.assertIn(case["lookup"], source["trials"])
            item = case["settlement"]
            label = "—"
            if item is not None:
                self.assertEqual(set(item), {"ref", "settled_at"})
                ref = item["ref"]
                self.assertEqual((ref["request"], ref["page"], ref["text_hash"]), (REQUEST, PAGE, digest(EDIT)))
                label = f'{ref["commit_id"]} / {ref["attempt"]} @ {item["settled_at"]}'
            rows.append([name, case["lookup"], label])
        self.assertEqual(self.table("Deadline case"), rows)

    def test_worked_deadline_table_matches_cli(self):
        output = subprocess.check_output([sys.executable, str(HERE / "deadline_review.py")], text=True)
        rows = []
        for line in output.splitlines():
            name, data = line.split(" ", 1)
            result = json.loads(data)
            count = "Unknown" if result["writes"] is None else str(result["writes"])
            rows.append([name, count, result["original_commit"].capitalize(),
                         result["confirmation"].capitalize(), result["settlement"].capitalize()])
        self.assertEqual(self.table("Comparison", HERE), rows)


if __name__ == "__main__":
    unittest.main()
