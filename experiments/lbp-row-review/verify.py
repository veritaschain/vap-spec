#!/usr/bin/env python3
"""Offline, synthetic claim-evidence checker. Not a VAP conformance validator."""
import argparse
import hashlib
import json
import sys
from datetime import datetime
from pathlib import Path

S, U, C, X = "SUPPORTED", "UNRESOLVED", "CONTRADICTED", "CONFLICT"

def stamp(value):
    dt = datetime.fromisoformat(value)
    if dt.tzinfo is None:
        raise ValueError("timezone required")
    return dt

def digest(record):
    return hashlib.sha256(json.dumps({k:v for k,v in record.items() if k != "sha256"},
        sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode()).hexdigest()

def outcome(positive, negative):
    if positive and negative:
        return X
    if positive:
        return S
    if negative:
        return C
    return U

def assess(case):
    claim = case["claim"]
    cutoff = stamp(case["as_of"])
    work_start, work_end = stamp(claim["work_start"]), stamp(claim["work_end"])
    if work_start > work_end or work_end > cutoff:
        raise ValueError("invalid claim timeframe")
    lp, ln, sp, sn, excluded, considered = [], [], [], [], [], []
    records = case["records"]
    keys = [(r["record_id"], r["version"]) for r in records]
    if len(keys) != len(set(keys)):
        raise ValueError("duplicate record identity/version")
    for r in records:
        rid = r["record_id"] + "@" + r["version"]
        if r.get("sha256") != digest(r):
            excluded.append([rid, "DIGEST_MISMATCH"]); continue
        if r.get("synthetic") is not True or not all(r.get(k) for k in ("issuer","version","record_id","source_uri","issued_at","retrieved_at")):
            excluded.append([rid, "PROVENANCE_MISSING"]); continue
        issued, retrieved = stamp(r["issued_at"]), stamp(r["retrieved_at"])
        if issued > retrieved:
            excluded.append([rid, "IMPOSSIBLE_CHRONOLOGY"]); continue
        if retrieved > cutoff or issued > cutoff:
            excluded.append([rid, "NOT_AVAILABLE_AT_CUTOFF"]); continue
        p = r["payload"]
        if p.get("practitioner_id") != claim["practitioner_id"]:
            excluded.append([rid, "PRACTITIONER_MISMATCH"]); continue
        if r["type"] == "register":
            if p.get("licence_id") != claim["licence_id"]:
                excluded.append([rid, "LICENCE_ID_MISMATCH"]); continue
            if claim["licence_class"] not in p.get("classes", []):
                excluded.append([rid, "CLASS_NOT_SHOWN"]); continue
            if not (stamp(p["history_from"]) <= work_start <= work_end <= stamp(p["history_until"]) <= issued):
                excluded.append([rid, "HISTORICAL_COVERAGE_INSUFFICIENT"]); continue
            if p["status_for_interval"] == "active":
                lp.append(rid)
            elif p["status_for_interval"] == "inactive":
                ln.append(rid)
            else:
                excluded.append([rid, "STATUS_UNKNOWN"]); continue
            considered.append(rid)
        elif r["type"] in ("row", "project_statement"):
            if p.get("record_attributed") is not True:
                excluded.append([rid, "ATTRIBUTION_UNCONFIRMED"]); continue
            mismatch = next((k for k in ("project_id","building_id","consent_id","work_package_id")
                if p.get(k) != claim[k]), None)
            if mismatch:
                excluded.append([rid, mismatch.upper()+"_MISMATCH"]); continue
            if not (stamp(p["covered_from"]) <= work_start <= work_end <= stamp(p["covered_until"]) <= issued):
                excluded.append([rid, "WORK_INTERVAL_NOT_COVERED"]); continue
            role = p.get("role")
            if role == "supervised" and r["type"] == "row":
                sp.append(rid)
            elif role == "explicitly_denies_supervision" and r["type"] == "project_statement":
                sn.append(rid)
            else:
                excluded.append([rid, "NO_SUPERVISION_ASSERTION"]); continue
            considered.append(rid)
        else:
            excluded.append([rid, "RECORD_TYPE_NOT_PROBATIVE"])
    return {
        "licence": outcome(lp,ln), "supervision": outcome(sp,sn),
        "evidence": {"licence_support":lp,"licence_against":ln,"supervision_support":sp,"supervision_against":sn},
        "excluded":excluded, "considered":considered
    }

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("cases", nargs="?", default=str(Path(__file__).with_name("cases.json")))
    parser.add_argument("--output")
    args = parser.parse_args()
    data = json.loads(Path(args.cases).read_text(encoding="utf-8"))
    ids = [c["id"] for c in data["cases"]]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate case ID")
    results=[]
    for case in data["cases"]:
        try:
            actual = assess(case)
            verdicts = {k:actual[k] for k in ("licence","supervision")}
            reasons = {v for _,v in actual["excluded"]}
            passed = verdicts == case["expected"] and set(case.get("required_exclusions",[])) <= reasons
        except (ValueError, KeyError, TypeError) as exc:
            actual={"error":str(exc)}
            passed=case.get("expected_error")==str(exc) and bool(case.get("expected_error"))
        results.append({"id":case["id"],"pass":passed,"expected":case["expected"],"actual":actual})
        print(f'{case["id"]}: {"PASS" if passed else "FAIL"}  {actual.get("licence","ERROR")} / {actual.get("supervision","ERROR")}')
    report={"total":len(results),"passed":sum(r["pass"] for r in results),"results":results}
    if args.output:
        Path(args.output).write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(f'{report["passed"]}/{report["total"]} passed')
    return int(report["passed"] != report["total"])

if __name__ == "__main__":
    sys.exit(main())
