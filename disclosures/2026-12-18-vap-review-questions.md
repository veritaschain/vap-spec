# What can a reviewer establish after a payment response is lost?

**18 December 2026, 08:50 JST** · [日本語](#日本語) · [Enquiry totals][totals]

An app shows that a transfer was approved. The provider changes the balance, but the
response never reaches the app. Can the reviewer tell the customer that the transfer
went through?

The approval record alone leaves the outcome open. In the [local demonstration][pilot],
a read-only lookup returned a signed receipt for the same instruction. The app could
then report the result without sending the transfer again.

## What changed during the test?

VeritasChain Standards Organization (VSO) reran the [demonstration][demo] on 18 December.
The last four steps in `summary.json` use the same payment instruction. The provider’s
counters are cumulative. A reviewer can see these counters in the test output. The app uses the
receipt to establish the outcome.

| Step | Approval check at the original submission | Outcome visible to the app | Payment requests sent | Receipt lookups | Balance changes |
| --- | --- | --- | ---: | ---: | ---: |
| The provider acts and the response is lost | `AUTHORIZED` | `UNKNOWN` | 1 | 0 | 1 |
| The app receives the same instruction with a later revocation record | `AUTHORIZED` | `UNKNOWN` | 1 | 0 | 1 |
| The app verifies the matching provider receipt | `AUTHORIZED` | `SETTLED` | 1 | 1 | 1 |
| The app reads the saved result | `AUTHORIZED` | `SETTLED` | 1 | 1 | 1 |

The second row preserves the original decision. The app did not grant fresh permission
after revocation. In a separate test with a revoked status on the first submission,
the app rejected the instruction and sent zero payment requests.

To reproduce the comparison, follow the [setup instructions][setup] and run the demo
from the repository root. Compare `result.request_digest` in the last four steps with
`decision.request_digest` in `admission-record.json` and `payload.request_digest` in
`provider-receipt.json`. All six values matched in this run. The demo generates fresh
keys for every run.

VSO controlled the keys, identities and test balances. The run used no bank accounts,
real funds or live approval system. It establishes no independent verification of a
person’s approval or a bank settlement.

## What the correspondence covered

Between the [01:21 count][previous] and 08:50 JST, nine institutions sent one staff
reply each. The first five rows below account for the five emails VSO sent in response.
The last two rows cover four more staff replies.

| Topic | What the office explained | VSO’s response or next step |
| --- | --- | --- |
| Payment app review | Staff invited an educational briefing and explained that they could not advise on the draft. | VSO shared the payment example by email and asked whether the discussion could begin in writing. No meeting was booked. |
| Changes during an aviation trial | Staff asked for a more specific aviation example after the holiday break. | VSO outlined a classifier that routes flight test reports for human review. A fuller explanation is for VSO to provide. |
| Insurance claims | The office explained who could submit a formal enquiry and why a concrete case was needed. | VSO confirmed that the example used fictional data. It filed no formal enquiry. |
| Property insurance | Staff pointed to public rating manuals that relate construction type to the wind rating factor. | VSO thanked the team. Identifying the software build used for a particular quote would require a separate record from the insurer. |
| Fraud detection | The office described an optional route for informal technical discussion. | VSO acknowledged the instructions. It submitted no form as part of this exchange. |
| Payment services | A second office could not provide guidance. | VSO recorded the limit of the response. |
| Electricity tariffs | Three offices supplied contact details for questions about seasonal rates, off-peak charging and tariff comparisons. | The contacts alone do not establish which tariffs applied. One was a further response to an earlier question. |

For the aviation example, a reviewer would need to link the report to the run that
handled it. As the [approval test][approval] shows, two builds can share a version
number. The decision record identifies the approval checked. A separate observation
identifies the build that started. The example is hypothetical and uses no flight data.

## How the count changed

| Measure | 01:21 JST | Change | 08:50 JST |
| --- | ---: | ---: | ---: |
| Institutions contacted | 1,026 | 0 | 1,026 |
| Emails sent | 1,099 | +5 | 1,104 |
| Institutions with a staff reply | 48 | +8 | 56 |
| Staff replies | 54 | +9 | 63 |
| Enquiries with an automated or standard administrative notice | 146 | +2 | 148 |
| Awaiting a first reply | 962 | −8 | 954 |
| Awaiting a further reply | 18 | 0 | 18 |
| All enquiries awaiting a reply | 980 | −8 | 972 |

Eight institutions replied for the first time. The payment briefing enquiry moved
to the list awaiting a further reply. The seasonal tariff enquiry left that list.
The aviation team asked VSO to follow up, so VSO has not counted that case as waiting
for the team.

One notice listed general contact options. The other confirmed a referral.
The referral and the subsequent briefing invitation concerned the same enquiry.
Only the invitation counts as a staff reply. No institution reported validating VAP.

VSO prepared this summary with AI assistance. Original messages, contact details and
case references remain private.

---

## 日本語

**2026年12月18日 8時50分（日本時間）時点** · [照会集計][totals-ja]

### 決済の応答が届かなかったとき、何を確認できるか

送金アプリには「承認済み」と表示された。決済事業者は残高を変更したが、応答がアプリに届かなかった。
このとき、利用者に「送金は完了した」と伝えられるだろうか。

承認記録だけでは結果は分からない。[模擬決済][pilot-ja]では、アプリが結果を照会し、
同じ送金指示に対応する署名付き受領証を検証した。送金をやり直さずに結果を確認できた。

### 模擬決済で変わった記録

VeritasChain Standards Organization（VSO）は12月18日に[模擬決済][demo]を再実行した。
以下は `summary.json` の最後の4段階で、送金指示はすべて同じである。
右の3列は模擬事業者側で記録した累計で、試験の出力から確認できる。アプリは受領証で結果を確かめる。

| 段階 | 初回送信時の承認判定 | アプリで確認できた結果 | 決済要求の送信回数 | 受領証の照会回数 | 残高の変更回数 |
| --- | --- | --- | ---: | ---: | ---: |
| 事業者が処理した後に応答が失われた | `AUTHORIZED` | `UNKNOWN` | 1 | 0 | 1 |
| その後の承認取消を示す記録とともに、同じ指示を再度受け付けた | `AUTHORIZED` | `UNKNOWN` | 1 | 0 | 1 |
| 事業者に照会し、指示に対応する受領証を検証した | `AUTHORIZED` | `SETTLED` | 1 | 1 | 1 |
| 保存した結果を読み出した | `AUTHORIZED` | `SETTLED` | 1 | 1 | 1 |

2行目の承認判定は初回の記録である。取消後の再承認は行っていない。
別の試行で初回から取消済みの記録を渡すと、アプリは指示を拒否し、決済要求の送信は0回だった。

再現するには[実行手順][setup-ja]に従い、リポジトリのルートで模擬決済を実行する。
最後の4段階の `result.request_digest` と、`admission-record.json` の `decision.request_digest`、
`provider-receipt.json` の `payload.request_digest` を照合する。今回は6か所の値がすべて一致した。鍵は実行ごとに生成される。

鍵、利用者の設定、架空の残高はすべてVSOが管理した。実際の口座、資金、承認システムは使っていない。
現実の人物による承認や銀行での決済を独立に検証したものではない。

### 照会への回答とVSOの対応

[1時21分の集計][previous]から8時50分までに、9機関の担当者から各1通の返信が届いた。
表の最初の5行はVSOが返信した5件で、最後の2行に残る4機関の回答をまとめた。

| 照会のテーマ | 先方からの回答 | VSOの対応・確認できた範囲 |
| --- | --- | --- |
| 決済アプリの検証 | 仕様案への助言はできないが、職員の学習のため説明を聞きたいとの申し出があった。 | 模擬決済の例を伝え、まずメールで意見交換できるか尋ねた。面談日程は未定。 |
| 航空分野の試験中の変更 | 休暇明けに航空分野との関係を詳しく説明してほしいとの依頼があった。 | 飛行試験報告書を人の確認に回す分類モデルを例に挙げた。詳細の説明はVSO側の課題として残る。 |
| 保険事故の受付 | 正式に照会できる人の範囲と、具体的な事案が必要なことについて案内があった。 | 架空のデータを使った例と伝えた。正式な照会手続きは行っていない。 |
| 住宅保険の料率 | 建物の構造と風災の料率係数の関係を調べるため、公開の料率マニュアルを案内された。 | お礼を伝えた。個別の見積もりで使ったソフトウェアの版を特定するには、保険会社の別の記録が必要になる。 |
| 不正検知 | 非公式な技術対話を申し込む方法を案内された。 | 案内にお礼を伝えた。今回のやり取りでフォームは提出していない。 |
| 決済サービス | 別の機関から、照会内容について助言できないとの回答があった。 | 回答の範囲を記録した。 |
| 電気料金 | 3機関から、季節別料金、時間帯別の充電料金、料金比較に関する問い合わせ先を案内された。 | 窓口の情報だけでは適用料金を特定できない。うち1件は以前の質問への追加回答だった。 |

航空の例では、報告書と、その処理を担当したモデルの実行記録を結び付ける必要がある。
[承認範囲の模擬試験][approval]では、異なる二つのビルドに同じ版番号を付けた。
参照した承認は判定記録で、実際に起動したビルドは別の観測記録で確認できる。
航空の例は仮想のもので、実際の飛行データは使用していない。

### 集計の増減

| 項目 | 1時21分 | 増減 | 8時50分 |
| --- | ---: | ---: | ---: |
| 照会した機関数 | 1,026 | 0 | 1,026 |
| 送信通数 | 1,099 | +5 | 1,104 |
| 担当者から返信があった機関数 | 48 | +8 | 56 |
| 担当者の返信通数 | 54 | +9 | 63 |
| 自動通知や定型の事務連絡が届いた照会件数 | 146 | +2 | 148 |
| 初回返信待ち | 962 | −8 | 954 |
| 続報待ち | 18 | 0 | 18 |
| 回答待ち合計 | 980 | −8 | 972 |

8機関から初めて担当者の返信が届いた。決済アプリの説明に関する照会が続報待ちに加わり、
季節別料金の照会が続報待ちから外れた。航空の件はVSOから改めて説明する段階なので、先方の回答待ちには含めていない。

通知2件の内訳は一般的な窓口案内と転送通知である。転送通知と、その後に担当者から届いた説明の依頼は同じ照会に関するもので、
担当者の返信には説明の依頼だけを数えた。VAPの技術的な妥当性を検証したと報告した機関はない。

VSOはAIの支援を受けて記録をまとめた。メール原文、個別の連絡先、受付番号は非公開としている。

[totals]: 2026-12-16-vap-enquiries.md
[totals-ja]: 2026-12-16-vap-enquiries.md#日本語
[previous]: https://github.com/veritaschain/vap-spec/blob/7772ffa347e4ee0587a38fde5040b496a9ed10f0/disclosures/2026-12-16-vap-enquiries.md
[pilot]: ../experiments/payment-authorization-pilot/README.md#read-the-two-results-separately
[pilot-ja]: ../experiments/payment-authorization-pilot/README-ja.md#決済結果と承認判定を分けて読む
[demo]: ../experiments/payment-authorization-pilot/run_demo.py
[setup]: ../experiments/payment-authorization-pilot/README.md#run-and-inspect
[setup-ja]: ../experiments/payment-authorization-pilot/README-ja.md#実行方法
[approval]: ../experiments/ltep/ca01/first-party-results.md#approval-scope
