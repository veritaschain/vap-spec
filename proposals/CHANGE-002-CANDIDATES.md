# CHANGE-002 preparation register — candidate work only

**Status: administrative discussion draft; not a formal change proposal or adoption record.**
**Prepared:** 11 November 2026 (JST). **Target release:** undecided.
**Scope assignment, formal proposal identifiers and authorized reviewer:** unresolved.

This register makes the existing work reviewable without assigning it to
`VSO-VAP-CHANGE-002`. That identifier appears in
[CHANGE-001 Annex C](../spec/v1.2/VSO-VAP-CHANGE-001.md) for deferred work;
it must not be silently reused for a different omnibus proposal. Reconciliation
with the maintainer's complete register is still required. Row labels below
are local navigation aids, not formal proposal numbers.

Baseline reviewed: VAP v1.2.0 Draft 3 at repository
[`1ce71a66f55d9a20728213b7c3a8bb79270ae579`][baseline], specification SHA-256
`a35d5e082fd4b2f9921a78b1a71df263018320375e09fa18cf81533a18a19998`.
No normative specification, CHANGE-001, profile registry, frozen dataset,
signed archive or prior adoption record is changed by this register.

## 1. Subjects already deferred in CHANGE-001

| Row | Existing reference | Deferred subject | Preparation still needed |
| --- | --- | --- | --- |
| D1 | Annex C.1 | Assess generalizing later VCP evidence-bundling, clock-evidence, change/configuration and related regulatory-evidence constructs | Pin actual final VCP sources; distinguish published constructs from the historical working-draft list; decide framework versus profile scope |
| D2 | Annex C.2 | Consider elevating INT-005 signatures from SHOULD to MUST | Assess TEE-only and constrained-device cases, compatibility, signature formats and profile impact |

The current normative obligations remain unchanged while these subjects are
deferred. Mention in Annex C is not accepted replacement text.

## 2. Fourteen current proposal directories

All entries below remain **unadopted**. This directory inventory does not make
them fourteen formal change proposals or assign any to CHANGE-002. Each proposal's
own dated baseline, experiments and preserved artifacts remain authoritative
for what it actually contains.

| Row | Source | Current kind | Proposed disposition to review |
| --- | --- | --- | --- |
| P1 | [Three-valued verification, revision 0.2](three-valued-verification/README.md) | Unnumbered discussion draft | Candidate core algorithm amendment; evaluate `INVALID > INDETERMINATE > VALID` with exact replacement clauses and missing-input tests |
| P2 | [Declared scope and advance commitment, revision 0.1](declared-scope-precommit/README.md) | Unnumbered discussion draft | Separate present INT-008 batch binding from a proposed advance expected-set commitment; assess trust, timing and omission boundaries |
| P3 | [Incident-derived evidence bindings](incident-evidence-bindings/README.md) | Informative discussion and local experiments | Identify reusable evidence relationships; do not import incident-specific assumptions into normative requirements without review |
| P4 | [Cloud workload credential evidence](cloud-credential-evidence/README.md) | Informative design and local experiments | Review key/workload/permission, observation and session-state bindings for possible profile or capability work |
| P5 | [Payment API authorization evidence](payment-api-evidence/README.md) | Informative design and bounded local pilots | Review exact request/authorization/execution/recovery bindings, keeping evidence and enforcement separate |
| P6 | [Wallet authorization evidence](wallet-authorization-evidence/README.md) | Informative proposal and experiment | Review delegation and wallet-specific semantics without adopting DAP or a generic wallet profile |
| P7 | [School AI alerts and evaluation configuration](school-ai-evaluation-evidence/README.md) | Informative design proposal | Review disclosure, alert handling and observed isolation evidence; no school or provider deployment is asserted |
| P8 | [Consumer-agent evidence](consumer-agent-evidence/README.md) | Informative design discussion | Review mandates, commercial disclosures, actions and retention evidence; no regulatory obligation or generic mandate schema is adopted |
| P9 | [Legal AI Profile (LAP)](legal-ai-profile/README.md) | Related external proposal, labelled VAP-LAP by its proposer | Separate possible profile-registration decision; outside the current §4.5.2 profile list |
| P10 | [Evidence for AI-assisted software changes](ai-assisted-change-evidence/README.md) | Informative research proposal and local experiment | Review the artifact, target, baseline, test, approval-condition and outcome bindings for reuse of existing core evidence relationships; no software-change profile, event code or Evidence Pack format is adopted |
| P11 | [Candidate text for five core subjects, revision 0.1](core-text-candidates/README.md) | Unnumbered discussion draft | Candidate wording for F7, F9, F11, F13 and the first part of F12 (section 4 below); review the open points listed under each subject before any of it is treated as replacement text |
| P12 | [Candidate text for three core repair questions, revision 0.1](integrity-text-candidates/README.md) | Unnumbered discussion draft | Candidate wording for the meaning and bytes of `bind`, the Ed25519 key and signature input policy, and numeric representation with Q-a (section 3 and section 5 below); depends on the third value proposed in P1; no vectors until the text is fixed |
| P13 | [Candidate text for one coordinated AnchorRecord statement, revision 0.2](anchor-statement-candidates/README.md) | Unnumbered discussion draft | Candidate wording for the signed statement, the signature set, the external commitment, linkage between batches, leaf coverage and an outline of renewal statements (P12 §2, R1, the second half of R3, R5 and R7 in section 7 below); depends on P1 and on P12 §3 and §4; if both go forward it replaces the candidate text of P12 §2; no vectors until the text is fixed |
| P14 | [Compromise of the hosting or execution environment](hosting-environment-compromise/README.md) | Informative discussion; no candidate text | Record of four gaps in the -04 Internet-Draft (signing keys on a compromised host, attribution decided by the compromised party, record availability while a provider is stopped, restore from backup), drawn from two public hosting incidents; decide whether candidate text for §8.1 is written and whether any part belongs to the VCP profile rather than the framework |

Row P10 was added on 21 November 2026 (JST). The directory was merged on
19 November 2026 ([vap-spec #75](https://github.com/veritaschain/vap-spec/pull/75)), after this
register was prepared; the register's baseline and the other rows are unchanged.
Whether P10 is handled as acceptance material for core work or as a separate
candidate has not been decided.

Row P11 was added on 28 November 2026 (JST). It is not a new subject: it holds
candidate wording for five of the subjects already listed in section 4, and those
subjects remain unadopted and unnumbered. The section 4 entries are unchanged.

Row P12 was added on 28 November 2026 (JST). It holds candidate wording for three
of the questions in section 3. Those questions remain open; section 3 is unchanged.
P-256 / ES256 is not covered by P12.

Row P13 was added on 5 December 2026 (JST). It is not a new subject: it holds
candidate wording for the proposed design order recorded in section 7 on the same
day. Those questions remain open, and section 7 is unchanged apart from a pointer.
No algorithm, identifier or date is selected by P13. Revision 0.2 addresses the PR #98
review findings: original-data hash-tree renewal, claim-level historical validation,
policy/time bounds, signature-slot inputs, SCITT mapping and authorized fallback.
The [LTEP lifecycle design](ltep/README.md) elaborates R7 using P13, not a new proposal
number or an independently adopted capability.

Row P14 was added on 17 December 2026 (JST). It records gaps found against the
-04 Internet-Draft ([vap-spec #140](https://github.com/veritaschain/vap-spec/issues/140));
it contains no candidate text and is not assigned to CHANGE-002. The register's
baseline and the other rows are unchanged.

A [working draft for the next revision](next-revision-working-draft/README.md) was
added on 21 December 2026 (JST). It shows the candidate text of rows P1, P2, P11,
P12 and P13 in place, at the clauses of v1.2.0 Draft 3 they target. It is a
compilation of those rows, not a new proposal: it adds no row, assigns nothing to
CHANGE-002, opens no review and changes no candidate text. The source proposal
files remain the place where each candidate is revised. The register's baseline
and rows are unchanged. The draft was first merged under the working label
"v1.3 Working Draft 1"; the version number was removed the same day, because no
version is assigned to the next revision and v1.2.0 is itself unreleased.

## 3. Core repair questions that need exact text

These questions are candidate review work, not settled changes:

| Question | Current clause to inspect | Required review material |
| --- | --- | --- |
| Three-valued verification | §4.1.3 | Explicit missing/unsupported input versus demonstrated mismatch rules; check aggregation; SDK/profile compatibility |
| Meaning and bytes of `bind` | INT-008 and §7.5 | Exact signed transcript, domain separation, included/excluded fields, canonical bytes, count/range/policy binding and independently recomputable vectors |
| P-256 / ES256 | §4.1.5 and §6.1.2 | A separately reviewed algorithm-registry proposal, curve/algorithm identifiers, signature encoding, validation policy and migration effects; no algorithm is added here |
| Numeric representation | §7.2 and §7.3 | Exact field domains and canonicalization rules; boundary vectors across languages; consequences for historical signed bytes |
| Ed25519 key and signature input policy | §4.1.5 and §6.1.2 | A reviewed framework-level policy and backend-independent acceptance criteria; a repair in the experimental interop demo is not normative adoption |

Do not use an experimental verifier PASS as evidence that these normative
questions have been resolved. Existing fixed evidence may remain
indeterminate, and external implementations and independent execution need
their own attributable records.

## 4. Additional subjects raised in the 11 November follow-up

**Status for every subject below: unadopted, unnumbered candidate work.**
The source for this addition is the maintainer's 11 November 2026 follow-up,
which lists eight omitted subjects as items 7–14 of a 10 November review.
The original `claude/VSO-REVIEW_事件総括_VAP組み込み提案_2026-11-10.md`
was not available in the reviewed checkout or supplied local source files.
The labels and ordering below preserve that supplied list; they are not an
independent reconstruction of the original report. Its exact wording, item
mapping and intended scope still need reconciliation with the source.

`F7`–`F14` are navigation labels only. The clause references identify existing
text to inspect, not clauses already amended. The decisions and tests below
are proposed preparation work; no fields, enums, wire formats or verdict rules
are adopted by this inventory.

### F7. Distinguishing evidence origins (出所の区別)

- **Existing text to inspect:** §1.5 Provenance; §4.2.2 `actor` and
  `input.sources`; §4.3.2 TRC-005 party roles; §9.3 Evidence Pack.
- **Question and rationale:** distinguish a producer's assertion, an external
  observation, a derived result and synthetic test data. A signed role label
  does not by itself establish the observer's independence or the truth of
  the observation.
- **Preparation required:** define source/control relationships, the evidence
  needed to substantiate each classification, derivation references, and which
  declarations are signed. Decide framework versus profile scope.
- **Review evidence:** cases with missing origin information, a producer
  relabelled as an independent observer, a derived result without its source,
  and synthetic data presented as an observed incident. Unsupported origin
  claims must remain explicitly unresolved under any proposed policy.

### F8. Resolution invariant (解決不変量)

- **Existing text to inspect:** §4.2.2 `outcome.status`; §4.3.2 TRC-005
  reconciliation states; §5.4's informative reference to OAP attempt closure;
  §9.3. These are not already a common resolution invariant.
- **Question and rationale:** confirm what the original report intends to
  resolve. One candidate is a declared action, attempt or request being linked
  to an evidenced outcome or an explicit unresolved state, rather than silently
  disappearing when no successful artifact is produced.
- **Preparation required:** identify the quantified population, stable
  identities, allowed transitions, closure evidence, time boundaries and
  conflict rules. Distinguish attempt closure from completeness, issue
  disposition and record correction; reconcile overlap with P2 before choosing
  exact invariant text.
- **Review evidence:** missing, duplicate, conflicting, late and timeout
  outcomes; an attempted action with no resulting artifact; and an unsupported
  claim that an unresolved action is resolved. Expected verdicts remain to be
  specified, not inferred from a successful signature check.

### F9. Evaluation dimensions (評価次元)

- **Existing text to inspect:** §1.6 non-guarantees; §4.1.3 verification
  procedures; §8.1 levels; §9.3 Evidence Pack; P1's proposed verdict model.
- **Question and rationale:** establish which dimensions an assessment reports
  separately, such as record integrity, bounded completeness, attribution,
  evidence availability and the truth or quality of the recorded assertion.
  Passing a cryptographic dimension must not silently answer a different one.
- **Preparation required:** define the chosen dimensions, their evidence
  requirements, unsupported/not-assessed treatment, aggregation and reporting
  rules. Reconcile those rules with P1 and §1.6's correctness, fairness, safety
  and legal-compliance limits.
- **Review evidence:** valid signatures over a false assertion, complete
  commitments with unavailable underlying content, unsubstantiated independence
  claims, and mixed passed/failed/unknown dimensions. Include assertions that
  the resulting report does not promote unassessed dimensions to success.

### F10. Deployments without a domain profile (プロファイルなしの配備)

- **Existing text to inspect:** §3.1's mandatory layers; §4.5 and §4.6.3;
  §7.1's `profile` and policy objects; §8.1–§8.2; §9.3's profile-defined format.
- **Question and rationale:** reconcile a possible framework-only deployment
  with mandatory profile identifiers and the parameters currently delegated to
  profiles. The name VAP-Core alone does not settle those requirements.
- **Preparation required:** decide whether and under what conditions such a
  deployment is permitted, what it may claim, and where its event schema,
  sequence-mechanism matrix, anchoring intervals and evidence format come from.
  Specify migration and unknown-policy handling; do not invent an implicit
  registered profile or silently fill missing fields.
- **Review evidence:** absent, empty, unknown and version-mismatched profile
  declarations; missing delegated parameters; and an experimental deployment
  claiming an established conformance level without the necessary policy.

### F11. Meaning of attributable (attributable)

- **Existing text to inspect:** §1.5–§1.6; §4.4 actor/responsibility records;
  §6.1.2 signatures; §7.1 signer identifiers; §7.5 AnchorRecord.
- **Question and rationale:** distinguish verification under a supplied key,
  a supported binding of that key to an actor or delegated role, and a legal
  determination of responsibility. These require different evidence.
- **Preparation required:** define the term's scope, trust inputs, identity and
  delegation bindings, temporal validity and report language. Coordinate key
  compromise treatment with F12; a cryptographically valid statement is not a
  decision about who bears legal responsibility.
- **Review evidence:** valid signatures with an untrusted actor mapping,
  ambiguous operator identifiers, expired delegation and rotated keys. Specify
  how each limits the attributable claim without rewriting signed history.

### F12. Key-compromise declarations (鍵侵害宣言)

- **Existing text to inspect:** §4.1.5 agility; §6.1.2; §7.1 `signer_id`;
  §7.5 signed AnchorRecords; §9.3 supplied public keys and policies.
- **Question and rationale:** define how verifiers receive and assess a claim
  that a signing key was compromised, including uncertainty about the affected
  interval. A declaration must not erase historical evidence or automatically
  establish when compromise actually began.
- **Preparation required:** decide the authorized declarer, authenticated
  encoding, affected key/role/scope, observation versus estimated compromise
  times, distribution and freshness rules, and the effect on old/new
  assessments. Distinguish compromise, revocation, expiry and ordinary rotation.
- **Review evidence:** forged or conflicting declarations; unknown compromise
  time; records before, within and after the claimed interval; stale trust
  information; and later reassessment preserving the original signed bytes.

### F13. Secret values in evidence (秘密値)

- **Existing text to inspect:** §4.2.2 inputs/context; §6.3 and §7.4 erasure;
  §7.1 event structure; §9.3 Evidence Pack disclosure and offline verification.
- **Question and rationale:** define the treatment of credentials, private keys
  and other secret payload values in collected and exported evidence without
  turning absence or redaction into a verified assertion about their contents.
- **Preparation required:** specify collection/exclusion rules, redaction and
  encryption metadata, commitment construction, access/retention boundaries,
  and how the signed transcript and verification scope represent withheld
  values. Assess disclosure risks, including guessing attacks on low-entropy
  values; use synthetic secrets for all proposed test material.
- **Review evidence:** secret-bearing input and export paths, unauthorized
  disclosure, redacted/missing/erased content, and altered commitments. Require
  explicit limits for checks that need unavailable plaintext; do not regenerate
  or silently repair historical signatures.

### F14. Replacement of a decision (判断の置き換え)

- **Existing text to inspect:** §1.6; §4.3 causal relationships;
  §4.4.3 `override_history`; §4.4.4's record-only oversight scope.
- **Question and rationale:** reconcile the original report's intended scope:
  decision supersession, substitution by a downstream actor, or both. Records
  of a later override/correction must be distinguishable from the earlier
  decision and from evidence that the replacement was actually executed.
- **Preparation required:** define links to the original and replacement,
  actor/authority, reason, time and outcome, including conflicting replacements
  and partial execution. Preserve original records and causal history; this
  candidate does not give VAP decision-making or intervention capability.
- **Review evidence:** authorized and unauthorized replacements, conflicting
  overrides, a replacement recorded but never executed, and attempts to replace
  an earlier signed record in place. Specify the evidence needed to determine
  an applicable decision without claiming its substantive correctness.

## 5. External interoperability observations, IETF 127 (14–20 November 2026)

**Status for every item below: unadopted, unnumbered candidate review material.**
Source: VSO's 20 November 2026 (JST) check of its weekly standards brief against
the primary materials listed at the end of this section. `E1`–`E8` and
`Q-a`–`Q-d` are navigation labels only. Nothing here changes VAP v1.2,
CHANGE-001, a profile or any signed artifact.

The work described is third-party work on individual Internet-Drafts and
hackathon projects. None of it is an implementation of VAP or VCP. VAP still
has no external implementation and no Evidence Pack accepted in any
proceeding.

### What the materials state (checked 20 November 2026 JST)

| Ref | Observation | Primary source |
| --- | --- | --- |
| E1 | RFC 9943 defines no identifier for an individual Signed Statement; `iss` and `sub` group statements without selecting one. Presented at the SCITT WG on 18 November as history and a proposal for discussion; the deck states that nothing in it seeks adoption | [S1] pp. 14–19, 21–22 |
| E2 | One Signed Statement re-encoded 64 ways with six CBOR encoding freedoms gave 64 distinct data-hash values; a stock decoder rejected none of them and silently repaired 31 on read. The slide concludes that a reference by digest holds only if the bytes and their canonicalization are pinned (the slide attributes the experiment to a SCITT list post of 22 September) | [S1] p. 23 |
| E3 | Requirements gathered so far, labelled "proposed input, not WG consensus": a reference names its target and its matching rule (algorithm and exact input bytes); a missing input is never a match; an unsupported relation type is never treated as verified; a match is not signature validity or issuer trust | [S1] p. 24 |
| E4 | The same four Signed Statements were registered on two Transparency Services run by two operators (14 November), and each operator checked the other's receipts. The same statement has a different leaf on each log (the statement's bytes on one, the digest of its Sig_structure on the other). The slides state that RFC 9943 and RFC 9942 do not name the entry's serialization, so a receipt cannot be checked without the issuing service's rule. Limits stated by the authors: the two operators co-champion the same hackathon project; no signed tree head of the second log was checked; one operator's checking script and output are unpublished | [S2]; [S5] §11; [S1] pp. 30–31 |
| E5 | In an RFC 9942 inclusion receipt (RFC9162_SHA256) the signature covers the Merkle root, while the tree size and leaf index are carried in the unprotected header. Read alone, a receipt shows inclusion under a signed root, not the statement's position or the log size. One service reported that a plain receipt was accepted for the issued pair and for 31 of 8,255 edited (tree size, leaf index) pairs, and for the issued pair only when read with its signed tree head. An erratum to RFC 9942 §5.2.1 was announced on the SCITT list; its filing was not confirmed in this check | [S5] §§7, 9, 11 |
| E6 | Four JSON canonicalization implementations wrote identical bytes on 20,121 of 20,140 cases. Eight inputs split them: integers of 2^53 or more, a byte order mark, duplicate members and nesting deeper than 128. The slides conclude that a JCS profile has to say "refuse" for these | [S3] |
| E7 | The two reference verifiers of one project disagreed on one number written two ways (`1e-07` from Python, `1e-7` from JavaScript: ALLOW versus DENY). A verifier written in Go by another party from the documents alone found 25 places where the text left a choice | [S4]; [S1] p. 30 |
| E8 | `draft-mih-sokolov-cose-deterministic-encodings-01` adds a COSE Hash Envelope (RFC 9995) header parameter that identifies the deterministic encoding of the preimage. It defines only the CBOR value `"dtrm"` and forbids pairing it with `application/json` | [S6] §§3–4 |

### Where they touch VAP v1.2 (questions only)

**Q-a. Numeric representation and invalid input (row in §3).** §7.2 requires
numeric values to be encoded as strings, and §7.3 and INT-001 require RFC 8785,
whose input is the I-JSON subset (RFC 7493; duplicate property names are not
allowed). For fields encoded as strings, a number-formatting split like E7
does not arise. Still open: (i) whether the `int64` fields of the §7.5
AnchorRecord abstract schema (`event_count`, `timestamp_int`) are strings
under §7.2; (ii) the verifier's result for each E6 input (an integer of 2^53 or
more as a JSON number, a leading byte order mark, a duplicate member, deep
nesting): reject, or report as not verifiable under P1; (iii) shared boundary
vectors run in at least Python and JavaScript.

**Q-b. Verification context for receipts.** §11.3 keeps VAP-native
verification possible without the transparency service, so E4–E5 do not
affect VAP-native checks. Where SCITT alignment is claimed and an Evidence Pack
carries COSE Receipts, §9.3 lists receipts, public keys and policy documents,
but not the issuing service's entry serialization or a signed tree head.
Question: whether the pack should carry, per receipt, the service's entry
rule and receipt-signing key and, when a claim depends on position or log
size, a signed tree head that binds the size. Coordinate with the `bind` row in
§3 (INT-008, §7.5), since `anchor_target.proof` is target-specific.

**Q-c. References between records.** VAP identifies events by an identifier
(INT-002) and by `event_hash` over RFC 8785 canonical JSON (INT-003, §4.1.3,
§7.1), so attaching a receipt does not change `event_hash`. Some references
carry only identifiers, for example `erasure_target_event_ids` in §7.4.
Question, in the light of E3: whether such a reference should also name the
target's digest and hash algorithm, and how a verifier reports a reference
whose target is missing (cf. P1).

**Q-d. Order of work.** E4–E7 surfaced only when someone else wrote a verifier
from the documents. A reproduction kit should follow fixed normative text for
Q-a to Q-c; built first, it would fix one implementation's behaviour rather
than the specification's.

### Sources for this section

- [S1] SCITT WG session slides, IETF 127, 18 November 2026: <https://datatracker.ietf.org/meeting/127/materials/slides-127-scitt-ietf-127-scitt-working-group-sf-00> (identification part also as <https://datatracker.ietf.org/meeting/127/materials/slides-127-scitt-unique-identification-semantic-correlation-00>)
- [S2] Hackathon results, "Agent action evidence interop": <https://datatracker.ietf.org/meeting/127/materials/slides-127-hackathon-sessd-agent-action-evidence-interop-results-01>
- [S3] Hackathon results, "Agent evidence conformance matrix": <https://datatracker.ietf.org/meeting/127/materials/slides-127-hackathon-sessd-agent-evidence-conformance-matrix-01>
- [S4] Hackathon results, "Action Evidence Packages for AI agents: recompute, don't inherit": <https://datatracker.ietf.org/meeting/127/materials/slides-127-hackathon-sessd-action-evidence-packages-for-ai-agents-recompute-dont-inherit-03>
- [S5] `draft-lemonnier-scitt-decision-provenance-03`: <https://datatracker.ietf.org/doc/html/draft-lemonnier-scitt-decision-provenance-03>
- [S6] `draft-mih-sokolov-cose-deterministic-encodings-01`: <https://datatracker.ietf.org/doc/html/draft-mih-sokolov-cose-deterministic-encodings-01>
- RFC 8785 <https://www.rfc-editor.org/rfc/rfc8785>, RFC 9942 <https://www.rfc-editor.org/rfc/rfc9942>, RFC 9943 <https://www.rfc-editor.org/rfc/rfc9943>

## 6. Suggested order of work (28 November 2026)

**Status: a recommendation from VSO's internal review of 28 November 2026; not a
scope assignment, a decision or a schedule.** The review was first-party and
AI-assisted, and has not been independently reviewed. It read the public incident
registry at 88 records
([vcp-site `591e68c`](https://github.com/veritaschain/vcp-site/blob/591e68cf8fc480d0baeba24cbec68b8fcf084bfe/incidents/incidents.json))
against this register. Incident counts are VSO's editorial classification and are
not evidence of need.

| Order | Subjects | Why here | Material that exists |
| --- | --- | --- | --- |
| 1 | P1 three-valued verification; meaning and bytes of `bind`; Ed25519 key and signature input policy; numeric representation with Q-a (section 3, section 5) | Later subjects report results that depend on a not-verified outcome; these rest on verifier findings and the IETF 127 observations, not on incidents | P1 revision 0.2; [P12](integrity-text-candidates/README.md), revision 0.1, with open points; demo security vectors. Shared boundary vectors are deliberately not written yet (Q-d) |
| 2 | F11, F13, first part of F12, F9 as an informative note, F7 as an optional reservation | Can be stated as wording in existing clauses | [P11](core-text-candidates/README.md), revision 0.1, with open points; for F13, [fourteen synthetic screening cases](../experiments/secret-value-screening/README.md), which show that the rule can be checked only in the negative |
| 3 | P2, limited to defining the declared scope and binding a digest of the scope or policy text; F10 | P2's own section 9 lists six open decisions on advance commitment. F10 depends on publishing the DAP Working Draft and reconciling it with v1.2 Draft 3 | P2 revision 0.1 with a verifier and 14 synthetic scenarios; no text for F10 |
| Later | Advance commitment under P2; F8; second part of F12 (compromise declarations); F14 | Each needs design work. F8 overlaps a third-party Internet-Draft; its IPR disclosures were read on 28 November 2026 ([note](core-text-candidates/EXTERNAL-OVERLAP.md)), the covenant they mention was not | Local experiments only |

Not proposed for any release: detection, blocking or runtime intervention;
obligations on systems operated by an attacker; new domain-specific normative
text for wallets, payment APIs or cloud credentials; a wider scope for VCP.

Nothing in this order can be acted on as a normative change until the decision
inputs in [the proposed change-control preparation](../governance/PROPOSED-CHANGE-PROCESS.md),
section 1, are supplied: the Technical Committee, the voting rule, the formal
register and an opened public review.

## 7. Integrity questions from the 30 November first-party review

**Status for every item below: unadopted, unnumbered questions.** Source: VSO's
review of 30 November 2026 (JST) of VAP v1.2.0 Draft 3 at repository
[`9bc57150432a1698e01c6560d42ff6ebe88391c9`][review-baseline], specification
SHA-256 `a35d5e082fd4b2f9921a78b1a71df263018320375e09fa18cf81533a18a19998`. The
review was first-party and AI-assisted, and has not been independently
reviewed. Its method, the checks it ran and its limits are in the
[review record](../maintenance/2026-11-30/first-party-integrity-review.md).

`R1`–`R6` are navigation labels only. Each item is a reading of the clauses
named, not a demonstration against an implementation. VAP has no external
implementation and no Evidence Pack accepted in any proceeding. No requirement,
field, wire format or verdict rule is adopted by this section, and the
specification text is unchanged. These items are not placed in the section 6
order, which is a dated recommendation.

### R1. Linkage between anchored batches, and more than one anchor for one period

- **Existing text to inspect:** INT-006; INT-008; §4.1.4 anchor target classes;
  §4.1.7; §7.5 AnchorRecord; §11.1 ("What SCITT provides and what INT-008
  adds"); Appendix A, Omission-evidence.
- **Question and rationale:** the §7.5 AnchorRecord carries no reference to an
  earlier AnchorRecord and no position in a sequence. §4.1.4 lists an RFC 3161
  Time-Stamp Authority among the acceptable anchor target classes, and INT-006
  accepts public timestamping services at the lowest conformance levels. A
  time-stamp token is evidence that a datum existed before a given time (RFC
  3161, section 1); it does not relate one request to another. With such a
  target, (a) a producer can anchor two different batches for one period and
  present each to a different party, and each passes Mechanism B when read
  alone; (b) an anchored batch that is withheld entirely leaves no trace in the
  batches that are presented. INT-008, §4.1.7 and §11.1 describe split-view
  presentation as detectable by a verifier holding the anchor. Whether that
  holds depends on the anchor target class, and the text does not establish it
  for the timestamp class. Fold H-5 narrowed the description of omission-evidence
  for events that were never anchored; this is the corresponding question for
  split view and for whole batches.
- **Preparation required:** decide whether the AnchorRecord signed statement
  carries a stream identifier, a sequence position and a digest of the preceding
  AnchorRecord, together with the `bind` row in section 3. State, for each
  anchor target class, which of these it supplies: existence before a time;
  one statement per position; enumeration of a producer's statements. Decide
  the wording of §4.1.7, §11.1 and the INT-008 parenthesis under a recorded
  decision; this register changes none of them.
- **Review evidence:** two AnchorRecords for the same period and policy with
  different roots, each valid alone; a run of batches with one withheld; the
  same cases against a target that keeps an enumerable append-only log. The
  review record describes a first-party observation on the experimental
  interoperability demo: two packs for one pinned scope with different roots
  both pass when all three role keys sign both.

### R2. Who operates the anchor target, and the verifier's trust input for it

- **Existing text to inspect:** §1.5 External Anchor ("independently verifiable
  external target"); INT-006; §4.1.4; §7.5 `anchor_target`; §8.1 ("A
  producer-trusting integrity claim is not a VAP claim"); §9.3.
- **Question and rationale:** "independently verifiable" does not say who
  operates the target. A Time-Stamp Authority operated by the producer or an
  affiliate is within the class as written, and its tokens carry whatever time
  its operator sets. The text also does not say where a verifier obtains the
  key or certificate with which it checks a target; §9.3 lists public keys as
  contents of the Evidence Pack. P12 proposes that a key carried in the same
  input as the record is not thereby established; the same question applies to
  the anchor target's key.
- **Preparation required:** decide whether a producer-operated target satisfies
  INT-006, or whether the relationship between producer and target operator has
  to be declared. Define the verifier-supplied trust input for anchor targets
  and the result when it is absent (under P1, not a pass).
- **Review evidence:** a target operated by the producer issuing a token with an
  earlier time; a target key supplied only inside the pack; an unknown target
  identifier; a target of an acceptable class with no declared operator.

### R3. What EventHash covers, and the leaf input before batch close

- **Existing text to inspect:** INT-003; §4.1.3 Mechanisms A and B; §7.1
  (`security.merkle_root`, `security.merkle_index` and
  `security.anchor_reference`, each "bound at batch close"); observation P5 in
  [the VCP/VAP integrity observations](../experiments/vcp-v1.2-integrity-alignment/README.md).
- **Question and rationale:** three passages define the hashed bytes
  differently. INT-003 hashes the event's canonicalized form, and the event
  contains `security.event_hash`. Mechanism A hashes Header, Payload and
  `prev_hash`, but §7.1 has no member named Payload; it has `policy`,
  `provenance`, `accountability` and `domain_payload`. Mechanism B's leaf is
  `canonical(E)`, and E contains members that are bound only when the batch
  closes, after the leaf has to exist. Under a reading that leaves `policy` or
  `accountability` outside the hash, those members can change without changing
  `event_hash` or a signature computed over it. P5 records the missing mapping
  to VCP; it does not record the conflict inside §4.1.3 and §7.1.
- **Preparation required:** one definition of the hashed bytes; the members
  excluded from it and from the leaf; a domain-separation prefix; the relation
  between the signature and those bytes; the mapping to VCP's forms; the effect
  on stored hashes, which are not rewritten.
- **Review evidence:** an event whose `accountability.operator_id` or
  `policy.verification_depth` is changed, checked under each reading; a leaf
  recomputed before and after batch close; two implementations given the same
  event.

### R4. Verification depth declared by the event itself

- **Existing text to inspect:** §7.1, Policy identification paragraph
  ("each event self-declares which sequencing mechanisms a verifier should
  apply"); §8.2.
- **Question and rationale:** the producer is the party whose records are being
  checked. A verifier that takes the required mechanisms from
  `policy.verification_depth` would omit Mechanism A for an event whose
  declaration no longer lists `PREV_HASH`. Whether that member is inside the
  hashed bytes is R3. The §8.2 matrix that would say what a profile level
  requires is not published by any profile (v1.2 known issues).
- **Preparation required:** decide where a verifier takes the required
  mechanisms from (a profile matrix fixed by the verifier outside the event),
  and how it reports an event whose declaration differs from that matrix.
- **Review evidence:** an event at a profile level that requires `PREV_HASH`
  declaring `MERKLE` only; a broken chain presented with a reduced declaration;
  a declaration that lists more than the matrix requires.

### R5. Removing the post-quantum signature in the hybrid scheme

- **Existing text to inspect:** §6.2.2; §7.1 `pqc_signature` and
  `pqc_sign_algo`; §7.5.
- **Question and rationale:** the classical signature is authoritative, the
  post-quantum members are optional, and nothing the classical signature covers
  says that a post-quantum signature was made. A party able to forge the
  classical signature can leave the post-quantum members out, and a verifier
  cannot tell that one should be present. The "forward evidence" that §6.2.2
  describes is then not available to that verifier. P12 open point 4 asks
  whether both signatures cover the same bytes; this is the adjacent question.
- **Preparation required:** decide whether the set of signature algorithms used
  is part of the signed bytes; whether a policy states a date from which a
  post-quantum signature is required; the verifier's result when one is
  required and absent.
- **Review evidence:** a hybrid-signed event and AnchorRecord with the
  post-quantum members removed; the same records under a policy that requires
  them.

### R6. Event time against anchor time, and a ceiling on the anchoring interval

- **Existing text to inspect:** INT-006; the completeness scope note under
  §4.1.2; §7.1 `timestamp_int`; §7.5 `timestamp_int`.
- **Question and rationale:** an event's time is the producer's statement. An
  anchor shows that a batch existed before the anchor's time. No rule relates
  an event's time to its anchor's time or to the preceding anchor's, so an event
  given an earlier time can be placed in a later batch and the verification
  procedures of §4.1.3 report no difference. The anchoring interval is delegated
  to profiles without a framework ceiling; the scope note requires the resulting
  window to be disclosed. Rewriting before anchoring is a limit the
  specification states; the length of that window is the open point.
- **Preparation required:** decide whether a verifier checks that an event's
  time is not later than its anchor's time and is later than the preceding
  anchor's time (this depends on R1); how an event recorded late is marked;
  whether the framework sets a ceiling on the interval or requires disclosure
  only. This is a reporting rule. VAP records and has no intervention role
  (§4.4.4).
- **Review evidence:** an event timed before the preceding anchor placed in the
  current batch; an event timed after its own anchor; a profile declaring a
  one-year interval.

### Sources for this section

- VAP v1.2.0 Draft 3 at the reviewed revision: <https://github.com/veritaschain/vap-spec/blob/9bc57150432a1698e01c6560d42ff6ebe88391c9/spec/v1.2/VAP_Framework_Specification.md>
- RFC 3161: <https://www.rfc-editor.org/rfc/rfc3161>
- RFC 6962: <https://www.rfc-editor.org/rfc/rfc6962>; RFC 9162: <https://www.rfc-editor.org/rfc/rfc9162>

### Supplemental R1–R6 test preparation

[Separate synthetic counterexamples and case oracle](../experiments/change-002-integrity-questions/README.md) compare the actual demo (R1) and bounded illustrative models. No question is decided, no requirement is adopted. Actual observations must identify the tested commit and CI run.

### Supplemental capability and incident questions — 4 December 2026

[DAP Draft 4 and SMP Draft 2](../capabilities/README.md) were published as Working Drafts in [PR #90](https://github.com/veritaschain/vap-spec/pull/90), not adopted. Publication satisfies the text-availability prerequisite for F10; reconciliation with v1.2 Draft 3 remains open. See [the dated 97-case scope triage](../maintenance/2026-12-04/incident-triage.md) for the 45 T9 case IDs and provisional review routes. Preserve the 28 November order and all prior counts as historical observations.

Three additional questions from the capability README are now recorded for technical review (unadopted, no formal identifiers):

- **Capability level representation:** reconcile §4.6.1 with §4.6.3 rule 4 and determine how a verifier selects and binds the expected capability level when the invoking domain profile occupies `conformance_level`. Test missing, unknown and mismatched level declarations, and distinguish non-assessed capability from rejection.
- **Shared Assurance Core relationship:** reconcile “defined at” (§4.6.1) and “inherits” (§4.6.3 rule 2); map which common requirements apply to invoking profile versus capability and check for conflict or unsupported claims. Both working drafts follow rule 2 provisionally.
- **Genesis reference:** §4.1.3 uses `GENESIS_HASH` without defining it. Compare the SMP sentinel and profile-specific chain origins, establish whether genesis encoding is common or profile-defined, and use fixed positive/negative vectors for empty, wrong and cross-profile initial references without rewriting old hashes.

R1 follow-up (research only): extend the paired-pack experiment with independently selected and authenticated checkpoint inputs; distinguish one-view inclusion from cross-view inconsistency; cover same-scope conflicting roots, missing middle and terminal batches, unknown/stale checkpoint, key rotation and unavailable witness. A single TSA timestamp is not global consistency. Report verified, contradicted and not-assessed dimensions separately; do not assume every signer colludes or every observer is independent. No normative solution is selected here.

### Supplemental long-term evidence questions — 5 December 2026

These are first-party, AI-assisted clause readings, not results of a new
implementation experiment. Baseline: [VAP v1.2 Draft 3 at `53da499`](https://github.com/veritaschain/vap-spec/blob/53da499184ca4402a9aa2025a12edcbe905f3b2b/spec/v1.2/VAP_Framework_Specification.md).
R7 and R8 are navigation labels, not formally assigned proposals. The cause
of cryptographic deterioration may be quantum or classical cryptanalysis,
key compromise, certificate or trust-policy change, implementation defects,
or loss of an independently verifiable anchor. No current algorithm break
or deployment failure is asserted.

#### R7. Renewal of existing evidence and historical verification (LTEP)

**Working name:** Long-Term Evidence Preservation (LTEP), a candidate
cross-cutting Shared Assurance Core mechanism for profiles, not an adopted
requirement, new domain profile, assigned identifier or implementation claim.
It concerns evidence protection ceasing to be acceptable, whatever the cause.

- **Existing text to inspect:** INT-007; §4.1.4; §6.2; §7.5; §9.3;
  P12 §2; R1, R2, R3, R5 and P1. Availability failover and prospective
  algorithm migration do not define how already committed material remains
  verifiable.
- **Preparation required:** distinguish initial capture/attribution, batch
  commitment, external proof, and preservation of earlier evidence. Use
  RFC 4998 §§1.2 and 5 as an informative model, not a new VAP wire format
  or a claim of ERS conformance. Specify authenticated renewal of earlier
  timestamp/anchor proof material while its underlying commitments remain
  secure, and hash-tree renewal over retained original data and prior
  evidence when the underlying hash is to be retired. Rehashing only an old
  root is not sufficient in the latter case. Preserve original bytes,
  algorithm and encoding identifiers, certificates/key bindings, historical
  policy and independently configured trust/verification context. Respect
  deletion and retention obligations; report the surviving scope, never
  recreate erased data or imply that a reduced pack renews an entire batch.
- **Crypto-shredding (§6.3, §7.4):** renew the exact retained committed
  object, including ciphertext where encryption preceded commitment, and
  earlier proof material. This adds a detached renewal commitment; it
  does not replace the original EventHash, rewrite signed bytes, restore
  plaintext or recover the DEK. Review §6.3.3's no-rehash rule against
  this distinction before selecting normative wording. Unavailable
  plaintext alone is not a failed integrity check. Verified ciphertext
  integrity/existence establishes neither plaintext semantics nor
  confidentiality, proper encryption or destruction of all key copies.
  Evaluate key-destruction evidence independently. Where ciphertext or
  other required bytes have been lawfully removed, do not claim full
  hash-tree renewal from the old digest alone; delimit retained scope.
  Use P1's proposed verification dimensions, keeping availability separate
  from a contradicted proof; do not assign `SHREDDED_VERIFIED` or any new
  verdict. Additional unexecuted cases: intact/modified ciphertext,
  missing DEK without destruction evidence, a retained key copy despite
  a destruction assertion, removed ciphertext, and partial-batch renewal.
- **Coverage and authority:** resolve P12's statement/signature commitment
  before renewal; consider binding the authenticated signing key or key
  digest, key-role/identity reference and algorithm suite, with trust
  established outside the pack (R2). R3 should determine whether/how event
  leaves commit the original signature and signer identity, or an equivalent
  independently authenticated association. R1's batch predecessor and
  renewal predecessor need explicit role and scope; review together, but
  do not assume a renewal is a new batch or the two links are identical.
  Permit an evidence holder or archive service to renew a defined retained
  scope without the original producer's cooperation; renewal attests
  existence of the presented bytes, not a new assertion by the original
  actor. Establish trusted time/checkpoints and assess which anchor class
  supports each claimed property; an inclusion Receipt alone is not an
  authenticated time or consistency proof. Within the "public blockchain"
  class of §4.1.4, treat proof-of-work and proof-of-stake chains
  separately: finality on a proof-of-stake chain is reached by validator
  votes, which are signatures.
- **Policy and verifier:** distinguish cessation of new use from historical
  verification and the time at which a property can no longer be established.
  Define trusted policy versions, triggers, renewal deadlines and the
  consequence of a missed deadline or uncertain compromise time. A later
  anchor cannot by itself restore attribution or existence at an earlier
  time. Under proposed P1, insufficient surviving evidence should not yield
  VALID for the affected claim; evaluate INDETERMINATE versus INVALID for
  missing evidence versus demonstrated contradiction. An algorithm marked
  DEPRECATED for new use is not automatically invalid for historical
  evidence. No outcome is selected by this note.
- **Proposed review cases (not run):** timely renewal with preserved
  signed material and independent trust; late or missing renewal;
  forged/backdated original after compromise; old-root-only rehash under
  hash deterioration; changed original or prior proof; missing policy or
  historical trust input; third-party renewal of a partial or lawfully
  erased pack; hash-tree renewal over a batch that contains crypto-shredded
  events (§6.3), where the retained bytes are the ciphertext form and the
  renewal shows continued existence of those bytes, not readability of the
  content; wrong renewal predecessor/scope; surviving independent
  checkpoint versus an untrusted or unavailable one. Report existence,
  content binding, attribution and completeness separately. No new verdict
  name is implied by these cases.

#### R8. Algorithm registry and hybrid transition policy

- **Existing text to inspect:** §4.1.5, §6.1.1–§6.2.2, §7.1, §7.5;
  P12 §2 open point 4; R3 and R5; §3's separate P-256 / ES256 question;
  the `SignAlgo` / `PQCSignAlgo` enums of DAP Draft 4 and SMP Draft 2 and
  VCP v1.2 §1.5.1, which carry `DILITHIUM2` and `FALCON512`.
- **Current registry entries:** §4.1.5 and §6.1.2 list "ML-DSA (FIPS 204)
  (formerly DILITHIUM2)" and "FN-DSA (FIPS 206, draft) (formerly
  FALCON-512)". Neither names a parameter set. FIPS 204 distinguishes
  ML-DSA from HashML-DSA and takes a context string; neither is specified
  here, and RFC 9964 does not support HashML-DSA. Both entries are
  lattice-based. NIST IR 8547 (final, 27 October 2026) lists ML-DSA,
  SLH-DSA and the SP 800-208 schemes in Table 3, and not FN-DSA. Decide how
  existing `DILITHIUM2` / `FALCON512` values are reported; signed data is
  not rewritten.
- **Preparation required:** consider a single separately reviewed registry
  proposal covering P-256/ES256 (classical interoperability, not PQC),
  SLH-DSA (FIPS 205, a distinct signature family, initially consider
  AnchorRecord use), and wider-output hashes (e.g. SHA-384, SHA-512).
  Review exact variants, identifiers, encodings, roles, parameter sizes,
  signature acceptance and interoperable libraries, including COSE
  registration status at time of proposal; do not assign registry values,
  dates or mandate any algorithm here. Separate collision, second-preimage
  and preimage resistance and specify the threat model (including a
  producer choosing candidate records). Output width alone is not an
  assurance level. The current SHA-256 choice is not declared insecure.
- **Source clarification (5 December 2026):** [NIST IR 8547 Final](https://doi.org/10.6028/NIST.IR.8547),
  §4.1.1, Table 2 (printed p. 15), gives EdDSA at least 128-bit classical
  security strength “Deprecated after 2030; Disallowed after 2035”.
  Table 3 (p. 16) lists SLH-DSA SHA2/SHAKE 128/192/256 s/f (categories
  1/3/5). Section 4.1 distinguishes legacy processing of already protected
  information from new protection. These dates are NIST transition policy,
  not VAP deadlines or evidence of a current break; earlier deadlines
  for prioritized federal systems are distinct. The final report's table
  text was checked; page-image retrieval was unavailable.
  [UK NCSC's 1 December statement](https://www.ncsc.gov.uk/news/ncsc-statement-on-recent-post-quantum-cryptography-research)
  treats the recent lattice research as theoretical rather than a practical
  threat to standardized ML-KEM/ML-DSA and retains its migration advice.
  Diversifying signature families is the rationale, not emergency
  replacement of a broken ML-DSA. [COSE SLH-DSA -11](https://datatracker.ietf.org/doc/draft-ietf-cose-sphincs-plus/11/)
  (19 November 2026, §§3, 7.1) proposes only SHA2-128s and SHAKE-128s
  (category 1), with requested values -51/-52 still TBD in the draft;
  it is listed for the [17 December IESG telechat](https://datatracker.ietf.org/iesg/agenda/documents/).
  Do not treat these as finalized registrations or as COSE support for
  all FIPS 205 variants; recheck at implementation review.
- **R5 follow-up:** §6.2.2 makes the classical signature authoritative
  "until profiles declare otherwise", and no profile defines such a
  declaration. NIST IR 8547, Table 2, deprecates EdDSA after 2030 and
  disallows it after 2035 under NIST standards and guidelines. Phase 3 of
  §6.2.2 names one lattice-based algorithm and a hash of unchanged output
  length. Evaluate a trusted, versioned policy with effective
  dates and explicit required signature sets by role and evidence state.
  Bind suite, signer/key identity and exact protected statement; decide
  the common signed message and any algorithm-specific encoding. Do not
  let producer-controlled declarations select weaker verification.
  Missing required signatures, substitution, optional/required member
  removal, conflicting policies and time/cutover ambiguity need P1 results;
  preserve the original rules and bytes of historical evidence.
  Distinguish optional experiments from conformance and new-production
  cutover from archive renewal. No fixed transition date is selected.
- **Proposed review cases (not run):** valid and stripped hybrid signatures
  with policy-fixed required sets; swapped key or signature algorithm;
  unknown variant; two implementations over the same statement; old and
  new policies on either side of an independently evidenced cutover;
  re-encoded statement and unknown trust context; hash migration with
  retained and missing source bytes. Performance and interoperability are
  unmeasured.

**Proposed design order (not adopted):** co-design P12 §2 (bind and
external commitment), R1 (batch linkage), R3 (event/leaf and signature
coverage), R5 (protected suite and trusted transition policy) and R7
(renewal scope and predecessor) before selecting the new signed byte
contract. Aim for one coordinated, versioned envelope migration for
new evidence; distinguish batch and renewal predecessors, and identify
encoding, algorithms, roles and exact protected bytes without circular
commitments. Preserve legacy bytes and rule selection. Evaluate R8
registry additions and vectors against that envelope, without presuming
that every future algorithm will fit unchanged. P1 and trusted context
remain dependencies; no bundled or separate normative decision is made.
Candidate wording for this order is in [P13](anchor-statement-candidates/README.md),
an unadopted discussion draft.

**PoS primary-source detail:** [Ethereum's Merge](https://ethereum.org/roadmap/merge/)
completed the mainnet PoS transition on 15 September 2022. The
[Ethereum Consensus Specs](https://ethereum.github.io/consensus-specs/specs/phase0/beacon-chain/)
show BLS aggregate verification (`is_valid_indexed_attestation`) and
finality based on validator participation
(`process_justification_and_finalization`). This is a dependency on
signatures, consensus and trusted historical context, not a claim that
signature compromise automatically rewrites any chain or that PoW
unconditionally survives.

**Sources:** [RFC 4998](https://www.rfc-editor.org/rfc/rfc4998) §§1.2, 5;
[RFC 3161](https://www.rfc-editor.org/rfc/rfc3161) §1;
[RFC 9942](https://www.rfc-editor.org/rfc/rfc9942) §§5, 7;
[FIPS 205](https://csrc.nist.gov/pubs/fips/205/final);
[FIPS 204](https://csrc.nist.gov/pubs/fips/204/final);
[RFC 9964](https://www.rfc-editor.org/rfc/rfc9964) §7.2;
[NIST IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf), Tables 2 and 3;
[ethereum.org, Gasper](https://ethereum.org/developers/docs/consensus-mechanisms/pos/gasper/).
See also the [IETF next-revision input note](../maintenance/2026-11-21/ietf-vap-framework-next-revision-inputs.md).
No formal registration, review opening, normative change, or decision.

<a id="vcp-review-status-2026-12-13"></a>

### Supplemental VCP review status and text comparison — 13 December 2026

**Status:** dated, informative note. First-party and AI-assisted (Claude,
Anthropic); not independently reviewed. It records events in the VCP profile
and a reading of two unadopted texts. It opens no VAP review and changes no
candidate requirement.

**Later status, 29 December 2026.** The table below shows 13 December only.
CP-2026-003 has since been accepted without changes, on 27 December
([VCP-DR-2026-003](https://github.com/veritaschain/vcp-spec/blob/main/decisions/VCP-DR-2026-003.md)).
The decision issued three errata notices, VCP-ERR-1.2-001 to -003. It adopted no
correction or repair. CP-2026-008 and CP-2026-009 are still under public review,
with the closing times shown in the table.

[P12](integrity-text-candidates/README.md) (section 2, section 6 item 5 and its
Japanese status note) still describes CP-2026-003 as under public review. Read
that as the state on 13 December. P12 is left unedited because the
[next-revision working draft](next-revision-working-draft/README.md) pins it by
SHA-256. Nothing here changes a VAP candidate, opens a VAP review or activates
the change path of VAP v1.2 §10.3.

**What happened in the VCP profile.** The
[VCP register at `9f222ca`](https://github.com/veritaschain/vcp-spec/blob/9f222ca1248566d460c389f71a091b1ef38c7f69/decisions/REGISTER.md)
records the following. Times are UTC.

| VCP item | State on 13 December 2026 | Review closes no earlier than |
| --- | --- | --- |
| VCP-PROC-001 (CP-2026-001), interim change-control procedure | In effect. [VCP-DR-2026-001](https://github.com/veritaschain/vcp-spec/blob/9f222ca1248566d460c389f71a091b1ef38c7f69/decisions/VCP-DR-2026-001.md) was merged at 05:54:11 | — |
| CP-2026-002, normative precedence | Adopted, Class M. [VCP-DR-2026-002](https://github.com/veritaschain/vcp-spec/blob/9f222ca1248566d460c389f71a091b1ef38c7f69/decisions/VCP-DR-2026-002.md) was merged at 06:05:01. Not yet published in a versioned specification | — |
| CP-2026-003, integrity errata notices | [Public review](https://github.com/veritaschain/vcp-spec/issues/51), unadopted | 2026-12-27 06:11 |
| CP-2026-004, byte contract and migration | Parent draft. Reviewed separately as CP-2026-008 and CP-2026-009 | — |
| CP-2026-008, optional detached witness for retained evidence (Class M) | [Public review](https://github.com/veritaschain/vcp-spec/issues/54), unadopted | 2027-01-12 06:41 |
| CP-2026-009, versioned event commitments and evidence-preserving migration (Class X) | [Public review](https://github.com/veritaschain/vcp-spec/issues/55), unadopted | 2027-02-11 06:41 |

Both decision records state that the Editor decided alone after a public
review that received no comments, and that no independent reviewer was recorded.

**What this does not change in VAP.** VCP and VAP are separately governed
([proposed change-control preparation](../governance/PROPOSED-CHANGE-PROCESS.md), section 3).
A VCP review window or decision does not open, close or approve a VAP proposal.
No VAP review is open. The change path of VAP v1.2 §10.3 is still not
operational, and P1, P12 and P13 remain unadopted discussion drafts.

**Effect on the recorded ordering questions.** P12 §6 item 5, P13 open point 13
and P13 §13 item 5 ask for an order of review relative to "VCP-CP-2026-003 and
-004". Since 13 December 2026 those references mean CP-2026-003, -008 and -009.
P13 §13 item 5 records one option, as a recommendation only: review the
framework text and the VCP byte contract in the same cycle, fix bytes in the
profile first, and make agreement of independently written implementations on
shared vectors a condition of accepting those bytes. Measured against that
option on 13 December 2026:

- the profile review of the byte contract is open, and no review of the
  framework text is open;
- the pinned texts of CP-2026-008 and CP-2026-009 do not cite P1, P12 or P13.
  CP-2026-009 §6 links the
  [VCP renewal inputs of 5 December 2026](https://github.com/veritaschain/vcp-spec/blob/9bbeacbd18932550461956f4b37cae37d639f0b0/proposals/integrity-2026-10-24/long-term-evidence-renewal-inputs-2026-12-05.md),
  which record co-design of P12 §2, R1, R3, R5 and R7 with CP-004 as an aim.
  No VAP document cited CP-2026-008 or CP-2026-009 before this note;
- the [VCP review vectors](https://github.com/veritaschain/vcp-spec/blob/9f222ca1248566d460c389f71a091b1ef38c7f69/experiments/cp-008-009-review-vectors/README.md)
  have two runners, in Python and Node.js. Their README describes them as
  first-party, AI-assisted tests that share the fixture design and expected
  outcomes, and says that independent maintainer reproduction remains open.

**Where the texts differ.** The table compares
[P13 revision 0.2](anchor-statement-candidates/README.md) and
[P12](integrity-text-candidates/README.md), at this repository's `1ca9038`, with
the pinned text of
[CP-2026-009](https://github.com/veritaschain/vcp-spec/blob/4a2efd2249447e71844bd70faa753317eb319ed5/proposals/integrity-split-2026-12-13/VCP-CP-2026-009.md)
(SHA-256 `76b96861e6e7e85c8412bbc8de551bf298f66fc9328f90ce9d067cc0ff9ce55c`).
It records differences of text only. It does not say which text is preferable,
and a profile may legitimately be narrower than its framework. It is not a
comment filed in the VCP review.

| Subject | VAP candidate text | CP-2026-009 |
| --- | --- | --- |
| Linkage between batches (R1) | P13 §3 item 5 and §6: the signed statement contains `stream_id`, `position` and `previous`, the external commitment of the preceding record | §3: the closed AnchorStatement member list has no member for a position or a preceding anchor. `PreviousEventHash` links events (§2), and §5 asks for a transition record at cutover |
| What the Merkle leaf covers (R3) | P13 §7: the leaf input covers the EventHash, the signature set declaration with every signature, and the signer identifier | §3: the tree is built over the decoded EventHash bytes. Signatures stay outside the event commitment and are covered by a second commitment, `OutputDigest`, in the AnchorStatement. The text states that a membership proof cannot establish a complete signature list |
| Signature set (R5) | P13 §3 item 6 and §4: the statement declares an ordered, nonempty list of signature slots. P13 §13 item 4 asks that the construction for several signatures be decided before any profile fixes bytes | §§1–3: one Ed25519 signature per statement, identified by `KeyID`. An additional signature set or algorithm requires a separately specified profile |
| Anchor target | P13 §3 item 8 and §5: a protected target policy or authorized target set with fallback semantics; one commitment may go to several authorized targets | §3: one `TargetID` in the AnchorStatement |
| Ed25519 acceptance | P12 §3: reject non-canonical encodings, the eight small-order points and an out-of-range S before evaluating the signature | §1 names pure Ed25519. The text states no rule for which public keys or signature points a verifier accepts |
| Reported results | P1 and P13 §9: `VALID`, `INVALID` or `INDETERMINATE` for each check | §§1 and 5: a failed check or an unassessed check; the review vectors report `PASS`, `FAIL` and `UNASSESSED` |
| Integer members | P12 §4 proposes decimal strings for framework-defined integer members. P12 §6 item 3 still lists strings against safe-range JSON numbers as undecided | §2: unsigned decimal JSON strings for the listed quantities. Same direction as the P12 candidate |
| Domain separation | P12 §6 item 4 and P13 open point 10 leave open whether the framework fixes prefixes or leaves them to profiles | §1: a profile-specific frame of `VCP-CP009-EVENT-1/`, a label, one zero byte and the JCS form |

[CP-2026-008](https://github.com/veritaschain/vcp-spec/blob/a47ab58df57993f8567a130ceabd9b257ee91d28/proposals/integrity-split-2026-12-13/VCP-CP-2026-008.md)
defines a detached witness that an evidence holder may issue for a retained
batch. P13 §8 outlines renewal statements for the neighbouring question of
preserving evidence over time. Neither text states how the two relate.

**Questions for the maintainer (no decision here).**

1. Whether the differences above are intended narrowing by the profile, or
   should be raised as review comments on CP-2026-008 and CP-2026-009 while
   their reviews are open.
2. Whether a review of P1, P12 and P13 is to be opened in the same cycle, which
   first needs the decision inputs of the proposed change-control preparation,
   section 1.
3. Whether the profile's result words and the P1 values are to be aligned, and
   in which document.

VAP has no external implementation and no Evidence Pack accepted in any
proceeding. No formal registration, review opening, normative change, or
decision.

<a id="7-decision-and-change-log"></a>

## 8. Decision and change log

| Date | Administrative action | Normative effect |
| --- | --- | --- |
| 2026-11-11 JST | Prepare this source-linked inventory and unresolved-decision checklist | None; no scope assignment, review clock, vote, registration or adoption |
| 2026-11-11 JST | Add the eight follow-up subjects F7–F14, attributed to the supplied follow-up list; original report reconciliation and exact text/vectors remain pending | None; all eight remain unnumbered, unadopted candidate work |
| 2026-11-20 JST | Add §5: external observations E1–E8 from IETF 127 materials and questions Q-a–Q-d, from the check of the 20 November weekly standards brief | None; questions only, unadopted; no external implementation of VAP is implied |
| 2026-11-28 JST | Add row P11 (candidate wording for F7, F9, F11, F13 and the first part of F12) and §6 (suggested order of work) from the 28 November internal review of the incident registry at 88 records | None; candidate wording and a recommendation only; no scope assignment, review opening, vote or adoption |
| 2026-11-28 JST | Add row P12 (candidate wording for `bind`, the Ed25519 input policy and numeric representation), a review note on overlap with `draft-mih-scitt-agent-action-capsule` and its IPR disclosures, and a synthetic screening experiment for F13; update §6 to point to them | None; candidate wording, a review note and a local experiment only; no scope assignment, review opening, vote or adoption |
| 2026-11-30 JST | Add §7: six integrity questions R1–R6 from a first-party, AI-assisted review of v1.2 Draft 3 at `9bc5715`, with a review record under `maintenance/2026-11-30/`; renumber this log to §8 | None; questions only, unadopted and unnumbered; no specification text, erratum, scope assignment, review opening, vote or adoption |
| 2026-12-04 JST | Add dated incident-scope triage, capability questions and R1 follow-up acceptance criteria; preserve previous decision history | None; first-party administrative preparation only |
| 2026-12-05 JST | Add informative renewal and algorithm-registry questions R7–R8, with dependencies on R1–R5, P1 and P12; add known-issue and Internet-Draft review inputs | None; candidate work only, no test execution, assignment, adoption or release |
| 2026-12-05 JST (LTEP review follow-up) | Record working name, primary-source transition context, ciphertext-renewal semantics and proposed coordinated P12/R1/R3/R5/R7 byte-contract design | None; design inputs only, no adoption or identifier assignment |
| 2026-12-05 JST (P13) | Add row P13 (candidate wording for one coordinated AnchorRecord statement: signed statement, signature set, external commitment, linkage, leaf coverage and an outline of renewal statements) and a pointer from the proposed design order in section 7 | None; candidate wording only, no code run, no vectors, no scope assignment, review opening, vote or adoption |
| 2026-12-05 JST (P13 0.2 / LTEP) | Refine P13 candidate wording in response to PR #98 and add the R7 lifecycle design note | None; no formal ID, format, algorithm, verdict rule or review opening; no code/vectors or adoption |
| 2026-12-05 JST (P13 source notes) | Add informative source notes to P13 revision 0.2 (RFC 9955 classification of the signature set, the RFC 9964 context rule, proof of existence for signatures made after batch close, the role of a renewer's key) and open points 14 and 15 | None; no candidate requirement, algorithm, identifier or date is changed |
| 2026-12-13 JST | Add the dated note on the VCP decisions and public reviews of 13 December and a comparison of P12 and P13 with the pinned text of VCP-CP-2026-009; update the VCP references in P12 and P13 | None; a record of VCP events and of differences between two unadopted texts; no candidate requirement changed, no VAP review opened, no comment filed in a VCP review |
| 2026-12-17 JST | Add row P14, an informative record of four gaps (G1–G4) in the -04 Internet-Draft on compromise of the hosting or execution environment, drawn from two public 2026 hosting incidents ([vap-spec #140](https://github.com/veritaschain/vap-spec/issues/140), [#141](https://github.com/veritaschain/vap-spec/pull/141)); the heading of section 2 changes from thirteen to fourteen directories. This log entry was written on 21 December 2026 (JST); the change itself was made on 17 December | None; no candidate text, nothing assigned to CHANGE-002; the register's baseline and the other rows unchanged |
| 2026-12-21 JST | Add a pointer in section 2 to the v1.3 working draft directory, which shows the candidate text of rows P1, P2, P11, P12 and P13 in place in the v1.2.0 Draft 3 text ([vap-spec #162](https://github.com/veritaschain/vap-spec/pull/162)) | None; no row added, nothing assigned to CHANGE-002, no review opened, no candidate text changed; v1.2.0 Draft 3 remains the current specification |
| 2026-12-21 JST (relabel) | Rename the working-draft directory to `next-revision-working-draft/` and reissue the document as Working Draft 2 with no version number; update the pointer in section 2. Ten label lines differ from the document first merged as "v1.3 Working Draft 1" in [#162](https://github.com/veritaschain/vap-spec/pull/162) | None; no candidate text or baseline text changed, no row added, nothing assigned to CHANGE-002, no review opened |
| 2026-12-29 JST | Add a later-status note to the 13 December section: VCP-CP-2026-003 was accepted on 27 December and issued three errata notices. P12 is left unedited because the next-revision working draft pins it by SHA-256 | None; a record of a VCP decision; no candidate text changed, no row added, nothing assigned to CHANGE-002, no VAP review opened |

Use the [proposed change-control preparation](../governance/PROPOSED-CHANGE-PROCESS.md)
to assemble the required governance and review records. Formal identifiers,
review dates, membership, voting rules and any acceptance outcome must be
supplied by real decisions and evidence. This file contains none of them.

[baseline]: https://github.com/veritaschain/vap-spec/tree/1ce71a66f55d9a20728213b7c3a8bb79270ae579
[review-baseline]: https://github.com/veritaschain/vap-spec/tree/9bc57150432a1698e01c6560d42ff6ebe88391c9
