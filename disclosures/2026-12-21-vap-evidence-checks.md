# What did the reviewer actually verify?

**21 December 2026 · Updated 22 December 2026** · [日本語](#日本語)

Suppose a reviewer receives a signed approval for an AI release, a delivery
record and an invoice. All three mention the same release. The reviewer
reconstructs the signed statement and its digest matches the published value.
Which entries in the review can now be marked complete?

**Only the comparison that ran.** A useful report records the object checked,
the source of the expected value, what the reviewer did, the result and the
decision still open. The examples below illustrate three technical exchanges.

## 1. Can we attribute the approval?

A statement digest can match while the signature remains unchecked.
A signature can verify under a key while the reviewer still lacks the
record that authorized its use for this build. To attribute a human decision,
look for evidence tying the approval action to the person, role and session.
Several people or an automated service may share a role.

In the [approval scope experiment][approval], two signed approvals name
the same change. They cover different builds. A reviewer who compares
only the change label misses the difference. Select the target manifest
from the deployment request independently, then compare its digest with
the one in the approval. Even a match leaves a further question. Which
approval did the deployment gate actually use?

**Keep two times in view.** In the [authority lookup trial][lookup], a
permission was current when read at tick 8. It was withdrawn at tick 10.
The answer arrived at tick 11, before the decision at tick 12, but it
was already stale. A review of what the gate received and a review of
what was in force can give different answers. Preserve both, along with
the [policy and evidence available at each evaluation][policy]. If a later review
uncovers an earlier compromise, keep the new assessment alongside the original
decision and record when the evidence became available.

## 2. Does a missing receipt mean the check failed?

Keep the event, the check and the decision in separate fields. The following
labels illustrate how a reviewer could report the reason for stopping.

| Available record | Check result | What the reviewer can say |
| --- | --- | --- |
| The preparation record explicitly says nothing was sent. | Delivery check `NOT_RUN` | Recipient acceptance `WITHHELD`. |
| A send may have occurred. A required delivery record is unavailable. | Delivery assessment `BLOCKED` | Delivery is unresolved. Preserve the missing input in the report. |
| A receipt is available but names a different request. | Request comparison `MISMATCH` | Keep any valid signature finding. Withhold acceptance for the intended request. |
| A later archive supplies a receipt for the expected request. | Compare it and append the actual result. | Preserve the earlier gap. A matching request still leaves recipient acceptance open. |

A useful control is to hold the expected request fixed and swap only the
presented return. A lookup may find a valid record for a different request.
The lookup and the binding comparison answer different questions. The same
distinction matters when [reviewers hold different receipt inputs][inputs].

## 3. Does checking one file establish a whole batch or a charge?

Hold the order, the provider’s work and the batch root fixed. First record
the customer’s declared file count. Then let an auditor verify one file
locally. Only the finding for that file changes.

| Claim | Evidence needed to extend the finding |
| --- | --- |
| The batch includes a specific file. | Identify the file and tree rules. Recompute its digest and check its inclusion under the identified root. |
| Every eligible file was captured. | Reconcile with a source inventory preserved independently at the agreed cutoff. A [delivery check][delivery] can miss omissions that predate the commitment. |
| An additional provider operation is billable. | Identify the authorized operation, its completion record and the qualifying event under the applicable order. Count retries of the same work once. |

An amount can add up correctly while evidence for a charge is missing.
Block the affected settlement until the required evidence is available.
Keep the auditor’s local work separate from work the provider performed.

## Scope and follow-up

VeritasChain Standards Organization (VSO) received three technical messages
from one correspondent and replied in each thread. They concerned the scope of
an integrity check, the difference between a recorded status and an event,
and the evidence for a claim about a batch. We excluded these messages
from the institutional enquiry counts and the [pilot proposals][pilots].

The initial replies addressed reporting terminology. In a subsequent first-party
check, VSO reproduced two statement lengths and digests and recalculated
two illustrative amounts from public inputs. We did not verify signatures
on those statements, test delivery or assess a live invoice. The linked
synthetic approval tests are separate experiments. A further test would
give two reviewers the same return and different independently selected
requests, then compare their reports field by field.

## Receipt of a link

VSO received four technical follow-ups on the same three topics and sent
two replies. One message closed the discussion of how to report an
unsent packet. Two concerned the scope of the file check and the limits
of a workload estimate. VSO addressed both in one reply. An estimate for a
small workload leaves the extrapolation to a larger one unverified.
The earlier arithmetic check did not validate either estimate.

The remaining message delivered a link to a packet. VSO confirmed
receipt of the message only. The packet remained unassessed and
acceptance stayed withheld. This later message did not change the
record of what happened when the packet was prepared.

A reviewer who later obtains the file can record the retrieval time,
compare its digest with a trusted expected value and append that result.
Keep any recipient decision as a separate event tied to the exact file.
A sender testing both sides of an exchange cannot establish that a
different recipient accepted the file.

The sender later confirmed recording only the arrival of the message.
That confirmation leaves acceptance of the file open.

## What should one audit row show?

Suppose a reviewer exports just one row from the batch example above.
Would the reader know what passed and what remains open?

| Check performed | Result | Limit of the finding |
| --- | --- | --- |
| The reviewer recomputed the digest of file A and checked its inclusion proof against batch root R. | The proof verified under R. | Source completeness remains unassessed. The reviewer did not compare the batch with an independent inventory of eligible files as of the cutoff. |

Keeping the last column with the result lets a reader interpret the row
without the surrounding report. To assess completeness, the reviewer
would need to match file identifiers in the batch against the inventory for the same cutoff.

On 22 December, VSO clarified that its comments concerned reporting
terminology. The correspondent confirmed that scope. VSO thanked the
correspondent and explained why the two findings belong together.
This exchange added no test result.

The four technical follow-ups drew two replies from VSO. Separately,
VSO received two administrative confirmations, one about the link and
one about wording. VSO sent a clarification and a thank-you about the
wording. All these messages fall outside the enquiry and pilot counts.

These examples change no VAP or VCP requirement. VSO prepared this note
with AI assistance.

---

## 日本語

### 検証者は何を確認したのか

**2026年12月21日公開・12月22日更新**

AIのリリースに関する署名付き承認記録、送達記録、請求書を受け取ったとする。
どれにも同じリリース名がある。署名対象の文を組み直すと、ハッシュ値が公表値と一致した。
この時点で「確認済み」と書けるのは、**実施した照合の結果だけ**である。

検証対象、期待値の入手元、実施した処理、結果、判断を保留した事項を分けて記録する。
次の例は三つの技術的なやり取りを基にしている。

### 1. 誰が承認したといえるか

文のハッシュ値が一致しても、署名は未検証の場合がある。署名を検証できても、
その鍵を今回のビルドの承認に使う権限があったかは別途確認する。
人の判断に帰属させるには、承認操作を本人、役割、セッションに結び付ける証拠を探す。
同じ役割を複数人や自動処理が担うこともある。

[承認範囲の実験][approval]では、同じ変更名の署名付き承認が二つあり、それぞれ対象のビルドが異なる。
変更名だけでは違いを見落とす。デプロイ要求を基に対象のマニフェストを独立に選び、
そのハッシュ値を承認記録と照合する。一致した後も、デプロイを制御する仕組みがどちらの承認を
実際に使ったかを確認する必要がある。

**時点も区別する。** [権限照会の実験][lookup]では、時点8で読み出した許可はその時点では有効だった。
時点10で撤回され、回答は時点11に到着した。時点12の判断には間に合ったが、内容は既に古くなっていた。
判断時に届いていた情報と、当時有効だった権限を別々に評価し、
[各評価時点のポリシーと証拠][policy-ja]とともに残す。鍵が以前から侵害されていたと後で判明した場合も、
元の判断を保存し、新しい評価と証拠を入手できた時点を追記する。

### 2. 受領証が見つからなければ検証失敗か

出来事、確認の処理、最終判断を別の欄に分ける。どこで確認が止まったかを次のように記録できる。

| 手元にある記録 | 確認の結果 | 報告できる範囲 |
| --- | --- | --- |
| 準備記録に未送信と明記されている | 送達確認は `NOT_RUN` | 受領者が受け入れたとの判定は `WITHHELD`。 |
| 送信した可能性があるが、必要な送達記録を入手できない | 送達の評価は `BLOCKED` | 送達の有無は未確定。不足資料を明記する。 |
| 受領証が別の要求を指している | 要求の照合は `MISMATCH` | 署名検証に成功していればその結果を残す。対象の要求については受入を保留する。 |
| 後日、別の保管先から対象の要求に対応する受領証が届いた | 照合して結果を追記 | 先の資料不足の記録を残す。要求が一致しても受領者の受入は別途確認する。 |

期待する要求を固定し、提示する応答だけを差し替えると、別件の有効な記録が検索で見つかる場合がある。
検索結果と、目的の要求に対応するかの照合結果を区別する。
[検証者ごとに受領証の照合資料が異なる例][inputs-ja]でも、同じ区別が重要になる。

### 3. 1ファイルの確認から全件性や請求の根拠まで分かるか

注文、提供者の作業、バッチのルートを固定する。まず顧客が申告したファイル数を記録する。
次に、監査担当者が手元で1件を検証する。変わるのは、その1件についての所見だけである。

| 確認したい事項 | 追加で必要な証拠 |
| --- | --- |
| 特定のファイルが含まれているか | ファイルとツリーの規則を特定し、ハッシュ値を再計算して対象ルートへの包含を確認する。 |
| 対象のファイルがすべて記録されたか | 合意した基準時点で独立に保存した原本一覧と突き合わせる。対象を確定する前の漏れは[引き渡しの検査][delivery-ja]だけでは分からない。 |
| 提供者の追加作業が課金対象か | 承認済みの処理、その完了記録、注文の条件を満たすイベントを特定する。同じ処理の再試行は1回だけ数える。 |

合計額が合っていても、課金の証拠が不足していれば必要な資料がそろうまで該当分の精算を保留する。
監査担当者が手元で行った作業と提供者が行った作業は分けて記録する。

### 対応範囲と今後の確認

VeritasChain Standards Organization（VSO）は同じ相手から三つのスレッドで技術的な連絡を計3通受け、すべてに返信した。
論点は、整合性を確認した範囲、記録値と出来事の違い、バッチ全体に関する説明の根拠である。
機関向け照会の新規件数にも、[試行の打診][pilots-ja]に対する回答数にも含めていない。

最初の返信では報告用語を扱った。その後、VSOは公開情報から二つの署名対象の文の長さとハッシュ値を再現し、
二つの例示額を再計算した。これらの文の署名検証、送達試験、実際の請求書の評価は行っていない。
上記の模擬承認の実験は別件である。今後の試験案として、2人の検証者に同じ応答と、
それぞれ独立に選んだ異なる要求を渡し、報告を項目ごとに比較する方法がある。

### リンクの受信と資料の受入

その後、同じ三つの論点で技術的な連絡を4通受け、VSOは2通返信した。
1通は、未送信の資料をどう報告するかについての議論を終える連絡だった。
ファイル検証の対象範囲と処理量の見積もりに関する2通には、まとめて返信した。
小規模な処理の見積もりだけでは、大規模な処理への外挿値は未検証のままである。
先に行った金額の再計算では、いずれの推計値も検証していない。

残る1通には資料へのリンクがあった。VSOが受信を確認したのはそのメールのみで、
資料の評価は行わず、受入の判断を保留した。このメールが後から届いても、
資料を準備した時点で未送信だったという記録は変わらない。

後日ファイルを取得した場合は、取得時刻を記録し、信頼できる期待値とハッシュ値を照合して結果を追記できる。
受領者の判断は、対象ファイルに結び付けた別の出来事として記録する。
送信者が受領者も兼ねた試験から、別の受領者がそのファイルを受け入れたとはいえない。

後に送信者から、受領の記録をメールの到着に限ったとの確認があった。資料の受入は引き続き保留である。

### 監査記録を1行だけ抜き出しても何が分かるか

先ほどの一括処理の例で、監査記録の1行だけを取り出したとする。
その行を読んだ人は、何を確認でき、何が未確認かを区別できるだろうか。

| 実施した確認 | 結果 | この結果からは分からないこと |
| --- | --- | --- |
| ファイルAのダイジェストを再計算し、バッチのルートRに対して包含証明を検証した。 | ルートRの下にAのダイジェストが含まれることを確認できた。 | 基準時点の独立した原本一覧とは照合していないため、対象ファイルがすべてそろっているかは未評価。 |

結果と一緒に右端の欄も残せば、報告書全体がなくても確認の範囲が分かる。
漏れの有無を確かめるには、同じ基準時点の原本一覧を用意し、共通の識別子でバッチ内の各ファイルと照合する必要がある。

12月22日、VSOはコメントの対象が報告用語であることを説明した。
先方から確認の連絡があり、VSOはお礼とともに、確認できたことと未評価の点を併記する理由を伝えた。
このやり取りで新たな試験結果は加わっていない。

追加の技術連絡4通に対してVSOは2通返信した。これとは別に、リンクの受信と表現について事務的な確認が各1通届いた。
VSOは表現について説明とお礼を1通ずつ送った。いずれも照会集計と試行の件数には含めていない。

VAP・VCPの要件に変更はない。VSOは本記録の作成にAIを使用した。

[approval]: ../experiments/ltep/ca01/first-party-results.md#approval-scope
[lookup]: ../experiments/ltep/ca01/first-party-results.md#authority-lookups
[policy]: 2026-12-19-vap-policy-history.md
[policy-ja]: 2026-12-19-vap-policy-history.md#日本語
[inputs]: 2026-12-19-vap-receipt-inputs.md
[inputs-ja]: 2026-12-19-vap-receipt-inputs.md#日本語
[delivery]: 2026-12-20-vap-decision-records.md
[delivery-ja]: 2026-12-20-vap-decision-records.md#日本語
[pilots]: 2026-12-21-vcp-payout-review.md#correspondence
[pilots-ja]: 2026-12-21-vcp-payout-review.md#連絡状況
