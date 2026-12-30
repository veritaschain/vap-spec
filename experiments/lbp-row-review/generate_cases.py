#!/usr/bin/env python3
"""Deterministically regenerate exclusively fictional fixtures."""
from copy import deepcopy
from pathlib import Path
import json
from verify import digest, S,U,C,X

def date(day, hour="12:00:00"):
    return f"2026-05-{day:02}T{hour}+12:00"

claim={"practitioner_id":"SYN-P-17","licence_id":"SYN-L-17","licence_class":"carpentry",
       "project_id":"SYN-J-101","building_id":"SYN-B-101-A","consent_id":"SYN-BC-101",
       "work_package_id":"SYN-W-FRAMING-A","work_start":date(10,"08:00:00"),"work_end":date(12,"17:00:00")}

def record(rid, kind, issuer, issued, received, payload, version="v1"):
    r={"synthetic":True,"record_id":rid,"type":kind,"issuer":issuer,
       "source_uri":"urn:synthetic:vap:mbie:"+rid,"version":version,"issued_at":issued,
       "retrieved_at":received,"payload":payload}
    r["sha256"]=digest(r);return r

reg=record("REG-L17","register","SYN-REGISTRY",date(13),date(13),{
    "practitioner_id":claim["practitioner_id"],"licence_id":claim["licence_id"],
    "classes":["carpentry"],"history_from":date(1,"00:00:00"),"history_until":date(12,"23:59:59"),
    "status_for_interval":"active"})
row=record("ROW-101","row","SYN-P-17",date(13),date(14),{
    **{k:claim[k] for k in ("practitioner_id","project_id","building_id","consent_id","work_package_id")},
    "covered_from":claim["work_start"],"covered_until":claim["work_end"],
    "role":"supervised","record_attributed":True})

def change(r, **payload):
    r=deepcopy(r);r["payload"].update(payload);r["sha256"]=digest(r);return r

def meta(r, **fields):
    r=deepcopy(r);r.update(fields);r["sha256"]=digest(r);return r

denial=record("STMT-101","project_statement","SYN-P-17",date(14),date(14,"16:00:00"),{
    **row["payload"],"role":"explicitly_denies_supervision"})
late=meta(row, retrieved_at=date(18),issued_at=date(17),version="v2")
tampered=deepcopy(row);tampered["payload"]["role"]="carried_out" # keep old hash
cases=[]
def case(n,ja,en,records,lic,superv,reason=(),as_of=None,expected_error=None):
    d={"id":f"VAP-NZ-LBP-{n:02}","case_ja":ja,"case_en":en,"as_of":as_of or date(15),
       "claim":deepcopy(claim),"records":deepcopy(records),"expected":{"licence":lic,"supervision":superv},
       "required_exclusions":list(reason)}
    if expected_error:
        d["expected_error"]=expected_error
        d["expected"]={"licence":None,"supervision":None}
    cases.append(d)

case(1,"資格と当該工事・区画・工程に一致するRoW","Licence and exactly matched RoW",[reg,row],S,S)
case(2,"免許登録のみ、RoW未取得","Register only; RoW unavailable",[reg],S,U)
case(3,"RoWの工事IDが異なる","Different project ID",[reg,change(row,project_id="SYN-J-999")],S,U,["PROJECT_ID_MISMATCH"])
case(4,"同一工事だが別棟","Same project, different building",[reg,change(row,building_id="SYN-B-101-B")],S,U,["BUILDING_ID_MISMATCH"])
case(5,"同じ建物でも別の建築同意番号","Different consent ID",[reg,change(row,consent_id="SYN-BC-102")],S,U,["CONSENT_ID_MISMATCH"])
case(6,"同一現場の別工程","Different work package at same building",[reg,change(row,work_package_id="SYN-W-ROOFING")],S,U,["WORK_PACKAGE_ID_MISMATCH"])
case(7,"別人のRoW","RoW of another practitioner",[reg,change(row,practitioner_id="SYN-P-18")],S,U,["PRACTITIONER_MISMATCH"])
case(8,"施工したとの記録のみ","Carried out, not an affirmative supervision statement",[reg,change(row,role="carried_out")],S,U,["NO_SUPERVISION_ASSERTION"])
case(9,"作成者の帰属未確認","RoW attribution not established",[reg,change(row,record_attributed=False)],S,U,["ATTRIBUTION_UNCONFIRMED"])
case(10,"後日入手RoW・初回判定","Later retrieved RoW, original assessment",[reg,late],S,U,["NOT_AVAILABLE_AT_CUTOFF"],date(15))
case(11,"後日入手RoW・再評価","Same later RoW, later reassessment",[reg,late],S,S,as_of=date(19))
case(12,"RoWは一致、免許履歴未取得","Matching RoW, no licence history",[row],U,S)
case(13,"当時の免許非有効が明記、RoWは一致","Explicit inactive historical licence; matched RoW",[change(reg,status_for_interval="inactive"),row],C,S)
case(14,"現時点の台帳しかない","Register does not cover claimed work interval",[change(reg,history_from=date(12,"18:00:00")),row],U,S,["HISTORICAL_COVERAGE_INSUFFICIENT"])
case(15,"免許種別が違う、RoW一致","Unmatched licence class; matched RoW",[change(reg,classes=["roofing"]),row],U,S,["CLASS_NOT_SHOWN"])
case(16,"RoWと監督否定の明示記録が競合","Conflicting RoW and explicit project statement",[reg,row,denial],S,X)
case(17,"当該監督の明示的否定のみ","Explicit project-specific denial only",[reg,denial],S,C)
case(18,"工程期間の一部しかカバーしない","RoW covers only part of claimed interval",[reg,change(row,covered_until=date(11,"17:00:00"))],S,U,["WORK_INTERVAL_NOT_COVERED"])
case(19,"RoW改変・保存ハッシュ不一致","Modified RoW with stale digest",[reg,tampered],S,U,["DIGEST_MISMATCH"])
case(20,"登録番号不一致・同一人物","Wrong licence ID; matched RoW",[change(reg,licence_id="SYN-L-999"),row],U,S,["LICENCE_ID_MISMATCH"])
case(21,"出典版の欠落","Missing version provenance on RoW",[reg,meta(row,version="")],S,U,["PROVENANCE_MISSING"])
case(22,"同一RoW版の重複","Duplicate record identity/version",[reg,row,row],S,U,expected_error="duplicate record identity/version")
planned=record("CONSENT-101","consent_application","SYN-BCA",date(9),date(9),{**row["payload"],"role":"planned_supervisor"})
ccc=record("CCC-101","completion_certificate","SYN-BCA",date(14),date(14),{**row["payload"],"role":"not_recorded"})
case(23,"申請書に予定監督者として記載","Named as proposed supervisor in consent application",[reg,planned],S,U,["RECORD_TYPE_NOT_PROBATIVE"])
case(24,"完成証明書のみ・個別監督の記載なし","Completion certificate with no specific supervision assertion",[reg,ccc],S,U,["RECORD_TYPE_NOT_PROBATIVE"])
# In case 22, expected_error controls; no classification is expected.
data={"schema":"vso.synthetic.lbp-claim-evidence.v0.1","synthetic":True,
      "note":"All records and identifiers are fictional. Values are exercise conventions, not normative VAP predicates or legal conclusions.",
      "cases":cases}
Path(__file__).with_name("cases.json").write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
