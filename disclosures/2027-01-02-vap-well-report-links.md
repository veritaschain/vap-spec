# Two reports at one map point. How many wells?

**2 January 2027 · [日本語](#日本語) · [Enquiry results](#enquiry-results)**

An AI inventory combines two construction reports. Both show the same map point and a depth of 42 metres. Can the reviewer remove one as a duplicate?

**Keep both reports. The number of wells is still unknown.** In this fictional example, a site inventory later identifies two wells. A third report, for an alteration to 55 metres, belongs to the first well.

| Report | Map point | Reported depth | Evidence available by review 3 |
| --- | --- | ---: | --- |
| R1 · construction | Grid-4 | 42 m | The site inventory distinguishes this well from R2. |
| R2 · construction | Grid-4 | 42 m | This well shares a map point with R1. |
| R3 · alteration | Grid-4 | 55 m | The alteration record identifies the original well in R1. |

At review 3, a defensible summary is **“Three reports describe two wells. R3 updates the history of the well in R1.”** Preserve the earlier uncertainty with the evidence available then.

## What the public records tell us

- [California’s catalogue][ca] describes missing and duplicate entries. Many reports share the centre point of a survey section. The catalogue directs readers to the original reports for verification.
- [Oregon’s reporting guide][or] distinguishes a report number from the label assigned to a well. One well can have several reports.
- [Alberta’s database guide][ab] describes the reverse problem. When staff cannot confirm that reports concern one well, they can assign separate identifiers. Different identifiers alone can leave the question open.
- [Southland’s groundwater layer][nz] includes both proposed and existing bores. Before counting completed wells, check which events each record documents.

VSO reviewed these sources independently. The rules below are assumptions for a training exercise. Each jurisdiction has its own records and terminology.

## Try a change of evidence

Use the [18 fictional cases](../experiments/well-report-links/cases.json). Pick a pair and a review number. The field `seen` marks the first review at which a link was available. Each link records an explicit finding about two reports. Neither the map point nor depth creates a link.

| Case | Reports · review | Finding | Why |
| --- | --- | --- | --- |
| 1 → 4 | R1 and R2 · 1 → 3 | unknown → distinct | The site inventory (B) becomes available at review 3. |
| 5 | R2 and R3 · 3 | distinct | A links R3 to R1. B distinguishes R1 from R2. |
| 8 | R1 and R5 · 4 | unknown | Both differ from R2. They could still refer to one well or to two. |
| 11 → 12 | R2 and R6, then R5 and R6 · 5 | same, then distinct | The closure entry (E) concerns the original well R2. The replacement record (D) distinguishes R5. |
| 7 → 14 → 15 | R1 and R4 · 4 → 6 → 7 | same → conflict → conflict | A and C link the reports. F disputes the link. G repeats the first view without resolving the dispute. |
| 17 | R5 and R6 · 7 | distinct | The disputed group does not include either of these reports. D and E still support the finding. |

An analyst who marks the replacement R5 as closed has transferred the status of the wrong well. Ask the analyst to cite the full path from the closure entry to the well they are describing.

### Run locally

From the repository root, run the [checker](../experiments/well-report-links/check.mjs) with Node.js. It uses only the local fixture and built-in modules.

```sh
node experiments/well-report-links/check.mjs
```

Selected output gives the case, pair, review number, finding and supporting link IDs.

```text
8 R1/R5 at 4 ["unknown",[]]
12 R5/R6 at 5 ["distinct",["D","E"]]
15 R1/R4 at 7 ["conflict",["A","C","F","G"]]
```

The checker groups reports through explicit same-well links. One recorded distinction between groups can support a finding of separate wells. A contradiction inside either group blocks the comparison and returns the disputed evidence for review. The tests reverse both input and query order, exclude later evidence and remove all links.

The checker assumes the input findings have already been extracted. It does not verify source authenticity, estimate a region’s well count or assess the condition of a well. Use the [decision worksheet](../experiments/decision-and-outcome-worksheet.md) to preserve a first answer and its later correction. This exercise adds no requirements to [VAP v1.2 Draft 3](../spec/v1.2/VAP_Framework_Specification.md).

## Enquiry results

On 2 January 2027, VeritasChain Standards Organization (VSO) asked public offices for existing guides, examples or blank forms. The enquiries covered well records, permits, data portals and driller credentials.

| Destination | Enquiries |
| --- | ---: |
| United States · 30 states and the District of Columbia | 33 |
| Canada · 6 provinces | 6 |
| Australia · 3 states | 3 |
| New Zealand · 3 regions | 3 |
| **Total** | **45** |

At **17:06:54 JST**, 47 messages had been sent for 45 enquiries. One original address rejected external mail. One of six automatic replies directed the enquiry to a different office. Both enquiries were sent to alternative official contacts and counted once each. Five current routes had automatic replies. Delivery to the other 40, including both new routes, remained unconfirmed.

The figures count enquiries to specialist offices, including some at institutions previously contacted on other topics. No substantive reply, technical assessment or formal acceptance had been observed.

## 日本語

### 地図上の同じ地点に報告書が2件。井戸は何本か

井戸の完成報告書が2件あり、地図上の位置も深さ42メートルという記載も一致しています。AIは重複とみなして1件にまとめました。この段階では**両方の報告書を残し、本数は未確定**とします。

架空の例で、資料が増えるたびに判断を見直します。

| 確認時点 | 読める資料 | 判断 |
| --- | --- | --- |
| 第1回 | 完成報告書R1とR2。位置と深さが同じ | 井戸が同じかどうかは不明。 |
| 第2回 | 深さ55メートルへの改修記録R3が、R1の井戸を明記（A） | R1とR3は同じ井戸。R2との関係は不明。 |
| 第3回 | 現地の一覧がR1とR2を別々の井戸として記載（B） | **報告書3件、井戸2本。** R3はR1の井戸の改修履歴。 |

初回の判断と当時の根拠も残します。後から入手した一覧を、最初から読めたかのように扱うと、いつ本数を確定できたのか分からなくなります。

### 公開資料から分かること

[カリフォルニア州][ca]のデータでは、多くの報告書が測量区画の中心に位置づけられています。[オレゴン州][or]では1本の井戸に複数の報告書番号が付くことがあります。[カナダのアルバータ州][ab]では同じ井戸と確認できない記録に別々の識別子が付く場合もあります。番号の違いだけでは別の井戸と断定できません。[ニュージーランドのサウスランド地方][nz]の地図には計画中と既存の井戸の両方が含まれます。

これらはVSOが独自に確認した公開資料です。以下の照合方法は研修用の仮定で、各地域の行政手続を定めるものではありません。

### 交換前の井戸と新しい井戸を取り違えないために

[架空の18例](../experiments/well-report-links/cases.json)のうち例12では、廃止記録R6が示すのは旧井戸R2です（E）。交換記録はR2と新しい井戸R5を区別しています（D）。新しい井戸まで「廃止」としたAIの要約は、どの井戸が対象かを取り違えています。

- **例8**　R1もR5もR2とは別ですが、R1とR5が同じかどうかは不明です。
- **例7・14・15**　R1とR4を結ぶ資料A・Cに対し、後から資料Fが異なる内容を示します。資料Gが元の説明を繰り返しても、矛盾は残ります。
- **例17**　この矛盾はR5とR6の照合には影響しません。別のグループについてはD・Eから判断できます。

リポジトリのルートで `node experiments/well-report-links/check.mjs` を実行します。[検証プログラム](../experiments/well-report-links/check.mjs)は `seen` で根拠が初めて使えた時点を区別し、判定と根拠の識別子を返します。入力順や比較する左右を逆にした場合、後から届く資料を除いた場合、すべての関連付けを外した場合も確認します。外部通信や追加パッケージは不要です。

検証対象は入力済みの記録間の関係です。原資料の真正性、地域全体の井戸の本数、井戸の状態は判定しません。[確認シート](../experiments/decision-and-outcome-worksheet.md)に当初の判断と訂正を残せます。[VAP v1.2 草案第3版](../spec/v1.2/VAP_Framework_Specification.md)の要件に変更はありません。

### 照会状況

2027年1月2日、米国30州とワシントンD.C.の33窓口、カナダ6州、オーストラリア3州、ニュージーランド3地方の計45窓口に、公開例や記入前の様式を照会しました。以前に別のテーマで連絡した機関の専門部署も含みます。

日本時間同日**17:06:54**時点で送信は47通です。外部メールを拒否された1件と、自動返信で別窓口を案内された1件を、それぞれ別の公式宛先に送りました。照会件数は重複を除いた45件です。自動返信は案内元を含め6件、現在の照会先に限ると5件です。代替窓口2件を含む40件は到達未確認です。担当者の実質回答、技術評価、正式受理はいずれも確認していません。

[ca]: https://data.ca.gov/%40california-department-of-water-resources/well-completion-reports
[or]: https://www.oregon.gov/owrd/programs/gwwl/wcc/pages/aboutwellreports.aspx
[ab]: https://groundwater.alberta.ca/WaterWells/d/
[nz]: https://maps.es.govt.nz/server/rest/services/Public/Groundwater/MapServer/7/iteminfo
