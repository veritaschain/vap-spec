# Does a low score explain why a case was closed?

**20 December 2026** · [日本語](#日本語)

Suppose an AI system assigns a case a low priority. The case closes.
A reviewer later concludes that it needed urgent attention. Did the low
score cause the closure?

Look for three records linked to the same case.

- **Original decision.** What input did the system see, which model or rule
  version did it use and what score did it produce at the time?
- **Action.** Which process or person closed the case? Does the action
  record identify the decision or rule that triggered the closure?
- **Later review.** What did the reviewer find, when and on what evidence?
  Keep that finding alongside the original score.

If the action record is missing, the score alone leaves the cause open.
Check which systems and time intervals the records cover before drawing a
conclusion from that gap. Rerunning the model today cannot recover an unrecorded action.

## Can intact records leave a gap?

In these two [published synthetic cases][results], the
[experimental verifier][verifier] confirmed the integrity of the supplied
records. Only the first delivery included every record in the original set.

| Case | What the reviewer received | Integrity | Delivery against the original commitment (INT-008) |
| --- | --- | --- | --- |
| 01 | All 1,000 records | `verified` | `verified` |
| 02 | 100 records missing after the commitment | `verified` | `failed` |

The comparison can expose a delivery gap within the committed set. It cannot
tell whether the source recorded every event or whether a score was correct.
The two cases test record delivery. The closure example above is hypothetical.

## Correspondence

VeritasChain Standards Organization (VSO) sent two initial messages to editors.
One explained the scope of the [VAP draft][vap] and awaits a reply. The other
offered technical comment on comparing a recorded decision with a later human review.

One automatic reply arrived for the second message. An editor then requested a sample.
VSO asked about the format. In a second reply, the editor confirmed that an
existing sample would be suitable. In its second follow-up, VSO thanked the
editor and said it was checking whether it had a sample it could share.
VSO has sent no sample. Neither reply from the editor included a technical
assessment of VAP or a decision to publish.

Both exchanges fall outside the two [December enquiry counts][counts].

---

## 日本語

### 低いスコアが案件の終了理由だったのか

AIがある案件の優先度を低いと判定し、その後、案件が終了したとする。
後日、担当者が内容を見直し、緊急対応が必要だったと判断した。
最初のスコアが理由で案件が終了したのだろうか。

同じ案件にひも付く三つの記録を確認する。

- **当初の判断**　どの入力を受け取り、どの版のモデルやルールを使って、当時どのスコアを出したか。
- **実際の処理**　案件を終了したのは自動処理か、担当者か。処理記録から、終了のきっかけとなった判断やルールを特定できるか。
- **事後の検討**　担当者はいつ、どの証拠をもとに、どう判断したか。当初のスコアと併せて残す。

処理記録が欠けていれば、スコアだけでは終了理由を特定できない。
記録がないことから結論を出す前に、どのシステムのどの時間帯を記録したかを確かめる。
今モデルを再実行しても、記録に残っていない当時の処理を復元することはできない。

### 受け取った記録の整合性を確認できても、抜けはあり得るか

[実験用の検証プログラム][verifier]の[公開済み模擬試験結果][results]では、
次の2件で受け取った記録の整合性について同じ判定が出ている。

| 事例 | 受け取った記録 | 整合性 | 事前に確定した記録がすべて届いたか（INT-008） |
| --- | --- | --- | --- |
| 01 | 1,000件すべて | `verified` | `verified` |
| 02 | 記録の範囲を確定した後に100件が欠落 | `verified` | `failed` |

事前に確定した記録がすべて届いたのは事例01だけだった。
発生したすべての事象を記録元が残したか、スコアが正しかったかは分からない。
模擬試験の2件は記録の配信を扱ったものだ。冒頭の案件終了の例は説明用に設定した。

### 連絡状況

VeritasChain Standards Organization（VSO）は編集者向けに初回のメールを2通送った。
[VAP草案][vap]が扱う範囲を説明した1通は返信待ちである。もう1通では、当初の判断記録と
人による事後の検討を比較する際の技術的な解説を申し出た。

後者には自動返信が1通届き、その後、編集担当者から見本の依頼が1通届いた。
VSOが形式を尋ねるメールを1通送ったところ、編集担当者からの2通目の返信で、既存の見本でよいと分かった。
VSOは2通目の返信でお礼を伝え、共有できる見本があるか確認中と回答した。見本はまだ送っていない。
担当者からの返信2通に、VAPの技術評価や掲載決定の連絡はなかった。

いずれのやり取りも[12月の二つの照会集計][counts-ja]には含めていない。

[vap]: ../README.md#what-is-vap
[results]: ../experiments/declared-scope-verifier/results/summary.json
[verifier]: ../experiments/declared-scope-verifier/README.md
[counts]: 2026-12-16-vap-enquiries.md#how-to-read-the-figures
[counts-ja]: 2026-12-16-vap-enquiries.md#照会を始めた日ごとの集計
