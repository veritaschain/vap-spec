# Long-Term Evidence Preservation (LTEP) — lifecycle design candidate

**Status:** Informative, unadopted R7 design note. **Revision:** 0.1 (2026-12-05 JST).
**Formal identifier / release target:** unassigned. **Baseline:** `22fa03a2b3a8ac99ac2f2b305ecd1b7faebc7551`.
**License:** CC BY 4.0. First-party AI-assisted design. This note specifies no implementation
and no cryptographic vectors; the bounded first-party lab experiments listed in §9 are
not formal vectors. No deployment validation or independent review. Merging this note is
not adoption.

LTEP is a working name for a potential cross-cutting Shared Assurance Core mechanism
for VAP profiles. It is not a new domain profile, a registered capability, a separate
normative format, an ERS-conformance claim or a guarantee of perpetual verifiability.
[P13 revision 0.2](../anchor-statement-candidates/README.md) is the coordinated statement
candidate; this note supplies lifecycle and evaluation inputs to R7.

## 1. Claims and limits

Preserve the ability to assess a specific historical claim as its protection changes.
Separate content binding, inclusion, existence time, attribution to a key/role,
batch/scope completeness, linkage and renewal continuity. A commitment does not establish
truth, capture of unobserved actions, key ownership, correct deletion or legal compliance.
A renewal cannot repair an unresolved historical gap retroactively. This is evidence
preservation, not runtime prevention, monitoring enforcement or recovery of erased data.

## 2. Dependencies

| Question | Required decision input |
| --- | --- |
| P1 | Claim-level three-valued verification, independently executable checks and aggregation |
| P2 / R2 / R6 | Policy digest and authority, independent trust and time/ordering bounds |
| P12 §3–4 / P13 / R1 / R3 / R5 | Exact original and signed bytes, signature slots, commitments, linkage and distinct renewal references |
| R7 | Scope, renewal timing, authorization, lifecycle, deletion and historical evaluation |
| R8 | Approved parameter sets, identifiers, cryptographic roles and transition policy |
| VCP CP-004/007 | Profile-specific byte contract, compatibility, error handling and separate review |
| CAP/CPP and other profiles | Explicit mapping only after the common contract is reviewed |

Co-design the P13 protected statement and R7 renewal association once, without forcing
batch and renewal predecessors to share semantics. Decide P1/P2, R2/R3/R6 and P12
prerequisites before fixing a common byte contract. R8 algorithms are reviewed separately
against that contract. The following objects are conceptual, not registered fields.

## 3. Retained evidence and scope manifest

For each assessed claim, record the retained byte objects and their relationships:
- original event preimages and other committed objects, including exact ciphertext
  where encryption precedes commitment; original serialization/version and any detached bytes;
- original event signature declarations, signatures, protected headers, AAD and key associations;
- original leaf inputs, tree/rule, root, batch statement, signature set, exact anchor proofs;
- independently sourced trust anchors/key-role bindings, policy versions/digests, historical
  certificate/status evidence and time/ordering context as appropriate;
- earlier renewal statements, proof bytes, manifest and explicit references to predecessor
  evidence; retain the original bytes, not just a reserialized representation.

A candidate manifest identifies evidence object roles, scope and unique object identifiers,
exact bytes or unambiguous references to them, encoding and algorithm-tagged commitments,
prior proof relationships and explicitly excluded/unavailable objects. Scope includes the original
batch identity/commitment, selected leaves and proof of their association with the original
batch. Full-batch renewal requires sufficient retained evidence for every object required by
the asserted whole-batch claim. A partial pack cannot make a full-batch result VALID.
The manifest and its relationships must be bound by the new proof, not merely attached.
Exact framing, ordering, duplicate rejection, tree scheme and detached-object handling are
open P13/R3 choices. Do not store keys or plaintext that were lawfully erased; observe retention
limits and preserve only lawful retained scope.

## 4. Lifecycle and renewal modes

| Operation | Candidate behavior |
| --- | --- |
| Initial capture | Commit exact record scope using the applicable historical policy and rule; preserve independent proof and validation context |
| Prospective transition | Select acceptable algorithm/policy for new production; do not mutate previously signed events |
| Proof renewal | Before a relevant proof/signature assumption fails, protect exact earlier evidence and scope under a new acceptable proof while underlying content hash bindings remain adequate |
| Hash-tree renewal | Before a required hash binding fails, commit exact original bytes, historical signed material and prior evidence under a new acceptable hash, with an explicit new tree and scope |
| Target failover | Obtain another authorized proof of the unchanged commitment; this alone is not cryptographic renewal |
| Missing or late evidence | Record affected claim/scope as unresolved unless independent surviving evidence suffices; do not backdate or imply repair |
| Lawful erasure | Keep unchanged committed ciphertext only if retained lawfully; assess key destruction separately; if underlying bytes are removed, delimit surviving claims |

RFC 4998 §§1.2, 5.2 and 5.3 motivate proof/timestamp and hash-tree renewal. Its
actual ERS structures and rules are not adopted here. In particular, a new tree over
leaf encodings that contain only EventHash cannot remove dependency on that old hash.
For a full content claim, the new hash must cover the actual original EventHash inputs
and any other original committed byte objects on which the claim depends. Retain all
prior evidence necessary to link them to the original proof.

## 5. Policy, trigger and authority inputs

A trusted, versioned policy must distinguish new-use restrictions from historical acceptance.
Proposed inputs: algorithm/key/anchor dependency inventory, accepted security assumptions,
effective times and uncertainty, independent source of policy authority, maximum renewal
lead time and scheduling margin, risk trigger (algorithm deterioration, key compromise,
certificate/trust change, service loss, implementation defect or other loss of acceptable
assurance), allowed renewal actor/target roles, retention and deletion rules, and affected
scope/claim. No universal date or fixed schedule is proposed. NIST IR 8547 is transition
context, not a VAP deadline. A policy deadline for new use is not necessarily the last date
for validating historical evidence.

Plan renewal before the relevant dependency ceases to support the claim, including time
uncertainty and possible anchor delay. An independent time bound/order must be sufficient
to show timeliness relative to the actual applicable policy. If a compromise interval is
unknown or spans the required cutoff, do not assume successful pre-compromise renewal.
Do not infer signing-time lower bounds from later timestamps.

An independently authorized holder or archive may renew under its own key and role
without original producer cooperation if the trusted policy permits. Such a party does not
become the original actor; prove authorization and original attribution separately.
A key inside an Evidence Pack is not an independent trust input.

## 6. Claim-level verification flow (conceptual)

1. Identify the precise claim, scope and historical rule/policy using independent context.
2. Verify original binding and each available independent proof/signature check under its
   relevant historical rules. Identify what each proof actually establishes; an inclusion
   Receipt need not authenticate time.
3. Resolve which dependencies remain acceptable for this claim. If direct surviving
   evidence suffices, a renewal chain is not automatically required.
4. For each dependency that needs protection, assess the renewal references, scope,
   exact protected objects, authorization, acceptable cryptographic assumptions, and
   independent timing/ordering at each link. Check for missing or ambiguous ancestry,
   duplicate references and cycles; no proof authenticates itself.
5. Verify the terminal proof under current trusted context. Assess original attribution,
   historical existence, content binding and completeness separately; a newly valid
   renewal only attests its own covered material and time.
6. Under proposed P1, combine the required checks of each claim with INVALID >
   INDETERMINATE > VALID. A missing required proof does not hide a demonstrable mismatch.
   Plaintext availability and optional observations are not new verdicts.

The verifier needs bounded parsing and resource limits before treating an arbitrary
renewal graph as evidence. Exact cycle/duplicate rules, encoding and limits are review
items; this is not an implementation contract.

## 7. Proposed review cases (not executed)

The outcomes below are conditional illustrations of P1, not fixture results or an
official verdict oracle. Each row assesses the named claim, with other required
inputs assumed sufficient unless the case says otherwise.

| Case | Targeted claim | Expected question / proposed outcome |
| --- | --- | --- |
| L01 | Historical content binding | Intact acceptable original proof without renewal: VALID if all required checks match |
| L02 | Continued proof protection | Timely renewal over exact prior proof and still-acceptable content binding: VALID if trust, scope and timing match |
| L03 | Original content binding | Old EventHash retired; new tree covers only old digest-bearing leaves: INDETERMINATE absent equivalent surviving binding |
| L04 | Original content binding | Timely new hash over exact original event/preimage, detached object and prior evidence: assess all required checks; VALID if they match |
| L05 | Whole-batch renewal | One required original unavailable: INDETERMINATE, not full coverage |
| L06 | Retained subset | Explicit partial scope with authenticated association and sufficient evidence: assess only that scope; no whole-batch pass |
| L07 | Historical continuity | Late renewal after a gap, no independent surviving proof: INDETERMINATE for old claim |
| L08 | Renewal binding | Verified commitment to a different object or demonstrated altered protected proof: INVALID |
| L09 | Ciphertext binding | Retained intact ciphertext after crypto-shredding: can be VALID; plaintext availability and destruction evidence separate |
| L10 | Key destruction | DEK unavailable without destruction evidence: INDETERMINATE for destruction, not a failure of ciphertext integrity |
| L11 | Original content binding | Ciphertext deleted; only a weak historical digest remains: INDETERMINATE absent sufficient independent evidence |
| L12 | Historical policy applicability | Authenticated upper bound straddles cutover with no lower bound or independent assignment: INDETERMINATE |
| L13 | Historical attribution | A holder's valid new signature alone: does not validate original actor; evaluate original attribution separately |
| L14 | Required signature set | Declared slot missing: INDETERMINATE for unavailable material; established policy/declaration mismatch: INVALID |
| L15 | SCITT inner binding | Valid outer receipt but different inner envelope than bound: INVALID for association; receipt result alone is not attribution |
| L16 | Authorized anchor use | Unapproved fallback, or unresolved authority: no pass for target authorization; distinguish demonstrated contradiction from missing evidence |
| L17 | Renewal chain | Proven predecessor mismatch: INVALID; missing predecessor: INDETERMINATE |
| L18 | Historical time | Receipt with inclusion but no authenticated time or equivalent ordering: INDETERMINATE for time claim |

Before writing cryptographic fixtures, settle exact bytes and expected outcomes in review.
Then construct positive/negative vectors independently, test multiple implementations
and preserve versions, commands, logs and limitations. No test has been run for these
cases. No implementation/release, adoption or IETF submission is requested by this note.

## 8. Source basis and next decisions

- [RFC 4998 §§1.2, 5.2, 5.3](https://www.rfc-editor.org/rfc/rfc4998)
- [RFC 9052 §4](https://www.rfc-editor.org/rfc/rfc9052)
- [RFC 9943 §§6–6.3](https://www.rfc-editor.org/rfc/rfc9943)
- [NIST IR 8547](https://doi.org/10.6028/NIST.IR.8547) (context only; see R8 for the dated source review)
- [CHANGE-002 preparation register](../CHANGE-002-CANDIDATES.md), P1, P2, P12, P13, R1–R8
- [PR #98 review findings](https://github.com/veritaschain/vap-spec/pull/98#issuecomment-7434430141)

Next: resolve byte/authority/time policy with the named dependencies, define exact
manifest and proof adapters, independently review the proposed case outcomes, then prepare
vectors. Any normative change follows the existing change-control process. Do not assign
LTEP a formal identifier or change existing requirements on the basis of this note.

## 9. Experimental follow-up (5 December 2026 JST)

A separate [LTEP-LAB-v0 experiment](../../experiments/ltep/README.md) uses a
locally selected restricted byte contract and synthetic keys to investigate a
subset of the P13/R7 questions before normative design review. Its E01–E22
cases are separate from the proposed L01–L18 outcomes above. The experiment
records local execution and a first-party cross-runtime sample check; it is
not a final wire contract, independent reproduction, conformance suite, or
adoption of P13 or LTEP. Formal vectors still depend on reviewed text and
independent implementations. No real anchor, historical key compromise, PQ
signature, deletion, or external deployment is exercised.


The subsequent [TSA-chain experiment](../../experiments/ltep/tsa-chain.md)
uses locally issued RFC 3161 DER responses and verifies a three-generation
chain (initial proof, proof renewal, hash-tree renewal). It exercises actual
timestamp signatures, imprints, nonces and pinned laboratory roots, rather
than the earlier mock receipt. Its results do not establish a commercial
TSA, independent time, real algorithm retirement, full historical PKI
validation or completion of L01–L18. No new normative format is selected.


The [PQ/SCITT experiment](../../experiments/ltep/pq-scitt.md) additionally
exercises real Ed25519/ML-DSA-65/SLH-DSA-SHA2-192s signatures and a nested
COSE_Sign1 mapping with a local detached-root inclusion receipt. It binds
the earlier synthetic batch commitment as a reference, not a completed
PQ-protected three-generation TSA/SCITT renewal chain. The inner signature
policy, outer issuer signature, exact payload binding and receipt result
are assessed separately. No authenticated time, SCITT service
interoperability, registry adoption or independent reproduction is claimed.


The [integrated G0–G3 experiment](../../experiments/ltep/integrated-chain.md)
joins the earlier local TSA and PQ signature labs. A new signed
manifest covers exact original objects and all earlier timestamp
requests/responses, with a separate local inclusion receipt and new
TSA response. The G-series includes freshly valid new anchor proofs
on deliberately incomplete or incorrect renewal statements. These
remain unacceptable for the full historical claim under the fixed
fixture policy. The experiment does not establish external trust,
actual cryptographic retirement, historical revocation validation,
independent reproduction or an adopted format.


The [historical-policy experiment](../../experiments/ltep/historical-policy.md)
adds a separate H/X-series lab for cutover intervals, earliest known or
suspected loss bounds, renewal timing, missing authority, and actual
local certificate expiry/CRL verification. It distinguishes a CRL's
revocation processing date from its invalidity date (RFC 5280 §5.3.2).
The model takes trusted time/authority/coverage facts as fixture inputs;
it does not establish those facts from arbitrary historical evidence.
OpenSSL path acceptance/rejection is recorded separately from P1-style
claim outcomes. No new normative policy, historical PKI adapter or
change to the earlier integrated chain is made.


The [historical integration experiment](../../experiments/ltep/history-integration.md)
adds a bounded G0–G3 evaluation with actual timestamp/certificate/CRL
cryptography, a signed caller-pinned assessment-policy snapshot and
separately signed observations binding exact proof bytes. It distinguishes
token-time path checks from independently supplied observation bounds,
latest compromise information from current path diagnostics, and
retired new-use policy from historical continuity. It uses the H-series
policy and timely-transition functions for the historical layer and
the earlier chain's cryptographic bindings. The J-series includes a
positive assessment at a simulated 400-day-later epoch and negative or
indeterminate cases. The assessment snapshot is separate from the
original signed bytes, not a retrospective rewriting or authorization
of the original producer. These are local synthetic trust/time inputs
and a fixed topology, not evidence of operational independence, actual
compromise or generalized historical PKIX/renewal validation. No
normative change or formal LTEP assignment is made.
