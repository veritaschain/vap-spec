# VAP Change Control — Interim Procedure (proposed)

**Document:** VAP-PROC-001 (interim). The identifier is proposed with this text and takes effect only with it.
**Status:** Proposed. **Not in effect.** It takes effect only if a decision record, VAP-DR-2026-001, records
acceptance after the review described in §12. Whether a review is open is recorded in the
[register](decisions/REGISTER.md), not in this file: the text stays byte-identical while it is under review.
**Applies to:** the VAP Framework Specification and its normative annexes in this repository.
**Maintained by:** VeritasChain Standards Organization (VSO), operated by VeritasChain Co., Ltd.
**Prepared:** 21 December 2026 (JST). First-party; drafted with AI assistance (Claude, Anthropic) on the
maintainer's instruction. No independent review has been recorded.
**License:** CC BY 4.0 International.

Merging this file into `main` places a proposal in the repository. It does not put the procedure into effect,
open a review, adopt any technical proposal or amend the specification.

---

## 1. Why this exists

[VAP v1.2.0 Draft 3 §10.3](../spec/v1.2/VAP_Framework_Specification.md) says that a specification change needs
a change proposal, 30 days of public review, deliberation by a Technical Committee, approval by a two-thirds
majority, and release of the proposal as a normative annex.

No membership, appointment record or decision record of a VAP Technical Committee has been published. The
[v1.2 known issues](../spec/v1.2/README.md) record this, and the
[change-control preparation](PROPOSED-CHANGE-PROCESS.md) of 11 November 2026 lists the records that are missing
and states that it supplies no authority of its own. The vote that §10.3 requires cannot be held.

The result is that no VAP proposal can move from "draft" to "adopted". The
[preparation register](../proposals/CHANGE-002-CANDIDATES.md) lists fourteen proposal directories and a working
draft, all unadopted. The finance profile has had an interim procedure,
[VCP-PROC-001](https://github.com/veritaschain/vcp-spec/blob/main/CHANGE-CONTROL.md), in effect since
13 December 2026. VAP has none.

This document proposes an interim procedure that can be followed and checked now. It follows VCP-PROC-001
where the two specifications are alike and differs where VAP differs (§2, §5, §7.2, §7.6, §11).

## 2. What this procedure is not

This is the part of the proposal a reviewer should weigh first.

- **It is not the process of §10.3 and does not claim to satisfy it.** A change adopted under this procedure
  is described as "adopted under the interim procedure by a single editor". It is never described as approved
  by a Technical Committee, by a vote, or under §10.3.
- **It is put in place by the person it binds.** The Editor proposes this procedure, would decide whether to
  accept it, and would then decide under it. No other decision-maker exists. Every decision record says so.
- **It does not amend the specification by existing.** §10.3, §10.1, §1.7 and Appendix B keep their present
  wording until a change to them is itself proposed, reviewed and decided. The Editor intends that the first
  technical proposal under this procedure be that change, so that the specification describes the procedure
  actually in use.
- **It validates nothing after the fact.** Earlier versions, VSO-VAP-CHANGE-001, the entries in the ERRATA
  section and Appendix D stand as published, with the limits the known issues already record.
- **It lowers no minimum that §10.3 sets.** No change to the specification text other than a class E
  correction is decided after fewer than 30 days of public review (§7.2).

The alternative to an interim procedure is to leave §10.3 as the only route. Under that alternative every
proposal stays unadoptable until a committee exists. A reviewer who prefers that alternative, or who holds that
the Editor cannot establish this procedure alone, is asked to say so in the review. The objection is answered
in the decision record and stays linked from the register whatever the decision.

## 3. Scope

**In scope (normative artifacts):**

- the specification text under `spec/vX.Y/` (`VAP_Framework_Specification.md`), including its ERRATA section
  and appendices;
- change documents that the specification makes normative annexes (`VSO-VAP-CHANGE-NNN`);
- statements in the specification that register a profile or capability or change its status (§4.5.2, §4.6.2, §10.4);
- version labels and tags of the specification.

**Out of scope:** the specifications of individual profiles and capabilities (each follows its own
procedure; VCP follows VCP-PROC-001), the Capability Working Drafts under `capabilities/`, `proposals/`,
`experiments/`, `interop/`, research distributions, disclosures, the website, reference implementations,
translations, and the Internet-Drafts, which follow the IETF process. Changes to these follow normal
pull-request review. They cannot change a requirement of the framework specification.

A decision under VCP-PROC-001 does not open, close or decide a VAP proposal, and the reverse.

## 4. Roles

| Role | Who | Responsibility |
|---|---|---|
| **Editor** | Tokachi Kamimura (VeritasChain Co., Ltd.) | Assigns identifiers and change classes, opens and closes reviews, answers comments, records decisions, creates tags |
| **Contributor** | Anyone | Submits change proposals, errata reports and review comments |
| **Independent reviewer** | Anyone not affiliated with VeritasChain Co., Ltd. who chooses to be recorded | A review recorded with its affiliation. Optional; never required for a decision, always disclosed when present |

**Disclosure.** The Editor is affiliated with VeritasChain Co., Ltd. That company operates VSO, and it is the
only conformity assessment body listed in the VC-Certified CAB registry (specification §10.1, confirmed
2026-10-21). The published baseline reports zero external implementations of VAP or any VAP profile and zero
Evidence Packs accepted in any proceeding. Under this interim procedure a decision is the decision of a single
editor after public review. It is not a consensus determination by a standards body with independent members.

**Silence is not agreement.** A review that receives no comment is recorded as a review that received no
comment. It is not reported as endorsement, consensus or absence of objection on the merits. A decision record
that follows such a review says that the text was not reviewed by anyone outside VeritasChain Co., Ltd.

There is no alternate decision-maker, so the Editor cannot step aside where a conflict of interest exists.
The conflict is disclosed in every decision record. This is a known limitation, and §11 is the route out of it.

## 5. Change classes

The class decides the review period and the release gates. The Editor proposes a class when opening review,
and reviewers may challenge it.

| Class | Criteria |
|---|---|
| **E — Editorial** | Typography, links, references, wording that changes no requirement, dated status notes |
| **P — Erratum** | A correction after which every profile, implementation and record that conformed before still conforms, and nothing that failed before now passes. Includes resolving a contradiction that an existing precedence rule already decides, correcting an example or reference to match existing normative text, and withdrawing an unsupported claim |
| **M — Addition** | A backward-compatible addition: a new definition, a new OPTIONAL element, a new recommendation, an informative mechanism, or the registration of a profile or capability or a change of its status |
| **X — Breaking** | Anything after which a profile, implementation or record that conformed before may no longer conform: a new or stricter requirement on an existing construct, a change to what a profile must sign, hash or canonicalize, a change to the meaning of a verification result, or the removal of a mechanism |
| **S — Security** | A defect that lets a verifier accept tampered, omitted or misattributed records. Notice as soon as practicable (§7.3); the fix still meets the gates of its own class |

This table assigns no version number. How classes map to version numbers of the framework specification, and
which maturity labels a version carries, are not settled in the current text and are not settled here. The
Editor intends to bring them as a separate proposal under this procedure.

## 6. Identifiers and records

| Identifier | Meaning | Where it lives |
|---|---|---|
| `VAP-CP-YYYY-NNN` | Change proposal | GitHub issue, plus `proposals/` when longer text is needed |
| `VAP-DR-YYYY-NNN` | Decision record | `governance/decisions/VAP-DR-YYYY-NNN.md` |
| `E-YYYY-MM-DD` | Erratum | ERRATA section of the specification (existing convention) |
| `VSO-VAP-CHANGE-NNN` | Change document that becomes a normative annex | `spec/vX.Y/` (existing convention) |

[`governance/decisions/REGISTER.md`](decisions/REGISTER.md) lists every numbered proposal with its class and
status. Identifiers are never reused.

**The preparation register is not this register.** The row labels in
[`proposals/CHANGE-002-CANDIDATES.md`](../proposals/CHANGE-002-CANDIDATES.md) (P1 to P14, F7 to F14, R1 to R8,
D1, D2) are navigation labels. A row becomes a proposal only when it is submitted and given a `VAP-CP` number.

**`VSO-VAP-CHANGE-002` stays reserved.** CHANGE-001 Annex C uses that identifier for the work it deferred.
This procedure does not assign it. Assigning it, or releasing the reservation, needs a decision record that
accounts for the subjects Annex C deferred.

## 7. Lifecycle

```
Draft → Public review → Decision → Released
                          ├─ Accepted
                          ├─ Accepted with changes
                          ├─ Rejected
                          ├─ Deferred
                          └─ Withdrawn (by the proposer, at any stage)
```

### 7.1 Submission

Anyone can open a proposal as a GitHub issue. The Editor aims to assign a `VAP-CP` identifier and a proposed
class within 7 days. A proposal states the affected clauses, the exact text proposed, the class it claims and
why, and whether acceptance cases or test vectors exist.

### 7.2 Public review

The Editor opens review with a comment on the proposal issue that states the identifier and class, the exact
text under review pinned to a commit SHA with its SHA-256, the affected sections, and the review end in UTC.
The register is updated in the same change.

| Class | Minimum review period |
|---|---|
| E | none (recorded in the ERRATA section or in the next decision record) |
| P | 30 days |
| M | 30 days |
| X | 60 days |

Periods are counted in complete 24-hour days from the opening comment. Comments are made on the issue. A
contributor who cannot comment publicly may write to `standards@veritaschain.org`; such comments are
summarized publicly and attributed only with permission. A substantive change to the text under review
restarts the period.

### 7.3 Security class

Report suspected security defects as [`SECURITY.md`](../SECURITY.md) describes, not in a public issue. Once a
defect is confirmed, the Editor publishes a notice as soon as practicable, stating the affected versions, what
a verifier may wrongly accept, and interim guidance. A notice is not a change to the specification and needs no
review period. The fix follows the review period and gates of its class. A defect that is already public is
handled in public.

### 7.4 Decision

After review closes, the Editor writes a decision record using [`decisions/TEMPLATE.md`](decisions/TEMPLATE.md).
The record contains:

- the decision and the class finally given;
- the SHA-256 of every affected artifact, before and after;
- the review window, the number of comments received and from whom (inside or outside VeritasChain Co., Ltd.),
  with links;
- a response to every substantive comment;
- the disclosures of §4, including whether anyone outside VeritasChain Co., Ltd. reviewed the text;
- the implementation, acceptance-case and test-vector status at the time of the decision;
- the effect on each registered profile and capability (§7.5, §7.6).

**A change is adopted only when its decision record, with decision Accepted or Accepted with changes, is merged
into `governance/decisions/`.** Merging a proposal document, a working draft, a passing CI run or the absence
of objections is not adoption.

### 7.5 Release

A release is the publication of specification text that contains adopted changes, under a version label.

| Gate | P | M | X |
|---|---|---|---|
| Adopted decision record(s) | required | required | required |
| SHA-256 of the specification recorded in the release notes | required | required | required |
| Known issues and the ERRATA section updated | required | required | required |
| CI passes on the exact commit to be tagged | required | required | required |
| Acceptance cases or test vectors for every new or changed verification rule | — | required | required |
| At least two implementations reproduce them | — | required | required |
| Statement of effect on every registered profile and capability | — | required | required |
| Migration guidance; earlier records remain verifiable under their original rules; signed data never rewritten | — | — | required |

**Implementation independence.** Release notes state whether each implementation that reproduced the cases is
maintained inside or outside VeritasChain Co., Ltd., under the existing
[counting criteria](../disclosures/2026-10-24-counting-criteria.md). Implementations maintained inside the
company are labelled "first-party" and are not described as independent, however many there are. If all of
them are first-party, the release is labelled "first-party implementations only".

Tags are never moved or replaced. "Merged", "adopted" and "released" are reported as separate facts (§8).

### 7.6 Changes that reach what a profile signs or hashes

The framework specification does not define bytes; profiles do. A framework change that alters what any
profile must sign, hash or canonicalize is class X in VAP whatever its class in a profile.

Such a change is not opened for decision in VAP until:

1. at least one profile has fixed the bytes under its own change procedure; and
2. shared test vectors for those bytes are published and at least two implementations agree on them, with
   their independence stated as in §7.5.

Until then the text may be published and reviewed as a candidate, and stays unadopted. This order was recorded
as a recommendation in the candidate text for the AnchorRecord statement
([P13 §13 item 5](../proposals/anchor-statement-candidates/README.md)); this procedure would make it a rule.

## 8. Status vocabulary

| Term | Meaning |
|---|---|
| **Merged** | The text is on `main`. Says nothing about adoption |
| **Adopted** | An accepted decision record is merged (§7.4) |
| **Released** | A tag exists for specification text containing the adopted change |
| **Implemented (first-party)** | Implemented by VeritasChain Co., Ltd. or VSO |
| **Independently reproduced** | Reproduced by an evaluator outside VeritasChain Co., Ltd., recorded under the counting criteria |

## 9. Reconsideration

Anyone may request reconsideration within 30 days after a decision record is merged by opening an issue that
references it. The Editor answers with a new decision record within 30 days of the request. No body
independent of the Editor exists to hear appeals at present, and every decision record says so.

## 10. Changes to this procedure

Changes to this document are class M and follow this procedure, including a 30-day review.

## 11. End of the interim procedure

This procedure ends when a Technical Committee for VAP is constituted and has published:

- its membership and each member's affiliation, with at least three voting members, at least one of whom is not
  affiliated with VeritasChain Co., Ltd.;
- its decision rule (§10.3 specifies a two-thirds vote);
- its first decision record under that rule.

Decisions taken under this procedure remain valid after the transition, and their records state which
procedure applied.

**Review after twelve months.** If the procedure is still in effect twelve months after it took effect, the
Editor publishes a dated review within 30 days. The review states how many decisions were taken, how many
reviews received a comment from outside VeritasChain Co., Ltd., and whether the procedure continues, changes
or ends.

## 12. How this document would take effect

1. This text is published as proposal VAP-CP-2026-001. Publication starts no review.
2. The Editor opens a public review of at least 30 days with a comment on the proposal issue, as in §7.2.
3. After the review closes, the Editor writes VAP-DR-2026-001. The record states that the proposer, the
   decision-maker and the person bound by the procedure are the same person, lists every comment and its
   response, and records any objection to the Editor's authority to establish the procedure.
4. If the decision is Accepted or Accepted with changes, the procedure takes effect when that record is merged.
5. Nothing done before that moment is treated as done under this procedure.

## 13. GitHub practice (informative)

- Pull requests use `Refs #N`, not `Fixes`, `Closes` or `Resolves #N`, for issues that track multi-step work.
- Labels: `change-proposal`, `errata`, `public-review`, `decision-pending`, `security`.
- The repository is maintained under a single GitHub account, so a GitHub approval by a second person cannot be
  recorded. The decision record, not a GitHub approval, is the evidence of adoption.

---

## 日本語要約

- **位置づけ。** VAP の暫定変更手続の提案です。未発効です。main にマージしても発効しません。公開レビューが開いているかどうかは、この文書ではなく登録簿に書きます（レビュー中は本文を変えないため）。
- **なぜ要るか。** 仕様 §10.3 は Technical Committee の3分の2の賛成を求めていますが、委員会の構成員も決定記録も公表されておらず、投票ができません。このため VAP の提案は1件も採択に進めません。VCP には 2026-12-13 から暫定手続（VCP-PROC-001）があります。
- **これは §10.3 の手続ではありません。** この手続で採択した変更を、委員会の承認や §10.3 による承認とは書きません。手続を提案する人、受け入れを決める人、手続に縛られる人は同じ1人（Editor）で、決定記録に毎回そう書きます。
- **沈黙は賛成ではありません。** コメントが0件なら「コメント0件」と記録し、VeritasChain 株式会社の外の誰もレビューしていないと決定記録に書きます。
- **区分。** E（編集）、P（正誤）、M（追加）、X（破壊的）、S（セキュリティ）。レビュー期間は P と M が30日、X が60日。§10.3 の30日を下回りません。
- **プロファイルのバイトに及ぶ変更。** VAP では区分 X です。少なくとも1つのプロファイルがバイトを固定し、共有ベクタで2実装が一致するまで、VAP では決定にかけません。社内の実装は何本あっても「第一者」と表示し、「独立」とは書きません。
- **識別子。** 提案は `VAP-CP-YYYY-NNN`、決定記録は `VAP-DR-YYYY-NNN`。`VSO-VAP-CHANGE-002` は CHANGE-001 Annex C の予約のままで、この手続では割り当てません。
- **終わり方。** 外部の委員を1人以上含む3人以上の委員会ができ、構成・決定規則・最初の決定記録を公表した時点で終わります。12か月たっても続いていれば、Editor が見直しを公表します。
- **発効の手順。** VAP-CP-2026-001 として公開し、30日以上の公開レビューを開き、Editor が VAP-DR-2026-001 を書きます。受け入れの記録がマージされた時点で発効します。
