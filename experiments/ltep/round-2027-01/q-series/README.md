# LTEP January 2027 candidate Q-series: preservation with a missing original

**Status:** separate author-side experimental candidate supplement, not submitted to the round, not adopted, not a VAP or SCITT conformance test. Parent: [gap-series revision fdfe8dae](https://github.com/veritaschain/vap-spec/tree/fdfe8dae51ff81fbdda3c42f946300bcd69eb630/experiments/ltep/round-2027-01/gap-series). Base round: [c02578c6](https://github.com/veritaschain/vap-spec/tree/c02578c6a1c601fd6cb6fb7ef1f201f02c4ed69a/experiments/ltep/round-2027-01). The base R/M and gap-series inputs, runners, expectations, and reports are unchanged. Do not combine their counts with Q as if a round submission had changed.

## Matched cases (only these two execute)

Both are new, original synthetic fixtures under **LTEP-ROUND-2027-01-Q-v0**. No external attachment, private correspondence, real certificates, real keys, or personal identity is included. The keys are deterministic public test keys and MUST NOT be reused outside this lab.

| Case | Original absent before sealing stored pack | Stored item keys | Item keys in caller policy and authenticated history | Historical authorization | Current admissibility | Preservation |
|---|---|---:|---:|---|---|---|
| Q01-absent | ExecutionReceipt | 12/13 | 13/13 | INDETERMINATE | INDETERMINATE | INDETERMINATE |
| Q02-absent | CertificateStatus | 12/13 | 13/13 | INDETERMINATE | INDETERMINATE | VALID |

In both, the actual signed first proof binds the stored pack and the signed renewal binds that proof and pack. That does not prove an absent original. H and C have a stipulated full-original prerequisite in this bounded contract; it is unresolved in both cases. This lab does not adjudicate real authorization. S assesses uninterrupted protection of the selected stored package route through K only.

## Input and byte contract

- The caller pins `fixtures/context.json` separately: it supplies the fixed 14-role original inventory, eight deadline-bearing roles, 13 item keys, trusted laboratory keys, key/algorithm/hash deadlines, K, and route. The authenticated history independently lists all 13 item keys and their key deadlines. The complete template uses 13 distinct item keys (Document and CMS share one). The two cases omit different originals with distinct keys. Common original envelopes are identical; pack digest, first proof and renewal are necessarily resealed.
- The eight deadline-bearing roles are Certificate, OrganizationAuthorization, OperationPermit, ExecutionReceipt, ExecutionBindingEvidence, OrganizationDelegationPath, OrganizationApprovalSet, OrganizationDelegationStatus. The other six roles are Document, RegistrationAuthorization, SIM, SignaturePolicy, CertificateStatus and CMS. This role-based rule is specific to this test contract; absence outside the eight is not sufficient for VALID in general.
- An envelope is an object with `keyId`, exact UTF-8 `signedText` and canonical Base64 Ed25519 `signature`. Verify using the DER SPKI hex of the pinned key. Parse only the signed text after signature verification. All envelope signatures, including nested certificate assertions, are real Ed25519 signatures, but the certificate assertions are deliberately **synthetic signed JSON**, not X.509 certificates or CMS objects.
- The SHA-256 pack binding is over UTF-8 compact JavaScript JSON of the array of triples `[keyId, signedText, signature]`, in ascending ASCII role order. The first proof binds that digest; the renewal binds both that digest and the hash of the singleton first-proof triple array. The route and expected signing roles must match. No implicit JSON reserialization of signed text.
- A deadline-bearing original embeds a separate signed certificate assertion naming the item signing key and SPKI, synthetic serial, notBefore and notAfter. The receipt's assertion appears only within its original. Same-key lookup in policy or history cannot supply that assertion; history contains key facts, not certificate expiry. The comparison therefore deliberately does not derive a deadline from a partial list of required items.
- Relative integer milliseconds: `P=19999+1=20000`, renewal upper bound `R=59999+1=60000`, `K=90000`. Key-only minimum (including the applicable first-proof and context keys) is 110000. Algorithm and hash limits are 120000 and 115000 respectively. Required-item certificate assertions expire at 70000 except the receipt at 68000. Terminal protection deadline is 100000, derived from the selected renewal key and configured algorithm/hash limits. Under this lab's explicit strict bounds require P < first deadline, P <= R < first deadline, R <= K < terminal deadline. The exact initial-deadline equality rule is a local convention, not an externally adopted decision.

For Q01, the first deadline is **not derivable** (null), and S is INDETERMINATE with reference reason `ORG_HISTORY_PROOF_UNAVAILABLE`, not a VAP reason allocation. For Q02, the first deadline derives as 68000; the timely renewal and terminal deadline satisfy the stipulated route through K. S is VALID with local reason `DESIGNATED_ROUTE_PROTECTED`. Both stored pack bindings independently match. A valid signature is not itself proof of historical authority or continuous protection.

## Unresolved (not runnable, not scored)

See [pending.json](pending.json). Q01-early-copy, Q01-late-copy, Q02-early-copy, Q02-late-copy are HOLD with null preservation expectations. Admission of independently authenticated external copies and their effect on S remain undecided. No alternate-evidence fixture or policy is introduced; an external-copy input is explicitly unsupported. Null HOLD is not an executed INDETERMINATE verdict.

## Reproduce offline

Node.js 24, standard library only. From this directory:

```sh
sha256sum -c SHA256SUMS
node run.mjs > /tmp/ltep-q-result.json
cmp local-results.json /tmp/ltep-q-result.json
node --test test.mjs
python3 openssl-check.py
# optional generation to a new directory:
node generate.mjs /tmp/ltep-q-new
cmp fixtures/context.json /tmp/ltep-q-new/context.json
cmp fixtures/vectors.json /tmp/ltep-q-new/vectors.json
```

Evaluate a single fixture without accessing the oracle or generator:

```sh
node verify.mjs fixtures/vectors.json fixtures/context.json Q01-absent
```

The batch runner loads the oracle separately after evaluation: 0 means matched, 1 means a scored divergence, 2 means execution failure. The individual verifier gives an error on unsupported contexts, malformed inputs, rejected signature checks, or outside-scope cases, not an evidence verdict. A correctly authenticated proof for different stored bytes makes the tested route binding and S INVALID. This is a narrow, fixed-template interpreter, not a generic security parser. It does not define a general precedence rule for simultaneous defects.

## Author-side validation

Node.js v24.24.0, OpenSSL 3.5.10, Python 3.12.16.

| Check | Result |
|---|---:|
| Separately scored H/C/S outcomes | 6/6 matched |
| All report field assertions, including those 6 claims | 30/30 matched |
| Node test cases (including regeneration and mutation tests) | 12/12 passed |
| Deliberate faulty decision rules executed and detected | 2/2 |
| Distinct exact-byte envelope signatures verified using OpenSSL | 27/27 |
| Held cases executed | 0/4 |

The two mutation tests execute altered copies of the verifier: (1) omit the missing-required-item gate and derive a deadline from the remaining certificates and key policy; Q01 then incorrectly passes S; (2) make every original required for S; Q02 then incorrectly returns INDETERMINATE. A crash is not counted as a kill. The tests also reject tampered exact bytes, mismatched proof bindings and incomplete key history, and regenerate the fixture bytes. See [local-results.json](local-results.json). The OpenSSL check verifies exact signatures only, not the decision semantics. Generator, verifier and oracle are author-side AI-assisted work, not independent implementation or third-party reproduction.

No VAP requirement, normative reason code, full PKIX/CMS/ERS/RFC 3161 verification, real-world evidence custody, or trusted external time is asserted. The VAP v1.2 Draft 3 shared assurance requirements INT-006–008 do not establish this particular mandatory-original set or deadline rule. M01/M02's compromise and rollover cases are not repeated.
