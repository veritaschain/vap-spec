# Every three fields match. Does the laboratory list all four together?

**2 January 2027 · [日本語](#日本語) · [Enquiry results](#enquiry-results)**

An AI assistant recommends the **East** site for a **drinking water** sample. It says the site lists **nitrate** by **M1**. Can a reviewer cite the entry that supports this recommendation?

## Try it with four entries

This fictional extract comes from edition `v2` of one laboratory’s scope. M1 and M2 are invented method identifiers. Each row represents one complete entry after resolving headings and footnotes.

| Entry | Site | Sample | Parameter | Method |
| --- | --- | --- | --- | --- |
| A | West | drinking water | nitrate | M1 |
| B | East | wastewater | nitrate | M1 |
| C | East | drinking water | nitrite | M1 |
| D | East | drinking water | nitrate | M2 |

Try checking any three fields at a time. All four searches succeed.

- Ignore the **site** and A fits, at West.
- Ignore the **sample** and B fits, for wastewater.
- Ignore the **parameter** and C fits, for nitrite.
- Ignore the **method** and D fits, using M2.

**None of these entries supports the full claim.** A search that returns four plausible citations can still leave a reviewer without a single supporting entry. The extract also cannot establish what the laboratory is authorised to do outside these rows.

> **Suggested finding.** I could verify M2 for nitrate in drinking water at East in entry D. The requested M1 combination remains unverified. Please identify its scope entry before relying on the recommendation.

## Record what would change the finding

Save the claim, edition, entry reference and four fields together. In practice, retain the original table location and any headings, site restrictions or footnotes needed to interpret it. A logical entry may span several printed lines. If a qualifier is unresolved, leave the claim open.

Now add **E** with the exact four requested values. An E in `v1` leaves the finding about `v2` unchanged. An E in `v2` supplies the missing reference. Record the new finding separately so a reviewer can still see why the initial answer was unsupported.

This is an optional teaching example for the [Verifiable AI Provenance Framework][vap]. The [review worksheet][sheet] separates the first decision from later evidence. The example does not change VAP requirements or determine accreditation, method suitability, legal compliance or water safety.

### Why use these fields?

[California’s guidance][ca] describes the combinations that define a field of accreditation. [Alaska’s tables][ak] place the method, reference, analyte and status together. [Vermont’s group marker][vt] depends on coverage of every contaminant in the group. A missing marker alone cannot settle the status of one member. [Ireland’s testing templates][ie] illustrate how accreditation scopes are documented. VSO reviewed these public materials independently.

## Reproduce the check

From the repository root, run with Node.js. No network connection or additional packages are required.

```sh
node experiments/laboratory-scope/check.mjs
node experiments/laboratory-scope/check.mjs experiments/laboratory-scope/cases.json
```

The first command runs [20 cases][cases] in both row orders. Selected output follows.

```text
1 ["split",["A","B","C","D"]] All four triples, no single entry
2 ["listed",["E"]] One new entry supports the claim
9 ["split",["A","B","C","D"]] Exact entry only in the earlier edition
Checked 65,536 tables. In 2,048, every triple matches but the full entry is absent.
```

With two values per field there are 16 distinct possible entries. The [checker][check] tries every subset. For this particular error, the target must be absent and its four one-field alternatives present. The other 11 entries can vary freely, giving 2¹¹ = 2,048 tables. This is a count of synthetic possibilities. It says nothing about the frequency of errors in published registers.

The second command checks only the top-level `claim` and `rows`. Copy the JSON to a local file and change D’s method to M1. The result changes from `split` to `["listed",["D"]]`. Use resolved, comparable labels and a single source per file. The checker uses exact string comparisons.

| Result | Meaning within this input |
| --- | --- |
| `listed` | One or more complete entries support the claim in the specified edition. |
| `split` | Each triple matches separately. The references are ordered by the field omitted, from site through method. |
| `unverified` | The available entries establish neither of the patterns above. |
| `incomplete` | The claim lacks an edition or a required field. |
| `conflict` | A reference in the selected edition has inconsistent contents. Resolve it before relying on the table. |

## Enquiry results

On 2 January 2027, VSO asked **46 programme offices in 15 countries and territories** for existing public guidance or examples. The questions concerned how to read scopes and avoid combining unrelated entries. The offices include laboratory regulators, water quality programmes and designated accreditation bodies.

| Destination | Enquiries |
| --- | ---: |
| United States, covering 30 states including two distinct programmes in Missouri and a federal office serving Wyoming | 31 |
| Canada, Ontario and Québec | 2 |
| Belgium, Estonia, Finland, Iceland, Ireland, Latvia, Malta and Slovenia | 8 |
| Hong Kong, Kenya, Malaysia, New Zealand and South Africa | 5 |

As of **17:45 JST**, four offices had returned automated acknowledgements. Delivery to the other 42 remained unconfirmed. Three delivery failures and one inactive mailbox notice led to four replacement messages, for 50 sends in total. Each enquiry is counted once. No staff assessment, formal acceptance or endorsement had been established. Some parent agencies have received enquiries on other topics.

## 日本語

### どの3項目も一致するのに、4項目がそろわない

AIが「東事業所では飲料水の硝酸イオンをM1法で検査できる」と案内しました。次の架空の認定範囲表（第2版）で、この案内を裏付ける記載を探してみてください。M1とM2は架空の測定方法です。

| 記載 | 事業所 | 試料 | 検査項目 | 測定方法 |
| --- | --- | --- | --- | --- |
| A | 西 | 飲料水 | 硝酸イオン | M1 |
| B | 東 | 排水 | 硝酸イオン | M1 |
| C | 東 | 飲料水 | 亜硝酸イオン | M1 |
| D | 東 | 飲料水 | 硝酸イオン | M2 |

Aは事業所、Bは試料、Cは検査項目、Dは測定方法だけが違います。どの3項目を選んでも一致する行が見つかります。**4項目を同時に裏付ける記載はありません。**

> **記録例**　東事業所で飲料水の硝酸イオンについて確認できたのは、DにあるM2法です。依頼されたM1法の組み合わせは未確認です。利用を決める前に、該当する記載を確認してください。

この抜粋だけで、認定範囲外だとも断定できません。たとえば、一致する記載Eが第1版に見つかっても、第2版についての判断は変わりません。第2版でEを確認できたら、最初の判断を残し、根拠とともに追記します。

### 何を一緒に記録するか

[VAP][vap]の教材として、AIの主張、資料の版、記載箇所、4項目を一緒に残す方法を提案しました。表の見出しや脚注が複数行に及ぶ場合は、適用先が分かる箇所も保存します。条件のかかる範囲が不明なときは判断を保留します。

[カリフォルニア州の説明][ca]と[アラスカ州の一覧][ak]は、検査項目と測定方法などの対応を読み取る参考になります。[バーモント州の説明][vt]では、グループ全体を網羅した場合に印が付きます。印がないだけでは個々の項目の扱いは分かりません。[アイルランドの様式][ie]も参考にしました。

[実行手順](#reproduce-the-check)の1行目で[20例][cases]と、各項目が2通りの場合に作れる全65,536表を検証します。3項目ずつなら一致しても4項目がそろわない表は2,048通りです。これは合成データの組み合わせ数です。実社会での誤りの発生率は推定できません。

2行目で基本例だけを検証できます。JSONを複製し、Dの測定方法をM1に変えて実行すると、Dが根拠として表示されます。[検証コード][check]は入力した文字列の一致を調べます。認定の有効性、測定の適否、法令適合性や水の安全性を判定する機能はありません。VAPの仕様要件に変更はありません。

### 照会状況

2027年1月2日、**15の国・地域の46窓口**に公開資料や記載例を照会しました。米国は30州を対象とする31窓口、カナダは2州の2窓口、欧州は8窓口、その他の地域は5窓口です。過去に別のテーマで連絡した機関の専門部署も含みます。

日本時間17時45分時点で、4窓口から自動受信確認が届き、42窓口は到達未確認です。不達3通と旧窓口の停止案内1通に対応し、宛先を変更した4通を含めて計50通を送信しました。担当者による技術評価、正式受理、推奨はいずれも確認していません。

[vap]: https://github.com/veritaschain/vap-spec/blob/9b9c0ca216437d37940535d8e9f21b0a81216cc2/spec/v1.2/VAP_Framework_Specification.md
[sheet]: https://github.com/veritaschain/vap-spec/blob/9b9c0ca216437d37940535d8e9f21b0a81216cc2/experiments/decision-and-outcome-worksheet.md
[check]: ../experiments/laboratory-scope/check.mjs
[cases]: ../experiments/laboratory-scope/cases.json
[ca]: https://www.waterboards.ca.gov/drinking_water/certlic/labs/docs/fot_to_foa.pdf#page=1
[ak]: https://dec.alaska.gov/eh/lab/chem-lab-cert-status/
[vt]: https://dec.vermont.gov/water/drinking-water/water-quality-monitoring/certified-labs
[ie]: https://www.inab.ie/inab-services/laboratory-testing/scope-templates/
