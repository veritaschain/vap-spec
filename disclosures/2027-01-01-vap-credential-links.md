# Two valid credentials. Did the firm list this person?

**1 January 2027 · [日本語](#日本語) · [Enquiry results](#enquiry-results)**

An AI summary says that Shop-3 listed Worker-7 in category Blue on 10 May.
The reviewer has two records from Cedar. One covers Worker-7 and the other covers Shop-3.
Both cover Blue on that date. **The link between the two is still unconfirmed.**

A reviewer can publish a narrower sentence immediately. “Both held Blue credentials on 10 May.
The records we reviewed do not show whether Shop-3 listed Worker-7.”

## What would change the answer?

Keep the date in question fixed at **10 May 2031**. Change only what the reviewer could see.
All names, dates and records in this exercise are fictional.

| Case | Evidence available for review | What the reviewer can say about the listing |
| --- | --- | --- |
| 7 | Shop-3 lists Worker-8 (`L2`). Worker-7 appears at Shop-4 (`L3`). | **Unknown.** Neither entry contains the pair in the claim. |
| 10 | By 12 May the reviewer has the two credentials. A listing effective on 10 May has yet to arrive. | **Unknown.** Keep this finding with its original cutoff. |
| 11 | On 16 May the reviewer obtains that listing (`L7`). | **Supported.** Both identifiers and the category appear together for 10 May. |
| 12 | A separate example contains an explicit negative record (`L8`). | **Refuted.** This conclusion requires evidence against the claim. An empty search would leave it unknown. |
| 16 | Two entries support the link (`L1`, `L7`) and one denies it (`L8`). | **Conflict.** Retain all three references and check for corrections. Counting votes would hide the dispute. |

Cases 10 and 11 describe the same file at different review dates. The other rows are separate examples.
The listing alone cannot establish either credential, an employment contract or work performed.

## Reading the public sources

- [Colorado][co] explains which individual licences appear in its digital wallet. A business licence falls outside that display. A reviewer needs a different source to check the business.
- [Nova Scotia][ns] describes different terms for an applicator certificate and a business operator certificate. Record each expiry against its own holder.
- [Western Australia][wa] describes technician licensing and business registration, including owner-operators. Even when one person has both roles, keep the records separate.

These pages prompted questions about what a reader can verify. The fictional issuer and its categories are VSO’s teaching example. They do not reproduce any jurisdiction’s licensing rules.

## Run the review

Use the [worksheet][sheet] to record a finding for each claim before opening the results.
Run the [checker](../experiments/credential-links/check.mjs) from the repository root with Node.js 24. It reads only the local [16 cases](../experiments/credential-links/cases.json).

```sh
node experiments/credential-links/check.mjs
```

Each case selects its own evidence IDs. Match the issuer, category and relevant holder IDs on one row.
The target day must fall on or after `from` and before `until`. The reviewer must have seen the row by `cutoff`.
The checker prints the finding and matching IDs for each claim. It repeats the comparisons with the rows reversed and duplicated, then removes the sources for one claim at a time.

Only cases 1 and 11 support all three claims. In case 3 the listing is supported and both credentials remain unknown.
The [VAP v1.2.0 Draft 3 specification][spec] is unchanged.

## Enquiry results

VSO sent 40 individual enquiries about public pesticide and pest management records to **40 desks in five countries** on 1 January 2027 (Japan time).
The contacts span 30 US states, four Canadian provinces, four Australian states, Ireland and the United Kingdom.
Some departments had previously received questions on other topics.

As of **08:52:48 JST**, eight desks had acknowledged receipt. Two others had sent a closure or delay notice.
Delivery to the remaining 30 was unconfirmed. One UK mailbox directed enquiries to the [official form][uk].
The form confirmation and later reference number belong to that same enquiry. Email verification adds no receipt.

No staff response or technical assessment had arrived for this group. These counts establish neither adoption nor endorsement.

## 日本語

### 個人と事業者の資格が有効なら、両者の関係も分かるか

AIは「5月10日時点で、事業者Shop-3はWorker-7をBlue区分の担当者として名簿に載せていた」と要約しました。
発行元Cedarの資料から、個人と事業者が当日に同じ区分の資格を持っていたことは分かります。
**この2点だけでは、両者が同じ名簿に結び付けて記載されていたかは分かりません。**

現時点で公表できるのは「5月10日時点で両者のBlue区分の資格は有効だった。確認した資料からは、Shop-3の名簿にWorker-7が載っていたかは分からない」という内容です。

### どの資料で判断が変わるか

対象日を**2031年5月10日**に固定し、確認時点までに読めた資料を比較します。人物、事業者、発行元、日付はすべて架空です。

| 例 | 確認した資料 | 名簿への記載についての判断 |
| --- | --- | --- |
| 7 | Shop-3に載っているのはWorker-8（`L2`）。Worker-7が載っているのはShop-4（`L3`）。 | **不明**。対象の組み合わせを示す行がない。 |
| 10 | 5月12日には両者の資格を確認できた。10日付の名簿はまだ入手していない。 | **不明**。この時点の判断を残す。 |
| 11 | 5月16日に10日付の名簿（`L7`）を入手した。 | **裏付けあり**。両者の識別子と区分が同じ行で一致した。 |
| 12 | 別の例では、記載を明示的に否定する資料（`L8`）がある。 | **反証あり**。検索で見つからないだけなら不明のまま。 |
| 16 | 肯定する資料2件（`L1`、`L7`）と否定する資料1件（`L8`）がある。 | **矛盾あり**。3件とも残して訂正履歴を調べる。 |

例10と11は同じ事例を別の日に確認した結果です。ほかの行は独立した事例です。
名簿の記載だけでは、双方の資格の有効性、雇用契約の有無、実際の業務までは確認できません。

### 公開資料を読むときの注意点

- [米国コロラド州][co]の電子証明書画面には個人の資格が表示されます。事業者免許を調べるには別の資料が必要です。
- [カナダのノバスコシア州][ns]では、個人と事業者の証明書で有効期間が異なります。満了日は名義ごとに記録します。
- [オーストラリアの西オーストラリア州][wa]は、技術者免許と事業者登録について説明しています。本人が経営者を兼ねる場合も、二つの記録を分けて確認します。

以上の公開情報を参考に、VSOが検証用の事例を作成しました。各地の免許要件への適合性を判定するものではありません。

### 検証手順

[記入用シート][sheet]に、個人資格、事業者資格、両者を結ぶ名簿の記載について、それぞれ最初の判断と根拠を記入します。
上記のコマンドで[検証プログラム](../experiments/credential-links/check.mjs)を実行すると、[16例](../experiments/credential-links/cases.json)の判定と根拠の資料IDを確認できます。

各例で指定した資料のうち、発行元、区分、対象の識別子が同じ行で一致するものを調べます。
対象日は開始日（`from`）を含み、終了日（`until`）を含みません。資料の入手日（`seen`）が確認基準日（`cutoff`）を過ぎていれば、その時点では使いません。
順序を逆にした場合、資料が重複した場合、一つの判断に関する資料だけを外した場合も検証します。

3点すべてに裏付けがあるのは例1と11です。例3では名簿の記載だけを確認でき、個人と事業者の資格はともに不明です。
[VAP v1.2.0 Draft 3の仕様][spec]に変更はありません。

### 照会結果

2027年1月1日（日本時間）、農薬や防除業務に関する資格と登録の公開情報について、米国30州、カナダ4州、オーストラリア4州、アイルランド、英国の**5か国40窓口**に個別に照会しました。過去に別のテーマで連絡した機関の別部署を含みます。

**日本時間8時52分48秒時点**で、8窓口から受信確認、別の2窓口から休業または回答遅延の通知が届きました。残る30窓口は到達未確認です。
英国の1件はメール窓口の廃止案内を受けて[公式フォーム][uk]から送り直しました。フォームの受信確認と番号通知は同じ照会として扱い、メールアドレスの確認は受付に含めていません。

今回の40件について、担当者からの回答や技術評価はまだ届いていません。照会や自動受付は当局による採用・推奨を示しません。

[co]: https://mycolorado.gov/app-services/digital-pesticide-applicator-license
[ns]: https://novascotia.ca/sns/Paal/nse/paal175.asp
[wa]: https://www.health.wa.gov.au/Articles/N_R/Pest-industry-licensing-and-registration
[uk]: https://www.gov.uk/guidance/contact-defra#contact-form
[sheet]: https://github.com/veritaschain/vap-spec/blob/bc4bef5a91ecfcee2a9375f444f852a3e4317ba0/experiments/decision-and-outcome-worksheet.md
[spec]: https://github.com/veritaschain/vap-spec/blob/bc4bef5a91ecfcee2a9375f444f852a3e4317ba0/spec/v1.2/VAP_Framework_Specification.md
