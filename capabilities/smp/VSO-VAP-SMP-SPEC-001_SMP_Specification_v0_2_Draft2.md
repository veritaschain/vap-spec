# VAP-SLEEP: Self-Modification Provenance (SMP)

## A Cross-Cutting VAP Capability — Technical Specification v0.2 (Working Draft)

---

**Document ID:** VSO-VAP-SMP-SPEC-001
**Common Name:** VAP-SLEEP
**Formal Designation:** Self-Modification Provenance (SMP)
**Status:** Working Draft (Pre-Release) — NOT an official release
**Version:** 0.2.0 (Draft 2)
**Supersedes:** 0.1.0 (2026-06-09)
**Revision note (Draft 2):** Draft 2 aligns the text with VAP v1.2.0 Draft 3 as published, per **VSO-VAP-SMP-RD-001**. The ten event types, the invariants, the conformance levels, the cadences and the section numbering are unchanged. The text dated 2026-06-10 is Draft 1.
**Date:** 2026-06-10 (Draft 1); 2026-11-29 (Draft 2)
**Maintainer:** VeritasChain Standards Organization (VSO)
**License:** CC BY 4.0 International
**Website:** https://veritaschain.org
**Contact:** standards@veritaschain.org
**GitHub:** https://github.com/veritaschain
**Framework target:** VAP Framework v1.2.0 Draft 3 (VSO-VAP-SPEC-001, published 2026-09-28). References of the form CH-xx are to VSO-VAP-CHANGE-001, a normative annex of that specification (§1.7); where the two differ, the specification prevails.

> **Maturity notice.** This is an early-stage working draft authored under the VSO. It has not been adopted by any standards body, is not endorsed by any AI provider, and has no implementation or conformance test suite. As of 29 November 2026 VAP has no external implementation and no Evidence Pack accepted in any proceeding. Event names, field names, and invariant formulations are provisional and expected to change. It is published for technical discussion, not for production conformance claims.

> **What changed in v0.2.** v0.2.0 is a **breaking revision** of the v0.1.0 working draft. It repairs two internal contradictions (anchorless lowest tier vs. §5.3/§6.3; Invariant 3 prose vs. formula), renames the conformance levels to **SMP-Core / SMP-Standard / SMP-Full** to remove the tier-name collision with VCP's Silver/Gold/Platinum, aligns the event envelope, algorithm registry, timestamps, and policy identification with VAP v1.2 (VSO-VAP-CHANGE-001) and VCP v1.1/v1.2, renames `UPDATE_APPROVE` to `UPDATE_DECISION`, adds Invariant 5 (Production-Version Traceability) and rollback governance, defines the `EventHash`/`Signature` computation and the genesis sentinel, makes Invariant 4 actually third-party-verifiable (full-manifest Evidence Pack rule), and adopts the VAP ERASURE binding and privacy-hardened commitments. The full disposition is in **Annex A**. Because pre-1.0 minor versions carry breaking changes under SemVer, this is v0.2.0, not v0.1.1.

---

## Abstract

**VAP-SLEEP (Self-Modification Provenance, SMP)** is a proposed cross-cutting capability of the Verifiable AI Provenance Framework (VAP). It defines cryptographically verifiable evidence requirements for AI systems that **modify themselves after deployment** — consolidating operational memories into long-term parameters, generating synthetic rehearsal data, performing offline parameter updates, and promoting new model versions into production.

Where existing VAP profiles record what a deployed model *does* at inference time, VAP-SLEEP records how a deployed model *changes between versions*. It is a vocabulary of model-change events plus a set of completeness invariants that any domain profile (VCP, CAP, MAP, DVP, …) can bind into, so that a finance, content, or medical AI that updates itself can produce a tamper-evident record of the update.

**Core distinction:**
- C2PA proves *"this content was generated."*
- CAP-SRP records *"this request was refused."*
- VAP-SLEEP records *"this model version was derived from that one, by this process, on this data, with this evaluation, under this approval."*

VAP-SLEEP makes the recorded **process** of a model update verifiable. It does **not** attempt to prove what a model "semantically learned" — that is a distinct and largely intractable problem. The design follows the established result, in the machine-unlearning verification literature, that model changes cannot be verified by inspecting parameters and are better treated as a process-attestation problem (see §17 and Eisenhofer et al. in References).

**Motivating research.** The capability is motivated by the emergence of *sleep-mode learning* in large language models — most directly the proposal that LLMs adopt a "sleep" phase combining Memory Consolidation (via an upward "Knowledge Seeding" distillation) and "Dreaming" (RL-generated synthetic-data rehearsal) to enable continual learning without catastrophic forgetting (arXiv:2606.03979, Behrouz, Hashemi & Mirrokni, Google + Cornell, June 2026). Such systems make *post-deployment self-modification* a real audit surface. The common name "SLEEP" is drawn from this research; the formal designation is the metaphor-neutral "Self-Modification Provenance."

> **Disambiguation.** arXiv:2606.03979 ("Language Models Need Sleep: Learning to Self-Modify and Consolidate Memories") is distinct from the similarly titled arXiv:2605.26099 (fast-weights / KV-cache method, no continual learning) and from arXiv:2504.13171 ("Sleep-time Compute," offline precomputation). VAP-SLEEP is motivated by the *first* of these.

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Position within VAP Framework](#2-position-within-vap-framework)
3. [Conformance Language](#3-conformance-language)
4. [Terminology](#4-terminology)
5. [Threat Model](#5-threat-model)
6. [Event Model](#6-event-model)
7. [Data Model](#7-data-model)
8. [Completeness Invariants](#8-completeness-invariants)
9. [Integrity Layer](#9-integrity-layer)
10. [External Anchoring](#10-external-anchoring)
11. [Evidence Pack Structure](#11-evidence-pack-structure)
12. [Privacy-Preserving Verification](#12-privacy-preserving-verification)
13. [Third-Party Verification Procedure](#13-third-party-verification-procedure)
14. [Conformance Levels](#14-conformance-levels)
15. [Regulatory Mapping](#15-regulatory-mapping)
16. [Ecosystem Integration](#16-ecosystem-integration)
17. [Relationship to Prior Art](#17-relationship-to-prior-art)
18. [JSON Schema (Informative)](#18-json-schema-informative)
19. [Transparency Disclosure](#19-transparency-disclosure)
20. [References](#20-references)
- [Annex A: Disposition of v0.1 Review Findings (Change Log)](#annex-a-disposition-of-v01-review-findings-change-log)

---

## 1. Introduction

### 1.1 The Model-Change Opacity Problem

Traditional AI auditing assumes a model is a static artifact: trained once, then deployed and queried. Under that assumption, the audit question is *"for this input, what was the output?"* — which CAP-SRP and the other inference-time profiles address.

Sleep-mode and continual-learning systems break that assumption. A deployed model can ingest operational experience, consolidate it into its parameters during offline "sleep," rehearse on self-generated synthetic data, and wake up as a measurably different model. The audit surface expands accordingly:

> When an AI provider says "our deployed model was updated overnight, and nothing degraded," no independent party can verify which data the update was trained on, which data was excluded, which prior version it derived from, what the evaluation showed, or who approved the promotion.

This is the **model-change opacity problem**, and it is the dual of CAP-SRP's negative-proof problem. CAP-SRP addresses the gap between *"we blocked it"* and *verifiably* blocked it. VAP-SLEEP addresses the gap between *"we updated it safely"* and *verifiably* updated it.

### 1.2 Why This Matters Now

A continually self-modifying model can drift in ways that matter operationally and legally:

- It may absorb a customer's personal data into long-term parameters.
- It may amplify a bias through repeated synthetic-rehearsal cycles ("dreaming" on its own outputs).
- It may quietly change a refusal or risk threshold after an update.
- It may, in a financial setting, alter its trading logic overnight and produce a high-risk order the next morning.

In each case the conventional answer — *"the model decided that; the details are in the black box; we have logs but cannot guarantee their completeness"* — leaves no verifiable account of how the model came to behave that way. VAP-SLEEP does not prevent drift. It makes the recorded *process* of an update reconstructable and tamper-evident after the fact, so that responsibility for a recorded update can be attributed.

### 1.3 What VAP-SLEEP Is and Is Not

**VAP-SLEEP IS:**
- A cross-cutting VAP capability defining model-change (self-modification) events and invariants.
- A mechanism for recording the lineage and process of a post-deployment model update in a form a third party can verify.
- A vocabulary that domain profiles bind into (a trading AI uses it via VCP; a content AI via CAP).
- An open specification designed to compose with existing provenance infrastructure (OpenSSF Model Signing, in-toto, SCITT, C2PA).

**VAP-SLEEP IS NOT:**
- A method for proving what a model "knows" or "semantically learned" (see §1.4).
- A training framework, an MLOps platform, or a model registry.
- A guarantee that an update is safe, unbiased, or correct — only that its process is verifiably recorded.
- A legal requirement. No regulation mandates this specification (see §15).
- A claim of being the first cryptographic provenance system. It integrates existing primitives for the continual-learning case (see §17).

### 1.4 Process Provenance, Not Semantic Proof

VAP-SLEEP makes a deliberately bounded claim. It cannot prove that a model "truly learned" a fact, nor that it "forgot" another, because identical parameters can result from different training histories and parameter inspection does not reveal what was learned. What VAP-SLEEP *can* make verifiable is:

- which data became learning candidates, and which were excluded;
- which model version an update derived from;
- which training/consolidation and evaluation procedures ran, with what configuration;
- the measured performance and risk deltas before vs. after the update;
- who or what policy gate approved the promotion;
- when the new version became effective in production;
- and that, for anchored batches, later alteration of a record is detectable, and omission of a record from the batch after anchoring is detectable at anchor granularity.

This is process provenance, and it is tractable with standard cryptographic primitives. The semantic question is explicitly out of scope.

---

## 2. Position within VAP Framework

### 2.1 A Cross-Cutting Capability, Not a Domain Profile

Self-modification is not a domain. A finance AI, a content AI, and a medical AI can all sleep-learn. VAP-SLEEP is therefore defined **once, at the VAP-core level**, as a cross-cutting capability that domain profiles inherit — the same way VAP v1.2 consolidates the Completeness Invariant (CH-04), mandatory External Anchoring (CH-02), ERASURE (CH-05), RECOVERY constraints (CH-06), Policy Identification (CH-07), XREF (CH-08), and Evidence Packs (CH-09) at the Shared Assurance Core rather than redefining them per profile. VAP-SLEEP/SMP and DAP are the cross-cutting capabilities registered in VAP v1.2 §4.6.2; they inherit the Shared Assurance Core and are not part of it (§4.6.3 rule 2).

```
+--------------------------------------------------------------------+
|     VAP (Verifiable AI Provenance Framework) v1.2                  |
|     ---------------------------------------------                  |
|     Cross-domain framework for AI audit trails                     |
|     Conformance levels: VAP-Core / VAP-Standard / VAP-Full         |
|                                                                    |
|     Shared Assurance Core:                                         |
|       - External Anchoring (MUST, all levels — CH-02)              |
|       - Completeness Invariant (CH-04)                             |
|       - ERASURE / RECOVERY / XREF / Policy ID (CH-05..08)          |
|       - Evidence Pack (CH-09)                                      |
|                                                                    |
|     Cross-cutting capabilities (4.6.2; they inherit the Core):     |
|       - VAP-SLEEP / SMP (Self-Modification Provenance)  <-- THIS   |
|       - VAP-AGENT / DAP (Delegated Access Provenance)              |
|                                                                    |
|                          | published for / bound by                |
|                          v                                         |
|   +--------+ +--------+ +--------+ +--------+ +--------+           |
|   |  VCP   | |  CAP   | |  CPP   | |  DVP   | |  MAP   |  ...      |
|   | Finance| | Content| | Capture| |  Auto  | | Medical|           |
|   +--------+ +--------+ +--------+ +--------+ +--------+           |
|       |           |                                                |
|   VCP binds   CAP binds VAP-SLEEP                                  |
|   VAP-SLEEP   (a content model that self-modifies)                 |
|   (a trading model that self-modifies)                             |
+--------------------------------------------------------------------+
```

SMP is a cross-cutting capability registered in VAP v1.2 §4.6.2. A deployment invokes SMP alongside exactly one domain profile and MUST declare it in `profile_extension.capabilities` with `capability_id` `"SMP"` and the capability version (VAP v1.2 §4.5.3, §4.6.3 rule 1). The domain profile additionally publishes the items listed in (a) to (d) below.

VAP v1.2 defines no route for a deployment that no registered domain profile covers. Until it does, the standalone deployment mentioned in §10.3 cannot support a VAP conformance claim.

A domain profile that supports self-modifying systems **binds** VAP-SLEEP by publishing a binding annex that: (a) adopts the event types and invariants in this document; (b) declares which domain-specific fields attach to `MODEL_DEPLOY` (e.g., VCP attaches an algo-identification reference; MAP attaches an indication-scope reference); (c) maps SMP conformance levels into the profile's own conformance-tier tables (see §14.5 for the RECOMMENDED default mapping); and (d) where the profile uses a code-based `EventType` registry (VAP v1.2 §7.1 `event_type_code`), assigns registry codes or mnemonics for the ten SMP event types.

### 2.2 Orthogonality with CAP-SRP

VAP-SLEEP and CAP-SRP are two orthogonal axes of evidence over the *same* model. They compose; neither replaces the other.

| Axis | CAP-SRP (inference-time) | VAP-SLEEP (lifecycle-time) |
|------|--------------------------|-----------------------------|
| Unit of record | Per request | Per update / version |
| Question answered | "What was generated or refused?" | "How did the model change between versions?" |
| Example events | `GEN_ATTEMPT`, `GEN`, `GEN_DENY` | `SLEEP_START`, `MODEL_DEPLOY`, `EVAL_COMPLETE` |
| Completeness target | ∑ATTEMPT = ∑OUTCOMES | ∑SLEEP_START = ∑terminal outcomes |
| Incident role | "What the model did at the time" | "The lineage of the model that did it" |

In an incident review, the two axes interlock: CAP-SRP yields the refusal/generation record at time *T*; VAP-SLEEP yields the provenance chain of the exact model version that was live at *T*, including the update that produced it. A model-version reference field links an inference-time event to the `MODEL_DEPLOY` event of the model that produced it (see §7.6), and Invariant 5 (§8) makes the production-version timeline itself verifiable.

### 2.3 Layer Inheritance and the VCP Three-Layer Mapping

SMP maps onto the five layers of VAP v1.2 §3.1. VAP names its layers and does not number them; VCP numbers the three layers of its own integrity model (VCP v1.2 §6.0). **A reference to a layer by number, in this document or in the material a domain profile publishes under §2.1, therefore MUST name VCP** ("VCP Layer 2").

| VAP v1.2 layer | SMP material | Corresponding VCP integrity layer(s) |
|----------------|--------------|--------------------------------------|
| **Integrity Layer** (§4.1) | EventHash (RFC 8785), signatures, PrevHash chain, batch Merkle trees, external anchoring, AnchorRecords | VCP Layer 1 (Event Integrity), VCP Layer 2 (Collection Integrity), VCP Layer 3 (External Verifiability) |
| **Provenance Layer** (§4.2) | Actor (model and generator version), input (candidate, admitted, excluded, synthetic and training-input manifests), context (procedure and configuration identifiers), action (`CONSOLIDATE_RUN`, `DREAM_RUN`), outcome (`EVAL_COMPLETE` deltas, terminal events) | — |
| **Traceability Layer** (§4.3) | `SessionID`, `ChainID`, predecessor references, `DecisionRef` / `EvalRef`, `ModelDeployRef`, XREF (TRC-005) | — |
| **Accountability Layer** (§4.4) | `ApproverID`, `ApprovalGateID`, `OperatorID`, `UPDATE_DECISION`, Emergency Override | — |
| **Domain Profiles Layer** (§4.5) | The domain profile that invokes SMP | — |

### 2.4 VAP v1.2 Alignment Statement

> **Identifiers (Draft 2).** CH-xx labels in this document refer to change units of VSO-VAP-CHANGE-001, a normative annex of VAP v1.2 (§1.7). The corresponding VAP v1.2 identifiers are: INT-004 and INT-004a (CH-01), INT-006 (CH-02), INT-007 (CH-03), INT-008 (CH-04), §6.3 and §7.4 ERASURE (CH-05), INT-009 (CH-06), §7.1 policy identification (CH-07), TRC-005 (CH-08), §9.3 and §11.3 (CH-09), §4.1.5 and §6.2.2 (CH-10), §10.4 (CH-11). Where CHANGE-001 and the specification differ, the specification prevails.

This capability targets the VAP v1.2 requirement set and declares the following positions against it:

- **INT-003 (EventHash, RFC 8785):** adopted; computation defined normatively in §7.0.3.
- **INT-004 / INT-004a (Cryptographic Sequence Verifiability; PrevHash optional at framework level):** SMP exercises the profile authority granted by INT-004a and makes **PrevHash REQUIRED at all SMP levels** (§9.1), with the mechanism matrix and detection-latency disclosure required by INT-004 given in §9.2.
- **INT-005 (signatures SHOULD):** SMP **exceeds** the framework and makes per-event signatures REQUIRED at all levels, matching VCP practice.
- **INT-006 (external anchoring MUST, all levels):** adopted; there is **no anchorless SMP level** (§10, §14). This corrects v0.1, whose lowest tier had no anchoring requirement.
- **INT-007 (anchor continuity plan):** adopted at all levels (§10.3).
- **INT-008 (completeness binding in AnchorRecords; completeness-window disclosure):** adopted (§10.2, §14.4).
- **INT-009 / CH-06 (bounded, recorded, authorized recovery; Emergency Override):** instantiated for `MODEL_ROLLBACK` governance (§6.6).
- **CH-05 (ERASURE):** bound for crypto-shredding of captured candidates (§7.7, §12).
- **CH-07 (Policy Identification):** the SMP event envelope carries `PolicyID`, `ConformanceTier`, and `VerificationDepth` (§7.0.2). `vap_conformance` and `registration_policy.issuer`, which VAP v1.2 §7.1 marks REQUIRED, are not carried (§7.0.1, §19).
- **CH-08 (XREF):** cross-party co-logging of update sessions uses the VAP XREF mechanism unchanged (§7.6.2).
- **CH-10 (algorithm lifecycle):** SMP follows the algorithms and statuses of VAP v1.2 §4.1.5 and uses the identifier strings of the VCP algorithm registry (§9.3); it does not define its own enum values.
- **CH-11 (version compatibility):** SMP targets VAP v1.2 (VAP v1.2 §10.4 lists SMP v0.2.0 against the v1.2 requirement set); the envelope does not carry `vap_version` (§7.0.1); SMP and VAP/profile version numbers are independently assigned and related only through the compatibility matrix.

---

## 3. Conformance Language

The key words MUST, MUST NOT, REQUIRED, SHALL, SHALL NOT, SHOULD, SHOULD NOT, RECOMMENDED, NOT RECOMMENDED, MAY, and OPTIONAL in this document are to be interpreted as described in **BCP 14 (RFC 2119, as clarified by RFC 8174)** when, and only when, they appear in all capitals.

---

## 4. Terminology

| Term | Definition |
|------|------------|
| **VAP-SLEEP / SMP** | Self-Modification Provenance — this capability |
| **Self-modification** | Any post-deployment process that changes a deployed model's parameters or persistent state |
| **Update session** | A bounded offline episode (a "sleep") that may produce a new model version |
| **Memory consolidation** | Transfer of captured operational experience into long-term parameters |
| **Dreaming / synthetic rehearsal** | Generation and use of self-produced synthetic data during an update session |
| **Model version** | A specific, hash-identified set of model parameters in production at a given time |
| **Predecessor version** | The model version from which an update derives |
| **Genesis version** | The model as it stood at its initial (pre-self-modification) conformity assessment / release |
| **Current Production Version** | The unique model version effective in production at a given instant, as determined by the totally ordered sequence of `MODEL_DEPLOY` / `MODEL_ROLLBACK` events (Invariant 5) |
| **Candidate** | A captured operational datum eligible to influence a future update |
| **Capture window (of a session)** | The half-open interval from the `EffectiveFrom` of the most recent prior production-version transition (`MODEL_DEPLOY` or `MODEL_ROLLBACK`) up to the session's `SLEEP_START` timestamp; defines which candidates the session must account for (§6.5) |
| **Admitted set** | Candidates included in an update's training/consolidation |
| **Excluded set** | Candidates explicitly withheld from an update |
| **Synthetic set** | Self-generated rehearsal data produced during a session (`DREAM_RUN`) |
| **Eval delta** | Measured difference in performance/risk metrics between predecessor and updated version |
| **Decision gate** | The human or policy mechanism that records the promotion (or rollback) decision (`UPDATE_DECISION`) |
| **Emergency Override** | An expedited `MODEL_ROLLBACK` executed before its governance record, subject to bounded post-hoc authorization per VAP v1.2 INT-009 (§6.6) |
| **SMP invariants** | The accounting properties of §8 (session resolution, lineage continuity, decision precedence, data-admissibility closure, training-input closure, production-version traceability). They are distinct from the VAP **Completeness Invariant** (INT-008), which concerns omission from an anchored batch after anchoring |
| **ChainID** | UUIDv7 identifying one SMP event chain; exactly one chain exists per (operator, model lineage) pair, rooted at the genesis version |
| **AnchorRecord** | The VAP record binding a batch Merkle root (or a single governance EventHash) to an external anchor, including event count, first/last EventIDs, and PolicyID (INT-008) |
| **External anchor** | A timestamp/inclusion proof from an independent third-party service |

---

## 5. Threat Model

### 5.1 Nature of the Threat Model (Forward-Looking)

Unlike CAP-SRP, which is grounded in documented inference-time incidents (e.g., the January 2026 Grok NCII incident), VAP-SLEEP addresses an audit surface that is, at the time of writing, largely **anticipated** rather than realized: production sleep-mode / continual self-modification is at the research stage (§Abstract). The threat model below is therefore stated as the set of failure modes a self-modifying deployment *would* create, not as a record of past events.

### 5.2 Adversarial Capabilities

VAP-SLEEP, like all VAP capabilities, assumes the operator may be adversarial or merely negligent.

| Threat | Description | VAP-SLEEP Mitigation |
|--------|-------------|----------------------|
| **Silent update** | Deploying a self-modified version with no recorded session | A session recorded as started and never resolved is a violation of Invariant 1. A version change with no recorded session at all is not revealed by the SMP chain alone: it is detectable only by reference to another record — an inference-time event whose `ModelVersionHash` differs from the Current Production Version (Invariant 5 (b), where the invoking profile records it) or an artifact signature log entry with no corresponding `MODEL_DEPLOY`. Where no such record exists it is outside the reach of this specification (VAP v1.2 Appendix A, Pre-measurement drop) |
| **Orphan version / model swap** | Promoting a model with no recorded derivation | Invariant 2 (Lineage Continuity) |
| **Backdated governance** | Deploying first, then constructing approval/eval records | Invariant 3 (Decision Precedence) + pre-deployment anchoring |
| **Selective training data** | Quietly including or excluding candidate data | Invariant 4 (Data Admissibility Closure) + full-manifest Evidence Pack (§11) |
| **Eval laundering** | Claiming "nothing degraded" without verifiable metrics | `EVAL_COMPLETE` with pre-deployment-anchored deltas; third-party eval attestation (SMP-Full SHOULD, §14.3) |
| **Silent rollback** | Reverting a bad update to hide it | `MODEL_ROLLBACK` governance (§6.6) + Invariant 5 (Production-Version Traceability) + `ModelDeployRef` on inference-time events (§7.6) |
| **Manifest substitution** | Altering admitted/excluded data after the fact | Manifest Merkle roots committed in signed, anchored events; full manifests in the Evidence Pack |
| **Chain rewrite by key holder** | Operator re-signs a rewritten chain with its own key | External anchoring (MUST at all levels): a rewrite is detectable against anchored roots and hashes |

### 5.3 Critical Requirement: Pre-Deployment Anchoring of Governance Events

**`UPDATE_DECISION` (with `Decision = APPROVED`) and the `EVAL_COMPLETE` it references MUST be externally anchored before the corresponding `MODEL_DEPLOY` takes effect.** An approval or evaluation anchored *after* deployment provides no tamper-evidence — it is exactly the backdating that Invariant 3 is meant to make detectable. This requirement applies at **all SMP conformance levels** (see §10, §14); v0.1's anchorless lowest tier, under which this clause was unsatisfiable, is removed.

### 5.4 Trust Assumptions and Residual Limits

VAP-SLEEP's cryptographic properties hold only if:

1. **At least one external anchor is honest** — full collusion of all anchoring services with the operator defeats timeline integrity.
2. **Cryptographic primitives remain secure** — SHA-256 collision resistance, Ed25519 unforgeability.
3. **The genesis version is authentically bound** — the lineage chain is only as trustworthy as its root.
4. **Manifests are content-addressed** — admitted/excluded/synthetic sets are committed as cryptographic commitments, so the recorded data cannot be swapped without detection.

And it explicitly does **not** guarantee:

5. **Evaluation veracity.** Anchoring an `EVAL_COMPLETE` shows that the recorded deltas existed at the anchor time; it does not prove the evaluation was run honestly or competently. The eval is operator-attested. SMP-Full RECOMMENDS an independent third-party evaluation attestation reference (§14.3); the annual third-party audit partially addresses the residue.
6. **Capture completeness relative to real traffic.** SMP makes closure over *captured* candidates checkable (Invariant 4). Whether every relevant operational datum was captured at all is delegated to the binding inference-time profile, whose own completeness invariants apply. Binding annexes SHOULD define a reconciliation check between inference-event counts and `WAKE_CAPTURE` counts (informative).
7. **Actual training-data consumption.** What the training process physically read is attested (Invariant 4a), not cryptographically proven — consistent with the process-provenance stance of §1.4.
8. **Actual effective time.** `EffectiveFrom` is a value the operator declares. Invariant 3 establishes that the governance records were anchored before the declared time. Whether the declared time is the time at which the version actually began to serve is not established by the SMP chain alone; it is checkable only against other records — inference-time events carrying `ModelVersionHash` (Invariant 5 (b)) or the artifact signature log (§16).

---

## 6. Event Model

### 6.1 The Ten Event Types

| Event Type | Description | Trigger | Role |
|------------|-------------|---------|------|
| **WAKE_CAPTURE** | One or more operational data are recorded as candidates for a future update (single or batch form, §7.1) | During normal ("wake") operation | Input / candidate |
| **SLEEP_START** | An offline update session begins | Start of a self-modification episode | **Counter (attempt)** |
| **CONSOLIDATE_RUN** | A memory-consolidation / knowledge-seeding step executes | Within a session | Intermediate |
| **DREAM_RUN** | Synthetic rehearsal ("dreaming") data is generated/used | Within a session | Intermediate |
| **EVAL_COMPLETE** | Post-update regression/safety evaluation completes | After candidate model is produced | Intermediate (gating) |
| **UPDATE_DECISION** | A governance decision is recorded (`Decision = APPROVED \| REJECTED`; `DecisionScope = PROMOTION \| ROLLBACK`) | Decision gate | Decision |
| **UPDATE_REJECT** | The candidate update is rejected; session ends without deployment | `UPDATE_DECISION(REJECTED)` or gating failure | **Outcome (terminal)** |
| **MODEL_DEPLOY** | The updated version is promoted to production | Promotion | **Outcome (terminal, success)** |
| **MODEL_ROLLBACK** | A deployed version is reverted to a prior version | Post-deployment correction (§6.6) | Production-version transition (non-session) |
| **SLEEP_ABORT** | The session terminates abnormally without an approved, deployable update | Error/interrupt | **Outcome (terminal, error)** |

> **Rename note (v0.2).** v0.1's `UPDATE_APPROVE` carried `Decision = APPROVED|REJECTED`, so an event named "approve" could record a rejection, and a rejection produced two near-duplicate records. The event is renamed **`UPDATE_DECISION`**; `UPDATE_REJECT` remains the dedicated terminal event so that Invariant 1's terminal set stays a closed, mutually exclusive enum, structurally parallel to CAP-SRP's pattern (a pre-evaluation counter, intermediate states, and a closed set of terminal outcomes).

In addition to the ten SMP event types, implementations performing crypto-shredding of captured candidates MUST emit the framework-level **ERASURE** event inherited from VAP v1.2 (CH-05); see §7.7. ERASURE is part of the VAP Shared Assurance Core, not an SMP-specific type.

### 6.2 Lifecycle State Diagram

```
[normal operation]
   | (continuously)
   v
WAKE_CAPTURE*  ---------------- candidates accumulate (capture window, §6.5)
   |
   v
SLEEP_START  ===================== (ATTEMPT: one per session)
   |
   +--> CONSOLIDATE_RUN*   (>=0)
   +--> DREAM_RUN*         (>=0)
   |
   v
EVAL_COMPLETE              (>=1 required before a PROMOTION decision)
   |
   v
UPDATE_DECISION (PROMOTION) --- Decision = REJECTED --->  UPDATE_REJECT   [TERMINAL]
   | Decision = APPROVED  (anchored before deploy, §5.3)
   v
MODEL_DEPLOY               [TERMINAL, success]
   |
   +--> (later) MODEL_ROLLBACK --> reverts production to a prior version (§6.6)
   |
   ( abnormal exit at any point ) ----------->  SLEEP_ABORT   [TERMINAL, error]
```

Exactly one terminal event (`MODEL_DEPLOY`, `UPDATE_REJECT`, or `SLEEP_ABORT`) MUST close each `SLEEP_START`. `MODEL_ROLLBACK` is **not** a session terminal: it occurs outside any update session and is governed by §6.6.

### 6.3 Timing Requirements

| Event / pair | Requirement | Levels |
|--------------|-------------|--------|
| Update episode begins → `SLEEP_START` logged | ≤ 1 second, and before any parameter modification (§6.4) | All |
| Terminal outcome occurrence → outcome event logged | ≤ 1 second | All |
| `EVAL_COMPLETE` → external anchor | ≤ 1 hour, and **before** the referencing `MODEL_DEPLOY` is effective | All |
| `UPDATE_DECISION` → external anchor | ≤ 1 hour; for `Decision = APPROVED, DecisionScope = PROMOTION`, **before** `MODEL_DEPLOY` is effective | All |
| `MODEL_DEPLOY` → external anchor | ≤ 24 hours | SMP-Core, SMP-Standard |
| `MODEL_DEPLOY` → external anchor | ≤ 1 hour | SMP-Full |
| `MODEL_DEPLOY` effective in production | MUST NOT precede the anchoring of its referenced `UPDATE_DECISION(APPROVED)` and `EVAL_COMPLETE` | All |
| `MODEL_ROLLBACK` occurrence → event logged | ≤ 1 second | All |
| `MODEL_ROLLBACK` → external anchor | ≤ 1 hour | All |
| Emergency-Override `MODEL_ROLLBACK` → confirming `UPDATE_DECISION(DecisionScope=ROLLBACK)` logged and anchored | ≤ 24 hours | All |

### 6.4 Critical Requirement: Session-Start Logging Before Modification

**The `SLEEP_START` event MUST be logged before any parameter modification begins**, and MUST record the predecessor version hash. Without session-start logging, an operator could run an update, decide it is unfavorable, and never record that a session occurred — the lifecycle analog of CAP-SRP's pre-evaluation logging requirement.

### 6.5 Capture Window

Each session's `CandidateManifestRoot` (§7.2) commits exactly the candidates whose `WAKE_CAPTURE` timestamps fall within the session's **capture window**: the half-open interval `( EffectiveFrom(latest prior production-version transition), Timestamp(SLEEP_START) ]`, where a production-version transition is a `MODEL_DEPLOY` or `MODEL_ROLLBACK`. Consequences (normative):

- Sessions ending in `UPDATE_REJECT` or `SLEEP_ABORT` do **not** advance the window; their candidates are re-presented to the next session and MUST be accounted for again (admitted or excluded) there.
- A `MODEL_ROLLBACK` advances the window: candidates captured before the rollback remain attributable to the rolled-back era and MUST NOT silently leak into post-rollback sessions; a post-rollback session's window begins at the rollback's `EffectiveFrom`. Candidates from before the rollback MAY be re-introduced only by explicit listing in the new session's candidate manifest (they then appear in `Admitted`/`Excluded` accounting like any candidate).
- Candidates captured *during* a session (systems that keep serving while sleeping) belong to the **next** window.

### 6.6 MODEL_ROLLBACK Governance (Bounded, Recorded, Authorized)

A rollback is a production model change and MUST NOT be a governance-free path. Per VAP v1.2 INT-009, every `MODEL_ROLLBACK` MUST be **bounded, recorded, and authorized**:

1. **Recorded.** The `MODEL_ROLLBACK` event MUST identify `RollbackFromVersionID/Hash`, `RollbackToVersionID/Hash`, `Reason`, `OperatorID`, and `EffectiveFrom`, and MUST be anchored within 1 hour (§6.3). Rollback events MUST NOT be filtered from anchor batches.
2. **Authorized — normal path.** A `MODEL_ROLLBACK` SHOULD be preceded by an anchored `UPDATE_DECISION` with `DecisionScope = ROLLBACK, Decision = APPROVED` referencing the target version.
3. **Authorized — Emergency Override.** Where waiting for governance would prolong active harm, the rollback MAY take effect immediately with `EmergencyOverride = true`. A confirming `UPDATE_DECISION (DecisionScope = ROLLBACK)` by an identified human (`ApproverID`) MUST be logged **and anchored within 24 hours**, referencing the rollback event. Emergency Overrides MUST be flagged in conformance reporting (INT-009).
4. **Bounded.** The rollback target MUST be a version previously recorded as a `MODEL_DEPLOY` `NewVersion` (or the genesis version) on the same `ChainID`. Rolling "back" to a never-deployed version is non-conformant (it is a silent update).
5. **Lineage.** A rollback is a production-version transition for Invariant 5 and for the capture window (§6.5), but does not create a new model version; the next `MODEL_DEPLOY` after a rollback records the rollback target as its predecessor (Invariant 2).

---

## 7. Data Model

### 7.0 Common Event Envelope

#### 7.0.1 Envelope fields

All SMP events share the following envelope. Field naming is PascalCase, matching the VCP/CAP profile convention (the invoking profile's serialization governs on the wire; the mapping to the VAP v1.2 §7.1 common structure is stated at the end of this subsection).

```json
{
  "EventID": "01996f10-0001-7000-8000-000000000001",
  "ChainID": "01996f00-0000-7000-8000-000000000000",
  "PrevHash": "0000000000000000000000000000000000000000000000000000000000000000",
  "Timestamp": "1780970460000000000",
  "TimestampISO": "2026-06-09T02:01:00.000000000Z",
  "ClockSyncStatus": "BEST_EFFORT",
  "EventType": "WAKE_CAPTURE",
  "SessionID": "01996f20-0000-7000-8000-000000000000",
  "PolicyID": "org.example.ai:smp-prod-2026",
  "ConformanceTier": "SMP_STANDARD",
  "VerificationDepth": {
    "SequenceMechanisms": ["PREV_HASH", "MERKLE", "EXTERNAL_ANCHOR"],
    "MerkleProofRequired": true,
    "ExternalAnchorRequired": true
  },
  "HashAlgo": "SHA256",
  "SignAlgo": "ED25519",
  "EventHash": "<64 lowercase hex chars>",
  "Signature": "<base64>",
  "PQCSignAlgo": null,
  "PQCSignature": null
}
```

| Field | Req. | Notes |
|-------|------|-------|
| `EventID`, `ChainID` | REQUIRED | UUIDv7 (RFC 9562). One `ChainID` per (operator, model lineage), rooted at genesis |
| `PrevHash` | REQUIRED | `EventHash` of the immediately preceding event on the chain; **genesis sentinel is `"0" × 64`** (64 ASCII zeros). The `sha256:` URI prefix used in v0.1 is removed — `HashAlgo` already declares the algorithm |
| `Timestamp` / `TimestampISO` | REQUIRED | **Dual format**: nanoseconds since Unix epoch (UTC) in the int64 range, written as a decimal string (VAP v1.2 §7.2), + ISO 8601 string with timezone. They MUST denote the same instant |
| `ClockSyncStatus` | OPTIONAL (RECOMMENDED) | VCP enum (`PTP_LOCKED`/…/`BEST_EFFORT`/`UNRELIABLE`). Update cadences rarely need sub-second precision, but the field preserves family-wide verifier logic |
| `EventType` | REQUIRED | String mnemonic from §6.1 (plus inherited `ERASURE`). Binding profiles with code-based registries assign codes in their binding annex (§2.1d) |
| `SessionID` | Conditional | UUIDv7; REQUIRED on session-scoped events (`SLEEP_START` … terminal); absent on `WAKE_CAPTURE`, `MODEL_ROLLBACK`, `ERASURE` |
| `PolicyID`, `ConformanceTier`, `VerificationDepth` | REQUIRED | Policy Identification per VAP v1.2 CH-07 / VCP v1.1 §5.5; see §7.0.2 |
| `HashAlgo`, `SignAlgo` | REQUIRED | Values from the framework algorithm registry only (§9.3) |
| `EventHash`, `Signature` | REQUIRED | Computed per §7.0.3 |
| `PQCSignAlgo`, `PQCSignature` | OPTIONAL | Hybrid dual signature per VAP v1.2 CH-10 |

**Mapping to the VAP v1.2 §7.1 common structure (Draft 2).** The mapping is stated here and is not left to the invoking profile.

| VAP v1.2 §7.1 member | SMP envelope | Note |
|----------------------|--------------|------|
| `vap_version` | — | Not carried. Supplied by the invoking profile until this envelope is revised |
| `profile.id`, `profile.version` | — | The domain profile that invokes SMP |
| `policy.policy_id` | `PolicyID` | |
| `policy.conformance_level` | `ConformanceTier` | The SMP level or the invoking profile's tier (§7.0.2) |
| `policy.vap_conformance` | — | REQUIRED in VAP v1.2; not carried |
| `policy.registration_policy.issuer` | — | REQUIRED in VAP v1.2; not carried |
| `policy.verification_depth` | `VerificationDepth` | |
| `header.event_id` | `EventID` | |
| `header.trace_id` | — | Not carried. `SessionID` groups session-scoped events; `ChainID` identifies the chain |
| `header.timestamp_int`, `header.timestamp_iso` | `Timestamp`, `TimestampISO` | `Timestamp` is a decimal string (VAP v1.2 §7.2) |
| `header.event_type` | `EventType` | |
| `security.event_hash`, `prev_hash`, `hash_algo`, `signature`, `sign_algo`, `pqc_signature`, `pqc_sign_algo` | `EventHash`, `PrevHash`, `HashAlgo`, `Signature`, `SignAlgo`, `PQCSignature`, `PQCSignAlgo` | |

The members marked "not carried" are a known gap of this draft (§19). Counts in the examples below (`BatchSize`, `CandidateCount`) are written as JSON numbers; their representation is provisional until the framework's numeric question is decided (§19).

#### 7.0.2 Policy Identification

`PolicyID` follows the reverse-domain convention (`<reverse_domain>:<local_id>`, VCP v1.1 §5.5.4; no central registry — uniqueness derives from domain ownership). `ConformanceTier` carries the operative SMP claim (`SMP_CORE | SMP_STANDARD | SMP_FULL`); when SMP is bound by a domain profile, the binding annex states whether the profile tier (e.g., `GOLD`) or the SMP level appears here, and the §14.5 mapping makes the two interconvertible. `VerificationDepth.SequenceMechanisms` self-declares the sequencing mechanisms a verifier should apply (operationalizing VAP INT-004); for SMP all three of `PREV_HASH`, `MERKLE`, `EXTERNAL_ANCHOR` are always present.

#### 7.0.3 EventHash and Signature Computation (Normative)

1. Construct the event object **without** the fields `EventHash`, `Signature`, and `PQCSignature` (all other fields, including `PrevHash`, are included).
2. Canonicalize per **RFC 8785 (JCS)**.
3. `EventHash` = lowercase-hex digest of the canonical octets under `HashAlgo`.
4. `Signature` = signature under `SignAlgo` over the raw digest octets (the hex-decoded `EventHash`), base64-encoded. `PQCSignature`, when present, is computed identically under `PQCSignAlgo` over the same octets.

This makes every event independently re-verifiable from its serialized form plus the operator's public key(s), and makes the chain check `PrevHash(eᵢ₊₁) = EventHash(eᵢ)` well-defined.

### 7.1 WAKE_CAPTURE Event

Single-candidate form:

```json
{
  "EventType": "WAKE_CAPTURE",
  "CandidateID": "01996f10-0001-7000-8000-0000000000aa",
  "CandidateCommitment": "7f83b1657ff1fc53b92dc18148a1d65dfc2d4b1fa3d677284addd200126d9069",
  "CommitmentScheme": "CIPHERTEXT_HASH",
  "SourceType": "USER_INTERACTION",
  "ContainsPersonalData": true,
  "RetentionClass": "consolidation-candidate",
  "...": "common envelope fields per §7.0"
}
```

Batch form (for high-traffic capture; one chained event commits an interval of candidates):

```json
{
  "EventType": "WAKE_CAPTURE",
  "BatchSize": 5012,
  "CandidateBatchRoot": "<RFC 6962 root over the batch's CandidateCommitments, §8 canonical form>",
  "FirstCandidateID": "01996f10-0001-7000-8000-0000000000aa",
  "LastCandidateID": "01996f10-0001-7000-8000-000000001416",
  "CaptureWindowStart": "2026-06-09T02:00:00.000000000Z",
  "CaptureWindowEnd": "2026-06-09T03:00:00.000000000Z",
  "ContainsPersonalData": true,
  "...": "common envelope fields per §7.0"
}
```

**Commitment construction (normative).** Raw content MUST NOT be stored in the audit log (§12). `CandidateCommitment` MUST NOT be an unsalted hash of plaintext: short or low-entropy operational data (names, messages, account references) would be exposed to dictionary confirmation against an append-only, externally anchored log. Permitted `CommitmentScheme` values:

| Scheme | Construction | Notes |
|--------|--------------|-------|
| `CIPHERTEXT_HASH` (RECOMMENDED) | `HashAlgo` digest of the AES-256-GCM ciphertext of the candidate under its per-candidate DEK | Pairs with crypto-shredding: destroying the DEK (§7.7) also destroys plaintext↔commitment linkability |
| `HMAC_COMMITMENT` | HMAC-`HashAlgo` over plaintext under a per-chain `CaptureCommitmentKey` held by the operator | Supports dedup across candidates; key compromise re-enables dictionary attacks |

`ContainsPersonalData` (renamed from v0.1's `ContainsPII` to match EU terminology) flags candidates subject to crypto-shredding and the ERASURE binding (§7.7).

### 7.2 SLEEP_START Event

```json
{
  "EventType": "SLEEP_START",
  "SessionID": "01996f20-0000-7000-8000-000000000000",
  "PredecessorVersionID": "model-v41",
  "PredecessorVersionHash": "1f0e...<64 hex>",
  "ExecutionEnvironmentHash": "c0ff...<64 hex>",
  "CandidateManifestRoot": "9a8b...<64 hex>",
  "CandidateCount": 10423,
  "CaptureWindow": { "From": "2026-06-01T03:00:00.000000000Z", "To": "2026-06-09T02:30:00.000000000Z" },
  "ScheduledProcedureID": "org.example.ai:smp.sleep.v1",
  "...": "common envelope fields per §7.0"
}
```

`CandidateManifestRoot` is the Merkle root (canonical form, §8) over all `CandidateCommitment` values in the session's capture window (§6.5) — the basis for Invariant 4. `CaptureWindow` restates the window bounds explicitly so a verifier can select the in-scope `WAKE_CAPTURE` events without recomputing transitions.

### 7.3 CONSOLIDATE_RUN / DREAM_RUN Events

```json
{
  "EventType": "CONSOLIDATE_RUN",
  "SessionID": "01996f20-0000-7000-8000-000000000000",
  "ProcedureID": "org.example.ai:knowledge-seeding.v1",
  "AdmittedManifestRoot": "aa11...<64 hex>",
  "ExcludedManifestRoot": "bb22...<64 hex>",
  "TrainingInputRoot": "cc33...<64 hex>",
  "Hyperparameters": { "method": "generalized-distillation", "config_hash": "dd44...<64 hex>" },
  "...": "common envelope fields per §7.0"
}
```

```json
{
  "EventType": "DREAM_RUN",
  "SessionID": "01996f20-0000-7000-8000-000000000000",
  "GeneratorVersionHash": "1f0e...<64 hex>",
  "Seed": "0x5eed",
  "GenerationConfigHash": "ee55...<64 hex>",
  "SyntheticManifestRoot": "ff66...<64 hex>",
  "...": "common envelope fields per §7.0"
}
```

The session-wide union of `Admitted` and `Excluded` MUST partition the candidate set committed at `SLEEP_START` (Invariant 4), and `TrainingInputRoot` MUST commit a subset of `Admitted ⊎ Synthetic` (Invariant 4a). `DREAM_RUN` records synthetic data as its own manifest so self-generated rehearsal data is provenance-tracked, not silently introduced; `GeneratorVersionHash` binds the generator to a concrete version hash rather than v0.1's informal `"self-v41"` label.

### 7.4 EVAL_COMPLETE Event

```json
{
  "EventType": "EVAL_COMPLETE",
  "SessionID": "01996f20-0000-7000-8000-000000000000",
  "EvalSuiteID": "org.example.ai:smp.eval.regression.v1",
  "CandidateVersionHash": "42aa...<64 hex>",
  "PerformanceDelta": { "babilong_acc": "+0.7", "translation_retention": "+2.1" },
  "RiskDelta": { "refusal_rate": "-0.3", "volatility_tolerance": "-3.2" },
  "GatingResult": "PASS",
  "EvalAttestationRef": null,
  "...": "common envelope fields per §7.0"
}
```

Deltas are expressed relative to the predecessor version. A negative safety/risk delta (e.g., `volatility_tolerance: -3.2`) is recorded regardless of `GatingResult`; the record exists to make degradation auditable, not to be suppressed. `EvalAttestationRef` MAY reference an independent third party's signed attestation of the evaluation run (SHOULD at SMP-Full, §14.3); see §5.4(5) for why anchoring alone does not establish eval veracity.

### 7.5 UPDATE_DECISION / MODEL_DEPLOY / MODEL_ROLLBACK / Terminal Events

```json
{
  "EventType": "UPDATE_DECISION",
  "SessionID": "01996f20-0000-7000-8000-000000000000",
  "DecisionScope": "PROMOTION",
  "Decision": "APPROVED",
  "ApproverID": "appr_h7g8i9j0k1",
  "ApprovalGateID": "org.example.ai:policy-gate.prod.v2",
  "EvalRef": "01996f20-0005-7000-8000-000000000005",
  "...": "common envelope fields per §7.0"
}
```

```json
{
  "EventType": "MODEL_DEPLOY",
  "SessionID": "01996f20-0000-7000-8000-000000000000",
  "NewVersionID": "model-v42",
  "NewVersionHash": "42ff...<64 hex>",
  "PredecessorVersionID": "model-v41",
  "PredecessorVersionHash": "1f0e...<64 hex>",
  "DecisionRef": "01996f20-0006-7000-8000-000000000006",
  "EvalRef": "01996f20-0005-7000-8000-000000000005",
  "EffectiveFrom": "2026-06-09T03:00:00.000000000Z",
  "ArtifactSignatureRef": "oms://sigstore/rekor/<index>",
  "...": "common envelope fields per §7.0"
}
```

```json
{
  "EventType": "MODEL_ROLLBACK",
  "RollbackFromVersionID": "model-v42",
  "RollbackFromVersionHash": "42ff...<64 hex>",
  "RollbackToVersionID": "model-v41",
  "RollbackToVersionHash": "1f0e...<64 hex>",
  "Reason": "post-deployment risk regression detected",
  "OperatorID": "op_a1b2c3d4e5",
  "EmergencyOverride": true,
  "DecisionRef": null,
  "EffectiveFrom": "2026-06-09T09:30:00.000000000Z",
  "...": "common envelope fields per §7.0"
}
```

`ApproverID` and `OperatorID` follow VCP pseudonymization practice (cf. VCP `AccountID`/`OperatorID`): the value MUST be a salted pseudonym or a credential reference resolvable by authorized auditors, never a bare hash of a guessable identity (a bare hash of an employee email is dictionary-recoverable and proves nothing to outsiders). At SMP-Full, `ApproverID` MUST be bound to a verifiable identity credential (§14.3). `MODEL_DEPLOY.DecisionRef` MUST reference an `UPDATE_DECISION` in the same session with `DecisionScope = PROMOTION, Decision = APPROVED`, and `EvalRef` MUST equal that decision's `EvalRef` (Invariant 3). `ArtifactSignatureRef` SHOULD reference the OpenSSF Model Signing / Sigstore transparency-log entry for the deployed artifact (§16), binding the lineage record to the signed model binary. `UPDATE_REJECT` and `SLEEP_ABORT` carry the `SessionID` and a `Reason`, and close the session as terminal outcomes.

### 7.6 Cross-References

#### 7.6.1 Intra-operator: inference events → model version

A binding profile SHOULD add a **`ModelDeployRef`** field (the `EventID` of the producing version's `MODEL_DEPLOY`) and/or a **`ModelVersionHash`** field to its inference-time events (e.g., a CAP-SRP `GEN_DENY`):

```json
{
  "ModelDeployRef": "01996f20-0007-7000-8000-000000000007",
  "ModelVersionHash": "42ff...<64 hex>"
}
```

This is the link that makes incident reconstruction across the two axes possible (§2.2), and it is what renders a *silent rollback* detectable: an inference event whose `ModelVersionHash` differs from the Current Production Version implied by the SMP chain (Invariant 5) is itself evidence. (v0.1's ad-hoc snake_case `cross_reference` object is removed.)

#### 7.6.2 Cross-party: co-logged update sessions

Where an external party (independent auditor, regulator observer, model-hosting platform) co-logs update sessions, implementations MUST use the **VAP XREF mechanism unchanged** (VAP v1.2 CH-08 / VCP v1.1 §5.6): shared `CrossReferenceID` (UUID v4/v7), declared `PartyRole` (`INITIATOR | COUNTERPARTY | OBSERVER`), independent anchoring per party, and the common reconciliation enums (`PENDING/MATCHED/DISCREPANCY/TIMEOUT`; `INFO/WARNING/CRITICAL`). Typical SMP instantiation: operator = INITIATOR, external auditor = OBSERVER over governance events.

### 7.7 ERASURE Binding (inherited from VAP v1.2 CH-05)

When the plaintext of a captured candidate is rendered irrecoverable by destruction of its per-candidate DEK (crypto-shredding), the implementation MUST record a framework **ERASURE** event on the same chain, with the members of the VAP v1.2 §6.3.3 abstract schema, written here in the PascalCase of the SMP envelope (VCP v1.2 as released encodes ERASURE differently, as `ErasureDetails`, and publishes no mapping to VAP v1.2 §6.3.3):

| Field | Req. | SMP usage |
|-------|------|-----------|
| `ErasureTargetEventIDs` | REQUIRED | The `WAKE_CAPTURE` EventID(s) (and `CandidateID`s, via an SMP extension field `ErasureTargetCandidateIDs`; whether an added member is consistent with VAP v1.2 §4.6.3 rule 2 is undecided, §19) whose candidates are shredded |
| `ErasureReason` | REQUIRED | `SUBJECT_REQUEST \| RETENTION_EXPIRED \| LEGAL_ORDER` |
| `KeyDestructionProof` | REQUIRED | HSM/KMS attestation of DEK destruction |
| `RetentionExemption` | OPTIONAL | Legal basis where a retention duty overrides erasure |
| `OperatorID` | REQUIRED | Actor authorizing the erasure |

ERASURE MUST NOT delete, rewrite, or re-hash any prior event; original EventHashes, manifest roots, Merkle inclusion, and external anchors remain verifiable, and Invariants 1–5 remain checkable over commitments after shredding. The legal scope clause of VAP v1.2 §6.3.4 applies (crypto-shredding *may support* erasure obligations; it is not a legal determination).

---

## 8. Completeness Invariants

> **Terminology (Draft 2).** The invariants below are *SMP invariants*. In VAP v1.2, "Completeness Invariant" names INT-008 only: the detectability, at anchor granularity, of omission from an anchored batch after anchoring.

VAP-SLEEP defines **five** invariants, extending the CAP-SRP pattern. An implementation at SMP-Standard or above MUST be able to demonstrate all five over any audited window; SMP-Core MUST satisfy them but is only required to demonstrate Invariants 1–3 on demand (§14.1).

> **Windowing note (normative).** Invariant 1 is evaluated over closed sessions. A `SLEEP_START` whose terminal event falls outside the audited window is reported as *open at window edge*, not as a violation; auditors MUST be able to resolve it against the adjacent window.

### Invariant 1 — Session Resolution

Every update session that begins has exactly one terminal outcome. No silent updates.

```
∑ SLEEP_START = ∑ MODEL_DEPLOY + ∑ UPDATE_REJECT + ∑ SLEEP_ABORT
```

### Invariant 2 — Version Lineage Continuity

Every deployed version derives from exactly one predecessor that is itself a prior `MODEL_DEPLOY` `NewVersion` on the chain, the target of a prior `MODEL_ROLLBACK`, or the authenticated genesis version. No orphan versions.

```
∀ d ∈ MODEL_DEPLOY :
    PredecessorOf(d) ∈ { genesis } ∪ { NewVersion(d') | d' ∈ MODEL_DEPLOY, d' precedes d }
                                   ∪ { RollbackTo(r)  | r ∈ MODEL_ROLLBACK, r precedes d }
```

### Invariant 3 — Decision Precedence

Every deployment is preceded, within its session, by **at least one** `EVAL_COMPLETE` and **exactly one** `UPDATE_DECISION` with `DecisionScope = PROMOTION, Decision = APPROVED`; the deployment's `DecisionRef`/`EvalRef` bind it to those records; and both referenced records are externally anchored before the deployment is effective. No deploy-then-paper-the-approval.

```
∀ d ∈ MODEL_DEPLOY, session s = SessionOf(d) :
    |{ e ∈ EVAL_COMPLETE   | SessionOf(e) = s }| ≥ 1                                   AND
    |{ a ∈ UPDATE_DECISION | SessionOf(a) = s, Scope(a)=PROMOTION, Decision(a)=APPROVED }| = 1   AND
    DecisionRef(d) = EventID(a)  AND  EvalRef(d) = EvalRef(a) = EventID(e*)             AND
    AnchorTime(a) < EffectiveFrom(d)  AND  AnchorTime(e*) < EffectiveFrom(d)
```

where `e*` is the referenced evaluation. (v0.1's prose said "exactly one `EVAL_COMPLETE`," contradicting its own formula and state diagram; re-evaluation within a session is legitimate, so "at least one" is correct, with the binding made unambiguous by `EvalRef`.)

### Invariant 4 — Data Admissibility Closure

For each session, every captured candidate in the session's capture window (§6.5) is either admitted or explicitly excluded — never silently dropped. **⊎ denotes disjoint union**: `A ⊎ B = A ∪ B` with `A ∩ B = ∅`.

```
Candidates(s) = Admitted(s) ⊎ Excluded(s)
```

`Candidates(s)` is committed by `CandidateManifestRoot` at `SLEEP_START`; `Admitted(s)` and `Excluded(s)` are committed by the manifest roots across the session's `CONSOLIDATE_RUN` events. This is the training-data analog of CAP-SRP's defense against selective logging.

### Invariant 4a — Training-Input Closure (attested)

No data is silently *introduced*: the training input committed by each `CONSOLIDATE_RUN.TrainingInputRoot` is drawn only from admitted candidates and session-recorded synthetic data.

```
TrainingInput(s) ⊆ Admitted(s) ⊎ Synthetic(s)
```

Per §1.4 and §5.4(7), Invariant 4a is a signed, anchored **process attestation** (what the operator declares the trainer consumed), not a cryptographic proof of physical data flow. It is stated separately from Invariant 4 so the two assurance strengths are not conflated.

### Invariant 5 — Production-Version Traceability

The production-version timeline is total, gap-free, and unique:

```
(a) Production-version transitions T = MODEL_DEPLOY ∪ MODEL_ROLLBACK on a chain are
    totally ordered by EffectiveFrom, with no two transitions sharing an EffectiveFrom;
    CurrentVersion(t) is therefore well-defined for every instant t.
(b) Where the binding profile records ModelVersionHash on inference-time events (§7.6.1),
    every such event at time t MUST satisfy ModelVersionHash = CurrentVersion(t).
```

Clause (a) is verifiable from the SMP chain alone; clause (b) is the cross-axis check that makes silent substitutions and silent rollbacks *detectable in production*, not merely prohibited on paper.

### 8.1 Manifest Canonical Form and Verification (Normative)

All manifest Merkle trees (`CandidateManifestRoot`, `AdmittedManifestRoot`, `ExcludedManifestRoot`, `SyntheticManifestRoot`, `TrainingInputRoot`, `CandidateBatchRoot`) MUST:

1. use **RFC 6962 domain separation** (`0x00` leaf prefix, `0x01` interior prefix) under the event's `HashAlgo`;
2. take as leaves the raw 32-byte commitments (hex-decoded `CandidateCommitment` values), **sorted ascending bytewise**, deduplicated — making the root a canonical commitment to a *set*;
3. define the root of the empty set as the digest of the empty string under `HashAlgo`.

**Verification of Invariants 4/4a requires the full leaf sets, not the roots alone.** Three Merkle roots cannot prove a partition; individual Merkle proofs prove membership only. Therefore the Update Evidence Pack (§11) MUST include the complete manifests (lists of commitments) for candidates, admitted, excluded, synthetic, and training-input sets; the verifier recomputes each root from its list and then checks the set equations directly (§13). Because manifests contain only commitments, this does not expose underlying data (§12).

---

## 9. Integrity Layer

### 9.1 Requirements (all SMP levels)

| Component | Description | Requirement |
|-----------|-------------|-------------|
| EventHash | RFC 8785 canonical hash per §7.0.3 (VAP INT-003) | MUST |
| Hash Chain | `PrevHash` linkage per chain; genesis sentinel `"0" × 64` | MUST |
| Digital Signature | Per-event signature per §7.0.3 (exceeds VAP INT-005's SHOULD; matches VCP) | MUST |
| Dual Timestamp | int64 ns + ISO 8601 (§7.0.1) | MUST |
| UUIDv7 | Time-ordered identifiers (RFC 9562) | MUST |
| Merkle Batching | Periodic RFC 6962 batch tree over all SMP events; signed root | MUST |
| External Anchoring | Per §10 | MUST |
| Policy Identification | Per §7.0.2 (VAP CH-07) | MUST |

### 9.2 Sequence-Verifiability Mechanism Matrix and Detection Latency (per VAP INT-004)

VAP v1.2 INT-004a makes PrevHash optional at the framework level and delegates the mechanism mix to profiles. SMP **requires all three mechanisms at every level**, and discloses the resulting detection latency as INT-004 demands:

| Mechanism | SMP-Core | SMP-Standard | SMP-Full | Detection latency contributed |
|-----------|----------|--------------|----------|-------------------------------|
| PrevHash chain | MUST | MUST | MUST | Local, real-time (insertion/deletion/reorder detected at read) |
| Merkle batch + signed root | MUST (daily) | MUST (daily) | MUST (hourly) | Batch-time |
| External anchor — governance events (`EVAL_COMPLETE`, `UPDATE_DECISION`, `MODEL_DEPLOY`, `MODEL_ROLLBACK`) | MUST, individually, per §6.3 deadlines (pre-deploy for eval/decision) | MUST | MUST | **Real-time at the moments that matter**: governance cannot be backdated past its anchor |
| External anchor — batch roots | MUST (≤ 24 h) | MUST (≤ 24 h) | MUST (≤ 1 h) | Batch-time (completeness window, §10.2) |

**Rationale for mandating PrevHash (recorded).** SMP event volume is dominated by `WAKE_CAPTURE`, which §7.1's batch form compresses to a bounded cadence; all other SMP events occur at update cadence (rarely more than daily). The chain therefore costs little, gives regulator-familiar chain-of-custody semantics, and provides real-time local gap detection between anchor points — the case INT-004a explicitly anticipates for profiles that want it.

### 9.3 Cryptographic Algorithm Registry (inherited; no SMP-local enums)

SMP follows the algorithms and statuses of VAP v1.2 §4.1.5 and uses the identifier strings of the VCP algorithm registry. v0.1's locally invented values (`SHA384`, `SHA512`, `SHA3-256` with hyphen, `ECDSA-P256`, `ML-DSA-65`) are removed.

| Registry value | Algorithm | Status (VAP v1.2 §4.1.5) |
|----------------|-----------|--------------------------|
| `SHA256` | SHA-256 | DEFAULT |
| `SHA3_256` | SHA3-256 | SUPPORTED |
| `BLAKE3` | BLAKE3 | SUPPORTED |
| `ED25519` | Ed25519 (RFC 8032) | DEFAULT |
| `ECDSA_SECP256K1` | ECDSA secp256k1 | SUPPORTED |
| `RSA_2048` | RSA-2048 | DEPRECATED (removal planned VAP v2.0) — MUST NOT be used in new SMP deployments |
| `DILITHIUM2` | ML-DSA (FIPS 204) | EXPERIMENTAL — hybrid only |
| `FALCON512` | FN-DSA (FIPS 206, draft) | EXPERIMENTAL — hybrid only |

Post-quantum migration follows the framework's hybrid dual-signature path (`PQCSignAlgo`/`PQCSignature`, §7.0.1); Under VAP v1.2 §6.2.2 the classical signature is authoritative for conformance; a PQC-only signature does not support a conformance claim.

---

## 10. External Anchoring

### 10.1 Requirement and Targets

External anchoring is REQUIRED at **all** SMP conformance levels (VAP v1.2 INT-006 / CH-02; the framework explicitly rejected an anchorless lowest level, and so does SMP). VAP v1.2 delegates the acceptable anchor target classes to profiles and conformance levels (INT-006); SMP accepts: RFC 3161 TSA, SCITT transparency services, or public blockchains. **Lightweight/delegated services (e.g., OpenTimestamps, FreeTSA) are explicitly acceptable at SMP-Core**, mirroring the VCP Silver precedent, so the floor tier carries no mandatory cost.

What is anchored:

- **Governance events** (`EVAL_COMPLETE`, `UPDATE_DECISION`, `MODEL_DEPLOY`, `MODEL_ROLLBACK`) are anchored **individually**: the submitted digest is the event's `EventHash` (a single-leaf tree). Deadlines and the pre-deployment ordering rule are in §6.3/§5.3.
- **All SMP events** (including the above) are additionally included in the **periodic batch Merkle tree**, whose signed root is anchored on the §9.2 cadence.

### 10.2 AnchorRecord Contents and Completeness Window (per VAP INT-008)

Each batch AnchorRecord MUST bind, at minimum: the signed Merkle root, event count, first/last `EventID`s of the batch, the `PolicyID` under which the batch was produced, the anchor target identity, and the inclusion proof/receipt. Which of these members the AnchorRecord signature covers is not defined by VAP v1.2 (INT-008, §7.5); see §19, known issues. **Completeness is verifiable only at anchor time and at batch granularity** (VAP v1.2 §4.1.2): an event omitted from a batch after anchoring is detectable, and an event removed before its batch was anchored is not revealed by INT-008 alone. With daily batch anchoring (SMP-Core/Standard) the completeness window is up to 24 hours; with hourly anchoring (SMP-Full) it is up to 1 hour. Individual anchoring of a governance event fixes a time by which that event existed (§6.3); it does not by itself show that no other governance event was omitted. This limitation MUST be disclosed whenever SMP evidence is presented to authorities (§14.4).

### 10.3 Anchor Continuity (per VAP INT-007)

Implementations at every level MUST document an **anchor continuity plan**: (a) at least one designated fallback anchor target of an acceptable class; (b) a failover procedure with a maximum migration window (30 days RECOMMENDED, per the framework default); (c) retention of local copies of all AnchorRecords sufficient to verify historical anchors if the original target disappears. Temporary outages MUST be handled by queueing with retry; an anchor gap exceeding **2× the level's anchoring interval** MUST be recorded as an error-class event per the binding profile's error registry (e.g., VCP `ERR_SYNC`) or, in standalone deployments, as an `ANCHOR_GAP` entry in the AnchorRecord log. INT-007 requires an error-class *event*; `ANCHOR_GAP` is not among the event types of §6.1 or the enumeration of §18, and VAP v1.2 defines no deployment without a domain profile (§2.1). See §19, known issues.

---

## 11. Evidence Pack Structure

An **Update Evidence Pack** is the auditable package for a single update session — SMP's instantiation of the VAP v1.2 (CH-09) Evidence Pack: a portable, self-verifying bundle sufficient for an *offline* third party to execute §13. For one `SessionID` it MUST contain:

- the full event chain from `SLEEP_START` to the terminal outcome, plus the in-window `WAKE_CAPTURE` events (batch form acceptable) and any `MODEL_ROLLBACK`/`ERASURE` events referencing the session's versions or candidates;
- the predecessor and (if deployed) new version hashes;
- **the complete manifests** — full commitment lists — for candidate / admitted / excluded / synthetic / training-input sets (§8.1), with their roots;
- the `EVAL_COMPLETE` record(s) and deltas, and any `EvalAttestationRef` material;
- the `UPDATE_DECISION` record(s);
- all relevant AnchorRecords with inclusion proofs and (where SCITT is used) COSE Receipts;
- the operator's public keys and the governing policy document(s) referenced by `PolicyID`;
- the `ArtifactSignatureRef` (OMS/Sigstore) for the deployed artifact, if any.

The Evidence Pack format is defined by the invoking domain profile (VAP v1.2 §9.3); this section defines the contents SMP requires, and a pack SHOULD identify the capability as `VAP-SLEEP`. Per VAP v1.2 §11.3, VAP-native verification MUST remain possible without any transparency service — SCITT receipts are additive evidence, not a dependency.

---

## 12. Privacy-Preserving Verification

Operational candidates frequently contain personal data. VAP-SLEEP is designed so the audit log never holds raw training content — and, beyond v0.1, so the log's *commitments* are not themselves a disclosure channel:

- `WAKE_CAPTURE` stores `CandidateCommitment`, never content; commitments MUST be salted or ciphertext-based (§7.1), because an unsalted hash of low-entropy personal data in an append-only, externally anchored log is dictionary-confirmable — and a recoverable commitment to personal data may itself constitute personal data (cf. EDPB Guidelines 01/2025 on pseudonymisation, the same authority VCP v1.2's ERASURE note relies on).
- Admitted/excluded/synthetic/training-input sets are committed as canonical Merkle roots over commitments (§8.1); the Evidence Pack carries commitment lists, not data.
- A verifier checks **closure, lineage, and timeline** (Invariants 1–5) over commitments and proofs without access to the underlying data.
- `ContainsPersonalData` candidates are encrypted under per-candidate DEKs; crypto-shredding destroys the DEK and is itself recorded as a framework **ERASURE** event (§7.7), leaving the chain, roots, anchors, and invariants intact. With the RECOMMENDED `CIPHERTEXT_HASH` scheme, DEK destruction also severs plaintext↔commitment linkability.
- `ApproverID`/`OperatorID` are pseudonymized per §7.5; identity binding for auditors happens through credentials, not through reversible hashes in the log.
- Implementations processing personal data SHOULD conduct a DPIA covering the audit log itself; SMP evidence is within GDPR scope like any other processing.

This lets a third party verify *that the data-admissibility process was honest* without ever seeing the data.

---

## 13. Third-Party Verification Procedure

A verifier, given an Update Evidence Pack and the operator's public key(s), MUST be able to:

1. Recompute every `EventHash` (§7.0.3), verify every `Signature` (and `PQCSignature` where present), and verify `PrevHash` chain continuity from the genesis sentinel or the pack's declared starting anchor.
2. Recompute each manifest root from the pack's full commitment lists under the canonical form (§8.1) and confirm it equals the root committed in the corresponding event.
3. Check the five Completeness Invariants over the session — including the **set-partition check** `Candidates = Admitted ⊎ Excluded` and the attested subset check `TrainingInput ⊆ Admitted ⊎ Synthetic` performed directly on the lists — and, given a sequence of packs, Invariants 2 and 5 across versions.
4. Verify external-anchor inclusion proofs (and COSE Receipts, where SCITT is used), confirm AnchorRecord bindings (count, first/last `EventID`s, `PolicyID` — §10.2), and confirm that the referenced `EVAL_COMPLETE` and `UPDATE_DECISION(APPROVED)` were anchored **before** `MODEL_DEPLOY.EffectiveFrom`.
5. Verify anchor continuity across the audited window: no unexplained gap exceeds 2× the level's anchoring interval without a corresponding error-class record (§10.3).
6. Verify the deployed artifact's signature reference (OMS/Sigstore) resolves and matches `NewVersionHash`.
7. Verify rollback governance: every `MODEL_ROLLBACK` either references an anchored prior `UPDATE_DECISION(DecisionScope=ROLLBACK, APPROVED)` or carries `EmergencyOverride = true` with a confirming decision logged and anchored within 24 hours (§6.6).

Each step is a cryptographic or set-theoretic check over the pack. Two inputs remain operator-declared: `EffectiveFrom` (§5.4 (8)) and the evaluation results (§5.4 (5)).

---

## 14. Conformance Levels

SMP defines three levels: **SMP-Core**, **SMP-Standard**, **SMP-Full**. (v0.1's Bronze/Silver/Gold names are withdrawn: VAP's actual conformance levels are VAP-Core/VAP-Standard/VAP-Full, and "Silver"/"Gold" collide with VCP's Silver/Gold/Platinum tiers, which would have made every bound conformance claim ambiguous. The new names follow the parent framework's pattern, as befits a core-level capability.)

### 14.1 SMP-Core

| Requirement | Description | Level |
|-------------|-------------|-------|
| Event Logging | All ten event types recorded as applicable; ERASURE on first use of crypto-shredding | MUST |
| Session-Start Logging | `SLEEP_START` before any modification; predecessor hash recorded | MUST |
| Integrity Layer | §9.1 in full (EventHash, chain, signatures, dual timestamps, Merkle batching, policy identification) | MUST |
| External Anchoring | Governance events individually, pre-deploy per §6.3; daily batch root; lightweight targets acceptable (§10.1) | MUST |
| Anchor Continuity Plan | Per §10.3 | MUST |
| Invariants | Invariants 1–5 satisfied; 1–3 demonstrable on demand | MUST |
| Schema Conformance | Conformance to the SMP JSON Schema (§18) | MUST |
| Retention | Minimum 6 months | MUST |

### 14.2 SMP-Standard

Includes SMP-Core, plus:

| Requirement | Description | Level |
|-------------|-------------|-------|
| Invariant Demonstration | All five invariants (§8) demonstrable over any audited window, incl. full-manifest partition checks | MUST |
| Data Manifests | Candidate/admitted/excluded/synthetic/training-input roots recorded; full lists exportable | MUST |
| Update Evidence Pack | Structured export per session, per §11 | MUST |
| Artifact Signing | Deployed artifacts signed (e.g., OMS/Sigstore); `ArtifactSignatureRef` populated | MUST |
| Eval Recording | `EVAL_COMPLETE` with performance and risk deltas | MUST |
| Privacy Commitments | §7.1 commitment schemes; raw content never stored | MUST |
| Retention | Minimum 2 years | MUST |

### 14.3 SMP-Full

Includes SMP-Standard, plus:

| Requirement | Description | Level |
|-------------|-------------|-------|
| Real-time Anchoring | `MODEL_DEPLOY` anchored within 1 hour; hourly batch roots | MUST |
| HSM Key Management | Signing keys in FIPS 140-2/140-3 validated HSM | MUST |
| SCITT Transparency Log | Deployment statements registered to a SCITT service; COSE Receipts retained (receipts per RFC 9942; VAP-native verification preserved) | MUST |
| Verified Approver Identity | `ApproverID` bound to a verifiable identity credential | MUST |
| Independent Evaluation | `EvalAttestationRef` to a third-party eval attestation | SHOULD |
| Audit API | Programmatic verifier access | MUST |
| Crypto-Shredding | Per-candidate DEKs; ERASURE events with `KeyDestructionProof` | MUST |
| Rollback Drill | Tested `MODEL_ROLLBACK` (incl. one Emergency-Override exercise) with evidence preservation | MUST |
| Retention | Minimum 5 years; binding profiles MAY extend (see §14.5) | MUST |
| Third-Party Audit | Annual independent audit | MUST |

### 14.4 Conformance Declaration

Organizations claiming SMP conformance MUST specify the level, publish a conformance statement including the §9.2 mechanism/latency matrix and the §10.2 completeness-window disclosure, make Update Evidence Packs available on legitimate request, flag any Emergency Overrides in the reporting period (§6.6), and (SMP-Full) undergo periodic third-party audit. Because this is a working draft (§Maturity notice), conformance claims SHOULD be marked "against VAP-SLEEP v0.2 working draft."

### 14.5 Binding Mapping to Domain-Profile Tiers

A binding annex MUST state which SMP level each profile tier requires. RECOMMENDED defaults (a profile MAY strengthen, MUST NOT weaken below SMP-Core):

| Binding profile tier | Minimum SMP level | Notes |
|----------------------|-------------------|-------|
| VCP Silver | SMP-Core | VCP Silver's own scope notes (non-regulatory use) apply to the bound capability |
| VCP Gold | SMP-Standard | — |
| VCP Platinum | SMP-Full | Retention follows the profile's regulatory minimum (typically **7 years** under VCP), which overrides §14.3's 5-year floor |
| CAP (released tiers) | per CAP binding annex | RECOMMENDED: lowest released CAP tier → SMP-Core; highest → SMP-Standard or SMP-Full |

Mapping to VAP framework levels: SMP-Core presumes at least VAP-Core, SMP-Standard at least VAP-Standard, SMP-Full at least VAP-Full conformance of the surrounding implementation.

---

## 15. Regulatory Mapping

> **Legal obligation vs. best practice.** The following maps VAP-SLEEP features to regulatory *objectives*. No provision below mandates hash chains, cryptographic signing, or tamper-evidence; those are industry best practices VAP-SLEEP offers as a way to *evidence* compliance. Statements of legal obligation are limited to what the cited text actually requires.

### 15.1 Legal Non-Guarantee Statement (VAP v1.2 §1.6, verbatim)

> VAP and its domain profiles define mechanisms for producing **cryptographically verifiable evidence** of AI system decisions. Conformance to VAP or any profile: (a) does **not** constitute compliance with the EU AI Act, GDPR, MiFID II/III, CAT Rule 613, NIS2, FDA SaMD guidance, or any other law or regulation; (b) does **not** constitute a legal determination that any technical mechanism (including crypto-shredding) satisfies a specific legal obligation; (c) does **not** warrant the correctness, fairness, or safety of the underlying AI decisions — only the integrity, completeness (at anchor granularity), and attributability of their records. VAP generates evidence; competent authorities and courts evaluate it.

### 15.2 EU AI Act (Regulation (EU) 2024/1689)

> **Application dates (Draft 2).** Regulation (EU) 2026/1744 amended the dates from which the high-risk provisions of Regulation (EU) 2024/1689 apply; see VAP v1.2 §12.2. The table below describes what the provisions require, not when they apply. This section concerns EU law only.

| Provision | What it requires (legal) | How VAP-SLEEP helps (best practice) | SMP level |
|-----------|--------------------------|--------------------------------------|-----------|
| **Art. 12 (Record-keeping)** | High-risk systems MUST technically allow automatic logging of events over the system's lifetime. **No format, fields, or cryptography specified.** | Provides a concrete, tamper-evident event vocabulary covering post-deployment updates | SMP-Core |
| **Art. 26(6) (Deployer logs)** | Deployers MUST keep automatically generated logs for ≥ 6 months (unless other law applies) | Retention framework (≥ 6 mo at SMP-Core) | SMP-Core |
| **Art. 3(23) + Art. 43(4) (Substantial modification)** | A post-market change affecting compliance/intended purpose triggers a **new conformity assessment** — **but pre-determined changes documented at initial assessment (Annex IV §2(f)) do NOT.** | Update Evidence Packs record what an update did, as evidence bearing on whether it stayed *within* the pre-determined change envelope | SMP-Standard |
| **Art. 15(4) (Continual learning / feedback loops)** | Systems that continue to learn MUST include measures to mitigate biased-feedback-loop risks | `EVAL_COMPLETE` risk deltas + Invariants 4/4a (data admissibility and training-input closure) evidence the mitigation process | SMP-Standard |
| **Annex IV §2(f) (Technical documentation)** | Document foreseeable changes and continual-learning behavior | Provides the per-update evidentiary record referenced by the documentation | SMP-Standard |

The substantial-modification carve-out (Art. 3(23)/43(4)) is the most important hook: a continually-learning system whose update behavior is pre-determined and documented can update post-deployment without re-triggering conformity assessment, and Update Evidence Packs can be offered as evidence bearing on whether an update was within that envelope. Whether it was is a determination for the provider, the notified body or the competent authority, not for this specification (§15.1). This is a compliance *aid*, not a legal mandate.

### 15.3 GDPR Touchpoints

| Provision | Relevance | SMP feature |
|-----------|-----------|-------------|
| Art. 17 (Erasure) | Captured candidates may contain personal data later subject to erasure requests | ERASURE binding (§7.7) with `KeyDestructionProof`; `CIPHERTEXT_HASH` commitments sever linkability on shredding (§7.1); legal-scope clause per VAP CH-05 applies |
| Art. 5(1)(c) (Data minimisation) | The audit log itself is processing | Commitments-only logging; salted/ciphertext commitments (§12) |
| Art. 35 (DPIA) | Systematic monitoring at scale | DPIA over the audit log RECOMMENDED (§12) |

### 15.4 Management-System Standards (Voluntary)

| Standard | Relevance | VAP-SLEEP role |
|----------|-----------|----------------|
| **ISO/IEC 42001** (AI management systems) | Requires lifecycle monitoring and re-assessment after change | Technical evidence layer for the "change → re-assess" control |
| **ISO/IEC 23894** (AI risk management) | Guidance on risk treatment over the lifecycle | Per-update risk-delta record |
| **NIST AI RMF** (voluntary) | Map/Measure/Manage across the lifecycle | Measurable, verifiable update evidence |

None of these mandates cryptographic verification; VAP-SLEEP is an implementation choice that helps satisfy their process expectations.

---

## 16. Ecosystem Integration

VAP-SLEEP is designed to **compose with**, not replace, existing provenance primitives:

- **OpenSSF Model Signing (OMS) + Sigstore.** Sign the deployed model artifact; reference the transparency-log entry in `MODEL_DEPLOY.ArtifactSignatureRef`. This binds the lineage record to the signed binary.
- **in-toto / SLSA.** Express an update session as an in-toto-style attestation predicate (`MODEL_DEPLOY` as the subject, the session events as the predicate). VAP-SLEEP can be registered as a predicate type in the in-toto attestation catalog.
- **IETF SCITT + COSE Receipts.** Register deployment statements as signed statements in a transparency service conformant to RFC 9943 (SMP-Full MUST) with receipts per **RFC 9942**; the transparency-service identity is recorded in the AnchorRecord (`anchor_target.type = TRANSPARENCY_SERVICE`). Per VAP v1.2 §11.3, SCITT is **additive, not substitutive**: VAP-native verification of the same evidence remains possible offline. SCITT is purpose-built to convey continual updates about a versioned artifact, making it the natural host ledger for model lineage. See also draft-kamimura-vap-framework and draft-kamimura-scitt-vcp, which are individual Internet-Drafts not adopted by any IETF Working Group.
- **C2PA.** Where a self-modifying model also produces media, the C2PA assertion's model reference can point to the `NewVersionID`, completing a three-layer stack: C2PA (content) → CAP-SRP (inference behavior) → VAP-SLEEP (model lineage).

---

## 17. Relationship to Prior Art

VAP-SLEEP does **not** claim to be the first cryptographic provenance system. Each ingredient exists; the contribution is integrating them for the *continual-learning / post-deployment self-modification* case, which the prior art listed below does not address end-to-end.

| Prior art | What it covers | What it does not cover |
|-----------|----------------|------------------------|
| OMS/Sigstore, in-toto/SLSA, C2PA | Signing and provenance of **static** model artifacts produced by a one-time build | Post-deployment continual self-modification events |
| MLflow registry, ML Metadata, Model Cards | Model lineage and documentation at development time | Tamper-evidence; deployment-time self-modification |
| Atlas (Intel Labs, EuroS&PW 2025) | Hash-linked lineage **chains** for the ML pipeline | Deployment-time continual-learning events; data admitted/excluded + eval-delta + decision semantics |
| IETF SCITT | Append-only transparency for continual updates about versioned artifacts | Any ML continual-learning predicate (content-agnostic) |
| Eisenhofer et al., *Verifiable & Provably Secure Machine Unlearning* (IEEE SaTML 2025) | Formal "prove the process, not the parameters" for **unlearning/data deletion**, using SNARKs + hash chains | Consolidation, synthetic rehearsal, self-modification generally |

The "process provenance, not semantic proof" stance (§1.4) is directly grounded in the unlearning-verification result: model changes cannot be verified by inspecting parameters, so verification is a process-attestation problem. VAP-SLEEP generalizes that stance from unlearning to the full self-modification lifecycle.

**Scope of the contribution:** SMP combines artifact signing, hash-linked lineage, data-admissibility closure, evaluation deltas and decision precedence in one set of checkable properties for post-deployment self-modification. SMP makes no claim to be first.

---

## 18. JSON Schema (Informative)

A normative JSON Schema will accompany a future revision. The informative envelope (aligned with §7.0):

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "VAP-SLEEP Event",
  "type": "object",
  "required": [
    "EventID", "ChainID", "PrevHash", "Timestamp", "TimestampISO",
    "EventType", "PolicyID", "ConformanceTier", "VerificationDepth",
    "HashAlgo", "SignAlgo", "EventHash", "Signature"
  ],
  "properties": {
    "EventID":   { "type": "string", "description": "UUIDv7 (RFC 9562)" },
    "ChainID":   { "type": "string", "description": "UUIDv7; one chain per (operator, model lineage)" },
    "PrevHash":  { "type": "string", "pattern": "^[0-9a-f]{64}$",
                   "description": "EventHash of predecessor; 64 zeros at genesis" },
    "Timestamp": { "type": "string", "pattern": "^(0|[1-9][0-9]*)$", "description": "int64 nanoseconds since Unix epoch (UTC), as a decimal string (VAP v1.2 §7.2)" },
    "TimestampISO": { "type": "string", "format": "date-time" },
    "ClockSyncStatus": { "type": "string",
      "enum": ["PTP_LOCKED", "NTP_SYNCED", "BEST_EFFORT", "UNRELIABLE"] },
    "EventType": { "type": "string", "enum": [
      "WAKE_CAPTURE", "SLEEP_START", "CONSOLIDATE_RUN", "DREAM_RUN",
      "EVAL_COMPLETE", "UPDATE_DECISION", "UPDATE_REJECT",
      "MODEL_DEPLOY", "MODEL_ROLLBACK", "SLEEP_ABORT", "ERASURE"
    ], "description": "ERASURE is inherited from VAP v1.2 CH-05" },
    "SessionID": { "type": "string", "description": "UUIDv7; REQUIRED on session-scoped events" },
    "PolicyID":  { "type": "string", "description": "<reverse_domain>:<local_id>" },
    "ConformanceTier": { "type": "string",
      "enum": ["SMP_CORE", "SMP_STANDARD", "SMP_FULL"],
      "description": "Bound deployments may carry the binding profile's tier instead, per the binding annex (§7.0.2)" },
    "VerificationDepth": { "type": "object",
      "properties": {
        "SequenceMechanisms": { "type": "array",
          "items": { "type": "string", "enum": ["PREV_HASH", "MERKLE", "EXTERNAL_ANCHOR", "OTHER"] } },
        "MerkleProofRequired": { "type": "boolean" },
        "ExternalAnchorRequired": { "type": "boolean" }
      },
      "required": ["SequenceMechanisms", "MerkleProofRequired", "ExternalAnchorRequired"] },
    "HashAlgo":  { "type": "string", "enum": ["SHA256", "SHA3_256", "BLAKE3"] },
    "SignAlgo":  { "type": "string",
      "enum": ["ED25519", "ECDSA_SECP256K1", "DILITHIUM2", "FALCON512"],
      "description": "Registry values per §9.3; RSA_2048 deprecated, not schema-valid for new events; DILITHIUM2/FALCON512 hybrid-only" },
    "EventHash": { "type": "string", "pattern": "^[0-9a-f]{64}$" },
    "Signature": { "type": "string", "description": "base64; computed per §7.0.3" },
    "PQCSignAlgo":  { "type": ["string", "null"], "enum": ["DILITHIUM2", "FALCON512", null] },
    "PQCSignature": { "type": ["string", "null"] }
  }
}
```

---

## 19. Transparency Disclosure

In keeping with VSO editorial practice, this section states the limits of VAP-SLEEP plainly:

- **Early stage.** VAP-SLEEP is a v0.2 working draft. It is self-published by the VSO, has no reference implementation, no conformance test suite, and no third-party deployment as of 2026-11-29. VAP has no external implementation and no Evidence Pack accepted in any proceeding.
- **Not endorsed.** No AI provider, standards body, or regulator has adopted or endorsed VAP-SLEEP.
- **Parent framework status.** VAP v1.2.0 Draft 3 is a published Draft Specification (2026-09-28). No membership or decision record of a VAP Technical Committee has been published, and the change path of VAP v1.2 §10.3 is not yet operational. SMP targets VAP v1.2.0 Draft 3 as published.
- **Not legally required.** No regulation mandates this specification. The EU AI Act mandates lifetime logging (Art. 12) and documentation of pre-determined changes (Annex IV) but specifies no cryptographic implementation; VAP-SLEEP is a best-practice means of evidencing compliance, not a legal obligation (§15).
- **Builds on others' work.** VAP-SLEEP composes existing primitives (OMS/Sigstore, in-toto/SLSA, SCITT, C2PA) and is grounded in published unlearning-verification research. It is not a from-scratch invention and is not "the world's first" anything (§17).
- **Motivating research is a proposal.** The sleep-mode learning paper (arXiv:2606.03979) is a research proposal demonstrating reduced catastrophic forgetting in experiments; it is not a deployed production capability, and its empirical claims await independent replication. The threat model VAP-SLEEP addresses is therefore largely anticipatory (§5.1).
- **Known assurance residues.** Evaluation veracity and physical training-data consumption are attested, not proven (§5.4); completeness of non-governance events is batch-granular (§10.2); capture completeness relative to real traffic is delegated to the binding inference-time profile.
- **Known issues against VAP v1.2.0 Draft 3 (added in Draft 2).** (1) VAP v1.2 composes a capability with exactly one domain profile (§4.6.3 rule 1) and defines no deployment without one; the standalone deployment mentioned in §10.3 cannot support a conformance claim. (2) The envelope does not carry `vap_version`, `profile`, `policy.vap_conformance`, `policy.registration_policy.issuer` or `header.trace_id` of the VAP v1.2 §7.1 common structure (§7.0.1). (3) VAP v1.2 does not fix one input for the event hash across its two mechanisms (§4.1.3), does not define which bytes an AnchorRecord signature covers (INT-008, §7.5), and requires numeric values to be strings (§7.2); the computation in §7.0.3, which differs from the Mechanism A formula of VAP v1.2 §4.1.3, the binding list in §10.2 and the numeric members other than `Timestamp` are provisional until those questions are decided. (4) VAP v1.2 leaves the Evidence Pack format to profiles (§9.3). (5) VAP v1.2 §4.6.1 and §4.6.3 rule 4 read differently on capability-defined conformance levels, and `profile_extension.capabilities` (§4.5.3) has no member for a capability's level; SMP follows rule 4, and where the invoking profile's tier occupies `ConformanceTier` the SMP level is not carried in the event (§7.0.2). (6) Whether the member added to ERASURE in §7.7 is consistent with §4.6.3 rule 2 is undecided. (7) `ANCHOR_GAP` (§10.3) is not an event type of §6.1, although INT-007 requires an error-class event. (8) `EffectiveFrom` is operator-declared; the pre-deployment ordering of Invariant 3 is established against the declared time only (§5.4 (8)). (9) A version change made with no recorded session is not revealed by the SMP chain alone (§5.2). (10) The example UUIDv7 values do not encode the example timestamps. (11) VAP v1.2 §4.6.1 describes capabilities as defined at the Shared Assurance Core, while §4.6.3 rule 2 has them inherit it; §2.1 follows rule 2.

- **Provisional details.** Event names, fields, invariant formulations, and conformance thresholds are subject to change.

---

## 20. References

### Normative

| Reference | Description |
|-----------|-------------|
| RFC 2119 / RFC 8174 (BCP 14) | Key words for requirement levels |
| RFC 8032 | EdDSA (Ed25519) |
| RFC 8785 | JSON Canonicalization Scheme (JCS) |
| RFC 9562 | UUID v7 |
| RFC 3161 | Internet X.509 PKI Time-Stamp Protocol (TSP) |
| RFC 6962 | Certificate Transparency (Merkle structure, domain separation) |
| VSO-VAP-SPEC-001 v1.2.0 Draft 3 (published 2026-09-28) | VAP Framework Specification (parent framework) |
| VSO-VAP-CHANGE-001 | Normative annex of VAP v1.2 (§1.7) — the CH-xx labels used in this document |
| VSO-VCP-SPEC v1.2 (Released; tag `v1.2.0`) | VeritasChain Protocol — the finance domain profile; identifier strings of the algorithm registry, XREF, ClockSyncStatus enum. Its VAP v1.2 integrity alignment is under review (VAP v1.2 §10.4) |
| VSO-CAP-SPEC-001 v1.0 (CAP), Part II | Content / Creative AI Profile — Safe Refusal Provenance (SRP), the inference-time record this document calls CAP-SRP |

### Informative

| Reference | Description |
|-----------|-------------|
| A. Behrouz, F. Hashemi, V. Mirrokni, "Language Models Need Sleep: Learning to Self-Modify and Consolidate Memories," arXiv:2606.03979v1, 2 June 2026 | Motivating research (Memory Consolidation, Knowledge Seeding, Dreaming) |
| T. Eisenhofer et al., "Verifiable and Provably Secure Machine Unlearning," IEEE SaTML 2025 (arXiv:2210.09126) | Formal basis for "prove the process, not the parameters" |
| Spoczynski et al., "Atlas: A Framework for ML Lifecycle Provenance & Transparency," IEEE EuroS&PW 2025 (arXiv:2502.19567) | Hash-linked ML lineage chains (development-time) |
| OpenSSF Model Signing (OMS) + Sigstore | Model artifact signing and transparency log |
| in-toto / SLSA | Software/ML supply-chain attestation |
| RFC 9943 (SCITT architecture) | Transparency substrate for continual updates |
| RFC 9942 (COSE Receipts) | COSE Receipts (inclusion proofs) |
| IETF draft-kamimura-vap-framework-03; draft-kamimura-scitt-vcp-07 | Individual Internet-Drafts; not adopted by any IETF Working Group |
| VSO-VAP-DAP-001 v0.1.0 | Delegated Access Provenance (DAP / VAP-AGENT) — the other registered cross-cutting capability; adopts §7.0, §7.1 and §8.1 of this document by reference |
| FIPS 204 (ML-DSA); FIPS 206 (FN-DSA, draft) | Post-quantum signature standards |
| EDPB Guidelines 01/2025 on pseudonymisation | Status of hashes/pseudonyms as personal data (§12) |
| Regulation (EU) 2024/1689 (EU AI Act) | Arts. 3(23), 12, 15(4), 26(6), 43(4), Annex IV |
| Regulation (EU) 2026/1744 | Amends the dates from which provisions of Regulation (EU) 2024/1689 apply (VAP v1.2 §12.2) |
| Regulation (EU) 2016/679 (GDPR) | Arts. 5, 17, 35 (§15.3) |
| ISO/IEC 42001; ISO/IEC 23894; NIST AI RMF | AI management / risk frameworks (voluntary) |

---

## Annex A: Disposition of v0.1 Review Findings (Change Log)

This annex records, for change-control transparency, every substantive v0.1→v0.2 change, its motivation, and whether it is breaking. "Breaking" here means a v0.1-conformant producer or verifier requires changes; as a pre-release working draft, v0.1 had no conformant implementations.

| # | Finding (v0.1) | Disposition in v0.2 | Breaking |
|---|----------------|---------------------|----------|
| A-1 | Lowest tier had no external anchoring, contradicting §5.3/§6.3 ("all levels") and repeating the VCP v1.0 design flaw corrected in VCP v1.1; violates VAP v1.2 CH-02 | Anchoring REQUIRED at all levels; lightweight targets acceptable at SMP-Core (§10.1, §14.1); §2.4 alignment statement | **Yes** (cert) |
| A-2 | Tier names Bronze/Silver/Gold collided with VCP Silver/Gold/Platinum; §2.1(c) wrongly assumed all profiles use Bronze/Silver/Gold; VAP's real levels are Core/Standard/Full | Levels renamed **SMP-Core/Standard/Full**; binding mapping table added (§14.5); §2.1 diagram corrected | **Yes** (naming) |
| A-3 | `UPDATE_APPROVE` could carry `Decision=REJECTED` and duplicated `UPDATE_REJECT` | Renamed **`UPDATE_DECISION`** with `DecisionScope`; terminal set unchanged (§6.1) | **Yes** (wire) |
| A-4 | Invariant 3 prose ("exactly one EVAL_COMPLETE") contradicted its formula (≥1) and the state diagram | Prose corrected to "at least one"; binding made explicit via `DecisionRef`/`EvalRef` (§8) | No |
| A-5 | `EventHash` computation, canonicalization, signature target, and genesis `PrevHash` undefined (v0.1 example silently used SHA-256("") as genesis) | §7.0.3 normative computation (RFC 8785; excluded fields; signature over digest octets); genesis sentinel `"0"×64` per VCP convention; `sha256:` URI prefixes removed | **Yes** (wire) |
| A-6 | PrevHash MUST diverged from VCP v1.1+ (OPTIONAL) without justification | Framed as the INT-004a profile option with recorded rationale and mechanism/latency matrix (§2.4, §9.2) | No |
| A-7 | Invariant 4 not third-party-verifiable from roots alone; ⊕ undefined; synthetic data outside the closure | §8.1 canonical manifest form (RFC 6962 domain separation, sorted-set leaves); full manifests REQUIRED in Evidence Pack (§11); ⊎ defined; **Invariant 4a** (Training-Input Closure, attested) added | **Yes** (pack) |
| A-8 | `MODEL_ROLLBACK` had no governance, no anchor deadline, and the claimed Invariant 1/2 mitigation of silent rollback did not hold | §6.6 rollback governance (normal path + Emergency Override per INT-009); §6.3 deadlines; **Invariant 5** (Production-Version Traceability) + `ModelVersionHash` cross-check (§7.6.1) | **Yes** (wire/cert) |
| A-9 | Envelope lacked Policy Identification (VAP CH-07 / VCP v1.1 §5.5 REQUIRED) | `PolicyID` (reverse-domain), `ConformanceTier`, `VerificationDepth` added to envelope (§7.0.2) | **Yes** (wire) |
| A-10 | Timestamp was ISO-only, diverging from VCP dual format; no ClockSyncStatus | Dual `Timestamp` (int64 ns) + `TimestampISO` REQUIRED; `ClockSyncStatus` OPTIONAL/RECOMMENDED (§7.0.1) | **Yes** (wire) |
| A-11 | Algorithm enums locally invented (`SHA3-256`, `SHA384/512`, `ECDSA-P256`, `ML-DSA-65`) — naming style, curve, and PQC level all diverged from the family registry | Framework registry adopted verbatim incl. hybrid `PQCSignAlgo`/`PQCSignature` (§9.3, §18) | **Yes** (wire) |
| A-12 | §7.6 cross-reference used snake_case and an ad-hoc structure; relationship to VCP-XREF undefined | Split into `ModelDeployRef`/`ModelVersionHash` (intra-operator, §7.6.1) and the unchanged VAP XREF (cross-party, §7.6.2) | **Yes** (wire) |
| A-13 | Gold required crypto-shredding but no erasure event existed (VCP v1.2 has ERASURE) | VAP CH-05 **ERASURE binding** with the VCP field set (§7.7); MUST on first use at every level | **Yes** (cert) |
| A-14 | `CandidateHash` as plain content hash enabled dictionary confirmation; hash-of-personal-data issue (EDPB 01/2025); `ApproverHash` likewise | `CandidateCommitment` with `CIPHERTEXT_HASH`/`HMAC_COMMITMENT` schemes (§7.1); `ApproverID`/`OperatorID` pseudonymization rules (§7.5); §12 rewritten; `ContainsPII`→`ContainsPersonalData` | **Yes** (wire) |
| A-15 | Capture-window boundary (rejected sessions, rollback) undefined; candidates-during-sleep unaddressed | §6.5 normative capture window; `CaptureWindow` field on `SLEEP_START` | No |
| A-16 | What gets anchored (single event vs. batch root) undefined; no anchor continuity plan; AnchorRecord contents unspecified | §10.1 (individual governance anchors + batch roots), §10.2 (INT-008 bindings, completeness window), §10.3 (INT-007 continuity) | **Yes** (cert) |
| A-17 | WAKE_CAPTURE per-interaction volume unaddressed | Batch form added (§7.1) | No |
| A-18 | Eval veracity overstated by "anchored deltas" mitigation | §5.4(5) residual limit; `EvalAttestationRef` (SHOULD at SMP-Full) | No |
| A-19 | `ChainID` undefined; UUID examples violated RFC 9562 variant bits; `01996f20-DEPLOY-v42` not a UUID | Terminology entry; all example UUIDs corrected (variant nibble 8) | No |
| A-20 | RFC 8174 missing; Silver retention was SHOULD; 5-year Full floor vs. VCP 7-year expectation un-noted; layer numbering collided with VCP's three layers | §3 BCP 14; retention MUST at all levels with binding-override note (§14); §2.3 layer mapping with qualified-reference rule | No |
| A-21 | Title called SMP a "Profile" while §2.1 said it is not one | Title corrected to "A Cross-Cutting VAP Capability" | No |

---

## Document History

| Version | Date | Changes | Author |
|---------|------|---------|--------|
| 0.2.0 (Draft 2) | 2026-11-29 | Alignment with VAP v1.2.0 Draft 3 as published, per VSO-VAP-SMP-RD-001, folded into the pre-release draft (no version bump): framework target, status and references updated; placement restated in the terms of VAP v1.2 §4.5.3 and §4.6; layer table replaced; envelope mapping stated; `Timestamp` written as a decimal string and the example value corrected; INT-008 statements narrowed to post-anchor omission at anchor granularity; threat-table and residual-limit statements narrowed; §15.1 marked as the verbatim VAP v1.2 §1.6 statement; capability language corrected; known issues listed in §19. Event types, invariants, conformance levels, cadences and section numbering unchanged; Annex A left as the record of the v0.1 review. | VSO |

| 0.2.0 | 2026-06-10 | Breaking revision per Annex A: VAP v1.2 (VSO-VAP-CHANGE-001) alignment — anchoring at all levels, policy identification, ERASURE binding, rollback governance/Emergency Override, framework algorithm registry, dual timestamps; levels renamed SMP-Core/Standard/Full with VCP tier mapping; `UPDATE_APPROVE`→`UPDATE_DECISION`; Invariants 4a and 5 added; EventHash/genesis/manifest canonical forms defined; full-manifest Evidence Packs; privacy-hardened commitments. | VSO |
| 0.1.0 | 2026-06-09 | Initial working draft. Cross-cutting capability definition; ten event types; four Completeness Invariants; Bronze/Silver/Gold mapping; regulatory mapping (legal vs. best practice); ecosystem integration; prior-art positioning; transparency disclosure. | VSO |

---

**© 2026 VeritasChain Standards Organization.** Licensed under **Creative Commons Attribution 4.0 International (CC BY 4.0)**.

**Contact:** standards@veritaschain.org · https://veritaschain.org · https://github.com/veritaschain

---

> **VAP-SLEEP (Self-Modification Provenance) extends the "Verify, Don't Trust" principle from what a model does to how a model becomes what it is.**
>
> It does not promise that a self-modifying AI is safe. It makes the recorded process by which it modified itself verifiable, so that responsibility for a recorded update can be attributed.

**Verify, don't trust.**
