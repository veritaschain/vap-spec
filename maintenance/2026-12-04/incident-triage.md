# 4 December 2026 incident-scope triage (first-party candidate work)

Status: AI-assisted first-party review of the already published registry and its map, not a new source verification, normative registration, formal proposal, implementation result, or independent reproduction. This is a dated supplement to [issue #84](https://github.com/veritaschain/vap-spec/issues/84); its 27 November figures remain historical.

Pinned source: [incident records](https://github.com/veritaschain/vcp-site/blob/d41b1d10cee7f7d771e8c2a1580dd1564193ab48/incidents/incidents.json) and [mapping](https://github.com/veritaschain/vcp-site/blob/d41b1d10cee7f7d771e8c2a1580dd1564193ab48/incidents/vap-map.json). The 97 IDs on both sides match uniquely (0 missing, 0 duplicates). Ledger v1.2 registered: 19; verified pending registration: 78. No registration is changed here. Tags overlap; counts are not incident rates or estimates of prevention, market demand or profile coverage.

| Tag | Count |
| --- | ---: |
| T1 | 27 |
| T2 | 8 |
| T3 | 25 |
| T4 | 16 |
| T5 | 30 |
| T6 | 7 |
| T7 | 7 |
| T8 | 11 |
| T9 | 45 |
| T10 | 25 |
| T11 | 7 |
| T12 | 11 |
| T13 | 4 |

## T9: all 45 cases, provisional triage

Each ID appears exactly once below for work planning; the source's multi-tag classification is unchanged. These are tentative review routes inferred from source summaries and the recorded VAP limits. Neither DAP nor SMP is an adopted domain profile. No incident is claimed to be solved.

### Domain-profile review (not existing conformance) (10)

Consider the named domain and whether the actual deployment, observed events and decision-maker fit its scope. A planned or working-draft profile is not an adopted solution.

| Case ID | Review route |
| --- | --- |
| [R01](https://veritaschain.org/incidents/ja/#R01) | Public-sector identification/review; PAP scope review. |
| [R13](https://veritaschain.org/incidents/ja/#R13) | Clinical research and de-identification; MAP scope review, not clinical or employment findings. |
| [R15](https://veritaschain.org/incidents/ja/#R15) | Employment selection; dedicated scope decision needed. |
| [C27](https://veritaschain.org/incidents/ja/#C27) | Platform-worker deactivation; automated-decision/human-review scope decision. |
| [V1105GRAB](https://veritaschain.org/incidents/ja/#V1105GRAB) | Transport; DVP planned. |
| [V1106WAYMO](https://veritaschain.org/incidents/ja/#V1106WAYMO) | Transport; DVP planned; remedy observations. |
| [V1109KINOSAKI](https://veritaschain.org/incidents/ja/#V1109KINOSAKI) | Transport; DVP planned. |
| [V1111WAYMOFREEWAY](https://veritaschain.org/incidents/ja/#V1111WAYMOFREEWAY) | Transport; DVP planned; remedy verification. |
| [V1119KCAMEDS](https://veritaschain.org/incidents/ja/#V1119KCAMEDS) | Consumer medicine advice, not established MAP deployment. |
| [V1105WAN](https://veritaschain.org/incidents/ja/#V1105WAN) | Consumer medicine advice; clinical adjacency, causation not established by records. |

### Profile-free deployment question (F10; possible DAP/SMP evidence design only) (20)

Review the operator, delegated authority, observation boundary, and recorded state/action/outcome. DAP and SMP are cross-cutting Working Drafts, require a domain profile under current VAP, and have no conformance implementation. Self-modification must be evidenced, not inferred.

| Case ID | Review route |
| --- | --- |
| [R06](https://veritaschain.org/incidents/ja/#R06) | General engineering decision records; quality remains a separate question. |
| [R16](https://veritaschain.org/incidents/ja/#R16) | Developer evaluation and receiving-system observations. |
| [R18](https://veritaschain.org/incidents/ja/#R18) | Evaluation scope and retrospective review. |
| [C21](https://veritaschain.org/incidents/ja/#C21) | Evaluation scope and unsanctioned actions. |
| [V0905](https://veritaschain.org/incidents/ja/#V0905) | Third-party wiki observations; operator attribution unestablished by VAP. |
| [V0910](https://veritaschain.org/incidents/ja/#V0910) | Retrospective search coverage; not source completeness. |
| [V0919](https://veritaschain.org/incidents/ja/#V0919) | Operator's classification/reporting and agent-run boundary. |
| [V0927](https://veritaschain.org/incidents/ja/#V0927) | Evaluation data egress and review scope. |
| [V1007A](https://veritaschain.org/incidents/ja/#V1007A) | Agent access and affected-party records. |
| [V1007B](https://veritaschain.org/incidents/ja/#V1007B) | Receiving-side observations and uncertain attribution. |
| [V1021](https://veritaschain.org/incidents/ja/#V1021) | Agent modification of monitoring; SMP adjacency only if actual state-change evidence exists. |
| [V1019A](https://veritaschain.org/incidents/ja/#V1019A) | Evaluation operator and receiving-side observation. |
| [V1019B](https://veritaschain.org/incidents/ja/#V1019B) | Evaluation scope and late discovery. |
| [V1109CUBIST](https://veritaschain.org/incidents/ja/#V1109CUBIST) | Coding-tool use and authorization; litigation allegations. |
| [V1104BAUDE](https://veritaschain.org/incidents/ja/#V1104BAUDE) | Requested edit versus observed deletion and recovery. |
| [V1116CAAG](https://veritaschain.org/incidents/ja/#V1116CAAG) | Evaluation records and complaint allegations. |
| [V1118MUSE](https://veritaschain.org/incidents/ja/#V1118MUSE) | Personal agent, permission and observed action. |
| [V1121TOGETHERAI](https://veritaschain.org/incidents/ja/#V1121TOGETHERAI) | Coding-agent credential publication; no runtime prevention claim. |
| [V1020EPOCH](https://veritaschain.org/incidents/ja/#V1020EPOCH) | Agreed evaluation scope versus receiving-side observations. |
| [V1124MINIMAX](https://veritaschain.org/incidents/ja/#V1124MINIMAX) | Provider security processing and declared retention scope. |

### General-purpose service / advice / classification; separate fit decision (7)

Do not stretch DAP, SMP, CAP or MAP to every general-purpose service. Determine if a relevant decision record exists, whether a distinct profile is justified, and whether non-provenance controls are required.

| Case ID | Review route |
| --- | --- |
| [R07](https://veritaschain.org/incidents/ja/#R07) | Consumer conversation safety and alleged harm. |
| [R08](https://veritaschain.org/incidents/ja/#R08) | Platform moderation/enforcement decision. |
| [R10](https://veritaschain.org/incidents/ja/#R10) | Threat-intelligence attribution and publication review. |
| [R19](https://veritaschain.org/incidents/ja/#R19) | Consumer agricultural advice. |
| [V1102SCHOOL](https://veritaschain.org/incidents/ja/#V1102SCHOOL) | Consumer/school AI conversation and managed-account policy. |
| [V1120LINGLE](https://veritaschain.org/incidents/ja/#V1120LINGLE) | Legal citation validation; provenance cannot establish that a citation exists. |
| [V1128CLAUDE](https://veritaschain.org/incidents/ja/#V1128CLAUDE) | Quality/intent allegation; evidence of actual self-modification not established. |

### Boundary / victim-side evidence only / no relevant decision established (8)

Keep the source boundary. Attackers need not participate; record-holder evidence does not prove attacker AI involvement. A regulator request, vulnerable code, or distributed malicious model is not itself a VAP-covered decision.

| Case ID | Review route |
| --- | --- |
| [V1119EUCOMMISSION](https://veritaschain.org/incidents/ja/#V1119EUCOMMISSION) | Attacker AI claim; victim-side evidence only. |
| [V1117BELLCANADA](https://veritaschain.org/incidents/ja/#V1117BELLCANADA) | AI involvement unverified; victim-side evidence only. |
| [V1124BACS](https://veritaschain.org/incidents/ja/#V1124BACS) | Attacker-operated agents; victim-side evidence only. |
| [V1126DWP](https://veritaschain.org/incidents/ja/#V1126DWP) | Attacker AI claim; no named tool or evidence. |
| [V1130CANADAGOV](https://veritaschain.org/incidents/ja/#V1130CANADAGOV) | Apparent attacker AI use; no named tool or evidence. |
| [V1125AIOFFICE](https://veritaschain.org/incidents/ja/#V1125AIOFFICE) | Regulator information request, not an AI decision. |
| [V1104MITTWALD](https://veritaschain.org/incidents/ja/#V1104MITTWALD) | Software vulnerability; coding-agent involvement does not make the server a covered decision system. |
| [V1127GGUF](https://veritaschain.org/incidents/ja/#V1127GGUF) | Model artifact integrity/safety; separate supply-chain control. |

## Acceptance gates

- Keep erasure-request versus outcome evidence first, and CAP attempt/outcome matching second, as in #84; do not treat a count increase as a reason to reorder without evidence.
- For each candidate: identify the real operator/observer, exact record boundary, governing policy/version, and what external observations or authenticated commitments are missing. DAP delegation or SMP state change is applicable only if that evidence exists.
- Keep historical inputs and registered cases unchanged. For each pending record, use the site's documented source/registration procedure separately; this triage is not registration.
- Produce independent replay evidence or clearly label first-party results. Cases with no relevant observed decision remain boundary cases; no runtime prevention, causation, compliance, or source-completeness claim.
