# LTEP-HISTORY-INTEGRATED-LAB-v0: historical assessment of a four-generation renewal chain

**Status:** unadopted first-party, AI-assisted fixed laboratory experiment.
**Baseline:** `36dc65d4c5cbb066bb328001e3e36c58406b9147` (draft PR #100).
This is an additional experimental verifier, not a normative VAP format,
general historical PKIX procedure, independent implementation or production
validation. The prior E/T/P/G/H/X experiment sources and recorded outputs
are unchanged.

## 1. Composition and trust boundary

The generator creates a new G0–G3 fixture using the earlier labs' byte
contracts, not a modification of an older signed Evidence Pack.

| Layer | Assessed evidence |
| --- | --- |
| G0 | Exact original event bytes, event leaf signatures, original batch and local RFC 3161 proof A |
| G1 | Proof renewal preserving G0 data/query/response and context; local TSA B |
| G2 | SHA-512 hash-tree renewal over exact originals and previous proof material; local TSA B |
| G3 | Earlier 29-object manifest, Ed25519/ML-DSA-65/SLH-DSA-SHA2-192s, nested ML-DSA COSE_Sign1, local inclusion receipt and local RFC 3161 proof C |
| Assessment snapshot | Separately supplied SHA-512 policy pin, policy-authority public key and signed assessment policy; exact TSA root, leaf and historical/latest CRL pins; role-key pins and policy cutover |
| Observation | Separate policy-selected observer key and signed record binding the exact data/query/response bytes of each generation and an observation interval |

Policy and observer signatures use distinct locally generated Ed25519
keys and separate signature domains. The caller selects the expected
original commitment, evaluation epoch, trust directory and exact policy
file digest. A file pin is checked even if the signing key is missing.
The signed policy binds the observer key digest, the expected prior,
assessment epoch, four policy versions, cutover, SHA-256 loss bound and
the trust-material pins. The observation record binds the exact policy
file digest and prior, and all four proof identities. It cannot be
substituted from a different policy snapshot.

Neither this signed assessment policy nor its observation intervals were
externally established at the earlier token times. They are a separate
synthetic later assessment input. They do not alter the original signed
event or renewal bytes, retroactively authorize a signer, or demonstrate
independently trusted time. The observer and policy key separation is a
cryptographic fixture property, not organizational independence.
The trust directory in the sample is supplied for reproducibility; in
real use, copying roots and keys from the pack cannot establish trust.

## 2. Historical verification procedure

The runner reuses the original byte and G3 binding checks. It does not
take earlier positive verdicts from the pack.

1. Validate the original preimages, batch signature set and Merkle root;
   verify the G1/G2 holder commitments, G3 required signature slots,
   manifest, predecessor, outer signature/binding and local inclusion
   proof using the expected prior and independently selected fixture
   inventory.
2. Authenticate the policy snapshot against the caller's SHA-512 pin and
   public key. Validate actual TSA certificate pins and RFC 3161
   message imprints, request association and timestamp signatures at each
   token's claimed genTime. The claimed genTime alone is not an
   independent existence bound.
3. Check the corresponding historical CA-signed CRL, its pin, signature,
   issuer, interval and direct path at that token epoch. Separately
   validate the pinned latest CA-signed CRL at the assessment epoch and
   extract the keyCompromise entry's invalidityDate and revocationDate.
   A fresh, authenticated empty CRL is a fact within the fixed fixture
   scope, not a general proof of uncompromised keys.
4. Authenticate the distinct observer record and bind its digest to the
   exact timestamp input, query and response of every generation.
   Missing evidence is unresolved; contradictions in pinned material
   or signed bounds are mismatches. Apply the H-series closed-interval
   policy selector to the observer's interval, not an inferred original
   signing-time lower bound. G0–G2 select v1 and G3 selects v2. A bare
   upper bound after cutover does not establish v2.
5. For each of the three fixed edges, check the next generation's
   required binding and available observer bound. If the earlier
   timestamp key is revoked in this lab, the next generation must be
   observed strictly before the earlier key's recorded earliest-loss
   bound. G2 must preserve originals under the stronger hash before the
   separately supplied SHA-256 loss bound. A late or unknown bound does
   not prove forgery but does not establish timely preservation.
6. Evaluate the terminal G3 proof and latest status at the selected
   assessment epoch. A revoked terminal TSA without a successor
   leaves the historical route unresolved. Combine required checks
   with INVALID > INDETERMINATE > VALID. Current expiry/revocation of
   protected earlier generations, and prohibition on new SHA-256 use,
   remain separate diagnostics rather than automatically invalidating
   a historically established route.

The lab deliberately uses RSA direct-CA TSA hierarchies, one complete
pinned CRL per issuer per evaluation, fixed role policy, a fixed
four-generation topology and a strict pre-loss boundary. It does not
implement an arbitrary path or dependency graph, independent policy
discovery, arbitrary certificate chains or fallback historical routes.
The observer's intervals refer to fixture proof observation; they
do not establish event occurrence times or actual signing-time lower
bounds. The accepted historical policy versions and cutoffs are fixture
choices, not VAP requirements or NIST transition deadlines.

## 3. Recorded local execution

[Execution record](history-integration-run-2026-12-05.json) preserves the
environment, exact source hashes, results and public output digests.
All **37/37** explicit J-series expectations matched (1 VALID,
20 INVALID, 16 INDETERMINATE). A public-only invocation also returned
overall VALID. The positive case has 40 named required checks, all
VALID; current-status diagnostics for G0–G2 are INVALID and new
SHA-256 use is INVALID under the fixture policy. G3 remains accepted
under the fixture terminal rule. The local timestamp tokens use
freshly generated keys; the CRL dates and the assessment epoch
400 days after G3 are simulated. The run did not wait 400 days or
experience an actual key compromise.

| Cases | Boundary |
| --- | --- |
| J01 | Historical route after simulated expiry and key loss |
| J02–J10 | Missing or mismatched policy pin, signature, observer key, record and exact proof association |
| J11–J16 | Ambiguous/contradicted cutover, late or boundary-time key preservation, unknown/boundary hash loss |
| J17–J20 | Missing latest CRL, pinned rollback, authenticated stale CRL and wrong root |
| J21–J28 | Original mutation, missing new proof, mismatch despite missing proof, missing required PQ key, altered outer, prior mismatch, wrong observer key and missing old package |
| J29–J36 | Contradictory/invalid observation bounds, pinned but wrongly signed CRL, wrong TSA leaf pin, missing key with pin mismatch, observation after assessment, missing historical CRL, same policy/observer key |
| J37 | Revoked terminal TSA without successor |

These are scoped synthetic regression outcomes, not independent
conformance results. They bring the previously documented 128 E/T/P/G/H/X
case outcomes to 165, including the separate PKI observations; the 18
L-series design questions are not counted as tests. Missing/late proof
and lack of authority do not become affirmative claims of forgery.

## 4. Reproduction

Use Python 3.13, cryptography 50.0.2, Node.js and OpenSSL with ML-DSA and
SLH-DSA support. The 5 December recorded run used cryptography 46.0.4 and
OpenSSL 3.5.5; see the [dependency update note](dependency-update-2026-12-07.md).
Use a nonexistent output directory and do not use Python -O.

```sh
python -m pip install cryptography==50.0.2
python experiments/ltep/historical_integration.py generate /tmp/ltep-history
epoch=$(python -c 'import json; print(json.load(open("/tmp/ltep-history/report.json"))["evaluation_epoch"])')
prior=$(python -c 'import json; print(json.load(open("/tmp/ltep-history/report.json"))["expected_prior"])')
pin=$(python -c 'import json; print(json.load(open("/tmp/ltep-history/report.json"))["policy_pin_sha512"])')
python experiments/ltep/historical_integration.py verify /tmp/ltep-history/pack --trust /tmp/ltep-history/trust --expected-prior "$prior" --attime "$epoch" --policy-pin "$pin"
```

The generator tests an explicit [oracle](history_integration_expected.json),
removes temporary private-key files and performs a public-only
assessment. The separate invocation uses the same implementation and
fixture trust inputs. A dedicated CI job runs the 37 assertions and
a separate public-only invocation; it checks expected results and
produces a fresh public artifact and file digest manifest. Keys/nonces
and times are newly generated and output bytes differ across runs.
No CI or local artifact is a private-key archive.

The separately supplied local public ZIP is 63,770 bytes with SHA-256
`073e4f20e74fb71cc158e998ecc98511ee3c3d0aa0264048ee32f28d769452fb`.
Its 26 listed files have been checked against the embedded SHA-256
manifest; all match. The report in that ZIP lists the 37 expected case
outcomes and positive offline result. This file-integrity check is not
a second cryptographic implementation or an independent-party recheck.
The exact ZIP is not committed.

## 5. Unresolved boundaries

- The policy pin, keys and observer facts are local. No real external
  TSA, SCITT registration/receipt, trusted clock or independent source
  of historical authority is established. Token genTime is a claim,
  and the laboratory observer does not make it a real independent fact.
- The current pinned CRL snapshot assumes trusted selection and
  complete fixture scope. No historical trust-list, OCSP, distribution
  point/delta CRL, arbitrary path validation, publication history,
  proof of actual compromise, or general revocation-reason semantics.
- The four-stage route and required suite are fixed. The model checks
  each required adjacent edge and a separate hash transition, not a
  general alternative-path proof calculus. It assumes the old key and
  hash algorithms can still be executed. No actual break or cryptanalytic
  recovery is simulated. The TSA signatures remain classical RSA.
- The external time field is NOT_ASSESSED. This does not justify an
  unconditional long-term historical verdict outside the fixture.
  Bounded fixture handling must not be presented as a hostile-input
  production verifier.
- The signed assessment snapshot is detached from G3. It authenticates
  the later evaluator's selected context, not a claim that this policy
  or its latest CRL existed at G3. No new P13 field or normative policy
  identifier is assigned. Formal review, independently specified
  fixtures/implementations, external service interoperability and
  historical trust-evidence sourcing remain outstanding.

References: [RFC 5280 §5.3.2, §6](https://www.rfc-editor.org/rfc/rfc5280.html),
[RFC 3161 §4](https://www.rfc-editor.org/rfc/rfc3161.html),
[RFC 4998 §§1.2, 5.2–5.3](https://www.rfc-editor.org/rfc/rfc4998.html),
[historical policy experiment](historical-policy.md),
[integrated G0–G3 experiment](integrated-chain.md),
[P13](../../proposals/anchor-statement-candidates/README.md),
[LTEP](../../proposals/ltep/README.md).
