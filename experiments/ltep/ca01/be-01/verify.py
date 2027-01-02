#!/usr/bin/env python3
"""Optional checker for BE-01. Verifies signatures and digest references.

Usage: python3 verify.py            (run from the package directory)
Requires: pip install cryptography
It draws no conclusion about any set.
"""
import base64, glob, hashlib, json, sys
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey


def canonical(record):
    body = {k: v for k, v in record.items() if k != "signature"}
    return json.dumps(body, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()


keys = json.load(open("keys.json", encoding="utf-8"))["keys"]
sigs = refs = 0
for path in sorted(glob.glob("sets/S*.json")):
    doc = json.load(open(path, encoding="utf-8"))
    digests = {hashlib.sha256(canonical(r)).hexdigest(): r["record_id"] for r in doc["records"]}
    for r in doc["records"]:
        pub = Ed25519PublicKey.from_public_bytes(base64.b64decode(keys[r["source"]]["public_key_b64"]))
        pub.verify(base64.b64decode(r["signature"]), canonical(r))
        sigs += 1
        ref = r.get("decision_ref")
        if ref:
            if ref["record_sha256"] not in digests:
                sys.exit(f"{path}: {r['record_id']} cites a record that is not in the set")
            refs += 1
        for c in r.get("covers", []):
            if digests.get(c["record_sha256"]) != c["record_id"]:
                sys.exit(f"{path}: {r['record_id']} receipt does not match {c['record_id']}")
            refs += 1
print(f"signatures verified: {sigs}")
print(f"digest references matched: {refs}")
