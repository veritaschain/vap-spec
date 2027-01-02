# Verifiable AI Provenance Framework (VAP)

<p align="center">
  <strong>AI needs a Flight Recorder</strong><br>
  <em>"Verify, Don't Trust"</em>
</p>

<p align="center">
  <a href="https://veritaschain.org">Website</a> •
  <a href="./spec/v1.2/VAP_Framework_Specification.md">Specification (v1.2, Draft 3)</a> •
  <a href="#relationship">Profiles</a> •
  <a href="https://github.com/veritaschain">GitHub</a>
</p>

---

## What is VAP

**VAP (Verifiable AI Provenance Framework)** is the **cross-domain metaframework** that defines minimum requirements for cryptographically verifiable AI decision trails. Domain profiles implement it; only VCP carries the "Protocol" designation.

VAP makes AI decision records **auditable, attributable, and — at anchor granularity — completeness-verifiable after the fact**. It is post-hoc only: it does not prevent, block, or intercept any AI behaviour, and it does not warrant that any recorded decision was correct, fair, or safe.

VAP is **NOT** a regulation that restricts AI use.<br>
VAP **IS** an evidence infrastructure framework for reviewing recorded AI operations.

> **"Encoding Trust in the AI Age"**

VAP's scope is deliberately strict: **domains where system failures can cause irreversible harm to human life, social infrastructure, or democratic institutions.**

<a id="implementation-status-mandatory-disclosure"></a>

### Commercial claims and standards status

**Commercial disclosure correction — 24 October 2026:** the previously published paid-service contract figure has not been substantiated through reconciliation with primary records. It is withdrawn from current public claims pending that review; this does **not** establish a count of zero. No verified contract count, customer count or revenue figure is asserted here. Commercial service activity must be distinguished from external implementations, independent validation and accepted Evidence Packs. See the [dated correction and counting criteria](disclosures/2026-10-24-commercial-contracts.md). Previously distributed fixed source and evidence archives remain unchanged.

VAP has not been adopted by, and carries no standing within, the IETF, ISO/IEC JTC 1/SC 42, ITU-T, or any other established standards body.

---

## Current Specification

| Version | Status | Location |
|---------|--------|----------|
| **v1.2.0** | Draft Specification (Draft 3) — current | [`spec/v1.2/`](./spec/v1.2/) |
| v1.1.0 | Draft Specification — superseded for new work (tag `v1.1.0`) | [`spec/v1.1/`](./spec/v1.1/) |

v1.2 is framework-compatible with v1.1 (no wire-format breaking changes) and certification-stricter: external anchoring is required at every conformance level, and the Completeness Invariant (INT-008), anchor continuity (INT-007), bounded RECOVERY (INT-009), ERASURE, Policy Identification, and XREF join the Shared Assurance Core. Change control: [`VSO-VAP-CHANGE-001`](./spec/v1.2/VSO-VAP-CHANGE-001.md).

---

## Relationship

**VAP defines the "what"** (common requirements).<br>
**Profiles define the "how"** (domain-specific implementations).<br>
**Cross-cutting capabilities** are defined once at the Shared Assurance Core and composed with any profile.

Status values follow the normative registry in VAP v1.2 §4.5.2; that registry prevails over this table if they ever disagree.

| Profile | Domain | Risk Category | Repository / Document | Status |
|---------|--------|---------------|------------|--------|
| **VCP** | Finance & Algorithmic Trading | Market Integrity | [veritaschain/vcp-spec](https://github.com/veritaschain/vcp-spec) | v1.2 Released (specification GA; tag `v1.2.0`, 2026-10-09) |
| **CAP** | Content / Creative AI | IP Rights, Misinformation | [veritaschain/cap-spec](https://github.com/veritaschain/cap-spec) | v1.0 Released |
| **CPP** | Capture Provenance | Evidence Integrity, Misinformation | [veritaschain/cpp-spec](https://github.com/veritaschain/cpp-spec) | v1.4 Released |
| **OAP** | Observed Artifact Provenance | Evidence Integrity, Repudiation | VSO-VAP-OAP-001 | v0.1.1 Working Draft |
| **MAP** | Medical / Healthcare AI | Patient Safety | VSO-VAP-MAP-001 | v0.1.2 Working Draft |
| **PAP** | Public Sector | Democratic Integrity | VSO-VAP-PAP-001 | Partial Draft (Track B v0.2.0 only; no consolidated specification) |
| **IAP** | Industry Accountability | Sector-Specific Governance | — | Announced |
| **DVP** | Automotive | Physical Safety | — | Planned |
| **AAP** | Aviation | Physical Safety | — | Planned |
| **EIP** | Energy Infrastructure | Critical Infrastructure | — | Planned |

Released / GA identifies specification publication, not implementation production readiness. VCP's [known issues](https://github.com/veritaschain/vcp-spec/blob/main/spec/v1.2/README.md#known-issues-in-v12-informative) remain open; VAP v1.2 alignment is under review and full conformance has not been established.

| Capability | Scope | Document | Status |
|------------|-------|----------|--------|
| **DAP** (VAP-AGENT) | Delegated Access Provenance | [VSO-VAP-DAP-001](capabilities/dap/VSO-VAP-DAP-001_DAP_Specification_v0_1_Draft4.md) | v0.1.0 Working Draft (Draft 4 text) |
| **SMP** (VAP-SLEEP) | Self-Modification Provenance | [VSO-VAP-SMP-SPEC-001](capabilities/smp/VSO-VAP-SMP-SPEC-001_SMP_Specification_v0_2_Draft2.md) | v0.2.0 Working Draft (Draft 2 text) |

**Working Draft texts: DAP and SMP are published; OAP, MAP and PAP are not.** VAP v1.2 §4.5.2 defines a Working Draft as "Published for technical discussion"; it is not for production conformance claims. The texts of the DAP and SMP capabilities are in [capabilities/](capabilities/README.md), revised against VAP v1.2 Draft 3 before publication; each lists the issues that remain open against the framework in its §19, and neither has an implementation or a conformance test suite. The texts of OAP, MAP and PAP (Track B) have not been published in any VSO repository. A review on 24 October 2026 found passages in each that conflict with VAP v1.2 Draft 3 or with corrections VSO has made since. Until revised texts are published, their rows in the profile table give each document's status in the registry, not its availability.

CAP v1.0 has published a [draft mapping](https://github.com/veritaschain/cap-spec/blob/beb0c44d0991ce191999949db3276471d92eb44e/docs/conformance/CAP-v1.0-VAP-v1.2-Draft3-Conformance-Mapping.md) against VAP v1.2 Draft 3; it identifies unresolved divergences and does not establish conformance. CPP v1.4's mapping remains unpublished. Full conformance has not been established for either profile (VAP v1.2 §10.4). For VCP v1.1 and v1.2, integrity alignment with VAP v1.2 is under review; full conformance has not been established and the clause-level mapping is outstanding.

### Related external proposal — Legal AI Profile (LAP)

The following entry introduces AILEX's published proposal. It is outside the
VAP v1.2 §4.5.2 registered-profile list above. `VAP-LAP` is the proposal's own
label; it does not assign a VSO profile identifier or registration status.
The proposal's state below is not a new value in the normative status vocabulary.

| Related proposal | Domain | Reference | Proposal state |
|----------|--------|-----------|--------|
| **LAP — Legal AI Profile** (proposal label: VAP-LAP) | Legal AI / LegalTech | [Overview, draft, and AILEX reference](./proposals/legal-ai-profile/README.md) | External proposal; individual Internet-Draft `-05`; not a registered VAP profile |

---

## What This Repository IS / IS NOT

| ✅ IS | ❌ IS NOT |
|-------|----------|
| Framework specification | SaaS product |
| Profile architecture | Commercial software |
| Assessment programs | Certification authority |
| Open standard | Endorsement of any vendor |

**VSO aims for vendor neutrality through public procedures and conflict-of-interest management.** VSO is operated by VeritasChain Co., Ltd. See [VSO Non-Endorsement Policy](https://veritaschain.org/vso/policies/). VAP v1.2 §10.1 requires conformity assessment to be performed by Conformity Assessment Bodies that are independent of the scheme owner, not by VSO. The only CAB in the [registry](https://veritaschain.org/certified/cab/) is VeritasChain Co., Ltd., which operates VSO and is not independent of the scheme owner (errata 2026-10-21 JST).

---

## Quick Links

| Resource | Link |
|----------|------|
| **Experimental configured-key admission** | [Payment/cloud implementation restriction and regression scope](./experiments/ed25519-key-admission/README.md) — local hardening; normative text and historical evidence remain unchanged |
| **Experimental secret-value screening** | [Synthetic cases and limits](./experiments/secret-value-screening/README.md) — experimental, unadopted; shows what a third party can and cannot show about the F13 candidate rule; not a production scanner |
| **LTEP research and the CA01 case** | [Design](./proposals/ltep/README.md) · [Experiments](./experiments/ltep/README.md) · [Synthetic case and reviewer instructions](./experiments/ltep/ca01/README.md) · [Offline review PDFs](./research-distribution/2026-12-14-vap-review/README.md) · [How the external reviews are counted](./disclosures/2026-12-15-ca01-external-reviews.md) — unadopted research on one synthetic case; first-party tests and external reviews, not a conformance claim |
| **VAP v1.2 Specification** | [spec/v1.2/VAP_Framework_Specification.md](./spec/v1.2/VAP_Framework_Specification.md) |
| **Capability Working Drafts (DAP, SMP)** | [capabilities/](./capabilities/README.md) — Working Drafts published for technical discussion; not for production conformance claims; no implementation or conformance test suite |
| **Change-control preparation** | [Proposed process record](./governance/PROPOSED-CHANGE-PROCESS.md) · [Proposed interim procedure](./governance/CHANGE-CONTROL.md) (proposed VAP-PROC-001; not in effect; [public review #166](https://github.com/veritaschain/vap-spec/issues/166) until at least 2027-01-20 00:17 UTC; not a review under §10.3) · [CHANGE-002 candidate inventory](./proposals/CHANGE-002-CANDIDATES.md) · [Candidate text for five core subjects](./proposals/core-text-candidates/README.md) · [Candidate text for three core repair questions](./proposals/integrity-text-candidates/README.md) — discussion drafts only; no effective procedure, formal registration or adoption |
| **Working draft for the next revision (unadopted, version unassigned)** | [Status, limits and how to reproduce](./proposals/next-revision-working-draft/README.md) · [Draft text](./proposals/next-revision-working-draft/VAP_Framework_Specification_next-revision_WD2.md) — Working Draft 2, 21 December 2026; shows the existing candidate texts (register rows P1, P2, P11, P12 and P13) in place in the v1.2.0 Draft 3 text; not adopted, no review opened, no identifier and no version number assigned; v1.2.0 Draft 3 remains the current specification |
| **Research reproduction kit (24 October 2026)** | [Fixed kit, complete historical evidence and evaluation terms](./research-distribution/2026-10-24/) — internal validation only. It covers the experimental VAP research implementation and is separate from the VCP reproduction kit in the next row |
| **VCP reproduction kit (16 December 2026)** | [vcp-reproduction-kit](https://github.com/veritaschain/vcp-reproduction-kit) — first-party starter kit in its own repository. It reruns the vcp-sdk tests and this repository's LTEP-CA01 checks at pinned commits (vap-spec `5f3ec28`) and includes a first-party verifier written without the SDK source. The kit is not itself an independent reproduction. The [first report](https://github.com/veritaschain/vcp-reproduction-kit/issues/2) covered two runs. A [second report](./disclosures/2026-12-29-vcp-kit-runs.md#did-the-requested-tests-run) covered one more. VSO records both as [received](https://github.com/veritaschain/vcp-reproduction-kit#reports-received) and counts neither as independent verification. |
| **Compromise of the hosting or execution environment** | [Gaps G1–G4 and sources](./proposals/hosting-environment-compromise/README.md) · [Discussion #140](https://github.com/veritaschain/vap-spec/issues/140) — informative, unadopted; four gaps in the -04 draft drawn from two public 2026 hosting incidents; no candidate text, no prevention claim |
| **Incident-derived evidence bindings** | [Proposal and incident ledger](./proposals/incident-evidence-bindings/README.md) · [Implementation crosswalk and review handoff](./proposals/incident-evidence-bindings/integration/README.md) · [日本語](./proposals/incident-evidence-bindings/integration/README-ja.md) — informative, unadopted; related local tests and remaining deployment conditions are distinguished |
| **AI-assisted software change evidence** | [Design and sources](./proposals/ai-assisted-change-evidence/README.md) · [日本語](./proposals/ai-assisted-change-evidence/README-ja.md) · [Mock gate companion](./experiments/ai-assisted-change-evidence/README.md) — informative, unadopted; binds patch/test/approval evidence to a mock record operation, not a real deployment or VAP conformance claim |
| **Cloud workload credential evidence** | [Source-backed design](./proposals/cloud-credential-evidence/README.md) · [Offline synthetic experiment](./experiments/cloud-credential-evidence/README.md) · [日本語](./experiments/cloud-credential-evidence/README-ja.md) · [Local collection, recovery and portable snapshots](./experiments/cloud-credential-collector/README.md) · [収集・回復・持ち運び検証の日本語版](./experiments/cloud-credential-collector/README-ja.md) · [Sources](./proposals/cloud-credential-evidence/SOURCES.md) — informative, unadopted; scoped evidence distinctions and local raw-byte custody; no live cloud connection or deployed control |
| **Payment API authorization evidence** | [CRAFTY FALCON design note](./proposals/payment-api-evidence/README.md) · [Offline synthetic experiment](./experiments/payment-api-evidence/README.md) · [日本語](./experiments/payment-api-evidence/README-ja.md) — informative, unadopted; evidence distinctions for eight case groups; no payment execution or stateful adapter acceptance |
| **Controlled payment runtime pilot** | [Loopback dispatch and recovery](./experiments/payment-runtime-pilot/README.md) · [日本語](./experiments/payment-runtime-pilot/README-ja.md) — informative, unadopted; local mock balances, durable request consumption and read-only reconciliation; business authorization and independent collection remain outside scope |
| **Controlled payment authorization pilot** | [Signed maker/checker prerequisite](./experiments/payment-authorization-pilot/README.md) · [日本語](./experiments/payment-authorization-pilot/README-ja.md) — informative, unadopted; exact-request mock admission and its record commit with a runtime claim; supplied status snapshots, no production identity or independent collection |
| **Controlled payment evidence collector pilot** | [Separate-process custody and evidence recovery](./experiments/payment-collector-pilot/README.md) · [日本語](./experiments/payment-collector-pilot/README-ja.md) — informative, unadopted; original admission and provider receipt bytes, signed collection acknowledgments and outage recovery without payment resend; same operator, no independent custody or complete collection claim |
| **Preserved payment collector run** | [Original 6 November artifact, pinned source and offline recheck](./research-distribution/2026-11-06-payment-collector/README.md) · [日本語](./research-distribution/2026-11-06-payment-collector/README-ja.md) — one original CI run retained separately from Actions expiry; historical evidence only |
| **School AI alerts and evaluation configuration** | [Source review and evidence proposal](./proposals/school-ai-evaluation-evidence/README.md) · [日本語](./proposals/school-ai-evaluation-evidence/README-ja.md) — informative, unadopted; no school integration or new isolation experiment |
| **Consumer-agent commercial relationships and actions** | [Design discussion](./proposals/consumer-agent-evidence/README.md) · [日本語](./proposals/consumer-agent-evidence/README-ja.md) · [Japan policy source ledger](./proposals/consumer-agent-evidence/SOURCES.md) — informative, unadopted; mandate, disclosures, exact actions and data lifecycle; proposed review cases, no new implementation or legal-compliance claim |
| **Incident evidence offline recheck kit** | [Preserved original 53-case capture, matching source and deterministic archive](./experiments/incident-recheck-kit/) — offline recheck only; conformance not established |
| **Incident evidence review reports** | [Japanese and English views with source-file hashes and JSON Pointers](./experiments/incident-review-report/) — generated from the fixed 53-case capture; human review not performed |
| **Retention conditions and deletion follow-up** | [Experimental offline adapter](./experiments/incident-retention-adapter/) — compares attributed deadlines and separately supplied deletion evidence; elapsed time never establishes completion |
| **Collector outage and recovery pilot** | [Actual loopback metadata collection and one-shot upload gate](./experiments/incident-collector-pilot/) · [日本語](./experiments/incident-collector-pilot/RUN-ja.md) — additive 18-case experiment; recovery queries do not resume uploads; independent observation not established |
| **Reproducing pinned incident experiments** | [Historical source checkout instructions](./experiments/INCIDENT_BASELINES.md) — use the recorded source commit for the recheck kit, review report and collector pilot; their historical source hashes are not replaced by current assessor code |
| **VCP** (Finance Profile) | [github.com/veritaschain/vcp-spec](https://github.com/veritaschain/vcp-spec) |
| **CAP** (Content / Creative AI Profile) | [github.com/veritaschain/cap-spec](https://github.com/veritaschain/cap-spec) |
| **CPP** (Capture Provenance Profile) | [github.com/veritaschain/cpp-spec](https://github.com/veritaschain/cpp-spec) |
| **LAP** (related external proposal, labelled VAP-LAP by its proposer) | [Overview, draft, and AILEX reference](./proposals/legal-ai-profile/README.md) — outside the VAP profile registry |
| **Website** | [veritaschain.org](https://veritaschain.org) |
| **IETF Internet-Draft (VAP)** | [draft-kamimura-vap-framework](https://datatracker.ietf.org/doc/draft-kamimura-vap-framework/) |

---

## Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                                                                 │
│     VAP (Verifiable AI Provenance Framework)                    │
│     ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━                    │
│     Cross-domain metaframework                                  │
│     Defines common minimum requirements                         │
│                                                                 │
│                          ▲                                      │
│                          │ defines & maintains                  │
│                          │                                      │
│     VSO (VeritasChain Standards Organization)                   │
│     ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━                   │
│     Standards organization maintaining VAP and profiles         │
│                                                                 │
│                          │                                      │
│                          │ publishes profiles                   │
│                          ▼                                      │
│                                                                 │
│   ┌───────┐ ┌───────┐ ┌───────┐ ┌───────┐ ┌───────┐ ┌───────┐   │
│   │  VCP  │ │  CAP  │ │  CPP  │ │  OAP  │ │  MAP  │ │  PAP  │  …│
│   │Finance│ │Content│ │Capture│ │Observd│ │Medical│ │Public │   │
│   └───────┘ └───────┘ └───────┘ └───────┘ └───────┘ └───────┘   │
│                                                                 │
│     Domain-specific profile implementations                     │
│     + cross-cutting capabilities (DAP, SMP)                     │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

---

## Core Components

### Five-Layer Architecture (VAP v1.2 §3.1)

All VAP profiles share this common architecture:

```
┌────────────────────────────────────────────┐
│  Domain Profiles Layer                     │
│  VCP / CAP / CPP / OAP / MAP / PAP ...     │
├────────────────────────────────────────────┤
│  Accountability Layer                      │
│  Responsibility identification · Overrides │
├────────────────────────────────────────────┤
│  Traceability Layer                        │
│  Causal chains · trace_id · XREF           │
├────────────────────────────────────────────┤
│  Provenance Layer                          │
│  Actor / Input / Context / Action / Outcome│
├────────────────────────────────────────────┤
│  Integrity Layer                           │
│  EventHash · Sequence Verifiability ·      │
│  Merkle Tree · External Anchoring (MUST) · │
│  Completeness Invariant · Signatures       │
└────────────────────────────────────────────┘
```

### Cryptographic Primitives

| Primitive | Algorithm | Status |
|-----------|-----------|--------|
| Hash | SHA-256 | DEFAULT (SHA3-256, BLAKE3 supported) |
| Signature | Ed25519 | DEFAULT (ECDSA secp256k1 supported; RSA-2048 deprecated) |
| Merkle Tree | RFC 6962 (domain-separated) | REQUIRED |
| External Anchor | TSA / transparency log / blockchain / RFC 9943 transparency service | REQUIRED at all conformance levels |
| Post-Quantum | ML-DSA (FIPS 204), FN-DSA (FIPS 206 — not yet published by NIST; the specification text reads "draft") | EXPERIMENTAL — hybrid dual signatures available |

---

## Programs

### VAP-AT: AI Auditability Testing

An open benchmark program for assessing AI system auditability against VAP requirements. It is score-based and is not a conformance or certification scheme.

📁 See [`programs/vap-at/`](./programs/vap-at/)

### VAP Scorecard

Self-assessment question set for evaluating auditability readiness. No web, API, or CLI tool has been published yet.

📁 See [`scorecard/`](./scorecard/)

---

## Regulatory Context

VAP produces evidence relevant to provisions such as the following. This is not a compliance mapping: conformance to VAP does not constitute compliance with any law or regulation (VAP v1.2 §1.6), and each regime applies only within its own jurisdiction.

| Regulation | Jurisdiction | Relevance |
|------------|--------------|-----------|
| EU AI Act (Regulation (EU) 2024/1689) | European Union | High-risk classification (Art. 6); record-keeping (Art. 12); human oversight (Art. 14) |
| MiFID II RTS 6; Delegated Regulation (EU) 2025/1155 | European Union | Algorithmic trading organisational requirements (RTS 6); business-clock synchronisation (Delegated Regulation (EU) 2025/1155, Articles 11–16, which replaced RTS 25 — Delegated Regulation (EU) 2017/574 — on 2 March 2026) |
| GDPR | European Union | Right to erasure (Art. 17) — crypto-shredding may support, does not determine, compliance |
| CAT (SEC Rule 613) | United States | Consolidated Audit Trail. On 20 November 2026 the SEC proposed to rescind Rule 613 and add a new Rule 17a-26 ([File No. S7-2026-40](https://www.sec.gov/rules-regulations/2026/11/s7-2026-40); comments due 25 January 2027). The proposal is not final and Rule 613 remains in force |
| NIS2 Directive | European Union | Critical infrastructure |

> **Legal scope (VAP v1.2 §1.6, normative).** VAP and its domain profiles define mechanisms for producing **cryptographically verifiable evidence** of AI system decisions. Conformance to VAP or any profile: (a) does **not** constitute compliance with the EU AI Act, GDPR, MiFID II/III, CAT Rule 613, NIS2, FDA SaMD guidance, or any other law or regulation; (b) does **not** constitute a legal determination that any technical mechanism (including crypto-shredding) satisfies a specific legal obligation; (c) does **not** warrant the correctness, fairness, or safety of the underlying AI decisions — only the integrity, completeness (at anchor granularity), and attributability of their records. VAP generates evidence; competent authorities and courts evaluate it.

---

## Getting Started

### For Implementers

1. **Read the Framework Specification**: [`spec/v1.2/VAP_Framework_Specification.md`](./spec/v1.2/VAP_Framework_Specification.md)
2. **Choose Your Domain Profile**: See [Relationship](#relationship)
3. **Declare your sequence-mechanism matrix and anchoring policy** per conformance level (VAP v1.2 §8.2)
4. **Review Conformance Requirements**: Each profile defines its own test suite

### For Reviewers

[A payment lookup found nothing. Can an old sender still settle? / 照会後に元の決済が確定するか](./experiments/payment-runtime-pilot/handoff.md)
Compare six synthetic handoffs. Track the original receipt, attempts and balance changes separately.

[Which approval did the gate check? / ゲートはどの承認書を調べたか](./experiments/ltep/ca01/paired-runs.md)
Review two runs before revealing which one supplied the approval. Check the destination records for an actual start.

[The Log Says “Denied.” Did the AI Model Start Anyway?](https://www.cybersecurity-insiders.com/the-log-says-denied-did-the-ai-model-start-anyway/)
(Cybersecurity Insiders, 1 January 2027) explains VSO’s [offline CA01 experiment](./experiments/ltep/ca01/first-party-results.md#execution-evidence).
Omit the last observation on the queued route and two trials look identical. In one the model never started. In the other it started late.
The article describes the existing experiment and adds no independent run.

拒否を記録した後、モデルは起動したか。VSOの模擬試験では、キュー経由の処理の最後の観測を除くと、起動を止めた場合と遅れて起動した場合を区別できません。

[A signed refusal arrived. Did the edit happen?](./experiments/publication-review/for-review/refusals.md)
Trace the local decision and both write routes. Score later corrections separately from first answers.
[Worked examples](./disclosures/2027-01-01-vap-refusal-review.md) ·
[日本語](./disclosures/2027-01-01-vap-refusal-review.md#日本語)

[A page edit timed out. What can the next editor do?](./experiments/publication-review/for-review/handoff.md)
Check whether the original can still write before considering a replacement.
[Worked examples](./disclosures/2026-12-31-vap-handoff.md) ·
[日本語](./disclosures/2026-12-31-vap-handoff.md#日本語)

[The insert succeeded. Did the edit commit before expiry?](./experiments/publication-review/for-review/commits.md)
Compare an early history with a later read and a record of the final grant check.
[Worked examples](./disclosures/2026-12-30-vap-commit-window.md) ·
[日本語](./disclosures/2026-12-30-vap-commit-window.md#日本語)

[The retry returned the first receipt. Did the service write twice?](./experiments/publication-review/for-review/replies.md)
Compare the reply with the service history and the grant version used by the writing statement.
[Worked examples](./disclosures/2026-12-29-vap-retry-replies.md) ·
[日本語](./disclosures/2026-12-29-vap-retry-replies.md#日本語)

[Was approval still valid when the retry wrote?](./experiments/publication-review/for-review/withdrawals.md)
Compare the moment approval ended with the moment the evidence reached the reviewer.
[Worked examples](./disclosures/2026-12-29-vap-withdrawal-review.md) ·
[日本語](./disclosures/2026-12-29-vap-withdrawal-review.md#日本語)

[Did the agent write to the live page?](./experiments/publication-review/for-review/destinations.md)
An editor authorized a preview. The same AI summary appears on the live page before and after a retry.
Use 12 synthetic service exports to check where the writes landed and when permission expired.
[Worked examples](./disclosures/2026-12-29-vap-publication-review.md) ·
[日本語](./disclosures/2026-12-29-vap-publication-review.md#日本語)

[The system recorded a block. Did anything get through?](./disclosures/2026-12-26-vap-decisions-and-outcomes.md)
Compare three identical decisions with three different ledger findings. Then trace an approval,
a payment after a timeout and a corrected AI summary back to the records that support each claim.
[日本語](./disclosures/2026-12-26-vap-decisions-and-outcomes.md#日本語) ·
[Blank review sheet / 検証用の記入シート](./experiments/decision-and-outcome-worksheet.md)

[What made the reviewer change the question?](./disclosures/2026-12-29-vap-discussion-lessons.md)
A meter agrees with the bill. Two AI drafts have identical text. Decide which charges you can
verify and which draft can be sent, then compare eight more lessons from December's exchanges.
[日本語](./disclosures/2026-12-29-vap-discussion-lessons.md#日本語)
[What if the gateway supplies every label?](./disclosures/2026-12-29-vap-discussion-lessons.md#what-if-the-gateway-supplies-every-label)
Keep the amounts fixed and change the source of the request identifiers.
([日本語](./disclosures/2026-12-29-vap-discussion-lessons.md#すべての識別子をゲートウェイが渡したら)).
[Was the reply late or the information old?](./disclosures/2026-12-29-vap-discussion-lessons.md#was-the-reply-late-or-the-information-old)
A quick reply can contain old information. Test the two limits separately.
([日本語](./disclosures/2026-12-29-vap-discussion-lessons.md#返答の遅れと情報の古さをどう区別するか)).
[What could the signer verify at noon?](./disclosures/2026-12-29-vap-discussion-lessons.md#what-could-the-signer-verify-at-noon)
Compare when approval occurred with when the signer received the evidence.
([日本語](./disclosures/2026-12-29-vap-discussion-lessons.md#正午の署名時に確認できたことは何か)).
[Did the writer reject a retry?](./disclosures/2026-12-29-vap-discussion-lessons.md#did-the-writer-reject-a-retry)
One credit appears in all four SQLite runs. Look for a separate record of the retry.
([日本語](./disclosures/2026-12-29-vap-discussion-lessons.md#再試行は拒否されたのか)).
[Could the original request still run?](./disclosures/2026-12-29-vap-discussion-lessons.md#could-the-original-request-still-run)
Two reports show zero units processed. Only one confirms cancellation.
([日本語](./disclosures/2026-12-29-vap-discussion-lessons.md#元の依頼はまだ実行され得るか)).

[What did the two VCP kit runs establish?](./disclosures/2026-12-29-vcp-kit-runs.md#what-did-the-two-vcp-kit-runs-establish)
One report covers two automated runs of the supplied code. Neither run tested a separate implementation.
([日本語](./disclosures/2026-12-29-vcp-kit-runs.md#日本語)).
[What counts as a run?](./disclosures/2026-12-29-vcp-kit-runs.md#what-counts-as-a-run)
Keep plans, attempts and reported results distinct, including attempts that stop before the tests.
([日本語](./disclosures/2026-12-29-vcp-kit-runs.md#実行予定と実行結果をどう区別するか)).
[How did the first runs differ from later runs?](./disclosures/2026-12-29-vcp-kit-runs.md#what-did-the-first-comparisons-show)
Python counted cases and Go counted values. Only a later Python run matched every expected result.
([日本語](./disclosures/2026-12-29-vcp-kit-runs.md#初回の比較で何が分かったか)).
[Did the requested tests run?](./disclosures/2026-12-29-vcp-kit-runs.md#did-the-requested-tests-run)
A misspelled argument left the step list empty even though the script reported success.
([日本語](./disclosures/2026-12-29-vcp-kit-runs.md#指定した試験は実行されたか)).

[What did the reviewer actually verify?](./disclosures/2026-12-21-vap-evidence-checks.md)
A matching digest leaves questions about the signer’s authority, recipient
acceptance and source coverage. Work through the three cases and compare
them with the approval experiments
([日本語](./disclosures/2026-12-21-vap-evidence-checks.md#日本語)).
The [follow-up](./disclosures/2026-12-21-vap-evidence-checks.md#receipt-of-a-link)
shows how to record receipt of a link while leaving acceptance of the file open
([リンクの受信と資料の受入](./disclosures/2026-12-21-vap-evidence-checks.md#リンクの受信と資料の受入)).
See [what to keep in a single audit entry](./disclosures/2026-12-21-vap-evidence-checks.md#what-should-one-audit-row-show)
to show which file passed the check and whether the reviewer assessed source completeness
([日本語](./disclosures/2026-12-21-vap-evidence-checks.md#監査記録を1行だけ抜き出しても何が分かるか)).

[When should a reviewer count both rows?](./disclosures/2026-12-27-vap-report-review.md)
A delivery record appears twice. A daily report lists one depot twice and leaves another out.
Compare the evidence for each event and check which corrections the editor can recover
([日本語](./disclosures/2026-12-27-vap-report-review.md#日本語) · [Review scope](./disclosures/2026-12-27-vap-report-review.md#review-scope)).
[Did the summary omit a correction?](./disclosures/2026-12-27-vap-report-review.md#did-the-summary-omit-a-correction)
See how to distinguish a confirmed omission from a gap in the evidence when exporting a review to CSV
([日本語](./disclosures/2026-12-27-vap-report-review.md#要約から修正点が抜けていたか)).
  [Can a correct rate hide a missing event?](./disclosures/2026-12-27-vap-report-review.md#can-a-correct-rate-hide-a-missing-event)
  Check the operation count and elapsed time, then compare the trace with an independent source.
  ([日本語](./disclosures/2026-12-27-vap-report-review.md#計算が正しくても記録に漏れはあるか)).
  [Which record tells us what the trace should contain?](./disclosures/2026-12-27-vap-report-review.md#which-record-tells-us-what-the-trace-should-contain)
  Compare the observed calls with an independent record of the required events.
  ([日本語](./disclosures/2026-12-27-vap-report-review.md#実行記録に何が含まれるべきかをどう確かめるか)).
The [four-case review plan](./disclosures/2026-12-27-vap-report-review.md#who-checks-the-rows-and-scores-the-records)
explains who checks the rows and scores the records. See
[what each participant receives](./disclosures/2026-12-27-vap-report-review.md#what-does-each-participant-receive)
([役割分担](./disclosures/2026-12-27-vap-report-review.md#行の確認と採点は誰が担当するか) ·
[各担当者に渡す資料](./disclosures/2026-12-27-vap-report-review.md#各担当者に渡す資料)).

[Which rule did the payout review use?](./disclosures/2026-12-21-vcp-payout-review.md)
Four qualifying days meet one threshold and miss another. The example shows
how to compare the rule in force with the rule the system used
([日本語](./disclosures/2026-12-21-vcp-payout-review.md#日本語)).
The [VCP enquiry counts](./disclosures/2026-12-21-vcp-payout-review.md#correspondence)
show how 21 replies from 11 teams relate to 53 initial emails and 16 follow-ups.
Two teams offered to share the proposal internally. One other team reported doing so
([連絡状況](./disclosures/2026-12-21-vcp-payout-review.md#連絡状況)).
[What did the support system close?](./disclosures/2026-12-21-vcp-payout-review.md#what-did-the-support-system-close)
See what a ticket closure tells us about a proposed trial
([日本語](./disclosures/2026-12-21-vcp-payout-review.md#サポート窓口で終了したのは何か)).
[Did either warning confirm closure?](./disclosures/2026-12-21-vcp-payout-review.md#did-the-warning-confirm-closure)
Two other enquiries each drew an acknowledgement and a warning. Neither warning confirms closure
([日本語](./disclosures/2026-12-21-vcp-payout-review.md#終了予告で受付の終了を確認できるか)).
See why [two other records fall outside the email count](./disclosures/2026-12-21-vcp-payout-review.md#which-records-fall-outside-the-email-count)
([集計から除いた記録](./disclosures/2026-12-21-vcp-payout-review.md#メールの集計から何を除いたか)).

[Reading the status fields in three Internet-Drafts](./disclosures/2026-12-21-vap-review-findings.md)
Compare the fields for an unperformed check and an open decision. Trace the dates on
a sealed artifact and the scope of a file check back to the published revisions
([日本語](./disclosures/2026-12-21-vap-review-findings.md#日本語)).

[Does a low score explain why a case was closed?](./disclosures/2026-12-20-vap-decision-records.md)
Compare the original decision with the action record and the later review.
Two synthetic examples show how missing records affect the conclusion
([日本語](./disclosures/2026-12-20-vap-decision-records.md#日本語)).
The [correspondence note](./disclosures/2026-12-20-vap-decision-records.md#correspondence)
lists the editor’s two replies, one automatic reply and VSO’s two follow-ups
([連絡状況](./disclosures/2026-12-20-vap-decision-records.md#連絡状況)).

[Did the system make a decision during an outage?](./disclosures/2026-12-27-vap-monitoring-gap.md)
Start with a gateway receipt. See what a downstream copy of the decision can establish
and when a reviewer can identify an omission from the export
([日本語](./disclosures/2026-12-27-vap-monitoring-gap.md#日本語)).
VSO [sent three research follow-ups](./disclosures/2026-12-27-vap-monitoring-gap.md#research-correspondence)
and had received no replies to them by 22:00 JST on 27 December
([研究照会の状況](./disclosures/2026-12-27-vap-monitoring-gap.md#研究照会の状況)).

[Download three PDFs for offline review](./research-distribution/2026-12-14-vap-review/README.md).
Try the one-page exercise on gaps in decision records, examine the CA01 approval timeline,
or read the full VAP v1.2.0 Draft 3 specification. The guide includes checksums and
[Japanese reading notes](./research-distribution/2026-12-14-vap-review/README.md#日本語).

[Open the bilingual worksheet](./experiments/publication-review/for-review/README.md)
to record your first findings before reading the worked examples. No installation is required.

[Which text appeared after a publication hold?](./experiments/publication-review/README.md)
Run nine synthetic examples offline with Python. Compare the rule in force at decision time,
the publisher’s receipt and a separate page capture
([日本語](./experiments/publication-review/README.md#日本語)).
Then [check when the write committed](./experiments/publication-review/README.md#did-the-write-commit-before-the-timeout)
using five local SQLite trials.
[Four retry cases](./experiments/publication-review/README.md#did-the-retry-produce-a-second-write)
ask how many writes occurred when receipts arrived late or more than once.
[Five recovery cases](./experiments/publication-review/for-review/README.md#recovery)
ask which write a late confirmation identifies and whether that write met its deadline.
[Seven comparisons](./experiments/publication-review/for-review/README.md#deadlines)
reuse those records to test separate deadlines for the write, the reply and downstream processing.

[Can an editor reuse an AI summary after a correction?](./experiments/publication-review/for-review/revisions.md)
Check 12 release decisions, then see how a review team can hold a changed item without identifying the change.
[Worked examples / 解説](./experiments/publication-review/revisions.md)

[Did the retry cause a second payment?](./experiments/recovery-evidence/README.md)
Use the [bilingual worksheet](./experiments/recovery-evidence/worksheet.md) to check payment
and booking records, changes to an approved order and gaps in network monitoring across 22 synthetic cases.

[Review a USD 500 invoice](./experiments/invoice-review/worksheet.md) on paper or with Node.js.
Follow a payment back to the vendor record, compare order revisions and distinguish batch acceptance
from individual outcomes. Use one signed checkpoint to test which comparisons the available records support.
[22 worked examples](./experiments/invoice-review/README.md) · [日本語](./experiments/invoice-review/README.md#日本語)

### For Regulators

- [Did the inspector pass the scale after the repair?](./disclosures/2027-01-02-vap-repair-and-retest.md)
  Three records say “pass”. Check the date, the person who tested the scale and the device each result covers.
  ([日本語](./disclosures/2027-01-02-vap-repair-and-retest.md#日本語) · [24 cases](./experiments/repair-and-retest/cases.json) · [Checker](./experiments/repair-and-retest/check.mjs))
  [Enquiry results](./disclosures/2027-01-02-vap-repair-and-retest.md#enquiry-results) cover eight offices in Japan and three in the UK.

- [One operator leaves. What changed at the site?](./disclosures/2027-01-02-vap-operator-handover.md)
  Trace one closure to its work area and check what the register showed when a new operator filed an application.
  ([日本語](./disclosures/2027-01-02-vap-operator-handover.md#日本語) · [20 cases](./experiments/operator-handover/cases.json) · [Checker](./experiments/operator-handover/check.mjs))
  [Enquiry results](./disclosures/2027-01-02-vap-operator-handover.md#enquiry-results) cover 67 public offices in seven countries.

- [Six documents. How many equipment records can we identify?](./disclosures/2027-01-02-vap-equipment-and-certificates.md)
  Trace a reissued certificate, separate two issuers’ use of the same number and flag a group-only reference.
  ([日本語](./disclosures/2027-01-02-vap-equipment-and-certificates.md#日本語) · [20 cases](./experiments/equipment-and-certificates/cases.json) · [Checker](./experiments/equipment-and-certificates/check.mjs))
  [Enquiry results](./disclosures/2027-01-02-vap-equipment-and-certificates.md#enquiry-results) cover 53 offices in six countries and territories.

- [A dam’s impact class changed. Did an inspection find a change too?](./disclosures/2027-01-02-vap-impact-and-condition.md)
  Check which entry supports a sentence about the latest inspection and when that evidence became available.
  ([日本語](./disclosures/2027-01-02-vap-impact-and-condition.md#日本語) · [18 cases](./experiments/impact-and-condition/cases.json) · [Checker](./experiments/impact-and-condition/check.mjs))
  [Enquiry results](./disclosures/2027-01-02-vap-impact-and-condition.md#enquiry-results) cover 52 offices in eight countries.

- [Today’s policy is active. What did the record say about 8 January?](./disclosures/2027-01-02-vap-coverage-history.md)
  Compare two reinstatements that look identical today and differ for an earlier workday.
  ([日本語](./disclosures/2027-01-02-vap-coverage-history.md#日本語) · [18 cases](./experiments/coverage-history/cases.json) · [Checker](./experiments/coverage-history/check.mjs))
  [Enquiry results](./disclosures/2027-01-02-vap-coverage-history.md#enquiry-results) cover 59 offices in seven countries and territories.

- [Every three fields match. Does the laboratory list all four together?](./disclosures/2027-01-02-vap-laboratory-scope.md)
  Check whether one entry supports the site, sample, parameter and method an AI assistant recommended.
  ([日本語](./disclosures/2027-01-02-vap-laboratory-scope.md#日本語) · [20 cases](./experiments/laboratory-scope/cases.json) · [Checker](./experiments/laboratory-scope/check.mjs))
  [Enquiry results](./disclosures/2027-01-02-vap-laboratory-scope.md#enquiry-results) cover 46 offices in 15 countries and territories.

- [Three schools, two routes for the same training hours](./disclosures/2027-01-02-vap-training-transfer-hours.md)
  Work out why 550 hours cannot be correct and which records would settle the total.
  ([日本語](./disclosures/2027-01-02-vap-training-transfer-hours.md#日本語) · [20 cases](./experiments/training-transfer-hours/cases.json) · [Checker](./experiments/training-transfer-hours/check.mjs))
  [Enquiry results](./disclosures/2027-01-02-vap-training-transfer-hours.md#enquiry-results) cover 51 enquiries in three countries.

- [One tank is listed as closed. Which one?](./disclosures/2027-01-02-vap-tank-record-scope.md)
  See when a facility count can identify a tank and when a reviewer must leave the question open.
  ([日本語](./disclosures/2027-01-02-vap-tank-record-scope.md#日本語) · [20 cases](./experiments/tank-record-scope/cases.json) · [Checker](./experiments/tank-record-scope/check.mjs))
  [Enquiry results](./disclosures/2027-01-02-vap-tank-record-scope.md#enquiry-results) cover 51 enquiries in four countries.

- [Two reports at one map point. How many wells?](./disclosures/2027-01-02-vap-well-report-links.md)
  Trace a construction report, an alteration and a closure to the right well as evidence arrives.
  ([日本語](./disclosures/2027-01-02-vap-well-report-links.md#日本語) · [18 cases](./experiments/well-report-links/cases.json) · [Checker](./experiments/well-report-links/check.mjs))
  [Enquiry results](./disclosures/2027-01-02-vap-well-report-links.md#enquiry-results) cover 45 enquiries in four countries.

- [Who called the bids for lot 17?](./disclosures/2027-01-02-vap-auction-records.md)
  Compare a licence, a schedule and the sale log. Check which record supports each name.
  ([日本語](./disclosures/2027-01-02-vap-auction-records.md#日本語) · [16 cases](./experiments/auction-records/cases.json) · [Checker](./experiments/auction-records/check.mjs))
  [Enquiry results](./disclosures/2027-01-02-vap-auction-records.md#enquiry-results) cover 45 enquiries in four countries.

- [One transfer, two reports. What did the payment cover?](./disclosures/2027-01-01-vap-remittance-allocation.md)
  Follow a receipt through two report revisions. Replay the same evidence under a different allocation rule.
  ([日本語](./disclosures/2027-01-01-vap-remittance-allocation.md#日本語) · [22 cases](./experiments/remittance-allocation/cases.json) · [Checker](./experiments/remittance-allocation/check.mjs))
  [Enquiry results](./disclosures/2027-01-01-vap-remittance-allocation.md#enquiry-results) cover 57 reporting contacts in three countries.

- [The guesthouse qualifies. Is its meter on that tariff?](./disclosures/2027-01-01-vap-tariff-eligibility.md)
  Check registration, use and assignment separately. See what changes when a record covers a different meter.
  ([日本語](./disclosures/2027-01-01-vap-tariff-eligibility.md#日本語) · [24 cases](./experiments/tariff-eligibility/cases.json) · [Checker](./experiments/tariff-eligibility/check.mjs))
  [Enquiry results](./disclosures/2027-01-01-vap-tariff-eligibility.md#enquiry-results) cover 29 contacts in three countries. Two contacts sent three replies, including one correction.
  [Has the proposed category been approved?](./disclosures/2027-01-01-vap-tariff-eligibility.md#has-the-proposed-category-been-approved)
  The order covers the category for the year in question. The pending proposal is for the following year.
  ([日本語](./disclosures/2027-01-01-vap-tariff-eligibility.md#提案された料金区分は承認されたか)).
  [Which supplier served this location?](./disclosures/2027-01-01-vap-tariff-eligibility.md#which-supplier-served-this-location)
  The boundaries at the time of the order remain unconfirmed.
  ([日本語](./disclosures/2027-01-01-vap-tariff-eligibility.md#この場所にはどの事業者が供給していたか)).

- [Which tariff sheet applied on the day of service?](./disclosures/2027-01-01-vap-tariff-timeline.md)
  Separate filing, approval and effective dates. Replay a decision when a replacement sheet arrives late.
  ([日本語](./disclosures/2027-01-01-vap-tariff-timeline.md#日本語) · [16 cases](./experiments/tariff-timeline/cases.json) · [Checker](./experiments/tariff-timeline/check.mjs))
  [Enquiry results](./disclosures/2027-01-01-vap-tariff-timeline.md#enquiry-results) cover 31 regulatory contacts in five countries.

- [Two valid credentials. Did the firm list this person?](./disclosures/2027-01-01-vap-credential-links.md)
  Check the individual, the business and a dated link between them. See how a late record changes one finding.
  ([日本語](./disclosures/2027-01-01-vap-credential-links.md#日本語) · [16 cases](./experiments/credential-links/cases.json) · [Checker](./experiments/credential-links/check.mjs))
  [Enquiry results](./disclosures/2027-01-01-vap-credential-links.md#enquiry-results) cover 40 regulatory contacts in five countries.

- [Two permit numbers. How many agencies?](./disclosures/2026-12-31-vap-collection-records.md)
  Test whether the evidence connects old and new identifiers, offices and filing dates.
  ([日本語](./disclosures/2026-12-31-vap-collection-records.md#日本語) · [Fourteen cases](./experiments/collection-records/cases.json) · [Checker](./experiments/collection-records/check.mjs))
  [Enquiry results](./disclosures/2026-12-31-vap-collection-records.md#enquiry-results) cover 22 US and Canadian regulatory contacts.
  [Has the specialist reviewed the question?](./disclosures/2026-12-31-vap-collection-records.md#has-the-specialist-reviewed-the-question)
  An automated routing notice adds a message to an existing enquiry. The effective date remains open.
  ([日本語](./disclosures/2026-12-31-vap-collection-records.md#専門担当者の確認は済んだか)).
  [Does a shared manager identify the same agency?](./disclosures/2026-12-31-vap-collection-records.md#does-a-shared-manager-identify-the-same-agency)
  Keep each licence record and check the manager relationship separately.
  ([日本語](./disclosures/2026-12-31-vap-collection-records.md#管理者が同じなら同じ事業者か)).

- [Whose licence is on the wall?](./disclosures/2026-12-30-vap-money-transmission.md)
  Check which counter a delegate certificate covers and when the reviewer could verify it.
  ([日本語](./disclosures/2026-12-30-vap-money-transmission.md#日本語) · [Twelve cases](./experiments/transfer-records/cases.json) · [Checker](./experiments/transfer-records/check.mjs))
  [Enquiry results](./disclosures/2026-12-30-vap-money-transmission.md#enquiry-results) cover 22 money services and payments contacts.
  [When did control change?](./disclosures/2026-12-30-vap-money-transmission.md#when-did-control-change)
  Trace a proposed transfer from filing to approval and closing.
  ([日本語](./disclosures/2026-12-30-vap-money-transmission.md#経営権が移ったのはいつか)).
  [When did the provider first appear on the register?](./disclosures/2026-12-30-vap-money-transmission.md#when-did-the-provider-first-appear-on-the-register)
  Distinguish an applicant listing from registration and the date a reviewer first saw the entry.
  ([日本語](./disclosures/2026-12-30-vap-money-transmission.md#登録簿に初めて掲載されたのはいつか)).
  [Did the trade name apply on the receipt date?](./disclosures/2026-12-30-vap-money-transmission.md#did-the-trade-name-apply-on-the-receipt-date)
  A directory can link a trade name to a licence today. Look for a dated record covering the earlier receipt.
  ([日本語](./disclosures/2026-12-30-vap-money-transmission.md#領収書の発行日にその屋号を使っていたか)).
  [Did the same party control the company throughout?](./disclosures/2026-12-30-vap-money-transmission.md#did-the-same-party-control-the-company-throughout)
  A company can keep its name and licence number when control changes.
  ([日本語](./disclosures/2026-12-30-vap-money-transmission.md#期間を通じて同じ者が会社を支配していたか)).
  [Does the activity identify the licence?](./disclosures/2026-12-30-vap-money-transmission.md#does-the-activity-identify-the-licence)
  Keep the activity and the licence type in separate fields.
  ([日本語](./disclosures/2026-12-30-vap-money-transmission.md#業務内容から免許の種類は分かるか)).

- [The pharmacy record says “inactive.” Did the store close?](./disclosures/2026-12-30-vap-pharmacy-records.md)
  Test what an AI summary can infer from the status, date and reason for a change.
  ([日本語](./disclosures/2026-12-30-vap-pharmacy-records.md#日本語) · [Ten cases](./experiments/pharmacy-records/cases.json) · [Checker](./experiments/pharmacy-records/check.mjs))
  [Enquiry results](./disclosures/2026-12-30-vap-pharmacy-records.md#enquiry-results) cover 27 US pharmacy licensing desks.
  [Did the permit cover an earlier period?](./disclosures/2026-12-30-vap-pharmacy-records.md#did-the-permit-cover-an-earlier-period)
  Test whether the same current display could follow a gap in coverage.
  ([日本語](./disclosures/2026-12-30-vap-pharmacy-records.md#過去の期間も許可は有効だったか)).
  [Which permit does the listing show?](./disclosures/2026-12-30-vap-pharmacy-records.md#which-permit-does-the-listing-show)
  Use the permit type shown in the entry and leave an unspecified type open.
  ([日本語](./disclosures/2026-12-30-vap-pharmacy-records.md#一覧から許可の種類を特定できるか)).
  [When did the permit cover the new address?](./disclosures/2026-12-30-vap-pharmacy-records.md#when-did-the-permit-cover-the-new-address)
  Record the application date and look for separate evidence of the effective date at the new location.
  ([日本語](./disclosures/2026-12-30-vap-pharmacy-records.md#移転先で許可が有効になったのはいつか)).
  [Who holds the permit and when was it approved?](./disclosures/2026-12-30-vap-pharmacy-records.md#who-holds-the-permit-and-when-was-it-approved)
  Check the permit for the holder’s name and look for a dated decision to establish approval.
  ([日本語](./disclosures/2026-12-30-vap-pharmacy-records.md#許可名義と承認日はどこで確かめるか)).
  [Does this number belong to the pharmacy?](./disclosures/2026-12-30-vap-pharmacy-records.md#does-this-number-belong-to-the-pharmacy)
  Use the prefix to choose a search and match the full number to its holder.
  ([日本語](./disclosures/2026-12-30-vap-pharmacy-records.md#番号の名義は薬局か薬剤師か)).
  [Where was the pharmacy on the inspection date?](./disclosures/2026-12-30-vap-pharmacy-records.md#where-was-the-pharmacy-on-the-inspection-date)
  Check the address on the inspection record before using a later directory entry to describe the site.
  ([日本語](./disclosures/2026-12-30-vap-pharmacy-records.md#検査日に薬局はどこにあったか)).

- [The date on the badge has passed. Is the certificate still active?](./disclosures/2026-12-30-vap-credential-renewals.md)
  Check an AI summary against a dated register entry, then change one reference or observation date.
  ([日本語](./disclosures/2026-12-30-vap-credential-renewals.md#日本語) · [Synthetic cases](./experiments/credential-renewals/cases.json))
  [Can a reminder establish the expiry date?](./disclosures/2026-12-30-vap-credential-renewals.md#can-a-reminder-establish-the-expiry-date)
  Separate the reminder date from the term of an individual agency licence.
  ([日本語](./disclosures/2026-12-30-vap-credential-renewals.md#更新案内から有効期限を特定できるか)).
  [Did a name change create a second registration?](./disclosures/2026-12-30-vap-credential-renewals.md#did-a-name-change-create-a-second-registration)
  Look for a link across the renewal before counting separate registrations.
  ([日本語](./disclosures/2026-12-30-vap-credential-renewals.md#氏名の変更で登録が増えたといえるか)).
  [Did the agency change its name or its legal identity?](./disclosures/2026-12-30-vap-credential-renewals.md#did-the-agency-change-its-name-or-its-legal-identity)
  Check whether the same legal entity continued before linking licence records.
  ([日本語](./disclosures/2026-12-30-vap-credential-renewals.md#事業者の名称が変わったのか法人が変わったのか)).
  [When did the new status take effect?](./disclosures/2026-12-30-vap-credential-renewals.md#when-did-the-new-status-take-effect)
  Keep the signature date separate from the date a change took effect.
  ([日本語](./disclosures/2026-12-30-vap-credential-renewals.md#新しい登録状態はいつから適用されたか)).
  [Whose licence does the number identify?](./disclosures/2026-12-30-vap-credential-renewals.md#whose-licence-does-the-number-identify)
  Check the licence class and holder before relying on a number in a list.
  ([日本語](./disclosures/2026-12-30-vap-credential-renewals.md#その番号は誰の免許を示すか)).
  [Do two services mean two licences?](./disclosures/2026-12-30-vap-credential-renewals.md#do-two-services-mean-two-licences)
  Check whether the register lists both services under the same company licence number.
  ([日本語](./disclosures/2026-12-30-vap-credential-renewals.md#業務が二つなら免許も二つか)).
  [Did the follow-up change the finding?](./disclosures/2026-12-30-vap-credential-renewals.md#did-the-follow-up-change-the-finding)
  A courtesy reply increases the message count while the number of responding desks stays the same.
  ([日本語](./disclosures/2026-12-30-vap-credential-renewals.md#続報で判定は変わったか)).
  [What do the date and the licence number identify?](./disclosures/2026-12-30-vap-credential-renewals.md#what-do-the-date-and-the-licence-number-identify)
  Check the full licence date in the licence record and the holder in the agency list.
  ([日本語](./disclosures/2026-12-30-vap-credential-renewals.md#日付と免許番号はそれぞれ何を示すか)).

- [Do two rows mean two permits?](./disclosures/2026-12-30-vap-alcohol-licensing.md)
  Count a base permit once, retain the add-on and check the date it applied.
  ([日本語](./disclosures/2026-12-30-vap-alcohol-licensing.md#日本語))
  [Enquiry results](./disclosures/2026-12-30-vap-alcohol-licensing.md#enquiry-results) cover 61 alcohol licensing desks in four countries.
  [Which date and which document?](./disclosures/2026-12-30-vap-alcohol-licensing.md#which-date-and-which-document)
  Check the meaning of each date and identify the document separately from its status.
  ([日本語](./disclosures/2026-12-30-vap-alcohol-licensing.md#どの日付とどの書類を確認したか)).
  [Which number belongs to the permit?](./disclosures/2026-12-30-vap-alcohol-licensing.md#which-number-belongs-to-the-permit)
  Look for a record linking the underlying licence to the permit actually issued.
  ([日本語](./disclosures/2026-12-30-vap-alcohol-licensing.md#その番号はどの許可を指すか)).
  [Did the office verify an amendment?](./disclosures/2026-12-30-vap-alcohol-licensing.md#did-the-office-verify-an-amendment)
  Keep the question about reprints open when verification requires a real case.
  ([日本語](./disclosures/2026-12-30-vap-alcohol-licensing.md#窓口は免許の変更を確認したか)).
  [When was the licence issued?](./disclosures/2026-12-30-vap-alcohol-licensing.md#when-was-the-licence-issued)
  Distinguish routing to a local authority, its decision and issuance by the licensing office.
  ([日本語](./disclosures/2026-12-30-vap-alcohol-licensing.md#免許が交付されたのはいつか)).
  [Which document did the office issue?](./disclosures/2026-12-30-vap-alcohol-licensing.md#which-document-did-the-office-issue)
  Read the document type on the issued copy. Several kinds of document can share the same status.
  ([日本語](./disclosures/2026-12-30-vap-alcohol-licensing.md#窓口が発行した書類はどれか)).
  [When did the new licence cover these premises?](./disclosures/2026-12-30-vap-alcohol-licensing.md#when-did-the-new-licence-cover-these-premises)
  Check the effective dates on the new licence and match the transfer decision to the premises.
  ([日本語](./disclosures/2026-12-30-vap-alcohol-licensing.md#新しい免許がこの店舗を対象にしたのはいつか)).
  [What supports the shipping claim?](./disclosures/2026-12-30-vap-alcohol-licensing.md#what-supports-the-shipping-claim)
  Check which activity the licence and any endorsement cover before reporting a separate permit.
  ([日本語](./disclosures/2026-12-30-vap-alcohol-licensing.md#直送できるという記述の根拠は何か)).
  [Who held the licence at that address?](./disclosures/2026-12-30-vap-alcohol-licensing.md#who-held-the-licence-at-that-address)
  Compare successive records for the same address and keep each holder with the dates its record covers.
  ([日本語](./disclosures/2026-12-30-vap-alcohol-licensing.md#その住所で当時の免許名義人は誰か)).
  [Which record expires at year end?](./disclosures/2026-12-30-vap-alcohol-licensing.md#which-record-expires-at-year-end)
  Check which registration the date belongs to before assigning an expiry date to the supplier’s licence.
  ([日本語](./disclosures/2026-12-30-vap-alcohol-licensing.md#年末に期限を迎えるのはどの記録か)).

- [Did the trade mark change when the office changed its name?](./disclosures/2026-12-30-vap-latvia-trade-mark-sources.md)
  Compare two editions of a Latvian register and keep the publisher’s name separate from the identity of the mark.
  ([日本語](./disclosures/2026-12-30-vap-latvia-trade-mark-sources.md#日本語))

- [Why did the dealer disappear from the search results?](./disclosures/2026-12-30-vap-vehicle-dealers.md)
  Change one search filter on a fixed set of records. Check whether an AI summary can tell a missing row from a change in license status.
  ([日本語](./disclosures/2026-12-30-vap-vehicle-dealers.md#日本語))
  [Enquiry results](./disclosures/2026-12-30-vap-vehicle-dealers.md#enquiry-results) cover 48 vehicle dealer licensing and registration desks in five countries.
  [Where did the search filters go?](./disclosures/2026-12-30-vap-vehicle-dealers.md#where-did-the-search-filters-go)
  Compare the criteria saved in each export before inferring a loss of licence.
  ([日本語](./disclosures/2026-12-30-vap-vehicle-dealers.md#検索条件はどこに残るか)).
  [Which dealership made the sale?](./disclosures/2026-12-30-vap-vehicle-dealers.md#which-dealership-made-the-sale)
  Compare the dealer number on the sale document with the licence record, then check the salesperson’s role on the sale date.
  ([日本語](./disclosures/2026-12-30-vap-vehicle-dealers.md#売主はどの販売店か)).
  [Which dates did the permit cover?](./disclosures/2026-12-30-vap-vehicle-dealers.md#which-dates-did-the-permit-cover)
  Check the approved site and dates separately from the salesperson’s affiliation on the day of sale.
  ([日本語](./disclosures/2026-12-30-vap-vehicle-dealers.md#許可された期間はどこで確認するか)).
  [What can the inventory tell us?](./disclosures/2026-12-30-vap-vehicle-dealers.md#what-can-the-inventory-tell-us)
  Identify the dealer by number and check the licence class in the register.
  ([日本語](./disclosures/2026-12-30-vap-vehicle-dealers.md#在庫から免許区分が分かるか)).
  [Which location uses the dealer number?](./disclosures/2026-12-30-vap-vehicle-dealers.md#which-location-uses-the-dealer-number)
  Open each location listed under the dealer number and compare the street address.
  ([日本語](./disclosures/2026-12-30-vap-vehicle-dealers.md#販売店番号にどの店舗が結び付いているか)).
  [Which makes does the dealership represent?](./disclosures/2026-12-30-vap-vehicle-dealers.md#which-makes-does-the-dealership-represent)
  Look for a record linking the dealer number to each make claimed in the summary.
  ([日本語](./disclosures/2026-12-30-vap-vehicle-dealers.md#販売店が扱うメーカーをどこで確かめるか)).
  [Does active status establish the issue date?](./disclosures/2026-12-30-vap-vehicle-dealers.md#does-active-status-establish-the-issue-date)
  A premises inspection and a current licence lookup leave the original issue date open.
  ([日本語](./disclosures/2026-12-30-vap-vehicle-dealers.md#現在の有効性から免許の発行日が分かるか)).
  [Does a reprint count as another registration?](./disclosures/2026-12-30-vap-vehicle-dealers.md#does-a-reprint-count-as-another-registration)
  Look for a separate registration entry before counting a second printout as another event.
  ([日本語](./disclosures/2026-12-30-vap-vehicle-dealers.md#再印刷で車両登録が増えるか)).
  [Which location does the manufacturer list?](./disclosures/2026-12-30-vap-vehicle-dealers.md#which-location-does-the-manufacturer-list)
  Look up the specific location before attributing a franchise to another dealer in the same group.
  ([日本語](./disclosures/2026-12-30-vap-vehicle-dealers.md#メーカーの販売店一覧にはどの店舗が載っているか)).

- [Was this document notarized remotely?](./disclosures/2026-12-30-vap-notarial-records.md)
  Compare a notary’s authorization with a record of one session. See what changes when two documents share a date.
  ([日本語](./disclosures/2026-12-30-vap-notarial-records.md#日本語))
  [Enquiry results](./disclosures/2026-12-30-vap-notarial-records.md#enquiry-results) cover 51 notary, appointment and authentication desks.
  [In what capacity did the person sign?](./disclosures/2026-12-30-vap-notarial-records.md#in-what-capacity-did-the-person-sign)
  Check whether the record identifies the role used for a particular act.
  ([日本語](./disclosures/2026-12-30-vap-notarial-records.md#どの資格で署名したか)).
  [Which record connects the two terms?](./disclosures/2026-12-30-vap-notarial-records.md#which-record-connects-the-two-terms)
  Check the history of an appointment separately from the record of a particular act.
  ([日本語](./disclosures/2026-12-30-vap-notarial-records.md#二つの任期を結び付ける記録はあるか)).
  [Does a blank date mean a permanent commission?](./disclosures/2026-12-30-vap-notarial-records.md#does-a-blank-date-mean-a-permanent-commission)
  Use an explicit commission type and check remote authorisation separately.
  ([日本語](./disclosures/2026-12-30-vap-notarial-records.md#期限が空欄なら任期は無期限か)).
  [One person or one term?](./disclosures/2026-12-30-vap-notarial-records.md#one-person-or-one-term)
  A persistent identifier may link two surnames while leaving the term of office open.
  ([日本語](./disclosures/2026-12-30-vap-notarial-records.md#同じ人なら同じ任期といえるか)).
  [Does an electronic commission imply a remote act?](./disclosures/2026-12-30-vap-notarial-records.md#does-an-electronic-commission-imply-a-remote-act)
  A public search can establish the credential. Match a completed act to the document before assigning a method.
  ([日本語](./disclosures/2026-12-30-vap-notarial-records.md#登録番号から個別の公証方法が分かるか)).
  [Was the notary listed six months ago?](./disclosures/2026-12-30-vap-notarial-records.md#was-the-notary-listed-six-months-ago)
  A daily list answers a question about a past date only if a copy covers that date.
  ([日本語](./disclosures/2026-12-30-vap-notarial-records.md#半年前に公証人名簿に載っていたか)).
  [Why did an entry disappear?](./disclosures/2026-12-30-vap-notarial-records.md#why-did-an-entry-disappear)
  Compare dated copies to establish a change. Check the commission history for its cause.
  ([日本語](./disclosures/2026-12-30-vap-notarial-records.md#名簿から消えた理由は分かるか)).
  [Did the number change at renewal?](./disclosures/2026-12-30-vap-notarial-records.md#did-the-number-change-at-renewal)
  Check the numbering practice in the renewal year before using a changed number to count people.
  ([日本語](./disclosures/2026-12-30-vap-notarial-records.md#更新時に番号が変わったか)).
  [Do the commission terms overlap?](./disclosures/2026-12-30-vap-notarial-records.md#do-the-commission-terms-overlap)
  Compare the terms before linking two commissions that share a name and county.
  ([日本語](./disclosures/2026-12-30-vap-notarial-records.md#公証人の任期は重なっているか)).
  [Does payment establish the new term?](./disclosures/2026-12-30-vap-notarial-records.md#does-payment-establish-the-new-term)
  Use the receipt for payment and the updated commission record or certificate for the new term.
  ([日本語](./disclosures/2026-12-30-vap-notarial-records.md#手数料の支払いで新しい任期を確認できるか)).

- [Does “Inactive” mean the agent’s license expired?](./disclosures/2026-12-30-vap-insurance-appointments.md)
  Check an AI summary against a regulator’s field definitions. Revisit an earlier quote when dated appointment records arrive.
  ([日本語](./disclosures/2026-12-30-vap-insurance-appointments.md#日本語))
  [Enquiry results](./disclosures/2026-12-30-vap-insurance-appointments.md#enquiry-results) cover 50 insurance licensing and register desks.
  [Which insurer appointed the producer?](./disclosures/2026-12-30-vap-insurance-appointments.md#which-insurer-appointed-the-producer)
  Check whether the appointment covered the quote date even if the licence is active today.
  ([日本語](./disclosures/2026-12-30-vap-insurance-appointments.md#どの保険会社が募集人を選任したか)).
  [When did the current designation begin?](./disclosures/2026-12-30-vap-insurance-appointments.md#when-did-the-current-designation-begin)
  Compare the effective date of a role with the earlier event. Check the insurer relationship separately.
  ([日本語](./disclosures/2026-12-30-vap-insurance-appointments.md#現在の責任者の指定はいつ始まったか)).
  [Whose deadline is it?](./disclosures/2026-12-30-vap-insurance-appointments.md#whose-deadline-is-it)
  Check the licence holder before copying a renewal date or combining two appointments.
  ([日本語](./disclosures/2026-12-30-vap-insurance-appointments.md#その期限は誰に適用されるか)).
  [Which agency did the producer join?](./disclosures/2026-12-30-vap-insurance-appointments.md#which-agency-did-the-producer-join)
  Match the agency identifier before using a date from the affiliation record.
  ([日本語](./disclosures/2026-12-30-vap-insurance-appointments.md#募集人が所属したのはどの代理店か)).
  [What does an agency affiliation establish?](./disclosures/2026-12-30-vap-insurance-appointments.md#what-does-an-agency-affiliation-establish)
  Check the carrier appointment and the effective date of the relevant line of authority separately.
  ([日本語](./disclosures/2026-12-30-vap-insurance-appointments.md#代理店への所属から何が分かるか)).
  [What if the agency lists a limited line?](./disclosures/2026-12-30-vap-insurance-appointments.md#what-if-the-agency-lists-a-limited-line)
  Match the line on the business record to the responsible producer’s individual record for the date in question.
  ([日本語](./disclosures/2026-12-30-vap-insurance-appointments.md#代理店にも限定種目が表示されたらどうするか)).
  [Does a new surname mean a second licence?](./disclosures/2026-12-30-vap-insurance-appointments.md#does-a-new-surname-mean-a-second-licence)
  Compare the licence number across dated versions before counting licences.
  ([日本語](./disclosures/2026-12-30-vap-insurance-appointments.md#姓が変わると免許も増えるか)).
  [Which line of insurance goes with which insurer?](./disclosures/2026-12-30-vap-insurance-appointments.md#which-line-of-insurance-goes-with-which-insurer)
  Two lists can show a relationship with an insurer while leaving the scope of that appointment open.
  ([日本語](./disclosures/2026-12-30-vap-insurance-appointments.md#どの保険種目と保険会社が対応するか)).

- [Two elevators share an address. Which one was inspected?](./disclosures/2026-12-30-vap-elevator-records.md)
  Trace one inspection through two report versions and a later correction filing.
  ([日本語](./disclosures/2026-12-30-vap-elevator-records.md#日本語))
  [Enquiry results](./disclosures/2026-12-30-vap-elevator-records.md#enquiry-results) cover 45 elevator and building oversight desks in five jurisdictions.
  [What did the permit cover?](./disclosures/2026-12-30-vap-elevator-records.md#what-did-the-permit-cover)
  A permit for work on a device leaves permission to operate it unverified.
  ([日本語](./disclosures/2026-12-30-vap-elevator-records.md#許可の対象は改修か運転か)).
  [Who performed the test?](./disclosures/2026-12-30-vap-elevator-records.md#who-performed-the-test)
  Check the tester, the submission of the form and any inspector visit separately.
  ([日本語](./disclosures/2026-12-30-vap-elevator-records.md#試験を実施したのは誰か)).
  [Did an inspector visit this elevator?](./disclosures/2026-12-30-vap-elevator-records.md#did-an-inspector-visit-this-elevator)
  A list of inspection duties can guide the search for a dated visit record.
  ([日本語](./disclosures/2026-12-30-vap-elevator-records.md#このエレベーターに検査官が来たか)).
  [When does the certificate take effect?](./disclosures/2026-12-30-vap-elevator-records.md#when-does-the-certificate-take-effect)
  Check the annual inspection result and the next due month before dating the certificate.
  ([日本語](./disclosures/2026-12-30-vap-elevator-records.md#証明書はいつから有効か)).
  [How can a reviewer check the expiry date?](./disclosures/2026-12-30-vap-elevator-records.md#how-can-a-reviewer-check-the-expiry-date)
  Use the annual result and the applicable month and year to check a proposed expiry date.
  ([日本語](./disclosures/2026-12-30-vap-elevator-records.md#有効期限をどのように照合するか)).
  [Does a completed checklist establish an inspection?](./disclosures/2026-12-30-vap-elevator-records.md#does-a-completed-checklist-establish-an-inspection)
  Separate a contractor’s preparation from the inspection and its outcome.
  ([日本語](./disclosures/2026-12-30-vap-elevator-records.md#チェックリストの記入で検査の実施を確認できるか)).

- [Who sponsored the loan originator when the quote went out?](./disclosures/2026-12-29-vap-mortgage-sponsorship.md)
  Compare a sponsorship request with a later approval and test what the reviewer knew at dispatch.
  ([日本語](./disclosures/2026-12-29-vap-mortgage-sponsorship.md#日本語))
  [Enquiry results](./disclosures/2026-12-29-vap-mortgage-sponsorship.md#enquiry-results) cover 33 mortgage licensing and registration desks in the US and Canada.

- [The appraiser is missing from the search. What can we conclude?](./disclosures/2026-12-29-vap-credential-searches.md)
  Test an empty search result against a dated appraisal. Check what changes when an AI summary drops “Associate” from an inspector’s title.
  ([日本語](./disclosures/2026-12-29-vap-credential-searches.md#日本語))
  [Enquiry results](./disclosures/2026-12-29-vap-credential-searches.md#enquiry-results) cover 54 emails to property and inspection licensing desks.

- [The download link expired. Did the permit expire too?](./disclosures/2026-12-29-vap-permit-dates.md)
  Check which claim loses its evidence when a saved permit goes missing.
  ([日本語](./disclosures/2026-12-29-vap-permit-dates.md#日本語))
  [Enquiry results](./disclosures/2026-12-29-vap-permit-dates.md#enquiry-results) cover 44 desks in Japan and the United States.
  [Which work does the approval cover?](./disclosures/2026-12-29-vap-permit-dates.md#which-work-does-the-approval-cover)
  Check the work description and the plan named in the approval.
  ([日本語](./disclosures/2026-12-29-vap-permit-dates.md#承認はどの工事に及ぶか)).

- [Which plots do the completion reports cover?](./disclosures/2026-12-29-vap-partial-completion.md)
  Compare two filings with a four-plot map. Test an overlap, a late filing and a revised boundary.
  ([日本語](./disclosures/2026-12-29-vap-partial-completion.md#日本語))
  [Enquiry results](./disclosures/2026-12-29-vap-partial-completion.md#enquiry-results) cover 36 offices in 11 Japanese prefectures.

- [Does a missing attachment mean the plan was never filed?](./disclosures/2026-12-29-vap-referenced-records.md)
  Test a reference to an earlier drawing against two premises, a revision and a later copy.
  ([日本語](./disclosures/2026-12-29-vap-referenced-records.md#日本語))
  [Enquiry results](./disclosures/2026-12-29-vap-referenced-records.md#enquiry-results) cover 29 new offices.
  [Did the search cover this profession?](./disclosures/2026-12-29-vap-referenced-records.md#did-the-search-cover-this-profession)
  Check which professions the register lists before interpreting an empty result.
  ([日本語](./disclosures/2026-12-29-vap-referenced-records.md#検索対象にその職種が含まれていたか)).
  [A separate clarification](./disclosures/2026-12-29-vap-referenced-records.md#a-separate-clarification-on-an-earlier-enquiry) identifies the record behind a shipment date.

- [Seven US state offices replied. What could VSO verify?](./disclosures/2026-12-29-vap-us-state-replies.md)
  Compare the guidance with VSO’s follow-ups on credentials, waste records and a charity’s expenses.
  These seven exchanges trace back to existing enquiries.
  ([日本語](./disclosures/2026-12-29-vap-us-state-replies.md#日本語) ·
  [Counting method](./disclosures/2026-12-29-vap-us-state-replies.md#how-we-counted-the-exchanges))

- [The register changed on 12 June. Did the licence renew that day?](./disclosures/2026-12-29-vap-registry-dates.md)
  Follow one registration through a list, a renewal notice and a correction.
  ([日本語](./disclosures/2026-12-29-vap-registry-dates.md#日本語))
  [Enquiry results](./disclosures/2026-12-29-vap-registry-dates.md#enquiry-results) cover 31 offices. Staff at four have replied.
  [Five earlier replies](./disclosures/2026-12-29-vap-registry-dates.md#lessons-from-earlier-replies) show how to check scope and dates.
  [Did the commission find a violation?](./disclosures/2026-12-29-vap-registry-dates.md#did-the-commission-find-a-violation)
  Match each allegation to its own finding and disposition.
  ([日本語](./disclosures/2026-12-29-vap-registry-dates.md#委員会は違反を認定したか)).
  [Which year does the roster cover?](./disclosures/2026-12-29-vap-registry-dates.md#which-year-does-the-roster-cover)
  Keep the licence year with each entry and track signed verification separately.
  ([日本語](./disclosures/2026-12-29-vap-registry-dates.md#名簿の対象はどの免許年度か)).
  [Does the title establish a certification level?](./disclosures/2026-12-29-vap-registry-dates.md#does-the-title-establish-a-certification-level)
  Check which roles the request process covers before assigning a level to an assistant.
  ([日本語](./disclosures/2026-12-29-vap-registry-dates.md#職名だけで認定等級が分かるか)).

- [Who signed and who lent the money?](./disclosures/2026-12-29-vap-credential-evidence.md#who-signed-and-who-lent-the-money)
  Read the roles on a disclosure before checking each licence.
  ([日本語](./disclosures/2026-12-29-vap-credential-evidence.md#署名した人と貸し手は誰か)).
  [What if the file contains no paper licence?](./disclosures/2026-12-29-vap-credential-evidence.md#what-if-the-file-contains-no-paper-licence)
  Separate the contents of the file from the originator’s status on the relevant date.
  ([日本語](./disclosures/2026-12-29-vap-credential-evidence.md#紙の免許証がファイルにないときは何が分かるか)).
  [Whose licence does the number identify?](./disclosures/2026-12-29-vap-credential-evidence.md#whose-licence-does-the-number-identify)
  Check a branch identifier and an individual credential separately, including the date each covers.
  ([日本語](./disclosures/2026-12-29-vap-credential-evidence.md#その免許番号は誰のものか)).
  [When did the credential take effect?](./disclosures/2026-12-29-vap-credential-evidence.md#when-did-the-credential-take-effect)
  A course ends in April. The register shows an active credential in June. What can we say about April?
  ([日本語](./disclosures/2026-12-29-vap-credential-evidence.md#資格の有効期間はいつ始まったか)).
  [Did the draft replace the brokerage with a team name?](./disclosures/2026-12-29-vap-credential-evidence.md#did-the-draft-replace-the-brokerage-with-a-team-name)
  Compare the brokerage on the individual entry with the name in the advert.
  ([日本語](./disclosures/2026-12-29-vap-credential-evidence.md#仲介会社名がチーム名に置き換わっていないか)).
  [Which business did the register name?](./disclosures/2026-12-29-vap-credential-evidence.md#which-business-did-the-register-name)
  Use the edition covering the advert and check whether it names a supervisor.
  ([日本語](./disclosures/2026-12-29-vap-credential-evidence.md#その版の名簿で確認できる所属先はどこか)).
  [Which licence did the record show?](./disclosures/2026-12-29-vap-credential-evidence.md#which-licence-did-the-record-show)
  Check each role and look for an issue date before describing a licence as newly issued.
  ([日本語](./disclosures/2026-12-29-vap-credential-evidence.md#記録に載った免許の種類と交付日をどう確かめるか)).
  [Which date belongs to temporary authority?](./disclosures/2026-12-29-vap-credential-evidence.md#which-date-belongs-to-temporary-authority)
  Pair each date with the event it describes before reporting when a licence was issued.
  ([日本語](./disclosures/2026-12-29-vap-credential-evidence.md#一時的な業務権限の日付と免許交付日をどう区別するか)).
  [Which branch does the entry identify?](./disclosures/2026-12-29-vap-credential-evidence.md#which-branch-does-the-entry-identify)
  Check the location before attributing a company record to a particular branch.
  ([日本語](./disclosures/2026-12-29-vap-credential-evidence.md#会社の登録から支店まで特定できるか)).

- [Does a shared broker establish team membership?](./disclosures/2026-12-29-vap-register-relationships.md)
  Two records name the same broker. Test what a later team roster can establish about an earlier date.
  ([日本語](./disclosures/2026-12-29-vap-register-relationships.md#日本語))
  [Nine replies to earlier enquiries](./disclosures/2026-12-29-vap-register-relationships.md#what-we-learned-from-nine-earlier-enquiries)
  identify useful records and their limits.
  [New enquiries](./disclosures/2026-12-29-vap-register-relationships.md#enquiry-results) cover 16 offices in Japan and six US boards.

- [Which trade received the score of 814?](./disclosures/2026-12-29-vap-contractor-scores.md)
  An AI summary gives a paving contractor the score from a different row.
  Hide the paving score and check what the remaining records support.
  ([日本語](./disclosures/2026-12-29-vap-contractor-scores.md#日本語))
  [Enquiry results](./disclosures/2026-12-29-vap-contractor-scores.md#enquiry-results)
  cover 12 offices in Japan and three licensing boards in two US states.

- [Which address belonged to the branch on 8 June?](./disclosures/2026-12-28-vap-branch-records.md)
  An AI summary pairs the head office address with the date a branch filed a notice.
  Hide the move date and check which claims the documents still support.
  ([日本語](./disclosures/2026-12-28-vap-branch-records.md#日本語))
  [Enquiry results](./disclosures/2026-12-28-vap-branch-records.md#enquiry-results)
  cover six Japanese prefectures and four US states.
  [Who supervised the trainee?](./disclosures/2026-12-28-vap-branch-records.md#who-supervised-the-trainee)
  Two names on one report give a reviewer a place to start. Look for the recorded relationship.
  ([日本語](./disclosures/2026-12-28-vap-branch-records.md#研修中の鑑定人を誰が監督したか)).
  [Which firm did the salesperson represent?](./disclosures/2026-12-28-vap-branch-records.md#which-firm-did-the-salesperson-represent)
  A start date for the latest affiliation leaves earlier affiliations open.
  ([日本語](./disclosures/2026-12-28-vap-branch-records.md#掲載日の所属先はどこか)).

- [Which brokerage did the agent represent on 7 May?](./disclosures/2026-12-28-vap-property-credentials.md)
  A listing names one firm. A later register search names another.
  Check what the register says about the listing date before changing the listing.
  ([日本語](./disclosures/2026-12-28-vap-property-credentials.md#日本語))
  [Enquiry results](./disclosures/2026-12-28-vap-property-credentials.md#enquiry-results)
  cover 12 real estate licensing offices in 12 US states.
  [Who hosted the open house?](./disclosures/2026-12-28-vap-property-credentials.md#who-hosted-the-open-house)
  Check the license type before describing the host as the broker.
  ([日本語](./disclosures/2026-12-28-vap-property-credentials.md#内覧会を担当した人の免許区分は何か)).
  [Does the agent belong to the team?](./disclosures/2026-12-28-vap-property-credentials.md#does-the-agent-belong-to-the-team)
  An agent and a team can share a sponsoring broker without a record linking them to each other.
  ([日本語](./disclosures/2026-12-28-vap-property-credentials.md#担当者がそのチームに所属すると分かるか)).
  [How far back does the history reach?](./disclosures/2026-12-28-vap-property-credentials.md#how-far-back-does-the-history-reach)
  Test the listing date against the period each entry actually covers.
  ([日本語](./disclosures/2026-12-28-vap-property-credentials.md#履歴は掲載日までさかのぼれるか)).

- [Whose number is on the plan?](./disclosures/2026-12-28-vap-project-credentials.md)
  A firm number appears beside a surveyor’s name. Trace the credential
  to its holder, then check who reviewed the drawing and when.
  ([日本語](./disclosures/2026-12-28-vap-project-credentials.md#日本語))
  [Enquiry results](./disclosures/2026-12-28-vap-project-credentials.md#enquiry-results)
  cover 75 regulatory offices in 11 jurisdictions.
  [One enquiry, two form submissions](./disclosures/2026-12-28-vap-project-credentials.md#one-enquiry-two-form-submissions)
  ([日本語](./disclosures/2026-12-28-vap-project-credentials.md#一つの照会に対する2回のフォーム送信))
  explains how VSO counted two receipts for a question about licence history.
  [Was the registration active in November?](./disclosures/2026-12-28-vap-project-credentials.md#was-the-registration-active-in-november)
  A March lookup and a current roster can still leave the signing date open.
  ([日本語](./disclosures/2026-12-28-vap-project-credentials.md#11月の署名日に登録は有効だったか)).
  [Which title belongs to each person on the plan?](./disclosures/2026-12-28-vap-project-credentials.md#which-title-belongs-to-each-person-on-the-plan)
  The office forwarded the question. VSO is waiting to learn which field distinguishes the titles.
  ([日本語](./disclosures/2026-12-28-vap-project-credentials.md#図面の二人の職種はどの欄で見分けるか)).
  [Which holder and dates does the record cover?](./disclosures/2026-12-28-vap-project-credentials.md#which-holder-and-dates-does-the-record-cover)
  Check the firm and each person separately, then look for gaps in the licence history.
  ([日本語](./disclosures/2026-12-28-vap-project-credentials.md#記録は誰の免許をどの期間まで裏付けるか)).
  [Which part of the claim is still open?](./disclosures/2026-12-28-vap-project-credentials.md#which-part-of-the-claim-is-still-open)
  Compare a plan date with the renewal history and a report title with the registration category.
  ([日本語](./disclosures/2026-12-28-vap-project-credentials.md#主張のどこが未確認か)).
  [What if one person holds both credentials?](./disclosures/2026-12-28-vap-project-credentials.md#what-if-one-person-holds-both-credentials)
  Return to the site plan and compare each role with the credentials on record.
  ([日本語](./disclosures/2026-12-28-vap-project-credentials.md#一人で両方の資格を持つ場合はどう読むか)).
  [When was the register last checked?](./disclosures/2026-12-28-vap-project-credentials.md#when-was-the-register-last-checked)
  A report can carry a new date while its licence lookup is a year old.
  ([日本語](./disclosures/2026-12-28-vap-project-credentials.md#登録簿を最後に確認したのはいつか)).

- [What does a search with no matches establish?](./disclosures/2026-12-28-vap-register-searches.md)
  Repeat a license search with one filter removed. Compare the result
  with a timed-out request and decide what the directory can publish.
  ([日本語](./disclosures/2026-12-28-vap-register-searches.md#日本語))
  [Enquiry results](./disclosures/2026-12-28-vap-register-searches.md#enquiry-results)
  cover 66 regulatory offices in eight jurisdictions.
  [Whose credential does the entry describe?](./disclosures/2026-12-28-vap-register-searches.md#whose-credential-does-the-entry-describe)
  Check the title as displayed and whether the holder is a facility or a practitioner.
  ([日本語](./disclosures/2026-12-28-vap-register-searches.md#名簿は誰のどの資格を示しているか)).
  [When was the licence checked?](./disclosures/2026-12-28-vap-register-searches.md#when-was-the-licence-checked)
  A new page date can hide an old lookup. Keep the search date with the result.
  ([日本語](./disclosures/2026-12-28-vap-register-searches.md#免許を確認したのはいつか)).
  [Was the licence active on the service date?](./disclosures/2026-12-28-vap-register-searches.md#was-the-licence-active-on-the-service-date)
  Two different histories can produce the same current status.
  ([日本語](./disclosures/2026-12-28-vap-register-searches.md#サービス提供日に免許は有効だったか)).
  [What did the two dates resolve?](./disclosures/2026-12-28-vap-register-searches.md#what-did-the-two-dates-resolve)
  Check whether the licence had been issued by the service date.
  ([日本語](./disclosures/2026-12-28-vap-register-searches.md#二つの日付で何が分かったか)).
  [What did the name search miss?](./disclosures/2026-12-28-vap-register-searches.md#what-did-the-name-search-miss)
  Try a nickname, a surname and a license number against the same register.
  ([日本語](./disclosures/2026-12-28-vap-register-searches.md#名前での検索は何を見落としたか)).
  [Who holds the specialty credential?](./disclosures/2026-12-28-vap-register-searches.md#who-holds-the-specialty-credential)
  Check the individual qualification behind a service listed by a clinic.
  ([日本語](./disclosures/2026-12-28-vap-register-searches.md#専門資格を持つのは誰か)).
  [Whose name did the reviewer search for?](./disclosures/2026-12-28-vap-register-searches.md#whose-name-did-the-reviewer-search-for)
  A search under a clinic’s trading name leaves each practitioner’s licence status open.
  ([日本語](./disclosures/2026-12-28-vap-register-searches.md#誰の名前で検索したか)).
  [How many offices have now replied?](./disclosures/2026-12-28-vap-register-searches.md#how-many-offices-have-now-replied)
  Count each office once even when an automatic notice and a staff reply arrive separately.
  ([日本語](./disclosures/2026-12-28-vap-register-searches.md#担当者から回答があった窓口は何件か)).

- [Was the therapist licensed on the visit date?](./disclosures/2026-12-28-vap-therapy-registers.md)
  Compare the visit log with a later lookup and the license history.
  What changes if the effective date turns out to be an upload date?
  ([日本語](./disclosures/2026-12-28-vap-therapy-registers.md#日本語))
  [Enquiry results](./disclosures/2026-12-28-vap-therapy-registers.md#enquiry-results)
  cover 55 regulatory offices in four jurisdictions.
  [Do two listings mean two PTs?](./disclosures/2026-12-28-vap-therapy-registers.md#do-two-listings-mean-two-pts)
  Count each practitioner once and check each workplace separately.
  ([日本語](./disclosures/2026-12-28-vap-therapy-registers.md#掲載先が2か所なら理学療法士は何人か)).
  [When did the renewed license take effect?](./disclosures/2026-12-28-vap-therapy-registers.md#when-did-the-renewed-license-take-effect)
  Separate the clinic announcement, the lookup and the effective date.
  ([日本語](./disclosures/2026-12-28-vap-therapy-registers.md#更新後の免許はいつから有効か)).
  [How many clinicians do the two clinics list?](./disclosures/2026-12-28-vap-therapy-registers.md#how-many-clinicians-do-the-two-clinics-list)
  Keep both listings when one person works at several locations.
  ([日本語](./disclosures/2026-12-28-vap-therapy-registers.md#勤務先が複数なら何人と数えるか)).
  [Which date does the register search cover?](./disclosures/2026-12-28-vap-therapy-registers.md#which-date-does-the-register-search-cover)
  Keep the search filters and lookup time so a reviewer can check a dated claim.
  ([日本語](./disclosures/2026-12-28-vap-therapy-registers.md#登録簿の検索結果はいつの状態を示すか)).
  [Does appearing on a list mean the licence is active?](./disclosures/2026-12-28-vap-therapy-registers.md#does-appearing-on-a-list-mean-the-licence-is-active)
  Read the status and the period it covers before describing the licence as active.
  ([日本語](./disclosures/2026-12-28-vap-therapy-registers.md#一覧に載っていれば免許は有効か)).

- [How many specialists does the directory show?](./disclosures/2026-12-28-vap-dental-optical-registers.md)
  Two locations share an identifier. Check whether it belongs to a person or a practice
  before counting practitioners or attributing a specialty.
  ([日本語](./disclosures/2026-12-28-vap-dental-optical-registers.md#日本語))
  [Enquiry results](./disclosures/2026-12-28-vap-dental-optical-registers.md#enquiry-results)
  cover 48 dental and optical regulatory offices in 10 jurisdictions.
  [Which course did the registrant complete?](./disclosures/2026-12-28-vap-dental-optical-registers.md#which-course-did-the-registrant-complete)
  Public training requirements and an individual course record answer different questions.
  ([日本語](./disclosures/2026-12-28-vap-dental-optical-registers.md#登録記録から特定の講座の修了は分かるか)).
  [Whose specialty license?](./disclosures/2026-12-28-vap-dental-optical-registers.md#whose-specialty-license)
  Change the license holder and check which profile can still show the specialty.
  ([日本語](./disclosures/2026-12-28-vap-dental-optical-registers.md#専門免許は誰のものか)).

- [Which apple lots does the certificate cover?](./disclosures/2026-12-28-vap-agricultural-labels.md)
  Match the product and packing site to the certificate in force on the
  packing date. Check what a later amendment changes for each lot.
  ([日本語](./disclosures/2026-12-28-vap-agricultural-labels.md#日本語))
  [Enquiry results](./disclosures/2026-12-28-vap-agricultural-labels.md#enquiry-results)
  cover 38 emails to public offices in 17 countries (33 enquiries and 5 replies).
  [What does a conversion date establish?](./disclosures/2026-12-28-vap-agricultural-labels.md#what-does-a-conversion-date-establish)
  Check which product the record covers and when the stated labelling status applied.
  ([日本語](./disclosures/2026-12-28-vap-agricultural-labels.md#転換開始日から何が分かるか)).
  [Does the entry cover the 2027 harvest?](./disclosures/2026-12-28-vap-agricultural-labels.md#does-the-entry-cover-the-2027-harvest)
  Compare the date on the certificate with the date beside the parcel.
  ([日本語](./disclosures/2026-12-28-vap-agricultural-labels.md#2027年の収穫分も対象か)).
  [Does membership establish certification?](./disclosures/2026-12-28-vap-agricultural-labels.md#does-membership-establish-certification)
  Read the type of organisation on the producer’s row before describing the certification route.
  ([日本語](./disclosures/2026-12-28-vap-agricultural-labels.md#生産者の登録から認証の有無まで分かるか)).
  [How many operators are there?](./disclosures/2026-12-28-vap-agricultural-labels.md#how-many-operators-are-there)
  Count operators who do both activities once. The number of sites remains unknown.
  ([日本語](./disclosures/2026-12-28-vap-agricultural-labels.md#事業者の重複をどう除くか)).
  [Which product does the registered name cover?](./disclosures/2026-12-28-vap-agricultural-labels.md#which-product-does-the-registered-name-cover)
  Check the name and specification, then look for evidence about the item on sale.
  ([日本語](./disclosures/2026-12-28-vap-agricultural-labels.md#登録された名称はどの商品を対象とするか)).

- [Were all 12 water connections completed in June?](./disclosures/2026-12-28-vap-water-records.md)
  Check a contractor register and a set of completion reports. One report
  arrives in July for work done in June. What can the reviewer now confirm?
  ([日本語](./disclosures/2026-12-28-vap-water-records.md#日本語))
  [Enquiry results](./disclosures/2026-12-28-vap-water-records.md#enquiry-results)
  cover 37 emails to public offices in 12 countries.
  [How can a reviewer check a new expiry date?](./disclosures/2026-12-28-vap-water-records.md#how-can-a-reviewer-check-a-new-expiry-date)
  Use the designation number to find the expiry date in a dated copy of the list.
  ([日本語](./disclosures/2026-12-28-vap-water-records.md#更新後の有効期限をどう確認するか)).
  [Which volume belongs to this season?](./disclosures/2026-12-28-vap-water-records.md#which-volume-belongs-to-this-season)
  A water share and a seasonal allocation use the same unit. Check the field and the season.
  ([日本語](./disclosures/2026-12-28-vap-water-records.md#今季の割当量はどの数字か)).
  [Did an address amendment add a registration?](./disclosures/2026-12-28-vap-water-records.md#did-an-address-amendment-add-a-registration)
  Count distinct registrations and record a delivery failure separately.
  ([日本語](./disclosures/2026-12-28-vap-water-records.md#住所の変更で登録が増えたか)).

- [Was all the refrigerant reclaimed?](./disclosures/2026-12-28-vap-product-recovery.md)
  Follow 12 kg from a chiller to a processing facility. Check how much
  was reclaimed, how much was destroyed and what remains unknown.
  ([日本語](./disclosures/2026-12-28-vap-product-recovery.md#日本語))
  [Enquiry results](./disclosures/2026-12-28-vap-product-recovery.md#enquiry-results)
  cover 36 emails to public offices in 17 countries and territories.
  [How many offices acknowledged receipt?](./disclosures/2026-12-28-vap-product-recovery.md#how-many-offices-acknowledged-receipt)
  One more automatic notice brought the total to five offices.
  ([日本語](./disclosures/2026-12-28-vap-product-recovery.md#受信を自動通知した窓口数)).
  [When did the producer join the scheme?](./disclosures/2026-12-28-vap-product-recovery.md#when-did-the-producer-join-the-scheme)
  Check membership dates separately from the year for which the scheme held approval.
  ([日本語](./disclosures/2026-12-28-vap-product-recovery.md#生産者が制度に加入した日は分かるか)).

- [Did the registered lender send this message?](./disclosures/2026-12-27-vap-lender-registers.md)
  Compare two registers with the same number, then check what a later
  contact update can tell you about the original sender.
  ([日本語](./disclosures/2026-12-27-vap-lender-registers.md#日本語))
  [Enquiry results](./disclosures/2026-12-27-vap-lender-registers.md#enquiry-results)
  cover 21 additional offices in Japan, New Zealand and the Isle of Man.
  [When did the last lookup succeed?](./disclosures/2026-12-27-vap-lender-registers.md#when-did-the-last-lookup-succeed)
  An earlier match leaves current registration open if a new search fails.
  ([日本語](./disclosures/2026-12-27-vap-lender-registers.md#最後に検索できたのはいつか)).
  [Does the list include branches?](./disclosures/2026-12-27-vap-lender-registers.md#does-the-list-include-branches)
  Check which locations the list covers before drawing a conclusion about a branch.
  ([日本語](./disclosures/2026-12-27-vap-lender-registers.md#公開一覧に営業所も載るか)).
  [What if a search omits a field?](./disclosures/2026-12-27-vap-lender-registers.md#what-if-a-search-omits-a-field)
  Check the form for the field and the individual record for its value.
  ([日本語](./disclosures/2026-12-27-vap-lender-registers.md#検索結果に項目がない場合)).
  [Did the reviewer inspect the register?](./disclosures/2026-12-27-vap-lender-registers.md#did-the-reviewer-inspect-the-register)
  Distinguish a web search from a dated inspection and check which period the evidence covers.
  ([日本語](./disclosures/2026-12-27-vap-lender-registers.md#登録簿を実際に閲覧したか)).

- [Does a missing return copy mean the waste went untreated?](./disclosures/2026-12-27-vap-manifest-return.md)
  Check a late record against the right shipment, then count the manifests
  issued, treatments recorded and return copies available in March.
  ([日本語](./disclosures/2026-12-27-vap-manifest-return.md#日本語))
  [Enquiry results](./disclosures/2026-12-27-vap-manifest-return.md#enquiry-results)
  cover 19 additional municipal offices in Japan.
  [Which event does the date record?](./disclosures/2026-12-27-vap-manifest-return.md#which-event-does-the-date-record)
  One office identified the source for examples of how to read the electronic record.
  ([日本語](./disclosures/2026-12-27-vap-manifest-return.md#日付はどの出来事を示すか)).
  [Which facility and which stage?](./disclosures/2026-12-27-vap-manifest-return.md#which-facility-and-which-stage)
  Check each facility separately and trace the residue through final disposal.
  ([日本語](./disclosures/2026-12-27-vap-manifest-return.md#どの施設のどの工程を確認できるか)).
  [Which shipment does the report cover?](./disclosures/2026-12-27-vap-manifest-return.md#which-shipment-does-the-report-cover)
  A reviewer needs a report tied to the shipment, even if the operator can use the system.
  ([日本語](./disclosures/2026-12-27-vap-manifest-return.md#この搬入に対応する処分終了報告はあるか)).
  [What does a blank site entry establish?](./disclosures/2026-12-27-vap-manifest-return.md#what-does-a-blank-site-entry-establish)
  A carrier can appear in a permit register even when its transfer sites do not.
  ([日本語](./disclosures/2026-12-27-vap-manifest-return.md#積替え保管場所が検索結果に出ないとき)).
  [Which records does the count include?](./disclosures/2026-12-27-vap-manifest-return.md#which-records-does-the-count-include)
  Check the scope of a count before using it as a total across reporting channels.
  ([日本語](./disclosures/2026-12-27-vap-manifest-return.md#紙の交付枚数に電子分も含まれるか)).
  [Did recycling meet the target?](./disclosures/2026-12-27-vap-manifest-return.md#did-recycling-meet-the-target)
  A result from last year cannot establish progress against this year's target.
  ([日本語](./disclosures/2026-12-27-vap-manifest-return.md#再生利用の目標と実績は同じ年度か)).

- [Did the facility recycle all 10 tonnes?](./disclosures/2026-12-27-vap-waste-tracking.md)
  Review a corrected receipt and two recycling records. The quantities add
  up, but one record belongs to a different load.
  ([日本語](./disclosures/2026-12-27-vap-waste-tracking.md#日本語))
  [Enquiry results](./disclosures/2026-12-27-vap-waste-tracking.md#enquiry-results)
  cover 121 initial emails across three rounds. The
  [latest 30](./disclosures/2026-12-27-vap-waste-tracking.md#30-afternoon-enquiries-on-28-december-2026)
  went to offices in 14 countries and territories.
  [Which records could the reviewer see?](./disclosures/2026-12-27-vap-waste-tracking.md#which-records-could-the-reviewer-see)
  Repeat the 16:15 check with only the corrected receipt.
  ([日本語](./disclosures/2026-12-27-vap-waste-tracking.md#確認者が閲覧できた記録はどれか)).
  [How many offices sent a staff response?](./disclosures/2026-12-27-vap-waste-tracking.md#how-many-offices-sent-a-staff-response)
  One of the 11 offices that sent automatic notices also replied through a member of staff.
  ([日本語](./disclosures/2026-12-27-vap-waste-tracking.md#午前に照会した窓口の回答状況)).
  [What does each waste record establish?](./disclosures/2026-12-27-vap-waste-tracking.md#what-does-each-waste-record-establish)
  Four offices explained how to check permits, disposal records and figures for waste generation.
  ([日本語](./disclosures/2026-12-27-vap-waste-tracking.md#廃棄物の記録からどこまで分かるか)).
  [Where does the permit show storage?](./disclosures/2026-12-27-vap-waste-tracking.md#where-does-the-permit-show-storage)
  A fifth office explained why a search result alone cannot settle a storage question.
  ([日本語](./disclosures/2026-12-27-vap-waste-tracking.md#積替え保管の許可をどこで確かめるか)).
  [When did treatment take place?](./disclosures/2026-12-27-vap-waste-tracking.md#when-did-treatment-take-place)
  Check the treatment date before assigning a year to a quantity.
  ([日本語](./disclosures/2026-12-27-vap-waste-tracking.md#受入れと処分の年度が異なるとき)).
  [When did the permit change take effect?](./disclosures/2026-12-27-vap-waste-tracking.md#when-did-the-permit-change-take-effect)
  A public notice describes a proposed change. Look for the dated decision covering that activity.
  ([日本語](./disclosures/2026-12-27-vap-waste-tracking.md#許可の変更はいつ発効したか)).
  [What does the transporter registration cover?](./disclosures/2026-12-27-vap-waste-tracking.md#what-does-the-transporter-registration-cover)
  The registration gives dates for transport. A claim about treatment needs evidence for the site.
  ([日本語](./disclosures/2026-12-27-vap-waste-tracking.md#運搬業の登録から処理施設の権限まで分かるか)).
  [One shipment, three dates](./disclosures/2026-12-27-vap-waste-tracking.md#one-shipment-three-dates)
  Match the shipment and receipt to one load, then check the quantity independently.
  ([日本語](./disclosures/2026-12-27-vap-waste-tracking.md#一つの出荷に三つの日付)).
  [Do two entries mean two deliveries?](./disclosures/2026-12-27-vap-waste-tracking.md#do-two-entries-mean-two-deliveries)
  A pair of matching entries could represent 4 or 8 tonnes. Check the migration log or receipts.
  ([日本語](./disclosures/2026-12-27-vap-waste-tracking.md#記録が2行あれば搬入も2回か)).
  [How much was recycled after sorting?](./disclosures/2026-12-27-vap-waste-tracking.md#how-much-was-recycled-after-sorting)
  Match the weight sent for recycling to the outcome for the same load.
  ([日本語](./disclosures/2026-12-27-vap-waste-tracking.md#選別後に再資源化された量はどれだけか)).
  [Which activities did the permit cover?](./disclosures/2026-12-27-vap-waste-tracking.md#which-activities-did-the-permit-cover)
  Trace each activity from the application to the scope of the issued permit.
  ([日本語](./disclosures/2026-12-27-vap-waste-tracking.md#許可がどの作業に及ぶか)).
  [Where was the waste measured?](./disclosures/2026-12-27-vap-waste-tracking.md#where-was-the-waste-measured)
  Check which collections entered treatment before subtracting monthly totals.
  ([日本語](./disclosures/2026-12-27-vap-waste-tracking.md#廃棄物の量をどの時点で測ったか)).
  [Does the permit cover both areas?](./disclosures/2026-12-27-vap-waste-tracking.md#does-the-permit-cover-both-areas)
  Check whether the permit covers the same waste code in each collection area.
  ([日本語](./disclosures/2026-12-27-vap-waste-tracking.md#収集許可は両方の区域に及ぶか)).

- [Does this registration cover the stay?](./disclosures/2026-12-27-vap-travel-registers.md)
  Two nights, two units and one renewal receipt. Check each night against the
  register, then decide what the evidence says about the traveller’s deposit.
  ([日本語](./disclosures/2026-12-27-vap-travel-registers.md#日本語))
  [Enquiry results](./disclosures/2026-12-27-vap-travel-registers.md#enquiry-results)
  cover 112 additional offices in 29 countries and territories.
  [What does an accommodation list establish?](./disclosures/2026-12-27-vap-travel-registers.md#what-does-an-accommodation-list-establish)
  Two offices explained where to look for a filing and how to read a list of new permits.
  ([日本語](./disclosures/2026-12-27-vap-travel-registers.md#宿泊施設一覧の対象をどう読むか)).
  [Which office covers the property?](./disclosures/2026-12-27-vap-travel-registers.md#which-office-covers-the-property)
  A property can fall outside the area covered by the list a reviewer searched.
  ([日本語](./disclosures/2026-12-27-vap-travel-registers.md#どの窓口の一覧を確認するか)).
  [Which terms applied to the booking?](./disclosures/2026-12-27-vap-travel-registers.md#which-terms-applied-to-the-booking)
  Check the version shown at booking separately from the operator's registration.
  ([日本語](./disclosures/2026-12-27-vap-travel-registers.md#予約に適用された約款はどの版か)).
  [Which list supports a licence claim?](./disclosures/2026-12-27-vap-travel-registers.md#which-list-supports-a-licence-claim)
  Match the property and date to the list that records the relevant procedure.
  ([日本語](./disclosures/2026-12-27-vap-travel-registers.md#届出と許可のどちらを確認したか)).
  [Did a change of name mean a new licence?](./disclosures/2026-12-27-vap-travel-registers.md#did-a-change-of-name-mean-a-new-licence)
  A list can show the new name while leaving the reason for the change open.
  ([日本語](./disclosures/2026-12-27-vap-travel-registers.md#名称の変更で新たな許可が出たといえるか)).
  [Whose permit covers the stay?](./disclosures/2026-12-27-vap-travel-registers.md#whose-permit-covers-the-stay)
  An old listing can still display a permit after a property changes hands.
  ([日本語](./disclosures/2026-12-27-vap-travel-registers.md#宿泊日に有効な許可は誰のものか)).
  [Does the registration cover the whole home?](./disclosures/2026-12-27-vap-travel-registers.md#does-the-registration-cover-the-whole-home)
  Check both the space covered by the entry and whether the host will be present.
  ([日本語](./disclosures/2026-12-27-vap-travel-registers.md#住宅全体での宿泊まで登録の対象か)).
  [Will the host be there on the night booked?](./disclosures/2026-12-27-vap-travel-registers.md#will-the-host-be-there-on-the-night-booked)
  Compare the listing with the hosting condition before drawing conclusions about the stay.
  ([日本語](./disclosures/2026-12-27-vap-travel-registers.md#宿泊当日にホストは在宅するか)).
  [Which unit does the entry cover?](./disclosures/2026-12-27-vap-travel-registers.md#which-unit-does-the-entry-cover)
  Try two units at the same street address.
  ([日本語](./disclosures/2026-12-27-vap-travel-registers.md#登録がどの部屋を指すか)).
  [Which bedrooms does the permit cover?](./disclosures/2026-12-27-vap-travel-registers.md#which-bedrooms-does-the-permit-cover)
  Compare the number of rooms first, then check which rooms the permit identifies.
  ([日本語](./disclosures/2026-12-27-vap-travel-registers.md#許可の対象はどの寝室か)).
  [Which flat does the permit name?](./disclosures/2026-12-27-vap-travel-registers.md#which-flat-does-the-permit-name)
  Match the advertised unit to the unit named in the permit record.
  ([日本語](./disclosures/2026-12-27-vap-travel-registers.md#許可記録に載っているのはどの住戸か)).
  [Which register should the traveller check?](./disclosures/2026-12-27-vap-travel-registers.md#which-register-should-the-traveller-check)
  Check the licensing jurisdiction, the holder’s trading name and the dates a licence covers.
  ([日本語](./disclosures/2026-12-27-vap-travel-registers.md#旅行者はどの台帳を確認すればよいか)).
  [Whose licence number appears in the advert?](./disclosures/2026-12-27-vap-travel-registers.md#whose-licence-number-appears-in-the-advert)
  Check the operator and term when a property changes hands.
  ([日本語](./disclosures/2026-12-27-vap-travel-registers.md#広告の許可番号は誰のものか)).
  [Does the registration settle a refund claim?](./disclosures/2026-12-27-vap-travel-registers.md#does-the-registration-settle-a-refund-claim)
  Check what happens if the seller cancels the trip.
  ([日本語](./disclosures/2026-12-27-vap-travel-registers.md#販売者の登録で返金の可否が分かるか)).
  [When did the renewed registration begin?](./disclosures/2026-12-27-vap-travel-registers.md#when-did-the-renewed-registration-begin)
  The office acknowledged the reply. Check each night against the registration period that covers it.
  ([日本語](./disclosures/2026-12-27-vap-travel-registers.md#更新後の登録期間はいつ始まったか)).
  [Can a shared name identify the licence holder?](./disclosures/2026-12-27-vap-travel-registers.md#can-a-shared-name-identify-the-licence-holder)
  Check which details the public list gives for the main office.
  ([日本語](./disclosures/2026-12-27-vap-travel-registers.md#同じ店名から免許名義人を特定できるか)).
  [What did the search match?](./disclosures/2026-12-27-vap-travel-registers.md#what-did-the-search-match)
  Record the search term and the entry it returned.
  ([日本語](./disclosures/2026-12-27-vap-travel-registers.md#検索で一致したのは何か)).
  [Can a name identify a branch?](./disclosures/2026-12-27-vap-travel-registers.md#can-a-name-identify-a-branch)
  Change only the booking address and check whether the entry still supports it.
  ([日本語](./disclosures/2026-12-27-vap-travel-registers.md#同じ名称から支店を特定できるか)).
  [Which names does the holder use?](./disclosures/2026-12-27-vap-travel-registers.md#which-names-does-the-holder-use)
  Look for the trading name on the holder’s entry before linking a booking page to a licence.
  ([日本語](./disclosures/2026-12-27-vap-travel-registers.md#免許名義人が使う別名はどこで確認できるか)).
  [Who sold this booking?](./disclosures/2026-12-27-vap-travel-registers.md#who-sold-this-booking)
  Read the licence for its scope and the booking documents for the identity of the seller.
  ([日本語](./disclosures/2026-12-27-vap-travel-registers.md#この予約の販売者は誰か)).
  [What did the refund enquiry resolve?](./disclosures/2026-12-27-vap-travel-registers.md#what-did-the-refund-enquiry-resolve)
  The office identified a public reference. A refund decision still depends on the booking and cancellation.
  ([日本語](./disclosures/2026-12-27-vap-travel-registers.md#返金の照会で何が分かったか)).
  [What closed when the office transferred the enquiry?](./disclosures/2026-12-27-vap-travel-registers.md#what-closed-when-the-office-transferred-the-enquiry)
  The first desk closed its case when it transferred the question about the flat.
  ([日本語](./disclosures/2026-12-27-vap-travel-registers.md#転送で終了したのはどの手続きか)).
  [Does an operator account identify the permitted flat?](./disclosures/2026-12-27-vap-travel-registers.md#does-an-operator-account-identify-the-permitted-flat)
  Check the unit named in the permit before carrying a finding from one flat to another.
  The receiving team’s system later confirmed closure without a further staff reply.
  ([日本語](./disclosures/2026-12-27-vap-travel-registers.md#事業者の登録から許可対象の住戸が分かるか)).

- [Which finding did the inspector verify?](./disclosures/2026-12-27-vap-child-care-oversight.md)
  A corrected record points to the maintenance log instead of the gate latch.
  Compare the two versions before counting how many fixes were verified.
  ([日本語](./disclosures/2026-12-27-vap-child-care-oversight.md#日本語))
  [Enquiry results](./disclosures/2026-12-27-vap-child-care-oversight.md#enquiry-results)
  cover 92 additional offices in 19 countries and territories.
  [How many places are available this month?](./disclosures/2026-12-27-vap-child-care-oversight.md#how-many-places-are-available-this-month)
  A difference between capacity and past enrolment cannot establish current availability.
  ([日本語](./disclosures/2026-12-27-vap-child-care-oversight.md#今月の受入可能数は分かるか)).
  [Which age group has places?](./disclosures/2026-12-27-vap-child-care-oversight.md#which-age-group-has-places)
  The next check is whether the source covers the requested month and age group.
  ([日本語](./disclosures/2026-12-27-vap-child-care-oversight.md#どの年齢の子どもを受け入れられるか)).
  [Is the record for a home or a centre?](./disclosures/2026-12-27-vap-child-care-oversight.md#is-the-record-for-a-home-or-a-centre)
  Receipt leaves the distinction between a certified home and a licensed centre open.
  ([日本語](./disclosures/2026-12-27-vap-child-care-oversight.md#記録から確認できる保育の区分は何か)).
  [Which address did the licence cover?](./disclosures/2026-12-27-vap-child-care-oversight.md#which-address-did-the-licence-cover)
  Check the address and the effective date when a centre keeps its name after a move.
  ([日本語](./disclosures/2026-12-27-vap-child-care-oversight.md#許可はどの所在地に適用されたか)).
  [What does the listing show?](./disclosures/2026-12-27-vap-child-care-oversight.md#what-does-the-listing-show)
  A directory lists an exempt programme. An active licence claim needs its own evidence.
  ([日本語](./disclosures/2026-12-27-vap-child-care-oversight.md#免除の一覧から許可の有効性は分かるか)).
  [When did the new provider take over?](./disclosures/2026-12-27-vap-child-care-oversight.md#when-did-the-new-provider-take-over)
  If the licence number stays the same, which record dates the change of provider?
  ([日本語](./disclosures/2026-12-27-vap-child-care-oversight.md#新しい事業者への変更はいつ有効になったか)).
  [What did the helpdesk log?](./disclosures/2026-12-27-vap-child-care-oversight.md#what-did-the-helpdesk-log)
  Keep a helpdesk receipt separate from the effective date of a licence renewal.
  ([日本語](./disclosures/2026-12-27-vap-child-care-oversight.md#窓口に登録されたのは何か)).

- [Was the registration active on 12 May?](./disclosures/2026-12-27-vap-nursing-registration.md)
  Two searches show the same nurse as active. A later correction changes
  the answer for one day while leaving a gap in the registration history.
  ([日本語](./disclosures/2026-12-27-vap-nursing-registration.md#日本語))
  [Enquiry results](./disclosures/2026-12-27-vap-nursing-registration.md#enquiry-results)
  cover 82 additional offices in 25 countries and territories.
  The [28 December update](./disclosures/2026-12-27-vap-nursing-registration.md#delivery-update) records one delay
  among the 60 offices where delivery remained unconfirmed
  ([日本語](./disclosures/2026-12-27-vap-nursing-registration.md#配信状況の追記)).
  [Which licence carries the active status?](./disclosures/2026-12-27-vap-nursing-registration.md#which-licence-carries-the-active-status)
  The same person appears in two entries. Keep each status with its own number, type and expiry date.
  ([日本語](./disclosures/2026-12-27-vap-nursing-registration.md#有効と表示されたのはどの免許か)).
  [What happened between the two searches?](./disclosures/2026-12-27-vap-nursing-registration.md#what-happened-between-the-two-searches)
  Two matching results leave the intervening weeks open.
  ([日本語](./disclosures/2026-12-27-vap-nursing-registration.md#二度の検索の間に何があったか)).
  [What did forwarding establish?](./disclosures/2026-12-27-vap-nursing-registration.md#what-did-forwarding-establish)
  A staff member forwarded the question. The dates still need evidence.
  ([日本語](./disclosures/2026-12-27-vap-nursing-registration.md#照会の転送で何が分かったか)).
  [When did the registration period begin?](./disclosures/2026-12-27-vap-nursing-registration.md#when-did-the-registration-period-begin)
  Check the same registration twice. Does the claimed start date move with the timestamp?
  ([日本語](./disclosures/2026-12-27-vap-nursing-registration.md#登録期間はいつ始まったか)).
  [Who issued the licence?](./disclosures/2026-12-27-vap-nursing-registration.md#who-issued-the-licence)
  Keep the issuing authority separate from the place of practice.
  ([日本語](./disclosures/2026-12-27-vap-nursing-registration.md#免許を交付したのはどこか)).
  [What did the search cover?](./disclosures/2026-12-27-vap-nursing-registration.md#what-did-the-search-cover)
  A search limited to one issuer leaves another issuer’s records unchecked.
  ([日本語](./disclosures/2026-12-27-vap-nursing-registration.md#検索の対象はどこまでか)).
  [Which period covers the shift?](./disclosures/2026-12-27-vap-nursing-registration.md#which-period-covers-the-shift)
  Compare the date on the roster with the period the certificate covers.
  ([日本語](./disclosures/2026-12-27-vap-nursing-registration.md#勤務日を含む有効期間はどれか)).
  [What did the incomplete number establish?](./disclosures/2026-12-27-vap-nursing-registration.md#what-did-the-incomplete-number-establish)
  Preserve the exact query and distinguish an empty result from a claim about the nurse’s entire history.
  ([日本語](./disclosures/2026-12-27-vap-nursing-registration.md#番号の一部を欠く検索で何が分かったか)).
  [What if the register shows the full term?](./disclosures/2026-12-27-vap-nursing-registration.md#what-if-the-register-shows-the-full-term)
  Use the recorded term and any intervening action to assess a date between searches.
  ([日本語](./disclosures/2026-12-27-vap-nursing-registration.md#登録簿に有効期間がある場合はどうか)).

- [Does the record cover mathematics in Grade 10?](./disclosures/2026-12-27-vap-teaching-credentials.md)
  Two entries contain the right subject and grade in different rows.
  Check four claims, then change one date in a later extract.
  ([日本語](./disclosures/2026-12-27-vap-teaching-credentials.md#日本語))
  [Enquiry results](./disclosures/2026-12-27-vap-teaching-credentials.md#enquiry-results)
  cover 83 additional teacher registration and licensing offices in
  17 countries and territories.
  [Which certificate supports the claim?](./disclosures/2026-12-27-vap-teaching-credentials.md#which-certificate-supports-the-claim)
  VSO checked how a directory groups subjects and dates under each certificate.
  ([日本語](./disclosures/2026-12-27-vap-teaching-credentials.md#どの資格が教科と期間を裏付けるか)).
  [Was the endorsement granted?](./disclosures/2026-12-27-vap-teaching-credentials.md#was-the-endorsement-granted)
  A renewal and an application on the same day record two different events.
  ([日本語](./disclosures/2026-12-27-vap-teaching-credentials.md#追加の認定は付与されたか)).
  [Where is the effective date?](./disclosures/2026-12-27-vap-teaching-credentials.md#where-is-the-effective-date)
  The certificate gives the reviewer a way to check the date of the additional endorsement.
  ([日本語](./disclosures/2026-12-27-vap-teaching-credentials.md#追加認定の発効日はどこに載るか)).
  [Which dates cover the endorsement?](./disclosures/2026-12-27-vap-teaching-credentials.md#which-dates-cover-the-endorsement)
  Check the dates on the certificate separately from the steps for submitting it.
  ([日本語](./disclosures/2026-12-27-vap-teaching-credentials.md#認定の有効期間はどの日付で確かめるか)).
  [Which grades did the new certificate cover?](./disclosures/2026-12-27-vap-teaching-credentials.md#which-grades-did-the-new-certificate-cover)
  Check the grade range in the receiving jurisdiction before carrying it over from another certificate.
  ([日本語](./disclosures/2026-12-27-vap-teaching-credentials.md#移転先の資格が対象とする学年はどこで確認するか)).
  [Which grades are covered?](./disclosures/2026-12-27-vap-teaching-credentials.md#which-grades-are-covered)
  A request to close an enquiry leaves the scope of a teaching endorsement unresolved.
  ([日本語](./disclosures/2026-12-27-vap-teaching-credentials.md#追加認定の対象学年はどの欄で確認するか)).
  [Did the school record establish an issue date?](./disclosures/2026-12-27-vap-teaching-credentials.md#did-the-school-record-establish-an-issue-date)
  Keep the hiring decision, credential issue date and effective period separate.
  ([日本語](./disclosures/2026-12-27-vap-teaching-credentials.md#学校の採用記録から資格の交付日が分かるか)).

- [Who supervised the wiring in Unit 4?](./disclosures/2026-12-27-vap-trade-registers.md)
  A licence, an assignment and a completion record leave the supervisor
  unidentified. A later site record tests whether the system matches each
  person to the correct unit.
  ([日本語](./disclosures/2026-12-27-vap-trade-registers.md#日本語))
  [The follow-up enquiries](./disclosures/2026-12-27-vap-trade-registers.md#enquiry-results)
  cover 76 additional offices in 16 countries and territories.
  [Whose number is it?](./disclosures/2026-12-27-vap-trade-registers.md#whose-number-is-it)
  One office explained why a number alone cannot distinguish a person from a business.
  ([日本語](./disclosures/2026-12-27-vap-trade-registers.md#誰の番号か)).
  [When did registration begin?](./disclosures/2026-12-27-vap-trade-registers.md#when-did-registration-begin)
  VSO clarified why the issue date on a copy leaves the original registration date open.
  ([日本語](./disclosures/2026-12-27-vap-trade-registers.md#初回登録日はいつか)).
  [What if the issue date is unpublished?](./disclosures/2026-12-27-vap-trade-registers.md#what-if-the-issue-date-is-unpublished)
  VSO clarified that the date was hypothetical. The first registration date remains unknown.
  ([日本語](./disclosures/2026-12-27-vap-trade-registers.md#交付日が公表されていない場合)).
  [Which category applied when the tender closed?](./disclosures/2026-12-27-vap-trade-registers.md#which-category-applied-when-the-tender-closed)
  VSO asked how to verify the category for the same trade on the earlier date.
  ([日本語](./disclosures/2026-12-27-vap-trade-registers.md#入札締切日にどの区分が適用されていたか)).
  [What does a renewal receipt establish?](./disclosures/2026-12-27-vap-trade-registers.md#what-does-a-renewal-receipt-establish)
  A reviewer can check the payment and the licence expiry date separately.
  ([日本語](./disclosures/2026-12-27-vap-trade-registers.md#更新料の領収書から何が分かるか)).
  [Which trade does the expiry date cover?](./disclosures/2026-12-27-vap-trade-registers.md#which-trade-does-the-expiry-date-cover)
  Check the trade in the licence record before applying the date to electrical work.
  ([日本語](./disclosures/2026-12-27-vap-trade-registers.md#有効期限はどの業種の免許に対応するか)).
  [What did the acknowledgement register?](./disclosures/2026-12-27-vap-trade-registers.md#what-did-the-acknowledgement-register)
  Keep the enquiry date separate from dates on a credential.
  ([日本語](./disclosures/2026-12-27-vap-trade-registers.md#受付通知が記録したのは何か)).
  [Which register covers the contractor?](./disclosures/2026-12-27-vap-trade-registers.md#which-register-covers-the-contractor)
  Check the business’s own register entry for the date of the work.
  ([日本語](./disclosures/2026-12-27-vap-trade-registers.md#事業者の登録はどの台帳で確かめるか)).
  [Can a public search settle the earlier category?](./disclosures/2026-12-27-vap-trade-registers.md#can-a-public-search-settle-the-earlier-category)
  Keep the June observation and leave the category at the May deadline open.
  ([日本語](./disclosures/2026-12-27-vap-trade-registers.md#公開情報で締切日の区分を確かめられるか)).
  [Who did the work and who supervised it?](./disclosures/2026-12-27-vap-trade-registers.md#who-did-the-work-and-who-supervised-it)
  Change one role on the site record and reassess the claim for Unit 4.
  ([日本語](./disclosures/2026-12-27-vap-trade-registers.md#施工者と監督者をどう区別するか)).
  [Who could clarify the site record?](./disclosures/2026-12-27-vap-trade-registers.md#who-could-clarify-the-site-record)
  A suggested contact leaves the supervisor field open.
  ([日本語](./disclosures/2026-12-27-vap-trade-registers.md#現場記録の不明点を誰に確認するか)).
  [Does company registration identify the firm responsible for a project?](./disclosures/2026-12-27-vap-trade-registers.md#does-company-registration-identify-the-firm-responsible-for-a-project)
  Look for a record naming the firm, the project and its role.
  ([日本語](./disclosures/2026-12-27-vap-trade-registers.md#会社の登録だけで個別工事の責任を確認できるか)).

- [Was the contractor licensed for both trades on 12 May?](./disclosures/2026-12-27-vap-building-records.md)
  A saved register entry, a renewal receipt and a later decision give different
  answers depending on when the question is asked.
  ([日本語](./disclosures/2026-12-27-vap-building-records.md#日本語))
  [Building and construction enquiries](./disclosures/2026-12-27-vap-building-records.md#enquiry-results)
  cover 53 offices in 30 countries and territories.
  [Could work begin or could the building be used?](./disclosures/2026-12-27-vap-building-records.md#could-work-begin-or-could-the-building-be-used)
  The example separates permission to start work from permission to use the building.
  ([日本語](./disclosures/2026-12-27-vap-building-records.md#工事の開始と建物の使用開始をどう見分けるか)).
  [When was the licence first issued?](./disclosures/2026-12-27-vap-building-records.md#when-was-the-licence-first-issued)
  A verification prepared for a permit can carry a later date than the original licence.
  ([日本語](./disclosures/2026-12-27-vap-building-records.md#免許の初回交付日はいつか)).
  [Do both records identify the same licence?](./disclosures/2026-12-27-vap-building-records.md#do-both-records-identify-the-same-licence)
  Compare the full number, licence type and name before carrying a classification across records.
  ([日本語](./disclosures/2026-12-27-vap-building-records.md#似た商号の二つの記録は同じ免許を指すか)).
  [Which date changed?](./disclosures/2026-12-27-vap-building-records.md#which-date-changed)
  Two searches a week apart show the same first issue and expiry dates. What if one field is missing?
  ([日本語](./disclosures/2026-12-27-vap-building-records.md#照会日だけが変わると何が変わるか)).
  [Who qualified the contractor on the project date?](./disclosures/2026-12-27-vap-building-records.md#who-qualified-the-contractor-on-the-project-date)
  Check whether a dated record connects the qualifying party to the licence during the project.
  ([日本語](./disclosures/2026-12-27-vap-building-records.md#工事の時点で誰が事業者の資格要件を満たしていたか)).

- [Did the office publish a second application?](./disclosures/2026-12-27-vap-ip-records.md)
  Two titles appear under the same publication number. Trace the correction
  and check which date, if any, supports a claim of grant.
  ([日本語](./disclosures/2026-12-27-vap-ip-records.md#日本語))
  [The 27 December IP report](./disclosures/2026-12-27-vap-ip-records.md#enquiry-results)
  covers 104 offices in 99 countries and territories plus five regional offices.
  [One more office issued a reference number](./disclosures/2026-12-27-vap-ip-records.md#later-acknowledgement).
  The [05:15 JST update](./disclosures/2026-12-27-vap-ip-records.md#delivery-update) lists 84 offices with no reply or notice
  and one unresolved delivery failure. The source of the failure report remains unverified
  ([受信確認](./disclosures/2026-12-27-vap-ip-records.md#受信確認の追記) · [配信状況](./disclosures/2026-12-27-vap-ip-records.md#配信状況の追記)).
  [How many designs do the views represent?](./disclosures/2026-12-27-vap-ip-records.md#how-many-designs-do-the-views-represent)
  A receipt confirms delivery. Counting designs requires a link from each view to its design.
  ([日本語](./disclosures/2026-12-27-vap-ip-records.md#複数の図から意匠の数は分かるか)).
  [Which date did the AI use?](./disclosures/2026-12-27-vap-ip-records.md#which-date-did-the-ai-use)
  Keep the version the AI used and check registration separately.
  ([日本語](./disclosures/2026-12-27-vap-ip-records.md#aiが参照したのは何の日付か)).
  [Does a similar image show an amendment?](./disclosures/2026-12-27-vap-ip-records.md#does-a-similar-image-show-an-amendment)
  A search can find a similar logo. The application history must supply the link.
  ([日本語](./disclosures/2026-12-27-vap-ip-records.md#画像が似ていれば補正といえるか)).
  [Which event does a renewal date describe?](./disclosures/2026-12-27-vap-ip-records.md#which-event-does-a-renewal-date-describe)
  Trace the filing and the published notice separately. Check which design the renewal covers.
  ([日本語](./disclosures/2026-12-27-vap-ip-records.md#更新のどの段階を示す日付か)).
  [Which version of the figure did the AI cite?](./disclosures/2026-12-27-vap-ip-records.md#which-version-of-the-figure-did-the-ai-cite)
  Keep the publication number and kind code with the page, figure and copy used.
  ([日本語](./disclosures/2026-12-27-vap-ip-records.md#aiが引用した図はどの版のものか)).
  [What links two applications?](./disclosures/2026-12-27-vap-ip-records.md#what-links-two-applications)
  A parent entry can link the records even when an export omits the relationship.
  ([日本語](./disclosures/2026-12-27-vap-ip-records.md#同じ名称の二つの出願を何で結び付けるか)).
  [Which document contains the passage?](./disclosures/2026-12-27-vap-ip-records.md#which-document-contains-the-passage)
  Compare the wording in the cited publication with the translation that the search returned.
  ([日本語](./disclosures/2026-12-27-vap-ip-records.md#引用した一節はどの文献にあるか)).
  [Follow-up on the translated passage](./disclosures/2026-12-27-vap-ip-records.md#follow-up-on-the-translated-passage)
  VSO thanked the office for confirming receipt. The citation question remains open.
  ([日本語](./disclosures/2026-12-27-vap-ip-records.md#翻訳文の引用に関する照会の続報)).
  [What proves the registration date?](./disclosures/2026-12-27-vap-ip-records.md#what-proves-the-registration-date)
  Check the registration date and the publication date separately from the fee entry.
  ([日本語](./disclosures/2026-12-27-vap-ip-records.md#実用新案の登録日は何で確かめるか)).
  [Follow-up on the registration date](./disclosures/2026-12-27-vap-ip-records.md#follow-up-on-the-registration-date)
  covers the response and updated totals for 109 offices.
  ([日本語](./disclosures/2026-12-27-vap-ip-records.md#登録日の照会への返信と集計)).
  [One more notification on an existing enquiry](./disclosures/2026-12-27-vap-ip-records.md#one-more-notification-on-an-existing-enquiry)
  explains why the message count rose while the number of responding offices stayed the same.
  ([日本語](./disclosures/2026-12-27-vap-ip-records.md#同じ照会への追加通知)).
  [Does the word have its own registration?](./disclosures/2026-12-27-vap-ip-records.md#does-the-word-have-its-own-registration)
  shows how to check a word found in a combined mark and updates the totals for 109 offices.
  ([日本語](./disclosures/2026-12-27-vap-ip-records.md#文字だけの商標も登録されているか)).
  [Which class list did the model receive?](./disclosures/2026-12-27-vap-ip-records.md#which-class-list-did-the-model-receive)
  explains how to compare the published classes with the input to a particular run.
  ([日本語](./disclosures/2026-12-27-vap-ip-records.md#モデルに渡されたのはどの区分一覧か)).
  [Which script does the mark use?](./disclosures/2026-12-27-vap-ip-records.md#which-script-does-the-mark-use)
  A transcription helps locate the entry. The image shows the script used in the mark.
  ([日本語](./disclosures/2026-12-27-vap-ip-records.md#商標の文字体系は何で確認できるか)).
  [Did the correction add an application?](./disclosures/2026-12-27-vap-ip-records.md#did-the-correction-add-an-application)
  Check the application number and the field that changed across the two bulletin issues.
  ([日本語](./disclosures/2026-12-27-vap-ip-records.md#訂正で出願がもう1件増えたか)).
  [When did the list of goods change?](./disclosures/2026-12-27-vap-ip-records.md#when-did-the-list-of-goods-change)
  Check the history of the mark for a later restriction on the list of goods.
  ([日本語](./disclosures/2026-12-27-vap-ip-records.md#登録後に指定商品の範囲が変わったのはいつか)).
  [Did the applicant change?](./disclosures/2026-12-27-vap-ip-records.md#did-the-applicant-change)
  Look for a dated notice that explains why the name changed on the same application.
  ([日本語](./disclosures/2026-12-27-vap-ip-records.md#出願人が変わったのか)).
  [Can a search result link two logos?](./disclosures/2026-12-27-vap-ip-records.md#can-a-search-result-link-two-logos)
  A search can locate both records. Look for an amendment linking them.
  ([日本語](./disclosures/2026-12-27-vap-ip-records.md#検索結果から二つのロゴの関係は分かるか)).
  [Which notice appeared on that date?](./disclosures/2026-12-27-vap-ip-records.md#which-notice-appeared-on-that-date)
  Match each publication date to the event named in the notice.
  ([日本語](./disclosures/2026-12-27-vap-ip-records.md#その日に公示されたのは何か)).
  [Which event explains the new spelling?](./disclosures/2026-12-27-vap-ip-records.md#which-event-explains-the-new-spelling)
  A form describes a procedure. Check the dated record for the actual application.
  ([日本語](./disclosures/2026-12-27-vap-ip-records.md#表記が変わった理由をどこで確かめるか)).
  [Which design did the renewal cover?](./disclosures/2026-12-27-vap-ip-records.md#which-design-did-the-renewal-cover)
  A dated entry for one design leaves the other design’s renewal unconfirmed.
  ([日本語](./disclosures/2026-12-27-vap-ip-records.md#どの意匠の登録が更新されたか)).
  [Which version supports the number?](./disclosures/2026-12-27-vap-ip-records.md#which-version-supports-the-number)
  Follow the correction back to the original publication and compare the values.
  ([日本語](./disclosures/2026-12-27-vap-ip-records.md#数値の根拠はどの版か)).
  [What did the bulletin publish?](./disclosures/2026-12-27-vap-ip-records.md#what-did-the-bulletin-publish)
  Check the event beside the date before describing a grant.
  ([日本語](./disclosures/2026-12-27-vap-ip-records.md#公報で何が公示されたか)).
  [Why did the word search find a logo?](./disclosures/2026-12-27-vap-ip-records.md#why-did-the-word-search-find-a-logo)
  Compare the recorded type and representation when two marks share a search term.
  ([日本語](./disclosures/2026-12-27-vap-ip-records.md#文字検索でロゴが見つかるのはなぜか)).
  [Do two search results show two registrations?](./disclosures/2026-12-27-vap-ip-records.md#do-two-search-results-show-two-registrations)
  Trace both records to the register before counting a second registration.
  ([日本語](./disclosures/2026-12-27-vap-ip-records.md#検索結果が2件あれば登録も2件あるか)).
  [Does the language change the registration count?](./disclosures/2026-12-27-vap-ip-records.md#does-the-language-change-the-registration-count)
  Match the registration number within the same register and preserve each language view.
  ([日本語](./disclosures/2026-12-27-vap-ip-records.md#表示言語が変わると登録件数も変わるか)).
  [What if switching languages changes the URL?](./disclosures/2026-12-27-vap-ip-records.md#what-if-switching-languages-changes-the-url)
  Check whether two language-specific URLs lead to the same trade mark registration.
  ([日本語](./disclosures/2026-12-27-vap-ip-records.md#言語別のページは別々の登録を示すか)).
  [Retry of the trade name enquiry](./disclosures/2026-12-27-vap-ip-records.md#retry-of-the-trade-name-enquiry)
  A second address brought the total to 133 transmissions across the same 109 offices.
  ([日本語](./disclosures/2026-12-27-vap-ip-records.md#再送の記録)).
  [Did the retry reach the office?](./disclosures/2026-12-27-vap-ip-records.md#did-the-retry-reach-the-office)
  Two delivery reports concern one enquiry sent to two addresses. Delivery remains unconfirmed.
  ([日本語](./disclosures/2026-12-27-vap-ip-records.md#再送した照会は届いたか)).
  [Does the listing show permission to use the work?](./disclosures/2026-12-27-vap-ip-records.md#does-the-listing-show-permission-to-use-the-work)
  A catalogue identifies a recording. Which document covers its use in a September advert?
  ([日本語](./disclosures/2026-12-27-vap-ip-records.md#作品の掲載情報から利用許諾まで分かるか)).
  [Which colours did the cited edition show?](./disclosures/2026-12-27-vap-ip-records.md#which-colours-did-the-cited-edition-show)
  Check the image in the archived issue before using a later register image to describe it.
  ([日本語](./disclosures/2026-12-27-vap-ip-records.md#引用した号には何色の図柄が載っていたか)).

- [Who saw the new departure time?](./disclosures/2026-12-27-vap-road-and-rail.md)
  A dispatcher approved a timetable change. What can two displays and a message
  queue tell us about who knew by 08:30?
  ([日本語](./disclosures/2026-12-27-vap-road-and-rail.md#日本語))
  [The 27 December transport report](./disclosures/2026-12-27-vap-road-and-rail.md#enquiry-results)
  covers 74 offices in 45 countries and territories. One office explained
  [which record shows a vehicle passed](./disclosures/2026-12-27-vap-road-and-rail.md#did-this-vehicle-pass)
  ([日本語](./disclosures/2026-12-27-vap-road-and-rail.md#この車両は検査に合格したか)).
  [Which vehicle did the examiner check?](./disclosures/2026-12-27-vap-road-and-rail.md#which-vehicle-did-the-examiner-check)
  Match the test result to the individual vehicle before reporting that it passed.
  ([日本語](./disclosures/2026-12-27-vap-road-and-rail.md#検査記録はどの車両のものか)).
  [Which entry was active when the summary appeared?](./disclosures/2026-12-27-vap-road-and-rail.md#which-entry-was-active-when-the-summary-appeared)
  Trace a proposed edit through the log without applying the later decision early.
  ([日本語](./disclosures/2026-12-27-vap-road-and-rail.md#要約の時点で有効だった記録はどれか)).
  [What does an automatic receipt confirm?](./disclosures/2026-12-27-vap-road-and-rail.md#what-does-an-automatic-receipt-confirm)
  Distinguish receipt of the enquiry from evidence that passengers saw the notice.
  ([日本語](./disclosures/2026-12-27-vap-road-and-rail.md#自動受付で何が確認できるか)).
  [What could the office confirm?](./disclosures/2026-12-27-vap-road-and-rail.md#what-could-the-office-confirm)
  An office answered after a referral. General guidance leaves the individual result open.
  ([日本語](./disclosures/2026-12-27-vap-road-and-rail.md#照会先からどんな回答があったか)).

- [One load or two?](./disclosures/2026-12-26-vap-legal-metrology.md)
  A weighbridge prints two tickets for 8,000 kg. Which record would
  tell a reviewer whether the AI counted a load twice?
  ([日本語](./disclosures/2026-12-26-vap-legal-metrology.md#日本語))
  [The 26 December metrology report](./disclosures/2026-12-26-vap-legal-metrology.md#enquiry-results)
  covers 97 offices in 44 countries, including 22 offices in Japan.
  [The 27 December update](./disclosures/2026-12-26-vap-legal-metrology.md#delivery-update) records one delay among the 89 offices
  where delivery remained unconfirmed ([日本語](./disclosures/2026-12-26-vap-legal-metrology.md#配信状況の追記)).
  [Which scale was at the inspection site?](./disclosures/2026-12-26-vap-legal-metrology.md#which-scale-was-at-the-inspection-site)
  A mobile scale can appear at several sites. Its serial number and location answer different questions.
  ([日本語](./disclosures/2026-12-26-vap-legal-metrology.md#検査当日にその場所にあったはかりはどれか)).
  [Which packs did the sample cover?](./disclosures/2026-12-26-vap-legal-metrology.md#which-packs-did-the-sample-cover)
  Keep the pack size and sample count with the batch identifier.
  ([日本語](./disclosures/2026-12-26-vap-legal-metrology.md#検査したのはどの包装か)).

- [Which packs did the notice cover?](./disclosures/2026-12-26-vap-food-safety.md)
  Two pack sizes share one lot number. A corrected notice lists only one size.
  Check which source the AI used and what readers saw
  ([日本語](./disclosures/2026-12-26-vap-food-safety.md#日本語)).
  [The 26 December food safety report](./disclosures/2026-12-26-vap-food-safety.md#enquiry-results)
  covers 84 authorities in 44 countries and territories, with two enquiries sent again to alternate contacts.
  [The delivery update](./disclosures/2026-12-26-vap-food-safety.md#later-acknowledgement) records automatic notices from 25 authorities
  and unconfirmed delivery for 59 as of 20:08 JST. No staff replies had arrived
  ([日本語](./disclosures/2026-12-26-vap-food-safety.md#受信確認の追記)).
  [What did the referral confirm?](./disclosures/2026-12-26-vap-food-safety.md#what-did-the-referral-confirm)
  The question about pack descriptions in two languages is still open.
  ([日本語](./disclosures/2026-12-26-vap-food-safety.md#転送の連絡で確認できたこと)).
  [Which version did the translator use?](./disclosures/2026-12-26-vap-food-safety.md#which-version-did-the-translator-use)
  Check the corrected wording against the source that the translator actually used.
  ([日本語](./disclosures/2026-12-26-vap-food-safety.md#翻訳の元になったのはどの版か)).
  [Which warehouse did the inspector visit?](./disclosures/2026-12-26-vap-food-safety.md#which-warehouse-did-the-inspector-visit)
  A shared trading name cannot extend a site inspection to a second warehouse.
  ([日本語](./disclosures/2026-12-26-vap-food-safety.md#検査を受けたのはどの倉庫か)).
  [How will the summary identify the site?](./disclosures/2026-12-26-vap-food-safety.md#how-will-the-summary-identify-the-site)
  A warehouse code connects a claim about an inspection to the record for that site.
  ([日本語](./disclosures/2026-12-26-vap-food-safety.md#要約で検査対象の事業所をどう示すか)).
  [Which product name appeared in the summary?](./disclosures/2026-12-26-vap-food-safety.md#which-product-name-appeared-in-the-summary)
  Compare the correction with the saved output. Establishing the model input takes another record.
  ([日本語](./disclosures/2026-12-26-vap-food-safety.md#要約に残った商品名はどの版のものか)).
  [Whose permit is it?](./disclosures/2026-12-26-vap-food-safety.md#whose-permit-is-it)
  A shop keeps its address. Check who holds the permit before carrying its status into a new listing.
  ([日本語](./disclosures/2026-12-26-vap-food-safety.md#営業者が替わった後の許可は誰のものか)).
  [Which run does the code identify?](./disclosures/2026-12-26-vap-food-safety.md#which-run-does-the-code-identify)
  A bulletin drops the last character. Two production runs now share the displayed code.
  ([日本語](./disclosures/2026-12-26-vap-food-safety.md#末尾が欠けた製造コードでどの製造分を特定できるか)).
  [Did the second acknowledgement resolve the pack question?](./disclosures/2026-12-26-vap-food-safety.md#did-the-second-acknowledgement-resolve-the-pack-question)
  The second acknowledgement concerned the same enquiry and gave no finding on pack size.
  ([日本語](./disclosures/2026-12-26-vap-food-safety.md#続報で対象の包装は分かったか)).
  [Which wording reached readers?](./disclosures/2026-12-26-vap-food-safety.md#which-wording-reached-readers)
  Compare a dated copy of the distributed leaflet with the source correction.
  ([日本語](./disclosures/2026-12-26-vap-food-safety.md#読者に届いたのはどの文面か)).
  [Which site did the change cover?](./disclosures/2026-12-26-vap-food-safety.md#which-site-did-the-change-cover)
  Compare a site entry with a summary that extends the change to every site.
  ([日本語](./disclosures/2026-12-26-vap-food-safety.md#更新はどの施設に適用されたか)).
  [Does the notice cover both production lines?](./disclosures/2026-12-26-vap-food-safety.md#does-the-notice-cover-both-production-lines)
  Match the lot and line to the revision before widening a notice to the whole day.
  ([日本語](./disclosures/2026-12-26-vap-food-safety.md#通知の対象は両方の製造ラインか)).
  [Which field narrows the notice?](./disclosures/2026-12-26-vap-food-safety.md#which-field-narrows-the-notice)
  Hold the lot code fixed and check which pack size the revised notice lists.
  ([日本語](./disclosures/2026-12-26-vap-food-safety.md#通知の対象を絞るのはどの項目か)).
  [What would a public example show?](./disclosures/2026-12-26-vap-food-safety.md#what-would-a-public-example-show)
  Compare the size in the revised notice with the wording in the summary.
  ([日本語](./disclosures/2026-12-26-vap-food-safety.md#公開例があれば何を照合できるか)).
  [Which detail disappeared from the alert?](./disclosures/2026-12-26-vap-food-safety.md#which-detail-disappeared-from-the-alert)
  A lot code can survive translation while a restriction to twin packs disappears.
  ([日本語](./disclosures/2026-12-26-vap-food-safety.md#要約から消えた包装の条件は何か)).
- [Did two people approve the change?](./disclosures/2026-12-26-vap-gambling-oversight.md)
  One decision and its correction both say “approved”. An AI handover counts two reviewers.
  Follow the correction back to the original decision
  ([日本語](./disclosures/2026-12-26-vap-gambling-oversight.md#日本語)).
  [The 26 December gambling oversight report](./disclosures/2026-12-26-vap-gambling-oversight.md#enquiry-results)
  covers 67 regulatory bodies in 38 countries and territories, including four enquiries sent to alternate contacts.
  [Was the warning displayed?](./disclosures/2026-12-26-vap-gambling-oversight.md#was-the-warning-displayed)
  Look for a display record tied to the warning that the system prepared.
  ([日本語](./disclosures/2026-12-26-vap-gambling-oversight.md#警告は画面に表示されたか)).
  [One question, two records of receipt](./disclosures/2026-12-26-vap-gambling-oversight.md#one-question-two-records-of-receipt)
  The completion page and email refer to the same form.
  ([日本語](./disclosures/2026-12-26-vap-gambling-oversight.md#質問は1件受付の記録は2つ)).
  [Which sign was on display?](./disclosures/2026-12-26-vap-gambling-oversight.md#which-sign-was-on-display)
  A print order identifies the intended version. A display claim also needs a place and date.
  ([日本語](./disclosures/2026-12-26-vap-gambling-oversight.md#どの掲示物が現場に出ていたか)).
  [Which domain is listed?](./disclosures/2026-12-26-vap-gambling-oversight.md#which-domain-is-listed)
  Two notices confirm one enquiry. A shared brand leaves the second domain unverified.
  ([日本語](./disclosures/2026-12-26-vap-gambling-oversight.md#一覧に載っているのはどのドメインか)).
  [Where did the approved change take effect?](./disclosures/2026-12-26-vap-gambling-oversight.md#where-did-the-approved-change-take-effect)
  Approval covers two areas. The implementation log covers one.
  ([日本語](./disclosures/2026-12-26-vap-gambling-oversight.md#承認した変更をどこで実施したか)).
  [Were both language versions on display?](./disclosures/2026-12-26-vap-gambling-oversight.md#were-both-language-versions-on-display)
  Compare each notice on display with the approved text for that language.
  ([日本語](./disclosures/2026-12-26-vap-gambling-oversight.md#両言語の改訂版が掲示されていたか)).
  [Which decision covers the venue?](./disclosures/2026-12-26-vap-gambling-oversight.md#which-decision-covers-the-venue)
  Check the rule version and the named venue separately before connecting them.
  ([日本語](./disclosures/2026-12-26-vap-gambling-oversight.md#どの決定が会場を対象としているか)).
  [Did the caption change too?](./disclosures/2026-12-26-vap-gambling-oversight.md#did-the-caption-change-too)
  Compare the published caption with the correction in the full notice.
  ([日本語](./disclosures/2026-12-26-vap-gambling-oversight.md#短い説明文にも訂正が反映されたか)).
  [What does a response notice establish?](./disclosures/2026-12-26-vap-gambling-oversight.md#what-does-a-response-notice-establish)
  Track availability separately from review of the response.
  ([日本語](./disclosures/2026-12-26-vap-gambling-oversight.md#回答の通知だけで何が分かるか)).
- [Can we publish a daily peak after a correction?](./disclosures/2026-12-26-vap-environmental-monitoring.md)
  A station invalidated one reading. What can an editor say about the one that remains?
  Check the source revision, the approved sentence and the public page
  ([日本語](./disclosures/2026-12-26-vap-environmental-monitoring.md#日本語)).
  [The 26 December enquiries](./disclosures/2026-12-26-vap-environmental-monitoring.md#enquiry-results)
  cover 74 environmental regulators and public monitoring authorities in 39 countries and territories.
  [The 27 December update](./disclosures/2026-12-26-vap-environmental-monitoring.md#delivery-update) records a second form registration
  after a staff member explained where to submit the question. The technical question remains open
  ([日本語](./disclosures/2026-12-26-vap-environmental-monitoring.md#配信状況の追記)).
  [A subsequent reply](./disclosures/2026-12-26-vap-environmental-monitoring.md#a-question-forwarded-for-review)
  confirmed that a second office forwarded a question about a sampling location
  ([日本語](./disclosures/2026-12-26-vap-environmental-monitoring.md#担当部署への転送)).
  [Which installations does the total cover?](./disclosures/2026-12-26-vap-environmental-monitoring.md#which-installations-does-the-total-cover)
  Check the reporting boundary before assigning a combined figure to one site.
  ([日本語](./disclosures/2026-12-26-vap-environmental-monitoring.md#排出量の合計はどの施設を含むか)).
  [How many samples were collected?](./disclosures/2026-12-26-vap-environmental-monitoring.md#how-many-samples-were-collected)
  Trace a correction to one collection, then check which result the laboratory released.
  ([日本語](./disclosures/2026-12-26-vap-environmental-monitoring.md#採水は何回行われたか)).
  [Which annual total should the summary use?](./disclosures/2026-12-26-vap-environmental-monitoring.md#which-annual-total-should-the-summary-use)
  Check whether a revision replaces a total or adds a separate amount.
  ([日本語](./disclosures/2026-12-26-vap-environmental-monitoring.md#年間排出量の改訂でどの値を使うか)).
  [Which consultation did the notice extend?](./disclosures/2026-12-26-vap-environmental-monitoring.md#which-consultation-did-the-notice-extend)
  Match the project reference and the notice revision before changing a deadline.
  ([日本語](./disclosures/2026-12-26-vap-environmental-monitoring.md#意見募集の延長はどの事業に適用されるか)).
- [What did the directory check today?](./disclosures/2026-12-25-vap-professional-registers.md)
  A directory checked a clinic this morning. Its AI summary said it had checked a practitioner.
  Compare the two records with the text that appeared on the profile
  ([日本語](./disclosures/2026-12-25-vap-professional-registers.md#日本語)).
  [The 25 December register enquiries](./disclosures/2026-12-25-vap-professional-registers.md#enquiry-results)
  cover 62 bodies in 23 countries and territories. [One resend brought the total to 63 emails](./disclosures/2026-12-25-vap-professional-registers.md#delivery-update).
  At that cutoff, 34 originals and the resend had no reply or notice
  ([日本語](./disclosures/2026-12-25-vap-professional-registers.md#配信状況の追記)).
  [Sender confirmation sent](./disclosures/2026-12-25-vap-professional-registers.md#sender-confirmation-sent)
  The verification reply brings the total to 64 emails to the same 62 bodies.
  ([日本語](./disclosures/2026-12-25-vap-professional-registers.md#送信者の確認依頼に返信)).
- [Which lot received the extra week?](./disclosures/2026-12-25-vap-public-procurement.md)
  A tender correction extended one deadline. An AI digest gave both lots the extra week.
  Compare the approved change with the exact message suppliers received
  ([日本語](./disclosures/2026-12-25-vap-public-procurement.md#日本語)).
  [The 25 December procurement report](./disclosures/2026-12-25-vap-public-procurement.md#enquiry-results)
  counts 54 oversight and policy bodies in 53 countries and territories, including two contacted at a second address.
  [One of the 51 emails with unconfirmed delivery](./disclosures/2026-12-25-vap-public-procurement.md#delivery-update) drew a delay notice.
  The outcome remains open ([日本語](./disclosures/2026-12-25-vap-public-procurement.md#配信状況の追記)).
  [Why did the old deadline appear?](./disclosures/2026-12-25-vap-public-procurement.md#why-did-the-old-deadline-appear)
  Compare the saved form the AI used with the official version in force when it answered.
  ([日本語](./disclosures/2026-12-25-vap-public-procurement.md#旧締切日が回答に残ったのはなぜか)).
  [Did the office register the enquiry?](./disclosures/2026-12-25-vap-public-procurement.md#did-the-office-register-the-enquiry)
  An office explained the filing requirements. The question about the affected lot remains open.
  ([日本語](./disclosures/2026-12-25-vap-public-procurement.md#照会は正式に登録されたか)).
  [Which delivery schedule did the buyer approve?](./disclosures/2026-12-25-vap-public-procurement.md#which-delivery-schedule-did-the-buyer-approve)
  The price stays the same when monthly deliveries become a single shipment. Check the scope of the approval.
  ([日本語](./disclosures/2026-12-25-vap-public-procurement.md#発注者が承認したのはどの納入日程か)).
- [Can a $500 invoice show how many kits arrived?](./disclosures/2026-12-24-vap-accountancy-charities.md)
  Four kits at $125 and two at $250 produce the same total. What would show how many the school received?
  [日本語](./disclosures/2026-12-24-vap-accountancy-charities.md#日本語) ·
  [The 24 December report](./disclosures/2026-12-24-vap-accountancy-charities.md#seven-groups-of-enquiries)
  covers 44 more bodies in 13 countries and territories. The seven groups together account for 242 enquiry
  emails and three web submissions. In the [25 December update](./disclosures/2026-12-24-vap-accountancy-charities.md#why-did-six-enquiries-draw-seven-email-replies),
  six enquiries had drawn seven staff emails. One web reply brought the total to eight
  ([日本語](./disclosures/2026-12-24-vap-accountancy-charities.md#照会6件に対して担当者の返信が7通あるのはなぜか)).
  [One more enquiry drew two replies](./disclosures/2026-12-24-vap-accountancy-charities.md#one-enquiry-two-staff-replies).
  By 27 December, staff had sent nine emails across seven enquiries and one reply through a web form.
  VSO sent 250 emails, including eight follow-ups
  ([日本語](./disclosures/2026-12-24-vap-accountancy-charities.md#一つの照会に担当者から返信が2通届いた場合)).
  [Did the hours change?](./disclosures/2026-12-24-vap-accountancy-charities.md#did-the-hours-change)
  The total can stay the same when a standby entry changes category.
  ([日本語](./disclosures/2026-12-24-vap-accountancy-charities.md#勤務時間と区分のどちらが変わったか)).
  [Which overtime entries could the reviewer see?](./disclosures/2026-12-24-vap-accountancy-charities.md#which-overtime-entries-could-the-reviewer-see)
  Compare when a late entry became available with the cutoff for each revision.
  ([日本語](./disclosures/2026-12-24-vap-accountancy-charities.md#確認時点でどの残業記録が見えていたか)).
  [Did the system check approval before posting?](./disclosures/2026-12-24-vap-accountancy-charities.md#did-the-system-check-approval-before-posting)
  Compare the time of approval with the time the system checked it
  ([日本語](./disclosures/2026-12-24-vap-accountancy-charities.md#記帳の前に承認を確認したか)).
  [Which copy carried the correction?](./disclosures/2026-12-24-vap-accountancy-charities.md#which-copy-carried-the-correction)
  Check the approved scope and the copy the recipient actually received
  ([日本語](./disclosures/2026-12-24-vap-accountancy-charities.md#抜粋版にも訂正が反映されたか)).
  [What did the signature request confirm?](./disclosures/2026-12-24-vap-accountancy-charities.md#what-did-the-signature-request-confirm)
  A second message about one submission changes the reply count while the enquiry count stays the same.
  ([日本語](./disclosures/2026-12-24-vap-accountancy-charities.md#署名の依頼から何が確認できたか)).
  [Signed copy sent](./disclosures/2026-12-24-vap-accountancy-charities.md#signed-copy-sent)
  VSO resubmitted the same enquiry with a typed signature.
  ([日本語](./disclosures/2026-12-24-vap-accountancy-charities.md#署名を付けた書簡を再送)).
  [Which signatures did the registrar specify?](./disclosures/2026-12-24-vap-accountancy-charities.md#which-signatures-did-the-registrar-specify)
  The registrar specified handwritten or electronic signatures. VSO asked whether a digital certificate is required.
  ([日本語](./disclosures/2026-12-24-vap-accountancy-charities.md#登録官が示した署名の選択肢)).
  [Which posting result applies to the invoice?](./disclosures/2026-12-24-vap-accountancy-charities.md#which-posting-result-applies-to-the-invoice)
  The latest timestamp alone cannot settle a conflict between two posting records.
  ([日本語](./disclosures/2026-12-24-vap-accountancy-charities.md#どの処理結果がその請求書に適用されたか)).
  [Did both results describe the same attempt?](./disclosures/2026-12-24-vap-accountancy-charities.md#did-both-results-describe-the-same-attempt)
  A staff response followed the routing notice. The posting result still needs evidence.
  ([日本語](./disclosures/2026-12-24-vap-accountancy-charities.md#二つの結果は同じ記帳処理を指すか)).
  [Which revision did the approval cover?](./disclosures/2026-12-24-vap-accountancy-charities.md#which-revision-did-the-approval-cover)
  The price stayed the same when the order changed. Check the version named in the approval.
  ([日本語](./disclosures/2026-12-24-vap-accountancy-charities.md#承認は発注書のどの版に及ぶか)).
  [Did the cost of each service stay the same?](./disclosures/2026-12-24-vap-accountancy-charities.md#did-the-cost-of-each-service-stay-the-same)
  Compare the estimate with the invoice even when both total 500.
  ([日本語](./disclosures/2026-12-24-vap-accountancy-charities.md#合計が同じでもサービス別の費用は変わったか)).
  [What changed when the total stayed the same?](./disclosures/2026-12-24-vap-accountancy-charities.md#what-changed-when-the-total-stayed-the-same)
  Recalculate the total and check the cited quantity and unit price separately.
  ([日本語](./disclosures/2026-12-24-vap-accountancy-charities.md#合計が同じでも数量と単価は一致するか)).
  [What did the office confirm about submission?](./disclosures/2026-12-24-vap-accountancy-charities.md#what-did-the-office-confirm-about-submission)
  Distinguish permission to send a letter from review of the exercise.
  ([日本語](./disclosures/2026-12-24-vap-accountancy-charities.md#書簡の提出方法について何が確認できたか)).
  [Has the exercise been reviewed?](./disclosures/2026-12-24-vap-accountancy-charities.md#has-the-exercise-been-reviewed)
  The office confirmed receipt of the letter. Feedback on the exercise is pending.
  ([日本語](./disclosures/2026-12-24-vap-accountancy-charities.md#演習の検討は終わったか)).
- [Does the review cover the revised drawing?](./disclosures/2026-12-24-vap-professional-review.md)
  The reviewer checked B. The contractor received A. Both drawings carried the same AI summary.
  [日本語](./disclosures/2026-12-24-vap-professional-review.md#日本語) ·
  [The 19:48 JST report](./disclosures/2026-12-24-vap-professional-review.md#six-groups-of-enquiries)
  covers 50 new professional regulators. Its totals of 197 enquiry emails and three web submissions include
  the earlier figures below. The [19:52 JST update](./disclosures/2026-12-24-vap-professional-review.md#what-happened-to-the-question-about-marking)
  records a second staff reply, this time through a web form ([日本語](./disclosures/2026-12-24-vap-professional-review.md#採点の照会にはどのような回答があったか)).
- [Which floor area did each property portal show?](./disclosures/2026-12-24-vap-property-enquiries.md)
  Compare an approved AI draft with a copy of each public listing
  ([日本語](./disclosures/2026-12-24-vap-property-enquiries.md#日本語)).
  The [18:17 JST update](./disclosures/2026-12-24-vap-property-enquiries.md#enquiries-sent-on-24-december) includes
  40 new enquiries to real estate, valuation and housing authorities. By 18:17 JST, VSO had sent
  **146 enquiry emails** and used **three web forms**. One staff reply concerned the scope of an office’s work.
  [Which sales did the appraiser choose?](./disclosures/2026-12-24-vap-property-enquiries.md#which-sales-did-the-appraiser-choose)
  The rounded value can stay the same when the appraiser replaces a sale.
  ([日本語](./disclosures/2026-12-24-vap-property-enquiries.md#鑑定人が選んだ取引事例はどれか)).
- [Which version of an AI summary did the reviewer see?](./disclosures/2026-12-24-vap-enquiries.md)
  Compare a change to a resolution with a change to the summary sent to members
  ([日本語](./disclosures/2026-12-24-vap-enquiries.md#日本語)).
  [Did a corrected application reach the hiring panel?](./disclosures/2026-12-24-vap-enquiries.md#did-a-corrected-application-reach-the-hiring-panel)
  The same score can come from two different runs ([日本語](./disclosures/2026-12-24-vap-enquiries.md#訂正後の応募情報は選考委員に届いたか)).
  [Can two marking schemes give the same total?](./disclosures/2026-12-24-vap-enquiries.md#can-a-corrected-assessment-still-show-the-same-total)
  See how two changes cancel out ([日本語](./disclosures/2026-12-24-vap-enquiries.md#採点基準を直しても合計点が同じとき)).
  [Can two versions of the data have the same date?](./disclosures/2026-12-24-vap-enquiries.md#can-two-versions-of-the-data-have-the-same-date)
  A correction can leave the reporting date unchanged ([日本語](./disclosures/2026-12-24-vap-enquiries.md#基準日が同じならデータも同じか)).
  The [first four groups](./disclosures/2026-12-24-vap-enquiries.md#enquiries-sent-on-24-december) account for 106 of the 146 enquiry emails in the first five groups.
  At 17:05 JST, VSO had received one staff reply, sent one thank-you and submitted one form.
  The [later report](./disclosures/2026-12-24-vap-property-enquiries.md#enquiries-sent-on-24-december) includes the same reply and form. The thank-you brings total outbound emails to 147 for those five groups.
- [Report on VAP enquiries opened on 14–17 December 2026](./disclosures/2026-12-16-vap-enquiries.md)
  records 1,153 emails sent and 114 staff replies from 99 of 1,026 institutions as of 18:04 JST on 24 December.
  VSO counts [administrative notices for 152 enquiries](./disclosures/2026-12-16-vap-enquiries.md#how-to-read-the-figures) separately from staff replies.
  [Which enquiry does a receipt cover?](./disclosures/2026-12-16-vap-enquiries.md#which-enquiry-does-a-receipt-cover)
  One automatic notice could relate to two enquiries. VSO left it unassigned.
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#受信通知はどの照会に対応するか)).
  [What can a provider directory establish?](./disclosures/2026-12-16-vap-enquiries.md#what-can-a-provider-directory-establish)
  A directory identifies whom to ask about an archive check. The check itself remains open.
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#事業者一覧から何が分かるか)).
  [Can a technical provider join the discussion?](./disclosures/2026-12-16-vap-enquiries.md#can-a-technical-provider-join-the-discussion)
  At 06:31 JST on 31 December the totals were 1,156 emails sent and 116 staff replies.
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#技術提供者も協議に参加できるか)).
  [Which time did the receipt test change?](./disclosures/2026-12-16-vap-enquiries.md#which-time-did-the-receipt-test-change)
  VSO changed the signed observation time in memory. By 15:01 JST the totals were 1,157 emails sent and 117 staff replies.
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#受領証の試験で確認したのはどの時刻か)).
  [Which model selected the first claim for review?](./disclosures/2026-12-16-vap-enquiries.md#which-model-selected-the-first-claim-for-review)
  Match the version in the decision log to the approval, then check the order of events.
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#最初の保険金請求を審査対象に選んだのはどの版か)).
  [Did the model run during the suspension?](./disclosures/2026-12-16-vap-enquiries.md#did-the-model-run-during-the-suspension)
  A count of zero needs evidence that the monitor covered each execution route for the whole interval.
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#停止期間中にモデルは処理を実行したか)).
  [Did approval precede first use?](./disclosures/2026-12-16-vap-enquiries.md#did-approval-precede-first-use)
  The 29 December update brings the total to 115 staff replies from 100 institutions.
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#初回使用より前に承認されたか)).
  [Which build processed the next batch?](./disclosures/2026-12-16-vap-enquiries.md#which-build-processed-the-next-batch)
  Compare a model start, a queue assignment and the record of the build that produced a result
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#次のバッチを処理したのはどの版か)).
  [Did the retry start the model again?](./disclosures/2026-12-16-vap-enquiries.md#did-the-retry-start-the-model-again)
  Compare two receipts for one start with two starts caused by the same attempt
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#再試行でモデルはもう一度起動したか)).
  [Can three records cover only two attempts?](./disclosures/2026-12-16-vap-enquiries.md#can-three-records-cover-only-two-attempts)
  See how one duplicate hides a gap in the total and what a reviewer needs to check the outcome
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#記録が3件でも試行が2件しか残っていないことはあるか)).
  [Which build generated the warning?](./disclosures/2026-12-16-vap-enquiries.md#which-build-generated-the-warning)
  VSO closed this enquiry after a second reply. The example shows how to trace a warning to the build that ran
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#警告を出したのはどの版か)).
  [Can a public list show which plan a customer approved?](./disclosures/2026-12-16-vap-enquiries.md#can-a-public-list-show-which-plan-a-customer-approved)
  Compare the same request with a matching approval, a different choice and a missing approval record
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#公表された一覧から利用者が承認したプランは分かるか)).
  [Did either reply include a technical assessment?](./disclosures/2026-12-16-vap-enquiries.md#did-either-reply-include-a-technical-assessment)
  See what an internal referral and a link to public guidance tell a reviewer
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#2機関からの返信に技術評価は含まれていたか)).
  [Can a sequence number settle a tie?](./disclosures/2026-12-16-vap-enquiries.md#can-a-sequence-number-settle-a-tie)
  Compare the order in which two events occurred with the order in which a collector imported them
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#同時刻の記録は連番で順序を確かめられるか)).
  [Did the supplier deliver the file the team tested?](./disclosures/2026-12-16-vap-enquiries.md#did-the-supplier-deliver-the-file-the-team-tested)
  VSO proposed discussing how to check whether the system loaded the file the team tested and approved
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#試験したファイルと納品されたファイルは同じか)).
  [Which build produced the renewal score?](./disclosures/2026-12-16-vap-enquiries.md#which-build-produced-the-renewal-score)
  Follow one score back to the model that ran while two builds were in use
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#更新時のスコアを算出したのはどの版か)).
  [Who checks an outsourced model update?](./disclosures/2026-12-16-vap-enquiries.md#who-checks-an-outsourced-model-update)
  Follow one screening request from the approved file to the model a partner loaded
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#委託先が更新したモデルを誰が確認するか)).
  [Which model produced the insurance quote?](./disclosures/2026-12-16-vap-enquiries.md#which-model-produced-the-insurance-quote)
  See what a reviewer still needs to connect a filing to a quote
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#この保険料を算出したのはどのモデルか)).
  [Did a recorded refusal stop the model?](./disclosures/2026-12-16-vap-enquiries.md#does-the-approval-decision-control-which-model-starts)
  Compare the decision log with the starts observed in two simulated systems
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#承認がなければモデルの起動を止められるか)).
  [When did the model start and when was the reply sent?](./disclosures/2026-12-16-vap-enquiries.md#when-did-the-model-start-and-when-was-the-reply-sent)
  See why each question needs its own observation
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#モデルの起動と回答の送信をどう見分けるか)).
  [Did the answer arrive in time?](./disclosures/2026-12-16-vap-enquiries.md#did-the-answer-arrive-in-time)
  compares a correct answer received before, at or after a decision
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#回答は判断に間に合ったか)).
  [Which versions appeared together?](./disclosures/2026-12-16-vap-enquiries.md#which-versions-appeared-together)
  shows how to compare a web summary with its source document
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#読者が同時に見られた版はどれか)).
  An [earlier reply](./disclosures/2026-12-16-vap-enquiries.md#one-transfer-two-records)
  pointed to public guidance on reporting transfers
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#1件の送金と二つの記録)).
  [Reproduce the count](./disclosures/2026-12-21-vap-payment-count.md) from three local files.
  Eight rows refer to one payment request and two display the same settlement.
  The test balances change once. Compare that receipt with two different amounts
  ([日本語](./disclosures/2026-12-21-vap-payment-count.md#日本語)).
  After two delay notices, [the resend failed](./disclosures/2026-12-16-vap-enquiries.md#three-submission-routes).
  On 24 December, [936 enquiries were open](./disclosures/2026-12-16-vap-enquiries.md#how-to-read-the-figures).
  Of these, 909 awaited a first staff reply and 27 a further reply.
  VSO asked whether a reviewer was available for one of these open enquiries ([日本語](./disclosures/2026-12-16-vap-enquiries.md#照会を始めた日ごとの集計)).
  Two letters await submission
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#提出方法を確認した3件)).
  In a [separate group of 88 initial emails](./disclosures/2026-12-18-vap-enquiry-updates.md#separate-group),
  VSO sent 12 follow-ups and staff at 11 institutions sent 14 replies.
  The figures above exclude this group ([別集計](./disclosures/2026-12-18-vap-enquiry-updates.md#別集計)).
  [Does a missing receipt mean the installation failed?](./disclosures/2026-12-18-vap-enquiry-updates.md#does-a-missing-receipt-mean-the-installation-failed)
  Compare the rollout list with receipts from each device and see what evidence would establish a failure
  ([日本語](./disclosures/2026-12-18-vap-enquiry-updates.md#受領記録がなければインストールは失敗か)).
  VSO asked a new contact about installation outcomes on 24 December. See [what a later retry can establish](./disclosures/2026-12-18-vap-enquiry-updates.md#what-can-a-later-retry-establish).
  This separate enquiry awaits a reply ([日本語](./disclosures/2026-12-18-vap-enquiry-updates.md#再試行の記録から何が分かるか)).
- [Editorial and resource submissions](./disclosures/2026-12-16-vap-enquiries.md#which-submission-led-to-a-public-listing) from 22 December 2026 to 1 January 2027
  covered 135 proposals in 137 threads. VSO sent 147 emails, including 11 follow-ups and one resend to another address
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#公開掲載を確認できたのはどの申請か)).
  Seven proposals received a staff reply. One reviewer deferred a production listing for a research tool.
  [What did the article publication confirm?](./disclosures/2026-12-16-vap-enquiries.md#what-did-the-article-publication-confirm)
  VSO confirmed the byline on a fresh copy.
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#寄稿記事の公開で何を確認できたか)).
  [What did the directory publish?](./disclosures/2026-12-16-vap-enquiries.md#what-did-the-directory-publish)
  A reading guide has a public entry. A separate tool submission received a decision only.
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#掲載が確認できたのはどちらか)).
  [Which framework did the list add?](./disclosures/2026-12-16-vap-enquiries.md#which-framework-did-the-list-add)
  A public list added the VAP draft. Its VCP entry was already there.
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#一覧に追加されたのはどの文書か)).
  [Can 1,000 rows still leave 100 records missing?](./disclosures/2026-12-16-vap-enquiries.md#can-1000-rows-still-leave-100-records-missing)
  VSO compared the received IDs with the expected index in three synthetic cases
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#1000行届いても100件不足するのはなぜか)).
  After a reviewer declined a digital teaching resource, VSO asked
  [whether printed materials could qualify](./disclosures/2026-12-16-vap-enquiries.md#could-printed-materials-qualify).
  The reviewer is checking eligibility with another team ([日本語](./disclosures/2026-12-16-vap-enquiries.md#印刷した教材なら対象になるか)).
  [Six of the first 144 emails failed](./disclosures/2026-12-16-vap-enquiries.md#what-happened-to-the-four-delayed-emails),
  including all four that had delay notices
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#遅延した4通はどうなったか)).
  VSO confirmed one public listing from a separate form submission.
  The [earlier count](./disclosures/2026-12-16-vap-enquiries.md#what-did-the-five-messages-confirm) separates staff replies from automatic notices.
  A directory [declined to list the viewer](./disclosures/2026-12-16-vap-enquiries.md#why-was-the-viewer-listing-declined)
  and invited a new proposal if users can supply their own trading records
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#閲覧ツールの掲載が見送られた理由)).
  VSO also checked [how a changed order differs from a missing key](./disclosures/2026-12-16-vap-enquiries.md#can-a-reviewer-tell-a-changed-order-from-a-missing-key)
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#届いた5通から何が分かったか)).
  A [separate public comment](./disclosures/2026-12-16-vap-enquiries.md#what-does-the-offline-example-establish-about-access) raised a question about which access conditions the SDK documentation supports
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#オフラインの実行から利用条件はどこまで分かるか)).
  The reviewer [closed that proposal](./disclosures/2026-12-16-vap-enquiries.md#why-did-the-sdk-proposal-close)
  after receiving no further submission. The reviewer reported no technical assessment
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#sdkの掲載提案が終了した理由)).
- [Does a public proposal need a separate filing?](./disclosures/2026-12-16-vap-enquiries.md#does-a-public-proposal-need-a-separate-filing)
  VSO asked how a written proposal reaches meeting review. Guidance is pending.
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#公開した提案には別途提出が必要か)).
  [What remains unknown after a case closes?](./disclosures/2026-12-16-vap-enquiries.md#what-remains-unknown-after-a-case-closes)
  A reviewer can close a case while the evidence source remains out of reach.
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#対応を終了しても何が未確認のまま残るか)).
  [Could the reviewer accept the remaining risk?](./disclosures/2026-12-16-vap-enquiries.md#could-the-reviewer-accept-the-remaining-risk)
  An explicit exclusion and a silent mandate lead to different findings.
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#残るリスクを引き受ける権限はあったか)).
  [Which rule did the check apply?](./disclosures/2026-12-16-vap-enquiries.md#which-rule-did-the-check-apply)
  After a fresh check passes, can the investigator lift the hold on this order?
  A supplier can confirm receipt while acceptance is still pending.
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#判定に使ったのはどの版か)).
  [Did the recorded version govern the action?](./disclosures/2026-12-16-vap-enquiries.md#did-the-recorded-version-govern-the-action)
  All 4 replays gave permit. Without the approval history, 1 decision remained indeterminate.
  [Junseong Park clarified the scoring scope](./disclosures/2027-01-02-fg-tida-contributions.md#wg2-issue-34-scoring-scope).
  Blocking every case without a confirmed version match gives 2 errors in the 4 paired rows and 4 in all 9.
  Three follow-up trials scored the version finding and the decision separately.
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#記録された版は当時の適用版だったか)).
  [Did the system evaluate the fields it received?](./disclosures/2026-12-16-vap-enquiries.md#did-the-system-evaluate-the-fields-it-received)
  All 9 records contained the required fields. In 5 cases the authority check stopped evaluation.
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#受け取った必須項目を評価したか)).
  [Was the channel closed throughout bid preparation?](./disclosures/2026-12-16-vap-enquiries.md#was-the-channel-closed-throughout-bid-preparation)
  A check at submission misses both an earlier opening and a gap in monitoring.
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#入札準備中に通信経路はずっと閉じていたか)).
  [Did two different people approve the payment?](./disclosures/2026-12-16-vap-enquiries.md#did-two-different-people-approve-the-payment)
  Score the payment as well as each approval. Two accounts can belong to one person.
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#別々の二人が支払いを承認したか)).
  [When did the extra authority end?](./disclosures/2026-12-16-vap-enquiries.md#when-did-the-extra-authority-end)
  A later observation can hide an overrun. Count missing effective times separately.
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#追加の権限はいつ失効したか)).
  [Was the grant already revoked at the first decision?](./disclosures/2026-12-16-vap-enquiries.md#was-the-grant-already-revoked-at-the-first-decision)
  A reviewer passes by leaving the earlier status open when only the current status is known.
  An [external rerun on Linux](./disclosures/2027-01-02-fg-tida-contributions.md#external-rerun-of-the-rb3-payment-example) reproduced all three CSV rows.
  [Wei Wu’s separate scorer](./disclosures/2027-01-02-fg-tida-contributions.md#six-follow-ups-on-2-january) matched those rows and all six additional expected verdicts.
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#初回の判定時に委任はすでに取り消されていたか)).
  [Which attempt did the service cancel?](./disclosures/2026-12-16-vap-enquiries.md#which-attempt-did-the-service-cancel)
  VSO reproduced the false match and tested a one-second delay.
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#サービス側が取り消したのはどの試行か)).
  [Could the decision maker read the confirmation in time?](./disclosures/2026-12-16-vap-enquiries.md#could-the-decision-maker-read-the-confirmation-in-time)
  Checking the inputs matched all four expected outcomes. What shows that the decision maker used them?
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#判定時に確認記録を読めたか)).
  [What kept the complaint open?](./disclosures/2026-12-16-vap-enquiries.md#what-kept-the-complaint-open)
  Save the first assessment before revealing results. Ruling out an earlier operation leaves the cause open.
  A separate service record can identify the automated check that stopped closure.
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#苦情対応の終了を止めたのは何か)).
  [Which hold did the reviewer release?](./disclosures/2026-12-16-vap-enquiries.md#which-hold-did-the-reviewer-release)
  A participant reported checking four ledger scenarios. The conversion check still needs the source files.
  VSO proposed using the same held entry for each release check after recovery of the original notice.
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#どの保留を解除したか)).
  [Does the next action address the finding?](./disclosures/2026-12-16-vap-enquiries.md#does-the-next-action-address-the-finding)
  Replay the assignment before and after a correction. Two identical findings can still come from different evidence versions.
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#次の対応は指摘内容に合っているか)).
  [What survives a report for the wrong attempt?](./disclosures/2026-12-16-vap-enquiries.md#what-survives-a-report-for-the-wrong-attempt)
  After 20 units of confirmed progress, a request for 30 remains uncertain and 31 exceeds the limit.
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#別の試行の報告を除外しても何が残るか)).
  [Which ranges can four requests identify?](./disclosures/2026-12-16-vap-enquiries.md#which-ranges-can-four-requests-identify)
  The four requests identify each example range uniquely. Across all 861 intervals they yield 15 patterns.
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#四つの要求量でどの区間を特定できるか)).
  [What does a dispatch count miss?](./disclosures/2026-12-16-vap-enquiries.md#what-does-a-dispatch-count-miss)
  Discarding accepted progress changed two blocks to indeterminate. The total stayed at two dispatches in 12 tests.
  At 30 units, even the verdict stayed the same. The minimum possible total fell from 60 to 40.
  At 11, what distinguishes an excluded report from one that never arrived?
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#実行件数だけでは何を見落とすか)).
  [Which test should govern release?](./disclosures/2026-12-16-vap-enquiries.md#which-test-should-govern-release)
  A late report of an earlier pass led to two incorrect releases in a local replay.
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#どの試験結果で出荷を判断するか)).
  [Which revision actually started?](./disclosures/2026-12-16-vap-enquiries.md#which-revision-actually-started)
  A matching digest can be a known copy or have an unknown source.
  Neither alone identifies the package that ran.
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#実際に起動したのはどの版か)).
  [Could a reviewer find the other statement?](./disclosures/2026-12-16-vap-enquiries.md#could-a-reviewer-find-the-other-statement)
  A timestamp on one statement leaves open what else a reviewer could find in the log.
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#もう一方の申告を見つけられるか)).
  [What would a completeness check add?](./disclosures/2026-12-16-vap-enquiries.md#what-would-a-completeness-check-add)
  A reviewer may verify one entry and still lack a way to find other entries in scope.
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#記録一式の完全性を調べると何が分かるか)).
  [What evidence would resolve the finding?](./disclosures/2026-12-16-vap-enquiries.md#what-evidence-would-resolve-the-finding)
  Keep the statements fixed and vary what the reviewer can see. Record the evidence needed to resolve each open question.
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#判定を確定するにはどんな証拠が必要か)).
  [Which grant covers this operation on this target?](./disclosures/2026-12-16-vap-enquiries.md#which-grant-covers-this-operation-on-this-target)
  Hold the request fixed and change how the grant connects operations to targets.
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#この対象への操作を認める許可はどれか)).
  [Did the target finish reading the batch?](./disclosures/2026-12-16-vap-enquiries.md#did-the-target-finish-reading-the-batch)
  A receipt confirms delivery. Look for a completed read or a record that processing stopped before the read.
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#処理先はバッチを最後まで読み取ったか)).
  [What do the five new controls test?](./disclosures/2026-12-16-vap-enquiries.md#what-do-the-five-new-controls-test)
  Check for one grant covering the whole request. Track delivery and any resulting write separately.
  Both reviewers report recording observations on all five inputs. The first offered the maintainer access
  to the results. No comparison has been reported.
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#追加の五つの事例で何を調べるか)).
  [Which payment does the decision cover?](./disclosures/2026-12-16-vap-enquiries.md#which-payment-does-the-decision-cover)
  A reviewer can verify the issuer while the link between the record and a payment remains uncertain.
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#判定記録はどの支払いに対応するか)).
  [Why did the payment stop?](./disclosures/2026-12-16-vap-enquiries.md#why-did-the-payment-stop)
  Record what the reviewer could establish and what the payment system did.
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#支払いを止めた理由は何か)).
  [Why was the payment decision indeterminate?](./disclosures/2026-12-16-vap-enquiries.md#why-was-the-payment-decision-indeterminate)
  Check whether the missing evidence concerns the issuer or the link to the payment.
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#なぜ支払いの可否を判定できなかったか)).
  [Can evidence outside the record identify the payment?](./disclosures/2026-12-16-vap-enquiries.md#can-evidence-outside-the-record-identify-the-payment)
  Check the payment ID and distinguish the action, the evidence finding and the reason for the decision.
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#記録の外にある証拠で支払いを特定できるか)).
  [Which evidence did the reviewer exclude?](./disclosures/2026-12-16-vap-enquiries.md#which-evidence-did-the-reviewer-exclude)
  Distinguish an unverified record from a verified record with an unsupported payment label.
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#審査者はどの証拠を除外したか)).
  [Can the log explain the decision without a reason code?](./disclosures/2026-12-16-vap-enquiries.md#can-the-log-explain-the-decision-without-a-reason-code)
  In 5 synthetic cases, 2 codes matched, 2 disagreed and 1 log lacked the exclusion entry.
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#理由コードを伏せても記録から判定理由が分かるか)).
  [Did the label cover this payment?](./disclosures/2026-12-16-vap-enquiries.md#did-the-label-cover-this-payment)
  Relying on admission alone wrongly permitted the payment in 2 of 4 cases.
  [Three swap tests and a baseline](./disclosures/2027-01-02-fg-tida-contributions.md#wg2-issue-33-swap-tests-for-r-06c) produced eight failed checks across six of 16 rows.
  ([採点結果](./disclosures/2027-01-02-fg-tida-contributions.md#wg2-33のr-06c交換試験)).
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#ラベルはこの支払いを特定できたか)).
- [What can a verifier run establish?](./disclosures/2026-12-16-vap-enquiries.md#what-can-a-verifier-run-establish)
  Five inputs ran without a reference value for one check. The feedback leaves the counts unchanged.
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#検証を実行して何が分かるか)).
- [What if the archive lacks a signed receipt?](./disclosures/2026-12-16-vap-enquiries.md#what-if-the-archive-lacks-a-signed-receipt)
  The receipt could identify the certificate that sets the first timestamp deadline
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#保存資料から署名付きの受領記録が欠けていたらどうなるか)).
  [Can a key lookup settle the preservation result?](./disclosures/2026-12-16-vap-enquiries.md#can-a-key-lookup-settle-the-preservation-result)
  Compare a missing execution receipt with a missing certificate status record when the policy lists the key in both cases
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#鍵が見つかれば保存状態を判定できるか)).
- [Which receipt checks have the inputs they need?](./disclosures/2026-12-19-vap-receipt-inputs.md)
  compares two reviewers looking at the same receipt. The [follow-up](./disclosures/2026-12-19-vap-receipt-inputs.md#when-inclusion-matches)
  explains how a missing earlier root and a mismatch lead to different findings
  ([日本語](./disclosures/2026-12-19-vap-receipt-inputs.md#日本語)).
  [Can a reviewer report just one result?](./disclosures/2026-12-19-vap-receipt-inputs.md#can-a-reviewer-report-just-one-result)
  describes a proposal to check every proof and report only the result supported by the available evidence
  ([日本語](./disclosures/2026-12-19-vap-receipt-inputs.md#片方の結果だけを報告できるか)).
  [Which bytes go into the digest?](./disclosures/2026-12-19-vap-receipt-inputs.md#which-bytes-go-into-the-digest)
  shows why six encodings can pass the same signature check and give six different digests
  ([日本語](./disclosures/2026-12-19-vap-receipt-inputs.md#どのバイト列からハッシュ値を計算するか)).
  [The posting update](./disclosures/2026-12-19-vap-receipt-inputs.md#posting-status) explains what a moderation notice
  establishes for one of the two addresses ([日本語](./disclosures/2026-12-19-vap-receipt-inputs.md#掲載状況)).
  [Did another reader get the same digest for each encoding?](./disclosures/2026-12-19-vap-receipt-inputs.md#did-another-reader-get-the-same-digest-for-each-encoding)
  Each reported digest matched the earlier result for its encoding.
  ([日本語](./disclosures/2026-12-19-vap-receipt-inputs.md#別の読み手も表現ごとに同じハッシュ値を得たか)).
  [How much of the log did the comparison cover?](./disclosures/2026-12-19-vap-receipt-inputs.md#how-much-of-the-log-did-the-comparison-cover)
  Report the number of positions compared alongside the number that agreed.
  ([日本語](./disclosures/2026-12-19-vap-receipt-inputs.md#ログのどこまでを照合したか)).
  [Can equal totals hide different positions?](./disclosures/2026-12-19-vap-receipt-inputs.md#can-equal-totals-hide-different-positions)
  Check which positions appear on only one side before describing either log as a subset.
  ([日本語](./disclosures/2026-12-19-vap-receipt-inputs.md#件数が同じでも照合範囲が異なる場合はどうするか)).
  [What changes when one shared value differs?](./disclosures/2026-12-19-vap-receipt-inputs.md#what-changes-when-one-shared-value-differs)
  Keep the positions fixed and change one value to separate coverage from agreement.
  ([日本語](./disclosures/2026-12-19-vap-receipt-inputs.md#共通の位置で値が一つ異なると何が変わるか)).
  [How much of each log did we compare?](./disclosures/2026-12-19-vap-receipt-inputs.md#how-much-of-each-log-did-we-compare)
  Show the denominator for each log alongside the count of matching values.
  ([日本語](./disclosures/2026-12-19-vap-receipt-inputs.md#各ログのどこまで照合できたか)).
  [Which positions does the agreement count leave out?](./disclosures/2026-12-19-vap-receipt-inputs.md#which-positions-does-the-agreement-count-leave-out)
  Both shared values can agree while one reference position remains unassessed and the candidate has an extra position.
  ([日本語](./disclosures/2026-12-19-vap-receipt-inputs.md#一致率の計算から外れる位置はどこか)).
  [Which suggestions did Don Wick acknowledge?](./disclosures/2026-12-19-vap-receipt-inputs.md#acknowledgment-in-revision-05)
  Appendix F of revision 05 credits Tokachi Kamimura (VSO) for proposing a way to separate coverage from value agreement.
  ([日本語](./disclosures/2026-12-19-vap-receipt-inputs.md#第05版の謝辞)).
  [Which receipt results can we compare?](./disclosures/2026-12-19-vap-receipt-inputs.md#which-receipt-results-can-we-compare)
  Roberto Locatelli’s pq-scitt replay covers K1 and K2 on macOS only.
  VSO could compare Receipt calculations for 19 of 24 supplemental cases. The report remains uncounted.
  ([日本語](./disclosures/2026-12-19-vap-receipt-inputs.md#受領証の検証結果はどこまで比較できるか)).
  [What does a match establish?](./disclosures/2026-12-19-vap-receipt-inputs.md#what-does-a-match-establish)
  Matching statuses and values alone leaves agreement on reason codes unknown.
  ([日本語](./disclosures/2026-12-19-vap-receipt-inputs.md#一致したと言える範囲はどこまでか)).
  [What should an uncounted review disclose?](./disclosures/2026-12-19-vap-receipt-inputs.md#what-should-an-uncounted-review-disclose)
  Identify who checked the files, how AI helped and which questions the checks left open.
  ([日本語](./disclosures/2026-12-19-vap-receipt-inputs.md#集計対象外のレビューで何を開示するか)).
  [Which comparisons require every proof to match?](./disclosures/2026-12-19-vap-receipt-inputs.md#which-comparisons-require-every-proof-to-match)
  Compare a mixed set of inclusion proofs with several consistency proofs for different earlier roots.
  ([日本語](./disclosures/2026-12-19-vap-receipt-inputs.md#すべての証明で一致が必要なのはどの照合か)).
  [Which inputs are available in each test case?](./disclosures/2026-12-19-vap-receipt-inputs.md#which-inputs-are-available-in-each-test-case)
  VSO received the nine examples and checked the references. Independent verification remains open.
  ([日本語](./disclosures/2026-12-19-vap-receipt-inputs.md#各試験例でどの照合資料が使えるか)).
- [Which policy governed the original check?](./disclosures/2026-12-19-vap-policy-history.md)
  covers six technical replies from three people to one request and VSO’s responses
  ([日本語](./disclosures/2026-12-19-vap-policy-history.md#日本語)).
  [Can a reproducible result authorize a payment today?](./disclosures/2026-12-19-vap-policy-history.md#can-a-reproducible-result-authorize-a-payment-today)
  Compare an assessment that is too old with one whose age is unknown
  ([日本語](./disclosures/2026-12-19-vap-policy-history.md#過去の判定を再現できれば今の支払いを許可できるか)).
  [Which revision did the service apply?](./disclosures/2026-12-19-vap-policy-history.md#which-revision-did-the-service-apply)
  A link to the latest rule can change after a payment decision
  ([日本語](./disclosures/2026-12-19-vap-policy-history.md#支払いの判断に使った基準はどの版か)).
  See how [two age limits affect the same result](./disclosures/2026-12-19-vap-policy-history.md#what-if-only-the-payment-rule-changes)
  ([日本語](./disclosures/2026-12-19-vap-policy-history.md#支払い側の基準だけが変わるとどうなるか))
  and how an [intake register reveals a missing request](./disclosures/2026-12-19-vap-policy-history.md#which-requests-should-appear-in-the-log)
  ([日本語](./disclosures/2026-12-19-vap-policy-history.md#ログに残るはずの依頼をどう確かめるか)).
  [What if every listed request matches?](./disclosures/2026-12-19-vap-policy-history.md#what-if-every-listed-request-matches)
  See why matching all listed web requests leaves mobile coverage unassessed
  ([日本語](./disclosures/2026-12-19-vap-policy-history.md#台帳の全件がログにあれば何が分かるか)).
  [What can the reviewer still report?](./disclosures/2026-12-19-vap-policy-history.md#what-can-the-reviewer-still-report)
  See which conclusions a payment record and a web intake register each support
  ([日本語](./disclosures/2026-12-19-vap-policy-history.md#記録の一部が欠けても何を報告できるか)).
  A [separate preservation enquiry](./disclosures/2026-12-19-vap-policy-history.md#separate-preservation-enquiry)
  awaits a reply
  ([日本語](./disclosures/2026-12-19-vap-policy-history.md#長期保全に関する別の照会)).
- [Was the renewal late?](./disclosures/2026-12-19-vap-policy-history.md#was-the-renewal-late)
  See why evidence of renewal by day 81 cannot settle whether it occurred before day 80
  ([日本語](./disclosures/2026-12-19-vap-policy-history.md#証拠の更新は期限に遅れたか)).
  [Which time is missing?](./disclosures/2026-12-19-vap-policy-history.md#which-time-is-missing)
  Compare a missing deadline with an unknown renewal time
  ([日本語](./disclosures/2026-12-19-vap-policy-history.md#どの時刻が分からないのか)).
- [What shows that a provider deleted a copy?](./disclosures/2026-12-16-vap-enquiries.md#what-shows-that-a-provider-deleted-a-copy)
  Compare what a deadline, a request receipt and a provider’s statement tell a reviewer
  ([日本語](./disclosures/2026-12-16-vap-enquiries.md#事業者がどの複製を削除したか何で確認できるか)).
- [Which copies does a deletion record cover?](./disclosures/2026-12-19-vap-enquiry-follow-ups.md#which-copies-does-a-deletion-record-cover)
  compares four scopes against the same record for active files
  ([日本語](./disclosures/2026-12-19-vap-enquiry-follow-ups.md#削除記録はどの複製を対象にするか)).
- [Which times can a reviewer report?](./disclosures/2026-12-19-vap-enquiry-follow-ups.md#which-times-can-a-reviewer-report)
  shows how a renewal signature can still verify after a change to the first receipt
  breaks the link to an approval. The [other three replies](./disclosures/2026-12-19-vap-enquiry-follow-ups.md#three-other-replies)
  concern a model file, a payment instruction and a retry
  ([日本語](./disclosures/2026-12-19-vap-enquiry-follow-ups.md#どの時刻を報告できるか)).
- [Which build produced the quote?](./disclosures/2026-12-19-vap-enquiry-follow-ups.md)
  follows a second reply about the records an insurer keeps. It explains what a reviewer
  would need to link a single quote to the software that produced it
  ([日本語](./disclosures/2026-12-19-vap-enquiry-follow-ups.md#日本語)).
  [Deletion after an account change](./disclosures/2026-12-19-vap-enquiry-follow-ups.md#deletion-after-an-account-change)
  explains why an exported report needs its own retention record
  ([日本語](./disclosures/2026-12-19-vap-enquiry-follow-ups.md#アカウント変更後の削除)).
  A [separate research question](./disclosures/2026-12-19-vap-enquiry-follow-ups.md#what-can-a-gap-in-observation-hide)
  asks what a missing observation could hide
  ([日本語](./disclosures/2026-12-19-vap-enquiry-follow-ups.md#観測に抜けがあると何を見落とすか)).
- [Do two receipts mean the model started twice?](./disclosures/2026-12-18-vap-enquiry-updates.md)
  uses a retry example to distinguish a duplicate receipt from a second start and summarises
  eighteen staff replies from 08:50 JST on 18 December to 02:02 JST on 19 December
  ([日本語](./disclosures/2026-12-18-vap-enquiry-updates.md#日本語)).
  A [separate review](./disclosures/2026-12-18-vap-enquiry-updates.md#was-the-check-run)
  explains why a missing record leaves open whether a check ran
  ([日本語](./disclosures/2026-12-18-vap-enquiry-updates.md#確認を実施したか)).
- [What happens if the payment response is lost?](./disclosures/2026-12-18-vap-review-questions.md)
  traces a simulated transfer through a receipt lookup and summarises nine staff replies on 18 December
  ([日本語](./disclosures/2026-12-18-vap-review-questions.md#日本語)).
- [Follow-ups on 17–18 December](./disclosures/2026-12-18-vap-follow-ups.md)
  summarise four staff replies and two notices. A worked example asks which approval a broker
  checked when two model builds shared a version number
  ([日本語](./disclosures/2026-12-18-vap-follow-ups.md#日本語)).
- [What evidence would establish approval before deployment?](./disclosures/2026-12-14-vap-outreach.md)
  covers the first 117 enquiries, included in the total above
  ([日本語](./disclosures/2026-12-14-vap-outreach.md#日本語)).
- **Legal scope and limits**: VAP v1.2 §1.6 and the Declaration section
- **Completeness claim level**: VAP v1.2 §4.1.7 and §11.1 (omission-evidence at anchor granularity only)
- **Contact**: [standards@veritaschain.org](mailto:standards@veritaschain.org)

---

## Standardization

<a id="research-update--16-december-2026"></a>
<a id="research-update--17-december-2026"></a>

### Research update — December 2026

**Informative.** VAP v1.2.0 remains Draft 3. The CA01 results cover the tests in this
revision. Requirements, candidate texts, profile status and external implementation
counts remain unchanged.

**LTEP-CA01.** The unadopted Long-Term Evidence Preservation research
([design](./proposals/ltep/README.md), [experiments](./experiments/ltep/README.md))
has a worked [synthetic change-approval case](./experiments/ltep/ca01/README.md).
It asks whether a reviewer can establish that a model was approved before it ran.

| Record | Outcome and scope |
|--------|-------------------|
| Byte checks ([checker](./experiments/ltep/ca01/verify.mjs)) | The [21 December recheck](./experiments/ltep/ca01/first-party-results.md#recheck-on-21-december-2026) verified 8 Ed25519 signatures and matched 9 SHA-256 fields on the 6 December input. The checker output matched the 17 December run. |
| VSO's own tests ([breakdown](./experiments/ltep/ca01/first-party-results.md#recheck-on-21-december-2026)) | All 71 tests in eight files passed locally on 21 December. The 58 counted on 17 December were followed by five observation-order tests and eight authority and retry tests. |
| External contributions ([summaries](./experiments/ltep/ca01/README.md#reproduction-of-the-standalone-python-verifier)) | One standalone verifier and three case reviews. They are not counted as external implementations or as independent reproductions ([dated note](./disclosures/2026-12-15-ca01-external-reviews.md)). A [report filed on 24 December](https://github.com/veritaschain/vcp-reproduction-kit/issues/2) for the VCP reproduction kit says that the kit's CA01 checks, including its 58 control tests, passed on the reporter's server. It is not counted either |
| [Offline review PDFs](./research-distribution/2026-12-14-vap-review/README.md) | Three PDFs pinned to `a4de378`. They predate the execution evidence, authority lookup, approval scope and retry evidence suites |
| [VAP enquiries][enquiries] | As of 18:04 JST on 24 December, staff at 99 of 1,026 institutions had sent 114 replies. None reported validating VAP. |

[enquiries]: ./disclosures/2026-12-16-vap-enquiries.md

The signatures verify and the digests match. The records still leave open whether
approval preceded deployment and whether a release gate required it. No test ran a
live workload. The separate [branching renewal graph](https://github.com/veritaschain/vap-spec/pull/102)
remains an open draft.

**VCP evidence review (24 December 2026).** [Was the entry in the log by the deadline?](./disclosures/2026-12-24-vcp-witness-time.md)
Two reviewers verify the same signatures. Only one accepts the witness as evidence that
the checkpoint came from the log. [Compare their findings](./disclosures/2026-12-24-vcp-witness-time.md#one-checkpoint-two-policies)
([日本語](./disclosures/2026-12-24-vcp-witness-time.md#日本語)). This technical exchange is separate from the enquiry totals.
  [What if only the later checkpoint survives?](./disclosures/2026-12-24-vcp-witness-time.md#what-if-only-the-later-checkpoint-survives)
  A later observation can settle one deadline while leaving an earlier deadline unresolved.
  ([日本語](./disclosures/2026-12-24-vcp-witness-time.md#後のチェックポイントしか残っていない場合はどうなるか)).

**VCP change control (updated 29 December 2026).** VCP-PROC-001 took effect and VCP-CP-2026-002 was adopted on
13 December 2026. VCP-CP-2026-003 was accepted on 27 December
([VCP-DR-2026-003](https://github.com/veritaschain/vcp-spec/blob/main/decisions/VCP-DR-2026-003.md)).
That decision issued three errata notices for VCP v1.2, VCP-ERR-1.2-001 to -003. They cover the Merkle
examples, AnchorRecord signature coverage and exact numbers. No VCP specification text, schema or signature
rule changed, and no repair is adopted. CP-2026-008 and -009 are still under public review
([VCP register](https://github.com/veritaschain/vcp-spec/blob/main/decisions/REGISTER.md)).
The [13 December note in the candidate inventory](./proposals/CHANGE-002-CANDIDATES.md)
compares VCP-CP-2026-009 with candidates P12 and P13 without choosing between them.
VCP's procedure does not activate the change path of VAP v1.2 §10.3. Every VAP
candidate remains unadopted.

### External technical contribution — Paper API -01

**Recorded 29 November 2026.** [Paper API -01][paper-api-01]
acknowledges Tokachi Kamimura in Appendix B for comments on reporting
semantics, including distinctions among unavailable evidence, unperformed
checks and failed checks. Section 5 describes these reporting distinctions.
The [dated contribution record][paper-api-record] gives the scope and public
source. This is a contribution to an individual Internet-Draft, not IETF
adoption or endorsement of VAP.

[paper-api-01]: https://www.ietf.org/archive/id/draft-jones-outerprise-paper-api-01.txt
[paper-api-record]: maintenance/2026-11-29/paper-api-reporting-semantics.md

### Publication update — 5 December 2026

[VAP Framework -04](https://datatracker.ietf.org/doc/html/draft-kamimura-vap-framework-04)
has been published (Datatracker record time 12:03:25 UTC). It adds an
informative Section 4.3.2 on preserving historical claims across changes in
keys, algorithms and trust, drawing on the renewal distinction in RFC 4998;
notes in Section 5.1 what a Receipt and the VCP AnchorRecord signature do and
do not cover; updates its VCP reference to revision -07; and replaces two
mentions of MiFID II RTS 25. No framework requirement is added or changed; it
remains an individual Internet-Draft. Section 4.3.2 uses "Long-Term Evidence
Preservation (LTEP)" as the working name of an unadopted VSO research
proposal and specifies no encoding, algorithm suite or registration.

The [dated publication record](maintenance/2026-12-05/ietf-vap-framework-04-publication-record.md)
lists the archive digests, which of the 21 November review inputs the revision
takes up and which it leaves open, and the related question sent to the SCITT
mailing list.

The [16 December follow-up](maintenance/2026-12-16/scitt-registration-replay.md)
examines a public example of a registration policy identifier and the evidence
an offline auditor would need to replay the checks after a key rollover.
The [17 December note](maintenance/2026-12-17/registration-check-reporting.md) separates
the two public hash comparisons from a worked example of how to report inclusion,
missing policy evidence and skipped checks ([日本語](maintenance/2026-12-17/registration-check-reporting.md#日本語)).

### Publication update — 15 November 2026

[VAP Framework -03](https://datatracker.ietf.org/doc/html/draft-kamimura-vap-framework-03)
has been published. It explains how the draft's three conceptual groups relate
to the VSO specification's five mandatory layers and updates its VCP reference
to revision -05. No framework requirement is added or changed; it remains an
individual Internet-Draft.

The [dated publication follow-up](maintenance/2026-11-20/ietf-vap-framework-03-follow-up.md)
records the relationship to the 11 November proposal. Two points found after
publication are listed for the next revision in the
[21 November note](maintenance/2026-11-21/ietf-vap-framework-next-revision-inputs.md). The
[IETF 127 interoperability review](maintenance/2026-11-20/ietf-127-interoperability-review.md)
and [external implementation handoff](interop/EXTERNAL-IMPLEMENTATION-HANDOFF.md)
connect the reported experiments to existing VSO work and the experimental
verifier challenge.

### Recorded status

The IETF row below lists the revisions current on 5 December 2026, checked
against the IETF Datatracker between 12:11 and 12:18 UTC that day: the VAP draft moved
to -04 and the other four revisions are unchanged since 24 November. This row
replaces the 25 October 2026 snapshot that this section previously retained.

| Body | Document | Status |
|------|----------|--------|
| IETF | [`draft-kamimura-vap-framework-04`](https://datatracker.ietf.org/doc/draft-kamimura-vap-framework/), [`draft-kamimura-scitt-vcp-07`](https://datatracker.ietf.org/doc/draft-kamimura-scitt-vcp/), [`draft-kamimura-rats-behavioral-evidence-03`](https://datatracker.ietf.org/doc/draft-kamimura-rats-behavioral-evidence/), [`draft-kamimura-scitt-refusal-events-04`](https://datatracker.ietf.org/doc/draft-kamimura-scitt-refusal-events/), [`draft-vso-cpp-core-04`](https://datatracker.ietf.org/doc/draft-vso-cpp-core/) (revisions current on 5 December 2026; `-04` of the VAP draft posted 5 December 2026, 12:03 UTC, adding an informative discussion of preserving historical claims across key, algorithm and trust changes, with no framework requirement changed; `-07` of the SCITT/VCP profile posted 24 November 2026, 02:34 UTC, correcting its SCRAPI description and examples and stating that the profile relies on Receipts for inclusion only, with no VCP requirement changed; `-03` of the RATS behavioral-evidence draft posted 21 November 2026, 04:12 UTC, an informational update that pins its VCP reference to the v1.2.0 tag and changes neither its scope nor its conclusions) | Individual Internet-Drafts, active. Not adopted by any IETF Working Group; no standing in the IETF standards process |
| ITU-T SG17 | [VSO-LS-SG17-001](./research-distribution/2026-08-16-itu-t-sg17/VSO-LS-SG17-001_v1.0.pdf) | Sent for information on 16 August 2026. The 17 August reply said that SG17 planned no follow-up: the material presented no well-defined standardization problem, interoperability requirement or implementation experience that would justify new work. Not registered in the ITU-T database. See the [correspondence record](./disclosures/2026-12-28-itu-t-correspondence.md) ([日本語](./disclosures/2026-12-28-itu-t-correspondence.md#日本語)), which corrects the earlier wording "Returned by the TSB" |
| ITU-T FG-TIDA (focus group under SG17) | [FG-TIDA-WG0-100 v0.0](https://tida-datatracker.org/doc/fg-tida-fg-tida-wg0use-cases-issue104-c0b1ae4610/revision/0.0/) | On the mailing list since 30 October 2026. The FG-TIDA Datatracker lists the financial use case as Submitted, with Tokachi Kamimura as author and VSO as affiliation. See the [2 January 2027 record](./disclosures/2027-01-02-fg-tida-contributions.md) for credits and proposals. No adoption or endorsement is claimed. |
| ISO/IEC JTC 1/SC 42 | Pre-registered gap-assessment protocol VSO-GAP-SC42-001 | No liaison, submission, or contribution |
| ISO/TC 68 | (Financial Services) | Planned. No submission |

Submission of a document to a standards body does not imply endorsement, adoption, or approval by that body.

### IETF Alignment

VAP profiles are designed to interoperate with IETF transparency work:

- **SCITT** — architecture published as **RFC 9943** (June 2026)
- **COSE Receipts** — published as **RFC 9942** (June 2026)
- **SCRAPI** (SCITT Reference APIs) — published as **[RFC 10103](https://www.rfc-editor.org/info/rfc10103)** (December 2026)
- **RATS** (Remote ATtestation procedureS)

CoRIM (`draft-ietf-rats-corim`) remains an Internet-Draft. The specification text (§11.1) still
lists SCRAPI as an Internet-Draft; see the
[v1.2 known issues](spec/v1.2/README.md#known-issues-in-v12-informative).

---

## Contributing

We welcome contributions from the community. Please see:

- [CONTRIBUTING.md](./CONTRIBUTING.md) - Contribution guidelines
- [CODE_OF_CONDUCT.md](./CODE_OF_CONDUCT.md) - Community standards
- [SECURITY.md](./SECURITY.md) - Security policy

### How to Contribute

1. **Issues**: Report bugs or suggest features
2. **Pull Requests**: Submit improvements to specifications
3. **Discussions**: Join technical discussions on GitHub
4. **New Profiles**: Propose new domain profiles

---

## License

This specification is licensed under **Creative Commons Attribution 4.0 International (CC BY 4.0)**.

See [LICENSE](./LICENSE) for details.

---

## Contact

**VeritasChain Standards Organization (VSO)**

| Channel | Contact |
|---------|---------|
| Website | [https://veritaschain.org](https://veritaschain.org) |
| Email (General) | [info@veritaschain.org](mailto:info@veritaschain.org) |
| Email (Standards) | [standards@veritaschain.org](mailto:standards@veritaschain.org) |
| Email (Technical) | [technical@veritaschain.org](mailto:technical@veritaschain.org) |
| GitHub | [https://github.com/veritaschain](https://github.com/veritaschain) |

---

<p align="center">
  <em>"Verify, Don't Trust"</em><br>
  <strong>VeritasChain Standards Organization</strong>
</p>
