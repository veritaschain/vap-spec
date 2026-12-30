"""Regression controls for fictional claim/evidence inputs, not VAP conformance."""
import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from verify import assess, digest, S, U, C, X

ROOT = Path(__file__).resolve().parent
DATA = json.loads((ROOT / "cases.json").read_text(encoding="utf-8"))

def case(n):
    return copy.deepcopy(DATA["cases"][n-1])

def reseal(record):
    record["sha256"] = digest(record)

class ReviewTests(unittest.TestCase):
    def test_all_fixture_expectations(self):
        self.assertEqual(len(DATA["cases"]), 24)
        for c in DATA["cases"]:
            with self.subTest(c=c["id"]):
                if c.get("expected_error"):
                    with self.assertRaisesRegex(ValueError, "^duplicate record identity/version$"):
                        assess(c)
                    continue
                a = assess(c)
                self.assertEqual({k: a[k] for k in ("licence","supervision")}, c["expected"])
                self.assertTrue(set(c["required_exclusions"]) <= {reason for _, reason in a["excluded"]})

    def test_input_not_mutated(self):
        c = case(1)
        initial = copy.deepcopy(c)
        assess(c)
        self.assertEqual(c, initial)

    def test_unique_ids_and_deterministic_fixture(self):
        ids = [c["id"] for c in DATA["cases"]]
        self.assertEqual(ids, [f"VAP-NZ-LBP-{n:02}" for n in range(1,25)])
        with tempfile.TemporaryDirectory() as tmp:
            for name in ("generate_cases.py","verify.py"):
                Path(tmp,name).write_bytes((ROOT/name).read_bytes())
            subprocess.run([sys.executable, str(Path(tmp,"generate_cases.py"))], check=True)
            self.assertEqual(Path(tmp,"cases.json").read_bytes(), (ROOT/"cases.json").read_bytes())

    def test_role_and_authorization_are_independent(self):
        self.assertEqual((assess(case(2))["licence"], assess(case(2))["supervision"]), (S,U))
        self.assertEqual((assess(case(12))["licence"], assess(case(12))["supervision"]), (U,S))
        self.assertEqual((assess(case(13))["licence"], assess(case(13))["supervision"]), (C,S))

    def test_each_scope_field_mismatch_is_not_denial(self):
        for field in ("practitioner_id","project_id","building_id","consent_id","work_package_id"):
            with self.subTest(field=field):
                c=case(1)
                c["records"][1]["payload"][field]="SYN-DIFFERENT"
                reseal(c["records"][1])
                self.assertEqual(assess(c)["supervision"], U)

    def test_unattributed_and_nonboolean_attribution(self):
        for val in (False,None,"true",1):
            with self.subTest(value=val):
                c=case(1)
                c["records"][1]["payload"]["record_attributed"]=val
                reseal(c["records"][1])
                a=assess(c)
                self.assertEqual(a["supervision"], U)
                self.assertIn("ATTRIBUTION_UNCONFIRMED", [e[1] for e in a["excluded"]])

    def test_same_late_record_original_and_later_cutoff(self):
        c1,c2=case(10),case(11)
        self.assertEqual(c1["records"],c2["records"])
        self.assertEqual(assess(c1)["supervision"], U)
        self.assertEqual(assess(c2)["supervision"], S)
        self.assertEqual(assess(c1)["supervision"], U)

    def test_conflict_never_resolved_by_order(self):
        c=case(16);self.assertEqual(assess(c)["supervision"], X)
        c["records"].reverse();self.assertEqual(assess(c)["supervision"], X)

    def test_tampered_envelope_excluded(self):
        c=case(1)
        c["records"][1]["issuer"]="SYN-TAMPERED"
        a=assess(c)
        self.assertEqual(a["supervision"], U)
        self.assertIn("DIGEST_MISMATCH", [e[1] for e in a["excluded"]])

    def test_invalid_review_cutoff_rejected(self):
        c=case(1);c["as_of"]="2026-05-11T12:00:00+12:00"
        with self.assertRaisesRegex(ValueError,"invalid claim timeframe"):
            assess(c)

    def test_cli_fails_on_wrong_expectation(self):
        d=copy.deepcopy(DATA);d["cases"][0]["expected"]["supervision"]=U
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp,"wrong.json");path.write_text(json.dumps(d))
            run=subprocess.run([sys.executable,str(ROOT/"verify.py"),str(path)],capture_output=True,text=True)
            self.assertEqual(run.returncode,1)
            self.assertIn("23/24 passed",run.stdout)

if __name__ == "__main__":
    unittest.main()
