# VAP-DR-YYYY-NNN: <title>

> Proposed template. It is used only if [VAP-PROC-001](../CHANGE-CONTROL.md) takes effect.

| Field | Value |
|---|---|
| Decision record | VAP-DR-YYYY-NNN |
| Change proposal(s) | VAP-CP-YYYY-NNN — <issue link> |
| Procedure | VAP-PROC-001 (interim), commit `<sha>`. This is not a decision under specification §10.3 |
| Final class | E / P / M / X / S |
| Decision | Accepted / Accepted with changes / Rejected / Deferred |
| Decided by | Editor: <name> (<affiliation>), acting alone |
| Date (UTC) | YYYY-MM-DD |
| Target release | <version label> / unassigned / not applicable |

## 1. Text decided

- Proposal text reviewed: `<path>` at commit `<sha>`, SHA-256 `<hash>`
- Final adopted text (if different): `<path>` at commit `<sha>`, SHA-256 `<hash>`

| Artifact | SHA-256 before | SHA-256 after |
|---|---|---|
| `spec/vX.Y/...` | `<hash>` | `<hash or "unchanged">` |

## 2. Review

- Review opened: YYYY-MM-DD HH:MM UTC — <link to the opening comment>
- Review closed: YYYY-MM-DD HH:MM UTC
- Minimum period for this class: N days. Restarted: yes (<reason>) / no
- Comments received: N public, N private (summarized below with permission)
- Comments from outside VeritasChain Co., Ltd.: N

## 3. Comments and responses

| # | From (attributed only with permission) | Inside or outside VeritasChain Co., Ltd. | Comment (summary and link) | Response | Text changed? |
|---|---|---|---|---|---|
| 1 | | | | | |

Write "No comments were received. The text was not reviewed by anyone outside VeritasChain Co., Ltd." if there
were none. Do not describe the absence of comments as support, consensus or absence of objection.

## 4. Rationale

<Why this decision, and which alternatives were considered and set aside.>

## 5. Compatibility and evidence

- Profiles, implementations or records that conformed before and may not conform after: none / <describe>
- Change to what any profile must sign, hash or canonicalize: none / <describe; see procedure §7.6>
- Effect on each registered profile and capability: <statement> / not applicable
- Acceptance cases or test vectors: not required / <link> at commit `<sha>`
- Implementations reproducing them: <name, maintainer, inside or outside VeritasChain Co., Ltd.> / not applicable
- Earlier records and migration: <link> / not applicable

## 6. Disclosures

- The Editor is affiliated with VeritasChain Co., Ltd., which operates VSO and is the only CAB listed in the
  VC-Certified registry.
- The Editor proposed / did not propose this change.
- Independent reviewers recorded: none / <name or chosen identifier, affiliation>
- This decision was made by a single editor after public review under the interim procedure. It is not a
  decision of a Technical Committee, not a vote, and not a consensus determination by a standards body with
  independent members.
- External implementations of VAP at the time of the decision: <number, under the counting criteria>.
- No appeals body independent of the Editor exists at present. Reconsideration may be requested within 30 days
  (VAP-PROC-001 §9).
