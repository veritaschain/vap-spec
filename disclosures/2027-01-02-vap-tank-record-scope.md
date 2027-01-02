# One tank is listed as closed. Which one?

**2 January 2027 · [日本語](#日本語) · [Enquiry results](#enquiry-results)**

An AI assistant reads a facility summary and a notice of intent. It writes, “Tank B is closed.”

The May register lists three tanks, A, B and C. **One** is marked closed. The notice names B. A fee receipt and a change of operator are also on file. What could a reviewer publish?

> The May summary counts one closed tank. The notice identifies B as the subject of a proposed closure. The records reviewed so far do not identify which tank the register marks closed.

## A small test for an overconfident answer

Try to construct a second reading of the same evidence. Here there are three. A tick means the register marks that tank closed. A dash means the entry lacks that flag.

| Possible reading of the May summary | A | B | C | Consistent with a notice for B? |
| --- | :---: | :---: | :---: | --- |
| A alone has the flag | ✓ | – | – | Yes |
| B alone has the flag | – | ✓ | – | Yes |
| C alone has the flag | – | – | ✓ | Yes |

Now add two entries from that same snapshot, each **explicitly** recording a negative flag for A and B. Only the third row survives. A reviewer can infer the flag for C, but cannot cite a direct entry for C. An empty search for A or B would leave all three possibilities open.

This exercise asks one narrow question about a fictional register. A negative flag establishes nothing about permission to operate, physical condition or safety.

## What changes the answer?

Each row below is a separate case. B is the target unless specified. A facility total applies only when the register, facility, snapshot and complete set of tank IDs match.

| Case | Evidence | Compatible readings | Finding |
| --- | --- | ---: | --- |
| 2 | One closure across A, B and C | 3 | **Unknown** for B. |
| 3 | Add B’s notice, the fee receipt and the operator change | 3 | Still **unknown** for B. |
| 5 and 6 | One closure plus explicit negative entries for A and B | 1 | **Recorded no** for A. **Inferred yes** for C. |
| 8 | One closure plus B’s positive entry | 1 | **Recorded yes** for B. |
| 9 | Only B’s negative entry | 4 | **Recorded no** for B even though A and C are unresolved. |
| 11 | One closure plus positive entries for A and B | 0 | **Conflict**. Keep the total and both entries for review. |
| 13 | One closure plus records from a different register, site, month or roster | 3 | **Unknown** for B. A roster of A, B and Z has the right size but the wrong members. |

## Public examples of different record types

The [US EPA’s 2020 UST Finder fact sheet][epa] describes facility counts by tank status. [Indiana’s filing guide][ind] identifies separate forms for intent to close and closure. [Missouri’s registration guidance][mo] covers amendments for changes of name or ownership. [Suffolk’s guidance][suf] distinguishes a certificate tied to premises from the keeper’s fee period.

VSO reviewed these sources independently. The example combines fictional records to test reasoning. It does not describe a single jurisdiction’s database or rules.

## Run the 20 cases

From the repository root, run the [checker](../experiments/tank-record-scope/check.mjs) with Node.js. It reads a [local fixture](../experiments/tank-record-scope/cases.json) and uses no external packages or network requests.

```sh
node experiments/tank-record-scope/check.mjs
```

Selected output shows the case, target, finding, number of compatible readings and IDs of the constraints used.

```text
3 B ["unknown",3,["F1"]]
6 C ["inferred-yes",1,["F1","NA","NB"]]
9 B ["recorded-no",4,["NB"]]
11 B ["conflict",0,["F1","RA","RB"]]
```

The checker enumerates the eight possible assignments of three binary flags. No matching assignment means a conflict, even when a direct entry exists. Otherwise, if all remaining assignments agree on the target, the checker distinguishes an explicit entry from a deduction. The tests reverse the input, repeat evidence IDs, add irrelevant records and remove one constraint at a time.

Use the [decision worksheet](../experiments/decision-and-outcome-worksheet.md) to record exactly which summary sentence should change when another record arrives. This exercise adds no requirements to [VAP v1.2 Draft 3](../spec/v1.2/VAP_Framework_Specification.md).

## Enquiry results

On 2 January 2027, the VeritasChain Standards Organization (VSO) sent 51 individual requests for public guidance, examples or blank forms to petroleum storage and registration offices. The counts include specialist teams at institutions previously approached on other topics.

| Location | Enquiries | Automated replies |
| --- | ---: | ---: |
| United States · federal, state, district and county offices | 33 | 4 |
| United Kingdom | 12 | 2 |
| Canada | 3 | 0 |
| Australia | 3 | 1 |
| **Total** | **51** | **7** |

At **17:18:41 JST**, no delivery failure had been observed. Delivery to the other 44 offices remained unconfirmed. The seven automated replies included office hours and holiday notices. No substantive staff response, technical assessment or formal acceptance had been observed.

## 日本語

### 「閉鎖1基」とある。どのタンクか

架空の施設にA・B・Cのタンクがあります。5月の台帳には「閉鎖1基」とあり、閉鎖の事前届にはBと書かれています。料金の領収書と運営者の変更届もあります。AIは「Bは閉鎖済み」と要約しました。

この段階で公表できる範囲は次のとおりです。

> 5月の集計で閉鎖と記載されたタンクは1基です。事前届の対象はBです。確認した資料からは、台帳のどのタンクに閉鎖の記載があるか特定できません。

閉鎖の記載があるのがAだけ、Bだけ、Cだけのいずれでも、集計と事前届の両方に矛盾しません。ここに、同じ時点のAとBそれぞれについて「閉鎖の記載なし」と明示した個別記録が加わると、残るのはCだけです。**Cについては集計からの推定**と記し、個別記録を読んだかのような引用は避けます。AとBを検索しても見つからなかっただけなら、可能性は3通りのままです。

### 根拠が変わると何が分かるか

判定するのは台帳の閉鎖欄だけです。「閉鎖の記載なし」から、稼働の有無や許可、安全性は判断できません。集計を使えるのは、台帳・施設・時点・対象タンクの一覧がすべて一致するときです。

| 例 | 根拠 | 判定 |
| --- | --- | --- |
| 2・3 | 1基という集計に、Bの事前届、領収書、運営者の変更届を追加 | 3通りとも残るため、Bについては不明。 |
| 5・6 | 閉鎖1基。AとBの個別記録は閉鎖欄が明示的に否定 | Aは個別記録から「なし」、Cは推定で「あり」。 |
| 8 | 閉鎖1基。Bの個別記録に閉鎖の記載あり | Bについて直接確認できる。 |
| 9 | Bの個別記録だけがあり、閉鎖欄は明示的に否定 | A・Cに4通りの組合せが残っても、Bの欄は確定。 |
| 11 | 集計では1基だが、AとBの両方に閉鎖の記載あり | 矛盾。集計と両方の個別記録を保存して再確認。 |
| 13 | 別の台帳・施設・月・対象一覧の記録を追加 | Bについては不明。A・B・Zの3基では、数が合っても対象が違う。 |

[米国EPAの資料][epa]は施設単位の状態別集計、[インディアナ州][ind]は閉鎖の意向と閉鎖の各様式、[ミズーリ州][mo]は名称・所有者の変更、[英国サフォーク州][suf]は施設に紐づく証明書と料金の対象期間を扱っています。VSOが独自に確認した公開資料です。上の研修例では複数の地域で見られる記録の違いを架空の台帳で再現しました。

### 実行方法

リポジトリのルートで `node experiments/tank-record-scope/check.mjs` を実行します。[検証プログラム](../experiments/tank-record-scope/check.mjs)は[架空の20例](../experiments/tank-record-scope/cases.json)について、3基の閉鎖欄が取り得る8通りを調べます。出力は例番号、対象、判定、残った組合せの数、使用した根拠の識別子です。入力順の反転、重複、対象外の資料の追加、根拠の取り下げも検証します。

[確認シート](../experiments/decision-and-outcome-worksheet.md)に当初の要約と追加資料による修正を残せます。[VAP v1.2 草案第3版](../spec/v1.2/VAP_Framework_Specification.md)の要件に変更はありません。

### 照会状況

2027年1月2日、米国33件、英国12件、カナダ3件、オーストラリア3件の計51窓口に、公開資料や空欄の様式を照会しました。過去に別分野で連絡した機関の専門部署も含みます。

同日**17:18:41（日本時間）**時点で、自動返信は米国4件、英国2件、オーストラリア1件です。残る44件は到達未確認です。不達通知、担当者からの実質回答、技術評価、正式受理はいずれも確認していません。

[epa]: https://www.epa.gov/sites/default/files/2020-09/documents/about_ust_finder_-_fact_sheet_final_9-24-2020_508.pdf#page=2
[ind]: https://www.in.gov/idem/tanks/files/ust_compliance_assist_announce_20191126_guidelines.pdf#page=1
[mo]: https://dnr.mo.gov/waste-recycling/business-industry/permits-licenses-registrations-fees/hazardous-waste/underground-storage-tank
[suf]: https://www.suffolk.gov.uk/community-and-safety/suffolk-trading-standards/trading-standards-certificates-or-licences/apply-for-a-petroleum-licence
