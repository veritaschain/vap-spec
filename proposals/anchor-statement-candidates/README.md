# Draft candidate text for one coordinated AnchorRecord statement (`bind`, linkage, signature set, leaf coverage, renewal reference)

**Status:** Discussion draft, not adopted. **Formal proposal number:** Unassigned.
**Draft revision:** 0.2. **Date:** 2026-12-05 JST. **Target release:** Undecided.
**Baseline:** VAP v1.2.0 Draft 3 at commit `f080a31f0bca97a10975f20850e458e7e5dba501`,
specification SHA-256 `a35d5e082fd4b2f9921a78b1a71df263018320375e09fa18cf81533a18a19998`.
**License:** CC BY 4.0 International. A Japanese summary follows the English text.

Repository integration of this discussion draft is not normative adoption. Its unadopted status,
unassigned identifier and undecided target release remain unchanged after merge.

This draft introduces no VAP v1.2 requirement, event type, field, wire-format change, algorithm or
conformance level. Uppercase requirement words in sections 3 to 8 express **proposed** requirements only.

**Origin and limits.** Revision 0.1 was prepared with AI assistance (Claude, Anthropic)
on 5 December 2026 and integrated in PR #98. Revision 0.2 is a first-party, AI-assisted
response to [the PR #98 review findings](https://github.com/veritaschain/vap-spec/pull/98#issuecomment-7434430141),
based on main at `22fa03a2b3a8ac99ac2f2b305ecd1b7faebc7551`. Revision 0.1 remains available at
[its original merge](https://github.com/veritaschain/vap-spec/blob/22fa03a2b3a8ac99ac2f2b305ecd1b7faebc7551/proposals/anchor-statement-candidates/README.md).
No independent review, interoperability run or test vectors are claimed for this text. Bounded local
experiments added in the same change are recorded separately under
[`experiments/ltep/`](../../experiments/ltep/README.md); they are not vectors for this draft.
A source review of 5 December 2026 (evening, JST) added the informative notes marked "Source note"
below, open points 14 and 15, and the corresponding sources. It changes no candidate requirement.
A status note of 13 December 2026 updated open point 13 and section 13 item 5 after the VCP profile
split VCP-CP-2026-004 into VCP-CP-2026-008 and -009 and opened public reviews. It changes no candidate
requirement, and the draft revision stays 0.2.
The repository's dated implementation and accepted-Evidence-Pack disclosure is unchanged.

## 1 Purpose and scope

The [CHANGE-002 preparation register](../CHANGE-002-CANDIDATES.md) records, in the supplement of
5 December 2026 to its section 7, a proposed design order: settle P12 §2 (`bind` and the external
commitment), R1 (linkage between batches), R3 (what the leaf covers), R5 (the signature set) and R7
(the renewal reference) together, so that the bytes an AnchorRecord signs and commits change once.
This draft supplies candidate text for that one change. LTEP (Long-Term Evidence Preservation)
is the working name of R7's proposed cross-cutting Shared Assurance Core mechanism, not
an adopted capability or domain profile. The [LTEP design note](../ltep/README.md) expands
the lifecycle and review cases without defining a competing envelope.

| Register item | Clause | Section here |
| --- | --- | --- |
| P12 §2, meaning and bytes of `bind` | INT-008, §4.1.3, §7.5 | 3, 5 |
| R5, removal of a signature in the hybrid scheme; R8 follow-up | §6.2.2, §7.1, §7.5 | 4 |
| R1, linkage between anchored batches | INT-006, INT-008, §7.5 | 6 |
| R3, leaf input (second half of the question only) | §4.1.3 Mechanism B, §7.1 | 7 |
| R7, renewal of existing evidence | INT-007, §7.5, §9.3 | 8 |

**Relation to P12.** Section 3 restates the candidate text of
[P12 §2](../integrity-text-candidates/README.md) and adds members to the signed statement. If both drafts
go forward, sections 3 and 5 here replace the candidate text of P12 §2. P12 §3 (Ed25519 input policy) and
P12 §4 (numeric representation) are unchanged and are relied on here.

**Dependence on P1.** The results named below (`VALID`, `INVALID`, `INDETERMINATE`) are the proposed
values of [P1](../three-valued-verification/README.md). Without P1 the cases marked `INDETERMINATE` have
no accurate expression.

**Not covered.** Which algorithms are registered and under which identifiers (R8); the definition of the
bytes EventHash covers (first half of R3); who operates an anchor target and the verifier's trust input
for it (R2); the relation of event time to anchor time (R6), except where section 4 needs a time to select
a policy; triggers and deadlines for renewal.

**The framework is an abstract schema.** As in P12, the text states what must be covered and what a
profile must publish. It does not fix one byte layout for all profiles.

## 2 Terms used in this draft

| Term | Meaning here |
| --- | --- |
| Signed statement | The canonical form (§7.3) of the members listed in section 3. It contains no signature and no anchor proof. |
| Signature set | The signatures made over one signed statement, each identified by role, algorithm and key. |
| External commitment | The digest submitted to an anchor target, computed over the signed statement together with its signature set (section 5). |
| Anchor proof | What the anchor target returns: a time-stamp token, a log proof, a transaction reference, a Receipt. It is never part of a signed statement or of the commitment it proves. |
| Batch predecessor | The AnchorRecord that precedes this one in the same stream (section 6). |
| Renewal statement | A separate signed statement that commits to earlier commitments and their proofs (section 8). It is not an AnchorRecord for a batch. |

These are working terms for this draft. They are not specification vocabulary.

## 3 The signed statement

**Current text.** §7.5 lists `batch`, `anchor_target`, `security` and `timestamp_int`, and does not say
which bytes `security.signature` covers. P12 §2 proposes that the signature cover a domain-separated
canonical statement.

**Candidate text.**

> **Common protected statement.** Each AnchorRecord signature MUST authenticate a common,
> domain-separated statement with an unambiguous canonical form (§7.3) containing, at minimum:
>
> 1. `statement_type` and `statement_version`, identifying this layout;
> 2. `anchor_record_id`;
> 3. every member of `batch`: `merkle_root`, `event_count`, `first_event_id`, `last_event_id`, `policy_id`;
> 4. the identifiers of the hash algorithm of the Merkle tree, of the leaf rule (section 7) and of the
>    hash algorithm of the external commitment (section 5);
> 5. the linkage members of section 6: `stream_id`, `position`, `previous`;
> 6. the signature set declaration of section 4;
> 7. `timestamp_int`, which is the signer's claimed time;
> 8. a protected target policy reference or authorized target set, including fallback semantics;
> 9. the exact governing policy artifact digest (algorithm and encoding identified) and version
>    or an authenticated reference to them (candidate dependency on P2).
>
> A digest binds policy bytes, not the authority of the policy. The verifier MUST establish that
> authority independently. Profiles MUST specify the common protected bytes and complete actual
> input to each signature construction, including protected headers, context and external AAD.
>
> A signature value and an anchor proof or receipt MUST NOT be part of the signed statement. A member that
> is absent is not equivalent to a default value. A signature computed over the Merkle root alone does not
> satisfy INT-008.
>
> **Bound.** A value is *bound* by an AnchorRecord when it is part of the signed statement. A value that
> the record carries outside the signed statement is not bound, whatever the record's schema calls it.

## 4 The signature set

**Candidate text.**

> The common protected statement MUST declare a deterministically ordered, nonempty signature
> slot list. Each slot identifies a unique slot, role, algorithm/parameter set, signature
> construction and key digest (including algorithm and encoding). Specify one-to-one matching;
> reject duplicate slot identifiers, ambiguous encodings and undeclared entries. The required
> set and authorized keys come from an independently trusted policy, not from the declaration alone.
>
> Each signature MUST authenticate the same common protected statement and declaration.
> The actual signature input need not be identical: COSE uses the construction-specific
> Sig_structure (RFC 9052 §4.4), including protected headers, context, AAD and payload.
> Preserve exact protected bytes, signature bytes and required AAD. No inner signature
> needs to cover another inner signature.
>
> A failed required signature under an established key/rule or a demonstrated policy
> mismatch is INVALID; missing declared material, unestablished key/algorithm or unresolved
> applicability is INDETERMINATE. Evaluate independent checks even when one input is missing
> (P1). A favorable attribution result applies only to the assessed signer role and scope.
>
> Select policy from trusted authority, exact policy bytes/version and the applicable
> time or ordering basis. Anchor time, where authenticated, gives an existence upper
> bound, not a signing-time lower bound. An interval spanning a material cutover, without
> independently established policy assignment or sufficient bounds/order, leaves dependent
> checks INDETERMINATE. A policy explicitly governing registration time can use authenticated
> registration time under its own semantics. Never use the signer's claimed time alone.

**SCITT candidate (informative).** RFC 9943 §§6–6.1 specifies COSE_Sign1 for Signed Statements.
Consider a VAP inner envelope (protected statement and all declared signatures), bound by an outer
single-issuer SCITT COSE_Sign1 payload carrying the exact envelope or an explicitly typed digest.
RFC 9943 §6.2 permits statements about payload hashes but does not define this VAP mapping.
Choose exact payload/entry association, issuer/subject, Registration Policy and trusted VDS
context in the profile. Preserve detached bytes if used. Verify the inner signatures, outer
signature, exact binding and Receipt separately. An inclusion Receipt does not establish inner
attribution, authenticated time, tree position/size or cross-view consistency. The outer
signature does not replace required inner signatures; outer evidence is not in the preimage of
the inner commitment it proves. Alternatives (multiple linked SCITT statements or a standardized
composite signature) remain open. No mapping, algorithm or wire format is selected.

This would replace the authoritative-classical-signature rule of §6.2.2 only if adopted.

**Source note: where this construction sits under RFC 9955.** RFC 9955 (Hybrid Signature Spectrums,
Informational, July 2026) distinguishes Weak Non-Separability, where removing a component signature
leaves evidence that a careful verifier or a later audit can find, from Strong Non-Separability, where
a separated component signature fails verification outright (sections 1.3.3 and 1.3.4). The
construction of this section is of the first kind. The declaration inside the protected statement is
the evidence, and it protects only where the verifier applies an independently trusted policy; a
verifier that checks one component signature and ignores the declaration gains nothing from it. The
commitment of section 5 adds evidence of the complete set at anchor time. A composite algorithm would
be of the second kind. As of 5 December 2026 the JOSE/COSE composite work is
`draft-ietf-jose-pq-composite-sigs-07`: its COSE values are requested and not assigned, its
registrations are marked "Recommended: No", and every combination pairs ML-DSA with ECDSA or EdDSA,
so it offers no lattice-plus-hash-based pair. This is a trade-off for review, not a selection.

**Source note: ML-DSA context.** RFC 9964 specifies pure ML-DSA (FIPS 204, Algorithm 2) and requires the
`ctx` parameter to be the empty string (section 5). It does not specify HashML-DSA (section 7.2). A profile that
wants its ML-DSA signatures to verify under the RFC 9964 algorithms cannot carry domain separation in
the FIPS 204 context string. The separation has to be in the signed bytes, and it has to be present in
the input of every component signature so that one component cannot be reused in another setting.

## 5 The external commitment

**Candidate text.**

> Commit, under a separate domain and policy-accepted identified hash, to the exact protected
> statement and the complete declared signature set in declaration order, including slot
> identities, signature bytes and required construction-specific protected material. Specify
> the framing and encoding; never include the proof of this commitment in its own preimage.
>
> The same commitment MAY be submitted to multiple targets authorized under the protected
> target policy and independently accepted by the verifier. Record actual targets and proofs
> as separate attachments. A pre-authorized fallback may preserve the same commitment;
> another target requires separately authenticated, policy-authorized transition evidence
> binding the original commitment to the new target. Do not rewrite the original statement
> or assign its old time to a later proof. Exact transition encoding is unresolved.
>
> A verified proof supports binding/inclusion under the selected trust and entry rules.
> Only a proof with independent time evidence supports an existence time bound. It does not
> establish the truth of the statement or global consistency. The profile MUST publish
> the exact signature and commitment inputs, target-binding and historical-rule selection
> contracts, and reproducible positive and negative vectors.

A complete signature-set commitment protects historical exact bytes against later substitution
conditional on secure binding and independently established anchor context. A later ability to
forge a signature alone is not enough to match an intact earlier commitment.

## 6 Linkage between batches

**Current text.** §7.5 carries no reference to an earlier AnchorRecord and no position (R1).

**Candidate text.**

> **Linkage members.** The signed statement MUST contain `stream_id`, an identifier of the sequence of
> batches this record belongs to; `position`, the index of this record in that stream, starting at zero;
> and `previous`, the external commitment of the record at `position` minus one in the same stream,
> together with its hash algorithm identifier. At position zero, `previous` is a reserved value that
> cannot be a digest.
>
> **Checking linkage.** Given two records of one stream at consecutive positions, a verifier recomputes
> the commitment of the earlier record and compares it with `previous` of the later one. A match is
> `VALID` and a difference is `INVALID`. Where the predecessor is not supplied, linkage is
> `INDETERMINATE`. Two authenticated records with the same stream, authority, scope and position but different
> commitments establish a conflict in the assessed linkage/consistency claim (INVALID).
> An unauthenticated conflicting input is not proof of producer equivocation. Preserve the
> authenticated conflicting records; evaluate their individual checks separately.

**What linkage does not show.** A second record at a position that the verifier is never shown is not
detected by linkage. A withheld last record is not detected. Whether an anchor target lets a verifier
enumerate a producer's records is a property of the target class (R1), which this draft does not decide.
The wording of §4.1.7, §11.1 and the INT-008 parenthesis is not changed here.

## 7 What the Merkle leaf covers

**Current text.** Mechanism B: `leaf ← H(0x00 || canonical(E))`. E contains members that are bound only
when the batch closes, and the passages on EventHash disagree (R3).

**Scope.** This section does not define the bytes EventHash covers. It states only the relation between
an event's hash, its signatures and its leaf.

**Candidate text.**

> **Leaf input.** The leaf input of an event MUST be a byte string that is fixed before the batch closes
> and that covers: (a) the event's EventHash and its hash algorithm identifier; (b) where the event is
> signed, its signature set declaration and every signature in it, as in section 4; (c) the signer
> identifier. Members that are assigned when the batch closes (`merkle_root`, `merkle_index`,
> `anchor_reference`) MUST NOT be part of the leaf input.
>
> **Leaf rule identifier.** The signed statement names the leaf rule (section 3, item 4). A verifier MUST
> NOT select the leaf rule from a member of the event itself. Use independently established
> byte-contract context. Distinguish evidence signed before closure from a signature attached
> afterwards: the latter is not covered by the original root or attributable at its anchor time.
> A later signature may be verified and committed separately. Profiles must decide acceptable
> evidence states. Preserve the exact original EventHash input and detached committed objects
> needed for future hash-tree renewal, not merely their digests.

**Why.** If the leaf covers only the event's hash, the event's signature is not fixed at the time of the
anchor. A signature attached or replaced later would be indistinguishable from the original.

**Source note: signatures made after the batch closes.** ETSI EN 319 102-1 V1.4.1 requires the
time-stamp of a "Signature with Time" to cover the signature value (clause 4.3.3.4) and lets a verifier
create that time-stamp on first receipt where the signer supplied none (clause 4.3.3.1, note 3). The
same reasoning applies here. A signature attached after the batch closes has no proof of existence
until a separate commitment that covers the signature value is itself anchored, and from then only as
of that later time. A key digest or signer identifier in the leaf shows which key was expected to
sign; it does not show that the key signed. Until a commitment over the signature value is anchored,
attribution of that event at a given time is `INDETERMINATE`, not `INVALID`. Whether such a commitment
is a renewal statement of section 8 or a separate statement type is open point 6.

## 8 Renewal statements (LTEP outline)

RFC 4998 §§1.2, 5.2 and 5.3 distinguish timestamp renewal from hash-tree renewal.
This is candidate work informed by ERS, not its serialization or a claim of ERS conformance.
See the [LTEP lifecycle design](../ltep/README.md).

> **Separate statement.** A renewal has its own statement type/version, domain, commitment
> hash and encoding identifiers, signer roles/slots, target policy, claimed time and renewal
> kind. It does not occupy a batch position or use the batch predecessor field. It binds an
> exact scope manifest, typed algorithm-tagged references to earlier commitments and any
> prior renewal(s), and the exact earlier proof material being preserved. No self-reference.
>
> **Proof renewal.** Where hash dependencies binding the asserted content and evidence
> remain acceptable, a new signature and anchor may preserve the earlier statement,
> signatures, proof bytes and required historical context before the relevant assumption
> fails. Proof-only renewal is insufficient if the underlying content hash loses binding.
>
> **Hash-tree renewal.** When a hash dependency for a claim is being retired, the renewed
> commitments MUST cover the exact retained original event bytes, including the actual
> EventHash preimage and any detached objects necessary for the claim, together with
> historical signed material, previous proofs and necessary scope/validation evidence under
> a newly acceptable hash. Rehashing an old root, old EventHash or a leaf that contains
> only the old digest does not renew the original content binding when that digest is weak.
> Specify unambiguous object identifiers, framing, scope manifest and new tree rule. Retain
> original EventHash, leaf/tree and signed bytes; never rewrite them or assume re-serialization
> reproduces the original. If required originals are missing, delimit the demonstrably
> protected retained scope. A partial renewal MUST NOT pass a full-batch claim.
>
> **Crypto-shredding.** Renew exact committed ciphertext, if retained; do not recover plaintext
> or destroyed keys or mutate ERASURE records or targets. Ciphertext binding/existence,
> plaintext availability and evidence of key destruction are distinct. Missing plaintext
> alone is not INVALID for ciphertext integrity and does not prove erasure. Deleted ciphertext
> cannot be recovered or its content binding renewed from a weak digest alone.
>
> **Historical verification.** Assess claims and dependencies under trusted policy/time context.
> Existing independent evidence may suffice without a renewal chain; deprecation for new
> signatures alone does not invalidate historical evidence. If a dependency no longer supports
> the claim, require timely protective renewal or equivalent independently established surviving
> evidence over the needed bytes and scope. Verify each link and its independently established
> time/order while protection was acceptable; evaluate the terminal proof under current trusted
> policy. A fresh proof after an unresolved gap proves at most its own supported claims.
> Insufficient material/trust/timing gives INDETERMINATE; a demonstrated mismatch is INVALID.
>
> **Authority.** An evidence holder or archive may renew retained material under trusted
> authorization without producer cooperation if policy permits. Establish the renewal key's
> role independently. A renewal attests preservation of bytes, not original actor authority,
> original signing time or truth.

Failover alone is not renewal. See §5 for target authorization. Triggers, deadlines, exact
manifest, byte layout, graph rules, authority and algorithms remain for review.

**Source note: who renews, and what the renewer's key is for.** Two existing bodies of practice have a
party other than the signer renew evidence, and both keep the trust inputs outside that party.
RFC 4810 section 4.4.2 says that trust anchors and algorithm security policies should come from other
services, because an archive trusted to supply trust anchors could forge an evidence record that
verifies under them. ETSI TS 119 511 V1.2.1 places the duty to augment preservation evidence on the
preservation service (OVR-7.14-02, OVR-7.15-03), has the evidence policy state which trust anchors are
used for validation (OVR-6.5-06), and describes a service that continues the preservation of an
evidence record created by a different service (clause 4.2). Read against the candidate text above:
the renewer's signature records who performed the renewal; it is not a trust input for the renewed
content, and the verifier takes trust anchors and algorithm policy from outside the pack being
verified. Neither document is adopted here, and no conformance to either is claimed.

## 9 Reporting

**Candidate text.**

> A verifier that evaluates an AnchorRecord reports these results separately, each as a P1 value:
> existence (the commitment and an acceptable anchor proof); content binding (the Merkle root, the leaf
> rule and the events supplied); attribution (section 4); completeness (the count, range and policy
> members against the batch supplied, as in P12 §2); and linkage (section 6). A verifier MUST NOT report
> one combined result in place of these without also reporting them. Report assessed scope,
> time bound/order, policy and dependency; where relevant also report renewal continuity,
> plaintext availability (an observation, not a new verdict), and key-destruction evidence.
> Aggregate only required checks of the stated claim under P1, not optional dimensions.

**Source note: vocabulary.** ETSI EN 319 102-1 V1.4.1 defines "proof of existence" (clause 3.1) and has
a past-signature validation building block (clause 5.6.2.4). P1 already takes its three values from
that standard. Whether the reports of this section should use its sub-indications as reason codes is
open point 11; the sub-indication table was not re-read for this note.

## 10 Open points

1. Choose and validate a SCITT mapping (§4), including actual VDS entry rule, detached bytes,
   issuer/subject and exact inner/outer association; compare alternative constructions.
2. Resolve P2 policy digest encoding, authority and historical version selection; align CP-004.
3. Select key digest encoding and algorithm/role identifiers; retain P12 §3–4.
4. Decide pending predecessor handling, genesis and independently trusted stream scope.
5. Resolve R3 original EventHash preimage, leaf encoding and detached-object associations.
6. Decide when late/unsigned event evidence is acceptable by profile and claim.
7. Define renewal actor authority, retention/deletion, exact manifest and renewal graph.
8. Resolve R6 timing bounds/order, cutover policy and deadlines; an upper bound is insufficient
   to identify a signing interval spanning cutover.
9. Select legacy verification rules without rewriting historical signed material or pretending
   historical root-only records meet the proposed stronger checks.
10. Decide domain separation/framing and encoding with P12 and each profile.
11. Reconcile P1/F9 reporting dimensions and independently evidenced equivalent historical paths.
12. Resolve protected target policy, authorized fallback and transition proof representation.
13. Select coordinated framework/profile review order with VCP-CP-2026-004 before fixing bytes.
    Since 13 December 2026 the profile reviews CP-2026-004 as CP-2026-008 and CP-2026-009; the
    [register's dated note](../CHANGE-002-CANDIDATES.md#vcp-review-status-2026-12-13) records the
    dates and where CP-2026-009 differs from sections 3 to 7.
14. The signer identifier in the leaf input (section 7, item c) is retained for as long as the leaf
    input is retained, and hash-tree renewal needs the leaf input. Where the identifier names a natural
    person, this meets §6.3 and retention limits. A key digest or a pseudonymous identifier in the leaf
    is an option; it moves the question to where the mapping to a person is kept.
15. A producer that does not renew can later dispute its own records. Holder renewal (section 8)
    answers this only if a holder has the bytes in time. Whether a profile should recommend that a
    party receiving an Evidence Pack obtain its own anchor over what it received is undecided.

## 11 Proposed review evidence (not executed)

- A statement with count, range or policy altered and re-signed, checked against a commitment over the
  original statement and signatures.
- A record with two declared signatures and one removed; the same record with the declaration edited and
  re-signed under one key, checked against the original commitment.
- A policy that requires two signatures applied to a record that declares one; the same record under an
  earlier policy version selected by an anchor-evidenced time.
- Three consecutive records with the middle one withheld; two records at one position with different
  commitments; a first record whose `previous` is a digest.
- An event whose signature is replaced after the batch closes, under a leaf rule that covers signatures
  and under one that does not.
- A proof renewal made in time, one made late, and one made by a holder; a hash-tree renewal over a full
  batch, over a declared partial scope, and over an old root only.
- Retired EventHash with digest-only leaves versus original byte renewal; missing originals;
  retained ciphertext and missing DEK versus destruction evidence; full versus partial coverage.
- Valid outer SCITT Receipt with substituted inner envelope, removed/duplicate signature slots,
  late signatures, authenticated anchor without signing lower bound, policy cutover ambiguity,
  direct valid historical evidence without renewals, and unauthorized fallback.
- Two independently written implementations given the same statement, to compare signed bytes and
  commitment. See [LTEP design note](../ltep/README.md) for additional proposed outcomes.

Vectors are not supplied. As in P12, they should be written by more than one party after the text is fixed.

## 12 What this draft does not change

- No normative text, CHANGE-001, profile, dataset, signed artifact or experiment.
- VAP has no monitoring, intervention or override role (§4.4.4); nothing here adds one.
- A valid signature set and a verified anchor proof show that the committed bytes existed by a certain
  time and were signed with certain keys. They do not show who controlled the keys, that the statement is
  true, or that the batch contains every event that occurred (§1.6; Appendix A, Pre-measurement drop).
- No algorithm is added, removed or given a date. No current algorithm break is asserted.
- VCP v1.2, CAP v1.0, CPP v1.4 and the DAP and SMP Working Drafts are not changed.

## 13 Decisions needed before a normative proposal

1. An operative change path ([governance/PROPOSED-CHANGE-PROCESS.md](../../governance/PROPOSED-CHANGE-PROCESS.md),
   section 1) and a formal identifier.
2. Whether P1 is adopted first.
3. Whether sections 3 to 8 are decided as one change, as the register's proposed design order suggests,
   or separately.
4. The construction for several signatures (open point 1), before any profile fixes bytes.
5. Order relative to VCP-CP-2026-004, so that the framework text is not written to fit a profile decision
   after the fact, and the reverse. One option, recorded as a recommendation only: review this
   abstract text and the VCP byte contract in the same cycle; fix bytes in the profile first, because
   only the profile has a change procedure under review; make agreement of independently written
   implementations on shared vectors a condition of accepting those bytes; and turn the framework text
   into requirements after that. Status on 13 December 2026: the profile's change procedure is in
   effect and its reviews of CP-2026-008 and CP-2026-009 are open; no review of this text is open
   ([dated note](../CHANGE-002-CANDIDATES.md#vcp-review-status-2026-12-13)).
6. Vectors, written by more than one party, after the text is fixed.

Any normative change follows VAP v1.2 §10.3.

## Sources

- RFC 4998 (Evidence Record Syntax): <https://www.rfc-editor.org/rfc/rfc4998>
- RFC 3161 (Time-Stamp Protocol): <https://www.rfc-editor.org/rfc/rfc3161>
- RFC 9052 (COSE structures and signing inputs), §4: <https://www.rfc-editor.org/rfc/rfc9052>
- RFC 9943 (SCITT Signed Statements), §§6–6.3: <https://www.rfc-editor.org/rfc/rfc9943>
- RFC 9955 (Hybrid Signature Spectrums), sections 1.3.3 and 1.3.4: <https://www.rfc-editor.org/rfc/rfc9955>
- RFC 9964 (ML-DSA for JOSE and COSE), sections 5 and 7.2: <https://www.rfc-editor.org/rfc/rfc9964>
- RFC 4810 (Long-Term Archive Service Requirements), section 4.4.2: <https://www.rfc-editor.org/rfc/rfc4810>
- `draft-ietf-jose-pq-composite-sigs-07` (23 November 2026, work in progress): <https://www.ietf.org/archive/id/draft-ietf-jose-pq-composite-sigs-07.txt>
- ETSI EN 319 102-1 V1.4.1 (2024-06), clauses 3.1, 4.3.3.1, 4.3.3.4 and 5.6.2.4 (the last from the table of contents only): <https://www.etsi.org/deliver/etsi_en/319100_319199/31910201/01.04.01_60/en_31910201v010401p.pdf>
- ETSI TS 119 511 V1.2.1 (2025-10), clause 4.2 and OVR-6.5-06, OVR-7.14-02, OVR-7.15-03: <https://www.etsi.org/deliver/etsi_ts/119500_119599/119511/01.02.01_60/ts_119511v010201p.pdf>
- P12 and P1 drafts in this repository; register sections 7 and 8 at the baseline commit
- VCP-CP-2026-004 draft, section 4: <https://github.com/veritaschain/vcp-spec/blob/083f90c32d4b6575f3c7e1f4f9651f90d2c5916d/proposals/integrity-2026-10-24/normative-change-draft.md>
- `draft-kamimura-scitt-vcp-07`, section 9: <https://www.ietf.org/archive/id/draft-kamimura-scitt-vcp-07.txt>

## 日本語要約

**Revision 0.2（未採択・正式番号／対象版未定）。** P13はLTEP（R7、仮称）の共通エンベロープ候補であり、独立した仕様ではありません。

| 項目 | 変更候補 |
| --- | --- |
| 共通保護文 | 署名スロットと署名構造、ポリシーダイジェスト・版、許可対象を束縛。実際のCOSE署名入力と共通文を区別 |
| SCITT | 内側VAP複数署名と外側COSE_Sign1を結ぶ候補。各署名・結合・Receiptは別々に検証 |
| 適用時刻 | アンカーの存在時刻上限だけでは署名時刻の下限は分からない。切替をまたぐ不確実性を明示 |
| 外部アンカー | 許可済み代替先と別途承認を要する移行を区別。新しい証明に古い時刻を割り当てない |
| リーフ・連結 | 事後署名は元のアンカーの対象外。ストリーム競合は同じ権限・範囲の真正な記録を比較 |
| LTEP | 正確なEventHash入力・原本・過去の証拠を新ハッシュで保護。旧ハッシュだけの再ハッシュは禁止候補 |
| 検証 | 直接検証が成立する場合と更新が必要な場合を区別。保持者の更新は原署名者への帰属を再現しない |
| 暗号学的シュレッディング | 暗号文の存在・完全性、平文の利用可能性、鍵破棄証跡を分ける。元イベントを書き換えない |

[詳細設計案](../ltep/README.md)を参照。P1、P2、P12、R1–R8、VCP-CP-2026-004の依存関係と既存変更管理は維持。
この文案に対するベクタと独立検証はありません。同じ変更で追加された限定的なローカル実験は `experiments/ltep/` に別途記録しています。
規範的本文、CHANGE-001、プロファイル、署名済み証拠は不変です。

**12 月 13 日の状況注記（要件の変更なし）：** VCP 側は変更管理手続を発効させ、CP-2026-004 を CP-2026-008／009 に
分けて公開レビューを始めました（いずれも未採択）。本文案のレビューは開いていません。CP-2026-009 と本文案 3〜7 節の
文面の違い（バッチ間の連結、リーフの範囲、署名の組、アンカー先、結果の語）は
[登録簿の同日付の注記](../CHANGE-002-CANDIDATES.md#vcp-review-status-2026-12-13)に記録しています。

**12 月 5 日夜の出典確認で足した注記（要件の変更なし）：** この署名の組は RFC 9955 の Weak Non-Separability に当たり、
検証器が独立に信頼するポリシーを適用する場合にだけ剥ぎ取りを検出できます。RFC 9964 は ML-DSA の `ctx` を空文字列に固定している
ので、領域分離は署名対象バイト列の中に置く必要があります。バッチ後の署名は、署名値を覆う別のコミットメントがアンカーされるまで
帰属を `INDETERMINATE` とします（ETSI EN 319 102-1 の考え方）。更新者の署名は更新行為の記録であり、内容の信頼の根拠にはしません
（RFC 4810 §4.4.2、ETSI TS 119 511）。未決事項に、リーフ内の署名者識別子と個人データ、受領者による自前のアンカーを追加しました。
