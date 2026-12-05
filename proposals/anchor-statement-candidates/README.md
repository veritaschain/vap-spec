# Draft candidate text for one coordinated AnchorRecord statement (`bind`, linkage, signature set, leaf coverage, renewal reference)

**Status:** Discussion draft, not adopted. **Formal proposal number:** Unassigned.
**Draft revision:** 0.1. **Date:** 2026-12-05 JST. **Target release:** Undecided.
**Baseline:** VAP v1.2.0 Draft 3 at commit `f080a31f0bca97a10975f20850e458e7e5dba501`,
specification SHA-256 `a35d5e082fd4b2f9921a78b1a71df263018320375e09fa18cf81533a18a19998`.
**License:** CC BY 4.0 International. A Japanese summary follows the English text.

Repository integration of this discussion draft is not normative adoption. Its unadopted status,
unassigned identifier and undecided target release remain unchanged after merge.

This draft introduces no VAP v1.2 requirement, event type, field, wire-format change, algorithm or
conformance level. Uppercase requirement words in sections 3 to 8 express **proposed** requirements only.

**Origin and limits of this draft.** The text was prepared with AI assistance (Claude, Anthropic) on
5 December 2026. It is first-party work and has not been independently reviewed. No code was run and no
vectors were produced. VAP has no external implementation and no Evidence Pack accepted in any proceeding.

## 1 Purpose and scope

The [CHANGE-002 preparation register](../CHANGE-002-CANDIDATES.md) records, in the supplement of
5 December 2026 to its section 7, a proposed design order: settle P12 §2 (`bind` and the external
commitment), R1 (linkage between batches), R3 (what the leaf covers), R5 (the signature set) and R7
(the renewal reference) together, so that the bytes an AnchorRecord signs and commits change once.
This draft supplies candidate text for that one change.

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

> **Signed statement.** Every signature of an AnchorRecord MUST be computed over one byte string: a
> domain-separation prefix reserved for AnchorRecord signatures, followed by the canonical form (§7.3) of
> a statement that contains, at minimum:
>
> 1. `statement_type` and `statement_version`, identifying this layout;
> 2. `anchor_record_id`;
> 3. every member of `batch`: `merkle_root`, `event_count`, `first_event_id`, `last_event_id`, `policy_id`;
> 4. the identifiers of the hash algorithm of the Merkle tree, of the leaf rule (section 7) and of the
>    hash algorithm of the external commitment (section 5);
> 5. the linkage members of section 6: `stream_id`, `position`, `previous`;
> 6. the signature set declaration of section 4;
> 7. `timestamp_int`, which is the signer's claimed time;
> 8. the `type` and `identifier` of each intended anchor target.
>
> A signature value and an anchor proof or receipt MUST NOT be part of the signed statement. A member that
> is absent is not equivalent to a default value. A signature computed over the Merkle root alone does not
> satisfy INT-008.
>
> **Bound.** A value is *bound* by an AnchorRecord when it is part of the signed statement. A value that
> the record carries outside the signed statement is not bound, whatever the record's schema calls it.

## 4 The signature set

**Current text.** §7.1 and §7.5 carry one `signature` with `sign_algo` and an OPTIONAL `pqc_signature` with
`pqc_sign_algo`. §6.2.2: "Verifiers MUST treat the classical signature as authoritative for conformance
until profiles declare otherwise."

**Problem.** Nothing that a signature covers says which signatures were made. A second signature can be
removed without trace (R5). No profile defines the declaration that §6.2.2 refers to, so the classical
signature stays authoritative with no end condition.

**Candidate text.**

> **Declaration.** The signed statement MUST contain a signature set declaration: an ordered list with
> one entry for each signature made over this statement. Each entry states the signer's role, the
> signature algorithm identifier including its parameter set, and a digest of the public key. The list
> MUST NOT be empty.
>
> **One message.** Every signature in the set MUST be computed over the same byte string defined in
> section 3. No signature covers another signature.
>
> **Verification.** A verifier MUST take the set of signatures it requires from a policy that it trusts
> independently of the record, and MUST NOT take it from the record alone. For each entry in the
> declaration: a supplied signature that fails against an established key is `INVALID`; a declared
> signature that is not supplied, or whose key or algorithm the verifier cannot establish, is
> `INDETERMINATE`. A statement whose declaration lacks a signature that the applicable policy requires is
> `INVALID` under that policy. Attribution of the record is `VALID` only when every signature that the
> applicable policy requires is `VALID`.
>
> **Applicable policy.** Where a policy changes over time, the verifier selects the version by a time
> established independently of the signer, such as the time evidenced by an anchor proof. Where no such
> time is established, checks that depend on the selection are `INDETERMINATE`.

This text would replace the "authoritative" sentence of §6.2.2. It does not select a date or an algorithm.

## 5 The external commitment

**Candidate text.**

> **Commitment.** The value submitted to an anchor target MUST be the digest, under the commitment hash
> algorithm named in the signed statement, of a second domain-separation prefix followed by the canonical
> form of an object containing exactly the signed statement and every signature in its declared set, in
> declaration order. An anchor proof refers to one statement and one signature set, and never to a
> preimage that contains the proof.
>
> **More than one target.** The same commitment MAY be submitted to more than one anchor target. Each
> proof is kept with the record and is evaluated separately.
>
> **What a proof supports.** A verified anchor proof supports the statement that the commitment existed
> no later than the time that proof evidences. How far it supports that statement depends on the anchor
> target class and on the verifier's trust inputs for the target. It supports nothing about the truth of
> the signed statement.
>
> **Profile obligation.** A profile MUST publish the domain-separation prefixes, the members of its signed
> statement and their canonical form, the encoding of the signature set inside the commitment, and test
> vectors from which a third party can recompute the signed bytes and the commitment.

**Why the signatures are inside the commitment.** If only the Merkle root is committed, the count, range
and policy members, and the identity of the signer, rest on the signature alone. If the commitment covers
the statement and its signatures, those values are fixed by a hash at the time of the anchor. A party who
later becomes able to forge a signature cannot make a different statement match an existing anchor.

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
> `INDETERMINATE`. Two records with the same `stream_id` and `position` and different commitments are a
> demonstrated conflict: the stream is `INVALID`, and both records are retained as evidence.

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
> NOT select the leaf rule from a member of the event itself.

**Why.** If the leaf covers only the event's hash, the event's signature is not fixed at the time of the
anchor. A signature attached or replaced later would be indistinguishable from the original.

## 8 Renewal statements (outline)

**Current text.** INT-007 covers an anchor target that becomes unavailable. No clause covers an
algorithm, key or trust input that ceases to be acceptable (R7).

This section is an outline. It fixes the shape of the reference and leaves triggers, deadlines and
authorization open.

**Candidate text.**

> **A separate statement.** A renewal is recorded as a renewal statement with its own `statement_type`.
> A renewal statement MUST NOT occupy a position in a batch stream and MUST NOT use `previous`.
>
> **Members.** A renewal statement MUST contain: `renews`, a list of the external commitments being
> renewed, each with its hash algorithm identifier; for each of them, a digest of the exact bytes of each
> anchor proof being preserved; the renewal kind; the role of the party making the renewal (producer,
> evidence holder or archive); a signature set declaration (section 4); and the claimed time. `renews`
> MAY name the commitment of an earlier renewal statement.
>
> **Proof renewal.** Where the hash algorithms of the renewed commitments remain acceptable, the renewal
> statement commits to those commitments and their proofs. It is signed and anchored as in sections 4
> and 5 under algorithms and targets acceptable at the time it is made.
>
> **Hash-tree renewal.** Where a hash algorithm of the renewed material is to be retired, the renewal
> statement MUST additionally contain a new root, computed under a new hash algorithm over the retained
> leaf inputs and the retained earlier evidence, and MUST state the scope it covers: the whole batch, or
> the identified leaves that were retained. Hashing an old root alone is not a hash-tree renewal.
>
> **What a renewal supports.** A verified renewal supports the statement that the renewed bytes existed
> no later than the time its own anchor proof evidences. It is not a statement by the original signer.
> It does not restore attribution or existence for a time before that proof. Where retained bytes are
> ciphertext (§6.3), it supports the existence of that ciphertext and nothing about the plaintext.
>
> **Verification.** A signature or proof under an algorithm that the verifier's policy no longer accepts
> is not thereby `INVALID`. The affected claim is `VALID` only if a chain of renewals, each acceptable
> under the policy applicable at its own time, covers the bytes in question and the first link was made
> while the earlier algorithm was still acceptable. Otherwise the affected claim is `INDETERMINATE`,
> unless a mismatch is demonstrated.

**Failover is not renewal.** Under INT-007 a commitment may be submitted to a fallback target after the
original target becomes unavailable. That adds a proof for the same commitment (section 5) and needs no
renewal statement.

## 9 Reporting

**Candidate text.**

> A verifier that evaluates an AnchorRecord reports these results separately, each as a P1 value:
> existence (the commitment and an acceptable anchor proof); content binding (the Merkle root, the leaf
> rule and the events supplied); attribution (section 4); completeness (the count, range and policy
> members against the batch supplied, as in P12 §2); and linkage (section 6). A verifier MUST NOT report
> one combined result in place of these without also reporting them.

## 10 Open points

1. **Several signatures and COSE.** Section 4 assumes several independent signatures over one message.
   `draft-kamimura-scitt-vcp-07` §9 item 2 considers registering the AnchorRecord as a SCITT Signed
   Statement. A `COSE_Sign1` structure carries one signature; several signers need `COSE_Sign`
   (RFC 9052, sections 4.1 and 4.2) or another construction. What RFC 9943 permits for a Signed Statement
   was not re-read for this draft. Composite signature schemes are a third option and are not assessed.
2. **Policy text.** Neither P12 nor this draft binds a digest of the policy document. VCP-CP-2026-004
   section 4.1 does. This belongs with the declared-scope draft (P2).
3. **Key digest.** Which encoding of a public key is hashed, and whether an existing thumbprint
   definition is reused, is left to profiles here. Two profiles could disagree.
4. **Pending predecessor.** `previous` is the predecessor's commitment, which exists before its anchor
   proof does. Whether a record may be issued while its predecessor's proof is pending is undecided.
5. **Streams.** Whether a stream is per producer, per policy or per deployment, and the grammar of
   `stream_id`, are undecided. A producer can start a new stream at will; what a verifier concludes from
   an unexpected `stream_id` needs a trust input.
6. **Unsigned events.** INT-005 is a SHOULD. Section 7 (b) applies only where an event is signed. Where
   events are signed after batching, the leaf cannot cover the signature, and attribution of the event is
   then not fixed by the anchor. Whether that is acceptable at any level is undecided.
7. **Renewal authority.** Who may renew, how a holder's or an archive's key is trusted, and whether a
   renewal by a party other than the producer needs the producer's knowledge, are undecided.
8. **Time.** Section 4 selects a policy by an independently established time. R6 asks how event time and
   anchor time relate. The two need one answer.
9. **Legacy records.** Existing AnchorRecords signed over the root alone are not rewritten. Under this
   text their completeness, linkage and signature-set checks cannot pass. Each profile needs a migration
   statement (P12 §2, open point 6).
10. **Prefixes.** This draft needs at least four domain-separation prefixes: statement signature,
    commitment, leaf and renewal statement. Whether the framework fixes them or profiles do is undecided
    (P12 §6, item 4).
11. **Reporting dimensions.** Section 9 lists five results. F9 (evaluation dimensions) lists others for a
    different purpose. Whether one list should serve both is undecided.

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
- Two independently written implementations given the same statement, to compare signed bytes and
  commitment.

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
   after the fact, and the reverse.
6. Vectors, written by more than one party, after the text is fixed.

Any normative change follows VAP v1.2 §10.3.

## Sources

- RFC 4998 (Evidence Record Syntax): <https://www.rfc-editor.org/rfc/rfc4998>
- RFC 3161 (Time-Stamp Protocol): <https://www.rfc-editor.org/rfc/rfc3161>
- RFC 9052 (COSE structures), sections 4.1 and 4.2: <https://www.rfc-editor.org/rfc/rfc9052>
- P12 and P1 drafts in this repository; register sections 7 and 8 at the baseline commit
- VCP-CP-2026-004 draft, section 4: <https://github.com/veritaschain/vcp-spec/blob/083f90c32d4b6575f3c7e1f4f9651f90d2c5916d/proposals/integrity-2026-10-24/normative-change-draft.md>
- `draft-kamimura-scitt-vcp-07`, section 9: <https://www.ietf.org/archive/id/draft-kamimura-scitt-vcp-07.txt>

## 日本語要約

**状態：検討用の草案。未採択、正式な提案番号なし、対象リリース未定。** リポジトリへの統合は採択を意味しません。

登録簿 §7 の 12 月 5 日付補足にある設計順（P12 §2・R1・R3・R5・R7 を一緒に決め、AnchorRecord が署名・コミットするバイト列の変更を
1 回にまとめる）に対応する文案です。コードは実行しておらず、ベクタも付けていません。

| 項目 | 文案の要点 |
| --- | --- |
| 署名済み文（§3） | すべての署名は、専用の接頭辞に続く 1 つの文の正準形に対して行う。文には、種別と版、識別子、`batch` の全メンバー、木・リーフ規則・コミットメントの各ハッシュ識別子、連結のメンバー、署名の組の宣言、署名者の主張する時刻、アンカー先を入れる。署名とアンカー証明は文に入れない |
| 署名の組（§4） | 行った署名の一覧（役割、パラメータセットを含むアルゴリズム、公開鍵のダイジェスト）を文の中で宣言する。全署名は同じバイト列に対して行う。必要な署名の組は、検証器が記録とは独立に信頼するポリシーから取る。§6.2.2 の「古典署名が正」を置き換える |
| 外部コミットメント（§5） | アンカー先に出す値は「文＋宣言どおりの全署名」のダイジェスト。件数・範囲・ポリシー・署名者がアンカー時点のハッシュで固定される |
| 連結（§6） | `stream_id`、`position`、`previous`（直前の記録のコミットメント）。隣り合う記録の不一致は `INVALID`、前段がなければ `INDETERMINATE`。見せられていない分岐と、末尾の記録の隠匿は検出できない |
| リーフ（§7） | リーフ入力は、EventHash と、署名がある場合はその署名の組と署名者識別子を覆う。バッチを閉じるときに決まるメンバーは入れない。EventHash が覆うバイト列の定義は扱わない |
| 更新文（§8、概要のみ） | 更新はバッチの記録とは別の種別の文にする。`renews` で更新対象のコミットメントと証明のダイジェストを指す。証明の更新とハッシュ木の更新を分け、後者は保持しているリーフ入力から新しい根を計算し、対象範囲を明示する。古い根だけの再ハッシュは更新にならない。受け入れられなくなったアルゴリズムの署名は、それだけで `INVALID` にはしない |
| 報告（§9） | 存在、内容の束縛、帰属、完全性、連結を別々に報告する |

主な未決事項：複数の署名を COSE でどう運ぶか（`COSE_Sign1` は署名が 1 つ）。ポリシー文書のダイジェストを入れるか。
公開鍵ダイジェストの定義。ストリームの単位。署名のないイベントやバッチ後に署名するイベントの扱い。
更新を行える者と、その鍵の信頼。ポリシーを選ぶ時刻（R6）。既存の記録は書き換えません。

VAP の外部実装はゼロ、手続で受理された Evidence Pack はゼロです。規範としての変更は VAP v1.2 §10.3 に従います。
