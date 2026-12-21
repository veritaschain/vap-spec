# Verifiable AI Provenance Framework (VAP)

## Framework Specification — Working Draft 2 for the next revision (version unassigned)

**Document ID:** VSO-VAP-SPEC-001
**Status:** Working Draft 2 (WD2) for the next revision of this specification. **Unadopted.** No version number is assigned to that revision. No change proposal for a revision after v1.2 has been submitted, no public review has opened, and no decision has been taken under §10.3. Every change shown in this draft is a candidate. VAP v1.2.0 (Draft Specification, Draft 3) remains the current specification and its requirements remain controlling.
**Version:** Unassigned. Every source proposal records its target release as undecided. This document was first published on 21 December 2026 as "v1.3 Working Draft 1" (working label 1.3.0-WD1, SHA-256 `d1e39f727c1c67e65d84362a56847cdcfa7c1b72a301dd0c770e90d7b5694248`, vap-spec commit `6a65478c66ab65eca507e070d15a798737cf29d6`). The version number in that label was a working label only and is removed here. WD2 differs from that document only in its title, its labels and the notes that mention a version. No baseline text and no candidate text is changed.
**Date:** 2026-12-21
**Baseline:** VAP v1.2.0 Draft 3, `spec/v1.2/VAP_Framework_Specification.md`, SHA-256 `a35d5e082fd4b2f9921a78b1a71df263018320375e09fa18cf81533a18a19998`, at vap-spec commit `d1a263b6600f135de03c147e82e1e5247cfd8747`. The baseline text is reproduced unchanged. Everything this draft adds is inside a marked block. Folds and errata to v1.2.0 Draft 3 continue under existing practice (Appendix D, ERRATA) and are not replaced by this draft.
**Maintainer:** VeritasChain Standards Organization (VSO)
**License:** CC BY 4.0 International
**Website:** <https://veritaschain.org>
**Change Control:** VSO-VAP-CHANGE-001 governs v1.1 → v1.2 (§1.7). No change-control document exists for a revision after v1.2. The identifier VSO-VAP-CHANGE-002 appears in CHANGE-001 Annex C for deferred work and is not assigned to this draft.
**Preparation:** drafted with AI assistance (Claude, Anthropic) on the maintainer's instruction. First-party; no independent review has been recorded.

> **Implementation status (mandatory disclosure).** The published September 2026
> baseline reports **zero external implementations and zero Evidence Packs
> accepted in any proceeding** for VAP or any VAP profile.
>
> **Commercial disclosure correction — 24 October 2026:** the earlier paid-service
> contract figure and associated details have not been substantiated through
> reconciliation with primary records and are withdrawn pending verification.
> This does **not** establish a count of zero. No verified contract count,
> customer count or revenue figure is asserted here. Commercial activity is not
> external implementation, independent validation or Evidence Pack acceptance.
> See the [dated correction and counting criteria](../../disclosures/2026-10-24-commercial-contracts.md).
> Fixed distributions and historical evidence remain unchanged. The historical
> G-2 disposition is retained below with a dated follow-up; it is not a current
> substantiation of the withdrawn commercial claim.

> **Standing of this document.** VAP is maintained by the VeritasChain Standards
> Organization. It has not been adopted by, and carries no standing within, the
> IETF, ISO/IEC JTC 1/SC 42, ITU-T, or any other established standards body.
> The related Internet-Drafts are individual submissions (§11.4).

---

## Status of This Working Draft

### How to read it

- Text outside the marked blocks is VAP v1.2.0 Draft 3, unchanged. It stays controlling until a decision is recorded under §10.3.
- A candidate is shown at the clause it targets, between a line that begins **▼ Candidate text** and a line that begins **▲ End of candidate text**. The text between those lines is copied word for word from the pinned proposal file named in the block. Uppercase requirement words inside a block express proposed requirements only.
- A short note that begins **[WD-nn]** is written for this draft. It adds no requirement.
- A reference inside a copied block to "section 3", "2.5" and the like is to a section of its source file, not of this document.
- The labels WD-01 to WD-12 are local to this draft. P1 to P14, F7 to F14, R1 to R8, D1 and D2 are the navigation labels of the CHANGE-002 preparation register. None of them is a formal proposal number.

### Candidate register (status on 2026-12-21: all unadopted, all unnumbered)

| ID | Subject | Source | Kind of text | Clauses | Order suggested in register §6 |
|---|---|---|---|---|---|
| WD-01 | Three-valued verification results | P1 rev 0.2, §§2–3 | Proposed requirements and a revised Mechanism B | §4.1.3 | 1 |
| WD-02 | Meaning of "bound"; one coordinated AnchorRecord statement: signed statement, signature set, external commitment, linkage between batches, leaf coverage, checking and reporting | P13 rev 0.2, §§3–7 and §9; P12 rev 0.1, §2 (checking the binding) | Candidate requirements | INT-008, §4.1.3, §6.2.2, §7.5 | 1 |
| WD-03 | Ed25519 key and signature input policy | P12 rev 0.1, §3 | Proposed requirement | §6.1.2 | 1 |
| WD-04 | Numeric representation and input a verifier does not repair | P12 rev 0.1, §4 | Proposed requirement | §7.2, §7.3 | 1 |
| WD-05 | Definition of "attributable" | P11 rev 0.1, §2.1 (F11) | Definition | §1.5, Appendix A | 2 |
| WD-06 | Secret values in records | P11 rev 0.1, §2.2 (F13) | Proposed requirement | §7.6 (new) | 2 |
| WD-07 | Where record-signing keys are held | P11 rev 0.1, §2.3 (F12, first part) | Proposed recommendation and declaration | §6.1.2, §8.2 | 2 |
| WD-08 | What a verification result does not answer | P11 rev 0.1, §2.4 (F9) | Informative note | §9.3 | 2 |
| WD-09 | Origin of a record | P11 rev 0.1, §2.5 (F7) | Reservation of an OPTIONAL indication | §4.2.2 | 2 |
| WD-10 | Declared scope: the term, and a digest of the governing policy text in the signed statement | P2 rev 0.1, §3 (one term); P13 rev 0.2, §3 item 9 | Definition; candidate requirement | §1.5, INT-008 | 3 |
| WD-11 | Renewal statements (LTEP, working name) | P13 rev 0.2, §8 | Outline only; not ready to be a requirement | Appendix E | with WD-02 |
| WD-12 | Status and reference notes | Repository records | Editorial. Each could equally be folded into v1.2.0 Draft 3 | §4.6.2, §5.1.4, §10.4, §11.4 | — |

**Sources, as read at vap-spec commit `d1a263b6600f135de03c147e82e1e5247cfd8747`.**

| Label | File | SHA-256 |
|---|---|---|
| P1 | `proposals/three-valued-verification/README.md` | `261f1675ef6eead346f33d5e64c7fc03eb4a480fb0a8927296c61ae6dba65c32` |
| P2 | `proposals/declared-scope-precommit/README.md` | `442b042ddcf3a1cb6693986484eabdeacf1d7dd8cd7432fcf5a164330d09ac49` |
| P11 | `proposals/core-text-candidates/README.md` | `a28db3f31db5e92b9faa09d380bef439473a7a2fbc78acfe3050016075a4a488` |
| P12 | `proposals/integrity-text-candidates/README.md` | `7988702aa42572d2118b6dab0c1ea51c759fd31c39faca9a90562bbbe88c6ea6` |
| P13 | `proposals/anchor-statement-candidates/README.md` | `dfcd87f141473edaf889231e3fc9c8163ccf8d9a5dea6989d61fa38936b23ce2` |
| Register | `proposals/CHANGE-002-CANDIDATES.md` | `af1f778d727bea45a2661c0d80b5f863ac39c52abedb15e31dfa55e119e9a2b0` |
| Change-path preparation | `governance/PROPOSED-CHANGE-PROCESS.md` | `6bbda897132fdaee0c45584dbdf4428cab1ad1da6f1fe99c9748266b86f4f0c8` |

Relative links inside a copied block are those of its source file.

### Subjects with no text in this draft

| Label | Subject | Why there is no text |
|---|---|---|
| F8 | Resolution invariant: a request, alert or proposal is closed by a terminal record; request, receipt and observed effect are separate records | Needs design work. It overlaps a third-party Internet-Draft; the IPR disclosures were read on 28 November 2026, the covenant they mention was not |
| F10 | Deployments without a domain profile (§4.6.3 rule 1) | No candidate text exists. The register ties it to publishing the DAP Working Draft and reconciling it with v1.2 Draft 3; the Working Draft text has since been published (§4.6.2 note) |
| F12, second part | Dated declarations of key compromise | Needs a design for the declarer, distribution and freshness |
| F14 | Replacement of a decision | Needs design work |
| P2, remainder | Advance commitment of an expected set | P2 §9 lists six open decisions |
| — | P-256 / ES256; the algorithm registry (R8) | The register requires a separately reviewed algorithm-registry proposal. No algorithm is added here |
| R2, R3 (first half), R4, R6 | Who operates an anchor target; the bytes EventHash covers; verification depth declared by the event itself; event time against anchor time | Questions only |
| D1, D2 | Subjects deferred in CHANGE-001 Annex C: generalizing later VCP constructs; INT-005 from SHOULD to MUST | Deferred; preparation not done |
| — | Common Evidence Pack container (§9.3 names it as a candidate for v1.3) | No text exists |
| P14 | Compromise of the hosting or execution environment (gaps G1–G4) | Informative record; no candidate text |
| — | The value of `vap_version` in an event of the next revision, and what a v1.2 verifier does with it (§7.1, §10.4) | Not assigned |
| P3–P10 | Domain evidence proposals (incident bindings, cloud credentials, payment APIs, wallets, school AI, consumer agents, LAP, AI-assisted changes) | Kept as review material for the core subjects. No domain-specific normative text is proposed |

### Not proposed for any release

Detection, blocking or runtime intervention; obligations on systems operated by an attacker; new domain-specific normative text for wallets, payment APIs or cloud credentials; a wider scope for VCP (register §6).

### What has to exist before any candidate can be adopted

1. The decision inputs listed in the change-path preparation, §1: the Technical Committee and its authority, the voting rule, a reconciled formal register, an opened public review of at least 30 days against a pinned revision, a disposition log, and a recorded decision and release. None exists. The preparation document is itself a discussion draft that is not adopted and not effective.
2. A decision on WD-01 first. WD-02, WD-03 and WD-04 use its third value and have no accurate expression without it.
3. Vectors written by more than one party, after the text is fixed. None is supplied.
4. For WD-08 and WD-09, a reading of the non-assertion covenant and of sections 6 onward of `draft-mih-scitt-agent-action-capsule`, which were not read.

### Effect on profiles (not assessed)

WD-02 and WD-04 change the bytes that a profile signs or hashes. No existing signed record is rewritten, and each profile needs its own inventory and migration statement. In the VCP change procedure a change of that kind is Class X and requires a MAJOR release; VCP-CP-2026-009, which proposes it, is under public review and is not adopted. The recommendation recorded in P13 §13 is to fix bytes in a profile first, to make agreement of independently written implementations on shared vectors a condition of accepting them, and to turn the framework text into requirements after that. Whether a framework revision with this effect is numbered 1.3 has not been decided.

---

## Executive Summary

**VAP (Verifiable AI Provenance Framework)** is a **cross-domain upper-level framework** that defines the structural requirements for cryptographically verifiable decision provenance common to all high-risk AI systems.

VAP is not a regulation that restricts AI usage. Its purpose is to standardize **the provenance infrastructure required for the safe and continuous operation of AI systems.**

**The scope of VAP is explicit: domains where system failure can cause irreversible harm to human life, societal infrastructure, or democratic institutions.**

Across the mandatory application domains of finance, healthcare, transportation, energy, and public policy — and the profile-served domains of content/creative AI and capture provenance — transparency and traceability of AI decisions are not optional features. They are mandatory requirements for societal infrastructure.

**What is new in v1.2.** Version 1.2 is a **framework-compatible / certification-stricter** revision; all v1.1-conformant event data remains valid (event-data-compatible at the wire level). The revision (a) repairs the normative misalignment between VAP v1.1 and the VCP v1.1/v1.2 profile by abstracting "Hash Chain MUST" into "Cryptographic Sequence Verifiability MUST", (b) elevates external anchoring to a MUST at **all** conformance levels, and (c) promotes capabilities proven at the profile level — completeness verification (omission-evidence), policy identification, ERASURE (crypto-shredding) events, bounded RECOVERY operations, cross-party provenance, and SCITT/COSE interoperability — into the Shared Assurance Core. The full rationale, classification, migration plan, and decision log are recorded in **VSO-VAP-CHANGE-001**.

---

## Normative Position Statement

### The VAP/VSO/Profile Hierarchy

```
┌─────────────────────────────────────────────────────────────────┐
│                                                                 │
│     VAP (Verifiable AI Provenance Framework)                    │
│     ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━                    │
│     Conceptual upper-level framework for AI decision provenance │
│     Defines minimum requirements and abstract layers common     │
│     to all domains                                              │
│                                                                 │
│                          ▲                                      │
│                          │ defines & maintains                  │
│                          │                                      │
│     VSO (VeritasChain Standards Organization)                   │
│     ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━                   │
│     Standards organization that develops and maintains VAP      │
│     Ensures consistency across domain profiles                  │
│                                                                 │
│                          │                                      │
│                          │ publishes profiles                   │
│                          ▼                                      │
│                                                                 │
│   ┌───────┐ ┌───────┐ ┌───────┐ ┌───────┐ ┌───────┐ ┌───────┐  │
│   │  VCP  │ │  CAP  │ │  CPP  │ │  DVP  │ │  MAP  │ │  PAP  │ …│
│   │Finance│ │Content│ │Capture│ │ Auto  │ │Medical│ │Public │  │
│   └───────┘ └───────┘ └───────┘ └───────┘ └───────┘ └───────┘  │
│                                                                 │
│     Domain-specific profile implementations                     │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

### Analogous Standards Bodies

| Standards Body            | Domain                     | Framework/Protocol                       |
| ------------------------- | -------------------------- | ---------------------------------------- |
| **W3C**                   | Web                        | HTML, CSS, DOM                           |
| **IETF**                  | Network                    | TCP/IP, HTTP, TLS                        |
| **IEEE**                  | Electronics/Communications | 802.11 (WiFi), 1588 (PTP)                |
| **FIX Trading Community** | Financial Trading          | FIX Protocol                             |
| **VSO**                   | **AI Decision Provenance** | **VAP Framework, VCP, CAP, CPP, OAP...** |

**VSO develops and maintains VAP as a standards organization for AI decision provenance.** The comparison above is structural — it identifies the layer at which VSO operates — and is not a claim of equivalent status, recognition, or adoption. VSO's neutrality rests on published mechanisms, not on legal form: specifications are published under CC BY 4.0, the scheme requires conformity assessment to be performed by Conformity Assessment Bodies that are independent of the scheme owner rather than by VSO (§10.1), and vendor non-endorsement is a published policy. That requirement is not a description of the current registry. The only registered CAB is VeritasChain Co., Ltd., which operates VSO and is not independent of the scheme owner (§10.1, ERRATA).

---

## Table of Contents

1. Introduction
2. High-Risk AI Domains
3. Framework Architecture
4. Core Layers (including §4.6 Cross-Cutting Capabilities)
5. Domain Profiles
6. Cryptographic Requirements
7. Data Model
8. Conformance Levels
9. Implementation Guidelines
10. Governance and Standardization
11. Relation to International Standards
12. References

> **[WD]** Added by this working draft: "Status of This Working Draft" (before the Executive Summary), §7.5.1, §7.6, Appendix E and Appendix F. All are candidate material.

---

## 1. Introduction

### 1.1 Purpose

VAP (Verifiable AI Provenance Framework) is an upper-level framework designed to address the following structural challenges:

| Challenge                    | Description                                              | VAP Mechanism                                                |
| ---------------------------- | -------------------------------------------------------- | ------------------------------------------------------------ |
| **Non-reproducibility**      | AI decision processes cannot be reproduced               | Provenance Layer records decision lineage                    |
| **Absence of records**       | Decision-making processes are not recorded               | Integrity Layer provides automated logging                   |
| **Tamperability**            | Audit records can be retroactively modified              | EventHash + Merkle Tree + External Anchoring make retroactive modification detectable (tamper-evidence) |
| **Incompleteness**           | Records can be selectively omitted or forked (split-view) | Completeness Invariant binds anchored batches to declared scope (v1.2) |
| **Ambiguous accountability** | Responsible parties cannot be identified after incidents | Accountability Layer makes responsibility boundaries visible |

### 1.2 Design Philosophy

VAP is guided by the following principle:

> **"Not a regulation that restricts AI usage, but a common provenance infrastructure for the safe and continuous operation of AI systems."**

By ensuring transparency and traceability of AI decision processes without impeding technological progress, VAP enables continued AI adoption while maintaining societal trust. The operational principle is **"Verify, Don't Trust"**: every integrity claim made by a VAP-conformant system MUST be independently verifiable without relying on the entity making the claim.

### 1.3 Scope Definition

VAP targets **"domains where system failure can cause serious and irreversible harm to human life, societal infrastructure, or democratic institutions."**

This definition is intentionally strict. VAP is not a general-purpose logging framework — it is **provenance infrastructure essential for AI systems operating as societal infrastructure.**

### 1.4 Conformance Language

In this specification, the key words MUST, MUST NOT, REQUIRED, SHALL, SHALL NOT, SHOULD, SHOULD NOT, RECOMMENDED, NOT RECOMMENDED, MAY, and OPTIONAL are to be interpreted as described in RFC 2119 and RFC 8174 when, and only when, they appear in all capitals.

### 1.5 Terminology

| Term             | Definition                                                                           |
| ---------------- | ------------------------------------------------------------------------------------ |
| **VAP**          | Verifiable AI Provenance Framework — Cross-domain upper-level framework              |
| **VSO**          | VeritasChain Standards Organization — Standards body that develops and maintains VAP |
| **Profile**      | Domain-specific implementation of VAP (VCP, CAP, CPP, OAP, MAP, PAP, etc.). The designation **"Protocol"** within the VAP family is reserved exclusively for **VCP**, which defines an actual wire protocol; every other family member is a Profile or a cross-cutting Capability. |
| **Cross-Cutting Capability** | An evidence requirement defined once at the Shared Assurance Core and inherited by any profile that invokes it, because it is not bounded to a domain (DAP, SMP). See §4.6. |
| **Shared Assurance Core** | The set of framework-level requirements inherited by every profile and capability without redefinition: §4.1–§4.4 layers, external anchoring (INT-006), anchor continuity (INT-007), the Completeness Invariant (INT-008), bounded RECOVERY (INT-009), ERASURE (§6.3), Policy Identification, XREF (TRC-005), and Evidence Packs (§9.3). |
| **Provenance**   | Cryptographically verifiable record of data origin, lineage, and history             |
| **High-Risk AI** | High-risk AI systems as defined in EU AI Act Article 6                               |
| **Cryptographic Sequence Verifiability** | The property that the ordering and membership of recorded events can be verified by a third party via cryptographic mechanisms (v1.2) |
| **Completeness Invariant** | The property that, for any anchored batch, omission of in-scope events after anchoring is third-party detectable (v1.2) |
| **External Anchor** | Publication of a signed Merkle Root to an independently verifiable external target (TSA, transparency log, public blockchain, or transparency service) |
| **ERASURE Event** | An append-only event recording crypto-shredding of protected fields (v1.2) |
| **Cross-Party Provenance (XREF)** | Independent, cross-referenced logging of corresponding events by two or more parties (v1.2) |

> **[WD-05, WD-02, WD-10] Candidate terms.** v1.2 uses "attributable" (§1.6), "bind" (INT-008) and "declared scope" (INT-008) without defining them. Appendix D, H-5 leaves the definition and advance commitment of declared scope to a future proposal. The three candidate definitions below would be added to this table and to Appendix A.

**▼ Candidate text WD-05 — P11 rev 0.1 §2.1 (F11) (not adopted)**

**Candidate addition to the §1.5 table and Appendix A.**

> **Attributable** — A record is attributable when its signature verifies under a public key that the
> verifier has established, from trust information outside the record, as bound to the identified signer.
> Attributability does not establish who or what controlled the key when the record was signed, that the
> signer was authorized to perform the recorded act, or who bears legal responsibility.

**Open points.**

1. INT-005 is a SHOULD; its elevation is deferred (CHANGE-001 Annex C.2, register row D2). Whether an
   unsigned record can be called attributable has to be decided together with this definition.
2. What a verifier needs in order to treat a key as "established" (a supplied trust file, a certificate
   chain, a profile-defined registry) is not specified here. Under P1, an unestablished key would make the
   corresponding check `INDETERMINATE`.
3. Temporal validity (rotation, expiry, a later compromise claim) belongs with the second part of F12.

**▲ End of candidate text WD-05**


**▼ Candidate text WD-02 (term) — P13 rev 0.2 §3, last paragraph (not adopted)**

> **Bound.** A value is *bound* by an AnchorRecord when it is part of the signed statement. A value that
> the record carries outside the signed statement is not bound, whatever the record's schema calls it.

**▲ End of candidate text WD-02 (term)**


**▼ Candidate text WD-10 (term) — P2 rev 0.1 §3, first term (not adopted)**

**Scope declaration:** A versioned statement of systems, time interval, operations, event classes,
exclusions, observation boundaries, expected-set derivation, disclosure policy, and evaluation deadlines.

**▲ End of candidate text WD-10 (term)**

> **[WD-10]** Only this one term is taken from P2. Its other terms (expected set, observed set, delivery set, closure evidence, advance commitment) and its section 4 requirements are not part of this draft (register §6: later). The candidate that would bind a digest of the governing policy text is item 9 of the signed statement in §7.5.1.

### 1.6 Legal Scope and Non-Guarantee Statement (Normative)

> VAP and its domain profiles define mechanisms for producing **cryptographically verifiable evidence** of AI system decisions. Conformance to VAP or any profile: (a) does **not** constitute compliance with the EU AI Act, GDPR, MiFID II/III, CAT Rule 613, NIS2, FDA SaMD guidance, or any other law or regulation; (b) does **not** constitute a legal determination that any technical mechanism (including crypto-shredding) satisfies a specific legal obligation; (c) does **not** warrant the correctness, fairness, or safety of the underlying AI decisions — only the integrity, completeness (at anchor granularity), and attributability of their records. VAP generates evidence; competent authorities and courts evaluate it.

Profiles SHOULD adopt this statement verbatim.

### 1.7 Change Control

Changes between v1.1 and v1.2 are governed by **VSO-VAP-CHANGE-001**, which is a normative annex of this specification. CHANGE-001 records: the problem statement (VAP/VCP normative misalignment), change classification (zero wire-format breaking changes; certification-level tightening), the migration plan and grace periods, the compatibility matrix, deferred items, and the Technical Committee decision log. Where this specification and CHANGE-001 differ in detail, this specification prevails.

> **[WD] Change control for the next revision.** No change proposal for a revision after v1.2 exists. §10.3 requires a submitted change proposal, 30 days of public review, Technical Committee deliberation, approval by a two-thirds majority, and release of the proposal as a normative annex. The v1.2 known issues record that no membership, appointment or decision record of a VAP Technical Committee has been published. Until those inputs exist, this draft and every candidate in it remain discussion material.

---

## 2. High-Risk AI Domains

### 2.1 Normative Scope Statement

**VAP is designed as an audit infrastructure for AI decisions in domains where system failure can cause serious and irreversible harm to human life, societal infrastructure, or democratic institutions.**

The five domains in §2.2.1–§2.2.5 are **Mandatory Application Domains** for VAP. The domains in §2.2.6 are **Profile-Served Domains**: domains served by released VSO profiles on the basis of evidence-integrity and societal-trust needs, without asserting that every system in those domains meets the irreversible-harm test.

### 2.2 Domain Definitions

#### 2.2.1 Financial Infrastructure

| Attribute         | Value                            |
| ----------------- | -------------------------------- |
| **Profile ID**    | VCP (VeritasChain Protocol)      |
| **Status**        | v1.2 Released                    |
| **Risk Category** | Systemic Risk / Market Integrity |

**Scope:** High-frequency trading (HFT) systems; AI/algorithm-driven trading strategies; exchanges, clearinghouses, prime brokers; risk management systems; credit scoring AI.

**Failure Impact:** Sudden market volatility caused by AI/HFT malfunction; cascading impact on pension funds, corporate finance, and national fiscal systems; materialization of systemic risk (2010 Flash Crash: ~$1 trillion evaporated in minutes).

**Regulatory Drivers:** EU AI Act Article 6(2) (credit scoring as high-risk AI); MiFID II Article 17 (algorithmic trading audit requirements); CAT Rule 613.

**VAP Requirements:** Cryptographic sequence-verifiable recording of trading events; preservation of AI decision rationale (DecisionFactors); nanosecond-resolution timestamps with PTPv2 (<1 µs) clock synchronization at the highest tier.

#### 2.2.2 Medical and Healthcare AI

| Attribute         | Value                          |
| ----------------- | ------------------------------ |
| **Profile ID**    | MAP (Medical AI Profile)       |
| **Status**        | v0.1.2 Working Draft           |
| **Risk Category** | Patient Safety / Life-Critical |

**Scope:** AI diagnostic support; imaging AI (radiology, pathology); triage and priority assessment; medication recommendation and drug interaction checking; surgical robot decision logic.

**Failure Impact:** Direct patient harm from diagnostic errors; severe adverse effects from medication errors; delayed appropriate care from triage misjudgment.

**Regulatory Drivers:** EU AI Act Article 6(1) with Annex I, Section A (an AI system that is itself a device, or is a safety component of a device, where that device is required to undergo third-party conformity assessment under MDR 2017/745 or IVDR 2017/746), and Annex III point 5(d) for emergency healthcare patient triage systems; MDR 2017/745; FDA AI/ML-Based SaMD Guidance.

**VAP Requirements:** Complete recording and reconstruction capability for diagnostic rationale; identification of data and model versions used; capability to provide evidence for incident investigation and litigation.

#### 2.2.3 Transportation and Autonomous Systems

| Attribute         | Value                                                       |
| ----------------- | ----------------------------------------------------------- |
| **Profile ID**    | DVP (Driving Vehicle Profile) / AAP (Aviation AI Profile)   |
| **Status**        | Planned                                                     |
| **Risk Category** | Physical Safety / Mass Casualty Prevention                  |

**Scope:** Autonomous vehicles (Level 3–5); ADAS; aircraft autopilot and air traffic control AI; railway operations management; autonomous drone control.

**Failure Impact:** Traffic accidents from autonomous driving misjudgment; aviation accident risk from ATC AI malfunction; service disruption from railway control errors.

**Regulatory Drivers:** EU AI Act Article 6(1) with Annex I, Section B (which lists, among other acts, motor-vehicle type-approval, civil-aviation and rail-interoperability legislation), and Annex III point 2 for safety components in the management and operation of road traffic; UNECE WP.29; FAA Advisory Circular 23.1309-1E. For high-risk AI systems related to products covered by the legislation listed in Annex I, Section B, EU AI Act Article 2(2) limits the Act's direct application: for the transport legislation listed there, the requirements of Chapter III, Section 2 are to be taken into account in acts adopted under that legislation (Articles 102 to 109).

**VAP Requirements:** Integration of physical flight recorder with AI decision recorder; complete causal chain recording from sensor input → decision → control output; compatibility between real-time recording and offline verification.

> **The ultimate form for this domain is AI decision-level provenance recording in addition to physical flight recorders.**

#### 2.2.4 Energy and Critical Infrastructure

| Attribute         | Value                                         |
| ----------------- | --------------------------------------------- |
| **Profile ID**    | EIP (Energy Infrastructure Profile)           |
| **Status**        | Planned                                       |
| **Risk Category** | Societal Continuity / Critical Infrastructure |

**Scope:** Power grid management and supply-demand balancing AI; water network monitoring and control; telecommunications infrastructure management AI; gas pipeline control; nuclear power plant monitoring.

**Failure Impact:** Large-scale blackouts from power grid AI malfunction; water quality and supply impacts; cascading effects on emergency services and financial systems from telecom infrastructure failure.

**Regulatory Drivers:** EU NIS2 Directive; EU AI Act Article 6(2) with Annex III point 2; NERC CIP Standards.

**VAP Requirements:** Root cause tracking for anomalous AI decisions; state reconstruction for failure recovery; root cause analysis for cascading failures.

> **Infrastructure directly tied to societal continuity. Decision history tracing is indispensable for recovery.**

#### 2.2.5 Public Policy, Law Enforcement, and Justice

| Attribute         | Value                                |
| ----------------- | ------------------------------------ |
| **Profile ID**    | PAP (Public Administration Profile)  |
| **Status**        | Partial Draft (Track B v0.2.0)       |
| **Risk Category** | Democratic Integrity / Civil Rights  |

**Scope:** Credit scoring and loan assessment AI; welfare benefit determination; immigration and visa assessment AI; recidivism prediction; recruitment and performance evaluation AI.

**Failure Impact:** If decision rationale cannot be traced, appeals and judicial review become difficult; entrenchment of unfair determinations from biased AI; algorithmic decision-making without democratic oversight.

**Regulatory Drivers:** EU AI Act Article 6(2); GDPR Article 22.

**VAP Requirements:** Full explainability of decisions affecting individuals; post-hoc audit and appeal response capability; transparency for democratic oversight. The Completeness Invariant (§4.1.7) is load-bearing in this domain: proving that a decision was or was not recorded is central to appeals.

> **AI whose decision rationale cannot be traced undermines the foundation of democratic accountability.**

#### 2.2.6 Profile-Served Domains (v1.2)

| Domain | Profile | Status | Risk Category |
| ------ | ------- | ------ | ------------- |
| Content / Creative AI | **CAP** (Content / Creative AI Profile) | v1.0 Released | IP Rights / Misinformation |
| Capture Provenance | **CPP** (Capture Provenance Profile) | v1.4 Released | Evidence Integrity / Misinformation |
| Observed Artifact Provenance | **OAP** (Observed Artifact Provenance) | v0.1.1 Working Draft | Evidence Integrity / Repudiation |
| Industry Extensions | **IAP** (Industry Accountability Profile) | Announced | Sector-Specific Governance |

**CAP** defines a verifiable evidence layer for AI workflows involving content and intellectual property — covering ingestion, training, generation, and export — so that disputes can be examined with verifiable records.

**CPP** defines media capture verification — recording when, where, and by whom photographs and videos were taken — to support evidence integrity and counter synthetic-media misinformation.

**OAP** defines provenance for third-party web resources observed at a URL. Where CPP records material captured by a device the operator controls, OAP records material published by someone else, retrieved over a network, and preserved because it may later be disputed, deleted, edited, or denied.

**Naming.** "Content" is the domain term of **CAP**; "Capture" is the domain term of **CPP**. Materials, repositories, and Internet-Drafts that expand CPP as "Content Provenance Profile" are to be corrected at their next revision (VSO-VAP-ALIGN-001 §12). The CPP Internet-Draft was corrected in `draft-vso-cpp-core-04` (2026-10-24).

### 2.3 Domain Classification Matrix

| Domain         | Profile | Failure Mode              | Time to Impact | Reversibility |
| -------------- | ------- | ------------------------- | -------------- | ------------- |
| Financial      | VCP     | Systemic Instability      | Milliseconds   | Partial       |
| Medical        | MAP     | Patient Harm              | Minutes–Hours  | Irreversible  |
| Transportation | DVP/AAP | Physical Harm             | Seconds        | Irreversible  |
| Energy         | EIP     | Infrastructure Disruption | Minutes–Days   | Slow Recovery |
| Public Policy  | PAP     | Institutional Erosion     | Months–Years   | Difficult     |
| Content/Creative | CAP   | IP Violation / Misinformation | Hours–Months | Difficult |
| Capture        | CPP     | Evidentiary Corruption    | Immediate–Years | Difficult    |
| Observed Artifact | OAP  | Repudiation / Loss of Record | Immediate–Years | Difficult |

### 2.4 Common Requirements Across Domains

| Requirement ID | Requirement                                          | Rationale                           |
| -------------- | ---------------------------------------------------- | ----------------------------------- |
| **HR-001**     | Cryptographic integrity (Sequence Verifiability)     | Tamper detection                    |
| **HR-002**     | Decision lineage recording (Provenance)              | Reconstruction capability           |
| **HR-003**     | Causal chain tracing (Traceability)                  | Root cause analysis                 |
| **HR-004**     | Accountability boundary definition (Accountability)  | Legal responsibility identification |
| **HR-005**     | Explainability                                       | Regulatory and litigation response  |
| **HR-006**     | Privacy protection (Privacy)                         | GDPR-class obligations              |
| **HR-007**     | Completeness (omission/split-view detectability)     | Evidence credibility (v1.2)         |
| **HR-008**     | External verifiability (independent anchoring)       | "Verify, Don't Trust" (v1.2)        |

### 2.5 Domain Selection Criteria

#### 2.5.1 Selection Criteria

Mandatory Application Domains were selected based on: (1) **Irreversibility** — consequences of decision errors are difficult or impossible to recover from; (2) **Scale** — impact affects society as a whole, not just individuals; (3) **Velocity** — impact propagates faster than human intervention can prevent; (4) **Regulatory Mandate** — existing or planned regulations require transparency.

#### 2.5.2 Strategic Implications

| Implication                                       | Description                                                                        |
| ------------------------------------------------- | ---------------------------------------------------------------------------------- |
| **VAP universality**                              | Demonstrates VAP as a general-purpose framework, not limited to finance            |
| **VAP necessity**                                 | Establishes positioning as the upper layer of AI societal infrastructure           |
| **Lower adoption barriers**                       | Provides rational grounds for non-financial organizations to adopt VAP conformance |
| **Reduced standards fragmentation**               | A shared core is intended to reduce the proliferation of domain-specific schemes and to support interoperability |
| **Facilitation of international standardization** | Smooths transition to ISO and other international standardization processes        |

---

## 3. Framework Architecture

### 3.1 Layered Architecture

VAP comprises the following five mandatory layers:

```
┌─────────────────────────────────────────────────────────────┐
│                   Domain Profiles Layer                      │
│   ┌───────┐ ┌───────┐ ┌───────┐ ┌───────┐ ┌───────┐        │
│   │  VCP  │ │  CAP  │ │  CPP  │ │  DVP  │ │  MAP  │  ...   │
│   └───────┘ └───────┘ └───────┘ └───────┘ └───────┘        │
├─────────────────────────────────────────────────────────────┤
│                  Accountability Layer                        │
│   Responsibility identification · Boundary definition ·     │
│   Audit trails                                               │
├─────────────────────────────────────────────────────────────┤
│                  Traceability Layer                          │
│   Causal structure reconstruction · Temporal tracking ·      │
│   Cross-party provenance (XREF) · Incident analysis          │
├─────────────────────────────────────────────────────────────┤
│                   Provenance Layer                           │
│   Actor / Input / Context / Action / Outcome recording       │
├─────────────────────────────────────────────────────────────┤
│                    Integrity Layer                           │
│   EventHash · Sequence Verifiability · Merkle Tree ·         │
│   External Anchoring · Digital Signatures                    │
└─────────────────────────────────────────────────────────────┘
```

### 3.2 Layer Dependency

```
Domain Profiles ──depends on──▶ Accountability Layer
                                       │
                               depends on
                                       ▼
                              Traceability Layer
                                       │
                               depends on
                                       ▼
                               Provenance Layer
                                       │
                               depends on
                                       ▼
                               Integrity Layer
```

### 3.3 Cross-Cutting Concerns

| Concern                   | Description                  | Implementation Requirement             |
| ------------------------- | ---------------------------- | -------------------------------------- |
| **Privacy**               | Personal data protection     | Crypto-shredding (§6.3), anonymization |
| **Security**              | Cryptographic security       | Ed25519/ML-DSA, SHA-256/SHA3           |
| **Performance**           | Low latency, high throughput | Tier-specific performance requirements |
| **Interoperability**      | Cross-system integration     | JSON/SBE, standard APIs                |
| **Policy Identification** | Self-declared verification policy per event | `policy` object (§7.1), reverse-domain PolicyID (v1.2) |

---

## 4. Core Layers

### 4.1 Integrity Layer

#### 4.1.1 Purpose

Provides cryptographic mechanisms that make alteration **and post-anchor omission** of AI decision events detectable (tamper-evidence and omission-evidence), independently verifiable by third parties.

#### 4.1.2 Requirements

| Req ID   | Requirement                                                                                                                                                                                                                                                                                                                                                                  | Level  |
| -------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ |
| INT-001  | All events MUST be canonicalized per RFC 8785 prior to hashing                                                                                                                                                                                                                                                                                                                | MUST   |
| INT-002  | Each event MUST have a unique identifier (UUID v7 recommended)                                                                                                                                                                                                                                                                                                                | MUST   |
| INT-003  | Every event MUST carry an EventHash computed over its canonicalized form using an approved hash algorithm (SHA-256 or stronger)                                                                                                                                                                                                                                               | MUST   |
| INT-004  | VAP-level event sequencing MUST be cryptographically verifiable (**Cryptographic Sequence Verifiability**). This MAY be achieved through a profile-defined combination of: (a) per-event hash chaining (PrevHash), (b) Merkle inclusion proofs over event batches (RFC 6962), (c) external anchoring of batch roots, or (d) equivalent mechanisms providing tamper-evidence and ordering properties of at least equal strength. Profiles MUST specify which mechanisms are mandatory at each conformance level and MUST document the resulting detection latency (real-time vs. batch-time) | MUST   |
| INT-004a | Per-event hash chaining (PrevHash) is an OPTIONAL local integrity mechanism at the framework level. Profiles MAY require it (e.g., for real-time tamper detection in HFT or safety-critical control loops). Profiles for domains with regulator-familiar chain-of-custody expectations SHOULD recommend it                                                                       | OPTIONAL |
| INT-005  | Non-repudiation SHOULD be achieved via digital signatures or TEE signatures (elevation to MUST is deferred; see VSO-VAP-CHANGE-001 Annex C.2)                                                                                                                                                                                                                                  | SHOULD |
| INT-006  | Merkle batching and external anchoring of signed roots is REQUIRED at **all** conformance levels, including VAP-Core. Anchoring frequency, acceptable anchor target classes, and proof depth are delegated to profiles and conformance levels. Lightweight or delegated anchoring mechanisms (e.g., public timestamping services) are explicitly acceptable at the lowest conformance levels | MUST   |
| INT-007  | Implementations MUST document an **anchor continuity plan**: (a) at least one designated fallback anchor target of an acceptable class; (b) a failover procedure with a maximum migration window (profile-defined; 30 days RECOMMENDED as the framework default); (c) retention of local copies of all AnchorRecords sufficient to verify historical anchors if the original target becomes unavailable. Temporary outages MUST be handled by queueing with retry; anchor gaps exceeding 2× the profile-defined anchoring interval MUST be recorded as an error-class event | MUST   |
| INT-008  | **Completeness Invariant:** a third party MUST be able to verify, for any anchored batch, that no events within the batch's declared scope were omitted after anchoring (omission / split-view detection). Each AnchorRecord MUST bind, at minimum: event count, first/last event identifiers, and the policy identifier under which the batch was produced                       | MUST   |
| INT-009  | Any recovery operation that alters the effective event sequence (SKIP, REBUILD, MERGE, CHECKPOINT, or profile-defined equivalents) MUST be **bounded** (profiles MUST define quantitative limits per operation type and conformance level), **recorded** (logged as a chained/anchored event referencing the break point and validation evidence), and **authorized** (recovery beyond profile-defined bounds MUST require an Emergency Override with explicit, recorded approval by an identified human actor, flagged in conformance reporting). Recovery events MUST NOT be filtered from anchor batches | MUST (when used) |

> **Completeness scope note (normative):** Completeness is verifiable **only at anchor time and at batch granularity**. Profiles MUST state the completeness window implied by their anchoring frequency (e.g., a 24-hour anchoring interval provides batch-level completeness, with gaps possible within the window) and MUST require disclosure of this limitation when evidence is presented to authorities.

> **[WD-02, WD-10] INT-008 as written.** INT-008 says each AnchorRecord MUST "bind" the count, the first and last event identifiers and the policy identifier, and refers to the batch's "declared scope". v1.2 defines neither term, and §7.5 does not say which bytes the AnchorRecord signature covers. An implementation that signs the Merkle root alone meets the letter of §7.5, and its count, range and policy members can then be changed without invalidating the signature. Candidate text is in §1.5 (terms) and §7.5.1. INT-008 itself is not reworded by this draft.

#### 4.1.3 Sequence Verifiability Mechanisms

**Mechanism A — Per-event hash chaining (OPTIONAL, profile-mandatable):**

```
Event_n = {
    Header,
    Payload,
    Security: {
        event_hash: H(canonical(Header) || canonical(Payload) || prev_hash),
        prev_hash: Event_(n-1).event_hash,    // OPTIONAL (INT-004a)
        signature: Sign(event_hash, private_key)
    }
}
```

**Hash Chain Validation Algorithm (normative when PrevHash is in use):**

```
Algorithm: VAP Hash Chain Validation
Input: Sequence of events E₁, E₂, ..., Eₙ
Output: VALID or INVALID with error location

1: h ← GENESIS_HASH
2: for i = 1 to n do
3:     if Eᵢ.prev_hash ≠ h then
4:         return INVALID: Chain break at event i
5:     end if
6:     h' ← H(canonical(Eᵢ.Header) || canonical(Eᵢ.Payload) || h)
7:     if h' ≠ Eᵢ.event_hash then
8:         return INVALID: Hash mismatch at event i
9:     end if
10:    h ← h'
11: end for
12: return VALID
```

**Mechanism B — Merkle inclusion + external anchor (REQUIRED at all levels):**

```
Algorithm: VAP Batch Verification
Input: Event E, audit path P, AnchorRecord A, anchor target T
Output: VALID or INVALID

1: leaf ← H(0x00 || canonical(E))
2: root ← FoldAuditPath(leaf, P)            // RFC 6962 path computation
3: if root ≠ A.merkle_root then return INVALID: Inclusion failure
4: if !VerifySignature(A) then return INVALID: Anchor signature failure
5: if !VerifyExternal(A, T) then return INVALID: External anchor mismatch
6: if !CheckCompleteness(A) then return INVALID: Count/range/policy binding failure
7: return VALID
```

When PrevHash is present, verifiers SHOULD execute both mechanisms; a failure in either is a verification failure.

> **[WD-01] Candidate: three result values.** Both algorithms above return only `VALID` or `INVALID`. A check that could not be performed (a missing audit path, a pending anchor, a key that is not established) then has to be reported either as a mismatch or as a pass. The candidate below would add a third value and replace the Mechanism B algorithm. It does not change any event, field, wire format or conformance level, and it is a change to what verifiers report, not to what producers write.

**▼ Candidate text WD-01 — P1 rev 0.2 §§2–3, headings renumbered (not adopted)**

##### P1 §2 Proposed result values

| Result | Meaning |
| --- | --- |
| `VALID` | Every required check was performed and matched. |
| `INVALID` | At least one required check was performed and did not match: a chain break, a hash or inclusion mismatch, a signature that fails against an established key, an anchor that commits to a different value, or a violated count, range or policy binding (INT-008). |
| `INDETERMINATE` | No required check returned `INVALID`, but at least one could not be performed with the material and trust information available. |

Precedence when combining checks: `INVALID` over `INDETERMINATE` over `VALID`.

`INDETERMINATE` is not a pass. It records that the question is open, and it can become `VALID` or
`INVALID` when the missing material or trust information becomes available.

The meanings follow the status indications of ETSI EN 319 102-1 for signature validation, clause 5.1:
TOTAL-PASSED, TOTAL-FAILED, and INDETERMINATE, where "the results of the performed checks do not allow
to ascertain" either of the other two. (Checked against Draft ETSI EN 319 102-1 V1.2.3, 2021-07; confirm
against the current published version before adoption.) The name `INDETERMINATE` is chosen over
`UNVERIFIABLE` to match that standard and the
[declared-scope proposal](../declared-scope-precommit/README.md), section 6, which already reports
cryptographic integrity as Verified, Failed or Indeterminate.

##### P1 §3 Proposed requirements

1. A verifier MUST return one of `VALID`, `INVALID` or `INDETERMINATE` for each required check and for
   the overall result, with the name of each check and a reason for every non-`VALID` result.
2. A verifier MUST NOT report `VALID` for a check it did not perform. A check that was skipped because
   its input was absent is `INDETERMINATE`.
3. A verifier MUST report `INVALID` only on a demonstrated mismatch. Absence of material, an unreachable
   or pending anchor, an unestablished key and an unsupported algorithm are `INDETERMINATE`.
4. A conformance claim, certification test or Evidence Pack review that requires verification MUST treat
   `INDETERMINATE` as not verified.
5. A verifier that claims to check INT-008 MUST report the count, range and policy bindings as a separate
   check. If they cannot be resolved, that check is `INDETERMINATE`, never `VALID`.
6. Missing input for one check MUST NOT cause an overall `INDETERMINATE` return before other
   independently executable required checks have been evaluated. Aggregate their results only after
   those checks have completed, retaining any demonstrated `INVALID` result.

###### Revised Mechanism B (proposed text)

```
Algorithm: VAP Batch Verification
Input: Event E, audit path P, AnchorRecord A, anchor target T, verifier policy V
Output: VALID, INVALID or INDETERMINATE, with the result and reason of each check

1: inclusion, signature, external, completeness ← INDETERMINATE: anchor record missing
2: if A is present then
3:     if E is absent or P is absent then
4:         inclusion ← INDETERMINATE: event or audit path missing
5:     else
6:         inclusion ← VerifyInclusion(E, P, A, V)
7:     signature ← VerifySignature(A, V)          // independent of E and P
8:     external ← VerifyExternal(A, T, V)         // independent of E and P
9:     completeness ← CheckCompleteness(A)        // independent of the event's audit path
10: return Combine(inclusion, signature, external, completeness)
    // INVALID if any is INVALID; otherwise INDETERMINATE if any is INDETERMINATE; otherwise VALID
```

`VerifyInclusion` applies the existing proposed leaf/path computation
(`leaf = H(0x00 || canonical(E))`, `root = FoldAuditPath(leaf, P)`) and compares the computed root
with `A.merkle_root`, when the required input, algorithm and path interpretation are available.
Unsupported algorithms or unresolved prerequisites produce `INDETERMINATE`, not a silent pass.
This control-flow correction does not adopt or revise a profile's leaf encoding or proof format.

Each helper returns a result and, for a non-`VALID` result, a reason. `VerifySignature` returns
`INDETERMINATE` when the key is not established or the algorithm is unsupported; a signature
mismatch against an established key is `INVALID`. `VerifyExternal` reports `INVALID` for a
verified commitment to a different value, and `INDETERMINATE` for absent or pending proof, an
unreachable target, or a target not accepted by V. `CheckCompleteness` reports `INDETERMINATE`
when the count, range or policy binding cannot be resolved. Missing prerequisites affect only
checks that depend on them; available independent checks still run.

Presence is not a truthiness test: `P = []` is a supplied audit path, not an absent one. An empty
path can verify a single-leaf tree when the remaining tree context and root are consistent.
It must not automatically produce either `INDETERMINATE` or `VALID`.

###### Control-flow regression examples (informative)

These examples describe scheduling and aggregation, not cryptographic test vectors or evidence
of independent reproduction. `VALID` entries assume the corresponding check actually ran and matched.

| Supplied material / observation | Inclusion | Signature | External | Completeness | Overall |
| --- | --- | --- | --- | --- | --- |
| P absent; A present; signature mismatch against an established key; other checks match | INDETERMINATE | INVALID | VALID | VALID | INVALID |
| P absent; A present; all independently executable checks match | INDETERMINATE | VALID | VALID | VALID | INDETERMINATE |
| A absent | INDETERMINATE | INDETERMINATE | INDETERMINATE | INDETERMINATE | INDETERMINATE |
| P is an empty supplied path; consistent single-leaf tree; all checks match | VALID | VALID | VALID | VALID | VALID |
| E absent; A present; external commitment demonstrably differs; other checks match | INDETERMINATE | VALID | INVALID | VALID | INVALID |

###### Hash chain validation

The chain algorithm keeps its `INVALID` cases. Two `INDETERMINATE` cases are added: the hash algorithm
named by the events is not supported, and the verified segment does not start at genesis and the hash of
the event before it was not supplied (the first link cannot be checked). A gap inside the supplied
sequence remains `INVALID` for that sequence; whether events were withheld or never written is a
separate question that this result does not answer.

###### Reason codes (informative, provisional)

`MISSING_AUDIT_PATH`, `MISSING_ANCHOR_RECORD`, `MISSING_ANCHOR_PROOF`, `ANCHOR_PENDING`,
`ANCHOR_TARGET_UNREACHABLE`, `ANCHOR_TARGET_NOT_ACCEPTED`, `KEY_NOT_ESTABLISHED`,
`ALGORITHM_UNSUPPORTED`, `PRIOR_HASH_MISSING`, `BINDING_UNRESOLVED`. These names are proposals for
discussion. They are not registered identifiers.

**▲ End of candidate text WD-01**

> **[WD-01] Open questions recorded in P1 §5:** whether VCP and the other profiles adopt the same values, and in which version; whether certification suites need an `INDETERMINATE` fixture per reason code; how long a pending anchor may stay `INDETERMINATE` before a profile treats it as a failure of the producer's anchoring obligation; and whether VSO's editorial verdicts for incident verification are renamed. The reference to ETSI EN 319 102-1 in P1 §2 was checked against a 2021 draft and is to be confirmed against the current published version before adoption.

#### 4.1.4 Merkle Tree Anchoring

Merkle Tree construction conforming to RFC 6962 (Certificate Transparency) is **REQUIRED**:

```
Leaf(D) = H(0x00 || D)         // Leaf node
Node(L, R) = H(0x01 || L || R) // Internal node
```

**Domain Separation (0x00/0x01 prefix) is REQUIRED to prevent second preimage attacks.**

Each batch closure MUST produce a signed **AnchorRecord** (§7.5) bound to an external anchor target. Acceptable anchor target classes (profiles select per conformance level): RFC 3161 Time-Stamp Authority; RFC 6962-class public transparency log; public blockchain; SCITT-conformant transparency service (§11.3); delegated/aggregated public timestamping services (lowest levels).

#### 4.1.5 Cryptographic Algorithm Support

| Algorithm        | Type      | Status         | Post-Quantum Safe           |
| ---------------- | --------- | -------------- | --------------------------- |
| **SHA-256**      | Hash      | DEFAULT        | Partial (128-bit effective) |
| SHA3-256         | Hash      | SUPPORTED      | Partial                     |
| BLAKE3           | Hash      | SUPPORTED      | Partial                     |
| **Ed25519**      | Signature | DEFAULT        | No                          |
| ECDSA secp256k1  | Signature | SUPPORTED      | No                          |
| RSA-2048         | Signature | **DEPRECATED** (removal planned in VAP v2.0) | No |
| **ML-DSA (FIPS 204)** (formerly DILITHIUM2) | Signature | **EXPERIMENTAL** | Yes |
| **FN-DSA (FIPS 206, draft)** (formerly FALCON-512) | Signature | **EXPERIMENTAL** | Yes |

**Status semantics:** DEFAULT/SUPPORTED algorithms are eligible for conformance claims. EXPERIMENTAL algorithms are approved for testing and hybrid deployments (§6.2.2) and are not certification requirements. DEPRECATED algorithms MUST NOT be used for new deployments and will be removed in the indicated version.

**Crypto Agility Requirement:** All VAP-conformant implementations MUST include fields identifying the hash and signature algorithms in use, and MUST enable future algorithm migration.

#### 4.1.6 Recovery Operations (informative summary)

INT-009 generalizes profile experience (VCP-RECOVERY): recovery is a legitimate operational need and a potential laundering vector. The framework therefore constrains *how* recovery happens (bounded, recorded, authorized) and leaves *limits* to profiles. Unbounded or unrecorded recovery is non-conformant at every level.

#### 4.1.7 Completeness Invariant (informative summary)

Tamper-evidence answers "were these records altered?"; the Completeness Invariant answers "are these all the records?". Both are required for evidentiary credibility. The invariant is enforced through AnchorRecord bindings (count, range, policy) and external anchoring, which together make post-anchor omission and split-view presentations detectable by any verifier holding the anchor.

> **[WD-02] Known issue (recorded 4 December 2026, register R1).** §7.5 carries no reference to an earlier AnchorRecord and no position in a sequence, so the statement above about split-view presentation depends on properties of the anchor target that v1.2 does not require. The linkage candidate in §7.5.1 addresses consecutive records of one stream. It does not reveal a second record at a position the verifier is never shown, or a withheld last record. The wording of this section is not changed by this draft.

---

### 4.2 Provenance Layer

#### 4.2.1 Purpose

Records AI decision lineage in structured form: who acted, what they received, under what conditions, what they referenced, and what they produced.

#### 4.2.2 Abstract Data Model

```json
{
  "provenance": {
    "actor": {
      "type": "enum",           // AI_MODEL, HUMAN, EXTERNAL_AGENT, HYBRID
      "identifier": "string",
      "version": "string",      // Version info (for AI_MODEL)
      "hash": "string"          // Model parameter hash (for AI_MODEL)
    },
    "input": {
      "sources": ["array"],
      "timestamp": "int64",
      "hash": "string"
    },
    "context": {
      "parameters": "object",
      "constraints": "object",
      "environment": "object"
    },
    "action": {
      "type": "string",
      "decision": "object",
      "confidence": "string",   // 0.0–1.0, string-encoded (§7.2)
      "explainability": {
        "method": "enum",       // SHAP, LIME, GRADCAM, RULE_TRACE, NONE
        "factors": ["array"]
      }
    },
    "outcome": {
      "result": "object",
      "timestamp": "int64",
      "status": "enum"          // SUCCESS, FAILURE, PARTIAL, PENDING
    }
  }
}
```

> **[WD-09] Candidate: origin of a record.** `actor` and `input.sources` do not say how the recorded content came to the producer. The candidate reserves an OPTIONAL indication. It proposes no field name or encoding and adds no producer obligation.

**▼ Candidate text WD-09 — P11 rev 0.1 §2.5 (F7) (not adopted)**

**Candidate reservation in §4.2.2.** Reserve an OPTIONAL indication, per record, of how the recorded content
came to the producer:

- stated by the actor being recorded;
- observed by a component outside that actor's control;
- a counterparty record under TRC-005;
- imported from a party with which there was no prior arrangement;
- derived from other records;
- synthetic test data.

A signed indication of origin does not establish the observer's independence or the truth of what was
observed. No field name or encoding is proposed here.

**Open points.** The evidence needed to substantiate each class, the treatment of an unsupported claim (it
stays unresolved), and whether this belongs in the framework or in profiles (register F7).

**▲ End of candidate text WD-09**

#### 4.2.3 Domain Profile Mapping

| VAP Abstract | VCP (Finance)         | CAP (Content)              | CPP (Capture)            | DVP (Automotive)            | MAP (Medical)            | PAP (Public)            |
| ------------ | --------------------- | -------------------------- | ------------------------ | --------------------------- | ------------------------ | ----------------------- |
| actor        | Algorithm/Trader      | GenModel/Creator           | CaptureDevice/Operator   | AutonomousSystem/Driver     | DiagnosticAI/Physician   | ScoringAI/Officer       |
| input        | MarketData/Signals    | SourceAssets/Prompts       | SensorFrame/Geo/Time     | SensorData/LIDAR/Camera     | PatientData/Imaging      | ApplicationData/Records |
| context      | RiskParameters/Limits | LicenseTerms/ModelConfig   | DeviceState/Calibration  | EnvironmentConditions/Route | ClinicalProtocol/History | PolicyRules/Guidelines  |
| action       | TradeSignal/Order     | Generation/Transformation  | Capture/Attestation      | PathPlanning/Control        | Diagnosis/TreatmentPlan  | Decision/Recommendation |
| outcome      | Execution/Fill        | Export/Publication         | MediaArtifact/Proof      | VehicleState/Maneuver       | PatientOutcome/Response  | Determination/Appeal    |

---

### 4.3 Traceability Layer

#### 4.3.1 Purpose

Enables reconstruction of decision chains in both temporal sequence and causal structure — within a single party's records and, where used, across parties.

#### 4.3.2 Requirements

| Req ID  | Requirement                                                             | Level  |
| ------- | ----------------------------------------------------------------------- | ------ |
| TRC-001 | MUST be capable of expressing causal relationships between events       | MUST   |
| TRC-002 | MUST be capable of grouping related events via trace_id                 | MUST   |
| TRC-003 | SHOULD be capable of reconstructing system state at any point in time   | SHOULD |
| TRC-004 | SHOULD provide query capabilities supporting root cause analysis (RCA)  | SHOULD |
| TRC-005 | Profiles MAY define a **Cross-Party Provenance (XREF)** mechanism whereby two or more parties independently log corresponding events sharing a `cross_reference_id` (UUID v4/v7) and a shared event key with declared matching tolerance. When used: each party MUST anchor independently; party roles MUST be declared (INITIATOR / COUNTERPARTY / OBSERVER); reconciliation status and discrepancy severity MUST follow the common enums (PENDING / MATCHED / DISCREPANCY / TIMEOUT; INFO / WARNING / CRITICAL); multi-actor chains (>2 parties) MUST define ordering and reference rules | OPTIONAL (MUST-level when used) |

> **XREF detection statement:** absent collusion of all participating parties **and** compromise of their independent anchors, unilateral omission or modification is detectable. Missing counterparty records are themselves evidence.

Cross-domain instantiations (informative): trader↔broker (VCP); creator↔platform (CAP); capture device↔verification service (CPP); hospital↔AI vendor (MAP); agency↔independent auditor with OBSERVER role (PAP); OEM↔fleet operator (DVP).

#### 4.3.3 Causal Chain Model

```
┌─────────┐     ┌─────────┐     ┌─────────┐     ┌─────────┐
│ Input   │────▶│ Action  │────▶│ Outcome │────▶│ Impact  │
│ Event   │     │ Event   │     │ Event   │     │ Event   │
└─────────┘     └─────────┘     └─────────┘     └─────────┘
     │               │               │               │
     └───────────────┴───────────────┴───────────────┘
                          │
                    [trace_id: common]
```

#### 4.3.4 Domain-Specific Causal Chains

**Finance (VCP):** Signal Generated (SIG) → Order Sent (ORD) → Acknowledged (ACK) → Executed (EXE) → Position Closed (CLS)

**Content (CAP):** Ingestion → Training/Configuration → Generation → Transformation → Export/Publication

**Capture (CPP):** Sensor Capture → Device Attestation → Proof Generation → Registration → Verification

**Automotive (DVP):** Sensor Input → Perception → Path Planning → Control Command → Vehicle State

**Medical (MAP):** Patient Data → Analysis → Diagnosis → Treatment Plan → Outcome

**Public (PAP):** Application → Evaluation → Scoring → Decision → Notification → Appeal

---

### 4.4 Accountability Layer

#### 4.4.1 Purpose

Enables identification of responsible parties in AI-involved decisions.

#### 4.4.2 Actor Types

| Actor Type                 | Description          | Example                   |
| -------------------------- | -------------------- | ------------------------- |
| **MODEL_DEVELOPER**        | AI model developer   | Machine learning engineer |
| **AI_PROVIDER**            | AI system provider   | SaaS vendor               |
| **OPERATOR**               | Operator             | Trader, driver, physician |
| **DATA_VENDOR**            | Data provider        | Market data vendor        |
| **FINAL_DECISION_MAKER**   | Final decision maker | Risk manager              |

#### 4.4.3 Responsibility Schema

```json
{
  "accountability": {
    "operator_id": "string",
    "last_approval_by": "string",
    "approval_timestamp": "int64",
    "delegation_chain": [
      {
        "delegator": "string",
        "delegatee": "string",
        "scope": "string",
        "valid_from": "int64",
        "valid_until": "int64"
      }
    ],
    "override_history": [
      {
        "original_action": "object",
        "override_action": "object",
        "override_by": "string",
        "reason": "string",
        "timestamp": "int64"
      }
    ]
  }
}
```

#### 4.4.4 Human Oversight Requirements

This section identifies the records relevant to human oversight (for example, under EU AI Act Article 14). VAP and its profiles define the records in which oversight actions taken by human actors on the recorded AI system are captured; VAP does not itself provide monitoring, intervention, or override capability. Per §1.6, the table below identifies records and is not a compliance determination.

| Oversight aspect                       | VAP record                                           |
| -------------------------------------- | ---------------------------------------------------- |
| Attribution to an identified operator  | operator_id field                                    |
| Interventions                          | Profile-defined intervention events, where the applicable profile defines them; the framework defines none |
| Overrides                              | override_history recording (§4.4.3); profile-defined override events (for example, `OVERRIDE` in MAP v0.1.2 §6.1) |
| Bounded recovery                       | INT-009 Emergency Override with recorded approval (v1.2) |

---

### 4.5 Domain Profiles Layer

#### 4.5.1 Purpose

Defines domain-specific extensions on top of VAP common layers. **One Core, Many Profiles** — profiles extend the Shared Assurance Core but never replace it.

#### 4.5.2 Profile Registry

| Profile ID | Domain                           | Status                          | Specification         |
| ---------- | -------------------------------- | ------------------------------- | --------------------- |
| **VCP**    | Finance / Algorithmic Trading    | **v1.2 Released**               | VSO-VCP-SPEC          |
| **CAP**    | Content / Creative AI            | **v1.0 Released**               | veritaschain/cap-spec |
| **CPP**    | Capture Provenance               | **v1.4 Released**               | veritaschain/cpp-spec |
| **OAP**    | Observed Artifact Provenance     | v0.1.1 Working Draft            | VSO-VAP-OAP-001       |
| **MAP**    | Medical / Healthcare AI          | v0.1.2 Working Draft            | VSO-VAP-MAP-001       |
| **PAP**    | Public Sector / Government AI    | Partial Draft (Track B v0.2.0)  | VSO-VAP-PAP-001       |
| IAP        | Industry Accountability          | Announced                       | —                     |
| DVP        | Automotive / Autonomous Driving  | Planned                         | —                     |
| AAP        | Aviation / Air Traffic Control   | Planned                         | —                     |
| EIP        | Energy / Critical Infrastructure | Planned                         | —                     |

**Status vocabulary (normative for this registry).**

| Status | Meaning |
| --- | --- |
| **Released** | Published, version-tagged, and under change control. A version number without a corresponding tagged release is not a Released version. |
| **Release Candidate** | Feature-complete, published for final review; no further normative additions expected. |
| **Working Draft** | Published for technical discussion. Event names, field names, and invariant formulations are provisional and expected to change. Not for production conformance claims. |
| **Partial Draft** | One or more tracks drafted; no consolidated profile specification exists. |
| **Announced** / **Planned** | No specification document exists. |

A profile MUST NOT be described publicly at a status higher than its registry
row. Where a repository badge, website, or press material disagrees with this
registry, this registry prevails.

Profiles released after the publication of this specification MUST target VAP v1.2 at first release (VSO-VAP-CHANGE-001 Annex B.2).

**Profiles outside this registry.** Third-party documents that describe VAP or
propose a VAP profile without VSO change control are not VSO profiles and confer
no status under this specification, whether or not they are published as
Internet-Drafts. The registry above is the complete list of VSO profiles.

#### 4.5.3 Profile Extension Mechanism

```json
{
  "profile_extension": {
    "profile_id": "string",
    "profile_version": "string",
    "min_vap_version": "string",
    "domain_specific_modules": ["array"],
    "domain_specific_events": ["array"],
    "domain_specific_constraints": {
      "timestamp_precision": "enum",
      "clock_sync_requirement": "enum",
      "sequence_mechanism_matrix": "object",   // per conformance level (INT-004)
      "anchoring_policy": "object",            // frequency, target classes, proof depth (INT-006)
      "recovery_bounds": "object"              // per operation type (INT-009)
    },
    "capabilities": [                          // cross-cutting capabilities in use (§4.6)
      { "capability_id": "string", "capability_version": "string" }
    ]
  }
}
```

`capabilities` is OPTIONAL and defaults to the empty array. Verifiers
encountering an unknown `capability_id` MUST fail gracefully (ignore-unknown,
§10.4), not reject the event.

### 4.6 Cross-Cutting Capabilities

#### 4.6.1 Purpose

Some evidence requirements are not bounded to a domain. Delegated authority is
exercised by an OS assistant, a SaaS workflow agent, a trading agent, and a
clinical documentation agent alike; self-modification is performed by finance,
content, and medical AI alike. Such requirements are defined **once, at the
Shared Assurance Core**, and are inherited by every profile that invokes them —
the same consolidation principle applied to the Completeness Invariant, external
anchoring, ERASURE, bounded RECOVERY, Policy Identification, XREF, and Evidence
Packs in v1.2.

A cross-cutting capability is **not** a domain profile. It declares no domain,
occupies no row in the §4.5.2 registry, defines no conformance tiers of its own
that could compete with a profile's, and may be composed with any profile.

#### 4.6.2 Capability Registry

| Capability ID | Common Name | Scope | Status | Specification |
| ------------- | ----------- | ----- | ------ | ------------- |
| **DAP** | VAP-AGENT | Delegated Access Provenance — agent access, tool invocation, action, and data transfer under delegated authority from a principal | v0.1.0 Working Draft | VSO-VAP-DAP-001 |
| **SMP** | VAP-SLEEP | Self-Modification Provenance — post-deployment parameter update, memory consolidation, synthetic rehearsal data, and production-version promotion | v0.2.0 Working Draft | VSO-VAP-SMP-SPEC-001 |

The status vocabulary of §4.5.2 applies unchanged.

> **[WD-12] Status note.** The Working Draft texts of both capabilities are published in `capabilities/`: DAP 0.1.0 Draft 4 (SHA-256 `15e507161c40f9be977cf0de389ef3ab0ab54f579c0ac24d71bd2f649d0dac45`) and SMP 0.2.0 Draft 2 (SHA-256 `12035658ff4859d17e8e6fa7a7b6ea146414c6109a7127e2858a3f5c4e54e248`). Both remain Working Drafts. Neither has an implementation or a conformance test suite, and publication changed no registry entry.

#### 4.6.3 Composition Rules

1. A deployment MAY invoke zero or more capabilities alongside exactly one
   domain profile, and MUST declare each invoked capability in
   `profile_extension.capabilities` (§4.5.3).
2. Capabilities inherit the Shared Assurance Core directly (§4.1–§4.4). They
   MUST NOT redefine framework-level events, and MUST emit the framework
   **ERASURE** event (§6.3, §7.4) where they perform crypto-shredding of
   committed items.
3. Where a capability and a domain profile both constrain the same event class,
   **the stricter constraint applies**. Neither may relax a framework MUST.
4. A capability MUST NOT define conformance level names that collide with those
   of a domain profile. (SMP v0.2.0 renamed its levels to SMP-Core /
   SMP-Standard / SMP-Full for this reason.)
5. Capabilities are versioned independently of VAP and of any profile; §10.4
   applies to them unchanged.

#### 4.6.4 Relationship to Domain Profiles

Domain profiles SHOULD state, in their VAP alignment statement, which
capabilities they expect to be composed with and what the composition means in
that domain. Examples already recorded in profile drafts: MAP composes with SMP
for post-market model updates and with DAP for clinical documentation agents;
OAP composes with DAP where the observation is performed by an autonomous agent.

---

## 5. Domain Profiles

### 5.1 VCP: Finance Profile

**Status:** v1.2 Released (specification GA, 2026-07-06; tag `v1.2.0`)
**Document:** VSO-VCP-SPEC (v1.2 incorporates VSO-SPEC-CHANGE-001 as a normative annex)

Released / GA identifies specification publication, not implementation production readiness. The integrity alignment and conformance status in §10.4 are unchanged.

#### 5.1.1 Overview

VCP (VeritasChain Protocol) is the financial domain profile of VAP, standardizing audit trails for algorithmic trading and AI-driven trading systems. **VCP is the first implementation profile of the VAP family.** Its VAP v1.2 integrity alignment is under review; full conformance has not been established, and the clause-level mapping remains outstanding (§10.4). Its historical role does not establish the correctness of its mechanisms or conformance to the framework.

#### 5.1.2 Domain-Specific Modules

| Module           | Purpose                      | VAP Layer Mapping                 |
| ---------------- | ---------------------------- | --------------------------------- |
| **VCP-CORE**     | Standard header and security | Integrity Layer                   |
| **VCP-TRADE**    | Trading payload              | Provenance Layer (action/outcome) |
| **VCP-GOV**      | Algorithm governance         | Provenance Layer (actor/context)  |
| **VCP-RISK**     | Risk parameter recording     | Provenance Layer (context)        |
| **VCP-PRIVACY**  | Crypto-shredding / ERASURE   | Cross-cutting (Privacy), §6.3     |
| **VCP-RECOVERY** | Bounded chain recovery       | Integrity Layer (INT-009)         |
| **VCP-XREF**     | Cross-party provenance       | Traceability Layer (TRC-005)      |
| **VCP-ANCHOR**   | Payload namespace for `SYS_ANCHOR_MIGRATION` / `SYS_ANCHOR_FAILOVER` (VCP v1.2 §3.2.3, VCP CHANGE-001 §1.4.10); not among the VCP §1.6 Core Modules | Integrity Layer (INT-007)         |

#### 5.1.3 Conformance Tiers (profile-defined)

| Tier         | Target        | Clock Sync   | Signature           | Anchor Frequency |
| ------------ | ------------- | ------------ | ------------------- | ---------------- |
| **Platinum** | HFT/Exchange  | PTPv2 (<1µs) | Ed25519 (Hardware)  | 10 minutes       |
| **Gold**     | Prop/Institutional | NTP (<1ms)   | Ed25519 (Client)    | 1 hour           |
| **Silver**   | Retail/MT4/5  | Best-effort  | Ed25519 (Delegated) | 24 hours         |

External anchoring is REQUIRED at every tier (lightweight targets acceptable at Silver), consistent with INT-006.

#### 5.1.4 Regulatory Mapping

| Regulation        | VCP Module  | Implementation             |
| ----------------- | ----------- | -------------------------- |
| EU AI Act Art. 12 | VCP-CORE    | Automated event logging    |
| EU AI Act Art. 13 | VCP-GOV     | DecisionFactors            |
| EU AI Act Art. 14 | VCP-GOV     | OperatorID, LastApprovalBy |
| MiFID II Art. 17  | VCP-GOV     | AlgoID, TestingRecordLink  |
| MiFID II RTS 25   | VCP-CORE    | ClockSyncStatus            |
| GDPR Art. 17      | VCP-PRIVACY | Crypto-shredding + ERASURE event |

Per §1.6, this mapping identifies which mechanisms produce evidence relevant to each provision; it is not a compliance determination.

> **[WD-12] Known issue (recorded 21 November 2026).** MiFID II RTS 25 (Delegated Regulation (EU) 2017/574) was repealed with effect from 2 March 2026. Business-clock synchronisation is now set by Articles 11–16 of Delegated Regulation (EU) 2025/1155 (<https://eur-lex.europa.eu/eli/reg_del/2025/1155/oj>). The row above has not been re-checked against the replacement text.

### 5.2 CAP: Content / Creative AI Profile

**Status:** v1.0 Released

CAP defines a verifiable evidence layer for AI workflows involving content and intellectual property — ingestion, training, generation, transformation, and export — so that authorship, AI-usage, and licensing disputes can be examined with cryptographically verifiable records. Applicable sectors include games, film, animation, publishing, and music.

VAP v1.2 alignment notes (per VSO-VAP-CHANGE-001 Annex B.1): content pipelines are batch-oriented, so the sequence-mechanism matrix (INT-004) is expected to designate Merkle + external anchor as primary with PrevHash optional; ERASURE supports creator-data and opt-out obligations, with `retention_exemption` used for IP-dispute litigation holds; XREF instantiates as creator ↔ platform dual logging.

### 5.3 CPP: Capture Provenance Profile

**Status:** v1.4 Released

CPP defines media capture verification — proving when, where, and by whom photographs and videos were taken — supporting evidence integrity and countering synthetic-media misinformation.

VAP v1.2 alignment notes: capture devices MAY favor PrevHash (sequential capture) plus periodic anchoring; the ERASURE legal clause is critical where subject-erasure requests conflict with evidentiary preservation (`retention_exemption`); device resource constraints inform the deferral analysis of INT-005 elevation (VSO-VAP-CHANGE-001 Annex C.2).

### 5.4 OAP: Observed Artifact Provenance

**Status:** v0.1.1 Working Draft
**Document:** VSO-VAP-OAP-001

OAP defines provenance for records of *third-party web resources observed at a
URL* — material published by someone else, retrieved over a network, and
preserved because it may later be disputed, deleted, edited, or denied. CPP and
OAP are siblings distinguished by control of the source: CPP covers capture by a
device the operator controls; OAP covers observation of material the operator
does not control and cannot re-obtain once it is removed.

VAP v1.2 alignment notes: the Completeness Invariant (INT-008) is load-bearing
in combination with OAP's ObservationScopeManifest and attempt-closure invariant
(OAP v0.1.1 §8.0 and Invariant OAP-1), because the disputed question is
characteristically *what was observed and not recorded*; the
pre-measurement-drop boundary is correspondingly explicit, since a resource
that was never retrieved leaves no evidence of its former existence;
XREF instantiates as observer ↔ archiving service; OAP composes with DAP (§4.6)
where retrieval is performed by an autonomous agent.

### 5.5 Future Profiles (Planned)

All future profiles MUST target VAP v1.2 at first release. Design constraints inherited at birth (VSO-VAP-CHANGE-001 Annex B.2):

#### 5.5.1 DVP: Automotive Profile / AAP: Aviation Profile

**Scope:** Autonomous vehicles, ADAS, drones; aviation AI. **Key Events:** SENSOR_INPUT, PERCEPTION, PATH_PLANNING, CONTROL_COMMAND, TAKEOVER_REQUEST, EMERGENCY_STOP, COLLISION_WARNING. **v1.2 consequences:** real-time tamper-detection expectations → the profile SHOULD make PrevHash MUST at upper conformance levels (explicitly permitted by INT-004a); RECOVERY bounds map to post-crash data gap-fill.

#### 5.5.2 MAP: Medical Profile

*Superseded in part: MAP now exists as a v0.1.2 Working Draft (§4.5.2). The
design constraints below are retained as the inherited-at-birth record.*

**Scope:** AI diagnostics, imaging analysis, medication support, surgical robots. **Key Events:** IMAGING_ACQUIRED, ANALYSIS_COMPLETED, DIAGNOSIS_SUGGESTED, PHYSICIAN_REVIEWED, TREATMENT_PROPOSED, PATIENT_CONSENTED. **v1.2 consequences:** the ERASURE legal clause interacts with medical-record retention statutes — `retention_exemption` semantics MUST be specified at profile level; XREF instantiates as provider ↔ AI vendor.

#### 5.5.3 PAP: Public Administration Profile

*Superseded in part: PAP Track B (Investigative-Decision Vocabulary) exists as a
v0.2.0 draft (§4.5.2). Track A (Administrative-Decision) is scoped but not
drafted, and no consolidated PAP specification exists. Any public reference to
PAP MUST disclose this.*

**Scope:** Credit scoring, welfare determination, immigration, recruitment AI. **Key Events:** APPLICATION_RECEIVED, EVALUATION_STARTED, SCORING_COMPLETED, DECISION_MADE, NOTIFICATION_SENT, APPEAL_FILED. **v1.2 consequences:** the Completeness Invariant (INT-008) is the load-bearing mechanism for appeals; the XREF OBSERVER role (regulator read-only) is the default deployment.

#### 5.5.4 EIP: Energy Infrastructure Profile

**Scope:** Grid management AI, water/telecom/gas control, nuclear monitoring. **v1.2 consequences:** the anchor continuity plan (INT-007) MUST account for air-gapped and segmented networks — profile-defined offline anchoring queue semantics.

#### 5.5.5 IAP: Industry Accountability Profile

**Scope:** Sector-specific extensions, industry-tailored governance, regulatory mappings layered on other profiles.

---

## 6. Cryptographic Requirements

### 6.1 Algorithm Requirements

#### 6.1.1 Hash Functions

| Requirement            | Specification                |
| ---------------------- | ---------------------------- |
| Minimum Security       | 128-bit effective security   |
| Default Algorithm      | SHA-256                      |
| Alternative Algorithms | SHA3-256, BLAKE3             |
| Collision Resistance   | MUST resist birthday attacks |

#### 6.1.2 Digital Signatures

| Requirement       | Specification                              |
| ----------------- | ------------------------------------------ |
| Default Algorithm | Ed25519                                    |
| Key Size          | 256-bit (Ed25519)                          |
| Signature Size    | 64 bytes (Ed25519)                         |
| Deprecated        | RSA-2048 (removal planned in VAP v2.0)     |
| Experimental (PQC)| ML-DSA (FIPS 204), FN-DSA (FIPS 206 draft) |

> **[WD-03] Candidate: Ed25519 key and signature input policy.** v1.2 names Ed25519 as the default and does not say which public keys or signature encodings a verifier accepts. RFC 8032 §5.1.7 does not require a verifier to reject small-order public keys.

**▼ Candidate text WD-03 — P12 rev 0.1 §3 (not adopted)**

**Candidate text.**

> A verifier of an Ed25519 signature MUST, before evaluating the signature equation:
>
> 1. reject a public key or a signature point R whose encoding is not canonical (the encoded y
>    coordinate is not less than 2^255 − 19, or the sign bit is set when x is zero);
> 2. reject a public key or a signature point R that is one of the eight points of small order;
> 3. reject a signature whose scalar S is not less than the group order L.
>
> A public key that fails checks 1 or 2 MUST NOT be accepted as a signer key, a trust anchor or an
> anchoring key, and a producer MUST NOT publish one. A verifier MUST NOT treat a public key as
> established because it is carried in the same input as the record it is meant to verify.
>
> These checks are additional to RFC 8032 and do not establish that a key belongs to the prime-order
> subgroup.

**Open points.**

1. The result when a supplied trust file contains a key that fails these checks. The candidate reading
   is `INVALID` for a signature under that key, because the failure is demonstrated and not a missing
   input; a reviewer may prefer a distinct reason code.
2. Cofactored versus cofactorless verification (RFC 8032 section 8.8). Implementations can disagree on a
   signature that passes the checks above. Whether the framework fixes one equation is undecided.
3. Corresponding rules for ECDSA secp256k1 (encoding, low-S) are not drafted.
4. Backend independence: the checks must be made on the decoded bytes by the verifier itself, since
   libraries differ (the demo record notes one runtime version accepting and another rejecting the same
   fixture).

**▲ End of candidate text WD-03**

> **[WD-07] Candidate: where record-signing keys are held.** v1.2 does not say where record-signing keys or anchor-submission credentials are held relative to the system being recorded. The declaration item would also be listed in §8.2.

**▼ Candidate text WD-07 — P11 rev 0.1 §2.3 (F12, first part) (not adopted)**

**Candidate addition to §6.1.2, with a declaration item in §8.2.**

> Implementations SHOULD hold record-signing keys and anchor-submission credentials in a trust boundary
> that the recorded actor, and software running with the recorded actor's privileges, cannot use or modify.
> Profiles MUST require implementations to declare whether this separation is in place. Where it is not,
> records signed after a compromise of the recorded system cannot be distinguished by signature from
> records signed before it; only batches anchored before the compromise retain an independent reference
> (INT-006).

**Open points.**

1. "Trust boundary" is not yet a checkable term. A reviewable version needs examples of what does and does
   not count (a separate host, a separate OS user, a hardware-backed key, a TEE) and what evidence supports
   the declaration.
2. The declaration is a statement by the implementer. It is itself an assertion and should be reported as
   one (see 2.5).
3. The second part of F12 — an authenticated, dated declaration of key compromise and its effect on
   records before, within and after the affected interval — needs a design for the declarer, distribution
   and freshness, and is left for a later draft.

**▲ End of candidate text WD-07**

### 6.2 Quantum Resistance

#### 6.2.1 Threat Analysis

```
Current Ed25519 Security:
- Classical Attack: O(2^128) operations
- Quantum Attack (Shor): O((log n)³) with ~2,000–4,000 logical qubits

Hash Function (SHA-256):
- Classical Preimage: O(2^256)
- Quantum Preimage (Grover): O(2^128) — Still secure
```

**Key Insight:** VAP hash-based integrity (EventHash, Merkle, anchors) is preserved even after quantum attacks on signatures.

#### 6.2.2 Migration Path

```
Phase 1 (Current):    Ed25519 + SHA-256
Phase 2 (AVAILABLE):  Hybrid dual signature — Ed25519 || ML-DSA   ← v1.2 status
Phase 3 (PQC):        ML-DSA + SHA3-256
```

**Hybrid dual-signature schema (RECOMMENDED transition mechanism):** the Security object and AnchorRecord carry OPTIONAL `pqc_signature` / `pqc_sign_algo` fields alongside the classical signature. Verifiers MUST treat the classical signature as authoritative for conformance until profiles declare otherwise; the PQC signature provides forward evidence against future signature forgery.

> **[WD-02] Known issue (recorded 5 December 2026, register R5).** Under the rule above the classical signature is authoritative and the PQC members are optional, so removal or substitution of the PQC signature may not be detectable. The signature-set candidate in §7.5.1 would replace this rule only if adopted. No algorithm is added, removed or given a date by this draft.

### 6.3 Crypto-Shredding for Privacy

#### 6.3.1 Mechanism

```
Before Key Destruction:
  Encrypted Data + Encryption Key → Original Data

After Key Destruction:
  Encrypted Data + [KEY DESTROYED] → Mathematically Unrecoverable
```

Protected fields are encrypted with a per-subject data-encryption key (DEK); destruction of the DEK renders the plaintext irrecoverable while leaving all hashes, Merkle structures, and anchors intact.

#### 6.3.2 Hash Chain / Anchor Preservation

| Component            | After Crypto-Shredding      |
| -------------------- | --------------------------- |
| EventHash / sequence structures | ✅ Intact         |
| Merkle Tree          | ✅ Intact                    |
| External Anchors     | ✅ Verifiable                |
| Cryptographic Proofs | ✅ Verifiable                |
| Original Data        | ❌ Permanently unrecoverable |

#### 6.3.3 ERASURE Event (v1.2, REQUIRED when erasure is performed)

When crypto-shredding is performed, implementations MUST record an **ERASURE event** as a new, append-only, fully sequenced and anchored event. ERASURE MUST NOT delete, rewrite, or re-hash any prior event; the original EventHash, Merkle inclusion, and external anchors of target events remain verifiable. Abstract schema: §7.4.

| Field | Requirement | Notes |
|---|---|---|
| `erasure_target_event_ids` | REQUIRED | Events whose protected fields are shredded |
| `erasure_reason` | REQUIRED | `SUBJECT_REQUEST` \| `RETENTION_EXPIRED` \| `LEGAL_ORDER` (profiles MAY extend) |
| `key_destruction_proof` | REQUIRED | Evidence of DEK destruction (e.g., HSM/KMS attestation) |
| `retention_exemption` | OPTIONAL | Legal basis where a retention duty overrides erasure |
| `operator_id` | REQUIRED | Actor authorizing the erasure |

#### 6.3.4 Legal Scope (Normative)

> Crypto-shredding **may support** erasure obligations (e.g., GDPR Art. 17), **but does not itself determine legal compliance.** Whether crypto-shredding constitutes "erasure" is jurisdiction- and case-dependent. Profiles MUST surface domain-specific tensions (e.g., audit-trail reproducibility duties in finance; medical-record retention statutes in healthcare; public-records law in government) and MUST require the `retention_exemption` field where a retention duty overrides an erasure request. Once a DEK is destroyed, the plaintext is by design not re-creatable.

---

## 7. Data Model

### 7.1 Common Event Structure

All VAP-conformant events MUST have the following structure:

```json
{
  "vap_version": "1.2",
  "profile": {
    "id": "string",
    "version": "string"
  },
  "policy": {
    "policy_id": "string",            // REQUIRED — reverse-domain naming: <reverse_domain>:<local_id>
    "conformance_level": "enum",      // REQUIRED — profile-defined level (e.g., SILVER|GOLD|PLATINUM)
    "vap_conformance": "enum",        // REQUIRED — VAP-CORE | VAP-STANDARD | VAP-FULL
    "registration_policy": {
      "issuer": "string",             // REQUIRED
      "policy_uri": "string",
      "effective_date": "int64",
      "expiration_date": "int64"
    },
    "verification_depth": {
      "sequence_mechanisms": ["enum"],     // PREV_HASH | MERKLE | EXTERNAL_ANCHOR | OTHER
      "merkle_proof_required": "boolean",      // always true in v1.2
      "external_anchor_required": "boolean"    // always true in v1.2
    }
  },
  "header": {
    "event_id": "uuid_v7",
    "trace_id": "uuid_v7",
    "cross_reference_id": "uuid",     // OPTIONAL — XREF (TRC-005)
    "timestamp_int": "int64",
    "timestamp_iso": "string",
    "timestamp_precision": "enum",
    "event_type": "string",
    "event_type_code": "uint8"
  },
  "provenance": {
    "actor": { },
    "input": { },
    "context": { },
    "action": { },
    "outcome": { }
  },
  "accountability": {
    "operator_id": "string",
    "last_approval_by": "string",
    "approval_timestamp": "int64"
  },
  "domain_payload": { },
  "security": {
    "event_hash": "string",           // REQUIRED (INT-003)
    "prev_hash": "string",            // OPTIONAL (INT-004a)
    "hash_algo": "enum",              // REQUIRED (crypto agility)
    "signature": "string",
    "sign_algo": "enum",
    "pqc_signature": "string",        // OPTIONAL (hybrid, §6.2.2)
    "pqc_sign_algo": "enum",          // OPTIONAL
    "merkle_root": "string",          // bound at batch close (INT-006)
    "merkle_index": "int32",          // bound at batch close
    "anchor_reference": "string",     // bound at batch close (AnchorRecord ID)
    "signer_id": "string"
  }
}
```

**Policy identification:** VSO does not operate a PolicyID registry; uniqueness derives from domain ownership via reverse-domain naming (e.g., `org.example.trading:eu-mifid-gold-2026`). `verification_depth.sequence_mechanisms` operationalizes INT-004: each event self-declares which sequencing mechanisms a verifier should apply.

> **[WD] Open.** The abstract schema above keeps `"vap_version": "1.2"`. The value for an event produced under a later revision, and the behaviour of a v1.2 verifier that meets it, are not assigned (§10.4).

### 7.2 Numeric Precision

**All numeric values MUST be encoded as string type.**

```json
// ✅ Correct
{ "price": "123.456789", "quantity": "1000.00" }

// ❌ Wrong
{ "price": 123.456789, "quantity": 1000 }
```

> **[WD-04] Candidate: numeric representation.** The rule above says all numeric values are strings, while §7.1 and §7.5 type several members as `int64`, `int32` or `uint8`. RFC 8785 serializes JSON numbers as IEEE 754 double precision, so an `int64` nanosecond timestamp written as a JSON number cannot be canonicalized exactly. The candidate would also apply to §7.3.

**▼ Candidate text WD-04 — P12 rev 0.1 §4 (not adopted)**

**Candidate text.**

> **Type names.** The names `int64`, `int32`, `uint8` and the like in §7.1, §7.4 and §7.5 state the
> value domain of a member. They do not state its JSON type.
>
> **Framework-defined members.** In any serialization that enters an EventHash or an AnchorRecord signed
> statement, a framework-defined member with an integer value domain MUST be a JSON string holding the
> decimal form of the integer: `0`, or a non-zero ASCII digit followed by ASCII digits, preceded by `-`
> only where the member's domain includes negative values. A plus sign, leading zeros, whitespace, a
> decimal point and an exponent MUST NOT appear. `-0` MUST NOT appear.
>
> **Profile-defined members.** A profile MUST declare, for each numeric member it defines, its value
> domain and its JSON representation. A non-integer value MUST be a string in a lexical form the profile
> specifies exactly. A JSON number MAY be used only for an integer whose declared domain lies within
> −(2^53 − 1) to 2^53 − 1.
>
> **Input a verifier does not repair.** A verifier MUST NOT canonicalize, and MUST report as `INVALID`
> for the affected record, a serialization that contains: a byte order mark; an object with duplicate
> member names; ill-formed UTF-8; a JSON number outside the range above or with a fraction or exponent
> where the member's declared representation is an integer; or a string that does not match the member's
> declared lexical form. A verifier MUST NOT normalize such input and then verify the normalized form.
> Input that exceeds a limit of the verifier itself, such as its maximum nesting depth, is
> `INDETERMINATE`, and the verifier MUST state the limit.

**Open points.**

1. **Compatibility.** This is the reading of §7.2 as written, applied to the members §7.5 types as
   `int64`. Existing serializations that write those members as JSON numbers would not satisfy it, and
   changing a member's JSON type changes hash inputs. No existing signed bytes are rewritten; each
   profile needs its own inventory and migration statement. VCP-CP-2026-004 section 5 prefers decimal
   strings for the same members and treats the change as requiring explicit approval and migration.
2. **Alternative.** Keep JSON numbers for framework integers and restrict their domain to the safe
   integer range, changing timestamp units. That keeps wire types and gives up nanosecond `int64`
   timestamps. This draft prefers strings; the choice is the reviewer's.
3. Booleans, `null` and enumerations are unaffected. Whether `timestamp_iso`, where present, must agree
   exactly with `timestamp_int` is not addressed.
4. A maximum nesting depth and a maximum input size are left to profiles. Whether the framework sets a
   floor is undecided.
5. References between records (register §5, Q-c): whether a reference such as
   `erasure_target_event_ids` should also carry the target's `event_hash` and hash algorithm, and the
   result when the target is missing. Not drafted; under P1 a missing target would be `INDETERMINATE`.

**▲ End of candidate text WD-04**

### 7.3 Canonicalization

JSON canonicalization MUST conform to RFC 8785 (JSON Canonicalization Scheme).

### 7.4 ERASURE Event (abstract schema, v1.2)

```json
{
  "header": { "event_type": "ERASURE", "...": "..." },
  "domain_payload": {
    "erasure_target_event_ids": ["uuid_v7"],
    "erasure_reason": "enum",             // SUBJECT_REQUEST | RETENTION_EXPIRED | LEGAL_ORDER | profile-defined
    "key_destruction_proof": "object",    // e.g., HSM/KMS attestation reference
    "retention_exemption": "object"       // OPTIONAL — legal basis for partial retention
  },
  "accountability": { "operator_id": "string" },
  "security": { "...": "fully sequenced and anchored like any event" }
}
```

### 7.5 AnchorRecord (abstract schema, v1.2)

```json
{
  "anchor_record_id": "uuid_v7",
  "batch": {
    "merkle_root": "string",
    "event_count": "int64",               // REQUIRED (INT-008)
    "first_event_id": "uuid_v7",          // REQUIRED (INT-008)
    "last_event_id": "uuid_v7",           // REQUIRED (INT-008)
    "policy_id": "string"                 // REQUIRED (INT-008)
  },
  "anchor_target": {
    "type": "enum",                       // TSA | TRANSPARENCY_LOG | BLOCKCHAIN | TRANSPARENCY_SERVICE | TIMESTAMP_SERVICE
    "identifier": "string",
    "proof": "object"                     // target-specific (RFC 3161 token, log proof, tx ref, COSE Receipt)
  },
  "security": {
    "signature": "string", "sign_algo": "enum",
    "pqc_signature": "string", "pqc_sign_algo": "enum",   // OPTIONAL
    "signer_id": "string"
  },
  "timestamp_int": "int64"
}
```

Implementations MUST retain local copies of all AnchorRecords (INT-007).

#### 7.5.1 One Coordinated AnchorRecord Statement (candidate — not in v1.2)

> **[WD-02] Candidate.** This subsection holds the candidate text of P13 rev 0.2, sections 3 to 7 and 9, and the checking rule of P12 rev 0.1 §2. P13 puts the questions together so that the bytes an AnchorRecord signs and commits change once. The source notes and the informative SCITT discussion of P13 are not copied; see the pinned file. P13 calls its terms working terms, not specification vocabulary. Its fifteen open points are in Appendix F. No byte layout, algorithm, identifier or date is selected. Inside the copied text, "section 3" to "section 7" correspond to (a) to (e) below, "section 8" to Appendix E and "section 9" to (g).
>
> **Recorded recommendation on order (P13 §13 item 5; not a decision).** Review this abstract text and the VCP byte contract in the same cycle; fix bytes in the profile first; make agreement of independently written implementations on shared vectors a condition of accepting those bytes; and turn the framework text into requirements after that.

**(a) The signed statement and the meaning of "bound"**

**▼ Candidate text WD-02(a) — P13 rev 0.2 §3 (not adopted)**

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

**▲ End of candidate text WD-02(a)**

**(b) The signature set**

**▼ Candidate text WD-02(b) — P13 rev 0.2 §4 (not adopted)**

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

**▲ End of candidate text WD-02(b)**

**(c) The external commitment**

**▼ Candidate text WD-02(c) — P13 rev 0.2 §5 (not adopted)**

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

**▲ End of candidate text WD-02(c)**

**(d) Linkage between batches**

**▼ Candidate text WD-02(d) — P13 rev 0.2 §6 (not adopted)**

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

**▲ End of candidate text WD-02(d)**

**(e) What the Merkle leaf covers**

**▼ Candidate text WD-02(e) — P13 rev 0.2 §7 (not adopted)**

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

**▲ End of candidate text WD-02(e)**

**(f) Checking the binding**

**▼ Candidate text WD-02(f) — P12 rev 0.1 §2, last paragraph of the candidate text (not adopted)**

> **Checking the binding.** A verifier that reports the Completeness Invariant MUST compare the bound
> `event_count`, `first_event_id` and `last_event_id` with the batch it was given, and the bound
> `policy_id` with the `policy.policy_id` of each event it was given. If the full batch was not supplied,
> the count and range checks are `INDETERMINATE`. A demonstrated difference is `INVALID`. A verifier MUST
> NOT report these checks as passed on the basis of the signature alone.

**▲ End of candidate text WD-02(f)**

**(g) Reporting**

**▼ Candidate text WD-02(g) — P13 rev 0.2 §9 (not adopted)**

**Candidate text.**

> A verifier that evaluates an AnchorRecord reports these results separately, each as a P1 value:
> existence (the commitment and an acceptable anchor proof); content binding (the Merkle root, the leaf
> rule and the events supplied); attribution (section 4); completeness (the count, range and policy
> members against the batch supplied, as in P12 §2); and linkage (section 6). A verifier MUST NOT report
> one combined result in place of these without also reporting them. Report assessed scope,
> time bound/order, policy and dependency; where relevant also report renewal continuity,
> plaintext availability (an observation, not a new verdict), and key-destruction evidence.
> Aggregate only required checks of the stated claim under P1, not optional dimensions.

**▲ End of candidate text WD-02(g)**

> **[WD-02] What these candidates would not show.** A valid signature set and a verified anchor proof show that the committed bytes existed by a certain time and were signed with certain keys. They do not show who controlled the keys, that the statement is true, or that the batch contains every event that occurred (§1.6; Appendix A, *Pre-measurement drop*). Existing AnchorRecords signed over the root alone are not rewritten; how a verifier reports them needs a migration statement per profile (P12 §2, open point 6; P13 §10, open point 9).

### 7.6 Secret Values in Records (candidate — not in v1.2)

> **[WD-06] Candidate.** §6.3 and §7.4 cover crypto-shredding of fields that were encrypted before they were committed. Nothing in v1.2 keeps a reusable secret out of a signed or anchored record.

**▼ Candidate text WD-06 — P11 rev 0.1 §2.2 (F13) (not adopted)**

**Candidate addition to §7.**

> Reusable authentication secrets — including passwords, bearer tokens, API keys, private keys, session
> cookies and recovery codes — MUST NOT appear in plaintext in any field that enters an EventHash or a
> Merkle leaf. A record that refers to a credential MUST use a non-secret identifier assigned by the
> credential's issuer. A hash of a low-entropy secret is not a non-secret identifier. ERASURE (§6.3, §7.4)
> applies only to fields that were encrypted before commitment; it does not withdraw a secret committed
> in plaintext.

**Open points.**

1. Whether the rule also covers values captured from inputs (for example a prompt or a tool result that
   happens to contain a credential), and what a producer records when it withholds such a value.
2. How a verifier reports a field that was withheld or redacted. It must not treat the absence as a
   verified statement about the content (register F13).
3. Test material must use synthetic secrets only.
4. A third party can demonstrate a violation of this rule and cannot demonstrate compliance with it.
   The [screening experiment](../../experiments/secret-value-screening/README.md) shows the limit on
   fourteen synthetic cases: a reference that is a hash of a low-entropy secret is not distinguishable
   from any other digest. Review text should state that the rule is checkable only in the negative.

**▲ End of candidate text WD-06**


---

## 8. Conformance Levels

### 8.1 Level Definitions

| Level            | Description          | Requirements                                                                                  |
| ---------------- | -------------------- | --------------------------------------------------------------------------------------------- |
| **VAP-Core**     | Minimum conformance  | Integrity Layer mandatory requirements — including INT-006 external anchoring and INT-007 anchor continuity plan |
| **VAP-Standard** | Standard conformance | Core + Provenance + Traceability                                                              |
| **VAP-Full**     | Full conformance     | Standard + Accountability + Profile Extensions + (when used) ERASURE, RECOVERY, and XREF conformance |

There is no anchorless conformance level. A producer-trusting integrity claim is not a VAP claim.

### 8.2 Mechanism Declaration

Profiles MUST publish a **sequence-mechanism matrix** declaring, per profile conformance level: which INT-004 mechanisms are mandatory; anchoring frequency and acceptable anchor target classes; and resulting detection latency. Events self-declare the applicable matrix via `policy.verification_depth` (§7.1).

> **[WD-07] Candidate.** The key-custody candidate in §6.1.2 would add one declaration item here: whether record-signing keys and anchor-submission credentials are held outside the reach of the recorded actor. The declaration is a statement by the implementer and would be reported as one.
>
> **Known issue (recorded 13 November 2026).** No profile publishes a document identified as the sequence-mechanism matrix this section requires.

### 8.3 Certification Program

| Certification     | Level    | Requirements                             |
| ----------------- | -------- | ---------------------------------------- |
| **VAP-Ready**     | Core     | Basic test suite pass                    |
| **VAP-Compliant** | Standard | Standard test suite pass + audit         |
| **VAP-Certified** | Full     | Full test suite pass + third-party audit |

VSO defines requirements. The scheme requires that audits be performed and certificates issued by Conformity Assessment Bodies (CABs) that are independent of the scheme owner, not by VSO (§10.1). The CAB registry does not currently meet that requirement: the only registered CAB is VeritasChain Co., Ltd., which operates VSO and is not independent of the scheme owner (ERRATA, 2026-10-21 JST). Migration deadlines for v1.1 conformance claims are defined in VSO-VAP-CHANGE-001 §5.

---

## 9. Implementation Guidelines

### 9.1 Sidecar Pattern

Non-invasive integration with existing systems is recommended:

```
┌─────────────────────────────────────────────────┐
│                Existing System                   │
│                                                  │
└──────────────────────┬───────────────────────────┘
                       │ Events
                       ▼
┌──────────────────────────────────────────────────┐
│              VAP Sidecar Process                  │
│  Event Capture → Sequence Builder → Merkle Anchor │
└──────────────────────────────────────────────────┘
```

### 9.2 Integration Patterns

| Pattern        | Use Case                    | Complexity |
| -------------- | --------------------------- | ---------- |
| **Sidecar**    | Legacy system integration   | Low        |
| **SDK**        | New application development | Medium     |
| **Middleware** | Enterprise gateway          | High       |
| **Native**     | Ground-up implementation    | Very High  |

### 9.3 Evidence Pack (v1.2, RECOMMENDED)

Profiles SHOULD define an **Evidence Pack**: a portable, self-verifying bundle containing events, audit paths, AnchorRecords, external anchor proofs and/or receipts, public keys, and applicable policy documents — sufficient for an offline third party to execute the verification procedures of §4.1.3 without access to the producing system. The Evidence Pack format is profile-defined in v1.2; a common container format is a candidate for VAP v1.3 (see VSO-VAP-CHANGE-001 Annex C).

> **[WD-08] Candidate informative note.** No common container format is proposed in this working draft, and no text for one exists. The note below would be added here. Making it more than a note depends on that container (P11 §2.4, open point 3).

**▼ Candidate text WD-08 — P11 rev 0.1 §2.4 (F9) (not adopted)**

**Candidate informative note for §9.3.**

> A verification result under §4.1.3 concerns the records presented. It does not answer whether the
> recorded act was authorized, whether what was executed matches what was approved, or what state was
> observed and from where. A report on an Evidence Pack SHOULD state each of these separately and SHOULD
> mark each as not assessed where the pack carries no evidence for it. Acceptance of a credential or a
> valid signature is not evidence of authorization. Absence of a record is not evidence that an act did
> not occur.

**Open points.**

1. Five existing experiments make the same separation under different names (wallet authorization, payment
   API, cloud credential, the incident evidence assessor, and the two result dimensions of the
   declared-scope draft). A single vocabulary has not been chosen.
2. P1 reserves `VALID`, `INVALID` and `INDETERMINATE` for record verification. Results for the other
   questions need different words so that a cryptographic pass is not read as an answer to them.
3. Making this more than a note depends on the common Evidence Pack container deferred in CHANGE-001
   Annex C.

**▲ End of candidate text WD-08**


---

## 10. Governance and Standardization

### 10.1 VSO Structure

```
VeritasChain Standards Organization (VSO)
├── Technical Committee
│   ├── Core Working Group (VAP Framework)
│   ├── Finance Working Group (VCP)
│   ├── Content Working Group (CAP)
│   ├── Capture Working Group (CPP)
│   ├── Automotive Working Group (DVP)
│   ├── Medical Working Group (MAP)
│   └── Public Sector Working Group (PAP)
├── Certification Authority Liaison
│   └── Conformance Testing (CAB independence is required; registry note below)
└── Advisory Board
    ├── Industry Representatives
    └── Regulatory Liaisons
```

VSO develops and maintains specifications and defines conformance requirements. The scheme requires that VSO not perform audits or issue certifications, and that any CAB that does so be independent of the scheme owner. VSO aims for vendor neutrality through public procedures and conflict-of-interest management (VSO Non-Endorsement Policy). VSO is operated by VeritasChain Co., Ltd.

**Current registry (confirmed 2026-10-21 JST).** The CAB registry at <https://veritaschain.org/certified/cab/> lists one CAB: VeritasChain Co., Ltd. That company operates VSO and is not independent of the scheme owner. No independent CAB is registered. This registry fact does not relax technical independent verification of evidence, independent external anchoring, or the institutional-independence requirement stated above.

### 10.2 Standardization Roadmap

| Phase       | Timeline   | Activities                                                         | Status |
| ----------- | ---------- | ------------------------------------------------------------------ | ------ |
| **Phase 1** | 2025       | VCP v1.0/v1.1 Release, VAP Framework v1.0/v1.1                     | Done   |
| **Phase 2** | 2026 Q1    | IETF Internet-Drafts submitted (draft-kamimura-vap-framework, draft-kamimura-scitt-vcp); CAP v1.0, CPP v1.0; ITU-T SG17 chair-level scope dialogue | Done |
| **Phase 3** | 2026       | VAP v1.2 + VCP v1.2; ISO/TC 68 engagement; DVP/MAP development      | In progress |
| **Phase 4** | 2026–2027  | ISO/IEC JTC 1/SC 42 alignment                                       | Planned |
| **Phase 5** | 2027+      | International standard track; PQC migration (Phase 3 of §6.2.2)     | Planned |

### 10.3 Change Management

Specification changes follow this process:

1. **Change Proposal** submission (e.g., VSO-VAP-CHANGE-NNN)
2. **Public Review** period (30 days)
3. **Technical Committee** deliberation
4. **Vote** (approved by two-thirds majority)
5. **Release** (the change proposal becomes a normative annex of the revised specification)

> **[WD] Status of this process for the next revision.** None of the five steps has been taken for any candidate in this draft. The repository holds a preparation document for the change path (`governance/PROPOSED-CHANGE-PROCESS.md`), which is a discussion draft, not adopted and not effective, and which cannot shorten the 30-day review. VCP and VAP are separately governed: a VCP review window or decision does not open, close or approve a VAP proposal.

### 10.4 Version Compatibility Management (v1.2)

VAP and profile version numbers are **independently assigned**. Apparent synchrony (e.g., VAP v1.2 ⇔ VCP v1.2) is coincidental and MUST NOT be relied upon. Compatibility is managed through three artifacts:

1. **VAP Version** — the framework requirement set (this document);
2. **Profile Version** — each profile declares the minimum VAP version it conforms to (`min_vap_version`, §4.5.3; events carry `vap_version`, §7.1);
3. **Compatibility Matrix** — maintained by VSO per release:

| Profile or capability / version | VAP v1.1 | VAP v1.2 |
|---|---|---|
| VCP v1.0 | Partial (pre-dates policy identification) | Partial (legacy; certification subject to VCP grace deadlines) |
| VCP v1.1 | Non-conformant on v1.1 INT-003/004 as written (resolved by this revision) | **Integrity alignment under review; full conformance has not been established.** Mapping required and outstanding |
| VCP v1.2 | — | **Integrity alignment under review; full conformance has not been established.** Mapping required and outstanding |
| CAP v1.0 | Mapping required | **Draft mapping published; unresolved divergences; full conformance not established.** Complete mapping remains outstanding (VSO-VAP-CHANGE-001 §5) |
| CPP v1.4 | Mapping required | **Mapping required and outstanding** (due per VSO-VAP-CHANGE-001 §5) |
| OAP v0.1.1 (WD) | — | Targets v1.2 at first release |
| MAP v0.1.2 (WD) | — | Targets v1.2 at first release |
| PAP v0.2.0 (Track B draft) | — | Targets v1.2 at first release |
| DAP v0.1.0 (capability) | — | Targets the v1.2 requirement set (§4.6) |
| SMP v0.2.0 (capability) | — | Targets the v1.2 requirement set (§4.6) |
| DVP / AAP / EIP / IAP | — | MUST target VAP v1.2 at first release |

> **[WD-12] Working draft.** No column is added for a later version. The compatibility of any profile or capability with the candidates in this draft has not been assessed, and WD-02 and WD-04 would require each profile to change the bytes it signs or hashes (see "Effect on profiles" in the status section).
>
> **Editorial note on CAP.** The cap-spec README (commit `cd2522e`) records that CAP's draft mapping identifies unresolved divergences including external anchoring at the Bronze tier. The paragraph below names the lowest-tier anchoring divergence for CPP only; the same point applies to CAP Bronze.

**VCP v1.2 compatibility-status correction — 2026-10-24 JST.** The previous
unconditional "Full (reference profile)" entry is replaced by the review status
above. The [pinned research observation record](https://github.com/veritaschain/vap-spec/blob/9fa5fbc68075079b4599e16940e9078db976cd59/experiments/vcp-v1.2-integrity-alignment/README.md)
documents known integrity-layer discrepancies; their resolution and a
clause-level VCP-to-VAP conformance mapping remain outstanding. This corrects
the current compatibility claim, not VAP's normative requirements, conformance
levels, or VCP's release status. It is not a change-proposal adoption or a vote
under §10.3. Existing implementations, fixed distributions and K3 baselines,
criteria and results are unchanged. The experimental extensions remain
**unadopted**, and independent third-party reproduction remains **unestablished**;
merging the research observations does not establish full conformance.

**Related status corrections — 2026-10-24 JST (follow-up).** The VCP v1.1
entry now carries the same review status. Text inspection of the
[pinned VCP v1.1 specification](https://github.com/veritaschain/vcp-spec/blob/b23acb266f88df81d960d36d58fb64ceaa0dd5ed/spec/v1.1/VCP-Specification-v1_1_en.md)
found the same odd-node duplication (§6.2.1), omitted nonexistent siblings in
audit paths (§6.2.3), root-only signature example (§6.3.1), and nanosecond JSON
integer example (§6.3.2) as in the reviewed v1.2 text. This is a source comparison,
not a separate execution of the v1.2 probe against v1.1. §5.1 and the Declaration
retain VCP's historical role as the first implementation profile without
claiming proven correctness or reference-profile conformance.

Under §1.7, the current compatibility status in this section prevails over the
historical compatibility claims in VSO-VAP-CHANGE-001 CH-11 and Annex A,
including its "Full" entries and "no VCP changes are required" conclusion;
those passages do not establish current full conformance. CHANGE-001 is
preserved as the adopted change-control record. This status correction neither
amends its technical requirements nor adopts any proposed VCP repair. The
scope and unadopted / independent-reproduction limitations above remain in force.

**Mapping status clarification — 2026-10-24 JST.** CAP v1.0 has published a
[draft conformance mapping](https://github.com/veritaschain/cap-spec/blob/beb0c44d0991ce191999949db3276471d92eb44e/docs/conformance/CAP-v1.0-VAP-v1.2-Draft3-Conformance-Mapping.md)
against VAP v1.2 Draft 3, identifying unresolved normative divergences; a complete
mapping remains outstanding. CPP v1.4's mapping has not been published.
Publication of CAP's review draft does not establish conformance. Neither
profile's conformance against the v1.2 requirement set has been established,
and neither may be described as VAP v1.2 conformant. A known
candidate divergence to be resolved in the CPP mapping is the treatment of
external anchoring at CPP's lowest conformance tier: §8.1 and INT-006 do not
permit external anchoring to be optional at any level.

**Data-format rule:** v1.2 verifiers MUST accept all v1.1 events. v1.1 verifiers encountering v1.2-only constructs (ERASURE, `policy` object, PQC fields, transparency-service receipts) MUST fail gracefully (ignore-unknown), not reject.

---

## 11. Relation to International Standards

### 11.1 Broader Context (Non-Normative)

VAP is an informational architectural framework: it does not introduce new network protocols, and its profiles focus on verifiable decision trails, third-party verification, and evidence packaging. VAP bridges two established IETF work streams — SCITT (verified software/statement transparency) and RATS (verified environments) — to address dynamic decision accountability, which neither fully covers alone.

The SCITT architecture and the COSE receipt format are now published as **RFC 9943** and **RFC 9942** respectively (June 2026). Other components of that work remain Internet-Drafts and MUST NOT be cited as published standards: SCRAPI (`draft-ietf-scitt-scrapi`), the CCF receipt profile (`draft-ietf-scitt-receipts-ccf-profile`), and CoRIM (`draft-ietf-rats-corim`).

**What SCITT provides and what INT-008 adds.** RFC 9943 lets a relying party assemble the set of Transparent Statements bound to a given Subject, which supports completeness and non-equivocation *over the statements that were registered*. An event that an issuer never submitted does not appear in that set. The Completeness Invariant (INT-008; summarized in §4.1.7) adds a batch-level binding: each AnchorRecord binds an event count, the first and last event identifiers, and the identifier of the policy under which the batch was produced, so that omission of in-scope events after anchoring, and split-view presentation, are detectable by any verifier holding the anchor. Neither RFC 9943 nor INT-008 by itself reveals an event that was never registered or never included in an anchored batch. That such an event is missing is detectable only by reference to another record that implies its existence — for example, a recorded request or attempt that a profile or cross-cutting capability (§4.6) requires to terminate in a recorded outcome, or a corresponding record held by a counterparty (TRC-005). An event that no record implies — in particular, one that was never measured (Appendix A, *Pre-measurement drop*) — remains outside the reach of the framework. Tamper-evidence and omission-evidence are distinct properties; VAP claims the second only at anchor granularity (§4.1.7), not as mathematical completeness.

### 11.2 Standards Landscape (Non-Normative)

| Domain                  | Existing Standards     | VAP Profile Role                                     |
| ----------------------- | ---------------------- | ---------------------------------------------------- |
| Financial Trading       | FIX, ISO 20022         | VCP complements existing formats with provenance     |
| Content Provenance      | C2PA                   | CAP/CPP add decision/workflow provenance and anchoring to media provenance |
| Automotive              | ISO 26262, UNECE WP.29 | DVP adds AI decision provenance to safety standards  |
| Medical Devices         | IEC 62304, FDA SaMD    | MAP adds AI explainability to device logging         |
| Critical Infrastructure | IEC 62443, NERC CIP    | EIP adds AI provenance to SCADA/ICS logging          |

### 11.3 SCITT / COSE Alignment (v1.2, opt-in Normative)

Implementations MAY register signed statements (e.g., AnchorRecords) with a transparency service conformant to **RFC 9943** and attach **COSE Receipts** (**RFC 9942**) as additional verifiability evidence. When SCITT alignment is claimed:

- Receipt format MUST conform to **RFC 9942** (COSE Receipts);
- The transparency-service identity MUST be recorded in the AnchorRecord (`anchor_target.type = TRANSPARENCY_SERVICE`);
- VAP-native verification MUST remain possible without the transparency service (SCITT is additive, not substitutive).

### 11.4 Future Standardization

| Target | Timeline | Status |
| ------ | -------- | ------ |
| IETF Internet-Drafts | 2026– | **Five individual Internet-Drafts submitted and active** (revisions current on 2026-10-25): `draft-kamimura-vap-framework-02`, `draft-kamimura-scitt-vcp-05`, `draft-kamimura-rats-behavioral-evidence-02`, `draft-kamimura-scitt-refusal-events-04`, `draft-vso-cpp-core-04`. These are **individual submissions**, not adopted by any IETF Working Group, and carry no standing in the IETF standards process. |
| ITU-T SG17 | 2026 | Liaison statement VSO-LS-SG17-001 was submitted and **returned by the TSB** against three criteria: a well-defined standardization problem, a demonstrated interoperability requirement, and implementation experience. None of the three is met at the time of writing. Re-engagement is planned once they are. |
| ISO/IEC JTC 1/SC 42 (AI) | 2026–2027 | A pre-registered gap-assessment protocol (VSO-GAP-SC42-001) exists for evaluating the relevant FDIS texts. No liaison, submission, or contribution. |
| ISO/TC 68 (Financial Services) | 2026– | Planned. No submission. |
| IEEE Standards Association | 2027+ | Under consideration. |

Submission of a document to a standards body does not imply endorsement,
adoption, or approval by that body.

> **[WD-12] Status note.** The first row above lists the revisions current on 2026-10-25. Revisions current on 2026-12-19, by the repository's Datatracker check of that date: `draft-kamimura-vap-framework-04`, `draft-kamimura-scitt-vcp-07`, `draft-kamimura-rats-behavioral-evidence-03`, `draft-kamimura-scitt-refusal-events-04`, `draft-vso-cpp-core-04`. The first two were looked up again for this draft. All five remain individual submissions that no working group has adopted.

---

## 12. References

### 12.1 Standards

| Standard       | Description                  |
| -------------- | ---------------------------- |
| RFC 2119 / RFC 8174 | Key words for requirement levels |
| RFC 9562       | UUID v7                      |
| RFC 8785       | JSON Canonicalization Scheme |
| RFC 6962 / RFC 9162 | Certificate Transparency |
| RFC 8032       | Ed25519 Digital Signature    |
| RFC 3161       | Time-Stamp Protocol (TSP)    |
| IEEE 1588-2019 | Precision Time Protocol      |
| FIPS 204       | ML-DSA (Module-Lattice Digital Signature) |
| FIPS 206 (draft) | FN-DSA                     |
| RFC 9943       | An Architecture for Trustworthy and Transparent Digital Supply Chains (SCITT), June 2026 |
| RFC 9942       | CBOR Object Signing and Encryption (COSE) Receipts, June 2026 |
| draft-kamimura-vap-framework | VAP Framework (individual Internet-Draft) |

### 12.2 Regulations

| Regulation     | Jurisdiction   | Relevance                   |
| -------------- | -------------- | --------------------------- |
| EU AI Act — Regulation (EU) 2024/1689 | European Union | High-Risk AI Classification |
| Regulation (EU) 2026/1744 (Digital Omnibus on AI; OJ L, 2026/1744, 24.7.2026) | European Union | Amends Regulation (EU) 2024/1689 (and Regulations (EU) 2018/1139 and (EU) 2023/1230). Under Article 113, third paragraph, point (c) of Regulation (EU) 2024/1689 as amended, Chapter III, Sections 1 to 3, except Article 6(5), apply from 2 December 2027 to AI systems classified as high-risk under Article 6(2) and Annex III, and from 2 August 2028 to those classified under Article 6(1) and Annex I |
| MiFID II       | European Union | Financial Trading           |
| GDPR           | European Union | Data Privacy                |
| CAT Rule 613   | United States  | Consolidated Audit Trail    |
| NIS2 Directive | European Union | Critical Infrastructure     |
| FDA AI/ML SaMD | United States  | Medical AI guidance         |

Application dates, and the EU AI Act classifications cited in §2.2, are stated as of 2026-10-06 on the basis of the consolidated text of 27 July 2026 and may change; readers should confirm them against the Official Journal of the European Union.

### 12.3 Related VSO Documents

| Document ID          | Title                                          |
| -------------------- | ---------------------------------------------- |
| VSO-VAP-CHANGE-001   | VAP Framework v1.2 Change Proposal (normative annex) |
| VSO-VAP-ALIGN-001    | VAP v1.2 Cross-Profile Alignment Review (dispositions in Appendix D) |
| VSO-VCP-SPEC         | VeritasChain Protocol Specification (v1.2)     |
| VSO-SPEC-CHANGE-001  | VCP v1.2 Change Proposal                       |
| CAP v1.0             | Content / Creative AI Profile                  |
| CPP v1.4             | Capture Provenance Profile                     |
| VSO-VAP-OAP-001      | Observed Artifact Provenance (OAP) v0.1.1 Working Draft |
| VSO-VAP-MAP-001      | Medical AI Profile (MAP) v0.1.2 Working Draft   |
| VSO-VAP-PAP-001      | Public Administration Profile (PAP) — Investigative Decision Vocabulary v0.2.0 |
| VSO-VAP-DAP-001      | Delegated Access Provenance (DAP / VAP-AGENT) v0.1.0 Working Draft |
| VSO-VAP-SMP-SPEC-001 | Self-Modification Provenance (SMP / VAP-SLEEP) v0.2.0 Working Draft |
| VSO-TEST-001         | Conformance Test Guide                         |

---

## Appendix A: Glossary

| Term             | Definition                                                                           |
| ---------------- | ------------------------------------------------------------------------------------ |
| **Cross-Cutting Capability** | Evidence requirement defined once at the Shared Assurance Core and inherited by any profile that invokes it (DAP, SMP). See §4.6. |
| **Omission-evidence** | Detectability, at anchor granularity, of post-anchor omission of events from an anchored batch and of split-view presentation (INT-008), as distinct from tamper-evidence (detectability of alteration to recorded events). *Note:* INT-008 does not by itself reveal an event that was never included in an anchored batch; that such an event is missing is detectable only by reference to another record that implies its existence — for example, a recorded request or attempt that a profile or cross-cutting capability (§4.6) requires to terminate in a recorded outcome, or a counterparty record (TRC-005). An event that no record implies — in particular, one that was never measured (*Pre-measurement drop*) — remains outside the reach of the framework. |
| **Pre-measurement drop** | An event that was never measured or recorded. Permanently outside the reach of any provenance mechanism, by construction. This is a structural limit of the framework, not a gap to be closed. |
| **VAP**          | Verifiable AI Provenance Framework — Cross-domain upper-level framework              |
| **VSO**          | VeritasChain Standards Organization                                                  |
| **VCP**          | VeritasChain Protocol — VAP Finance Profile                                          |
| **CAP**          | Content / Creative AI Profile — VAP content and IP-workflow profile                  |
| **CPP**          | Capture Provenance Profile — VAP first-party device-capture profile                  |
| **OAP**          | Observed Artifact Provenance — VAP third-party observed-resource profile             |
| **IAP**          | Industry Accountability Profile                                                      |
| **DVP**          | Driving Vehicle Profile — VAP automotive profile                                     |
| **MAP**          | Medical AI Profile — VAP medical and healthcare profile                              |
| **PAP**          | Public Administration Profile — VAP public-sector profile                            |
| **EIP**          | Energy Infrastructure Profile — VAP energy profile                                   |
| **AAP**          | Aviation AI Profile — VAP aviation profile                                           |
| **DAP**          | Delegated Access Provenance (VAP-AGENT) — cross-cutting capability (§4.6)            |
| **SMP**          | Self-Modification Provenance (VAP-SLEEP) — cross-cutting capability (§4.6)           |
| **Provenance**   | Cryptographically verifiable record of data origin, lineage, and history             |
| **High-Risk AI** | High-risk AI systems as defined in EU AI Act Article 6                               |
| **Cryptographic Sequence Verifiability** | Third-party-verifiable ordering and membership of recorded events (INT-004) |
| **Completeness Invariant** | Third-party detectability of post-anchor omission within an anchored batch (INT-008) |
| **AnchorRecord** | Signed record binding a Merkle root, batch scope, and external anchor proof (§7.5)   |
| **ERASURE Event**| Append-only event recording crypto-shredding of protected fields (§6.3.3, §7.4)        |
| **XREF**         | Cross-Party Provenance — independent cross-referenced logging by multiple parties (TRC-005) |
| **Evidence Pack**| Portable self-verifying bundle for offline third-party verification (§9.3)           |
| **CAB**          | Conformity Assessment Body — independent certifier                                   |

> **[WD-05, WD-02, WD-10]** Candidate entries for *Attributable*, *Bound* and *Scope declaration* are shown in §1.5.

---

## Appendix B: Version History

| Version | Date       | Changes                                                                                              | Author                  |
| ------- | ---------- | ----------------------------------------------------------------------------------------------------- | ----------------------- |
| 1.0.0   | 2025-12-11 | Initial Release                                                                                       | VSO Technical Committee |
| 1.1.0   | 2025-12-11 | Added High-Risk AI Domains, VSO/VAP/VCP hierarchy clarification                                       | VSO Technical Committee |
| 1.2.0 (Draft 3) | 2026-09-01 | Pre-publication fold of **VSO-VAP-ALIGN-001** (cross-profile alignment review). Editorial and registry corrections only; no wire-format change, no conformance-level change. Version number unchanged per VSO pre-release practice. Dispositions: Appendix D | VSO Technical Committee |
| 1.2.0 (Draft 3, as published) | 2026-09-28 | Publication folds G-2 (implementation-status disclosure), H-2 (capability-language corrections), A-4 (Declaration and hierarchy diagram aligned with the Normative Position Statement and §10.1); K-1 closed by publication of this draft in `veritaschain/vap-spec` `spec/v1.2/`. Editorial only; no normative requirement, wire format, or conformance level changed. Dispositions: Appendix D | VSO Technical Committee |
| 1.2.0 (Draft 3, post-publication folds) | 2026-10-06 | Post-publication folds L-1, L-2, L-3 (regulatory references corrected and updated), H-3, H-4 (capability language), H-5 (omission-evidence definition, §5.4 and §11.1 aligned with INT-008 as written). Editorial only; no normative requirement, field, wire format, or conformance level changed. The text as published on 2026-09-28 remains identified by its SHA-256 digest (`spec/v1.2/README.md`). Dispositions: Appendix D | VSO Technical Committee |
| 1.2.0 (Draft 3, fold B-5) | 2026-10-09 | Post-publication fold B-5: profile registry and related rows record VCP as v1.2 Released (GA 2026-07-06, tag `v1.2.0`) instead of v1.2 (RC1). VAP requirement IDs and conformance levels are unchanged; VCP pre-GA wire-contract corrections are documented in Appendix D. This is not a claim of RC1/GA technical identity. Disposition: Appendix D | VSO Technical Committee |
| 1.2.0 (Draft 3, errata) | 2026-10-21 | Errata, 2026-10-21 JST. The Normative Position Statement, §8.3, §10.1, and the repository README no longer say that independent CABs currently perform assessment. The requirement that a CAB be independent of the scheme owner is unchanged. The CAB registry lists only VeritasChain Co., Ltd., which operates VSO and is not independent of the scheme owner. Version and status remain v1.2.0, Draft Specification (Draft 3). Earlier rows in this table are unchanged. See ERRATA. This row is not a §10.3 change-proposal vote | VSO |
| 1.2.0 (Draft 3, compatibility-status correction) | 2026-10-24 | §10.4 replaces the unconditional VCP v1.2 Full entry with integrity alignment under review, full conformance not established, and mapping outstanding, citing the pinned research observations. Status claim only: no normative requirement, field, wire format, conformance level or VCP release-status change. Experimental extensions remain unadopted; independent third-party reproduction remains unestablished. Earlier history and fixed distributions are preserved. This is not a §10.3 adoption or vote | VSO |
| 1.2.0 (Draft 3, status-consistency follow-up) | 2026-10-24 | §10.4 extends the review status to VCP v1.1 and explicitly applies §1.7 precedence over CHANGE-001 CH-11 / Annex A compatibility claims. §5.1 and the Declaration retain first-implementation history without reference-profile or proven-origin claims. Status wording only; normative requirements, CHANGE-001, existing implementations, signed data, fixed distributions, DOC-SYNC and K3 are unchanged. Experimental extensions remain unadopted; independent third-party reproduction remains unestablished. Earlier history is preserved; this is not a §10.3 adoption or vote | VSO |
| 1.2.0 (Draft 3, disclosure and mapping status) | 2026-10-24 | Current commercial disclosure follows the dated withdrawal; no replacement commercial count is asserted. CAP mapping status acknowledges the published review draft without claiming conformance. The earlier G-2 row remains a historical record, with a new Appendix D follow-up. No normative requirement, legal-scope statement, CHANGE-001, implementation, signed data, fixed distribution, DOC-SYNC or K3 change; experimental extensions remain unadopted and independent third-party reproduction unestablished. This is not a §10.3 vote | VSO |
| 1.2.0 (Draft 3, errata E-2026-10-25) | 2026-10-25 | Cross-profile consistency errata: §11.4 lists the Internet-Draft revisions current on 2026-10-25 (four posted on 2026-10-24); §2.2.1 and §5.1.3 restate VCP timing and the Gold target as VCP §2.1 gives them; §5.1.2 records the `Payload.VCP-ANCHOR` payload namespace used by VCP v1.2 §3.2.3; §2.2.6 records the corrected CPP Internet-Draft title. No requirement identifier, field, wire format, conformance level, release status or compatibility status changes. See ERRATA. This row is not a §10.3 change-proposal vote | VSO |
| 1.2.0 (Draft 3, errata E-2026-10-27) | 2026-10-27 | §5.1 and the current repository status table describe VCP GA as specification publication, not implementation production readiness. Current status wording only; all normative requirements, VCP release dates and tag, §10.4 compatibility status, CHANGE-001, implementations and fixed artifacts are unchanged. Earlier history is preserved. See ERRATA. This row is not a §10.3 change-proposal vote | VSO |
| 1.2.0 (Draft 3, errata E-2026-11-05) | 2026-11-05 | §10.1 and the repository README no longer say that VSO maintains strict vendor neutrality. VSO aims for vendor neutrality through public procedures and conflict-of-interest management, and is operated by VeritasChain Co., Ltd. The requirement that a CAB be independent of the scheme owner is unchanged, as is the statement that the only registered CAB is that company and is not independent of the scheme owner. No requirement identifier, field, wire format, or conformance level changes. See ERRATA. This row is not a §10.3 change-proposal vote | VSO |
| Unassigned — Working Draft 2 (unadopted) | 2026-12-21 | Working draft for the next revision; no version number is assigned. First published the same day under the working label 1.3.0-WD1. The v1.2.0 Draft 3 text is reproduced unchanged; candidate text from the unadopted proposals P1, P2 (one term), P11, P12 and P13 is shown in marked blocks at the clauses it targets. No requirement, field, wire format, conformance level, registry entry or compatibility status is changed. No change proposal, review or decision exists | VSO maintainer (first-party, AI-assisted) |
| 1.2.0 (Draft 2) | 2026-06-10 | Per VSO-VAP-CHANGE-001: Cryptographic Sequence Verifiability abstraction (INT-003/004/004a); external anchoring MUST at all levels (INT-006) with anchor continuity (INT-007); Completeness Invariant (INT-008); bounded RECOVERY (INT-009); ERASURE event + legal scope clause; policy identification; XREF (TRC-005); SCITT/COSE opt-in alignment; PQC EXPERIMENTAL status (ML-DSA/FN-DSA), hybrid signatures, RSA-2048 deprecation; version compatibility management; profile registry update (VCP v1.2 RC1, CAP v1.0, CPP v1.0, IAP); Legal Scope and Non-Guarantee Statement | VSO Technical Committee |

---

## Appendix C: License

This specification is licensed under **Creative Commons Attribution 4.0 International (CC BY 4.0)**.

---

## Appendix D: VSO-VAP-ALIGN-001 Disposition Record

Findings of the 2026-09-01 cross-profile alignment review and their disposition
in this draft. Per VSO practice, pre-release review findings fold directly into
the draft with a disposition record; they do not spawn a change number.

| ID | Finding | Disposition |
| --- | --- | --- |
| A-1 | §2.2.2–§2.2.5 expanded MAP, DVP, AAP, EIP, and PAP as "Protocol", contradicting the family rule reserving that designation for VCP, and contradicting §5.5 of this same document | **Applied.** All four corrected to "Profile"; the reservation rule is now normative text in §1.5 |
| A-2 | The hierarchy diagram described profiles as "domain-specific protocol implementations" | **Applied.** Corrected to "profile implementations" |
| B-1 | §4.5.2 listed MAP as Planned (actual: v0.1.2 Working Draft) and PAP as Planned (actual: Track B v0.2.0 draft) | **Applied** |
| B-2 | §4.5.2 listed CPP at v1.0; the tagged release is 1.4 | **Applied.** CPP recorded as v1.4 Released. The repository badge pointing to v1.5 and the two files annotated "Main specification" are repository-side defects to correct; v1.5 is not a tagged release and is therefore not a Released version under the §4.5.2 status vocabulary |
| B-3 | Status values Released / Announced / Planned were used without definition across a growing registry | **Applied.** Status vocabulary added and made normative for the registry, with precedence over badges, website, and press material |
| B-4 | OAP v0.1.1 declared itself a VAP v1.2 domain profile citing §4.5.2, but had no registry row | **Applied.** Registry row and §5.4 added |
| C-1 | DAP and SMP declared themselves cross-cutting capabilities at the Shared Assurance Core, and DAP asserted that "VAP v1.2 consolidates … VAP-SLEEP/SMP at the Shared Assurance Core" — while this document contained zero occurrences of DAP, SMP, SLEEP, or OAP. Two working drafts asserted an inheritance relationship the parent document did not declare | **Applied.** §4.6 Cross-Cutting Capabilities added with a capability registry and composition rules; `profile_extension.capabilities` added at §4.5.3. Because v1.2 is unpublished and there are zero external implementations, no compatibility surface is affected |
| D-1 | §10.4 stated MAP/PAP/others "MUST target v1.2 at first release" after those drafts had in fact done so | **Applied.** Matrix updated; the outstanding CAP and CPP mapping obligation is now stated explicitly, including the CPP lowest-tier anchoring divergence from §8.1/INT-006 |
| E-1 | §11.3 normatively required a draft superseded by RFC 9942; §12.1 listed both SCITT and COSE Receipts as drafts, contrary to §11.3's own supersession clause | **Applied.** RFC 9943 and RFC 9942 substituted; the still-draft components are named so they are not miscited |
| E-2 | The SCITT-versus-INT-008 distinction was not stated in the specification, only in sales material, leaving the claim unsourced where a reader could check it | **Applied.** §11.1 now states what RFC 9943 provides and what INT-008 adds, at the accurate claim level |
| F-1 | §11.4 recorded two submitted drafts and omitted the ITU-T SG17 outcome | **Applied.** Five drafts recorded with their non-adopted status; the SG17 return and its three unmet criteria recorded verbatim in substance |
| G-1 | The mandatory three-item implementation-status disclosure appeared in OAP but not in this framework document | **Applied** to the header block |
| A-3 | Appendix A glossary expanded DVP, MAP, PAP, EIP, and AAP as "Protocol" and CAP as "Creative AI Profile" | **Applied.** Glossary corrected; OAP, DAP, and SMP entries added |
| H-1 | §1.1 used a "VAP Solution" column header and "cryptographic guarantees" | **Applied.** "VAP Mechanism"; "make retroactive modification detectable (tamper-evidence)" |
| I-1 | "Content" was claimed by both CAP and CPP across VSO surfaces | **Applied.** CAP holds "Content / Creative AI"; CPP holds "Capture". §2.2.6 records the correction obligation for materials and Internet-Drafts still using "Content Provenance Profile" |
| J-1 | Third-party Internet-Drafts describing VAP or proposing profiles had no stated status | **Applied.** §4.5.2 closing paragraph |
| K-1 | This specification was never published; the public repository carries v1.1 only, while five downstream drafts cite v1.2.0 as their normative parent | **Not a document defect — a publication action.** Closed by publication of this draft, with VSO-VAP-CHANGE-001, in `veritaschain/vap-spec` `spec/v1.2/` |

**Publication folds (2026-09-28).** Applied at publication under the same
pre-release practice. None changes a normative requirement, a field, or a
conformance level.

| ID | Finding | Disposition |
| --- | --- | --- |
| G-2 | **[Commercial claim withdrawn 2026-10-24 — not substantiated; see the [dated correction](../../disclosures/2026-10-24-commercial-contracts.md). Inline marker added 2026-11-02.]** The header disclosure's paying-customer item was inaccurate: VeritasChain Co., Ltd. holds ten paid service contracts with European organizations. A disclosure that is inaccurate in the direction of modesty is still inaccurate | **Applied.** The paying-customer item is replaced by a statement of the ten contracts (client names withheld pending consent) and an explicit statement that they are neither external implementations nor independent validation. The two remaining items (zero external implementations; zero Evidence Packs accepted in any proceeding) are unchanged. Profiles that carry the three-item form (e.g., OAP v0.1.1 §15.3) align at their next revision |
| H-2 | Capability language exceeded the framework's claim level: "immutable" (§1.5, §6.3.3, Appendix A) for an event whose property is append-only and tamper-evident; "guarantees" / "guaranteed" (Executive Summary, §4.1.1, INT-004, §4.1.2 scope note, §4.3.2, §5.5.3) where the framework makes alteration and post-anchor omission detectable and warrants nothing (§1.6) | **Applied.** "append-only"; "completeness verification (omission-evidence)"; "make alteration and post-anchor omission detectable (tamper-evidence and omission-evidence)"; "ordering properties"; "verifiable only at anchor time and at batch granularity"; "XREF detection statement"; "load-bearing mechanism". Requirement levels and semantics unchanged |
| A-4 | The Declaration described VSO as "positioned alongside W3C, IETF, IEEE, and FIX … as an international standards body" and VAP as infrastructure for "provenance and safety", contradicting the Standing statement, the structural-comparison note in the Normative Position Statement, and §1.6. The hierarchy diagram described VSO as the body that "certifies VAP", contradicting §10.1 | **Applied.** The Declaration now uses the Normative Position Statement's wording and restates that the comparison is structural, not a claim of equivalent status; "and safety" removed. Diagram corrected to "develops and maintains VAP" |

**Post-publication folds (2026-10-06).** Findings from an editorial review of
the published draft conducted on 2026-10-06, applied under the same pre-release
practice: publication on 2026-09-28 did not change the status of this document,
which remains a Draft Specification (Draft 3). None of the folds changes a
normative requirement, a field, or a conformance level.
These folds change the SHA-256 digest of this file; the current digest and the
digest of the text as published on 2026-09-28 are listed in
`spec/v1.2/README.md`.

| ID | Finding | Disposition |
| --- | --- | --- |
| L-1 | §2.2.5 cited US Executive Order 14110 as a regulatory driver. That order was revoked on 2025-01-20 by Executive Order 14148 (90 FR 8237) | **Applied.** Reference removed. No replacement is asserted |
| L-2 | §2.2.2 and §2.2.3 cited "EU AI Act Annex III" for medical-device AI and for vehicles and aviation, and §2.2.4 cited the Act without a provision. AI that is a medical device, or a safety component of one, is classified through Article 6(1) with Annex I, Section A where the device requires third-party conformity assessment under MDR/IVDR (consistent with MAP v0.1.2, VSO-VAP-MAP-001, §15.2); Annex III point 5(d) separately covers emergency healthcare patient triage systems. Motor-vehicle type-approval, civil-aviation and rail-interoperability legislation is among the acts listed in Annex I, Section B, where Article 2(2) limits the Act's direct application and Articles 102 to 109 require the requirements of Chapter III, Section 2 to be taken into account in acts adopted under that legislation. Annex III point 2 covers safety components in the management and operation of critical digital infrastructure and road traffic and in the supply of water, gas, heating or electricity; it does not cover vehicles | **Applied.** §2.2.2 and §2.2.3 corrected; §2.2.4 now cites Article 6(2) with Annex III point 2 |
| L-3 | §12.2 did not record Regulation (EU) 2026/1744 (in force 2026-07-27), under which Chapter III, Sections 1 to 3, except Article 6(5), apply from 2 December 2027 to systems classified under Article 6(2) and Annex III and from 2 August 2028 to systems classified under Article 6(1) and Annex I | **Applied.** Row and dated note added; the existing row now carries the regulation number of the EU AI Act. Application dates of other provisions are not restated here |
| H-3 | §4.4.4 introduced its table with "Addressing EU AI Act Article 14 (Human Oversight)", listed "Intervention capability" in a "Requirement" column that paraphrased Article 14 rather than any VAP requirement, and mapped it to "HALT/OVERRIDE event types" under "VAP Implementation". VAP records interventions and provides none (Declaration); a mapping to a provision is not a compliance determination (§1.6); and neither this specification nor VSO-VAP-CHANGE-001 defines a HALT event type | **Applied.** Lead sentence and table reworded as records of oversight actions; the intervention and override rows now refer to profile-defined events. The section number and title are unchanged. No field or requirement is changed: `operator_id` and `override_history` (§4.4.3) and INT-009 are still cited; row labels are reworded, and the INT-009 cell now reads "Emergency Override with recorded approval". §4.4.4 contains no RFC 2119 requirement (§1.4) |
| H-4 | §2.5.2 said the framework "prevents proliferation of domain-specific protocols, ensuring interoperability". "Protocols" is at odds with the §1.5 reservation of that designation for VCP; "prevents" and "ensuring" exceed the framework's claim level | **Applied.** Row relabelled "Reduced standards fragmentation"; the text now reads "A shared core is intended to reduce the proliferation of domain-specific schemes and to support interoperability" |
| H-5 | Appendix A defined omission-evidence as "detectability of events that were never submitted"; §11.1 said the Completeness Invariant "requires the expected event set to be declared in advance … so that non-submission is structurally detectable"; §5.4 called INT-008 load-bearing for "what was observed and not recorded" without naming the profile mechanisms involved. INT-008 as written binds event count, first and last event identifiers, and the policy identifier at batch closure, which makes post-anchor omission and split-view presentation detectable (§1.5, §4.1.7, Appendix A "Completeness Invariant"). It refers to a "declared scope" without defining it and contains no advance declaration of an expected event set. The three passages claimed more than the normative requirement delivers | **Applied.** The three passages are aligned with INT-008 as written. §11.1 and the Appendix A entry now state that INT-008 does not by itself reveal an event that was never included in an anchored batch, and that the fact that such an event is missing is detectable only by reference to another record that implies its existence (for example, a recorded request or attempt that a profile or cross-cutting capability requires to terminate in a recorded outcome, or a counterparty record under TRC-005). §5.4 now names the OAP mechanisms (ObservationScopeManifest, OAP-1) in combination with which INT-008 is load-bearing. The §11.1 wording introduced under E-2 is superseded. Whether the framework should define the declared scope and require it to be committed in advance is a normative question for a future change proposal and is not decided here. MAP v0.1.2 (§1.1, §17) describes the binding of a declared expected event set at anchor time as the Completeness Invariant itself, and supplies that declaration through its own ScopeManifest (§8.0); those descriptions are reconciled when that question is decided, and no profile requirement changes as a result of this fold |


**Post-publication fold B-5 (corrected 2026-10-09).** This fold updates the VAP
registry after the corrected VCP tag is verified. It changes no VAP requirement
ID or conformance level. VCP itself has pre-GA wire-contract changes; those must
not be described as editorial or technically identical to RC1.

| ID | Finding | Disposition |
| --- | --- | --- |
| B-5 | §2.2.1, §4.5.2, §5.1, §10.4 and §12 recorded VCP at v1.2 (RC1). VCP v1.2 was declared Production Ready (GA) on 2026-07-06; the GA text and its normative annex VSO-SPEC-CHANGE-001 are published in `veritaschain/vcp-spec` `spec/v1.2/` and tagged `v1.2.0`, which meets the §4.5.2 definition of *Released* | **Applied.** VCP recorded as v1.2 Released in those locations. VSO-VAP-CHANGE-001 retains its historical VCP v1.2 RC1 (2026-05-31) baseline; it is not evidence that RC1 and GA are technically identical. The 2026-10-09 VCP correction registers five SYS_* events, defines their structured payload locations, replaces the inconsistent pre-GA compact ERASURE encoding with Payload.VCP-PRIVACY.ErasureDetails, detaches inclusion proofs and clarifies bounded recovery. See [VCP GA compatibility assessment](https://github.com/veritaschain/vcp-spec/blob/v1.2.0/spec/v1.2/GA-CONSISTENCY.md). Existing INT-009 (bounded recovery) and erasure requirements are unchanged at the VAP layer; profile implementations must assess the new serialization and validation contract. No independent implementation conformance is claimed. The Draft 2 version-history row keeps its historical wording |

**Disclosure and mapping-status follow-up — 2026-10-24 JST.** This dated
addition preserves the previous disposition rows; it changes no normative
requirement, field, wire format or conformance level.

| Record | Finding | Current disposition |
| --- | --- | --- |
| G-2 inline withdrawal marker (2026-11-02) | The historical G-2 row could be read without the current header and subsequent disclosure correction | Add the existing commercial-claim withdrawal directly to G-2. Preserve the original row, noncommercial baseline, normative requirements and historical digest records; assert no replacement contract, customer or revenue count |
| Commercial disclosure following G-2 | The numerical commercial statement introduced by G-2 has not been substantiated by reconciliation with primary records, as recorded in the [24 October correction](../../disclosures/2026-10-24-commercial-contracts.md) | Current header disclosure withdraws that commercial claim pending verification, without asserting zero contracts or zero customers. G-2 itself remains historical and is not proof of the claim. Its separate noncommercial implementation/evidence baseline is not withdrawn by this correction. Fixed sources and evidence archives are preserved |
| CAP mapping publication | §10.4 grouped CAP and CPP as having no published mapping, although CAP's review draft is available | CAP is recorded as having a published draft with unresolved divergences; CPP remains unpublished. Full conformance remains unestablished for both. This is a publication-status correction, not adoption of CAP's proposed normative changes |

---

## Appendix E: Renewal Statements — Candidate Outline (WD-11)

> **[WD-11] Candidate outline.** LTEP (Long-Term Evidence Preservation) is a working name for a proposed cross-cutting mechanism. It is not an adopted capability or a domain profile. The text below is P13 rev 0.2 §8 without its source note. P13 states that triggers, deadlines, the exact manifest, byte layout, graph rules, authority and algorithms remain for review, so this outline is not ready to be a requirement. It is informed by RFC 4998 and claims no conformance to it. INT-007 (fallback, failover, local retention) addresses the availability of an anchor target and does not specify renewal (known issue recorded 5 December 2026, register R7).

**▼ Candidate text WD-11 — P13 rev 0.2 §8 (not adopted)**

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

**▲ End of candidate text WD-11**

---

## Appendix F: Open Points of the Coordinated AnchorRecord Statement (WD-02, WD-11)

> **[WD-02]** P13 rev 0.2 §10, copied in full. "§4" and similar references inside the list are to sections of P13.

**▼ Candidate text WD-02 (open points) — P13 rev 0.2 §10 (not adopted)**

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

**▲ End of candidate text WD-02 (open points)**

---

## ERRATA

This errata is a new change to the current text. It does not rewrite earlier
commits, earlier Appendix B rows, or Appendix D. Version and status stay
**1.2.0**, **Draft Specification (Draft 3)**. It does not speak to VCP's
release status.

| Field | Entry |
| --- | --- |
| ID | E-2026-10-21 |
| Date | 2026-10-21 JST |
| Affected sections | Normative Position Statement (the paragraph under "Analogous Standards Bodies"); §8.3 (the sentence under the certification table); §10.1 (the conformance-testing line of the structure diagram, and the paragraph under it); repository `README.md` (the vendor-neutrality paragraph). Appendix A still defines **CAB** as an independent certifier: that line is the role requirement, not a census of the registry |
| Reason | Those passages said, in the present tense, that independent Conformity Assessment Bodies perform conformity assessment. The scheme does require a CAB to be independent of the scheme owner. The published CAB registry (<https://veritaschain.org/certified/cab/>), read on 2026-10-21, lists one CAB: VeritasChain Co., Ltd. That company operates VSO and is not independent of the scheme owner. The wording now separates the requirement from that registry. VSO is operated by VeritasChain Co., Ltd. |
| What is unchanged | Technical independent verification of evidence; independent external anchoring (including INT-006); the institutional requirement that a CAB be independent of the scheme owner. No requirement identifier, field, wire format, or conformance level changes. This is not a vote under §10.3 |

The sentences this errata replaces were:

- Normative Position Statement: "conformity assessment is performed by independent Conformity Assessment Bodies rather than by VSO (§10.1)".
- §8.3: "independent Conformity Assessment Bodies (CABs) perform audits and issue certificates (§10.1)".
- §10.1 diagram: "Conformance Testing (audits performed by independent CABs)".
- `README.md`: "VAP v1.2 §10.1 assigns conformity assessment to independent Conformity Assessment Bodies, not to VSO."

### E-2026-10-25

| Field | Entry |
| --- | --- |
| ID | E-2026-10-25 |
| Date | 2026-10-25 JST |
| Affected sections | §2.2.1 (VAP Requirements sentence); §2.2.6 (Naming paragraph, one sentence added); §5.1.2 (one row added); §5.1.3 (Gold target); §11.4 (IETF row) |
| Reason | A cross-repository consistency review on 2026-10-25 compared this text with VCP v1.2 (tag `v1.2.0`) and with the IETF Datatracker. §11.4 listed four revisions that were replaced on 2026-10-24 (`draft-kamimura-rats-behavioral-evidence-02` was current and is unchanged). §2.2.1 described nanosecond-precision synchronization, whereas VCP v1.2 §2.1 specifies nanosecond timestamp resolution with PTPv2 synchronization better than 1 µs at Platinum. §5.1.3 gave the Gold target as "Institutional"; VCP v1.2 §2.1 gives "Prop/Institutional". VCP v1.2 §3.2.3 places anchor migration and failover details under `Payload.VCP-ANCHOR`, a payload namespace (not a §1.6 Core Module) that §5.1.2 did not list. `draft-vso-cpp-core-04` corrected the CPP expansion that §2.2.6 asked to be corrected |
| What is unchanged | All requirement identifiers, fields, wire formats and conformance levels; the profile registry (§4.5.2); the compatibility statuses in §10.4; CHANGE-001. This is not a vote under §10.3 |

The sentences this errata replaces were:

- §2.2.1: "nanosecond-precision timestamp synchronization at the highest tiers."
- §5.1.3: Gold target "Institutional".
- §11.4: "**Five individual Internet-Drafts submitted and active**: `draft-kamimura-vap-framework-01`, `draft-kamimura-scitt-vcp-03`, `draft-kamimura-rats-behavioral-evidence-02`, `draft-kamimura-scitt-refusal-events-03`, `draft-vso-cpp-core-03`."

### E-2026-10-27

| Field | Entry |
| --- | --- |
| ID | E-2026-10-27 |
| Date | 2026-10-27 JST |
| Affected sections | §5.1 (VCP status label and publication-status clarification); `spec/v1.2/README.md` (current VCP status table) |
| Reason | The current repository README distinguishes specification publication from implementation production readiness, but §5.1 and the version-directory status table still used "Production Ready". Their current labels now use "specification GA" with the same publication date and tag |
| What is unchanged | All normative requirements, requirement identifiers, fields, wire formats and conformance levels; the Released status in §4.5.2; the compatibility statuses in §10.4; the VCP GA declaration date and release tag; CHANGE-001, implementations, signed data, fixed distributions and K3. Historical wording remains a historical record. This is not a vote under §10.3 |

The status label this erratum replaces was:

- §5.1: "v1.2 Released (Production Ready, GA 2026-07-06; tag `v1.2.0`)".

### E-2026-11-05

| Field | Entry |
| --- | --- |
| ID | E-2026-11-05 |
| Date | 2026-11-05 JST |
| Affected sections | §10.1 (the vendor-neutrality sentence in the paragraph under the structure diagram); repository `README.md` (the same identity sentence) |
| Reason | Those sentences said, in the present tense, that VSO maintains strict vendor neutrality. VSO aims for vendor neutrality through public procedures and conflict-of-interest management. VSO is operated by VeritasChain Co., Ltd. The only registered CAB is that company, and it is not independent of the scheme owner |
| What is unchanged | The requirement that a CAB be independent of the scheme owner; the current-registry paragraph under §10.1; technical independent verification of evidence; independent external anchoring. No requirement identifier, field, wire format, or conformance level changes. This is not a vote under §10.3 |

The sentences this erratum replaces were:

- §10.1: "VSO maintains strict vendor neutrality (VSO Non-Endorsement Policy)."
- `README.md`: "VSO maintains strict vendor neutrality."

---

## Contact Information

**VeritasChain Standards Organization (VSO)**
Website: <https://veritaschain.org>
Email: <standards@veritaschain.org>
Technical: <technical@veritaschain.org>
GitHub: <https://github.com/veritaschain>

---

## Declaration

> **VAP (Verifiable AI Provenance Framework), as the uppermost conceptual layer of AI societal infrastructure, defines the foundational infrastructure for AI decision provenance in domains where system failure can cause serious and irreversible harm to human life, societal infrastructure, or democratic institutions.**
>
> VSO develops and maintains this framework as a **standards organization for AI decision provenance.** The comparison with W3C, IETF, IEEE, and FIX in the Normative Position Statement identifies the layer at which VSO operates; it is not a claim of equivalent status, recognition, or adoption.
>
> VCP is the first implementation profile of the VAP family; its integrity alignment and outstanding conformance mapping are recorded in §10.4, and full conformance to VAP v1.2 has not been established. CAP, CPP, and OAP extend the same Shared Assurance Core to content, capture, and observed-artifact provenance; DAP and SMP extend it across domains as cross-cutting capabilities.
>
> **What this framework does not do.** VAP makes AI decision records auditable, attributable, and — at anchor granularity — completeness-verifiable after the fact. It does not prevent, block, or intercept any AI behaviour, and it does not warrant that any recorded decision was correct, fair, or safe (§1.6). Events that were never measured are permanently outside its reach by construction, and no revision of this framework will change that.

---

*"Encoding Trust in the AI Age" — "Verify, Don't Trust"*

*End of Verifiable AI Provenance Framework (VAP) Specification — Working Draft 2 for the next revision (version unassigned, unadopted)*
