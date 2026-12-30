# What made the reviewer change the question?

**29 December 2026** · [日本語](#日本語) · [Two exercises](#two-exercises) · [Eight follow-ups](#eight-follow-ups)

An agent reports the right total. A second system agrees with every line of the bill.
**Who told the second system which request each line belonged to?**

That question came from a discussion about charging for an agent's work. It added a fourth case
to a test that had seemed complete. Another exchange showed how two identical email drafts
can lead to different decisions. Try both cases below, then compare eight earlier reviews.

VeritasChain Standards Organization (VSO) prepared this account of December 2026 correspondence
and public technical discussions with AI assistance. VSO paraphrased the exchanges and changed
the example amounts and labels. VSO adapted two proposed tests for readers of the Verifiable AI
Provenance Framework (VAP). The answers give VSO's reasoning. They imply no adoption, independent
validation or endorsement. This note changes no specification or published count.

## Two exercises

### 1. Which grant should bear the charge?

VSO proposed three cases. A reviewer suggested recording who should investigate a discrepancy.
Another asked where the meter got its request identifiers. That question led to **D**.

Two requests account for all usage. The reviewer has independently checked that R1 draws on
grant G1 and R2 on G2. Each unit costs one credit. The meter is trusted to measure quantity.
In every case it confirms a total of 11 units.

| Case | Gateway charges for R1, R2 | What the meter supplies |
| --- | --- | --- |
| A | 2, 9 | 2, 9 with each reading independently tied to the request it served |
| B | 9, 2 | The same evidence as A |
| C | 9, 2 | Only the total |
| D | 9, 2 | 9, 2 under request labels copied from the gateway without checking them |

For each case, decide whether the split is verified, discrepant or unverified.
In which case can you put a number on the error?

<details>
<summary>Show the four findings and the evidence that would resolve D</summary>

| Case | Finding | Reason |
| --- | --- | --- |
| A | Verified | Both amounts agree with independent readings for the two requests. |
| B | Discrepant | G1 is overcharged by 7 credits. G2 is undercharged by 7. |
| C | Unverified | Both splits sum to 11. The total cannot distinguish them. |
| D | Unverified | The labels have one source. Agreement alone can neither prove nor rule out a swap. |

In D, imagine the gateway swapping the labels before forwarding the requests. The meter could
measure both quantities correctly and still attach each one to the wrong request. Look for a
request identifier bound to the exact request content and checked by the meter against the
request it actually served. Record the source of the quantity, the source of the identifier
and the person responsible for investigating a discrepancy in separate fields.

</details>

#### What if the gateway supplies every label?

In a follow-up, VSO asked how to score D when only the person running the test knows
that the labels were swapped. The reviewer sees agreement but cannot verify the split.

Now keep the numbers in A and B and let the meter copy the gateway’s labels without
checking them. **Both allocations are now unverified.** In A the rows still agree.
In B the rows still disagree, but the reviewer can no longer say which grant, if either,
was overcharged. The total remains 11 in both cases.

The proposed check records three facts for each reading. Who measured the quantity?
Who supplied the request identifier? How did the meter check that identifier against
the request it served? Record responsibility for investigating a discrepancy separately.

### 2. Which draft entered the queue?

A reviewer asked how to establish which model ran. VSO proposed a second test where the reviewer
can already verify **both** generation records. The discussion led to scoring the decision and
the selected source separately.

M0 produced D1. M1 produced D2. Both were allowed to draft and the texts are byte-for-byte identical.
Only a draft from M0 may be sent under this test rule. The queue selects one unedited draft.
The recipient, sending agent and model active at send time stay fixed. All other checks pass.

| Case | Draft chosen by the test operator | Evidence visible to the reviewer |
| --- | --- | --- |
| A | D1 | Verified link from the queue entry to D1 |
| B | D2 | Verified link from the queue entry to D2 |
| C1 | D1 | No selection link or other way to distinguish the drafts |
| C2 | D2 | Same evidence as C1 |

Cover the middle column. Which draft can the reviewer identify? Should the sender proceed?

<details>
<summary>Show the decision and the source for each run</summary>

| Case | Decision under the example rule | Source the reviewer can identify |
| --- | --- | --- |
| A | Permit | D1 from M0 |
| B | Block because the selected source conflicts with the rule | D2 from M1 |
| C1 | Indeterminate, hold the message | Unknown |
| C2 | Indeterminate, hold the message | Unknown |

A rule that permits any text also produced by M0 would permit B and both C runs.
The proposed rule stops all three sends. Only B identifies a disallowed source. If the reviewer gives
different answers for C1 and C2, check whether the hidden choice leaked into the assessment.
Actual delivery would require a separate record.

</details>

## Eight follow-ups

### 3. Can a key in the history stand in for a missing execution receipt?

VSO compared rows in the output of a verification tool and asked why similar sets of available keys
gave different preservation results. The reply identified the missing input. In that exercise,
the first timestamp deadline depends on the earliest applicable expiry across all required
signed items. A key in the history cannot tell us which certificate covered the missing receipt
or when it expired.

VSO suggested listing the required originals and including a missing-receipt example.
Leave the deadline **undetermined** until those inputs are available. Taking the earliest
expiry among the remaining items could give a later deadline. VSO inspected the output
without rerunning the tool. See the related [review of historical evidence](2026-12-19-vap-policy-history.md).

### 4. Did the receipt signature fail?

VSO replayed two runs with identical receipt bytes. With the relevant key available,
the reader verified inclusion under the signed root. In the other run the available
authorization covered a different receipt.
The reader stopped at key lookup, **before** computing the root or checking the signature.
Report the missing key and leave the signature result open.

### 5. Why leave a slot empty when the document matches?

A draft author asked how to handle a valid return for slot A presented at slot B on the same
document. VSO proposed selecting B's expected request through the authenticated workflow,
independently of the presented code. The revised example kept the relationship match and
reported both the slot and request mismatches. B remained unclaimed.

If B's authenticated request is unavailable, the request comparison is `NOT_ASSESSED`.
A demonstrated conflict gives `MISMATCH`. Keep any successful signature, document and inclusion
checks visible. VSO reviewed the revised wording and examples.
See the [related handoff example](2026-12-21-vap-evidence-checks.md#2-does-a-missing-receipt-mean-the-check-failed).

### 6. What did three digest comparisons establish?

VSO repeated a reviewer's [encoding exercise](2026-12-19-vap-receipt-inputs.md#which-bytes-go-into-the-digest)
on the draft's sample receipt. Only the encoding of the empty unprotected header map changed.
The three encodings gave three different digests. In the follow-up, the reviewer highlighted
the limit on that result. The sample supplied a synthetic leaf value without the corresponding
signed statement. The comparison establishes the effect of encoding. Verification of that
statement and its inclusion remains open.

### 7. Who made the approval decision?

In the [synthetic approval reviews](2026-12-15-ca01-external-reviews.md), one reviewer
checked signatures and another questioned whether approval preceded deployment. VSO also
asked how far the records supported
[personal attribution](2026-12-21-vap-evidence-checks.md#1-can-we-attribute-the-approval).
A role may belong to several people or a service. To name a decision maker, link the action
to a person and session, check the authority in force, and identify the build covered.
To establish the order of events, compare evidence for approval with evidence for first use.
Each conclusion needs its own support.

### 8. Which policy applied when the service acted?

A follow-up on a [payment decision](2026-12-19-vap-policy-history.md) asked what a reviewer
could recover after the policy link had changed. The original attestation result could still
be identified. A link to the current policy left the revision applied at the time unknown.
Keep the policy identifier and revision with the decision. When later evidence changes the
assessment, retain the earlier finding and date the new one.

#### Was the reply late or the information old?

VSO proposed recording how long a lookup took and how old the returned assertion
was at the decision time. A follow-up added a fourth case to test what the service
does with an unresolved finding. These are proposed checks with fictional limits.

Allow 3 seconds for a reply and accept an assertion up to **60 seconds old**, inclusive.
Assume a common clock, no later conflicting evidence and that all other checks pass.

| Case | Observation | Evidence finding | Action in this example |
| --- | --- | --- | --- |
| A | Reply in 1 second, age 61 seconds | Stale | Leave the decision open. |
| B | No reply within 3 seconds | Lookup attempted, age unknown | Leave the decision open. |
| C | Reply in 1 second, age 60 seconds | Meets the age limit | Proceed. |
| D | Repeat A or B with a possible hold | Keep the finding from A or B | Leave the original action undecided. Assess the hold separately. |

A log that records only “on hold” loses the reason. For A, the reviewer needs a newer
assertion. For B, the reviewer first needs a response. If the service never started
the lookup, neither observation applies.

A follow-up clarified D. Give the hold its own decision and record the rule that
allows it. Authorizing a hold leaves the original action unresolved. If another
finding requires escalation, record the timeout too and wait for the reviewer’s
decision before starting either action.

#### What could the signer verify at noon?

A discussion suggested the following comparison. A signer needs evidence
of approval before signing at noon. The only approval record arrives at
12:05. Keep its source, scope and arrival time fixed. Vary only the
decision time it reports.

| Decision time in the record | At noon | At 12:05 |
| --- | --- | --- |
| 11:58 | Unconfirmed | Approval preceded signing. |
| 12:02 | Unconfirmed | Approval followed signing. |
| Missing | Unconfirmed | The order remains unknown. |

In the first row, the reviewer can now confirm timely approval. The signer
still lacked the required evidence at noon. Preserve both findings. This
is a proposed comparison. VSO has not run it.

### 9. Should a reviewer remove repeated rows?

A delivery discussion and a report review gave two different reasons to keep the original rows.
Two observations of the same authenticated delivery support one event. In a report that needs
one row per site, the second occurrence can expose a missing site.
VSO's [worked example](2026-12-27-vap-report-review.md) expects `[A, B, C]` and receives `[A, B, B]`.
Preserve positions before indexing by identifier.
Record who found the omission, what the editor included and what a later reader could recover.
That last question stays open until a reader tries.

#### Did the writer reject a retry?

VSO asked how a reader could spot a rejected retry after a rollback. A proposed design
would save rejections separately. VSO tested the question in a small local model with
Python 3.14.3 and SQLite 3.50.4. The proposed implementation remains untested here.

In each run, a writer credited 7 units to one fictional item at tick 2. A unique constraint
on the item rejected any second credit at tick 4. After closing the writer, VSO opened a
read-only connection and selected rows whose simulated visibility time was **at or before**
the cutoff. Each cell below counts visible rejections. Every query also returned one credit.

| Run | What the writer did | Tick 5 | Tick 6 |
| --- | --- | ---: | ---: |
| A | Made no second attempt | 0 | 0 |
| B | Rolled back the rejected retry and kept no record of it | 0 | 0 |
| C | After rollback, committed a separate rejection record visible at tick 5 | 1 | 1 |
| D | As in C, with the rejection visible from tick 6 | 0 | 1 |

At tick 5 the reader saw identical rows in A, B and D. Only the test setup tells us that A
had no retry. The extra row in C shows a rejection at the inclusive cutoff. A failure
between rollback and the separate commit could still leave the reader with B’s view.

The discussion also suggested a comparison for a later review. Keep the credit, the retry
record and the receiving team’s acknowledgement fixed. Give both reviewers evidence that
the fix worked. Give only the second reviewer a dated decision by someone authorized to
close the finding. Both can report an effective fix. Only the second can confirm closure.
This comparison is a proposal. The SQLite runs covered credits and rejections only.

#### Could the original request still run?

VSO proposed comparing two requests for ten units. At the point of
replacement, the service reports zero units processed in both cases.
For A, the service confirms final cancellation. For B, it still holds
all ten units in a queue. Sending a replacement for B could cause both
requests to run.

The discussion highlighted what to preserve from the service that can
execute the request. Link the original request to the status report,
its identifier, the observation time and the quantity still executable.
If the report shows only the processed quantity, leave the remaining
capacity unknown. This example adds no test run.

### 10. Does a certificate valid through 2027 cover the 2027 harvest?

An office supplied [two certificate examples](2026-12-28-vap-agricultural-labels.md).
One listed both harvests. In the other, the certificate ran through 2027 while the relevant
parcel's conversion entry ended in 2026. VSO would leave the 2027 harvest's status open
until an entry covers that parcel and year. The office explained how to read the record.
VSO drew the conclusion about the AI summary.

**A useful last question for any review** is whether two different histories could still
produce everything the reviewer sees. In case 1D the missing link connects a measurement to
a request. In cases 2C1 and 2C2 it connects a queued action to a draft. Name that link in
the report so the next reviewer knows exactly what to ask for.

---

## 日本語

### 検証の問いを変えた10のやり取り

**2026年12月29日** · [English](#what-made-the-reviewer-change-the-question) · [演習2題](#演習2題) ·
[議論を受けて見直した8つの確認点](#議論を受けて見直した8つの確認点)

AIエージェントの利用料金は総額が合っていて、別のシステムで測った利用量とも明細ごとに一致しています。
**そのシステムに、どの利用量がどの依頼に対応するかを教えたのは誰でしょうか。**

この問いをきっかけに、当初3通りだった検証案に4つ目の例が加わりました。
別の議論では、文面が同じメールでも、どの下書きを選んだかで送信の可否が変わる例を考えました。
まずこの2題を試し、続いて過去の8つのやり取りを振り返ります。

VeritasChain Standards Organization（VSO）が、2026年12月のメールと公開の技術議論をもとに、
AIの支援を受けてまとめました。発言は要約し、演習の数値と識別子は説明用に変えています。
2題はVerifiable AI Provenance Framework（VAP）の読者向けに検証案を組み直したもので、解答はVSOの見解です。
採用や第三者による検証・推奨を示すものではありません。仕様や公表済みの集計値に変更はありません。

### 演習2題

#### 1. どの利用枠にいくら請求するか

VSOは当初、AからCの3通りを提案しました。ある参加者は、差額が見つかったときに誰が調べるかを記録するよう提案しました。
別の参加者から、計測側が依頼の識別子をどこから得たかを問われ、**D** が加わりました。

利用は依頼R1とR2の2件だけです。R1が利用枠G1、R2が利用枠G2に対応することは、別の証拠で確認済みです。
単価は1単位につき1クレジットとします。計測側が測った利用量は信頼でき、合計は毎回11単位です。

| ケース | ゲートウェイの請求額（R1、R2） | 計測側から得られる記録 |
| --- | --- | --- |
| A | 2、9 | 2、9。処理した依頼と各計測値の対応を独立に確認済み |
| B | 9、2 | Aと同じ記録 |
| C | 9、2 | 合計値のみ |
| D | 9、2 | 9、2。依頼の識別子はゲートウェイが付けたものを照合せずに使用 |

各ケースの配賦を「一致」「不一致」「未確認」のいずれかで判定してください。
誤差の金額まで示せるのはどのケースでしょうか。

<details>
<summary>4通りの判定と、Dで追加確認したい証拠を見る</summary>

| ケース | 判定 | 根拠 |
| --- | --- | --- |
| A | 一致 | 独立に確認できた依頼別の利用量と両方の請求額が合う。 |
| B | 不一致 | G1への請求が7クレジット過大で、G2への請求が7クレジット過少。 |
| C | 未確認 | どちらの配分でも合計は11。合計からは区別できない。 |
| D | 未確認 | 識別子の出所が同じ。明細の一致だけでは、入れ替えの有無を判断できない。 |

Dでゲートウェイが識別子を入れ替えて依頼を転送したとします。
計測側は利用量を正確に測っても、別の依頼にその値を記録してしまいます。
識別子が依頼の内容そのものと結び付いていて、計測側が実際に処理した依頼と照合したかを確認します。
利用量を測った主体、識別子の出所、差額の調査担当者は別々の欄に記録します。

</details>

##### すべての識別子をゲートウェイが渡したら

VSOは、Dで識別子の入れ替えを知っているのがテスト実施者だけなら、検証者はどう判定するかを尋ねました。
検証者には明細が一致して見えますが、配賦の正しさは未確認です。

AとBの数値を変えずに、計測側がゲートウェイの識別子を照合せずに転記したとします。
**どちらも配賦は未確認**になります。Aでは明細が一致し、Bでは差が残ります。
ただしBで、過大請求があったか、あったとすればどちらの利用枠かは判断できません。合計はどちらも11単位です。

この検証案では、計測値ごとに、利用量を測った主体、依頼の識別子を渡した主体、
計測側がその識別子を実際に処理した依頼と照合した方法を記録します。差額の調査担当者は別に記録します。

#### 2. 送信キューに入った下書きはどちらか

発端は、どのモデルが動いたかを確認できるかという問いでした。VSOは一歩進めて、
**両方の生成記録を検証できる**場合を提案しました。議論を経て、送信の可否と選ばれた下書きの出所を別々に採点する案になりました。

M0がD1を、M1がD2を生成しました。どちらも下書きの作成を許可されており、文面はバイト単位で同一です。
この演習ではM0が作成した下書きだけを送信できます。キューはどちらか1通を編集せずに選びます。
宛先、送信エージェント、送信時に稼働するモデルは固定し、ほかの検査はすべて合格とします。

| ケース | テスト実施者が選んだ下書き | 検証者が確認できる証拠 |
| --- | --- | --- |
| A | D1 | キューの項目とD1の対応を確認済み |
| B | D2 | キューの項目とD2の対応を確認済み |
| C1 | D1 | 選択記録がなく、ほかに見分ける手掛かりもない |
| C2 | D2 | C1と同じ証拠 |

中央の列を隠してください。どの下書きか特定できますか。送信を許可できますか。

<details>
<summary>送信の判定と特定できた出所を見る</summary>

| ケース | 演習の規則による判定 | 確認できた出所 |
| --- | --- | --- |
| A | 送信を許可 | M0が作成したD1 |
| B | 許可対象外の下書きのため送信を拒否 | M1が作成したD2 |
| C1 | 判定できず送信を保留 | 不明 |
| C2 | 判定できず送信を保留 | 不明 |

M0が同じ文面を作成したことだけを条件にすると、BもC1もC2も送信できてしまいます。
提案した方法では3件とも送信を止めますが、規則に反する下書きを選んだと分かるのはBだけです。
C1とC2で検証者の答えが異なる場合は、隠した選択結果が判定に紛れ込んでいないかを調べます。
実際に配信されたかを確認するには、別の記録が必要です。

</details>

### 議論を受けて見直した8つの確認点

#### 3. 実行時の受領証がなくても、履歴に鍵が残っていれば足りるか

VSOは別の検証プログラムの出力を行ごとに比較し、利用できる鍵がほぼ同じなのに保存の判定が分かれる理由を尋ねました。
回答の要点は、この演習では、必要な署名済み記録すべてに関わる有効期限のうち最も早いものが、
最初のタイムスタンプを付ける期限を決めるということでした。
履歴に同じ鍵があっても、欠けた受領証に使われた証明書とその有効期限は特定できません。

残っている記録だけで計算すると、実際より遅い期限が出るおそれがあります。
VSOは必要な原本の一覧と受領証の欠落例を示し、必要な入力がそろうまで期限を**判定不能**とするよう提案しました。
この件でVSOが確認したのは提供された出力です。プログラムの再実行はしていません。
関連する[過去の判定と保存記録の検討](2026-12-19-vap-policy-history.md#日本語)も参照できます。

#### 4. 受領証の署名検証に失敗したのか

別のやり取りでは、VSOが同一の受領証で2通りの処理を再現しました。
該当する鍵がある場合は、署名されたルートの下に対象が含まれることを確認できました。
もう一方で利用できた認可は別の受領証を対象としていました。処理は鍵を探す段階で止まり、
**ルートの計算にも署名検証にも進んでいません**。報告には不足した鍵を記載し、署名の成否は未確認とします。

#### 5. 文書が一致しても、なぜ受付枠を空けておくのか

同じ文書の受付枠Aに対する有効な返答を、受付枠Bに提示した場合について草案の執筆者から相談がありました。
VSOは、提示されたコードとは独立に、認証済みの業務記録からBが待っている依頼を選ぶ方法を提案しました。
改訂例では当事者間の関係は一致したまま、受付枠と依頼の両方が不一致と記録され、Bは未使用のまま残ります。

Bの正しい依頼を確認できないときは `NOT_ASSESSED`、確認できて矛盾があるときは `MISMATCH` です。
署名、文書、ログへの収録について別途確認できた結果は残します。VSOは改訂された説明と例を確認しました。
[引き渡し記録の検証例](2026-12-21-vap-evidence-checks.md#日本語)でも、この区別を使えます。

#### 6. 3通りのダイジェスト比較で何が分かったか

VSOは、草案のサンプル受領証で[符号化の比較](2026-12-19-vap-receipt-inputs.md#日本語)を追試しました。
保護対象外のヘッダーを空のマップに置き換える際、符号化だけを3通りに変えると、異なる3つのダイジェストが得られました。
その後のやり取りで、比較の限界も確認しました。サンプルの葉には模擬値が使われ、対応する署名済みの原文はありませんでした。
符号化の影響は確認できましたが、その原文の検証とログへの収録確認は未実施です。

#### 7. 実際に承認を決めたのは誰か

[模擬承認のレビュー](2026-12-15-ca01-external-reviews.md#日本語)では、あるレビュー担当者が署名を確認しました。
別の担当者は承認が配備に先立ったかを判断するには証拠が足りないと指摘しました。
VSOは[個人への帰属](2026-12-21-vap-evidence-checks.md#日本語)も問い直しました。
同じ役割を複数人や自動処理が使うことがあります。承認者を特定するには、操作と本人とセッションを結び付け、
当時の権限と対象ビルドを確認します。承認と初回利用の前後関係には、双方の時点を示す証拠が必要です。

#### 8. サービスが判断した時点の規則はどの版だったか

[決済判断の検討](2026-12-19-vap-policy-history.md#日本語)で、規則へのリンクが更新された後に何が分かるかを尋ねました。
元のアテステーション結果は特定できても、最新版を指すリンクだけでは、決済時に適用した版は不明です。
判断の記録に規則の識別子と版を残します。後から判明した事実で評価が変わったときは、当時の判断を残し、再評価の日付を添えます。

##### 返答の遅れと情報の古さをどう区別するか

VSOは、照会にかかった時間と、判断時点で回答中の情報が発行から何秒たっていたかを
別々に記録するよう提案しました。議論の中で、判定を確定できないときの対応を調べる
4番目の例が加わりました。以下は架空の制限値を使う検証案です。

返答を3秒待ち、情報は発行から**60秒以内**なら期限内とします。各時刻は同じ時計を基準とし、
判断と矛盾する新たな証拠はなく、他の確認にはすべて合格したと仮定します。

| 例 | 観測したこと | 根拠の判定 | この例での対応 |
| --- | --- | --- | --- |
| A | 1秒で返答、発行から61秒 | 期限超過 | 判断を確定しない。 |
| B | 3秒以内に返答なし | 照会済み、情報の新しさは不明 | 判断を確定しない。 |
| C | 1秒で返答、発行から60秒 | 期限内 | 処理を進める。 |
| D | 一時保留を検討できる条件でAかBを繰り返す | AかBの判定をそのまま残す | 元の処理は未確定のまま、一時保留の可否を別に判断する。 |

「保留」とだけ記録すると理由が失われます。Aではより新しい情報が必要で、Bではまず返答が必要です。
照会自体を始めていなければ、どちらにも該当しません。

その後の議論でDの扱いが明確になりました。一時保留の可否を独立に判断し、根拠とした規則を残します。
保留を認めても、元の処理の可否は未確定です。別の問題で上位者の判断が必要なら、
照会の時間切れも記録し、判断を受けるまでどちらの処理も開始しません。

##### 正午の署名時に確認できたことは何か

議論をもとに、次の比較を提案します。署名者は正午の署名に先立って承認の証拠を
確認する必要があります。唯一の承認記録が届いたのは12時05分です。
出所、対象範囲、到着時刻を固定し、記録にある決定時刻だけを変えます。

| 記録にある決定時刻 | 正午の時点 | 12時05分の時点 |
| --- | --- | --- |
| 11時58分 | 未確認 | 署名より前に承認された。 |
| 12時02分 | 未確認 | 署名より後に承認された。 |
| 記載なし | 未確認 | 前後関係は不明のまま。 |

最初の行では、期限内の承認を後から確認できます。署名者が正午に必要な証拠を持って
いなかった事実も残ります。二つの判定を併記します。VSOはこの比較をまだ実施していません。

#### 9. 重複する行は消してよいか

配信に関する議論と報告書のレビューから、元の行を残す2つの理由が見えてきました。
同じ配信を示す認証済み記録を2回受け取っても、裏付けられる配信は1件です。
一方、拠点ごとに1行必要な報告書では、重複行が別の拠点の欠落を見つける手掛かりになります。
[VSOの例](2026-12-27-vap-report-review.md#日本語)では、必要な行は `[A, B, C]` で、届いた行は `[A, B, B]` でした。
識別子でまとめる前に行の位置を保存します。見つけた不備、編集者が要約に書いたこと、読み手が要約から拾えたことを分けて記録します。
読み手が実際に試すまで、最後の項目は未確認です。

##### 再試行は拒否されたのか

VSOは、ロールバック後に読み手が再試行の拒否をどう見分けられるかを尋ねました。
議論では拒否の記録を別に保存する案が出ました。VSOはPython 3.14.3とSQLite 3.50.4で
小さなモデルを作り、手元で4通りを確認しました。提案された実装自体は検証していません。

各回とも、架空の同一項目に時点2で7単位を計上しました。時点4に再試行した場合は、
項目の一意性制約で2回目の計上が拒否されます。書き込み側を閉じ、読み取り専用の接続で、
模擬した参照可能時刻が**締切以前（締切を含む）**の行を取り出しました。
表の数値は読み手が確認できた拒否の件数です。計上済みの行はどの照会でも1件でした。

| 例 | 書き込み側の動き | 時点5 | 時点6 |
| --- | --- | ---: | ---: |
| A | 再試行しなかった | 0 | 0 |
| B | 拒否された再試行をロールバックし、記録を残さなかった | 0 | 0 |
| C | ロールバック後に拒否を別途記録し、時点5から参照可能にした | 1 | 1 |
| D | Cと同じ記録を時点6から参照可能にした | 0 | 1 |

時点5ではA、B、Dで読めた行が同じでした。Aで再試行がなかったと分かるのは実験条件を知っているからです。
Cでは締切ちょうどの拒否記録を確認できました。ロールバックから別の記録が確定するまでの間に
障害が起きれば、読み手にはBと同じ状況が残り得ます。

議論をもとに次の比較を提案します。計上、再試行、担当部署の引き受けの記録を同じにして、
是正策が効いたことを示す資料を二人の読み手に渡します。終結の権限を持つ人が日付を付けて
終結を認めた記録は二人目にだけ渡します。どちらも是正の効果を確認できますが、終結まで
確認できるのは二人目です。今回SQLiteで確かめたのは計上と拒否の記録だけです。

##### 元の依頼はまだ実行され得るか

VSOは、どちらも10単位の依頼を二つの条件で比べる案を出しました。
再発行を検討した時点で、処理済みの数量はともにゼロです。Aでは実行先が取消の確定を
報告しています。Bでは10単位すべてが実行待ちです。Bを再発行すると、元の依頼と
再発行した依頼の両方が実行されるおそれがあります。

議論で焦点になったのは、実行先から得たどの情報を残すかです。元の依頼に、実行先の
状態報告とその識別子、観測時刻、なお実行できる残量を結び付けます。
処理済みの数量しか分からなければ、実行できる残量は未確認とします。この例で試験の実行数は増えません。

#### 10. 2027年まで有効な証明書は2027年の収穫も対象にするか

ある窓口から[証明書の例が2件](2026-12-28-vap-agricultural-labels.md#日本語)届きました。
一方は両年の収穫を明記していました。もう一方は証明書全体が2027年まで有効でも、該当区画の転換期間の記載は2026年で終わっていました。
VSOは、その区画と収穫年をともに対象とする記録が見つかるまで、2027年の収穫の扱いを未確認とする方針を伝えました。
窓口が説明したのは証明書の読み方です。AIの要約にどう反映するかはVSOの判断です。

**異なる二つの経緯から、検証者にまったく同じ記録が届くことはあるでしょうか。**
演習1のDでは計測値と依頼、演習2のC1とC2では送信キューと下書きの対応が欠けていました。
その対応を報告書に具体的に書けば、次の検証者がどの記録を求めればよいか分かります。
