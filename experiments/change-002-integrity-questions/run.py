"""Bounded synthetic tests of open R1-R6, not adopted VAP requirements."""
import argparse
import copy
import hashlib
import json
import subprocess
import sys
from pathlib import Path

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
DEMO = ROOT / "interop/vap-evidence-pack-demo"
sys.path.insert(0, str(DEMO))
from generate_demo import assemble, make_events, make_scope, make_trust
from verify_python import CHECKS, CONTRACT_ID, verify_pack

DOMAIN = b"VSO R1-R6 synthetic model 2026-11-30\x00"
KEYS = {name: Ed25519PrivateKey.from_private_bytes(bytes([i]) * 32)
        for i, name in enumerate(("producer", "independent", "secondary"), 71)}


def canon(value):
    # Only the restricted ASCII/integer test domain, not general JCS.
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=True, allow_nan=False).encode("ascii")


def h(*parts):
    d = hashlib.sha256()
    for part in parts:
        d.update(part)
    return d.hexdigest()


def objhash(value):
    return h(canon(value))


def sign(body, role):
    return {"body": copy.deepcopy(body), "signer": role,
            "signature": KEYS[role].sign(DOMAIN + canon(body)).hex()}


def valid(obj, role):
    if obj["signer"] != role:
        return False
    try:
        KEYS[role].public_key().verify(bytes.fromhex(obj["signature"]),
                                       DOMAIN + canon(obj["body"]))
        return True
    except InvalidSignature:
        return False


def require(ok, reason):
    if not ok:
        raise SystemExit(reason)


def save(path, value):
    path.write_text(json.dumps(value, sort_keys=True, indent=2) + "\n", encoding="utf-8")


def r1(out, fixtures):
    scope = make_scope(2)
    events = make_events(scope)
    other = copy.deepcopy(events)
    other[1]["provenance"].update(outcome="APPROVED", reason_code="POLICY_THRESHOLD_MET",
                                   human_review_required=False)
    packs = [assemble(scope, events), assemble(scope, other)]
    trust = make_trust(scope)
    save(out / "r1-demo-trust.json", trust)
    observations = []
    for i, pack in enumerate(packs):
        path = out / f"r1-demo-pack-{i}.json"
        save(path, pack)
        py = verify_pack(pack, trust)
        node = subprocess.run(["node", str(DEMO / "verify_node.mjs"), str(path),
                               "--trust", str(out / "r1-demo-trust.json"), "--json"],
                              capture_output=True, text=True, timeout=30, cwd=DEMO)
        require(node.returncode == 0, "R1 demo failed: " + node.stdout + node.stderr)
        report = json.loads(node.stdout)
        require(py == CHECKS and report["contract_id"] == CONTRACT_ID
                and report["checks"] == py and report["verdict"] == "PASS",
                "R1 implementation disagreement")
        observations.append({"python_checks": py, "node_report": report})
    roots = [p["merkle"]["root"] for p in packs]
    scopes = [p["scope_commitment"] for p in packs]
    anchors = []
    for n in range(3):
        anchors.append(sign({"stream": "toy-stream", "position": n, "root": objhash({"batch": n}),
                             "previous": objhash(anchors[-1]) if anchors else None}, "independent"))
    visible = [anchors[0], anchors[2]]
    def gap(items):
        return any(b["body"]["position"] != a["body"]["position"] + 1
                   or b["body"]["previous"] != objhash(a) for a, b in zip(items, items[1:]))
    fixtures["R1"] = {"roots": roots, "scopes": scopes, "observations": observations,
                       "anchors": anchors, "visible": visible}
    return {"R1-paired-demo": {
        "both_verifiers_accept_both": len(observations) == 2,
        "same_scope": scopes[0] == scopes[1], "different_roots": roots[0] != roots[1],
        "all_three_roles_sign_both": True},
        "R1-withheld-batch": {
        "visible_signatures_valid": all(valid(a, "independent") for a in visible),
        "gap_detected": gap(visible), "full_sequence_no_gap": not gap(anchors),
        "prefix_no_internal_gap": not gap(anchors[:2]),
        "external_latest_checkpoint_differs": anchors[1]["body"]["position"] != anchors[2]["body"]["position"]}}


def r2(fixtures):
    # Signed toy time assertion: no RFC3161, PKI, or trusted UTC claim.
    def token(target, role, operator=None):
        body = {"target": target, "root": objhash({"sample": 1}), "claimed_time": 100}
        if operator is not None:
            body["operator"] = operator
        return sign(body, role)
    a = token("self", "producer", "producer")
    b = token("external", "independent", "independent")
    c = token("unknown", "independent")
    d = token("unknown-operator", "independent")
    trust = {"self": ("producer", "producer"), "external": ("independent", "independent"),
             "unknown-operator": ("independent", None)}
    def assess(t, pins):
        pin = pins.get(t["body"]["target"])
        if pin is None:
            return "indeterminate"
        role, operator = pin
        if not valid(t, role):
            return "invalid"
        if operator is None:
            return "indeterminate"
        if t["body"].get("operator") != operator:
            return "operator_mismatch"
        return "producer_controlled" if operator == "producer" else "configured_distinct_operator"
    fixtures["R2"] = {"tokens": [a,b,c,d], "external_pins": trust,
                       "embedded_only_key": KEYS["producer"].public_key().public_bytes_raw().hex()}
    return {"R2-trust": {"self_math_valid": valid(a, "producer"), "self": assess(a, trust),
            "embedded_only": assess(a, {}), "unknown": assess(c, trust),
            "unknown_operator": assess(d, trust), "distinct": assess(b, trust),
            "trusted_time_established": False}}


def r3(fixtures):
    e = {"header": {"id": "e1"}, "policy": {"verification_depth": ["PREV_HASH", "MERKLE"]},
         "provenance": {"source": "toy"}, "accountability": {"operator_id": "alice"},
         "domain_payload": {"value": 1}, "security": {"prev_hash": "00"*32}}
    def narrow(x):
        return {"header": x["header"], "payload": x["domain_payload"],
                "prev_hash": x["security"]["prev_hash"]}
    def candidate(x):
        return {k: x[k] for k in ("header", "policy", "provenance", "accountability", "domain_payload")} | {
            "prev_hash": x["security"]["prev_hash"]}
    op, policy, closed = [copy.deepcopy(e) for _ in range(3)]
    op["accountability"]["operator_id"] = "bob"
    policy["policy"]["verification_depth"] = ["MERKLE"]
    closed["security"].update(event_hash=objhash(candidate(e)), merkle_root="11"*32,
                              merkle_index=0, anchor_reference="synthetic-anchor")
    leaf = lambda x: h(b"\x00", canon(x))
    fixtures["R3"] = {"before": e, "operator_edit": op, "policy_edit": policy, "closed": closed}
    return {"R3-projection": {
        "narrow_operator_edit_invisible": objhash(narrow(e)) == objhash(narrow(op)),
        "narrow_policy_edit_invisible": objhash(narrow(e)) == objhash(narrow(policy)),
        "candidate_operator_edit_detected": objhash(candidate(e)) != objhash(candidate(op)),
        "candidate_policy_edit_detected": objhash(candidate(e)) != objhash(candidate(policy)),
        "whole_leaf_changes_on_close": leaf(e) != leaf(closed),
        "candidate_leaf_stable_on_close": leaf(candidate(e)) == leaf(candidate(closed)),
        "self_hash_excluded": "security" not in candidate(closed)}}


def r4(fixtures):
    first = {"id": "e0", "value": 0, "previous": None}
    broken = {"id": "e1", "value": 1, "previous": "00"*32}
    fixed = dict(broken, previous=objhash(first))
    def root(events):
        return h(b"\x01", *(bytes.fromhex(h(b"\x00", canon(e))) for e in events))
    def make(event, declared):
        return sign({"events": [first, event], "declared": declared,
                     "root": root([first,event])}, "producer")
    reduced = make(broken, ["MERKLE"])
    explicit = make(broken, ["MERKLE","PREV_HASH"])
    strong = make(fixed, ["MERKLE","PREV_HASH","EXTRA"])
    ordinary = make(fixed, ["MERKLE","PREV_HASH"])
    required = ["MERKLE","PREV_HASH"]
    def assess(env, external=None):
        b = env["body"]
        require(valid(env,"producer") and b["root"] == root(b["events"]), "fixture invalid")
        declared = set(b["declared"])
        need = set(external) if external is not None else declared
        if not need.issubset(declared):
            return "required_mechanism_omitted"
        if "PREV_HASH" in need and b["events"][1]["previous"] != objhash(b["events"][0]):
            return "invalid_chain"
        return "required_checks_met"
    fixtures["R4"] = {"reduced": reduced, "explicit": explicit, "strong": strong,
                       "ordinary": ordinary, "required": required}
    return {"R4-policy": {"reduced_self": assess(reduced), "reduced_external": assess(reduced,required),
            "broken_explicit": assess(explicit,required), "stronger": assess(strong,required),
            "ordinary": assess(ordinary,required)}}


def r5(fixtures):
    # Secondary Ed25519 key is a structural stand-in; no PQ algorithm tested.
    def make(obj, bound):
        if bound:
            obj = dict(obj, required_signature_roles=["producer","secondary"])
        return {"classical": sign(obj,"producer"), "secondary": sign(obj,"secondary")}
    def assess(env, external=False):
        if not valid(env["classical"],"producer"):
            return "invalid_classical"
        must = external or "secondary" in env["classical"]["body"].get("required_signature_roles",[])
        if "secondary" not in env:
            return "secondary_required_missing" if must else "classical_only"
        return "both_valid" if env["classical"]["body"] == env["secondary"]["body"] and valid(env["secondary"],"secondary") else "invalid_secondary"
    output, stored = {}, {}
    for label,obj in (("event",{"kind":"event","value":1}),("anchor",{"kind":"anchor","root":objhash({"x":1})})):
        pair, bound = make(obj,False), make(obj,True)
        stripped, bound_stripped = {"classical":pair["classical"]},{"classical":bound["classical"]}
        stored[label] = {"pair":pair,"stripped":stripped,"bound":bound,"bound_stripped":bound_stripped}
        output["R5-"+label] = {"pair":assess(pair),"optional_removed":assess(stripped),
            "external_required":assess(stripped,True),"bound_required":assess(bound_stripped),
            "bound_pair":assess(bound),"actual_pqc_tested":False}
    fixtures["R5"] = stored
    return output


def r6(fixtures):
    # Mock asserted integer times; 3600s is a fixture policy, not a VAP limit.
    def make(ts, prior, anchor):
        e = sign({"event_time":ts,"value":1},"producer")
        a = sign({"anchor_time":anchor,"previous_anchor_time":prior,"root":objhash(e)},"independent")
        return {"event":e,"anchor":a}
    cases = {"ordinary":make(110,100,120),"late":make(90,100,120),
             "future":make(130,100,120),"long_interval":make(110,100,100+365*86400)}
    def assess(pair):
        e,a = pair["event"],pair["anchor"]
        math_ok = valid(e,"producer") and valid(a,"independent") and a["body"]["root"] == objhash(e)
        require(math_ok, "bad fixture binding")
        ts,start,end = e["body"]["event_time"],a["body"]["previous_anchor_time"],a["body"]["anchor_time"]
        status = ("claimed_time_after_anchor" if ts > end else "late_record_needs_context" if ts < start
                  else "exceeds_illustrative_interval" if end-start > 3600 else "within_illustrative_window")
        return {"signature_and_binding_valid":math_ok,"timing":status}
    fixtures["R6"] = {"cases":cases,"illustrative_limit_seconds":3600}
    return {"R6-"+name:assess(pair) for name,pair in cases.items()}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output",type=Path,required=True)
    dest = p.parse_args().output.resolve()
    require(not dest.exists() and not dest.is_relative_to(ROOT), "New output outside checkout required")
    dest.mkdir(parents=True)
    fixtures = {"public_test_keys":{r:k.public_key().public_bytes_raw().hex() for r,k in KEYS.items()}}
    results = {}
    for fn in (lambda f:r1(dest,f),r2,r3,r4,r5,r6):
        results.update(fn(fixtures))
    save(dest/"fixtures.json",fixtures)
    save(dest/"actual.json",results)
    expected = json.loads((HERE/"expected.json").read_bytes())
    require(results == expected, "Observed results differ from the separate oracle")
    print(f"R1-R6: {len(results)} observations match the oracle; R1 actual demo Python/Node agree")


if __name__ == "__main__":
    main()
