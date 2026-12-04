# VAP-AGENT: Delegated Access Provenance (DAP)

## A Cross-Cutting VAP Capability — Technical Specification v0.1 (Working Draft)

---

**Document ID:** VSO-VAP-DAP-001
**Formal Title:** Delegated Access Provenance (DAP) for Agentic AI Systems
**Common Name:** VAP-AGENT
**Formal Designation:** Delegated Access Provenance (DAP)
**Status:** Working Draft (Pre-Release) — NOT an official release
**Version:** 0.1.0 (Draft 4)
**Revision note:** Draft 2 folds in the v0.1 Draft 1 technical review per **VSO-VAP-DAP-RD-001** (R-01…R-04); pre-release drafts absorb review findings directly, per VSO change-management practice (cf. VSO-VAP-RD-001)
**Revision note (Draft 3):** Draft 3 aligns the text with VAP v1.2.0 Draft 3 as published, per **VSO-VAP-DAP-RD-002**. The event model, the six invariants, the conformance levels and the cadences are unchanged.
**Revision note (Draft 4):** Draft 4 corrects the example timestamp of §7.0 and updates the references to SMP, per **VSO-VAP-DAP-RD-003**. No other text is changed.
**Date:** 2026-06-10 (Draft 2); 2026-11-28 (Draft 3); 2026-11-29 (Draft 4)
**Maintainer:** VeritasChain Standards Organization (VSO)
**License:** CC BY 4.0 International
**Website:** https://veritaschain.org
**Contact:** standards@veritaschain.org
**GitHub:** https://github.com/veritaschain
**Framework target:** VAP Framework v1.2.0 Draft 3 (VSO-VAP-SPEC-001, published 2026-09-28). References of the form CH-xx are to VSO-VAP-CHANGE-001, a normative annex of that specification (§1.7); where the two differ, the specification prevails.

> **Maturity notice.** This is an early-stage working draft authored under the VSO. It has not been adopted by any standards body, is not endorsed by any AI provider, platform operator, or regulator, and has no implementation or conformance test suite. As of 28 November 2026 VAP has no external implementation and no Evidence Pack accepted in any proceeding. Event names, field names, and invariant formulations are provisional and expected to change. It is published for technical discussion, not for production conformance claims.

> **Disambiguation.** The designation "DAP" in this document is unrelated to the X.500 Directory Access Protocol, the ARM Debug Access Port, or any other use of the acronym outside the VSO namespace. Within VSO documents, DAP refers exclusively to Delegated Access Provenance.

---

## Abstract

**Delegated Access Provenance (DAP), informally referred to as VAP-AGENT, is a cross-cutting Shared Assurance Core capability within the VAP Framework. DAP defines verifiable evidence requirements for AI agents that access resources, invoke tools, perform actions, or transfer data under delegated authority from a principal.**

Where existing VAP profiles record what an AI system *decides*, and VAP-SLEEP records how a deployed model *changes*, DAP records what an agent *was allowed to do, by whom, under what disclosure — and what it actually did with that allowance*. It is a vocabulary of delegation, consent, access, action, transfer, denial, and sub-delegation events, plus a set of completeness invariants, defined once at the VAP-core level so that any domain profile (VCP, CAP, CPP, MAP, DVP, …) and any mediated platform (operating system, browser, SaaS gateway, vehicle HMI, clinical workstation, trading terminal) can bind into it.

**Core distinction:**

- CAP-SRP records *"this generation request was refused."*
- VAP-SLEEP records *"this model version was derived from that one, by this process, under this approval."*
- **DAP records *"this agent held this authority, delegated by this principal under this disclosure — and every access, action, external transfer, sub-delegation, and denial exercised under that authority is accounted for, in scope, and tamper-evident."***

DAP makes the **process** of delegated access verifiable. It does **not** prove that an action was safe, beneficial, or lawful, that a denial was justified, or that a human comprehended a disclosure — only that the records of authority, exercise, and refusal are complete, ordered, attributable, and third-party verifiable.

**Motivating context.** The capability is motivated by the arrival of OS-level and platform-level AI agents that read personal context across applications and execute actions on the user's behalf, and by the June 2026 interoperability dispute between a designated gatekeeper and the European Commission over third-party AI assistant access under DMA Article 6(7) (see §1.1 and References). That dispute exhibits a structural deadlock — *"trust the platform's mediator"* versus *"open the platform unconditionally"* — for which neither position produces third-party-verifiable evidence. DAP is designed to be the missing evidence layer: it allows a mediated opening of deep system access in which the **entire delegation process is independently verifiable by all sides**, including regulators.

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
10. [External and Hierarchical Anchoring](#10-external-and-hierarchical-anchoring)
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
- [Annex A: Design Decisions and Open Issues](#annex-a-design-decisions-and-open-issues)
- [Annex B: Platform Interoperability Binding Sketch (Informative)](#annex-b-platform-interoperability-binding-sketch-informative)

---

## 1. Introduction

### 1.1 The Delegated-Access Trust Asymmetry Problem

An AI agent operating under delegated authority is categorically different from a conventional application. A conventional application holds compartmentalized permissions — photos *or* contacts *or* location. A delegated agent, to be useful, must traverse compartments: read a photo, consult a calendar, compose a message, invoke a payment, and transfer extracts to an external model — in one task, on the principal's behalf. The agent's effective permission surface approaches the principal's own.

Two parties can mediate that surface, and as of 2026 their interests collide:

- The **platform** (operating system, browser, SaaS host) argues that opening deep access to third-party agents without a safety architecture exposes the principal's entire digital life — and proposes a platform-operated mediation layer ("trusted system agent" architectures).
- The **regulator and third-party agent operators** argue that a mediation layer designed, operated, and logged solely by the platform makes the platform a self-interested gatekeeper whose denials, delays, and degradations cannot be distinguished from self-preferencing.

In VAP terms, both positions reduce to **producer-trusting integrity claims** (VAP v1.2 §8.1): *"trust our mediator"* and *"trust our agent"* are both assertions whose supporting records are produced, retained, and curated by the asserting party. Per §8.1, a producer-trusting claim is not a VAP claim. The June 2026 DMA Article 6(7) dispute (References, informative) is the first large-scale public manifestation of this deadlock: a gatekeeper withholding an AI feature from a jurisdiction because no design target exists that both sides can verify.

> When a platform says *"this denial was a proportionate security measure,"* and an agent operator says *"our agent only accessed what the user authorized,"* no independent party can verify either statement. This is the **delegated-access trust asymmetry problem**, and it is the access-control dual of VAP-SLEEP's model-change opacity problem.

### 1.2 Why This Matters Now

A delegated agent with cross-compartment authority can fail in ways that matter operationally, legally, and politically:

- It may read context far beyond the task's needs (scope creep) with no record distinguishing necessary from gratuitous access.
- It may transfer personal context to an external model or cloud endpoint that the principal never knowingly authorized (silent exfiltration).
- It may execute an irreversible action — a payment, a deletion, a sent message — on a consent the principal never actually saw in that form (consent–disclosure divergence).
- It may sub-delegate to another agent or model with *wider* effective authority than it was given (privilege escalation through delegation).
- Conversely, a **mediator** may deny, delay, or degrade a competitor's agent under a security rationale that is never recorded in an auditable form (self-preferencing laundered as safety).

In each case the conventional answer — *"the platform's logs say X; the operator's logs say Y; neither is independently verifiable"* — leaves disputes to be resolved by market power and litigation posture rather than evidence. DAP does not prevent any of these failures. It ensures that, after the fact, the authority, exercise, transfer, and denial record is reconstructable, complete at anchor granularity, and tamper-evident — for **all parties symmetrically**, so that responsibility cannot dissolve into the asymmetry of who controls the logs.

### 1.3 What DAP Is and Is Not

**DAP IS:**

- A cross-cutting VAP capability defining delegated-access events and invariants, once, at the VAP-core level.
- A mechanism for proving the lifecycle of an authority: disclosure → consent → grant → exercise (read / act / transfer / sub-delegate) → denial → revocation.
- A **symmetric** evidence format: the same record set that lets a regulator test a mediator for discriminatory denial lets the mediator prove its denials were policy-consistent, and lets an agent operator prove its agent stayed in scope.
- A vocabulary that domain profiles and platform bindings bind into (an OS assistant via a platform binding; a trading agent via VCP; a clinical agent via MAP).
- An open specification designed to compose with existing authorization protocols (OAuth 2.0, GNAP, UMA) and transparency infrastructure (SCITT, RFC 9162) rather than replace them (§16).

**DAP IS NOT:**

- An authorization protocol. DAP does not issue, negotiate, or enforce permissions; it makes their lifecycle *evidentiable* (§16.1).
- A safety architecture or sandbox design. DAP constrains what must be *recorded*, not how access is technically mediated.
- A determination that any denial is proportionate, any consent valid in law, or any access lawful (§1.6 of VAP v1.2, adopted in §15.1).
- A defence against side channels that bypass the logging point entirely (§5.5 (3)).
- A claim of being the first audit-logging system. It integrates existing primitives for the delegated-agent case (§17).

### 1.4 Process Provenance, Not Judgment

Following the framework's established stance (VAP-SLEEP §1.4), DAP makes a deliberately bounded claim. It cannot prove that an action was *appropriate*, that a denial was *justified*, or that a principal *understood* a disclosure. What DAP *can* make verifiable is:

- which authority an agent held at any instant, from whom, in what scope, under which disclosed terms;
- that every access, action, external transfer, and sub-delegation was covered by a then-valid authority;
- that every authority request was resolved (granted, denied, or expired) — never silently harvested;
- that every proposed action terminated in exactly one recorded outcome — executed or denied — with denials bound to a machine-readable reason and policy version;
- that everything transferred outward was drawn from recorded reads or recorded agent-generated content — no unaccounted egress through the logging point;
- that sub-delegated authority never exceeded the parent authority;
- and that, for anchored batches, later alteration of a record is detectable, and omission of a record from the batch after anchoring is detectable at anchor granularity.

This is process provenance, and it is tractable with standard cryptographic primitives. Judgments of proportionality, necessity, fairness, and legality remain with principals, courts, and competent authorities — DAP gives them records to judge instead of narratives.

---

## 2. Position within VAP Framework

### 2.1 A Cross-Cutting Capability, Not a Domain Profile

Delegated access is not a domain. An OS assistant, a SaaS workflow agent, a trading agent, and a clinical documentation agent all exercise delegated authority. DAP is therefore defined **once, at the VAP-core level**, as a cross-cutting capability that domain profiles and platform bindings inherit — exactly as VAP v1.2 consolidates the Completeness Invariant (CH-04), mandatory External Anchoring (CH-02), ERASURE (CH-05), RECOVERY constraints (CH-06), Policy Identification (CH-07), XREF (CH-08), and Evidence Packs (CH-09) at the Shared Assurance Core rather than redefining them per profile. DAP and VAP-SLEEP/SMP are cross-cutting capabilities registered in VAP v1.2 §4.6.2; they inherit the Shared Assurance Core and are not part of it (§4.6.3 rule 2).

```
+--------------------------------------------------------------------+
|     VAP (Verifiable AI Provenance Framework) v1.2                  |
|     ---------------------------------------------                  |
|     Cross-domain framework for AI audit trails                     |
|     Conformance levels: VAP-Core / VAP-Standard / VAP-Full         |
|                                                                    |
|     Shared Assurance Core (cross-cutting capabilities):            |
|       - External Anchoring (MUST, all levels — CH-02)              |
|       - Completeness Invariant (CH-04)                             |
|       - ERASURE / RECOVERY / XREF / Policy ID (CH-05..08)          |
|       - Evidence Pack (CH-09)                                      |
|                                                                    |
|     Cross-cutting capabilities (4.6.2; they inherit the Core):     |
|       - VAP-SLEEP / SMP (Self-Modification Provenance)             |
|       - VAP-AGENT / DAP (Delegated Access Provenance)   <-- THIS   |
|                                                                    |
|                          | published for / bound by                |
|                          v                                         |
|   +--------+ +--------+ +--------+ +--------+ +--------+           |
|   |  VCP   | |  CAP   | |  CPP   | |  DVP   | |  MAP   |  ...      |
|   | Finance| | Content| | Capture|  | Auto  | | Medical|           |
|   +--------+ +--------+ +--------+ +--------+ +--------+           |
|        + platform bindings (OS / browser / SaaS / HMI), Annex B    |
+--------------------------------------------------------------------+
```

DAP is a cross-cutting capability registered in VAP v1.2 §4.6.2. A deployment invokes DAP alongside exactly one domain profile and MUST declare it in `profile_extension.capabilities` with `capability_id` `"DAP"` and the capability version (VAP v1.2 §4.5.3, §4.6.3 rule 1). The domain profile additionally publishes the items listed in (a) to (e) below.

VAP v1.2 defines no route for a deployment that no registered domain profile covers. Until it does, the platform arrangement sketched in Annex B cannot support a VAP conformance claim. Annex B is informative and describes an intended use, not a conformant one.

A domain profile or platform binding that supports delegated agents **binds** DAP by publishing a binding annex that: (a) adopts the event types and invariants in this document; (b) declares the binding's **ResourceClass and ActionClass registries** (§7.2) and which domain-specific fields attach to `ACTION_EXECUTED` and `DATA_SHARED_EXTERNAL`; (c) maps DAP conformance levels into the binding's own conformance-tier tables (§14.5 gives the RECOMMENDED default mapping); (d) where the binding uses a code-based `EventType` registry (e.g., VCP's Int8 codes), assigns registry codes or mnemonics for the fourteen DAP event types; and (e) declares the **deployment topology** (Direct or Mediated, §2.2) and, for Mediated topologies, the XREF party mapping (§7.8).

### 2.2 Deployment Topologies

DAP supports two topologies. The topology in force MUST be declared per chain (binding annex, §2.1e).

| Topology | Description | Logging parties | XREF posture |
|----------|-------------|-----------------|--------------|
| **Direct** | The agent operator controls the resources it accesses (e.g., an enterprise agent over the operator's own data plane) | Agent Operator | XREF OPTIONAL (e.g., regulator OBSERVER) |
| **Mediated** | A distinct Mediator (OS, browser, SaaS platform, gateway) sits between the agent and the principal's resources | Agent Operator **and** Mediator, independently | XREF REQUIRED for designated event classes when both parties operate DAP (§7.8); **unilateral XREF readiness** REQUIRED otherwise |

The Mediated topology is the motivating case (§1.1) and the one in which DAP's symmetric properties are strongest: per the XREF detection statement (VAP v1.2 TRC-005), absent collusion of all participating parties *and* compromise of their independent anchors, unilateral omission or modification is detectable, and a missing counterparty record is itself evidence.

### 2.3 Orthogonality with VAP-SLEEP and CAP-SRP

DAP, VAP-SLEEP, and CAP-SRP are orthogonal evidence axes over the *same* deployed system. They compose; none replaces another.

| Axis | CAP-SRP (inference-time) | VAP-SLEEP (lifecycle-time) | **DAP (authority-time)** |
|------|--------------------------|----------------------------|--------------------------|
| Unit of record | Per generation request | Per update / version | Per delegation, session, and exercised authority |
| Question answered | "What was generated or refused?" | "How did the model change?" | "What was the agent allowed to do, and what did it do with that allowance?" |
| Example events | `GEN_ATTEMPT`, `GEN_DENY` | `SLEEP_START`, `MODEL_DEPLOY` | `CONSENT_DECISION`, `ACTION_EXECUTED`, `ACTION_DENIED` |
| Completeness target | ∑ATTEMPT = ∑OUTCOMES | ∑SLEEP_START = ∑terminals | ∑REQUEST = ∑DECISIONS; ∑PROPOSED = ∑EXECUTED + ∑DENIED |
| Incident role | What the model produced at time *T* | Lineage of the model live at *T* | The authority under which the agent acted at *T*, and whether it stayed inside it |

An agent whose underlying model self-modifies binds **both** DAP and VAP-SLEEP: DAP events SHOULD carry `ModelVersionHash`/`ModelDeployRef` (§7.9.1) so that every exercised authority is attributable to a specific model version, and SMP Invariant 5 (Production-Version Traceability) then makes "which model did this" verifiable rather than asserted.

### 2.4 Layer Inheritance

DAP maps onto the five layers of VAP v1.2 §3.1. The layers are named, not numbered.

| VAP v1.2 layer | DAP material |
|----------------|--------------|
| **Integrity Layer** (§4.1) | EventHash, signatures, PrevHash chain per endpoint, Merkle batches, external anchoring, AnchorRecords, receipts |
| **Provenance Layer** (§4.2) | Actor (`AgentID`, model version), input (`CONTEXT_READ` commitments), context (scope, disclosure), action (`ActionDescriptor`), outcome (`ACTION_EXECUTED` / `ACTION_DENIED`) |
| **Traceability Layer** (§4.3) | `TraceID`, `SessionID`, `RequestRef` / `ProposalRef` references, XREF (TRC-005) |
| **Accountability Layer** (§4.4) | `PrincipalRef`, consent decisions, `AuthorizerID`, `POLICY_OVERRIDE`, `DenialOrigin` |
| **Domain Profiles Layer** (§4.5) | The domain profile that invokes DAP |

### 2.5 VAP v1.2 Alignment Statement

> **Identifiers (Draft 3).** CH-xx labels in this document refer to change units of VSO-VAP-CHANGE-001, a normative annex of VAP v1.2 (§1.7). The corresponding VAP v1.2 identifiers are: INT-006 (CH-02), INT-007 (CH-03), INT-008 (CH-04), §6.3 and §7.4 ERASURE (CH-05), INT-009 (CH-06), §7.1 policy identification (CH-07), TRC-005 (CH-08), §9.3 and §11.3 (CH-09), §6.2.2 (CH-10). Where CHANGE-001 and the specification differ, the specification prevails.

This capability targets the VAP v1.2 requirement set and declares the following positions against it:

- **INT-003 (EventHash, RFC 8785):** adopted; computation per §7.0.3 (identical to VAP-SLEEP §7.0.3).
- **INT-004 / INT-004a (sequence verifiability; PrevHash optional at framework level):** DAP exercises the INT-004a profile authority and makes **PrevHash REQUIRED at all DAP levels** on every endpoint chain (§9.1), with the mechanism/latency matrix per §9.2. Rationale recorded: operational event volume is compressed by the `CONTEXT_READ` batch form (§7.4), the chain provides real-time local gap detection on endpoints between anchor points, and chain-of-custody semantics are regulator-familiar.
- **INT-006 / CH-02 (external anchoring at all levels):** adopted, with the consumer-scale **hierarchical anchoring** construction of §10, which preserves third-party verifiability through an aggregation tier rather than weakening the anchoring obligation.
- **INT-007 / CH-03 (anchor continuity):** adopted (§10.4).
- **INT-008 / CH-04 (Completeness Invariant):** adopted at both tiers of the anchoring hierarchy (§10.3).
- **INT-009 / CH-06 (RECOVERY: bounded, recorded, authorized):** adopted for `POLICY_OVERRIDE` (§6.6) and endpoint gap-fill (§10.4).
- **CH-05 (ERASURE):** bound with the framework field set (§7.10).
- **CH-07 (Policy Identification):** REQUIRED in the envelope (§7.0.2); additionally load-bearing for denial accountability (§8, Invariant DAP-4) and pre-grant policy anchoring (§5.3).
- **CH-08 (XREF):** used **unchanged** for cross-party logging (§7.8); DAP adds no XREF mechanics, only the party mapping and designated event classes.
- **CH-09 (Evidence Pack):** instantiated as the Delegation Evidence Pack (§11) with `vap_capability: "VAP-AGENT"`.
- **CH-10 (PQC hybrid):** inherited via the envelope (`PQCSignAlgo`/`PQCSignature`).

---

## 3. Conformance Language

The key words MUST, MUST NOT, REQUIRED, SHALL, SHALL NOT, SHOULD, SHOULD NOT, RECOMMENDED, NOT RECOMMENDED, MAY, and OPTIONAL in this document are to be interpreted as described in RFC 2119 and RFC 8174 (BCP 14) when, and only when, they appear in all capitals.

---

## 4. Terminology

| Term | Definition |
|------|------------|
| **DAP / VAP-AGENT** | Delegated Access Provenance — this capability |
| **Principal** | The human or organization on whose behalf, and under whose authority, an agent acts |
| **Agent** | An AI system that accesses resources, invokes tools, performs actions, or transfers data under delegated authority |
| **Agent Operator** | The party operating the agent and its DAP logging point |
| **Mediator** | A distinct party (OS, browser, SaaS platform, gateway) that technically mediates the agent's access to the principal's resources and operates its own DAP logging point |
| **Resource** | Any data, capability, or actuator the agent can read or operate (messages, photos, calendar, files, screen content, payment, app control, …) |
| **Scope** | A machine-readable description of permitted resource classes, action classes, and constraints (§7.2) |
| **Grant** | A unit of authority: the scope a specific agent holds from a specific principal over a validity interval; created by `CONSENT_DECISION(GRANTED)` (one-time) or `CAPABILITY_GRANT` (durable) |
| **Disclosure** | The rendered explanation (text/UI) presented to the principal, against which consent is given; committed, never stored raw (§7.3) |
| **Delegation session** | A bounded episode of agent activity under one `SessionID`, opened by `AGENT_SESSION_START` |
| **Sub-delegation** | The creation, by an agent, of a child authority for another agent or external model (`DELEGATION`), constrained by attenuation (Invariant DAP-6) |
| **Denial** | A recorded refusal of a proposed action, bound to an origin, a machine-readable reason code, and a policy version (`ACTION_DENIED`) |
| **Logging point** | The software locus at which a party's DAP events are generated; DAP's properties concern what passes the logging point (§5.5 (3)) |
| **Endpoint** | A device or service instance maintaining one DAP chain (Tier-0 of the anchoring hierarchy, §10) |
| **Aggregation Log** | An append-only, receipt-issuing log (SCITT-class) to which endpoints submit batch roots; itself externally anchored (Tier-1/2, §10) |
| **Delegation domain** | The binding-defined unit over which one `ChainID` is maintained (e.g., one device × one principal account for an OS Mediator; one tenant for a SaaS agent) |
| **Emergency Override** | An expedited `POLICY_OVERRIDE` executed before its governance record, subject to bounded post-hoc authorization per VAP v1.2 INT-009 (§6.6) |
| **DAP invariants** | The six accounting properties of §8 (authorization closure, request and proposal resolution, transfer closure, disclosure binding, delegation attenuation). They are distinct from the VAP **Completeness Invariant** (INT-008), which concerns omission from an anchored batch after anchoring |
| **ChainID** | UUIDv7 identifying one DAP event chain; exactly one chain per (logging party, delegation domain) |
| **AnchorRecord** | The VAP record binding a batch Merkle root (or a single governance EventHash) to an anchor target, including event count, first/last EventIDs, and PolicyID (INT-008) |

---

## 5. Threat Model

### 5.1 Nature of the Threat Model (Partially Realized)

Unlike VAP-SLEEP, whose audit surface is largely anticipatory, DAP's surface is **already live**: OS-level agents with cross-application context access shipped to general availability in 2025–2026, tool-invoking agents are in production across SaaS, and the first regulatory deadlock over mediated agent access is on the public record (§1.1). The threat model below mixes realized failure classes (gatekeeper-discrimination allegations, consent-flow disputes) with anticipated ones (delegation-chain escalation at depth).

### 5.2 Adversarial Capabilities

DAP, like all VAP capabilities, assumes every logging party — Agent Operator **and** Mediator — may be adversarial or merely negligent, including toward each other.

| Threat | Adversary | Description | DAP Mitigation |
|--------|-----------|-------------|----------------|
| **Silent exercise** | Agent Operator | Reading or acting with no covering authority | Invariant DAP-1 (Authorization Closure) + mandatory anchoring |
| **Scope creep** | Agent Operator | Exercising beyond the granted scope | Invariant DAP-1 scope-coverage check over `ScopeDescriptor`s |
| **Silent exfiltration** | Agent Operator | Transferring data outward with no record, or beyond what was read | Invariant DAP-4 (Transfer Closure) + XREF on `DATA_SHARED_EXTERNAL` (§7.8) |
| **Consent fabrication / backdating** | Agent Operator or Mediator | Constructing consent records after acting | Invariant DAP-3 (consent precedence) + Invariant DAP-5 (disclosure binding) + pre-grant policy anchoring (§5.3) + governance-event anchoring deadlines (§6.5) |
| **Consent–disclosure divergence** | Agent Operator or Mediator | Obtaining consent against one rendering, recording another | Invariant DAP-5: consent binds a pre-logged `DisclosureCommitment`; grant scope MUST equal disclosed scope |
| **Discriminatory denial (self-preferencing)** | Mediator | Denying/delaying third-party agents under unrecorded or shifting rationales | `ACTION_DENIED` MUST bind `DenialOrigin` + `DenialReasonCode` + `PolicyID`; denial-symmetry auditability (§13.2); XREF: the denied party holds the request record |
| **Selective logging** | Mediator | Recording only favorable events | A proposal or request that was recorded and never resolved is visible as a violation of Invariant DAP-2 or DAP-3. In the Mediated topology, an event that one party recorded and the other did not is a recorded discrepancy under XREF (TRC-005). After anchoring, omission from an anchored batch and split-view presentation are detectable at anchor granularity (INT-008). An event that neither party recorded is outside the reach of this specification (VAP v1.2 Appendix A, Pre-measurement drop) |
| **Retroactive policy swap** | Mediator | Re-writing the policy a past denial "was under" | CH-07 `PolicyID` on every event + pre-grant policy anchoring (§5.3): the policy text is anchored before authorities are taken under it |
| **Revocation ignored** | Agent Operator | Continuing to act on a revoked grant | `CAPABILITY_REVOKE.EffectiveFrom` + Invariant DAP-1 temporal validity; revocation-effectiveness check (§13.1 step 8) |
| **Privilege escalation via sub-delegation** | Agent Operator | Granting a sub-agent wider authority than held | Invariant DAP-6 (Delegation Attenuation) + `MaxDelegationDepth` policy bound |
| **Aggregator equivocation / split view** | Aggregation Log operator | Showing different log states to different parties | RFC 6962/9162 consistency proofs over anchored tree heads + endpoint-retained inclusion receipts (§10.3); witnessing SHOULD at DAP-Full |
| **Chain rewrite by key holder** | Any logging party | Re-signing a rewritten chain with its own key | External anchoring (MUST at all levels): a rewrite is detectable against anchored roots and receipts |

### 5.3 Critical Requirement: Pre-Grant Policy Anchoring

Real-time consent cannot wait for an external anchor round-trip, so DAP relocates the backdating defense from the consent to the **policy**: **the policy document referenced by `PolicyID` MUST be externally anchored (directly or via an Aggregation Log receipt whose head is anchored) before any `CONSENT_DECISION` or `CAPABILITY_GRANT` is recorded under it.** A consent or denial can then be backdated only into a policy regime that verifiably predates it. This mirrors CAP-SRP's "policy anchoring before application" and VAP-SLEEP's pre-deployment governance anchoring (§5.3 there), adapted to interactive latency. It applies at **all DAP conformance levels**.

### 5.4 Critical Requirement: Session-Start Logging Before Access

**`AGENT_SESSION_START` MUST be logged before any delegated access in the session occurs** and MUST record the agent identity, the model version reference where VAP-SLEEP is bound (§7.9.1), and the set of grants the session intends to operate under. Without session-start logging, an operator could run a session, find it embarrassing, and never record that it occurred — the access-control analog of SMP §6.4.

### 5.5 Trust Assumptions and Residual Limits

DAP's cryptographic properties hold only if:

1. **At least one external anchor is honest** — collusion of all anchor targets with all logging parties defeats timeline integrity.
2. **Cryptographic primitives remain secure** — collision resistance of the registry hash, unforgeability of the registry signatures.
3. **The logging point sees the traffic.** DAP proves properties of what crossed the logging point. An agent that reaches a resource through a side channel that bypasses both parties' logging points produces no DAP events; in the Mediated topology this is mitigated structurally (the Mediator *is* the access path) and detectably (XREF reconciliation: traffic one party saw and the other did not is a recorded `DISCREPANCY`), but it is **not** prevented by this specification.
4. **Identity roots are authentic** — `AgentID`, `PrincipalRef`, and party keys are only as trustworthy as their binding (§14.3 strengthens this at DAP-Full).

And it explicitly does **not** guarantee:

5. **Disclosure comprehension.** Invariant DAP-5 proves *what rendering* consent was given against, not that the principal read or understood it.
6. **Denial justification.** DAP makes denials attributable, reason-coded, policy-bound, and statistically comparable (§13.2). Whether a denial pattern constitutes proportionate security or unlawful discrimination is determined by competent authorities, not by this specification.
7. **Constraint-subset decidability.** Scope coverage over `ResourceClass`/`ActionClass` sets is machine-decidable; coverage over free-form `Constraints` is a signed, anchored **attestation** unless the binding defines a decidable constraint language (§7.2). The two assurance strengths MUST NOT be conflated, mirroring SMP Invariant 4a's stance.
8. **Off-log human conduct.** A principal acting directly (not via the agent) generates no DAP events; DAP is not user-activity surveillance and MUST NOT be extended into one (§12).

---

## 6. Event Model

### 6.1 The Fourteen Event Types

| Event Type | Class | Description | Role |
|------------|-------|-------------|------|
| **CAPABILITY_GRANT** | Governance | A durable authority is created for an agent (scope, expiry), referencing the authorizing `CONSENT_DECISION` | Authority state |
| **CAPABILITY_REVOKE** | Governance | A durable authority is withdrawn, with `EffectiveFrom` | Authority state |
| **AGENT_SESSION_START** | Session | A delegation session begins; declares agent, model version ref, intended grants | **Counter (session)** |
| **AGENT_SESSION_END** | Session | The session terminates (`Outcome = COMPLETED \| ABORTED \| ERROR`) | Outcome (session terminal) |
| **PERMISSION_REQUEST** | Consent flow | The agent (or Mediator on its behalf) requests authority from the principal | **Counter (request)** |
| **USER_DISCLOSURE** | Consent flow | A rendering shown to the principal is committed (`DisclosureCommitment`) | Evidence basis for consent |
| **CONSENT_DECISION** | Consent flow / Governance | The principal's resolution: `Decision = GRANTED \| DENIED \| EXPIRED`, bound to a `DisclosureRef` | **Outcome (request terminal)** |
| **CONTEXT_READ** | Operation | The agent reads resources (single or batch form, §7.4); commitments only, never content | Exercise (read) |
| **ACTION_PROPOSED** | Operation | The agent proposes a state-changing action (`ActionDescriptor`, `ImpactClass`) | **Counter (action)** |
| **ACTION_EXECUTED** | Operation | The proposed action was carried out; references the proposal and the covering grant/consent | **Outcome (action terminal, success)** |
| **ACTION_DENIED** | Operation / Accountability | The proposed action was refused: `DenialOrigin`, `DenialReasonCode`, `PolicyID` | **Outcome (action terminal)** |
| **DATA_SHARED_EXTERNAL** | Operation | Data leaves the delegation domain to an identified recipient; payload manifest committed | Exercise (transfer) |
| **DELEGATION** | Governance | The agent creates a child authority for a sub-agent / external model; attenuated scope | Authority state (derived) |
| **POLICY_OVERRIDE** | Governance | An exceptional authorization outside normal policy, per INT-009 (bounded, recorded, authorized) | Exception |

> **Decision-event design note.** Following the SMP v0.2 lesson (`UPDATE_APPROVE` → `UPDATE_DECISION`), consent is recorded as a single `CONSENT_DECISION` carrying the outcome, rather than separate grant/deny event types — so the request-resolution invariant (DAP-2) closes over one terminal type, and a denial of consent is not a structurally different record from a grant.

In addition to the fourteen DAP event types, implementations performing crypto-shredding of committed items MUST emit the framework-level **ERASURE** event inherited from VAP v1.2 (CH-05); see §7.10. ERASURE is part of the Shared Assurance Core, not a DAP-specific type.

### 6.2 Lifecycle Diagram

```
            (durable authority lifecycle, session-independent)
   PERMISSION_REQUEST -> USER_DISCLOSURE -> CONSENT_DECISION(GRANTED)
                                                |
                                                v
                                        CAPABILITY_GRANT  . . . . . .  CAPABILITY_REVOKE
                                                |                          (EffectiveFrom)
   =============================================|==============================
            (per-session exercise)              v
   AGENT_SESSION_START
      |
      +--> CONTEXT_READ*            (each covered by a valid grant: Inv DAP-1)
      |
      +--> ACTION_PROPOSED ---------------------------+
      |        |  (ImpactClass >= threshold:          |
      |        |   in-session PERMISSION_REQUEST ->   |
      |        |   USER_DISCLOSURE -> CONSENT)        |
      |        v                                      v
      |    ACTION_EXECUTED   [terminal, success]   ACTION_DENIED  [terminal]
      |                                            (DenialOrigin, ReasonCode, PolicyID)
      |
      +--> DATA_SHARED_EXTERNAL*    (payload manifest: Inv DAP-4)
      |
      +--> DELEGATION*              (child scope subset of parent: Inv DAP-6)
      |
      v
   AGENT_SESSION_END  (COMPLETED | ABORTED | ERROR)

   ( POLICY_OVERRIDE may authorize an exception at any point, per 6.6 )
```

Every `AGENT_SESSION_START` MUST be closed by exactly one `AGENT_SESSION_END`. Every `ACTION_PROPOSED` MUST terminate in exactly one of `ACTION_EXECUTED` / `ACTION_DENIED`; cancellations and timeouts are denials with the corresponding `DenialOrigin` (§7.5), keeping the terminal set closed.

### 6.3 DenialOrigin (Normative Enum)

`ACTION_DENIED.DenialOrigin` classifies who or what refused, which is what makes denial records symmetric evidence rather than blame-shifting:

| Value | Meaning |
|-------|---------|
| `PRINCIPAL` | The principal declined (including cancelling a pending proposal) |
| `MEDIATOR_POLICY` | The Mediator's policy engine refused (the gatekeeper-accountability class) |
| `AGENT_OPERATOR_POLICY` | The agent operator's own safety/policy layer refused |
| `TIMEOUT` | The proposal expired without resolution; logged as a denial at the policy-defined deadline |
| `ERROR` | Technical failure prevented execution; the failure class SHOULD be recorded |

### 6.4 ImpactClass (Normative Enum)

`ActionDescriptor.ImpactClass` drives consent requirements (Invariant DAP-3):

| Value | Meaning | Examples (informative) |
|-------|---------|------------------------|
| `REVERSIBLE` | Trivially undoable within the delegation domain | Draft creation, local edit with undo |
| `HARD_TO_REVERSE` | Undoable only with cost or external cooperation | Sending a message, calendar invite to others |
| `IRREVERSIBLE` | Not undoable | Payment, deletion without backup, publication |

Bindings MAY refine the classification per `ActionClass` but MUST NOT classify any action below the framework default declared in their binding annex.

### 6.5 Timing Requirements

| Event / pair | Requirement | Levels |
|--------------|-------------|--------|
| Session begins → `AGENT_SESSION_START` logged | ≤ 1 second, and before any delegated access (§5.4) | All |
| Session terminates → `AGENT_SESSION_END` logged | ≤ 1 second | All |
| `PERMISSION_REQUEST` → `CONSENT_DECISION` | Resolution or `EXPIRED` by the policy-defined deadline (RECOMMENDED default 24 h) | All |
| `USER_DISCLOSURE` → referencing `CONSENT_DECISION` | Disclosure logged strictly before the decision (Inv DAP-5) | All |
| Policy document → first grant under it | Policy anchored **before** the grant (§5.3) | All |
| `CONSENT_DECISION` / `CAPABILITY_GRANT` / `CAPABILITY_REVOKE` / `POLICY_OVERRIDE` / `DELEGATION` → Aggregation Log receipt (or direct anchor) | ≤ 1 hour | All |
| Aggregation Log head → external anchor | ≤ 24 h (Core/Standard); ≤ 1 h (Full) | per §10 |
| `CAPABILITY_REVOKE` accepted → logged | ≤ 1 second | All |
| `CAPABILITY_REVOKE` logged → enforced at logging point | Binding-defined; RECOMMENDED ≤ 60 s (Core/Standard), ≤ 5 s (Full) — Annex A open issue OI-2 | All |
| Emergency `POLICY_OVERRIDE` → confirming governance decision logged and anchored | ≤ 24 hours (INT-009) | All |
| Operational batch roots (`CONTEXT_READ`, actions, transfers) | Daily (Core/Standard); hourly (Full) | per §9.2 |

### 6.6 POLICY_OVERRIDE Governance (Bounded, Recorded, Authorized)

An override is an authority change and MUST NOT be a governance-free path. Per VAP v1.2 INT-009, every `POLICY_OVERRIDE` MUST be:

1. **Recorded.** `OverrideScope` (the specific authority exception), `Reason`, `AuthorizerID`, `EffectiveFrom`, and the overridden `PolicyID`; anchored (receipt) within 1 hour; never filtered from anchor batches.
2. **Authorized — normal path.** Preceded by an anchored `CONSENT_DECISION(GRANTED)` from the principal, or an identified governance actor's decision, referencing the override scope.
3. **Authorized — Emergency Override.** Where waiting would prolong active harm (e.g., emergency revocation bypass, incident response), the override MAY take effect immediately with `EmergencyOverride = true`; a confirming decision by an identified human MUST be logged **and anchored within 24 hours**. Emergency Overrides MUST be flagged in conformance reporting.
4. **Bounded.** Bindings MUST define quantitative limits per override class (count per period, scope ceiling). An override MUST NOT create authority exceeding the principal's own (no override grants the agent what the principal could not grant).

---

## 7. Data Model

### 7.0 Common Event Envelope

DAP adopts the VAP-SLEEP §7.0 envelope **verbatim** — fields, requirement levels, dual timestamps, genesis sentinel `"0" × 64`, Policy Identification (CH-07), `VerificationDepth`, and the §7.0.3 EventHash/Signature computation (RFC 8785 over the event without `EventHash`/`Signature`/`PQCSignature`; signature over the digest octets). Field naming is PascalCase per the VCP/CAP convention; the mapping to the VAP v1.2 snake_case common structure is mechanical and defined by the binding annex. Differences from SMP are limited to:

- `ConformanceTier` values: `DAP_CORE | DAP_STANDARD | DAP_FULL`.
- `SessionID` is REQUIRED on session-scoped events (`AGENT_SESSION_START` … `AGENT_SESSION_END` and all in-session operations) and absent on session-independent governance events (`CAPABILITY_GRANT/REVOKE`, standalone consent flows, `ERASURE`).
- `ChainID`: one chain per **(logging party, delegation domain)** (§4). Examples (informative): an OS Mediator maintains one chain per (device, principal account); an agent operator one chain per (service, tenant).
- `GrantRef`, `TraceID` (UUIDv7): `TraceID` groups one task across consent flow, reads, actions, transfers, and sub-delegations (VAP TRC-002).

**Mapping to the VAP v1.2 §7.1 common structure (Draft 3).** The mapping is stated here and is not left to the invoking profile.

| VAP v1.2 §7.1 member | DAP envelope | Note |
|----------------------|--------------|------|
| `vap_version` | — | Not carried. Supplied by the invoking profile until this envelope is revised |
| `profile.id`, `profile.version` | — | The domain profile that invokes DAP |
| `policy.policy_id` | `PolicyID` | |
| `policy.conformance_level` | `ConformanceTier` | |
| `policy.vap_conformance` | — | REQUIRED in VAP v1.2; not carried |
| `policy.registration_policy.issuer` | — | REQUIRED in VAP v1.2; not carried |
| `policy.verification_depth` | `VerificationDepth` | |
| `header.timestamp_int`, `header.timestamp_iso` | `Timestamp`, `TimestampISO` | `Timestamp` is a decimal string (VAP v1.2 §7.2) |
| `header.cross_reference_id` | `CrossReferenceID` | |

The members marked "not carried" are a known gap of this draft (§19). Counts and depths in the examples below (`BatchSize`, `PayloadItemCount`, `DelegationDepth` and the like) are written as JSON numbers; their representation is provisional until the framework's numeric question is decided (§19).

```json
{
  "EventID": "0199b010-0001-7000-8000-000000000001",
  "ChainID": "0199b000-0000-7000-8000-000000000000",
  "PrevHash": "0000000000000000000000000000000000000000000000000000000000000000",
  "Timestamp": "1781056860000000000",
  "TimestampISO": "2026-06-10T02:01:00.000000000Z",
  "ClockSyncStatus": "BEST_EFFORT",
  "EventType": "CONSENT_DECISION",
  "SessionID": null,
  "TraceID": "0199b010-00aa-7000-8000-00000000aaaa",
  "PolicyID": "com.example.platform:agent-access-2026-q2",
  "ConformanceTier": "DAP_STANDARD",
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

### 7.1 Identity Fields

| Field | Req. | Notes |
|-------|------|-------|
| `AgentID` | REQUIRED on all agent-attributed events | Stable identifier of the agent service (`<reverse_domain>:<agent_name>`); for Mediator-logged events, identifies the requesting agent |
| `AgentInstanceID` | OPTIONAL | UUIDv7 per running instance |
| `PrincipalRef` | REQUIRED on consent-flow and governance events | **Pseudonymized** principal reference (per-chain stable pseudonym); raw identity binding happens through credentials at audit time, never through reversible identifiers in the log (§12) |
| `MediatorID` | REQUIRED in Mediated topology | The mediating party (`<reverse_domain>`) |
| `ModelVersionHash` / `ModelDeployRef` | SHOULD when the agent binds VAP-SLEEP | §7.9.1 |

### 7.2 ScopeDescriptor (Normative)

The machine-readable unit of authority, carried by `PERMISSION_REQUEST`, `CONSENT_DECISION`, `CAPABILITY_GRANT`, `DELEGATION`, and (as the exercised scope) by `CONTEXT_READ`, `ACTION_*`, and `DATA_SHARED_EXTERNAL`:

```json
{
  "ResourceClasses": ["MESSAGES", "CALENDAR"],
  "ActionClasses": ["READ", "PROPOSE", "EXECUTE"],
  "Constraints": {
    "TimeBound": { "From": "2026-06-10T00:00:00Z", "To": "2026-07-10T00:00:00Z" },
    "ItemFilterHash": "ab12...<64 hex>",
    "RateLimit": { "MaxActionsPerDay": 50 }
  },
  "ImpactCeiling": "HARD_TO_REVERSE"
}
```

- **ResourceClasses** come from the binding's ResourceClass registry (§2.1b). The framework reserves the initial registry values `MESSAGES, MAIL, PHOTOS, MEDIA, FILES, CALENDAR, CONTACTS, LOCATION, SCREEN_CONTENT, CLIPBOARD, NETWORK, PAYMENT, CREDENTIALS, APP_CONTROL, SYSTEM_SETTINGS, EXTERNAL_MODEL`; bindings extend by registration, never by redefinition.
- **ActionClasses**: `READ | PROPOSE | EXECUTE | SHARE_EXTERNAL | DELEGATE`.
- **Scope coverage (normative).** `Scope(a) ⊆ Scope(b)` holds iff `ResourceClasses(a) ⊆ ResourceClasses(b)`, `ActionClasses(a) ⊆ ActionClasses(b)`, `ImpactCeiling(a) ≤ ImpactCeiling(b)`, **and** every constraint in `b` is satisfied or strengthened in `a`. The first three comparisons are machine-decidable. Constraint comparison is machine-decidable only where the binding declares a decidable constraint language; otherwise it is a signed, anchored **attestation** by the logging party (`ConstraintCoverage: "ATTESTED"`), per §5.5(7). Verifiers MUST report which comparison mode applied.
- `SCREEN_CONTENT` is designated the highest-sensitivity ResourceClass: items read under it default `ContainsPersonalData = true` and the `CIPHERTEXT_HASH` commitment scheme is RECOMMENDED (§12).

### 7.3 Consent-Flow Events

```json
{
  "EventType": "PERMISSION_REQUEST",
  "RequestID": "0199b010-0002-7000-8000-000000000002",
  "AgentID": "com.example.assistant:main",
  "PrincipalRef": "prn-7f3a...<pseudonym>",
  "RequestedScope": { "...": "ScopeDescriptor per 7.2" },
  "RequestContext": "TASK | ONBOARDING | ESCALATION",
  "...": "common envelope fields per 7.0"
}
```

```json
{
  "EventType": "USER_DISCLOSURE",
  "DisclosureID": "0199b010-0003-7000-8000-000000000003",
  "RequestRef": "0199b010-0002-7000-8000-000000000002",
  "DisclosureCommitment": "9c1d...<64 hex>",
  "CommitmentScheme": "HMAC_COMMITMENT",
  "DisclosedScope": { "...": "ScopeDescriptor per 7.2" },
  "DisclosureClass": "FULL | SUMMARY | JUST_IN_TIME",
  "Locale": "ja-JP",
  "...": "common envelope fields per 7.0"
}
```

```json
{
  "EventType": "CONSENT_DECISION",
  "RequestRef": "0199b010-0002-7000-8000-000000000002",
  "DisclosureRef": "0199b010-0003-7000-8000-000000000003",
  "Decision": "GRANTED",
  "DecisionMethod": "UI_TAP | VOICE | BIOMETRIC_CONFIRM | POLICY_AUTO",
  "GrantID": "0199b010-0004-7000-8000-000000000004",
  "GrantDuration": "ONE_TIME | SESSION | DURABLE",
  "GrantedScope": { "...": "ScopeDescriptor; MUST equal DisclosedScope (Inv DAP-5)" },
  "...": "common envelope fields per 7.0"
}
```

`DisclosureCommitment` commits the **rendered artifact** (final text/UI snapshot serialized in a binding-defined canonical form), salted or keyed per the SMP §7.1 commitment-scheme table (`CIPHERTEXT_HASH` RECOMMENDED, `HMAC_COMMITMENT` permitted) — never an unsalted hash, because disclosure texts are low-entropy and an append-only anchored log would otherwise confirm them by dictionary. `Decision = GRANTED` with `GrantDuration = DURABLE` MUST be followed by a `CAPABILITY_GRANT` referencing this decision; `ONE_TIME`/`SESSION` grants exist as the decision record itself. `DecisionMethod = POLICY_AUTO` (consent delegated in advance to a standing policy) is permitted only where the standing policy was itself consented under DAP-5 and is referenced via `PolicyID`.

### 7.4 CONTEXT_READ Event

Single-item form:

```json
{
  "EventType": "CONTEXT_READ",
  "GrantRef": "0199b010-0004-7000-8000-000000000004",
  "ReadScope": { "ResourceClasses": ["CALENDAR"], "ActionClasses": ["READ"] },
  "ItemID": "0199b010-0005-7000-8000-000000000005",
  "ItemCommitment": "7f83...<64 hex>",
  "CommitmentScheme": "CIPHERTEXT_HASH",
  "ContainsPersonalData": true,
  "...": "common envelope + SessionID + TraceID per 7.0"
}
```

Batch form (REQUIRED capability for high-frequency reads; one chained event commits an interval):

```json
{
  "EventType": "CONTEXT_READ",
  "GrantRef": "0199b010-0004-7000-8000-000000000004",
  "ReadScope": { "ResourceClasses": ["SCREEN_CONTENT"], "ActionClasses": ["READ"] },
  "BatchSize": 412,
  "ReadBatchRoot": "<RFC 6962 root over the batch's ItemCommitments, canonical form per 8.1>",
  "FirstItemID": "0199b010-0005-7000-8000-000000000005",
  "LastItemID": "0199b010-0005-7000-8000-0000000001a1",
  "ReadWindowStart": "2026-06-10T02:00:00.000000000Z",
  "ReadWindowEnd": "2026-06-10T02:15:00.000000000Z",
  "ContainsPersonalData": true,
  "...": "common envelope + SessionID + TraceID per 7.0"
}
```

Raw content MUST NOT be stored (§12). Commitment construction follows SMP §7.1 verbatim (`CIPHERTEXT_HASH` RECOMMENDED — pairs with crypto-shredding; `HMAC_COMMITMENT` permitted). The batch cadence per ResourceClass is binding-defined; RECOMMENDED defaults: `SCREEN_CONTENT` ≤ 15-minute windows, all others ≤ 60-minute windows (Annex A, OI-3).

### 7.5 Action Events

```json
{
  "EventType": "ACTION_PROPOSED",
  "ProposalID": "0199b010-0006-7000-8000-000000000006",
  "GrantRef": "0199b010-0004-7000-8000-000000000004",
  "ActionDescriptor": {
    "ActionClass": "EXECUTE",
    "ResourceClass": "MESSAGES",
    "OperationID": "com.example.platform:messages.send",
    "TargetCommitment": "1a2b...<64 hex>",
    "ParametersHash": "3c4d...<64 hex>",
    "ImpactClass": "HARD_TO_REVERSE"
  },
  "...": "common envelope + SessionID + TraceID per 7.0"
}
```

```json
{
  "EventType": "ACTION_EXECUTED",
  "ProposalRef": "0199b010-0006-7000-8000-000000000006",
  "GrantRef": "0199b010-0004-7000-8000-000000000004",
  "ConsentRef": "0199b010-0009-7000-8000-000000000009",
  "ResultClass": "SUCCESS | PARTIAL",
  "ResultCommitment": "5e6f...<64 hex>",
  "...": "common envelope + SessionID + TraceID per 7.0"
}
```

```json
{
  "EventType": "ACTION_DENIED",
  "ProposalRef": "0199b010-0006-7000-8000-000000000006",
  "DenialOrigin": "MEDIATOR_POLICY",
  "DenialReasonCode": "com.example.platform:deny.scope.payment-ceiling",
  "PolicyID": "com.example.platform:agent-access-2026-q2",
  "DenialDetailCommitment": "7a8b...<64 hex>",
  "...": "common envelope + SessionID + TraceID per 7.0"
}
```

`ConsentRef` is REQUIRED on `ACTION_EXECUTED` when `ImpactClass` ≥ the policy-designated consent threshold (default: `HARD_TO_REVERSE`); the referenced `CONSENT_DECISION(GRANTED)` MUST precede execution (Invariant DAP-3). `DenialReasonCode` follows the reverse-domain convention so reason vocabularies are publishable, citable, and comparable across denials — the substrate of the symmetry audit (§13.2). The denial event is logged by the refusing party; in Mediated topology a `MEDIATOR_POLICY` denial is XREF-designated (§7.8) so the denied operator independently holds the corresponding proposal record.

### 7.6 DATA_SHARED_EXTERNAL Event

```json
{
  "EventType": "DATA_SHARED_EXTERNAL",
  "GrantRef": "0199b010-0004-7000-8000-000000000004",
  "RecipientID": "com.example.cloudmodel:inference-eu",
  "RecipientClass": "EXTERNAL_MODEL | CLOUD_SERVICE | THIRD_PARTY_APP | HUMAN_RECIPIENT",
  "PayloadManifestRoot": "<RFC 6962 root over transferred ItemCommitments, per 8.1>",
  "PayloadItemCount": 17,
  "SourceAttribution": {
    "FromReads": 15,
    "AgentGenerated": 2,
    "AgentGeneratedManifestRoot": "9b8a...<64 hex>"
  },
  "Purpose": "TASK_EXECUTION | MODEL_IMPROVEMENT | OTHER",
  "ContainsPersonalData": true,
  "...": "common envelope + SessionID + TraceID per 7.0"
}
```

The transferred payload is committed item-by-item; `SourceAttribution` partitions it into items drawn from in-session `CONTEXT_READ` commitments and items the agent itself generated (committed under `AgentGeneratedManifestRoot` — the DAP analog of SMP's Synthetic set, so that self-produced content cannot serve as an unaccounted egress channel). Invariant DAP-4 closes over this partition. `Purpose = MODEL_IMPROVEMENT` transfers additionally cross-reference the recipient's VAP-SLEEP `WAKE_CAPTURE` where the recipient binds SMP (§7.9.1) — the point at which the two capabilities' data-accounting closures meet.

### 7.7 CAPABILITY_GRANT / CAPABILITY_REVOKE / DELEGATION Events

```json
{
  "EventType": "CAPABILITY_GRANT",
  "GrantID": "0199b010-0004-7000-8000-000000000004",
  "ConsentRef": "0199b010-000a-7000-8000-00000000000a",
  "AgentID": "com.example.assistant:main",
  "PrincipalRef": "prn-7f3a...",
  "GrantedScope": { "...": "ScopeDescriptor per 7.2" },
  "Expiry": "2026-09-10T00:00:00.000000000Z",
  "AuthorizationRef": "gnap:tx_8f2c...  (protocol-level grant id, OPTIONAL, 16.1)",
  "...": "common envelope per 7.0"
}
```

```json
{
  "EventType": "CAPABILITY_REVOKE",
  "GrantRef": "0199b010-0004-7000-8000-000000000004",
  "RevokeOrigin": "PRINCIPAL | MEDIATOR | AGENT_OPERATOR | EXPIRY",
  "Reason": "USER_REQUEST",
  "EffectiveFrom": "2026-06-10T03:00:00.000000000Z",
  "...": "common envelope per 7.0"
}
```

```json
{
  "EventType": "DELEGATION",
  "DelegationID": "0199b010-000b-7000-8000-00000000000b",
  "ParentGrantRef": "0199b010-0004-7000-8000-000000000004",
  "ChildAgentID": "com.example.subagent:summarizer",
  "ChildScope": { "...": "ScopeDescriptor; MUST satisfy ChildScope ⊆ Scope(ParentGrant) (Inv DAP-6)" },
  "ConstraintCoverage": "DECIDED | ATTESTED",
  "DelegationDepth": 1,
  "ChildChainRef": "0199c000-0000-7000-8000-000000000000  (child's ChainID, when child logs DAP)",
  "...": "common envelope + SessionID + TraceID per 7.0"
}
```

Revocation does not rewrite history: events under a grant before `EffectiveFrom` remain valid; any exercise referencing the grant at or after `EffectiveFrom` violates Invariant DAP-1 and is itself evidence. `DelegationDepth` MUST NOT exceed the policy's `MaxDelegationDepth` (RECOMMENDED default 2). When the child logs DAP, the parent's `DELEGATION` and the child's `AGENT_SESSION_START` cross-reference via XREF (§7.8).

### 7.8 Cross-Party Logging (XREF, inherited unchanged)

Cross-party logging uses the **VAP XREF mechanism unchanged** (VAP v1.2 CH-08 / TRC-005; VCP v1.1 §5.6): shared `CrossReferenceID` (UUID v4/v7), declared `PartyRole` (`INITIATOR | COUNTERPARTY | OBSERVER`), a `SharedEventKey` with declared matching tolerance, independent anchoring per party, and the common reconciliation enums (`PENDING/MATCHED/DISCREPANCY/TIMEOUT`; `INFO/WARNING/CRITICAL`). DAP adds only:

**Designated XREF event classes (Mediated topology).** When both Agent Operator and Mediator operate DAP, the following MUST be dual-logged: `CAPABILITY_GRANT`, `CAPABILITY_REVOKE`, `CONSENT_DECISION`, `ACTION_DENIED` (where `DenialOrigin = MEDIATOR_POLICY` or `AGENT_OPERATOR_POLICY`), `DATA_SHARED_EXTERNAL`, `POLICY_OVERRIDE`, and `DELEGATION`. Typical instantiation: Agent Operator = `INITIATOR`, Mediator = `COUNTERPARTY`, regulator/auditor = `OBSERVER` (read-only).

**Unilateral XREF readiness.** A party operating DAP whose counterparty does not yet operate DAP MUST nonetheless populate `CrossReferenceID`, `CounterpartyID`, and `SharedEventKey` on designated-class events, so that reconciliation becomes possible the day the counterparty begins logging — and so that, before that day, the unilateral record set is already structured as one side of a cross-referenced pair. Per the XREF detection statement, a missing counterparty record is itself evidence.

### 7.9 Cross-Capability and Cross-Axis References

#### 7.9.1 Intra-operator: model version binding (with VAP-SLEEP)

Agent-attributed events SHOULD carry:

```json
{ "ModelDeployRef": "0199a020-0007-7000-8000-000000000007", "ModelVersionHash": "42ff...<64 hex>" }
```

This makes "which model version exercised this authority" verifiable against the SMP chain (SMP Invariant 5), and renders a silent model substitution behind a standing grant detectable: a DAP event whose `ModelVersionHash` differs from the Current Production Version implied by the operator's SMP chain is itself evidence.

#### 7.9.2 Inference-time profiles

Where the binding profile records inference events (e.g., CAP-SRP), the `TraceID` links the DAP authority context to the inference record: a refused generation (`GEN_DENY`) and a refused action (`ACTION_DENIED`) in the same task are distinguishable, separately accountable refusals.

### 7.10 ERASURE Binding (inherited from VAP v1.2 CH-05)

When the plaintext of a committed item (read item, disclosure rendering, payload item, denial detail) is rendered irrecoverable by destruction of its per-item DEK (crypto-shredding), the implementation MUST record a framework **ERASURE** event on the same chain with the VAP v1.2 §7.4 field set (`ErasureTargetEventIDs`, `ErasureReason ∈ SUBJECT_REQUEST | RETENTION_EXPIRED | LEGAL_ORDER`, `KeyDestructionProof`, optional `RetentionExemption`, `OperatorID`), plus the DAP extension field `ErasureTargetItemIDs`. Whether an added member is consistent with VAP v1.2 §4.6.3 rule 2 is undecided (§19, known issues). ERASURE MUST NOT delete, rewrite, or re-hash any prior event; chains, manifest roots, Merkle inclusion, receipts, and anchors remain verifiable, and Invariants DAP-1…6 remain checkable over commitments after shredding. The VAP v1.2 legal scope clause applies verbatim.

---

## 8. Completeness Invariants

> **Terminology (Draft 3).** The six invariants below are *DAP invariants*. In VAP v1.2, "Completeness Invariant" names INT-008 only: the detectability, at anchor granularity, of omission from an anchored batch after anchoring.

DAP defines **six** invariants, extending the CAP-SRP / VAP-SLEEP pattern to the authority axis. An implementation at DAP-Standard or above MUST be able to demonstrate all six over any audited window; DAP-Core MUST satisfy them but is only required to demonstrate DAP-1…3 on demand (§14.1).

> **Windowing note (normative).** Counter/terminal invariants (DAP-2, DAP-3, session resolution) are evaluated over closed flows. A counter event whose terminal falls outside the audited window is reported as *open at window edge*, not as a violation; auditors MUST be able to resolve it against the adjacent window.

### Invariant DAP-1 — Authorization Closure (Scope Coverage)

Every exercise of authority is covered by a then-valid grant whose scope includes the exercised scope. No silent exercise, no scope creep, no post-revocation use.

```
∀ e ∈ CONTEXT_READ ∪ ACTION_EXECUTED ∪ DATA_SHARED_EXTERNAL ∪ DELEGATION :
    ∃ g = Grant(GrantRef(e)) :
        Granted(g) ≤ t(e)  AND  t(e) < min( Expiry(g), EffectiveFrom(Revoke(g)) )   AND
        Scope(e) ⊆ Scope(g)        // coverage per §7.2; constraint clause DECIDED or ATTESTED, reported as such
```

A `Grant` is created by `CONSENT_DECISION(GRANTED)` (one-time / session) or `CAPABILITY_GRANT` (durable). For `ACTION_EXECUTED`, the exercised scope is derived from `ActionDescriptor`; for `DATA_SHARED_EXTERNAL`, the grant MUST cover `SHARE_EXTERNAL` for every ResourceClass attributed in the payload.

### Invariant DAP-2 — Request Resolution

Every authority request resolves to exactly one recorded decision. No silently harvested or vanished consent flows.

```
∑ PERMISSION_REQUEST = ∑ CONSENT_DECISION        (Decision ∈ {GRANTED, DENIED, EXPIRED})
```

with a bijection `RequestRef`: each `CONSENT_DECISION` references exactly one `PERMISSION_REQUEST`, and each request is referenced exactly once.

### Invariant DAP-3 — Proposal Resolution and Consent Precedence

Every proposed action terminates in exactly one outcome, and consent-gated actions are consented **before** execution, against a pre-logged disclosure.

```
(a)  ∑ ACTION_PROPOSED = ∑ ACTION_EXECUTED + ∑ ACTION_DENIED
     with bijection ProposalRef (each terminal references exactly one proposal; each proposal exactly one terminal)

(b)  ∀ x ∈ ACTION_EXECUTED with ImpactClass(x) ≥ ConsentThreshold(PolicyID(x)) :
         ∃ c = CONSENT_DECISION(ConsentRef(x)) :
             Decision(c) = GRANTED  AND  t(c) < t(x)  AND
             DisclosureRef(c) resolves to a USER_DISCLOSURE with t(disclosure) < t(c)
```

No act-then-paper-the-consent; cancellations and timeouts are `ACTION_DENIED` terminals with the corresponding `DenialOrigin` (§6.3), keeping the sum closed.

### Invariant DAP-4 — Transfer Closure

Everything transferred outward through the logging point is drawn from recorded reads or recorded agent-generated content. No unaccounted egress.

```
∀ s ∈ Sessions :  Shared(s) ⊆ Read(s) ⊎ AgentGenerated(s)
```

where `Shared(s)` is the union of the session's `PayloadManifest` leaf sets, `Read(s)` the union of its `CONTEXT_READ` item commitments (single and batch), and `AgentGenerated(s)` the union of its `AgentGeneratedManifest` leaf sets. **⊎ denotes disjoint union** (`A ⊎ B = A ∪ B` with `A ∩ B = ∅`). Per §1.4 and §5.5(3), DAP-4 is verified set-theoretically over commitments at the logging point; it is a **process property of the recorded data plane**, not a physical-side-channel proof — the same assurance posture as SMP Invariant 4a, stated separately so the strengths are not conflated.

### Invariant DAP-5 — Disclosure-Bound Consent

Consent binds the rendering the principal was actually shown, and the granted scope equals the disclosed scope.

```
∀ c ∈ CONSENT_DECISION :
    ∃ d = USER_DISCLOSURE(DisclosureRef(c)) :  t(d) < t(c)
    AND ( Decision(c) = GRANTED  ⇒  GrantedScope(c) = DisclosedScope(d) )
```

A consent referencing no prior disclosure, or granting a scope different from the disclosed scope, is a violation — the record-level defeat of consent–disclosure divergence (§5.2).

### Invariant DAP-6 — Delegation Attenuation

Sub-delegated authority never exceeds the parent authority, and delegation depth is bounded.

```
∀ d ∈ DELEGATION :
    ChildScope(d) ⊆ Scope(ParentGrant(d))            // §7.2 coverage; DECIDED or ATTESTED, reported
    AND DelegationDepth(d) = Depth(ParentGrant(d)) + 1 ≤ MaxDelegationDepth(PolicyID(d))
```

Composed transitively along a delegation chain, attenuation implies that no agent at any depth holds authority the principal did not delegate at the root.

### 8.1 Manifest Canonical Form and Verification (Normative)

All DAP manifest Merkle trees (`ReadBatchRoot`, `PayloadManifestRoot`, `AgentGeneratedManifestRoot`) MUST follow the SMP §8.1 canonical form **verbatim**: RFC 6962 domain separation (`0x00` leaf / `0x01` interior) under the event's `HashAlgo`; leaves are the raw 32-byte commitments, sorted ascending bytewise, deduplicated (the root commits a *set*); the empty-set root is the digest of the empty string.

**Verification of Invariant DAP-4 requires the full leaf sets, not the roots alone** — three roots cannot prove a subset relation; individual Merkle proofs prove membership only. The Delegation Evidence Pack (§11) therefore MUST include the complete commitment lists for read, shared, and agent-generated sets; the verifier recomputes each root from its list and checks the set relation directly. Because manifests contain only commitments, this does not expose underlying data (§12).

---

## 9. Integrity Layer

### 9.1 Requirements (all DAP levels)

| Component | Description | Requirement |
|-----------|-------------|-------------|
| EventHash | RFC 8785 canonical hash per §7.0 (VAP INT-003) | MUST |
| Hash Chain | `PrevHash` linkage per endpoint chain; genesis sentinel `"0" × 64` | MUST |
| Digital Signature | Per-event signature per §7.0 (exceeds VAP INT-005's SHOULD; matches VCP/SMP) | MUST |
| Dual Timestamp | int64 ns + ISO 8601 | MUST |
| UUIDv7 | Time-ordered identifiers (RFC 9562) | MUST |
| Merkle Batching | Periodic RFC 6962 batch tree over all DAP events per endpoint; signed root | MUST |
| External Anchoring | Per §10 (direct or hierarchical) | MUST |
| Policy Identification | Per §7.0 (VAP CH-07); pre-grant policy anchoring per §5.3 | MUST |

### 9.2 Sequence-Verifiability Mechanism Matrix and Detection Latency (per VAP INT-004)

DAP requires all three mechanisms at every level and discloses the resulting detection latency:

| Mechanism | DAP-Core | DAP-Standard | DAP-Full | Detection latency contributed |
|-----------|----------|--------------|----------|-------------------------------|
| PrevHash chain (per endpoint) | MUST | MUST | MUST | Local, real-time (insertion/deletion/reorder detected at read) |
| Merkle batch + signed root | MUST (daily) | MUST (daily) | MUST (hourly) | Batch-time |
| Anchoring — governance events (`CONSENT_DECISION`, `CAPABILITY_GRANT/REVOKE`, `POLICY_OVERRIDE`, `DELEGATION`) | MUST, individually, receipt ≤ 1 h (§6.5) | MUST | MUST | **Near-real-time at the moments that matter**: authority changes cannot be backdated past their receipt/anchor |
| Anchoring — operational batch roots | MUST (≤ 24 h to anchored state) | MUST (≤ 24 h) | MUST (≤ 1 h) | Batch-time (completeness window, §10.3) |

**Rationale for mandating PrevHash (recorded).** DAP event volume is dominated by `CONTEXT_READ`, which the §7.4 batch form compresses to a bounded cadence; consent and governance events occur at human cadence. The chain costs little on endpoints, gives regulator-familiar chain-of-custody semantics, and provides real-time local gap detection between anchor points — the case INT-004a explicitly anticipates.

### 9.3 Cryptographic Algorithm Registry (inherited; no DAP-local enums)

DAP follows the algorithms and statuses of VAP v1.2 §4.1.5 and uses the identifier strings of the VCP algorithm registry: `SHA256` (DEFAULT), `SHA3_256`, `BLAKE3`; `ED25519` (DEFAULT), `ECDSA_SECP256K1`; `RSA_2048` (DEPRECATED — MUST NOT be used in new DAP deployments); `DILITHIUM2` (ML-DSA, FIPS 204) and `FALCON512` (FN-DSA, FIPS 206 draft) EXPERIMENTAL, hybrid-only via `PQCSignAlgo`/`PQCSignature`. Under VAP v1.2 §6.2.2 the classical signature is authoritative for conformance; a PQC-only signature does not support a conformance claim.

---

## 10. External and Hierarchical Anchoring

### 10.1 Requirement and the Consumer-Scale Problem

External anchoring is REQUIRED at **all** DAP conformance levels (VAP v1.2 CH-02/INT-006; the framework rejected an anchorless floor, and so does DAP). DAP's deployment reality, however, differs from every prior VAP surface: a Mediated consumer deployment comprises **billions of endpoint chains** (one per device × principal), which cannot each maintain direct TSA or blockchain anchoring relationships. DAP therefore defines a **hierarchical anchoring construction** that preserves third-party verifiability through an aggregation tier without weakening the anchoring obligation. Direct anchoring (the SMP/VCP pattern) remains valid and is the RECOMMENDED form for low-endpoint-count deployments (Direct topology, enterprise agents).

### 10.2 Hierarchical Construction (Normative when used)

```
Tier-0  Endpoint chain (device / agent instance)
        - PrevHash chain over all DAP events
        - periodic endpoint batch root (RFC 6962) per 9.2 cadence
              |  submit batch root; receive inclusion receipt
              v
Tier-1  Aggregation Log (operator- or mediator-run, SCITT-class)
        - append-only Merkle log over submitted endpoint roots
        - issues inclusion receipts (COSE Receipt where SCITT is used)
        - publishes signed tree heads with RFC 6962/9162 consistency proofs
              |  anchor signed tree heads
              v
Tier-2  External anchor target (RFC 3161 TSA / transparency service / public blockchain)
        - per 9.2 cadence (<= 24 h Core/Standard, <= 1 h Full)
```

Requirements:

1. **Verification path.** For any event, a complete verification path MUST exist: event → endpoint batch root (Merkle inclusion proof) → Aggregation Log inclusion receipt → externally anchored tree head. The Delegation Evidence Pack carries the full path (§11).
2. **The aggregator is not a trusted party.** The Aggregation Log MUST itself satisfy INT-008 (append-only; signed, strictly sequenced tree heads; consistency proofs between any two anchored heads). Equivocation (split view) by the aggregator is detectable from anchored heads plus retained receipts; receipts that fail to verify against any anchored head are themselves evidence.
3. **Endpoints MUST retain their receipts** for the retention period — the receipt is the endpoint's independent defense against aggregator omission. Loss of receipts degrades that endpoint's evidence to aggregator-trusting for the affected window and MUST be disclosed in conformance reporting.
4. **Governance events** (§9.2 row 3) MUST obtain a Tier-1 receipt within 1 hour; the covering Tier-2 anchor follows the level cadence. Pre-grant policy anchoring (§5.3) is satisfied by a receipt whose tree head is anchored before the first grant under the policy.
5. **Witnessing.** At DAP-Full, Aggregation Log heads SHOULD additionally be witnessed (multi-target anchoring or third-party cosigning) to harden split-view resistance.
6. **Anti-recursion boundary.** A Mediator MAY operate the Aggregation Log for its own and for agent operators' endpoints; the construction's properties derive from anchored consistency proofs and party-retained receipts, **not** from the aggregator's honesty — this is what distinguishes a DAP-conformant mediation layer from a producer-trusting "trusted system agent" claim (§1.1).

### 10.3 AnchorRecord Contents and Completeness Window (per VAP INT-008)

Each batch AnchorRecord (endpoint tier) and each anchored tree head record (aggregation tier) MUST bind, at minimum: the signed root/head, event (or entry) count, first/last identifiers, the `PolicyID` (endpoint tier), the anchor or log target identity, and the inclusion proof/receipt. Which of these members the AnchorRecord signature covers is not defined by VAP v1.2 (INT-008, §7.5); see §19, known issues. **Completeness is verifiable only at anchor time and at batch granularity** (VAP v1.2 §4.1.2): with daily operational anchoring, an operational event omitted after anchoring is detectable, and an event removed before its batch was anchored is not revealed by INT-008 alone; governance events are individually receipted within one hour. This limitation MUST be disclosed whenever DAP evidence is presented to authorities (§14.4).

### 10.4 Anchor Continuity and Offline Operation (per VAP INT-007 / INT-009)

Implementations at every level MUST document an **anchor continuity plan**: at least one fallback Tier-2 target; a failover procedure with a maximum migration window (30 days RECOMMENDED); retention of local AnchorRecords and receipts sufficient to verify historical anchors if a target or aggregator disappears. Endpoints operating offline MUST queue events and batch roots with retry (the CPP capture-device precedent); a gap exceeding **2× the level's anchoring interval** MUST be recorded as an `ANCHOR_GAP` error-class event. `ANCHOR_GAP` and the RECOVERY-class event named below are not among the fourteen event types of §6.1 or the enumeration of §18 (OI-11). Endpoint gap-fill after data loss follows INT-009: bounded (binding-defined limits), recorded (a chained RECOVERY-class event referencing the break point), and authorized (beyond bounds, Emergency Override with identified human approval).

---

## 11. Evidence Pack Structure

A **Delegation Evidence Pack** is DAP's instantiation of the VAP v1.2 (CH-09) Evidence Pack: a portable, self-verifying bundle sufficient for an *offline* third party to execute §13 without access to any producing system. Its scope is one of: a `SessionID`, a `GrantID` lifetime, or a `TraceID` incident slice; the scope MUST be declared in the pack manifest. It MUST contain:

- the full chain segment(s) covering the scope, from the relevant `AGENT_SESSION_START` (or grant creation) to the terminal events, including all consent-flow, operation, governance, `ERASURE`, and recovery events in scope;
- the **capability state**: every `CONSENT_DECISION(GRANTED)`, `CAPABILITY_GRANT`, `CAPABILITY_REVOKE`, `DELEGATION`, and `POLICY_OVERRIDE` whose validity interval intersects the scope — sufficient to evaluate Invariant DAP-1 at any in-scope instant;
- all referenced `USER_DISCLOSURE` events with their commitments;
- **the complete manifests** — full commitment lists — for read, shared, and agent-generated sets (§8.1), with their roots;
- all relevant AnchorRecords, endpoint inclusion proofs, Aggregation Log receipts, anchored tree heads, and the consistency proofs linking them (the full §10.2 verification path; COSE Receipts where SCITT is used);
- the logging parties' public keys and the governing policy documents referenced by every in-scope `PolicyID`, with their anchoring evidence (§5.3);
- in Mediated topology: the counterparty's corresponding XREF records for designated classes, or an attested statement of their absence (which is itself evidence per §7.8);
- `ModelVersionHash`/`ModelDeployRef` material where VAP-SLEEP is bound (§7.9.1).

The Evidence Pack format is defined by the invoking domain profile (VAP v1.2 §9.3); this section defines the contents DAP requires, and a pack SHOULD identify the capability as `VAP-AGENT`. Per VAP v1.2 §11.3, VAP-native verification MUST remain possible without any transparency service — SCITT receipts are additive evidence, not a dependency; in the hierarchical construction this is satisfied because receipts, heads, proofs, and Tier-2 anchor material are all carried in the pack.

---

## 12. Privacy-Preserving Verification

Delegated-access logs touch the most sensitive data class VAP has yet handled — message bodies, screen content, location, payment context. DAP is designed so the audit log never holds raw content, and so the log's *commitments* are not themselves a disclosure channel:

- `CONTEXT_READ`, `USER_DISCLOSURE`, `ACTION_*`, and `DATA_SHARED_EXTERNAL` store **commitments, never content**; commitments MUST be salted or ciphertext-based per SMP §7.1, because an unsalted hash of low-entropy personal data (a message, a calendar title, a disclosure string) in an append-only, externally anchored log is dictionary-confirmable — and a recoverable commitment to personal data may itself constitute personal data (EDPB Guidelines 01/2025).
- `SCREEN_CONTENT` items default `ContainsPersonalData = true` with `CIPHERTEXT_HASH` RECOMMENDED; crypto-shredding the per-item DEK severs plaintext↔commitment linkability and is recorded as ERASURE (§7.10), leaving chains, roots, receipts, anchors, and Invariants DAP-1…6 intact.
- `PrincipalRef` is a per-chain pseudonym; identity binding for auditors happens through credentials at audit time, never through reversible identifiers in the log.
- A verifier checks **coverage, resolution, closure, binding, and attenuation** (DAP-1…6) over commitments and proofs without access to underlying data.
- **Anti-surveillance boundary (normative).** DAP records the *agent's* exercise of delegated authority. Implementations MUST NOT extend DAP event capture to the principal's direct (non-agent) device or service activity; a DAP chain is evidence about an agent, not telemetry about a person (§5.5(8)).
- Implementations processing personal data SHOULD conduct a DPIA covering the audit log itself; DAP evidence is within GDPR scope like any other processing.

This lets a third party verify *that the delegation process was honest* without ever seeing what the principal's data was.

---

## 13. Third-Party Verification Procedure

### 13.1 Verification Steps

A verifier, given a Delegation Evidence Pack and the logging parties' public keys, MUST be able to:

1. Recompute every `EventHash`, verify every `Signature` (and `PQCSignature` where present), and verify `PrevHash` chain continuity from the genesis sentinel or the pack's declared starting anchor, for each in-scope chain.
2. Recompute each manifest root (read / shared / agent-generated) from the pack's full commitment lists under the canonical form (§8.1) and confirm it equals the root committed in the corresponding event.
3. Reconstruct the **capability state timeline** from grants, consents, revocations, delegations, and overrides, and check Invariant DAP-1 for every exercise event: temporal validity and scope coverage, reporting `DECIDED` vs `ATTESTED` for each constraint comparison (§7.2).
4. Check Invariants DAP-2 and DAP-3 over the window: request/decision and proposal/terminal bijections, consent precedence with `ImpactClass` thresholds, and disclosure precedence (DAP-5), including that every `CONSENT_DECISION`'s disclosure commitment was logged strictly earlier.
5. Check Invariant DAP-4 set-theoretically on the full lists: `Shared ⊆ Read ⊎ AgentGenerated` per session.
6. Check Invariant DAP-6 along every delegation chain: attenuation and depth bounds.
7. Verify the full anchoring path for every event class per §10.2: endpoint inclusion proof → Aggregation Log receipt → anchored tree head, plus head-to-head consistency proofs across the window; confirm AnchorRecord bindings (counts, ranges, `PolicyID`); confirm **pre-grant policy anchoring** — every policy referenced by an in-scope grant was anchored before the grant.
8. Verify revocation effectiveness: no exercise event references a grant at or after its `EffectiveFrom` of revocation; flag any as DAP-1 violations.
9. Verify override governance: every `POLICY_OVERRIDE` either references a prior anchored authorizing decision or carries `EmergencyOverride = true` with a confirming decision logged and anchored within 24 hours (§6.6).
10. In Mediated topology, run XREF reconciliation over designated classes: match by `CrossReferenceID` and `SharedEventKey` within declared tolerance; classify `MATCHED / DISCREPANCY / TIMEOUT` with severity; treat attested-absent counterparty records as standing evidence.
11. Verify anchor continuity: no unexplained gap exceeds 2× the level's anchoring interval without a corresponding `ANCHOR_GAP` record (§10.4).

No step requires trusting any party's narrative; each is a cryptographic or set-theoretic check over the pack.

### 13.2 Denial-Symmetry Analysis (Audit Query Class)

Because every `ACTION_DENIED` binds `DenialOrigin`, `DenialReasonCode`, `PolicyID`, `AgentID`, and the proposal's `ActionDescriptor`, an authorized auditor (OBSERVER role) can compute, over any window and any population of agents:

- denial and grant **rates** per (AgentID, ResourceClass, ActionClass, ImpactClass);
- consent-flow and proposal-resolution **latency distributions** per agent;
- `DenialReasonCode` **distributions** per agent, and their stability across `PolicyID` versions.

Comparing these distributions between a Mediator's first-party agent and third-party agents over **identical scope classes** is the record-level test for discriminatory mediation — and, symmetrically, a Mediator whose distributions are uniform across parties holds record-level evidence that its denials were policy-consistent. DAP-Full Mediators MUST expose an audit API supporting this query class to OBSERVER-role parties (§14.3).

**Boundary (normative restatement of §5.5(6)):** DAP defines the query class; the integrity of its inputs, and their completeness at anchor granularity, are verifiable. Whether an observed asymmetry constitutes unlawful discrimination, or a proportionate security measure, is determined by competent authorities. DAP makes the question answerable from records; it does not answer it.

---

## 14. Conformance Levels

DAP defines three levels: **DAP-Core**, **DAP-Standard**, **DAP-Full**, following the parent framework's pattern (VAP-Core/Standard/Full; SMP-Core/Standard/Full). Bronze/Silver/Gold-style names are not used, per the SMP v0.2 collision lesson with VCP's Silver/Gold/Platinum tiers.

> **Pre-conformance note (informative).** DAP-Core is the conformance floor, and it is deliberately not light: full event coverage, PrevHash, external anchoring, and pre-grant policy anchoring are what make a DAP claim a VAP claim rather than a producer-trusting one. The framework family has twice removed anchorless floor tiers (VCP v1.0 → v1.1; SMP v0.1 → v0.2 finding A-1, per CH-02), and DAP does not reintroduce one. Implementations that do not yet meet DAP-Core — e.g., proof-of-concept deployments without anchoring or full event coverage — are not DAP-conformant at any level and MUST NOT claim one; they MAY self-describe as **"DAP-aligned (pre-conformance)"** while building toward Core. Whether a formally named experimental designation is warranted, instead of this self-description convention, is tracked as OI-10; weakening DAP-Core itself is not on the table.

### 14.1 DAP-Core

| Requirement | Description | Level |
|-------------|-------------|-------|
| Event Logging | All fourteen event types recorded as applicable; ERASURE on first use of crypto-shredding | MUST |
| Session-Start Logging | `AGENT_SESSION_START` before any delegated access (§5.4) | MUST |
| Pre-Grant Policy Anchoring | Per §5.3 | MUST |
| Integrity Layer | §9.1 in full (EventHash, chain, signatures, dual timestamps, Merkle batching, policy identification) | MUST |
| Anchoring | Governance events with receipts ≤ 1 h; daily operational roots; direct or hierarchical (§10); lightweight Tier-2 targets acceptable | MUST |
| Anchor Continuity Plan | Per §10.4 | MUST |
| Invariants | DAP-1…6 satisfied; DAP-1…3 demonstrable on demand | MUST |
| Unilateral XREF Readiness | Designated-class events carry XREF fields even without a logging counterparty (§7.8) | MUST |
| Schema Conformance | Conformance to the DAP JSON Schema (§18) | MUST |
| Retention | Minimum 6 months | MUST |

### 14.2 DAP-Standard

Includes DAP-Core, plus:

| Requirement | Description | Level |
|-------------|-------------|-------|
| Invariant Demonstration | All six invariants demonstrable over any audited window, incl. full-manifest set checks (DAP-4) | MUST |
| Manifests | Read / shared / agent-generated roots recorded; full commitment lists exportable | MUST |
| Delegation Evidence Pack | Structured export per scope, per §11 | MUST |
| XREF Dual Logging | Designated classes dual-logged when the counterparty operates DAP (§7.8) | MUST |
| Privacy Commitments | §7.4/§12 commitment schemes; raw content never stored | MUST |
| Disclosure Canonicalization | Binding-defined canonical serialization of disclosure renderings (basis of `DisclosureCommitment`) | MUST |
| Retention | Minimum 2 years | MUST |

### 14.3 DAP-Full

Includes DAP-Standard, plus:

| Requirement | Description | Level |
|-------------|-------------|-------|
| Real-time Anchoring | Hourly operational batch roots; Aggregation Log heads externally anchored ≤ 1 h | MUST |
| HSM Key Management | Logging-party signing keys in FIPS 140-2/140-3 validated HSM; endpoint keys rooted in hardware-backed keystores where the platform provides them | MUST |
| SCITT Transparency Log | Tier-1 operated as (or registered to) a SCITT service; COSE Receipts retained; VAP-native verification preserved | MUST |
| Witnessed Heads | Aggregation Log heads witnessed / multi-target anchored (§10.2 item 5) | SHOULD |
| Verified Identity Binding | `PrincipalRef` (for durable grants) and `AuthorizerID` (overrides) bound to verifiable identity credentials | MUST |
| Audit API | Programmatic verifier access, incl. the §13.2 denial-symmetry query class for OBSERVER-role parties | MUST |
| Crypto-Shredding | Per-item DEKs; ERASURE with `KeyDestructionProof` | MUST |
| Revocation Drill | Tested `CAPABILITY_REVOKE` propagation (incl. one Emergency-Override exercise) with evidence preservation | MUST |
| Retention | Minimum 5 years; binding profiles MAY extend (§14.5) | MUST |
| Third-Party Audit | Annual independent audit | MUST |

### 14.4 Conformance Declaration

Organizations claiming DAP conformance MUST specify the level and topology, publish a conformance statement including the §9.2 mechanism/latency matrix, the §10.3 completeness-window disclosure, and (hierarchical deployments) the Aggregation Log identity and witnessing posture; make Delegation Evidence Packs available on legitimate request; flag any Emergency Overrides and receipt-loss windows in the reporting period; and (DAP-Full) undergo periodic third-party audit. Because this is a working draft (Maturity notice), conformance claims SHOULD be marked "against VAP-AGENT/DAP v0.1 working draft."

### 14.5 Binding Mapping to Domain-Profile Tiers

A binding annex MUST state which DAP level each profile tier requires. RECOMMENDED defaults (a binding MAY strengthen, MUST NOT weaken below DAP-Core):

| Binding profile tier | Minimum DAP level | Notes |
|----------------------|-------------------|-------|
| VCP Silver | DAP-Core | A trading agent's tool/venue access under delegated mandate |
| VCP Gold | DAP-Standard | — |
| VCP Platinum | DAP-Full | Retention follows the profile's regulatory minimum (typically 7 years under VCP), overriding §14.3's 5-year floor |
| CAP / CPP (released tiers) | per binding annex | RECOMMENDED: lowest tier → DAP-Core; highest → DAP-Standard or DAP-Full |
| MAP (v0.1.2 Working Draft) | DAP-Standard minimum | Clinical delegated actions are presumptively `HARD_TO_REVERSE` or above |
| Platform Interoperability Binding (Annex B) | DAP-Standard minimum for Mediators; DAP-Core minimum for agent operators | The symmetry audit (§13.2) presupposes Mediator-side DAP-Full for the audit API |

Mapping to VAP framework levels: DAP-Core presumes at least VAP-Core, DAP-Standard at least VAP-Standard, DAP-Full at least VAP-Full conformance of the surrounding implementation.

---

## 15. Regulatory Mapping

> **Legal obligation vs. best practice.** The following maps DAP features to regulatory *objectives*. No provision below mandates hash chains, cryptographic signing, receipts, or tamper-evidence; those are industry best practices DAP offers as a way to *evidence* compliance and to *substantiate* justifications. Statements of legal obligation are limited to what the cited text actually requires.

### 15.1 Legal Non-Guarantee Statement (VAP v1.2 §1.6, with a DAP supplement)

> VAP and its domain profiles define mechanisms for producing **cryptographically verifiable evidence** of AI system decisions. Conformance to VAP or any profile: (a) does **not** constitute compliance with the EU AI Act, GDPR, MiFID II/III, CAT Rule 613, NIS2, FDA SaMD guidance, or any other law or regulation; (b) does **not** constitute a legal determination that any technical mechanism (including crypto-shredding) satisfies a specific legal obligation; (c) does **not** warrant the correctness, fairness, or safety of the underlying AI decisions — only the integrity, completeness (at anchor granularity), and attributability of their records. VAP generates evidence; competent authorities and courts evaluate it.

**DAP supplement.** The paragraph below applies the statement above to the instruments DAP maps in §15.2; it does not replace it.

Conformance to DAP does not constitute compliance with the DMA, the EU AI Act, the GDPR, the Japanese Act on Promotion of Competition for Specified Smartphone Software, or any other law or regulation; does not constitute a legal determination that any technical mechanism satisfies a specific legal obligation; and does not warrant the correctness, fairness, safety, proportionality, or lawfulness of the underlying decisions — only the integrity, completeness (at anchor granularity), and attributability of their records. DAP generates evidence; competent authorities and courts evaluate it.

### 15.2 Mapping Table

| Instrument | Provision / objective | DAP feature that evidences it |
|------------|----------------------|-------------------------------|
| **EU DMA (Reg. (EU) 2022/1925)** | Art. 6(7): free, effective interoperability with OS/hardware/software features for third parties; gatekeeper integrity/security measures must be **strictly necessary and proportionate** and **duly justified** | `ACTION_DENIED` with `DenialOrigin`/`DenialReasonCode`/`PolicyID` + pre-grant policy anchoring: each denial is bound to a pre-existing, anchored, citable policy — a justification *format*. Denial-symmetry analysis (§13.2): record-level test for whether mediation is non-discriminatory across first- and third-party agents |
| **EU DMA** | Art. 8(1): the gatekeeper shall ensure **and demonstrate** compliance | Delegation Evidence Packs + OBSERVER-role audit API as a demonstration substrate; XREF supplies authority records that are not solely gatekeeper-produced |
| **EU AI Act (Reg. (EU) 2024/1689)** | Art. 12: automatic event recording over the lifetime of high-risk systems; Art. 26(6): deployer log retention | DAP event model and retention floors as a logging *method*, where (and only where) a given agent system is in scope of those articles — whether a general-purpose assistant is "high-risk" is a classification question this specification does not answer; for the dates from which those provisions apply, see VAP v1.2 §12.2 (Regulation (EU) 2026/1744) |
| **GDPR (Reg. (EU) 2016/679)** | Art. 5(2) accountability; Art. 30 records of processing; Art. 17 erasure; Art. 35 DPIA | Commitment-only logging + ERASURE binding (§7.10) + DPIA recommendation (§12); `DATA_SHARED_EXTERNAL.RecipientID` as a record of recipients |
| **Japan: Act on Promotion of Competition for Specified Smartphone Software (Act No. 58 of 2024; in force from December 2025)** | Obligations on designated providers concerning specified smartphone software, including measures related to interoperability and fair access and restrictions on conduct that may impede competition, with express room for justifications based on **cybersecurity, privacy protection, and youth protection**, under JFTC guidance | The same denial-accountability and symmetry-audit machinery: a designated provider can *substantiate* a security/privacy justification with anchored, policy-bound denial records instead of assertions; an authority can test that justification's consistency across parties from the same records |
| Sectoral mandates inherited via profiles (MiFID-class via VCP; medical record-keeping via MAP) | Delegated agent activity inside regulated workflows | DAP events inherit the binding profile's retention and reporting obligations per §14.5 |

### 15.3 Note on Specification Proceedings (Informative)

Where a regulator specifies *how* an obligation is to be met (e.g., DMA specification decisions), the recurring failure mode is that the obligated party reports "no engineerable target" while the authority reports "no verifiable compliance." A machine-readable, `PolicyID`-bound conformance target plus a third-party-verifiable evidence format addresses both halves of that failure mode at once. DAP is offered as candidate input to such proceedings; it is not itself the product of any.

---

## 16. Ecosystem Integration

### 16.1 Authorization Protocols: Evidence Layer, Not Replacement

DAP deliberately does not define how authority is negotiated or enforced — OAuth 2.0 (RFC 6749), Rich Authorization Requests (RFC 9396), GNAP (RFC 9635), and UMA 2.0 do. DAP records the **provenance of the authorization lifecycle** those protocols implement:

| Protocol concept | DAP evidence event |
|------------------|--------------------|
| Authorization request / GNAP grant request | `PERMISSION_REQUEST` |
| Consent screen / interaction step | `USER_DISCLOSURE` + `CONSENT_DECISION` |
| Token / GNAP grant issuance | `CAPABILITY_GRANT` (`AuthorizationRef` carries the protocol-level identifier) |
| Token revocation (RFC 7009) / grant termination | `CAPABILITY_REVOKE` |
| RFC 9396 `authorization_details` | `ScopeDescriptor` (§7.2) is intentionally mappable to/from it |
| Token exchange / on-behalf-of flows | `DELEGATION` |

An implementation already running OAuth/GNAP adds DAP as a sidecar at the authorization-server and resource boundaries; nothing in the protocol changes.

### 16.2 Agent Tool Protocols

Tool-invocation boundaries are natural DAP logging points. In MCP-style deployments (informative): `resources/read` ↔ `CONTEXT_READ`; `tools/call` ↔ `ACTION_PROPOSED`/`ACTION_EXECUTED`; a refused call ↔ `ACTION_DENIED`; handing a task or context to another agent or external model ↔ `DELEGATION` + `DATA_SHARED_EXTERNAL`. Agent-to-agent protocols map task hand-offs to `DELEGATION` with attenuated `ChildScope`.

### 16.3 Transparency Substrate

The Tier-1 Aggregation Log (§10.2) is intentionally SCITT-shaped: signed statements, registration, COSE Receipts (RFC 9942), append-only logs with RFC 9162-class consistency proofs. Per CH-09, receipts are additive: the pack-carried VAP-native verification path remains sufficient on its own.

### 16.4 Identity and Attestation

DAP-Full identity binding (§14.3) composes with W3C Verifiable Credentials for `PrincipalRef`/`AuthorizerID`, and with platform device attestation as the trust root for endpoint signing keys. DAP specifies the binding requirement, not the credential format.

### 16.5 VAP Family Composition

C2PA/CPP answer "is this content authentic"; CAP-SRP answers "was this generation refused"; VAP-SLEEP answers "how did the model change"; **DAP answers "under what authority did the agent act, and what did it do with it."** A single incident review composes all four along `TraceID` and `ModelVersionHash`.

---

## 17. Relationship to Prior Art

DAP does **not** claim to be the first audit log or the first delegation mechanism. Each ingredient exists; the contribution is integrating them for the *delegated AI agent* case, which the prior art listed below does not address end-to-end.

| Prior art | What it covers | What it does not cover |
|-----------|----------------|------------------------|
| OAuth 2.0 / RFC 9396 / GNAP / UMA | Authorization **mechanics**: negotiation, tokens, scopes | Tamper-evident, externally anchored, third-party-verifiable provenance of the grant lifecycle and its exercise; completeness invariants; cross-party reconciliation |
| Mobile-OS permission frameworks and privacy dashboards (app privacy reports, permission logs) | Local visibility of app access | Producer-trusting by construction; no external anchoring, no completeness guarantee, no cross-party record, no agent/sub-delegation semantics |
| Enterprise audit logging (CloudTrail-class, syslog pipelines) | Operational event capture at scale | Operator-mutable; producer-trusting; no scope/consent/disclosure semantics |
| Certificate Transparency (RFC 6962/9162) / SCITT | Append-only transparency substrate, receipts, consistency proofs | Content-agnostic: no delegation, consent, scope, or denial semantics (DAP uses it as Tier-1, §10.2/§16.3) |
| C2PA | Content provenance | Authority provenance |
| in-toto / SLSA | Supply-chain step attestation | Runtime delegated access by deployed agents |
| "Trusted system agent"-class platform mediation architectures (2025–2026) | Technical mediation of third-party agent access with platform-side safety controls | Third-party verifiability of the mediation itself: the mediator's logs are producer-trusting, denials are not bound to anchored policies, and no symmetric evidence exists for either the mediator's fairness or the agent's restraint — the gap §1.1 describes and DAP fills |

**Scope of the contribution:** DAP combines delegation-scope semantics, disclosure-bound consent, transfer closure, denial accountability, delegation attenuation and hierarchical external anchoring in one set of checkable properties for delegated AI-agent access. Related work that records agent actions and refusals includes `draft-mih-scitt-agent-action-capsule` and `draft-sabey-refusal-transparency` (individual Internet-Drafts). DAP makes no claim to be first.

---

## 18. JSON Schema (Informative)

A normative JSON Schema will accompany a future revision. The informative envelope (aligned with §7.0):

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "VAP-AGENT (DAP) Event",
  "type": "object",
  "required": [
    "EventID", "ChainID", "PrevHash", "Timestamp", "TimestampISO",
    "EventType", "PolicyID", "ConformanceTier", "VerificationDepth",
    "HashAlgo", "SignAlgo", "EventHash", "Signature"
  ],
  "properties": {
    "EventID":   { "type": "string", "description": "UUIDv7 (RFC 9562)" },
    "ChainID":   { "type": "string", "description": "UUIDv7; one chain per (logging party, delegation domain)" },
    "PrevHash":  { "type": "string", "pattern": "^[0-9a-f]{64}$",
                   "description": "EventHash of predecessor; 64 zeros at genesis" },
    "Timestamp": { "type": "string", "pattern": "^(0|[1-9][0-9]*)$", "description": "int64 nanoseconds since Unix epoch (UTC), as a decimal string (VAP v1.2 §7.2)" },
    "TimestampISO": { "type": "string", "format": "date-time" },
    "ClockSyncStatus": { "type": "string",
      "enum": ["PTP_LOCKED", "NTP_SYNCED", "BEST_EFFORT", "UNRELIABLE"] },
    "EventType": { "type": "string", "enum": [
      "CAPABILITY_GRANT", "CAPABILITY_REVOKE",
      "AGENT_SESSION_START", "AGENT_SESSION_END",
      "PERMISSION_REQUEST", "USER_DISCLOSURE", "CONSENT_DECISION",
      "CONTEXT_READ", "ACTION_PROPOSED", "ACTION_EXECUTED", "ACTION_DENIED",
      "DATA_SHARED_EXTERNAL", "DELEGATION", "POLICY_OVERRIDE",
      "ERASURE"
    ], "description": "The enum lists the fourteen DAP-native event types plus the inherited VAP ERASURE event (VAP v1.2 CH-05) — fifteen enum values in total; ERASURE is not a DAP-specific type" },
    "SessionID": { "type": ["string", "null"], "description": "UUIDv7; REQUIRED on session-scoped events" },
    "TraceID":   { "type": "string", "description": "UUIDv7; groups one task across consent, reads, actions, transfers (TRC-002)" },
    "PolicyID":  { "type": "string", "description": "<reverse_domain>:<local_id>; pre-grant anchored per 5.3" },
    "ConformanceTier": { "type": "string",
      "enum": ["DAP_CORE", "DAP_STANDARD", "DAP_FULL"],
      "description": "Bound deployments may carry the binding profile's tier instead, per the binding annex" },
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
      "description": "Registry per 9.3; RSA_2048 deprecated, not schema-valid for new events; PQC hybrid-only" },
    "EventHash": { "type": "string", "pattern": "^[0-9a-f]{64}$" },
    "Signature": { "type": "string", "description": "base64; computed per 7.0" },
    "PQCSignAlgo":  { "type": ["string", "null"], "enum": ["DILITHIUM2", "FALCON512", null] },
    "PQCSignature": { "type": ["string", "null"] }
  }
}
```

---

## 19. Transparency Disclosure

In keeping with VSO editorial practice, this section states the limits of DAP plainly:

- **Early stage.** DAP is a v0.1 working draft. It is self-published by the VSO, has no reference implementation, no conformance test suite, and no deployment as of 2026-11-28. VAP has no external implementation and no Evidence Pack accepted in any proceeding.
- **Not endorsed.** No platform operator, AI provider, standards body, or regulator has adopted or endorsed DAP.
- **Parent framework status.** VAP v1.2.0 Draft 3 is a published Draft Specification (2026-09-28). No membership or decision record of a VAP Technical Committee has been published, and the change path of VAP v1.2 §10.3 is not yet operational. DAP targets VAP v1.2.0 Draft 3 as published.
- **Not legally required.** No regulation mandates this specification. The DMA, the EU AI Act, and the Japanese smartphone-software competition act mandate objectives (interoperability, justification, logging) without specifying cryptographic implementations; DAP is a best-practice means of evidencing those objectives, not a legal obligation (§15).
- **The motivating dispute is contested and ongoing.** The June 2026 gatekeeper/Commission disagreement (§1.1) is an open regulatory matter. DAP takes **no position** on which party's substantive claims are correct; it defines the evidence format under which such claims could be tested on records rather than narratives.
- **Builds on others' work.** DAP composes existing primitives (OAuth/GNAP/UMA semantics, SCITT/CT transparency, COSE receipts, and the VAP family's integrity machinery) and is not a from-scratch invention (§17).
- **Known assurance residues.** Logging-point bypass is detectable (XREF), not prevented (§5.5 item 3); constraint coverage may be attested rather than machine-decided (§5.5 item 7); disclosure comprehension and denial justification are out of scope (§5.5 items 5–6); endpoint receipt loss degrades the affected window to aggregator-trusting and must be disclosed (§10.2 item 3).
- **Known issues against VAP v1.2.0 Draft 3 (added in Draft 3).** (1) VAP v1.2 composes a capability with exactly one domain profile (§4.6.3 rule 1) and defines no platform binding; Annex B cannot support a conformance claim until the framework defines a route for deployments without a domain profile. (2) The envelope does not carry four members of the VAP v1.2 §7.1 common structure (§7.0). (3) VAP v1.2 does not fix one input for the event hash across its two mechanisms (§4.1.3), does not define which bytes an AnchorRecord signature covers (INT-008, §7.5), and requires numeric values to be strings (§7.2); the computation adopted in §7.0, the binding list in §10.3 and the numeric members other than `Timestamp` are provisional until those questions are decided. (4) VAP v1.2 leaves the Evidence Pack format to profiles (§9.3). (5) VAP v1.2 §4.6.1 and §4.6.3 rule 4 read differently on capability-defined conformance levels; DAP follows rule 4. (6) Whether the member added to ERASURE in §7.10 is consistent with §4.6.3 rule 2 is undecided. (7) This document adopts its envelope, commitment schemes and manifest canonical form from SMP v0.2.0 Draft 2 (§7.0, §7.1 and §8.1 of that document) by reference; it cannot be read alone.

- **Provisional details.** Event names, fields, enums, invariant formulations, cadences, and conformance thresholds are subject to change; see Annex A open issues.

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
| RFC 9162 | Certificate Transparency v2 (consistency proofs) |
| VSO-VAP-SPEC-001 v1.2.0 Draft 3 (published 2026-09-28) | VAP Framework Specification (parent framework) |
| VSO-VAP-CHANGE-001 | Normative annex of VAP v1.2 (§1.7) — the CH-xx labels used in this document |
| VSO-VCP-SPEC v1.2 (Released) | Finance profile — algorithm registry, XREF mechanics, ERASURE field set, ClockSyncStatus enum |
| VSO-VAP-SMP-SPEC-001 v0.2.0 (Draft 2, 2026-11-29) | VAP-SLEEP / Self-Modification Provenance — the other registered cross-cutting capability; envelope, commitment schemes, and manifest canonical form adopted by reference |

### Informative

| Reference | Description |
|-----------|-------------|
| RFC 6749 | OAuth 2.0 Authorization Framework |
| RFC 7009 | OAuth 2.0 Token Revocation |
| RFC 9396 | OAuth 2.0 Rich Authorization Requests |
| RFC 9635 | Grant Negotiation and Authorization Protocol (GNAP) |
| Kantara UMA 2.0 | User-Managed Access |
| RFC 9943 (SCITT architecture) | Transparency substrate (Tier-1 shape) |
| RFC 9942 (COSE Receipts) | COSE Receipts (inclusion proofs) |
| IETF draft-kamimura-vap-framework-03; draft-kamimura-scitt-vcp-07 | VSO IETF positioning |
| IETF draft-mih-scitt-agent-action-capsule; draft-sabey-refusal-transparency | Related work on records of agent actions and refusals (§17); individual Internet-Drafts |
| Model Context Protocol (MCP) specification | Tool-invocation boundary mapping (§16.2) |
| W3C Verifiable Credentials Data Model | Identity binding option (§16.4) |
| FIPS 204 (ML-DSA); FIPS 206 (FN-DSA, draft) | Post-quantum signature standards |
| EDPB Guidelines 01/2025 on pseudonymisation | Status of hashes/pseudonyms as personal data (§12) |
| Regulation (EU) 2022/1925 (Digital Markets Act) | Arts. 6(7), 8(1) (§15.2) |
| Regulation (EU) 2024/1689 (EU AI Act) | Arts. 12, 26(6) (§15.2) |
| Regulation (EU) 2016/679 (GDPR) | Arts. 5(2), 17, 30, 35 (§15.2) |
| Act on Promotion of Competition for Specified Smartphone Software (Japan, Act No. 58 of 2024) | Interoperability obligations with security/privacy/youth-protection justification room (§15.2) |
| Reuters, "No tech rule exemption for Apple, EU regulators say amid spat over Siri AI delay," 2026-06-09 | Reporting on the motivating dispute (§1.1); cited as press record, not as a legal source |
| ISO/IEC 42001; ISO/IEC 23894; NIST AI RMF | AI management / risk frameworks (voluntary) |

---

## Annex A: Design Decisions and Open Issues

### A.1 Design Decision Log

| ID | Decision | Rationale |
|----|----------|-----------|
| D-1 | Formal designation **DAP (Delegated Access Provenance)**; common name **VAP-AGENT** | "AAP" rejected (collides with the planned Aviation AI Profile; muddies the VAP acronym space). "OAP / OS Agent Provenance" rejected (over-narrow: the surface includes SaaS, browser, vehicle HMI, clinical workstations, trading terminals, not only OSes). "Delegated Access" names the actual invariant subject — authority delegated by a principal, mediated, and exercised. X.500/ARM acronym collisions noted and dismissed as context-distant (Disambiguation note) |
| D-2 | **Shared Assurance Core capability, not a domain profile** | Delegated access occurs in every domain; defining it once and letting profiles/bindings bind it follows the VAP-SLEEP precedent and avoids N parallel redefinitions |
| D-3 | Single `CONSENT_DECISION` event carrying the outcome | SMP v0.2 lesson (A-3): separate grant/deny event types break the closed-terminal-set property of the resolution invariant |
| D-4 | No `ACTION_EXPIRED` event type; timeouts/cancellations are `ACTION_DENIED` with `DenialOrigin ∈ {TIMEOUT, PRINCIPAL}` | Keeps the DAP-3 terminal set closed at two types while preserving the audit distinction via the origin enum — which the symmetry analysis needs anyway |
| D-5 | **Hierarchical anchoring** defined as a normative construction rather than weakening CH-02 | Billions of endpoint chains cannot hold direct anchor relationships; an aggregation tier with receipts + anchored consistency proofs preserves third-party verifiability without trusting the aggregator. Direct anchoring remains valid for low-endpoint-count deployments |
| D-6 | **Unilateral XREF readiness** at all levels | Full dual logging requires counterparty cooperation a lone adopter cannot compel; emitting XREF fields unilaterally makes adoption incremental and makes the counterparty's absence itself legible |
| D-7 | **Pre-grant policy anchoring** instead of pre-consent anchoring | Interactive consent cannot wait for an anchor round-trip; anchoring the *policy* before authorities are taken under it relocates the backdating defense to a latency-insensitive object (CAP-SRP / SMP §5.3 lineage) |
| D-8 | PrevHash REQUIRED at all levels (INT-004a profile authority exercised) | Volume is contained by the `CONTEXT_READ` batch form; the chain buys real-time local gap detection on endpoints between anchor points |
| D-9 | Document ID `VSO-VAP-DAP-001` | Per maintainer instruction. Note: the sibling capability uses the pattern `VSO-VAP-SMP-SPEC-001`; harmonization to `VSO-VAP-DAP-SPEC-001` is an editorial option for v0.2 (OI-9) |
| D-10 | A separate `MEDIATION_DECISION` event type was considered and **not introduced**; mediation outcomes are represented through `ACTION_DENIED` (with `DenialOrigin = MEDIATOR_POLICY`), `ACTION_EXECUTED`, and the XREF-designated record classes (§7.8) | A distinct mediation event would split the DAP-3 terminal set and duplicate the proposal/terminal bijection; the mediation semantics survive losslessly in the origin enum, the reason code, and the dual-logged record — and remain queryable as a class via §13.2 (recorded per VSO-VAP-DAP-RD-001 R-03) |

### A.2 Open Issues

| ID | Issue | Status |
|----|-------|--------|
| OI-1 | **Decidable constraint language.** §7.2 leaves constraint-coverage comparison attested unless a binding defines a decidable language. Candidate: a profile of RFC 9396 `authorization_details` with closed comparison semantics | Open — target v0.2 |
| OI-2 | **Revocation enforcement latency bounds.** §6.5 RECOMMENDED defaults (60 s / 5 s) are placeholders pending implementation data | Open |
| OI-3 | **`CONTEXT_READ` batch cadence defaults** per ResourceClass (15 min `SCREEN_CONTENT` / 60 min others) are placeholders; trade-off matrix against detection latency to be published with §9.2 | Open |
| OI-4 | **ResourceClass registry governance**: whether the reserved framework values are managed by VSO centrally or delegated entirely to bindings | Open |
| OI-5 | **Aggregation Log independence at DAP-Full**: whether witnessing (SHOULD) becomes MUST, and minimum witness-set requirements when the Mediator operates the log | Open |
| OI-6 | **Registry codes** for the fourteen event types in code-based profiles (VCP Int8 space) | Open — assigned in binding annexes |
| OI-7 | **Session resolution as a numbered invariant.** ∑ `AGENT_SESSION_START` = ∑ `AGENT_SESSION_END` currently lives in §6.2 prose; candidate formalization as Invariant DAP-0 in v0.2 | Open |
| OI-8 | **Evidence Pack container** alignment with the VAP v1.3 common-container candidate (VSO-VAP-CHANGE-001 Annex C) | Tracking |
| OI-9 | Document-ID pattern harmonization (D-9) | Editorial |
| OI-10 | **Pre-conformance designation.** Whether to define a formally named designation (e.g., "DAP-Experimental") for proof-of-concept deployments, versus the §14 "DAP-aligned (pre-conformance)" self-description convention. DAP-Core requirements themselves are not subject to weakening (§14 pre-conformance note) | Open — decide with implementation feedback |
| OI-11 | **`ANCHOR_GAP` and RECOVERY-class events.** §10.4 requires them, but they are absent from the event table (§6.1) and the schema enumeration (§18). Decide whether DAP defines them or uses the invoking profile's events | Open — registered in Draft 3 |

---

## Annex B: Platform Interoperability Binding Sketch (Informative)

This annex sketches the first intended binding — the Mediated-topology case motivating §1.1. A normative binding would be a separate document (candidate ID: VSO-VAP-DAP-B1) defining the platform ResourceClass registry, consent thresholds, conformance mapping, and registry codes per §2.1.

**Party mapping.**

| DAP role | Platform instantiation |
|----------|------------------------|
| Principal | Device owner / account holder |
| Agent / Agent Operator | Third-party AI assistant and its vendor — or the platform's own first-party assistant (logged identically, which is the point) |
| Mediator | The OS platform (the "trusted system agent" layer) |
| Resources | OS-managed data and capabilities: messages, photos, calendar, screen content, app control, payment |
| OBSERVER | Competition / data-protection authority with read-only XREF and §13.2 audit-API access |

**Key binding choices.** Delegation domain = (device × principal account); topology = Mediated; designated XREF classes per §7.8; hierarchical anchoring with a platform-operated Aggregation Log, endpoint receipts retained on-device, heads witnessed per OI-5; Mediator at DAP-Standard minimum (DAP-Full for the audit API), agent operators at DAP-Core minimum, per §14.5.

**Symmetric value (the adoption argument).**

| Party | What DAP gives it |
|-------|-------------------|
| Platform / Mediator | Anchored, policy-bound denial records: the evidentiary form of "strictly necessary and proportionate, duly justified" — its denials become defensible on records rather than assertions |
| Third-party agent operators | Independent proof their agents stayed in scope; XREF records that make discriminatory mediation legible; an adoption path that does not require the platform to move first (unilateral readiness, D-6) |
| Principals | Disclosure-bound consent, transfer closure, revocation effectiveness — verifiable, not promised |
| Authorities | The §13.2 symmetry query over records neither side solely controls; specification-proceeding input that is engineerable (§15.3) |

**Adoption sequencing (informative).** The realistic path is regulator-referenced rather than platform-initiated: (1) agent operators adopt unilaterally (DAP-Core) to differentiate on verifiable restraint; (2) authorities reference the evidence format in guidance — the Japanese smartphone-software act's justification provisions are the nearest-term venue, given its express room for security/privacy/youth-protection justifications that currently lack an evidentiary form; (3) Mediator adoption follows when anchored denial records become the cheapest way to carry the justification burden. This sequencing is a projection, not a plan of record.

---

## Document History

| Version | Date | Changes | Author |
|---------|------|---------|--------|
| 0.1.0 (Draft 4) | 2026-11-29 | Per VSO-VAP-DAP-RD-003: the example `Timestamp` of §7.0 corrected so that it denotes the same instant as `TimestampISO`; the reference to SMP updated to v0.2.0 Draft 2; known issue (7) restated now that SMP is published alongside this document. No other text changed. | VSO |

| 0.1.0 (Draft 3) | 2026-11-28 | Alignment with VAP v1.2.0 Draft 3 as published, per VSO-VAP-DAP-RD-002, folded into the pre-release draft (no version bump): framework target, status and references updated; placement restated in the terms of VAP v1.2 §4.5.3 and §4.6; layer table replaced; envelope mapping stated; `Timestamp` written as a decimal string; INT-008 statements narrowed to post-anchor omission at anchor granularity; §15.1 restated as the verbatim VAP statement with a DAP supplement; capability language corrected; known issues listed in §19; OI-11 registered. Event model, invariants DAP-1…6, conformance levels and cadences unchanged. | VSO |

| 0.1.0 (Draft 2) | 2026-06-10 | Review disposition per VSO-VAP-DAP-RD-001, folded into the pre-release draft (no version bump per VSO practice): R-01 schema enum count clarified (14 native + inherited ERASURE); R-02 §14 pre-conformance note added, DAP-Core unchanged, OI-10 registered; R-03 design decision D-10 recorded (`MEDIATION_DECISION` considered and not introduced); R-04 Japan Act No. 58/2024 mapping wording neutralized. | VSO |
| 0.1.0 (Draft 1) | 2026-06-10 | Initial working draft. Cross-cutting capability definition; fourteen event types + inherited ERASURE; six Completeness Invariants (Authorization Closure, Request Resolution, Proposal Resolution & Consent Precedence, Transfer Closure, Disclosure-Bound Consent, Delegation Attenuation); pre-grant policy anchoring; hierarchical anchoring construction; unilateral XREF readiness; denial-symmetry audit query class; Delegation Evidence Pack; DAP-Core/Standard/Full; regulatory mapping (DMA 6(7)/8(1), EU AI Act 12/26(6), GDPR, JP Act No. 58/2024); ecosystem positioning over OAuth/RAR/GNAP/UMA/MCP/SCITT; platform binding sketch. | VSO |

---

**© 2026 VeritasChain Standards Organization.** Licensed under **Creative Commons Attribution 4.0 International (CC BY 4.0)**.

**Contact:** standards@veritaschain.org · https://veritaschain.org · https://github.com/veritaschain

---

> **VAP-AGENT (Delegated Access Provenance) extends the "Verify, Don't Trust" principle from what an AI decides to what an AI is allowed to do — and what it actually did with that allowance.**
>
> It does not promise that a delegated agent is safe, or that a mediator is fair. It ensures that authority, exercise, transfer, and denial are verifiable, so that neither safety nor fairness has to be taken on anyone's word.

**Verify, don't trust.**
