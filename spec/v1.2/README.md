# VAP Framework Specification v1.2

**Document ID:** VSO-VAP-SPEC-001
**Version:** 1.2.0
**Status:** Draft Specification (Draft 3)
**Date:** 2026-09-01 (publication folds G-2, H-2, A-4 applied 2026-09-28; post-publication folds L-1, L-2, L-3, H-3, H-4, H-5 applied 2026-10-06; post-publication fold B-5 corrected 2026-10-09; CAB-independence errata applied 2026-10-21 JST; VCP compatibility-status corrections dated 2026-10-24 JST, §5.1, §10.4, Declaration and Appendix B; commercial disclosure and CAP mapping-status follow-up dated 2026-10-24 JST; cross-profile consistency errata E-2026-10-25 applied 2026-10-25 JST; publication-status clarification E-2026-10-27 dated 2026-10-27 JST; G-2 inline commercial-claim withdrawal marker added 2026-11-02 JST; vendor-neutrality wording E-2026-11-05 dated 2026-11-05 JST; Appendix D and ERRATA)

VAP (Verifiable AI Provenance Framework) is a metaframework. It defines the
common requirements that domain profiles (VCP, CAP, CPP, OAP, MAP, PAP, …) and
cross-cutting capabilities (DAP, SMP) inherit. It makes AI decision records
auditable, attributable, and — at anchor granularity — completeness-verifiable
after the fact. It does not prevent, block, or intercept any AI behaviour.

---

## Implementation status (mandatory disclosure)

The published September 2026 baseline reports **zero external implementations** of VAP or any VAP
profile, and **zero Evidence Packs accepted in any proceeding**.

**Commercial disclosure correction — 24 October 2026:** the previously published paid-service contract figure and associated commercial details have not been substantiated through reconciliation with primary records. The claim is withdrawn pending verification; this does **not** establish a count of zero. No verified contract count, customer count or revenue figure is asserted here. Commercial activity is separate from external implementation, independent validation and Evidence Pack acceptance. See the [dated correction and counting criteria](https://github.com/veritaschain/vap-spec/blob/main/disclosures/2026-10-24-commercial-contracts.md). Fixed distributions and historical evidence remain unchanged.

VAP has not been adopted by, and carries no standing within, the IETF,
ISO/IEC JTC 1/SC 42, ITU-T, or any other established standards body. The
related Internet-Drafts are individual submissions (§11.4).

---

## Documents

| File | Content | SHA-256 |
|------|---------|---------|
| [`VAP_Framework_Specification.md`](VAP_Framework_Specification.md) | VAP Framework Specification v1.2.0, Draft 3 (normative) | `a35d5e082fd4b2f9921a78b1a71df263018320375e09fa18cf81533a18a19998` |
| [`VSO-VAP-CHANGE-001.md`](VSO-VAP-CHANGE-001.md) | VAP v1.1 → v1.2 Change Proposal — normative annex / change-control record (§1.7) | `ec781c81b2869f06ccb53de12927da868d7990e1eea42ba8a0369425b0089fca` |

Version numbers identify documents; the SHA-256 digests above fix their exact
content. Where the specification and VSO-VAP-CHANGE-001 differ in detail, the
specification prevails (§1.7).

### Digest history of the specification text

The specification remains a pre-release draft. Review findings fold into it
with a disposition record (Appendix D), and each fold produces a new digest.
Earlier texts remain available in the repository history at the commits listed.

| Date | Text | SHA-256 |
|------|------|---------|
| 2026-09-28 | Draft 3 as published (publication folds G-2, H-2, A-4); commit `1267670a7f46284e141d190e802eb93bdee092e6` | `1a93fd0610cf7337d76e9c651e749cd512cdc7abda726c1135c05c5d2673d51c` |
| 2026-10-06 | Draft 3 with post-publication folds L-1, L-2, L-3, H-3, H-4, H-5 (editorial; no normative requirement, field, or conformance level changed) | `67e9b2c20f7adecf00ef6df8f2f245673cd66bb91455eb8336142f1f8f9c7e0d` |
| 2026-10-08 | Draft 3 with post-publication fold B-5 (VCP v1.2 Released); prior editorial folds retained | `5bff84fca2e931f717d7dcba2651f1a7c9cf2d9b0078da5f504f61f81f1e8a09` |
| 2026-10-09 | B-5 corrected: VCP GA wire-contract changes and historical RC1 baseline distinguished | `6f588abdd2fb37a108058bc7a16c1124d1cabc414d28e9a71d7ed14511ba8ebc` |
| 2026-10-21 | Draft 3 with the CAB-independence errata (2026-10-21 JST). Version and status unchanged (v1.2.0, Draft Specification, Draft 3). Earlier rows in this table are unchanged | `dbe2439d6d138929b48697cd0545a5c8324059ab032732b9a9122f993fde9f48` |
| 2026-10-24 | Draft 3 with the VCP v1.2 compatibility-status correction in §10.4: integrity alignment under review; full conformance not established; mapping outstanding. Status claim only; normative requirements and earlier digest-history rows unchanged. Experimental extensions remain unadopted; independent third-party reproduction remains unestablished | `fc7877ae9cb33a4b95bd7ad539e76dc830d398a21e16caec7689795f46ec5e12` |
| 2026-10-24 (follow-up) | Draft 3 status-consistency correction: VCP v1.1 receives the same review status as v1.2; §5.1 and the Declaration retain first-implementation history without proven-origin or reference-profile conformance claims; §10.4 clarifies §1.7 precedence over historical CHANGE-001 CH-11 / Annex A compatibility claims. Normative requirements and CHANGE-001 are unchanged. Earlier digest rows are preserved. Experimental extensions remain unadopted; independent third-party reproduction remains unestablished | `a966a6d6de00f84a4d3fc1d6188b833aac0714f50fa7088b87bd475b307d4a3f` |
| 2026-10-24 (disclosure / mapping follow-up) | Current commercial disclosure propagates the dated withdrawal without asserting a replacement count; CAP mapping publication acknowledged with unresolved divergences and no conformance claim. Historical G-2 and digest rows preserved. Normative requirements and fixed artifacts unchanged; experimental extensions unadopted, independent reproduction unestablished | `24a961ddd419298d02b2cc2b8015d6e058501a2411ffa9a744a218bf110ac6bf` |
| 2026-10-25 | Draft 3 with errata E-2026-10-25 (cross-profile consistency): Internet-Draft revisions in §11.4; VCP timing, Gold target and VCP-ANCHOR attributions in §2.2.1, §5.1.2 and §5.1.3 restated as VCP v1.2 gives them; CPP Internet-Draft title correction noted in §2.2.6. No requirement, field, conformance level, registry or compatibility status changed. Earlier digest rows preserved | `da7c1b6e4bd7786459bf4ea6c25f0966314896cfed416ae3675eef97018a028b` |
| 2026-10-27 | Draft 3 with erratum E-2026-10-27: current VCP status wording identifies specification GA and separates publication from implementation production readiness. Normative requirements, release dates and tag, compatibility status, CHANGE-001 and fixed artifacts are unchanged. Earlier digest rows preserved | `429ae7765438625adfb5ba66c380b4c2108de3c1be78e376422f25348346e415` |
| 2026-11-02 | Add the already-published commercial-claim withdrawal directly to historical G-2, with a disposition entry. Original G-2 text and noncommercial baseline preserved. No requirement, field, conformance level, CHANGE-001, release status or historical digest row changed | `4eef5270fbd08bc1ffbae8f08d8bcb41a7f961a70b4a8e4edb75d6f2af280583` |
| 2026-11-05 | Draft 3 with erratum E-2026-11-05: the §10.1 identity sentence no longer says that VSO maintains strict vendor neutrality. VSO aims for vendor neutrality through public procedures and conflict-of-interest management. The CAB-independence requirement and the current-registry paragraph are unchanged. No requirement, field, conformance level, CHANGE-001 or historical digest row changed | `a35d5e082fd4b2f9921a78b1a71df263018320375e09fa18cf81533a18a19998` |

Note (2026-10-25): the 2026-10-08 text existed only at branch commit `b2c649e`; `main` went from `1771fdb` (`67e9b2…`) to `47bbeb5` (`6f588a…`) via #9.

---

## What changed from v1.1

v1.2 is a **framework-compatible / certification-stricter** revision. All
v1.1-conformant event data remains valid; there are zero wire-format breaking
changes.

| Area | v1.1 | v1.2 |
|------|------|------|
| Sequencing (INT-003/004) | Hash chain (PrevHash) MUST | **Cryptographic Sequence Verifiability** MUST; PrevHash OPTIONAL (INT-004a), profile-mandatable |
| External anchoring (INT-006) | SHOULD | **MUST at all conformance levels**, including VAP-Core |
| Anchor continuity (INT-007) | — | MUST (fallback target, failover window, local AnchorRecord retention) |
| Completeness Invariant (INT-008) | — | MUST — post-anchor omission / split-view detectable at batch granularity |
| Recovery operations (INT-009) | — | MUST be bounded, recorded, authorized (when used) |
| Crypto-shredding | Mechanism only | **ERASURE event** + legal-scope clause (§6.3) |
| Policy identification | — | `policy` object in every event (§7.1) |
| Cross-party provenance | — | XREF, TRC-005 (OPTIONAL; MUST-level when used) |
| SCITT / COSE | — | Opt-in normative alignment with **RFC 9943** / **RFC 9942** (§11.3) |
| PQC | DILITHIUM2 / FALCON-512 "Future" | **ML-DSA (FIPS 204)** / **FN-DSA (FIPS 206, draft)** EXPERIMENTAL; hybrid dual signatures |
| Cross-cutting capabilities | — | §4.6: DAP (VAP-AGENT), SMP (VAP-SLEEP) |
| Legal scope | — | §1.6 Non-Guarantee Statement (normative) |

Migration grace periods for v1.1 conformance claims: VSO-VAP-CHANGE-001 §5.

---

## Profile and capability registry (from §4.5.2 / §4.6.2)

The specification's registry prevails over any badge, website, or press
material that disagrees with it.

| ID | Domain / scope | Status | Where |
|----|----------------|--------|-------|
| **VCP** | Finance / Algorithmic Trading | v1.2 Released (specification GA, 2026-07-06) | [veritaschain/vcp-spec](https://github.com/veritaschain/vcp-spec) |
| **CAP** | Content / Creative AI | v1.0 Released | [veritaschain/cap-spec](https://github.com/veritaschain/cap-spec) |
| **CPP** | Capture Provenance | v1.4 Released | [veritaschain/cpp-spec](https://github.com/veritaschain/cpp-spec) |
| **OAP** | Observed Artifact Provenance | v0.1.1 Working Draft | VSO-VAP-OAP-001 |
| **MAP** | Medical / Healthcare AI | v0.1.2 Working Draft | VSO-VAP-MAP-001 |
| **PAP** | Public Sector / Government AI | Partial Draft (Track B v0.2.0) | VSO-VAP-PAP-001 |
| IAP | Industry Accountability | Announced | — |
| DVP / AAP / EIP | Automotive / Aviation / Energy | Planned | — |
| **DAP** (capability) | Delegated Access Provenance (VAP-AGENT) | v0.1.0 Working Draft | VSO-VAP-DAP-001 — [capabilities/](../../capabilities/README.md) |
| **SMP** (capability) | Self-Modification Provenance (VAP-SLEEP) | v0.2.0 Working Draft | VSO-VAP-SMP-SPEC-001 — [capabilities/](../../capabilities/README.md) |

Released / GA identifies specification publication, not implementation production readiness. VCP's [known issues](https://github.com/veritaschain/vcp-spec/blob/main/spec/v1.2/README.md#known-issues-in-v12-informative) remain open.

CAP v1.0 has published a [draft mapping](https://github.com/veritaschain/cap-spec/blob/beb0c44d0991ce191999949db3276471d92eb44e/docs/conformance/CAP-v1.0-VAP-v1.2-Draft3-Conformance-Mapping.md) against VAP v1.2 Draft 3; it identifies unresolved divergences and does not establish conformance. CPP v1.4's mapping remains unpublished. Full conformance has not been established for either profile (§10.4). For VCP v1.1 and v1.2, integrity alignment with VAP v1.2 is under review; full conformance has not been established and the clause-level mapping is outstanding.


## Known issues in v1.2 (informative)

Recorded 13 November 2026 (JST) in a first-party review of `main` at
`b92955667f94e9c00a061b8c600500939a08c1e2`. These entries are informative. They
change no requirement, field, conformance level, registry entry or
compatibility status. The specification text and VSO-VAP-CHANGE-001 are
unchanged; their digests are the ones in the [Documents](#documents) table.
Resolving them needs a decision under a change path that is not yet operational
([governance/PROPOSED-CHANGE-PROCESS.md](../../governance/PROPOSED-CHANGE-PROCESS.md)).

| Location | Issue |
|----------|-------|
| §1.7, §10.1, §10.3, Appendix B; CHANGE-001 header and Annex D; [CONTRIBUTING.md](../../CONTRIBUTING.md) | The specification shows a Technical Committee with seven working groups and an Advisory Board, assigns change decisions to a Technical Committee vote, attributes v1.0.0 and v1.1.0 to the "VSO Technical Committee", and calls the CHANGE-001 decision log a Technical Committee decision log. No membership, appointment record or decision record of a VAP Technical Committee, working group or Advisory Board has been published. VCP records the same gap for its revision history ([VCP v1.2 README](https://github.com/veritaschain/vcp-spec/blob/749b145e2d582efa8fea207ce5bcccf5b38003a5/spec/v1.2/README.md), [VCP-DR-2026-001](https://github.com/veritaschain/vcp-spec/blob/749b145e2d582efa8fea207ce5bcccf5b38003a5/decisions/VCP-DR-2026-001.md)). |
| Header, §1.7; CHANGE-001 header | The specification calls VSO-VAP-CHANGE-001 a normative annex. CHANGE-001's own status line reads "Change Proposal — Draft for Technical Committee Review", and its preamble says it becomes a normative annex upon adoption. No adoption record has been published. Where the two texts differ in detail the specification prevails (§1.7); this entry does not decide CHANGE-001's status. |
| CHANGE-001 §5 | The grace periods run from "VAP v1.2 publication" (P+3m, P+6m), but P is not defined. Draft 3 was published on 2026-09-28 and remains a Draft Specification. Neither text says whether that publication, or a later release under §10.3 step 5, starts the periods. |
| §8.2 | Profiles MUST publish a sequence-mechanism matrix per conformance level. No profile publishes a document identified as that matrix (VCP `749b145`, CAP `922e05e`, CPP `3ff148b`). Parts of the content exist: VCP's tier table and `VerificationDepth` field, and CAP's tier requirements, whose draft mapping records the gap as I06. CPP's mapping is unpublished. |

Recorded 21 November 2026 (JST) in a first-party static review of `main` at
`daaede234eeea94b1bf5473a29d743e147f640d8`. Informative; no requirement, field or mapping is changed.

| Location | Issue |
|----------|-------|
| §5.1.4 Regulatory Mapping | The table lists "MiFID II RTS 25" against `ClockSyncStatus`. RTS 25 (Delegated Regulation (EU) 2017/574) was repealed with effect from 2 March 2026; business-clock synchronisation is now set by [Delegated Regulation (EU) 2025/1155](https://eur-lex.europa.eu/eli/reg_del/2025/1155/oj), Articles 11–16. The row has not been re-checked against the replacement text. The repository README and the VAP-AT programme page were updated on 20 November 2026; the specification text is unchanged. |

Recorded 4 December 2026 (JST) from the first-party, AI-assisted review of
30 November 2026 (`main` at `9bc57150432a1698e01c6560d42ff6ebe88391c9`;
[review record](../../maintenance/2026-11-30/first-party-integrity-review.md)).
Informative; no requirement, field, conformance level, registry entry or
compatibility status is changed, and the specification text is unchanged. The
two entries are questions R1 and R3 of the
[preparation register](../../proposals/CHANGE-002-CANDIDATES.md), which lists
four more (R2, R4, R5, R6). None is adopted, and the review has not been
independently reviewed.

| Location | Issue |
|----------|-------|
| INT-006, INT-008, §4.1.4, §4.1.7, §7.5, §11.1, Appendix A (Omission-evidence); the INT-008 row of [What changed from v1.1](#what-changed-from-v11) | These passages describe split-view presentation as detectable by a verifier holding the anchor. The §7.5 AnchorRecord carries no reference to an earlier AnchorRecord and no position in a sequence, and §4.1.4 accepts an RFC 3161 Time-Stamp Authority as an anchor target. A time-stamp token is evidence that a datum existed before a given time ([RFC 3161](https://www.rfc-editor.org/rfc/rfc3161), section 1); it does not relate one request to another. With such a target, a producer can anchor two different batches for one period and present each to a different party, and each passes when read alone; a batch that is anchored and then withheld leaves no trace in the batches that are presented. Whether split view is detectable therefore depends on the anchor target class, and the text does not establish it for the time-stamp class. In a first-party run on the experimental interoperability demo, two packs for one pinned scope with different roots both passed when all three role keys signed both. Register question R1. |
| INT-003, §4.1.3 (Mechanisms A and B), §7.1 | Three passages define the hashed bytes differently. INT-003 hashes the event's canonicalized form, and the event contains `security.event_hash`. Mechanism A hashes Header, Payload and `prev_hash`, but §7.1 has no member named Payload. Mechanism B's leaf is `canonical(E)`, and E contains members that are bound only when the batch closes. Under a reading that leaves `policy` or `accountability` outside the hash, those members can change without changing `event_hash` or a signature computed over it. This is a reading of the clauses; it was not demonstrated against an implementation. Register question R3. |

Recorded 5 December 2026 (JST; first-party, AI-assisted static review at
`53da499184ca4402a9aa2025a12edcbe905f3b2b`). Informative only; no specification, algorithm registry, wire
format, policy or verdict rule is changed.

| Location | Issue |
|----------|-------|
| §6.2.1; §4.1.4; INT-006/007 | The fixed logical-qubit estimate is undated and not tied to a specified circuit and resource model. The statement that hash-based integrity survives quantum attacks on signatures is too broad: a hash commitment does not independently establish its historical authenticity, time or signer. Signed timestamps, checkpoints and Receipts depend on their own algorithms and trust inputs. PoW inclusion also depends on chain security and independently established historical context. The "public blockchain" class of §4.1.4 also covers proof-of-stake chains, where finality is reached by validator votes ([ethereum.org, Gasper](https://ethereum.org/developers/docs/consensus-mechanisms/pos/gasper/)); those votes are signatures. Record the property and assumptions for each target class, not a permanent guarantee. |
| INT-007; §7.5; §9.3; §6.2 | Fallback, failover and local retention address target availability, but do not specify renewal before signature, hash or trust-context deterioration. The original statement, signatures, proofs, verification policy and trusted historical context need preservation; changing the tree hash also requires the retained underlying data, not merely hashing the old root again. See [RFC 4998 §§1.2, 5](https://www.rfc-editor.org/rfc/rfc4998) and register R7. |
| §4.1.5; §6.1.1–§6.2.2; §7.1; §7.5 | The hybrid scheme makes classical signatures authoritative and PQC members optional; deletion or substitution may not be detectable under the current coverage/policy rules (R5). The hash security description does not distinguish preimage, second-preimage and collision resistance; the registered hash alternatives do not include a wider-output migration candidate. SLH-DSA is not in the signature registry. §4.1.5 and §6.1.2 list "ML-DSA (FIPS 204) (formerly DILITHIUM2)" and "FN-DSA (FIPS 206, draft) (formerly FALCON-512)" without a parameter set, a pure or pre-hash variant, or a context string, and the profile and capability enums carry the identifiers `DILITHIUM2` and `FALCON512`; both entries are lattice-based. §6.2.2 makes the classical signature authoritative "until profiles declare otherwise", and no profile defines such a declaration. [NIST IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf) (final, 27 October 2026), Table 2, deprecates EdDSA after 2030 and disallows it after 2035; its Table 3 lists ML-DSA, SLH-DSA and the SP 800-208 schemes, and not FN-DSA. These are review questions, not evidence that SHA-256 or ML-DSA is currently broken. See R5 and R8. |
| §6.3.1–§6.3.4, §7.4–§7.5, INT-007 | Long-Term Evidence Preservation (LTEP, working name) is proposed as a cross-cutting Shared Assurance Core mechanism, not a new profile or adopted requirement. Renewal over retained ciphertext must be a separate commitment, not an ERASURE-triggered replacement of the original EventHash. Separate integrity/existence of committed ciphertext, plaintext availability, and independently assessed destruction evidence. See R7. |

The [preparation register, §7](../../proposals/CHANGE-002-CANDIDATES.md#7-integrity-questions-from-the-30-november-first-party-review)
records dependencies on R1–R3, R5, P1 and P12. No proposed outcome is adopted.

Recorded 25 December 2026 (JST) in a first-party, AI-assisted review of
regulatory and standards references (`main` at
`f122c0f33d11a262c6ee9f00ceb909d614947f1c`;
[review record](../../maintenance/2026-12-25/regulatory-reference-review.md)).
Informative; no requirement, field, conformance level, registry entry or
mapping is changed, and the specification text is unchanged. The review has
not been independently reviewed.

| Location | Issue |
|----------|-------|
| §1.6, §2.2.1, §12.2 | The text names CAT Rule 613 as a fixed reference. On 20 November 2026 the SEC proposed to rescind Rule 613 of Regulation NMS and to add a new Rule 17a-26, under which substantially the same information would be recorded and reported to the Commission or its designee ([Release No. 34-106950, File No. S7-2026-40](https://www.sec.gov/rules-regulations/2026/11/s7-2026-40); comments due 25 January 2027). It is a proposal: Rule 613 remains in force and these passages are accurate today. If a final rule is adopted as proposed, they would name a rescinded rule. Only the SEC's page for the proposal was read, not the release. |
| §5.1.4 Regulatory Mapping | Follows the 21 November entry. The replacement text has now been read. [Delegated Regulation (EU) 2025/1155](https://eur-lex.europa.eu/eli/reg_del/2025/1155/oj) repeals RTS 25 with effect from 2 March 2026 (Article 25) and applies Articles 11–16 from that date (Article 26). It also covers systematic internalisers, designated publishing entities, approved publication arrangements and consolidated tape providers (Article 11). For high-frequency algorithmic trading, Annex IV, Table 2 sets a maximum divergence from UTC of 100 microseconds and a timestamp granularity of 0.1 microseconds or better; RTS 25 required 1 microsecond or better. The §5.1.4 row states no accuracy figure, so its only defect is the repealed regulation name. |
| §4.1.5, §6.1.2, §12.1; the PQC row of [What changed from v1.1](#what-changed-from-v11) | These cite "FN-DSA (FIPS 206, draft)". NIST has published FIPS 203, 204 and 205. Its [project page](https://csrc.nist.gov/projects/post-quantum-cryptography) says standardization of the Falcon signature algorithm is under way, and [NIST IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf) §2.1.1 (final, 27 October 2026) says NIST is developing a FIPS for it. Neither records a published draft of FIPS 206, so "draft" reads as if a document can be consulted. The identifier `FALCON512` and the EXPERIMENTAL status are unaffected. The repository README row was reworded on 25 December 2026; the specification text is unchanged. |
| §11.4 | The ISO/IEC JTC 1/SC 42 row refers to "the relevant FDIS texts". [ISO/IEC 24970](https://www.iso.org/standard/88723.html) (AI system logging) is at stage 60.00, under publication, dated 24 October 2026, with no publication date yet. Its text has not been obtained and no assessment under VSO-GAP-SC42-001 has been made. Once it is published, "FDIS" will no longer describe it. |
| §12.2 (EU AI Act rows) | The rows are accurate against the OJ text of [Regulation (EU) 2026/1744](https://eur-lex.europa.eu/eli/reg/2026/1744/oj). Not recorded there: (1) Article 5(1), points (ba) and (bb), and Article 5(1a) and (1b), inserted by that Regulation, apply from 2 December 2026 (Article 113, third paragraph, point (a), as amended); (2) Articles 12, 19, 26 and 73 are not amended by it; (3) [Implementing Decision (EU) 2026/2274](https://eur-lex.europa.eu/eli/dec_impl/2026/2274/oj) publishes the reference of the first harmonised standard under the Act, EN 18286:2026 (quality management system), and no harmonised standard on record-keeping has been cited. VAP is not a harmonised standard and carries no presumption of conformity. |

Recorded 25 December 2026 (JST), after the entries above (`main` at
`099eb42fbaff83446b5ee2f0834983001e05c8ea`; first-party, AI-assisted).
Informative; no requirement, field, conformance level, registry entry or
mapping is changed, and the specification text is unchanged. The entry has
not been independently reviewed.

| Location | Issue |
|----------|-------|
| §11.1 (Non-Normative) | The passage lists SCRAPI (`draft-ietf-scitt-scrapi`) among the components that "remain Internet-Drafts and MUST NOT be cited as published standards". SCRAPI has since been published as [RFC 10103](https://www.rfc-editor.org/info/rfc10103), a Proposed Standard dated December 2026, from `draft-ietf-scitt-scrapi-11` ([RFC Editor announcement](https://mailarchive.ietf.org/arch/msg/scitt/fAOXGNrUgOvaA-V-LQO_Vy8Mo14/), 23 December 2026). For SCRAPI the statement is out of date, and RFC 10103 can be cited as a published RFC. The other two documents named there are still Internet-Drafts: the CCF receipt profile ([`draft-ietf-scitt-receipts-ccf-profile-08`](https://datatracker.ietf.org/doc/draft-ietf-scitt-receipts-ccf-profile/), in IETF Last Call until 7 January 2027) and CoRIM ([`draft-ietf-rats-corim-12`](https://datatracker.ietf.org/doc/draft-ietf-rats-corim/)). The opt-in requirements in §11.3 refer to RFC 9943 and RFC 9942 only and are unaffected. |

Recorded 28 December 2026 (JST) from the emails held by VSO (`main` at
`c4b67d5a32715eb246c9e9692c8e0c517cc08c90`; first-party, AI-assisted).
Informative; no requirement, field, conformance level, registry entry or
mapping is changed, and the specification text is unchanged. The entry has
not been independently reviewed.

| Location | Issue |
|----------|-------|
| §11.4 (ITU-T SG17 row); Appendix D, F-1 | The text says that liaison statement VSO-LS-SG17-001 was "returned by the TSB" against three criteria, one of them "a demonstrated interoperability requirement". The emails of 17 August 2026 record something else: SG17 had reviewed the information and planned no follow-up, and the document was not registered in the ITU-T database. The reply says "interoperability requirement", without "demonstrated", and lists the three points as alternatives. The statement that none of them is met remains accurate. See the [correspondence record](../../disclosures/2026-12-28-itu-t-correspondence.md). |

---

## Legal scope (§1.6, normative)

> VAP and its domain profiles define mechanisms for producing **cryptographically verifiable evidence** of AI system decisions. Conformance to VAP or any profile: (a) does **not** constitute compliance with the EU AI Act, GDPR, MiFID II/III, CAT Rule 613, NIS2, FDA SaMD guidance, or any other law or regulation; (b) does **not** constitute a legal determination that any technical mechanism (including crypto-shredding) satisfies a specific legal obligation; (c) does **not** warrant the correctness, fairness, or safety of the underlying AI decisions — only the integrity, completeness (at anchor granularity), and attributability of their records. VAP generates evidence; competent authorities and courts evaluate it.

Events that were never measured or recorded (pre-measurement drop) are outside
the reach of any provenance mechanism, by construction.

---

## Previous version

[v1.1](../v1.1/) (2025-12-11) is retained for reference and is superseded by
this version for all new work.

---

<p align="center">
  <strong>VeritasChain Standards Organization</strong><br/>
  <em>"Verify, Don't Trust"</em>
</p>
