# Which tariff sheet applied on the day of service?

[日本語](#日本語) · [Run the example](#run-the-example) · [Enquiry results](#enquiry-results)

Suppose an AI assistant reads a November approval letter and applies a new rate to electricity used in December. Which date in the letter would reveal the error?

## Four dates in one public letter

The [Regulatory Commission of Alaska letter for TA331-13, page 1](https://rca.alaska.gov/rcaweb/viewfile.aspx?id=9518e1a9-e061-4a03-a9f3-60deda7d5837#page=1) identifies five Golden Valley Electric Association sheets, numbered 33, 34, 35.1, 35.3 and 35.5.

| Event | Date | What it establishes |
| --- | --- | --- |
| Utility filed TA331-13 | 2019-09-30 | The utility requested a change. |
| Commission approved the sheets | 2019-11-07 | The commission made its decision. |
| Commission dated the letter | 2019-11-08 | This identifies the document. The date a reviewer first saw it is a separate fact. |
| Five sheets took effect | 2020-01-01 | The letter gives this start date for the listed sheets. |

For service on 2019-12-15 the letter rules out using the new sheets on that basis. **It does not identify the previous applicable revision.** Ask for the earlier sheet and any orders affecting it. If a bill spans the change, look for the rule governing that billing period before allocating usage.

Two other archives show why a general rule such as “pick the latest document” can fail.

- [Michigan’s rate book directory](https://www.michigan.gov/mpsc/consumer/electricity/data-price/electric-rate-books) warns of a lag between an order and its appearance in the rate book. Keep the order and the version of the book actually consulted.
- [Himachal Pradesh’s distribution index](https://hperc.org/order_type/distribution/) lists a domestic tariff revision dated 5 July 2022 with a 1 July start. Keep both dates. The small exercise below excludes starts before the action date and cannot decide this example.

## Replay one review with new evidence

This is a fictional exercise for the [VAP decision and outcome worksheet](https://github.com/veritaschain/vap-spec/blob/224518ebc19852a07d2b769d19adc2b3a93edbc6/experiments/decision-and-outcome-worksheet.md). The task is to explain which revision the records available to a reviewer supported for **12 May 2032**. The utility, schedule and sheet stay fixed.

| Record | Action | Requested or effective start | First seen by reviewer |
| --- | --- | --- | --- |
| A1 | A approved on 22 March | 1 April, effective | 24 March |
| F2 | B filed on 7 April | 1 May, requested | 7 April |
| A2 | B approved on 20 April, explicitly replacing A | 10 May, effective | 16 May |

| Case | Evidence cutoff | What the reviewer can say |
| --- | --- | --- |
| 4 | 14 May | A1 supports A. F2 shows a request. A2 is still unavailable. |
| 5 | 16 May | A2 shows that B replaced A from 10 May. B now has support for the same service date. |

Preserve both findings. A review log should link the second finding to the first and name A2 as the reason for changing it. Backdating the evidence to 20 April would make it impossible to explain the original answer.

For a real review, keep a source link, page or sheet number, revision, action date, requested start, actual start, first observation and any explicit replacement or cancellation. Record the service date and review cutoff with the finding. A later retrieval can change the finding even if the underlying decision never changed.

## Run the example

From the repository root with Node.js 20 or later, run the following command. The [checker](../experiments/tariff-timeline/check.mjs) reads [fictional records and expected results](../experiments/tariff-timeline/cases.json) locally. The exercise runs offline using only Node.js.

```sh
node experiments/tariff-timeline/check.mjs
```

The checker selects records for the same issuer, utility, schedule and sheet that were visible by the cutoff. A filing alone cannot activate a revision. An approval counts from its effective date, inclusive. A cancellation or replacement ends only the named revision. In this exercise identifiers are unique within a sheet and canceling a replacement does not revive its predecessor.

| Result | Cases | Interpretation within this exercise |
| --- | ---: | --- |
| `supported` | 10 | One revision remains. Its supporting records still need to be checked for completeness. |
| `unknown` | 4 | No available approval remains in force under these rules. Seek more evidence. |
| `conflict` | 2 | Multiple revisions remain. Do not break a tie by publication date. |

All 16 cases check both the finding and the evidence trace. Each is repeated with the IDs reversed, duplicated and stripped of records first seen after the cutoff. The checker does not calculate charges or model proration, stays, retroactivity or local legal precedence. It adds no requirements to the [VAP framework](https://github.com/veritaschain/vap-spec/blob/224518ebc19852a07d2b769d19adc2b3a93edbc6/spec/v1.2/VAP_Framework_Specification.md).

## Enquiry results

On 1 January 2027 VSO asked for public examples and archive search instructions. Questions covered partial replacements, corrections, prices spanning a billing cycle and the difference between a proposed date and an operative date. The sources above are independently published records.

| Location | Enquiries |
| --- | ---: |
| United States, 18 state contacts and one federal contact | 19 |
| India, seven state commissions and one joint commission | 8 |
| Canada, two provincial contacts | 2 |
| Great Britain, Ofgem | 1 |
| Singapore | 1 |
| **Total** | **31** |

As of 14:14:57 JST, one published address had rejected the message. A replacement contact at the same authority returned an absence notice. That makes 32 sent messages for 31 enquiries. Some offices belong to institutions contacted on other subjects.

- Three offices acknowledged receipt automatically. One issued a tracking number and sent a second notice on the same request.
- Two other offices sent only absence or delay notices, including the replacement contact.
- For the other 26, delivery remains unconfirmed. No substantive reply, technical assessment or formal acceptance has been established.

These figures count enquiries. They do not measure adoption or endorsement. Addresses, correspondence and tracking details remain private.

## 日本語

### 電気を使った日に、どの料金表が適用されたか

AIが11月の承認通知を読み、12月の使用分に新料金を当てはめたとします。[アラスカ州の公開書簡 TA331-13 の1ページ目](https://rca.alaska.gov/rcaweb/viewfile.aspx?id=9518e1a9-e061-4a03-a9f3-60deda7d5837#page=1)で、この判断を検証できます。

| 出来事 | 日付 |
| --- | --- |
| 事業者が改定案を提出 | 2019年9月30日 |
| 委員会が5枚の料金表を承認 | 2019年11月7日 |
| 通知書の日付 | 2019年11月8日 |
| 対象の5枚に新料金を適用開始 | 2020年1月1日 |

2019年12月15日の使用分に、この書簡を根拠に新料金を当てはめることはできません。**当時の旧料金がいくらだったかも、この書簡だけでは確定できません。** 旧版とその後の変更記録を確認します。請求期間が改定日をまたぐ場合は、使用量をどう分けるかを定めた資料も必要です。

[ミシガン州の料金表一覧](https://www.michigan.gov/mpsc/consumer/electricity/data-price/electric-rate-books)には、最近の決定がまだ料金表に反映されていない場合があると記載されています。[インドのヒマーチャル・プラデーシュ州の一覧](https://hperc.org/order_type/distribution/)には、2022年7月5日付で7月1日から適用される家庭向け改定が掲載されています。決定日、適用日、確認者が資料を初めて見た日をそれぞれ残す理由です。

### 後から届いた証拠で再検証する

[検証用ワークシート](https://github.com/veritaschain/vap-spec/blob/224518ebc19852a07d2b769d19adc2b3a93edbc6/experiments/decision-and-outcome-worksheet.md)に沿った架空の例です。対象を2032年5月12日の使用分に固定し、証拠を確認できた時点だけを変えます。

| 確認した日 | 判断と根拠 |
| --- | --- |
| 5月14日 | 4月1日から有効なAの承認記録がある。Bは5月1日の開始を希望して申請された段階までしか確認できず、Aが残る。 |
| 5月16日 | Bを4月20日に承認し、5月10日からAに代えて適用する記録を初めて確認した。同じ使用日について、今度はBが残る。 |

最初の記録を保存し、2回目の判定には追加資料の識別子 `A2` と前回の判定への参照を残します。承認日に資料を入手していたと扱うと、最初の判断を再現できません。

[架空の16例](../experiments/tariff-timeline/cases.json)と[検証コード](../experiments/tariff-timeline/check.mjs)は、発行主体、事業者、料金区分、シートが一致する資料だけを使います。取消や差し替えは明示された版にだけ適用します。候補が1つに絞れた例が10件、根拠が不足した例が4件、複数の版が競合した例が2件でした。資料の順序や重複、確認時点より後に入手した資料の有無で結果が変わらないことも検証します。

Node.js 20以降でリポジトリのルートから `node experiments/tariff-timeline/check.mjs` を実行できます。実際の請求額、日割り、効力の停止、決定日より前にさかのぼる適用、現地の法的優先順位は扱いません。VAPの仕様変更はありません。

### 照会の集計

2027年1月1日 14:14:57（日本時間）時点で、米国19、インド8、カナダ2、英国1、シンガポール1の計31窓口に、公開事例や記録の探し方を照会しました。別のテーマで過去に連絡した機関の別部署を含みます。宛先不明が1件あり、同じ機関の別担当へ送ったため送信は計32通です。

自動受信確認は3窓口で、うち1窓口では受付番号が発行されました。振替先を含む2窓口は不在・遅延の案内のみで、残る26窓口は到達未確認です。担当者の実質回答、技術評価、正式受理、採用は確認されていません。公開資料と照会結果を分け、メール本文や個人名、受付番号は掲載していません。
