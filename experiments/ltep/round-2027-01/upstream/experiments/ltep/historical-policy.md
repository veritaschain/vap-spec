# LTEP-HIST-LAB-v0 — bounded historical policy and local PKI observations

**Status:** first-party, AI-assisted, unadopted laboratory follow-up to
Draft PR #100, baseline `8cf7e845c1feac5850aa84f0213b681398a55459`.
This note is not normative, a deployed verifier, a full PKIX historical
validation procedure or an independently reproduced conformance test.
The existing E/T/P/G experiment sources and fixtures remain unchanged.

## 1. Distinguish the historical questions

Cryptographic verification of a signature, the authority of a key,
certificate validity/status at a relevant historical epoch, existence of
the exact signed bytes before loss of protection, and the continuity of
subsequent protection are separate questions. A prohibition on *new use*
need not invalidate an otherwise established historical claim. A fresh
valid signature or timestamp does not repair a historical gap.

The H-series evaluates synthetic facts already supplied by an independently
selected fixture policy. It does not authenticate the facts or discover a
compromise. A closed possible-time interval is supplied; an absent endpoint
is unbounded. In this model v1 applies before day 100 and v2 from day 100.
The time basis must be appropriate to the policy claim; an anchor's upper
bound alone is not a signing-time lower bound. A bound wholly before the
cutover establishes the old policy only under the fixture's unbounded
earlier v1 interval. A straddling interval leaves policy selection unresolved.

The continuity check requires an independently established upper bound
strictly before the relevant earliest-loss bound, exact binding and
authority. The strict inequality is a conservative experiment choice,
not a new VAP requirement. A bound at or after the deadline, or an unknown
cutoff, does not prove a timely transition; it is not by itself proof of
an actual violation or forgery. A suspect TSA's own time assertion cannot
establish pre-compromise existence. Missing facts give INDETERMINATE;
demonstrated contradictions give INVALID. Combine required checks of
the named claim with INVALID > INDETERMINATE > VALID.

A fixed ordered sequence of one or two expected edges is modeled using
fact tuples. It checks the required count, timing, supplied binding and
authority outcomes and terminal result. It is not a general renewal
graph/path evaluator and does not infer edge identities or dependencies
from a pack. Equivalent independently supported historical routes are
outside this implementation. Direct historical validation is modeled
separately from restrictions on new signatures.

## 2. Real local certificate/CRL experiment

The X-series constructs a local Ed25519 CA, a directly issued signer
certificate, a separate wrong root, signed CRLs and an actual message
signature. Date values are synthetic UTC days from 2026-01-01; keys
and signature bytes are newly generated during each run. No independent
TSA or other external service is contacted.

| Day | Fixture event |
| --- | --- |
| -10 | Signer certificate starts |
| 0 | Earlier empty CRL issued, nextUpdate day 90 |
| 50 | Original-epoch path and earlier CRL check |
| 80 | Later-reported invalidityDate |
| 85 | Earlier CRL still accepts |
| 100 | Earlier CRL is stale |
| 120 | Revocation processed; later CRL issued, nextUpdate day 180 |
| 150 | Later CRL rejects revoked signer |
| 200 | Signer certificate expires |
| 220 | Path evaluation rejects expired signer |

The actual later CRL contains keyCompromise, revocationDate day 120
and invalidityDate day 80. The runner verifies the CRL's signature and
reads those two extension/date values separately. OpenSSL verifies at
explicit evaluation epochs, with selected root, no default trust stores
and, where specified, a selected CRL. The negative wrong-root and
wrong-CRL-signer cases are actual rejection observations.

This illustrates why an earlier successful path check cannot settle
retrospective authority: day 85 is before revocation processing but
after the later-reported invalidity date. It does not demonstrate an
actual compromised key. The message signature is generated at execution
time; its assumed historical existence bounds (days 79/85) are model
inputs in X10/X11, not authentic backdated timestamps. RFC 5280 §5.3.2
describes invalidityDate as the known or suspected date of compromise or
invalidation, not necessarily a proven exact compromise instant.

RFC 3161 §4 discusses loss of trust after TSA key compromise and the
value of independent evidence. RFC 4998 §§1.2, 5.2–5.3 discusses renewal
before relevant cryptographic protection loses acceptability. The lab's
conservative earliest-loss facts and policy decisions are illustrative;
the RFCs do not define this lab's verdict vocabulary or policy format.

## 3. Executed outcomes

All 40 explicit expectations matched in the recorded local run:

| Family | Scope | Count |
| --- | --- | ---: |
| H01–H06, H24, H28 | Policy selection, trust, uncertainty, contradictory bounds | 8 |
| H07–H12 | Historical authority and compromise bounds | 6 |
| H13, H26–H27 | Separate new-use restriction and historical claim | 3 |
| H14–H23, H25 | Fixed-path transitions, authority, coverage, timing and terminal proof | 11 |
| X01–X09, X12 | Actual local path/CRL operations, including date observation | 10 |
| X10–X11 | Model applied to synthetic bounds around extracted invalidityDate | 2 |

The totals are 6 VALID, 8 INVALID, 16 INDETERMINATE, 3 ACCEPTED,
6 REJECTED and 1 OBSERVED. ACCEPTED/REJECTED describe OpenSSL or CRL
signature checks, not P1 verdicts about a complete historical claim.
The 40 cases are not independent conformance tests. See
[local execution record](historical-run-2026-12-05.json) for the observed
results, commands, exit codes, source and public output digests.

## 4. Reproduce

Use Python 3.13, cryptography 50.0.2 and OpenSSL with Ed25519 PKIX
support. The 5 December recorded run used cryptography 46.0.4 and local
OpenSSL 3.5.5; see the [dependency update note](dependency-update-2026-12-07.md).
From the repository root:

```sh
python -m pip install cryptography==50.0.2
python experiments/ltep/historical_policy.py /tmp/ltep-historical
```

Use a nonexistent output directory; do not run under Python -O.
Keys and public certificate/CRL bytes are randomized across runs.
The runner compares all outputs with
[historical_expected.json](historical_expected.json), and emits only
public synthetic evidence, observations and SHA-256 hashes.
The exact local export ZIP was manifest-checked and delivered separately,
not committed. Its SHA-256 is
`02426df0f17be8e65c2b981d652d5edeca2156ec870ae5b249e28195e40d2fff`.
CI creates a fresh public artifact and checks its file digest manifest.
No private key files are exported.

## 5. Limits and review work

- This is a separate experiment; it does not upgrade the integrated
  G0–G3 verifier to accept expired/revoked historical certificates.
- It does not reconstruct complete historical trust stores, certification
  paths, CRL distributions/delta CRLs, OCSP, revocation evidence
  publication times, trust-list history or algorithm-policy authority.
- No trusted existence proof, actual cryptographic break, real-time
  compromise discovery, alternative path search, remote TSA/SCITT
  interoperability, or independent implementation is established.
- No normative policy or status mapping is adopted. Historical
  certificate status and P1 aggregation still require review. In
  particular, do not translate every OpenSSL path rejection into a
  historical INVALID verdict: missing or unestablished prerequisites may
  leave a claim INDETERMINATE.
- Next investigate independently selected external proof material and
  evidence-bearing historical policy inputs, then integrate only after
  their authority and byte bindings are defined.

References: [RFC 5280 §5.3.2 and §6](https://www.rfc-editor.org/rfc/rfc5280.html),
[RFC 3161 §4](https://www.rfc-editor.org/rfc/rfc3161.html),
[RFC 4998 §§1.2, 5.2–5.3](https://www.rfc-editor.org/rfc/rfc4998.html),
[P1 and R6–R8](../../proposals/CHANGE-002-CANDIDATES.md),
[P13](../../proposals/anchor-statement-candidates/README.md),
[LTEP](../../proposals/ltep/README.md).
