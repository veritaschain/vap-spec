# LTEP-LAB-v0 — bounded byte-contract experiment

**Status:** experimental, unadopted, first-party AI-assisted work. No formal
proposal identifier, release target, profile registration or conformance claim.
**Baseline:** P13 revision 0.2 / R7 LTEP design on draft PR #100 at
`bcba603b3aa7fc4bd2b0f9644ed5666fb0488f02` (PR #100 was merged into `main` on
5 December 2026 as `2253c9f`). This is a local research contract only.
**License:** CC BY 4.0 for this note; the code is experimental research material.

The experiment investigates whether explicitly framed commitments bind the
statement, complete declared signature set, original byte objects and prior
proof bytes. It models a policy cutoff and scope supplied by the verifier.
It does not decide the unresolved VAP byte contract or implement the full
[LTEP design](../../proposals/ltep/README.md).

For a worked audit question about the timing of one model release approval, see the
[LTEP-CA01 synthetic change approval and blank review worksheet](ca01/README.md).

## 1. Exact experimental byte rules

All JSON inputs here are locally constructed objects, arrays, null and
printable ASCII strings, including decimal-string counters and times; key
order is lexicographic, array order preserved, no insignificant whitespace.
The test does not expose an arbitrary JSON input parser or implement the
full RFC 8785 domain. Binary values in JSON are lowercase hexadecimal.
All keys are fixed public test fixtures derived from four openly known
32-byte seeds. Never use these keys for real evidence.

For label L and byte strings P1 through Pn:

    frame(L, P1, ..., Pn) =
      ASCII("LTEP-LAB-v0") || 00 || ASCII(L) || 00 ||
      uint32_be(n) || (uint32_be(len(P1)) || P1) || ...

The repeated lengths are unsigned four-byte big-endian integers. Labels are
nonempty lowercase ASCII letters/hyphens. The actual implementation is the
source of truth for the lab's exact input values.

| Component | Experimental input |
| --- | --- |
| Key identity | SHA-256 of raw 32-byte Ed25519 public key |
| Signature | Ed25519 over frame("sign", canonical statement, canonical slot); slot order lexicographic by ID |
| Envelope commitment | H(frame("commit", canonical statement, each canonical signature entry in declared order)) |
| Event hash | SHA-256 of exact opaque original event bytes |
| Original event leaf input | frame("event-leaf", canonical event statement, canonical signature entries) |
| Renewed object digest | SHA-512(frame("object", object ID bytes, exact retained object bytes)) |
| Merkle tree | H(00 || leaf_input), H(01 || left || right), largest power-of-two split strictly below n; H(empty) for zero leaves |
| Renewal manifest | Sorted by exact fixture object IDs, each row binds ID, SHA-512 identifier and digest; new root over canonical rows |

The initial batch has three event leaves; the full renewal contains nine
objects (three originals, three event envelopes, original batch envelope,
prior proof, policy). The renewal signs its explicit scope, manifest/root,
original commitment reference, policy and declared slot. The two initial
signature slots are separate Ed25519 test keys, **not** a classical/PQ pair.
A separate fixed test anchor key signs a local mock receipt over the
commitment and fixture upper bound. No external service or clock is used.

The separately supplied fixture inventory and role keys are stronger inputs
than a typical real-world archive can assume. In particular, a matching
original object is compared directly with a known fixture baseline. This
does not establish real historical authenticity after a cryptographic break.
The cutoff value 50 is a simulated retirement of an old binding dependency,
not a prediction or evidence of any weakness in SHA-256. The binary second
event is an opaque ciphertext surrogate, not an AES encryption or key-erasure
test. Explicit subset verification in E11 concerns only the chosen retained
object inventory, not the complete original event or batch.

## 2. Reproduce

From the repository root, use a separate Python environment. The recorded
run used Node v22.16.0 (OpenSSL 3.0.16), Python 3.13.5,
cryptography 46.0.4 (OpenSSL 3.5.5). Node needs no external packages.
The command below installs cryptography 50.0.2 since 7 December 2026; the
[dependency update note](dependency-update-2026-12-07.md) gives the reason
and what was re-run with it.
The Python checker is deliberately separate from the Node implementation;
both are first-party, and the Python check covers only selected positive
sample bytes, not all 22 cases or arbitrary evidence.

```sh
python -m pip install cryptography==50.0.2
node experiments/ltep/run.mjs > /tmp/ltep-lab-sample.json
python experiments/ltep/crosscheck.py < /tmp/ltep-lab-sample.json
sha256sum /tmp/ltep-lab-sample.json
```

Do not run the Python checker with `-O`. Use only the generated synthetic
sample as input. `run.mjs` asserts the observed outcomes against
[expected.json](expected.json) and emits reproducible hex encodings, roots,
commitments and per-case results. It is not a deployable verifier.

## 3. Recorded local run — 5 December 2026 JST

The final run matched **22/22** explicitly listed expected outcomes:
5 VALID, 11 INVALID, 6 INDETERMINATE. These are outcomes of different
bounded checks, not full-pack or product verdicts. A second Node run
produced byte-identical sample output. Python independently recomputed
the two statement commitments, verified three Ed25519 signatures, checked
both roots, the policy digest and the renewal reference. It did not re-run
the Node mutations, validate original event signatures or implement a receipt
verifier. No external review or independent-party reproduction was done.

| Check family | Cases |
| --- | --- |
| Original signatures and mock anchor association | E01–E07, E18 |
| Full versus missing/partial original scope, late renewal | E08–E12, E17 |
| Retained opaque original, changed original | E13–E14 |
| Missing proof and independent mismatch precedence | E15–E16 |
| Wrong renewal reference, substituted mock proof, signed wrong root, prior proof mutation | E19–E22 |

In E17, a fresh signed/anchored manifest of only digest-bearing event
envelopes is INDETERMINATE for the full original inventory. E16 confirms
that missing proof does not mask a separately demonstrated mismatch.
These are synthetic review results, not demonstrations that an actual
SHA-256 collision has occurred.

Source SHA-256 values (locally executed files):

| File | SHA-256 |
| --- | --- |
| run.mjs | `9f4e1bbfc9592d8c565c344e64d19ca9cfadcb552cf390d22c4ca23502e8ecca` |
| expected.json | `65b79ef805eddcb92895447be8b5460a162e3a56a9245207c888d06c0b03f387` |
| crosscheck.py | `9847d4910b82576809c24fc1947601233e32104a7c6f0d3f6e5bd4acb4fe06df` |
| generated sample stdout | `38fa9dbeb6cb1adc49617cf33bcd0e99bb25d5a2457c3dd762f8db4715e3872d` |

Selected outputs:
- Initial batch commitment: `6a3d4f9b5b8d1b316ea4c221d8f0dbafa9300aace4578f4cef1dfc80c2b07e7c`
- Initial root: `0fb12c663351ef727fadce02e3c05d2160e2c5a61bc7e68a13c06546639844df`
- Renewal commitment: `5c012e7ae3a47be3573fbe07e6f04bfe40c25dbc3669e8b7eb76449670b4cb3a5aed919dc5f5a2ec1844cf39e5f77e4732e109176fc64121879cb24373caade8`
- Renewal root: `f60975171c023f644531c2fa96870a5a767738c7200e6cfe91224a648a1da13fa6b60fa270df545483a4cb8a3158ceb5180c26ed2d10c52fb4f6170d9ca81f41`

The sample is generated deterministically by the command rather than stored
as a new fixed VAP interoperability artifact. The expected case file and the
recorded digest make repeatability checkable.

## 4. Explicitly outside the experiment

No ERS serialization, real RFC 3161/SCITT/COSE adapter, external trust
establishment, proof/timestamp renewal, PQ signature, arbitrary key admission,
adversarial parser/resource bound, real-time cutover selection, multi-step
renewal graph, inclusion-path verification or actual erasure is implemented.
The test assumes the fixture history and direct full-inventory comparisons;
its verdict logic must not be reused for arbitrary untrusted input. No
normative algorithm values, wire fields, retention periods or deadlines are
assigned. It does not complete the L01–L18 review plan.

References: [RFC 4998](https://www.rfc-editor.org/rfc/rfc4998) (renewal concept);
[RFC 9162 §2.1](https://www.rfc-editor.org/rfc/rfc9162#section-2.1)
(tree split pattern only); [P13](../../proposals/anchor-statement-candidates/README.md),
[P1](../../proposals/three-valued-verification/README.md), [preparation
register](../../proposals/CHANGE-002-CANDIDATES.md). The next experiments
require an explicit proof adapter, independently obtained historical context,
policy-time and authorization rules, and review of exact-byte choices before
any final vectors or conformance claim.


## 5. Follow-up: real DER timestamp chain (LTEP-TSA-LAB-v0)

See [TSA chain experiment](tsa-chain.md) for the separate local RFC 3161
DER-response experiment and 18 additional T-series checks. It uses two
laboratory TSA certification hierarchies, a proof renewal and a hash-tree
renewal, and verifies the original sample and renewed material after
removing the temporary TSA signing-key files. It is not independent
timestamping, ERS conformance or a selected VAP byte contract. The
E01–E22 results above are unchanged.


## 6. Follow-up: actual PQ signatures and local COSE/SCITT receipt shape

The [PQ/SCITT experiment](pq-scitt.md) implements the P13 nested-envelope
candidate using actual Ed25519, ML-DSA-65 and SLH-DSA-SHA2-192s signatures,
an outer ML-DSA-65 COSE_Sign1 and a separate locally signed detached-root
inclusion receipt. Its 32 P-series assertions and three public-only
recheck invocations are distinct from the E/T-series and L-series design
cases. The fixed three-leaf lab entry rule and caller-selected trust do not
implement a remote SCITT service, authenticated historical time, full
registration policy, real key retirement or an adopted VAP contract.


## 7. Follow-up: integrated G0–G3 archival renewal

[Integrated chain experiment](integrated-chain.md) adds an actual
post-quantum-signature renewal over the retained original three-generation
TSA package. It binds 29 exact-byte objects, including all earlier DER
requests/responses and original event preimages, a local trust inventory
and the G2 predecessor. A nested ML-DSA COSE_Sign1 and local inclusion
receipt are bound with the complete inner envelope into a new SHA-512
RFC 3161 imprint. Sixteen G-series assertions and an offline public-only
recheck exercise the integrated fixture. The E/T/P-series remain
separate. This is a bounded lab, not an independent TSA/SCITT service,
an actual algorithm-retirement test or a normative LTEP wire contract.


## 8. Follow-up: historical policy and certificate/CRL evaluation

[Historical policy experiment](historical-policy.md) separates actual
local X.509/CRL path-check observations from a bounded model of historical
policy applicability and timely protection. It adds 28 H-series model
cases and 12 X-series observations/assertions (40 total), with an explicit
expected-results file. An earlier CRL can pass at an evaluation epoch
that a later authenticated CRL identifies as after the invalidity date.
The model does not equate successful signature mathematics or a
contemporaneous path check with enduring historical attribution. It
requires independently established existence bounds, authority, scope
and continuity as explicit synthetic inputs. No real key compromise,
independent timestamp, full historical PKIX validation, normative rule,
or change to the existing G0–G3 verifier is claimed.


## 9. Follow-up: evidence-bound historical assessment of G0–G3

[Historical integration experiment](history-integration.md) joins the
fixed renewal chain and the H-series policy/continuity rules. It uses a
caller-pinned signed policy snapshot, a separately signed observer record
over each exact timestamp input/query/response, pinned TSA leaf and root
certificates and actual CA-signed historical/latest CRLs. Timestamp path
checks at the token's claimed epoch are kept separate from current
expiry/revocation diagnostics and the historical verdict. The 37 J-series
cases include policy substitution, missing/stale/rolled-back status,
cutover ambiguity, missing/late pre-loss coverage, changed evidence and
a revoked terminal TSA. The positive fixture is evaluated at a simulated
400-day-later epoch; it is not a 400-day real-duration experiment. All
keys, policy, observation intervals, CRL dates and time/trust assumptions
are laboratory inputs. No independent historical authority or trusted
clock, generic PKIX, remote service, adoption or production assurance
is established. Previous E/T/P/G/H/X source and result records remain
unchanged.


## 10. Follow-up: branching, variable-length renewal graph

[Branching renewal lab](branch-graph/README.md) adds 50 B-series cases
with actual Ed25519 signatures, exact-byte manifests, SHA-256-to-SHA-512
hash-tree renewal, modeled historical key/hash loss and externally
pinned caller context. A selected route can contain up to 24 nodes;
candidate terminals are evaluated separately. The positive public
fixture has ten- and three-generation alternatives. Failure of an
optional route does not veto a fully valid alternative; all-invalid
selected routes do not prove the absence of another historical route.
Local results and verifier-only recheck are recorded separately. This
is a bounded single-predecessor experiment, not arbitrary DAG joins,
a new normative format, independent time, PKIX/TSA/SCITT/PQ integration
or production assurance. Earlier experiment sources and results are
unchanged.


## Multi-parent renewal graph follow-up (D-series)

The [bounded DAG lab](dag-graph/README.md) extends the B-series with
signed sorted parent lists, AND evaluation of required ancestry, OR
selection across independently nominated terminals, exact original
and transitive-ancestor coverage on hash-tree renewal, shared-ancestor
deduplication and longest-path resource bounds. The D-series has 50
explicit expected outcomes and an offline public fixture; execution
and CI results are reported separately. This is a distinct synthetic
Ed25519 contract, not a replacement for the prior cryptographic
experiments or a normative wire format.
