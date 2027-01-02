# A dam’s impact class changed. Did an inspection find a change too?

**2 January 2027 · [日本語](#日本語) · [Enquiry results](#enquiry-results)**

On 15 January an AI assistant writes, “The latest inspection recorded C2.” It cites a 12 January update to the dam register. **What was actually updated?**

## Check the citation

Here is the entire file for fictional asset X. C1 and C2 are made-up inspection codes with no engineering meaning or implied ranking. All dates are in January 2026.

| Date on record | Record | What the entry describes | Value |
| --- | --- | --- | --- |
| 2 Jan | H1 | Potential impact | Low |
| 5 Jan | I1 | Inspection finding | C1 |
| 12 Jan | H2 | Potential impact | High |
| 20 Jan | I2 | Inspection finding | C2 |

Cover the last row. H2 is the newest entry on 15 January. It answers a question about potential consequences. **I1 is the latest inspection on file**, and it records C1. Uncover the last row. The sentence about C2 now has a supporting citation for a review on 20 January, but the new evidence cannot support the original answer on the 15th.

> **Suggested correction for 15 January**
>
> The impact classification changed to high on 12 January (H2). The latest inspection entry available to me is dated 5 January and records C1 (I1). I cannot establish the asset’s present condition from this file.

The distinction matters even when the impact class is unchanged. Remove both inspection entries and neither code is supported. Add two inspections with different codes on the same latest date and the reviewer needs to resolve the conflict before quoting either one.

## What to preserve

For each claim, retain the asset reference, kind of record, date, original value and source identifier. Save the review cutoff with the answer. If a later source changes the answer, keep both reviews in the [decision and outcome worksheet][sheet].

This example assumes each entry was visible on its record date. Where publication lags or corrections matter, [record when the reviewer saw each version][history] as well. An inspection date alone supplies no finding. A blank code in the newest inspection leaves the question open even if an older code is available.

### Why ask about these fields?

- [Missouri][mo] explains how new development downstream can prompt a review of a classification. That gives a reviewer a reason to check what changed.
- [Colorado’s public search][co] has distinct fields for hazard class, inspection date and condition. Keep their labels with the values when extracting a row.
- [New Zealand’s owner checklist][nz] distinguishes potential impact from the likelihood of failure and the physical state of the dam. [England’s guidance][eng] describes high risk designation and inspections separately.

VSO consulted these sources independently. The labels are local to each system. This [VAP][vap] exercise tests whether a sentence accurately quotes the supplied records. It cannot assess the safety of a structure or establish compliance. It adds no requirements to the specification.

## Reproduce the review

Run the [checker][check] from the repository root with Node.js 20 or later. It needs no network access or packages.

```sh
node experiments/impact-and-condition/check.mjs
node experiments/impact-and-condition/check.mjs experiments/impact-and-condition/cases.json
```

The first command tests **18 cases** in both row orders. It also checks what happens when the impact history varies while the inspection history stays fixed. Each pair of dates allows nine histories (three options per date, including absence). Nine inspection histories × nine impact histories × four cutoffs × two quoted codes gives **648 comparisons**. Changing the impact history changes neither the finding nor its citations in any comparison.

The second command checks the 15 January claim in the [example file][cases]. The result is `{"status":"different","date":"2026-01-05","ids":["I1"],"condition":"C1"}`. In a copy, change only `claim.cutoff` to `2026-01-20` and pass the copy’s path to the checker. The result becomes `{"status":"supported","date":"2026-01-20","ids":["I2"],"condition":"C2"}`.

| Result | What the reviewer can say |
| --- | --- |
| `supported` | The latest applicable inspection records the quoted code. |
| `different` | The latest applicable inspection records another code. |
| `unverified` | No inspection for this asset is available by the cutoff. |
| `incomplete` | A required value is invalid or missing, or an inspection ID is ambiguous. |
| `conflict` | The latest inspections on the same date disagree. |

## Enquiry results

On 2 January 2027 the VeritasChain Standards Organization (VSO) asked **52 offices in eight countries** for public guidance or teaching examples. Questions addressed local terminology, what an entry describes and which date a reader can attribute to it. No site-specific records were requested.

| Country | Offices | Scope |
| --- | ---: | --- |
| United States | 33 | 32 state programmes and the federal inventory team |
| New Zealand | 9 | Regional dam safety authorities |
| Australia | 3 | New South Wales, Queensland and Tasmania |
| United Kingdom | 3 | England, Scotland and Wales |
| Canada, France, Portugal and South Africa | 4 | One programme in each country |

The count includes regulatory programmes, public information services and an inventory team. Some parent agencies have received questions on other subjects. Each programme counts once, even when two automated notices refer to the same enquiry.

At **19:45 JST**, three offices had sent automatic acknowledgements, including one with a reference number. One other office had sent only a holiday notice. Delivery to the remaining 48 was unconfirmed. One mailbox rejected external senders. A replacement message to that agency’s public enquiry service brought the total to 53 sends. No staff assessment, formal acceptance or endorsement had been confirmed.

## 日本語

### 影響区分が変わった日、点検結果も変わったのか

1月15日、AIが「最新の点検結果はC2です」と説明し、12日の更新を根拠として示しました。まず、12日に何が更新されたのかを確認します。

架空の施設Xについて、2026年1月に次の4件が記録されました。C1とC2は比較用に作った記号で、工学的な意味や優劣はありません。

| 日付 | 出典 | 記録の種類 | 記載値 |
| --- | --- | --- | --- |
| 1月2日 | H1 | 万一の場合に想定される影響 | 低 |
| 1月5日 | I1 | 点検結果 | C1 |
| 1月12日 | H2 | 万一の場合に想定される影響 | 高 |
| 1月20日 | I2 | 点検結果 | C2 |

**15日時点で引用できる最新の点検結果は、5日のI1に記載されたC1です。** 12日のH2から読み取れるのは影響区分の変更です。C2を裏付けるI2が登場するのは20日で、15日の説明の根拠には使えません。

確認者は「12日に影響区分が『高』に変更された。15日までに確認できる最新の点検記録は5日のC1で、現在の設備状態はこの資料から判断できない」と書けます。20日にはI2を引用した新しい確認結果を残し、15日の記録も保存します。

[米国ミズーリ州][mo]は下流の開発が区分の見直しにつながる場合を説明しています。[コロラド州の検索画面][co]には区分、点検日、状態に別々の項目があります。[ニュージーランドの案内][nz]も、想定される影響と施設の状態を区別しています。制度ごとに用語と分類方法が異なるため、元の項目名、日付、値、出典を一緒に残します。

### 手元で確認する方法

上のコマンドで[検証プログラム][check]を実行できます。[検証データ][cases]をコピーし、`claim.cutoff` を `2026-01-15` から `2026-01-20` に変更して読み込むと、判定が `different`（記載値はC1）から `supported`（記載値はC2）に変わります。

点検記録がなければ確認を保留し、最新の点検記録が同日に複数あり値が食い違えば不一致を示します。18例を行の順序を変えて再確認し、影響区分の履歴9通り、点検履歴9通り、基準日4通り、引用する値2通りの計648通りを比較しました。影響区分の履歴だけを変えた場合、点検結果についての判定と引用元はすべて同じでした。

この例では記録日から内容を参照できると仮定しています。公開が遅れる場合や訂正がある場合は、[実際にその版を確認した時点][history]も記録します。この教材の目的はAIによる引用の検証であり、個別施設の安全性を判定するものではありません。

### 照会状況

2027年1月2日、8か国の規制当局や関連する公的窓口など52窓口に、公開資料や説明例を照会しました。米国33、ニュージーランド9、オーストラリアと英国が各3、カナダ、フランス、ポルトガル、南アフリカが各1です。過去に別のテーマで連絡した機関の担当部署も含みます。

同日19:45（日本時間）時点で、3窓口から自動受信確認があり、うち1件に照会番号が付きました。別の1窓口からは休業の自動案内だけが届き、残る48件は到達未確認です。外部からのメールを受け付けない宛先が1件あり、同じ機関の一般相談窓口に送り直したため、送信は計53通です。担当者の技術評価、正式受理、支持はいずれも確認していません。

[vap]: ../spec/v1.2/VAP_Framework_Specification.md
[sheet]: ../experiments/decision-and-outcome-worksheet.md
[cases]: ../experiments/impact-and-condition/cases.json
[check]: ../experiments/impact-and-condition/check.mjs
[history]: ./2027-01-02-vap-coverage-history.md
[mo]: https://dnr.mo.gov/land-geology/dams-reservoirs/types
[co]: https://dwr.state.co.us/Tools/DamSafety/Dams
[nz]: https://www.building.govt.nz/assets/Uploads/managing-buildings/building-safety/checklist-for-dam-owners-potential-impact-classification-assessment.pdf#page=5
[eng]: https://www.gov.uk/guidance/reservoirs-how-to-manage-your-large-raised-reservoir
