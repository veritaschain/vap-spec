# Which receipt checks have the inputs they need?

**19 December 2026** · [日本語](#日本語) · [25–27 December update](#which-bytes-go-into-the-digest)
· [2 January 2027 acknowledgment](#acknowledgment-in-revision-05)

A receipt can carry two kinds of proof. Inclusion concerns a particular
signed statement. Consistency asks whether the newer log extends
the earlier one without changing its entries. What can a reviewer report when they have
the input for only one of those comparisons?

## One receipt, two reviewers

In this example, both reviewers have identical receipt bytes. Assume the
receipt is well formed, every proof yields the same newer root and the
signature on that root verifies under an authorised key.

| Material held separately | Comparison the reviewer can make | What remains unchecked |
| --- | --- | --- |
| The candidate signed statement | Compare its locally computed digest with the digest in each inclusion proof. | Does the earlier root match one the reviewer previously verified? |
| A previously verified earlier root | Compare that root with the earlier root computed from a consistency proof. | Does the entry match the particular signed statement? |

A missing input leaves a comparison open. A disagreement between the newer
roots is a different case. The question assumes that the reviewer checks
every proof and rejects the receipt if any newer root differs.

## When inclusion matches

**Follow-up on 21 December 2026 (JST)**

Suppose the reviewer computes
the digest from the signed statement and it matches every inclusion proof.
VSO proposed reporting consistency with the earlier state separately.

- **Not assessed.** The reviewer has no previously verified earlier root to compare.
- **Mismatch.** The reviewer has that root, but no consistency proof reconstructs it.
- **Match.** At least one consistency proof reconstructs that root.

These outcomes assume the shared checks above passed. A supplied digest
can match every inclusion proof while its connection to the statement
remains unchecked. To establish that connection, the reviewer computes
the digest from the statement bytes.

## Status

VSO first sent one technical comment. A routing notice said one copy awaited
moderation. One technical reply addressed how to report the comparisons.
VSO replied with the distinction above. The exchange falls outside both
[enquiry counts][counts].

Two questions remain for any revision. Can a reviewer report one property
with only the input for that comparison? Does the statement digest
comparison apply only to inclusion proofs?

The original exchange used a paper example. On 21 December VSO ran a
[separate four-entry simulation](../experiments/invoice-review/README.md#receipt-comparison).
It holds one receipt fixed while varying the statement and earlier checkpoint available for comparison.
The two revision questions remain open. The proposal changes no VAP requirement. The [earlier reporting example][report] explains why a report
should identify the checks a reviewer actually performed.

## Can a reviewer report just one result?

**Reviewed on 27 December 2026 (JST)**

A mailing list comment supported VSO’s proposal to compare the statement
digest only with inclusion proofs. It also proposed letting each reviewer
in the [original example](#one-receipt-two-reviewers) report one result.

Both reviewers would still check every proof, require all proofs to yield
the same newer root and verify the signature on that root.

- With only the signed statement, the first reviewer could report inclusion
  if the statement’s digest matches every inclusion proof.
- With only a previously verified earlier root, the second reviewer could
  report consistency if at least one consistency proof reproduces that root.

Each reviewer would leave the other comparison unassessed. If the newer
roots disagree, both reviewers must reject the entire receipt.

VSO counted the two copies as one contribution to the discussion. The
[enquiry counts][counts] are unchanged. VSO will check the next revision
to see whether it adopts either clarification.

## Which bytes go into the digest?

**25–27 December 2026 (JST)**

A reviewer receives a signed statement with a receipt in its unprotected
header. The issuer’s signature verifies. After removing the receipt, which
bytes should the reviewer hash to reproduce the digest used at registration?

For a COSE_Sign1 message, the signature check uses a structure containing
the signing context, protected header, external authenticated data and
payload. The digest in this example covers the entire encoded statement,
including the outer tag, array framing and empty unprotected header map.

VSO varied the encoding in two local examples. The examples make no
assumption that a particular service accepts every encoding.

| Input | What changed | Result |
| --- | --- | --- |
| One locally signed example | Two encodings of tag 18 and three ways to encode the four-item array. The empty map stayed fixed. | All six signature checks passed. The six complete byte strings produced six distinct digests. |
| The outer structure of a sample receipt | Only the bytes used to replace the unprotected header with an empty map. | Three encodings of the same empty map produced three distinct digests. |

The sample came with a synthetic leaf value and no corresponding signed
statement. The second check compared byte strings only. It could not
establish inclusion of a particular statement.

In a separate local round trip, VSO replaced each empty map with the same
temporary header. The resulting bytes no longer showed which map encoding
the producer had used. Restoring the original encoding reproduced the
digest in all three cases. The six other pairings gave different digests.

In two follow-up comments, VSO supported using the single byte
`0xa0` for the empty map at both ends and preserving every other byte,
including the original tag and array framing. VSO also proposed comparing
the statement digest only in inclusion proofs while checking the common
root across both proof types.

**Delivery update, 26 December.** VSO sent the second comment to two
addresses. The mail service issued a delay notice for each address and
said it would retry both deliveries. As of 22:00 JST, VSO’s mail records
showed no delivery confirmation for either address.

Both clarifications remain to be checked in the next revision. These local
checks do not assess implementation conformance. The two comments leave
the regulatory enquiry and staff reply counts unchanged.

### Posting status

**27 December 2026, 05:04 JST** · An automated notice from one address
confirmed that the second comment was awaiting moderation.
VSO has no confirmation of publication or of delivery
to the other address. Both delay notices and the moderation notice refer
to the same comment. VSO is awaiting the decision and has not reposted it.

## Did another reader get the same digest for each encoding?

On **1 January 2027** (JST), another reader reported results for
the same sample receipt. VSO compared the **3** reported digests
with its earlier results, pairing each with the encoding of the
empty map. Each pair matched. The digests still differed across
encodings.

VSO thanked the reader and explained why both sides need the same
rule when reconstructing the bytes. The comparison leaves inclusion
of a particular signed statement open. VSO did not rerun the test.
This technical exchange leaves the institutional counts unchanged.

## How much of the log did the comparison cover?

On **31 December 2026**, VSO suggested a reporting example in
response to a request for feedback on a receipt specification.

In an earlier VSO test, the reference log had **9 positions**.
The candidate log covered **5**. All **5** agreed, leaving **4**
unassessed. A reviewer can reproduce the scope of that finding
by keeping the position identifiers with the result. Agreement
on every shared position leaves the rest of the log unchecked.

VSO asked how a future revision would represent partial coverage.
The exchange added no new test run.

## Can equal totals hide different positions?

In a follow-up, the author proposed reporting the scope of the
comparison alongside agreement. VSO suggested a case in which
each log has a position missing from the other.

Suppose the reference covers **K, L, M** and the candidate covers
**L, M, N**. The values at L and M agree. Both logs contain **3**
positions. The reviewer compared **2**, found **2** agreements and
**0** differences, and left **1** reference position (K) unassessed.
The candidate also contains **1** extra position (N).

Neither log is a subset of the other. Report agreement at L and M
and list K and N separately. With no shared positions there would
be no basis for reporting agreement. VSO asked how the proposed
format would label the partial overlap.

## What changes when one shared value differs?

The author proposed calling this relationship partial overlap.
VSO agreed and suggested changing only the candidate value at M.
The positions stay the same in both versions of the example.

| Where values agree | Coverage | Agreed / compared | Differences | First difference | Unassessed in reference | Extra in candidate |
| --- | --- | ---: | ---: | --- | --- | --- |
| L and M | Partial overlap | 2 / 2 | 0 | None | K | N |
| L only | Partial overlap | 1 / 2 | 1 | M | K | N |

K remains unassessed and N remains extra. If the candidate omitted
N, its positions would form a subset of the reference. Changing
the value at M alone cannot do that. These are worked examples
for reporting results. VSO did not test a new implementation.

## How much of each log did we compare?

On **31 December 2026**, the author said they planned to include
the example above in a future draft. VSO asked to review the wording
before publication.

Here is a further example from VSO. Keep the difference at M
and remove only N. The candidate now contains L and M, a subset
of the reference positions K, L and M.

| Candidate positions | Reference positions compared | Candidate positions compared | Shared values that agree |
| --- | ---: | ---: | ---: |
| L, M, N | 2 of 3 | 2 of 3 | 1 of 2 |
| L, M | 2 of 3 | 2 of 2 | 1 of 2 |

In the second row, the reviewer checked the entire candidate.
K is still unassessed and the values at M still differ. These
figures describe the example only. VSO did not run a verifier.

## Which positions does the agreement count leave out?

On **2 January 2027**, the author said revision `-04` omitted the
example and shared proposed wording for `-05`. The proposal classifies
coverage by the positions in each log. The table illustrates all five
cases with the same reference **K, L, M** and a nonempty candidate.

| Candidate positions | Coverage | Compared | Unassessed in reference | Extra in candidate |
| --- | --- | --- | --- | --- |
| K, L, M | `full_coverage` | K, L, M | None | None |
| L, M | `subset` | L, M | K | None |
| K, L, M, N | `superset` | K, L, M | None | N |
| L, M, N | `partial_overlap` | L, M | K | N |
| N | `disjoint` | None | K, L, M | N |

VSO suggested showing **K unassessed** and **N extra** beside both
[partial overlap results](#what-changes-when-one-shared-value-differs).
Only L and M enter the denominator. Changing M takes agreement from
**2 of 2** to **1 of 2**. With no shared positions, agreement cannot
be assessed.

## Acknowledgment in revision 05

On **2 January 2027**, VSO checked [Appendix F][wick-credit] of Don Wick’s
Internet-Draft `draft-wick-ai-inference-receipt-05`. It credits Tokachi Kamimura
(VeritasChain Standards Organization) for suggesting that reviewers distinguish
`partial_overlap` from `subset` and use a fixed set of positions to show how
coverage and value agreement can differ.

[Section 10.6][wick-coverage] calls for separate reporting of coverage and agreement.
The [worked example in Section 10.6.1][wick-example] uses A, B, C and D in place of
K, L, M and N above. Both cases compare only B and C. Each result identifies
A as unassessed and D as extra. Changing only the value at C reduces agreement
from **2 of 2** to **1 of 2**. Coverage stays `partial_overlap`.

The wording matches the approved text, including the statement that the
credit implies no endorsement. VSO approved the use of the name and
affiliation only for this acknowledgment in `-05`. VSO ran no additional
verifier tests. The [enquiry counts][counts] remain unchanged.

## Which receipt results can we compare?

On **31 December 2026**, [Roberto Locatelli][pq-report] reported using
pq-scitt 0.6.0, a separately written verifier, on VSO’s Receipt examples.
On **2 January 2027**, he [published the saved macOS output][pq-output]
and corrected the platform coverage. The macOS runs included K1 and K2.
He reports that an earlier Linux script produced only the last 29 of the
31 lines. No separate Linux transcript was supplied.

[VSO checked the transcript][pq-reply] against the pinned files. The
31 lines total 2,668 bytes and match the reported SHA-256
(`136f8a81…d78d`). VSO did not run pq-scitt.

| Inputs | Comparison with VSO’s records |
| --- | --- |
| K1 and K2 | Both roots match the expected root on macOS. |
| 24 supplemental cases | All 14 valid cases passed and all 5 invalid cases were refused. For the remaining 5, VSO recorded `not_checked`. |
| I, M and M1only | All three passed with root R4. |
| Mtwo | The digest differed. pq-scitt stopped before the signature check. |
| C34 alone | The verifier did not support this consistency-only check. |

For the five CX-08 cases, Locatelli attributes three refusals to encoding
and one to a missing payload. Only `nonminimal_tag` reached the Receipt
signature check in his account. VSO stopped at the input check for all
five, leaving **19 of 24** supplemental results available for comparison.

**Correction to the input comparison.** VSO initially compared the
reporter’s digest with the generator script (`a51ea1ae…c319`).
[The reported digest][pq-input] matches the **generated file**
(`7b18cf71…006d`, 64,518 bytes). The [dated comparison][pq-note]
gives the full digests, fixture revisions and stopping points.

A [separate comment on 31 December][pq-skipped] asked how to report
skipped checks. If a report describes two runs but supplies files for
only one, identify which run the files support. For each run, list the
planned, completed and skipped checks and preserve any differences.

The new output supplements Locatelli’s report, one of the two original public comments.
Email notifications add no reports. This replay remains **received, not counted**
while the [counting criteria][pq-counts] are under discussion.
The [enquiry counts][counts] are unchanged. Key authorisation, service
trust and log consistency remain outside this comparison.

## What does a match establish?

On **1 January 2027**, a participant responded to VSO’s questions about
the proposed counting criteria. The participant suggested that VSO could
check the logs first if readers can obtain the files as well as their
digests.

Consider an independent verifier using test vectors supplied by VSO.
The participant proposed counting a qualifying run only under **2B**
(independent implementation), so it would not also count under **2A**
(external rerun). A mismatch would still document an independent check.
The participant would limit claims of independent reproduction to the
outputs that matched. For example, a comparison of statuses and values
leaves agreement on reason codes unknown.

For every **2B** report, the participant suggested disclosing what the
author saw before implementation, including interpretation notes and
expected results, and any use of AI tools or VSO source code. This
would apply even when a person starts the run. These suggestions remain
under review. The comment changes no criteria or counts.

## What should an uncounted review disclose?

The [draft criteria](./2026-12-29-counting-criteria-revision-2.md) distinguish
a rerun of supplied code (2A) from a check using an independent implementation (2B).
[VSO’s response on 2 January](https://github.com/veritaschain/vap-spec/issues/271#issuecomment-8295833242)
summarises proposals for describing work outside both counts. The consultation
stays open until at least 12 January 2027 at 04:30 UTC.

A participant proposed disclosing any use of AI when VSO names a
reviewer whose work falls outside both counts. In a review of **3** synthetic
cases, the participant used AI for analysis and recorded the findings
before comparing them with the output of VSO’s checker.

A useful disclosure would name the cases, say whether AI helped with
analysis, coding, execution or drafting, and identify who takes
responsibility for the conclusions. The comparison covers only those
cases. The reviewer built no independent verifier and did not test the
full dataset or a live system. Disclosure helps readers understand the
work without adding evidence. The proposal remains open and adds no new review
or change to the counts.

On **2 January 2027** (JST), another participant proposed distinguishing
a review of the written account from a check of the underlying files.
In one earlier synthetic case, the reviewer reported file digests and
VSO matched them. That comparison established agreement on the digests.
It left the order of events unresolved.

The participant suggested recording where the evidence came from,
who ran each check, who confirmed the result and what methods each used.
Separate what the checks established from questions left open and
tests nobody ran.
Describe any limits on independence and how AI helped. Before naming
a reviewer, ask them to approve use of their name and confirm the description
of their work.

The participant proposed listing the review outside both **2A** and
**2B** without adding a third count. The suggestion remains open for
consideration after the comment period. No criteria or counts changed.

## Which comparisons require every proof to match?

On **31 December 2026**, a contributor reported two synthetic checks
in a public discussion. Both kept the newer root and its signature fixed.

| What changed | What the contributor reported |
| --- | --- |
| One inclusion proof covered a different statement. | The proofs still agreed on the newer root. The candidate statement failed the comparison because its digest had to match every inclusion proof. |
| The consistency proofs started from **3** earlier roots. | Only **1** matched the root the reviewer had already verified. That match sufficed for the comparison with the earlier state. |

Both cases assume that all proofs yield the same newer root. A reader
missing the candidate statement or the trusted earlier root should
leave the corresponding comparison open. VSO has not reproduced these
checks. The discussion adds no institutional reply or implementation
assessment.

## Which inputs are available in each test case?

On **1 January 2027** (JST), VSO asked for the data and expected
results for **9** synthetic cases offered in the discussion. The request
focused on the two situations in the [opening example](#one-receipt-two-reviewers).

- With only the signed statement, does every inclusion proof match its digest?
- With only the previously verified earlier root, does any consistency proof reproduce it?

For each case, record which input the reviewer had and which comparison
remained open. Keep the expected result separate from any result a
reviewer obtains.

VSO received the data and confirmed that each case refers to a receipt
in the set. VSO acknowledged receipt. Proof and signature verification
remain open.
The request leaves the [enquiry counts][counts] unchanged.

VSO prepared this note with AI assistance.

---

## 日本語

### 受領証の検証に必要な照合資料はそろっているか

**2026年12月19日**　[12月25〜27日の追記](#どのバイト列からハッシュ値を計算するか)
· [2027年1月2日の謝辞掲載](#第05版の謝辞)

一つの受領証に、包含証明と整合性証明の両方が入っているとする。包含証明で確認したいのは、
特定の署名付き文書がログに含まれるかどうかだ。整合性証明で確認したいのは、過去の項目を変えずに
ログに追記したかどうかだ。片方の照合資料だけが手元にある場合、どこまで報告できるだろうか。

### 同じ受領証を確認する二人の例

二人が持つ受領証はバイト単位で同一とする。形式は正しく、すべての証明から同じ新しいルートが得られ、
そのルートに対する署名は権限のある鍵で検証できたと仮定する。

| 受領証とは別に持っている資料 | できる照合 | 未確認の点 |
| --- | --- | --- |
| 対象の署名付き文書 | 手元で計算した文書のハッシュ値を各包含証明の値と比べる。 | 過去のルートが以前に検証した値と一致するか。 |
| 検証済みの過去のルート | 整合性証明から計算した過去のルートを手元の値と比べる。 | ログの項目が対象の署名付き文書と一致するか。 |

照合資料が足りない場合、その比較は未確認のままとなる。新しいルート同士の不一致は別に扱う。
今回の質問では、すべての証明を確認し、新しいルートが一つでも異なれば受領証全体を拒否することを前提とした。

### 包含証明の照合結果が一致した場合

**2026年12月21日（日本時間）追記**

手元の署名付き文書から計算したハッシュ値が、
すべての包含証明の値と一致したとする。VSOは、過去の状態との整合性を次のように分けて報告する案を示した。

- **未評価。** 比較に使える検証済みの過去のルートが手元にない。
- **不一致。** 検証済みの過去のルートはあるが、どの整合性証明から計算した値とも一致しない。
- **一致。** 少なくとも一つの整合性証明から計算した値が、検証済みの過去のルートと一致する。

いずれも冒頭の共通の確認項目をすべて満たした場合に限る。外部から渡されたハッシュ値が
すべての包含証明の値と一致しても、対象の署名付き文書との対応は未確認のままだ。
対応を確かめるには、検証者がその文書のバイト列からハッシュ値を計算する。

### 対応状況

VSOは当初、技術的な意見を1通送信した。配信経路の一つで掲載審査待ちとの事務通知を受けた。
別に、照合結果の報告方法について技術的な回答が1通あり、VSOは上記の区別を示して返信した。
このやり取りは[二つの照会集計][counts-ja]の対象外とした。

今後の改訂で確認したい点は二つある。片方の照合資料だけで、その結果を単独で報告してよいか。
文書のハッシュ値を照合する対象は包含証明だけか。

当初の意見交換では紙上の例を用いた。12月21日にVSOは別途、
[4件のログを使った合成試験](../experiments/invoice-review/README.md#日本語)で、
同じ受領証について照合に使える文書と過去ルートを変えた。上記の2点は引き続き検討事項で、
VAPの要件に変更はない。
[以前の報告例][report-ja]では、実施した確認項目を明記する理由を説明している。

### 片方の結果だけを報告できるか

**2026年12月27日（日本時間）確認**

メーリングリストに、文書のハッシュ値との照合を包含証明に限るというVSOの提案に賛同する
意見が届いた。[冒頭の例](#同じ受領証を確認する二人の例)の二人が、それぞれ片方の結果だけを
報告できるようにする案も示された。

この案でも、二人ともすべての証明を調べ、同じ新しいルートが得られることを確認し、
そのルートに対する署名を検証する。

- 署名付き文書だけを持つ一人目は、文書のハッシュ値がすべての包含証明の値と一致すれば、
  その文書の包含を報告できる。
- 検証済みの過去のルートだけを持つ二人目は、少なくとも一つの整合性証明からそのルートを
  再現できれば、過去の状態との整合性を報告できる。

どちらも、もう片方の照合は未評価とする。新しいルートが一つでも異なれば、
二人とも受領証全体を拒否する。

VSOは同じ内容の2通を1件の意見として記録した。[照会集計][counts-ja]に変更はない。
この2点が次の改訂でどう扱われるかを確認する。

### どのバイト列からハッシュ値を計算するか

**2026年12月25〜27日（日本時間）追記**

検証者が受け取った署名付き文書には、非保護ヘッダーに受領証が入っている。
発行者の署名は検証できた。登録時のハッシュ値を再現するには、受領証を取り除いた後、
どのバイト列を使えばよいだろうか。

COSE_Sign1 の署名検証では、署名の種別、保護ヘッダー、外部認証データ、
本文を所定の形式にまとめて使う。
この例でハッシュ値を計算する対象は、外側のタグ、配列の表現、非保護ヘッダーの空マップを含む
署名付き文書全体のバイト列だ。

VSOは手元の二つの例で符号化を変えて比較した。特定のサービスがすべての表現を
受け付けるとは仮定していない。

| 入力 | 変えた箇所 | 結果 |
| --- | --- | --- |
| 手元で署名した一つの例 | 空マップの表現を固定し、タグ18の表現2通りと4要素の配列の表現3通りを組み合わせた。 | 6通りとも署名を検証できた。文書全体のハッシュ値は6通りすべて異なった。 |
| サンプル受領証の外側の構造 | 非保護ヘッダーを空マップに置き換える際のバイト列だけを変えた。 | 同じ空マップの表現3通りで、ハッシュ値も3通りに分かれた。 |

サンプルの葉には合成した値が入り、対応する署名付き文書は付属していない。
二つ目の確認で比較したのはバイト列だけで、特定の文書の包含は確認できない。

別の復元試験では、3通りの空マップをいずれも同じ一時ヘッダーに差し替えた。
差し替え後のバイト列からは、作成側が元の空マップをどう表現したか分からない。
元と同じ表現に戻した3通りではハッシュ値が一致し、残りの6通りでは一致しなかった。

VSOは追加の技術コメントを2通送った。作成側と検証側の双方で空マップを1バイトの
`0xa0` とし、元のタグと配列の表現を含む他のバイトをすべて保つ案を支持した。
また、文書のハッシュ値との照合は包含証明に限り、共通のルートが得られるかは
包含証明と整合性証明の両方で確かめるよう提案した。

**12月26日の配信状況。** VSOは2通目のコメントを二つの宛先に送った。
メールサービスから宛先ごとに配信遅延の通知が届き、いずれも自動で再試行するとの
案内があった。22時（日本時間）の時点で、VSOのメール記録ではどちらの宛先への
到達も確認できていない。

次の改訂で、バイト列の復元方法と証明ごとの照合範囲を確認する。
今回の例で確かめたのはバイト列の復元までで、実装の適合性は評価していない。
規制当局への照会件数、担当者からの回答件数には加えていない。

### 掲載状況

**2026年12月27日 5時04分（日本時間）時点**

一方の宛先から、2通目のコメントを受け付け、掲載審査待ちとする自動通知が届いた。
掲載の有無と、もう一方の宛先への到達は未確認だ。配信遅延の通知2通と審査待ちの通知1通は
同じコメントに関するものだ。VSOは再投稿せず、審査結果を待っている。

### 別の読み手も表現ごとに同じハッシュ値を得たか

**2027年1月1日**（日本時間）、別の読み手から同じサンプル受領証での結果が届いた。
VSOは報告された**3通り**のハッシュ値を、空マップの表現ごとに以前の結果と照合した。
同じ表現ではすべて一致し、異なる表現の間では値が異なった。

VSOはお礼を伝え、バイト列を復元する際に作成側と検証側で同じ規則が必要な理由を説明した。
特定の署名付き文書の包含は未確認のままだ。VSOは試験を再実行していない。
この技術的なやり取りによる機関別集計の変更はない。

### ログのどこまでを照合したか

**2026年12月31日**、受領証の仕様について意見を求められたVSOは、
照合範囲と一致件数を併記する例を提案した。

VSOが以前に行った試験では、基準ログの**9か所**のうち、比較対象のログに
含まれていたのは**5か所**だった。照合した**5か所**はすべて一致し、残る**4か所**は
未評価だった。どこを照合したか後から確認できるよう、位置を示す識別子を結果とともに残す。
共通部分がすべて一致しても、残りの部分は未確認のままだ。

VSOは一部だけを照合した結果を次の改訂でどのように示すか尋ねた。
今回のやり取りで試験の追加実行はしていない。

### 件数が同じでも照合範囲が異なる場合はどうするか

その後、仕様の執筆者から照合範囲と一致件数を併記する案が示された。VSOは、
どちらのログにも相手にない位置がある場合を例に加えるよう提案した。

基準ログには **K、L、M**、比較対象には **L、M、N** があり、LとMの値は一致するとする。
どちらのログにも位置は**3か所**ある。照合したのは**2か所**で、一致が**2か所**、
不一致が**0か所**。基準ログだけにある**1か所**（K）は未評価で、比較対象だけにある
**1か所**（N）も別に記録する。

どちらも他方の部分集合ではない。LとMで一致したと報告し、KとNを分けて示す。
共通の位置がなければ、一致を報告する根拠もない。VSOは、一部だけが重なる場合に
どのような判定名を用いるかを尋ねた。

### 共通の位置で値が一つ異なると何が変わるか

執筆者は、この関係を「部分的な重なり」と呼ぶ案を示した。VSOはこれに賛同し、
比較対象のMの値だけを変える例を提案した。どちらの例でも、各ログに含まれる位置は同じだ。

| 値が一致した位置 | 照合範囲の関係 | 一致数 / 照合数 | 不一致数 | 最初の不一致 | 基準側の未評価位置 | 比較対象だけにある位置 |
| --- | --- | ---: | ---: | --- | --- | --- |
| LとM | 部分的な重なり | 2 / 2 | 0 | なし | K | N |
| Lのみ | 部分的な重なり | 1 / 2 | 1 | M | K | N |

どちらもKは未評価で、Nは比較対象だけにある。比較対象からNを除けば、
その位置の集合は基準の部分集合になる。Mの値を変えただけではこの関係は変わらない。
これは結果の報告例であり、VSOは新しい実装を試験していない。

### 各ログのどこまで照合できたか

**2026年12月31日**、執筆者から、上の例を今後の草案に盛り込む予定との連絡があった。
VSOは公表前に文案を確認したいと伝えた。

VSOの追加例では、Mの値が食い違う状態でNだけを除く。
比較対象に残る位置はLとMで、基準に含まれる位置K、L、Mの部分集合になる。

| 比較対象の位置 | 基準のうち照合した位置 | 比較対象のうち照合した位置 | 共通の位置で値が一致した数 |
| --- | ---: | ---: | ---: |
| L、M、N | 3か所中2か所 | 3か所中2か所 | 2か所中1か所 |
| L、M | 3か所中2か所 | 2か所中2か所 | 2か所中1か所 |

下の行では、比較対象の全位置を照合できた。それでもKは未評価であり、Mの値は食い違う。
数値はこの例に限ったもので、VSOは検証ソフトを実行していない。

### 一致率の計算から外れる位置はどこか

**2027年1月2日**、執筆者から、草案 `-04` ではこの例を見送ったとの連絡と、`-05` に向けた文案が届いた。
両ログに含まれる位置から照合範囲の関係を判定する案だ。
基準を前の例と同じ **K、L、M** に固定し、比較対象のログにも位置が一つ以上ある場合の5通りを示す。

| 比較対象の位置 | 照合範囲の関係 | 照合した位置 | 基準側の未評価位置 | 比較対象だけにある位置 |
| --- | --- | --- | --- | --- |
| K、L、M | `full_coverage` | K、L、M | なし | なし |
| L、M | `subset` | L、M | K | なし |
| K、L、M、N | `superset` | K、L、M | なし | N |
| L、M、N | `partial_overlap` | L、M | K | N |
| N | `disjoint` | なし | K、L、M | N |

VSOは[部分的に重なる2例](#共通の位置で値が一つ異なると何が変わるか)の両方に、
**Kは未評価**、**Nは比較対象だけにある**と併記するよう提案した。
分母に入るのはLとMだけだ。Mの値を変えると一致は**2か所中2か所**から
**2か所中1か所**に変わる。共通の位置がなければ一致は評価できない。

### 第05版の謝辞

**2027年1月2日**、VSOはDon Wick氏のインターネットドラフト
`draft-wick-ai-inference-receipt-05` の[付録F][wick-credit]に、
上村十勝（Tokachi Kamimura、VeritasChain Standards Organization）への謝辞が掲載されたことを確認した。
謝辞は、部分的な重なり（`partial_overlap`）と部分集合（`subset`）を区別し、
位置を固定した例で照合範囲と値の一致度の違いを示すという提案に触れている。

[第10.6節][wick-coverage]では、照合範囲と値の一致度を分けて報告するよう求めている。
[第10.6.1節の例][wick-example]では、上のK・L・M・NにそれぞれA・B・C・Dが対応する。
照合するのはBとCだけで、どちらの結果にもAは未評価、Dは比較対象だけにあると明記されている。
Cの値だけを変えると、一致は**2か所中2か所**から**2か所中1か所**に減る。
照合範囲の関係は `partial_overlap` のままだ。

掲載文は承認した文面と一致し、謝辞は推奨を意味しないと明記している。
VSOが氏名と所属の掲載を許可したのは `-05` のこの謝辞に限る。
検証ソフトの追加実行はなく、[照会集計][counts-ja]も変わらない。

### 受領証の検証結果はどこまで比較できるか

**2026年12月31日**、[Roberto Locatelli氏][pq-report]は、独自に実装した検証ソフト
pq-scitt 0.6.0でVSOの受領証の例を検証したと報告した。
**2027年1月2日**、同氏は[保存していたmacOSの出力を公開し、環境別の実行範囲を訂正した][pq-output]。
K1とK2を含む31行はmacOSの結果だ。Linuxでは以前のスクリプトを使い、末尾の29行だけが
得られたという。Linuxの出力は別途提供されていない。

[VSOは公開された出力を指定の版のファイルと照合した][pq-reply]。
31行の出力は2,668バイトで、SHA-256は報告値（`136f8a81…d78d`）と一致した。
VSOはpq-scittを実行していない。

| 対象 | VSOの記録との照合結果 |
| --- | --- |
| K1とK2 | macOSで両方のルート値が想定と一致した。 |
| 追加24例 | 有効な14例はすべて通過し、無効な5例はすべて拒否された。残る5例はVSO側で `not_checked` となった。 |
| I、M、M1only | 3件とも通過し、ルート値はR4と一致した。 |
| Mtwo | ダイジェストが一致せず、pq-scittは署名検証の前に停止した。 |
| C34単体 | 検証ソフトが整合性だけを調べる検査に対応していなかった。 |

Locatelli氏の説明によると、CX-08の5例のうち3例は符号化の検査で、1例はペイロードの欠落で停止した。
受領証の署名検証まで進んだのは `nonminimal_tag` だけだ。VSO側は5例とも入力検査で停止したため、
受領証の計算結果を比較できるのは追加**24例中19例**となる。

**入力の照合に関する訂正**　VSOは当初、報告値を生成スクリプトのダイジェスト（`a51ea1ae…c319`）と比較していた。
[報告値が一致したのは生成後のファイル][pq-input]（`7b18cf71…006d`、64,518バイト）だ。
[照合記録][pq-note]にダイジェストの全文、使用した版、処理の停止箇所を示した。

[12月31日の別のコメント][pq-skipped]では、省略した検査をどう示すかが話題になった。
2回の実行報告に片方のファイルしか添付されていない場合は、どちらの実行を裏付けるかを明示する。
各回で予定した検査、実施した検査、省略した検査を記録し、実行間の違いも残す。

今回の訂正は当初の公開コメント2件のうち1件の補足だ。メール通知は別の報告に数えない。
[集計基準案][pq-counts]は検討中で、今回の報告は**受領済み・未計上**とする。
[照会集計][counts-ja]に変更はない。鍵の使用権限、サービスの信頼性、ログの整合性は今回の比較対象外だ。

### 一致したと言える範囲はどこまでか

**2027年1月1日**、集計基準案についてVSOが提示した質問に参加者が回答した。
読者がダイジェストとログファイルの両方を入手できるなら、VSOが先にログを
照合してよいという意見だった。

VSO提供のテストベクターを独自の検証器で調べた場合、条件を満たす実行は
**2B**（独立した実装による検証）だけに計上し、**2A**（外部での再実行）との
二重計上を避ける案が示された。不一致でも独立した検証の記録にはなる。
独立に再現できたとするのは、比較した出力のうち一致した範囲に限るという提案だ。
例えば、判定結果と値だけを比較した場合、理由コードの一致は不明のままだ。

また、**2B**の報告ごとに、実装前に参照した解釈資料や期待値、AIツールやVSOの
ソースコードの利用の有無を明らかにするよう提案があった。人が実行を開始した場合も
対象とする案だ。いずれも検討中で、集計基準と件数に変更はない。

### 集計対象外のレビューで何を開示するか

[集計基準の改訂案](./2026-12-29-counting-criteria-revision-2.md#日本語)は、配布コードの再実行（2A）と独自実装による検証（2B）を区別する。
[1月2日のVSOの回答](https://github.com/veritaschain/vap-spec/issues/271#issuecomment-8295833242)には、両者に含めない作業をどう記すかについての提案がある。
意見募集は少なくとも2027年1月12日13時30分（日本時間）まで続く。

どちらの集計にも含めないレビューで審査者の名前を掲載する場合にも、AIの利用状況を
開示する案が出た。
例に挙がったのは、合成データを使った**3**事例のレビューだ。審査者によると、分析に
AIを使い、所見を書き留めてからVSOの検査ツールの出力と比較した。

対象事例を示し、分析、コード作成、実行、執筆のどこでAIを使ったか、結論に誰が責任を
持つかを明記すると、読者は作業の範囲を把握しやすい。審査者は独自の検証器を実装しておらず、
データ全体や稼働中のシステムも検証していない。開示自体で証拠が増えることはない。
開示範囲は検討中で、レビューの追加や集計の変更はない。

**2027年1月2日**（日本時間）、別の参加者は、説明資料を読んで判断した場合と、
根拠となるファイルも調べた場合を分けて記すよう提案した。過去の合成事例では、
審査者が報告したファイルのダイジェストをVSOが照合し、一致を確認した。
この照合だけでは、どの出来事が先だったかは分からなかった。

提案では、証拠の出所、各検査を行った人、結果を確認した人、それぞれの方法を記す。
確認できたこと、結論が出なかったこと、検査しなかったことを分ける。独立性の制約や
AIの利用状況も示す。審査者の名前を公表する場合は、掲載への同意と、担当した作業を
説明する文面の両方を本人に確認する。

このレビューは**2A**にも**2B**にも数えず、第三の集計項目も設けずに記録する案だ。
意見募集の終了後に検討する事項であり、集計基準と件数に変更はない。

### すべての証明で一致が必要なのはどの照合か

**2026年12月31日**、公開の議論で、合成データを使った二つの確認例が報告された。
どちらも新しいルート値とその署名は変えていない。

| 変更点 | 報告された結果 |
| --- | --- |
| 包含証明の一つが別の文書を対象としていた。 | 新しいルート値は一致した。対象文書のダイジェストはすべての包含証明と一致する必要があり、この照合には通らなかった。 |
| 整合性証明が異なる**3個**の旧ルート値を起点としていた。 | 審査者が以前に検証した旧ルート値と一致したのは**1個**だった。その一致で過去の状態との照合には十分だった。 |

両例とも、すべての証明から同じ新しいルート値が得られることが前提である。
対象文書や検証済みの旧ルート値がなければ、対応する照合は未評価のまま残す。
VSOはこの二例を追試していない。機関からの返信や実装評価の件数には加えない。

### 各試験例でどの照合資料が使えるか

**2027年1月1日**（日本時間）、VSOは公開討議で提供の申し出があった合成事例**9件**について、
試験データと期待結果の共有を依頼した。特に[冒頭の例](#同じ受領証を確認する二人の例)にある
二つの状況に注目した。

- 署名付き文書だけがある場合、すべての包含証明が文書のダイジェストと一致するか。
- 検証済みの旧ルート値だけがある場合、その値を再現する整合性証明が一つでもあるか。

各例で審査者が持っていた資料と、未評価のまま残る照合を記録する。
期待結果と審査者が実際に得た結果は分けて扱う。

VSOはデータを受領し、各事例の参照先に該当する受領証が含まれていることを確認した。
提供者に受領を伝えた。証明と署名の検証は未実施である。[照会集計][counts-ja]に変更はない。

VSOがAIの補助を受けてこの記録を作成した。

[pq-report]: https://github.com/veritaschain/vcp-spec/issues/37#issuecomment-8250672689
[pq-output]: https://github.com/veritaschain/vcp-spec/issues/37#issuecomment-8305082137
[pq-reply]: https://github.com/veritaschain/vcp-spec/issues/37#issuecomment-8305159741
[pq-input]: https://github.com/veritaschain/vcp-spec/issues/37#issuecomment-8303802096
[pq-note]: https://github.com/veritaschain/vcp-spec/blob/361fa8deab0796d641c242158c65a36844954183/docs/scitt-receipt-replay-2026-12-31.md
[pq-skipped]: https://github.com/veritaschain/vap-spec/issues/271#issuecomment-8249601507
[pq-counts]: https://github.com/veritaschain/vap-spec/issues/271
[wick-credit]: https://www.ietf.org/archive/id/draft-wick-ai-inference-receipt-05.html#appendix-F-5
[wick-coverage]: https://www.ietf.org/archive/id/draft-wick-ai-inference-receipt-05.html#section-10.6
[wick-example]: https://www.ietf.org/archive/id/draft-wick-ai-inference-receipt-05.html#section-10.6.1
[counts]: 2026-12-16-vap-enquiries.md#how-to-read-the-figures
[counts-ja]: 2026-12-16-vap-enquiries.md#照会を始めた日ごとの集計
[report]: ../maintenance/2026-12-17/registration-check-reporting.md#one-report-for-both-cases
[report-ja]: ../maintenance/2026-12-17/registration-check-reporting.md#二つのケースを一つの報告にまとめる方法
