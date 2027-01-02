# The guesthouse qualifies. Is its meter on that tariff?

[日本語](#日本語) · [Run 24 cases](#run-24-cases) · [Enquiry results](#enquiry-results)

An AI assistant finds a registered guesthouse in a tourism directory. It tells the owner that the electricity supplier has already put the building on a special rate. **Which record shows that the supplier assigned the rate to this meter?**

The [earlier exercise](./2027-01-01-vap-tariff-timeline.md) asked which version of a tariff was in force. Here we fix the version and date. A reviewer still needs to distinguish the published conditions, the facts about a site and the supplier’s assignment.

## What the public documents establish

| Public record | What to check before answering |
| --- | --- |
| [Ladakh administration, summary of Order 05 of 2026](https://ladakh.gov.in/the-joint-electricity-regulatory-commission-jerc-for-the-uts-of-jammu-kashmir-and-ladakh-has-issued-the-tariff-order-for-ladakh-power-development-department-lpdd/) | The summary gives 1 September 2026 as the start and identifies tourism registration as a condition for specified hospitality establishments. A booking listing alone cannot document that registration. |
| [Punjab domestic supply schedule, page 20](https://docs.pspcl.in/docs/cecommercial2620260310162840576.pdf#page=20) | For the home stays described here, check the registration and the purpose of electricity use. Do not carry the classification from another jurisdiction across the border. |
| [Enugu commission, MainPower tariff order and related decisions](https://eerc.en.gov.ng/regulatory-instruments/order/mainpower-electricity-distribution-limited-tariff-order-2025) | The index includes a review concerning feeder downgrades. Look for the affected feeder and service period before applying a change to a connection. |
| [North Carolina Public Staff, Electric Section](https://publicstaff.nc.gov/public-staff-divisions/energy-division/electric-section) | The summer and winter totals are representative bills. A match on usage alone cannot identify the customer’s plan or prove the amount billed. |

These are independent public sources. The exercise below uses invented rules and data. None of these authorities supplied or approved its answers.

## Three facts for one claim

Suppose the fictional **Lodge** option requires an active registration and qualifying use. On 15 June 2033, did operator Birch qualify at premises P7 **and** have Lodge assigned to meter M1 by utility North?

| Record | What it can establish | Fields that must match |
| --- | --- | --- |
| R | Active registration | Operator and premises |
| U | Qualifying use | Premises and meter |
| A | Assignment to the specified plan | Utility, operator, premises, meter and plan |

Each record covers an interval that includes its first day and excludes its end day. A directory listing (L) and an application (P) may help find relevant evidence. Neither establishes any of the three facts under these rules.

Read cases 3 and 4 before running the checker. Write the strongest claim you would publish in the [decision and outcome worksheet](../experiments/decision-and-outcome-worksheet.md).

| Case | Records | Eligibility | Assignment | Response |
| --- | --- | --- | --- | --- |
| 3 | R, U, P | Yes | Unknown | “The conditions are met. I have an application but no confirmation of assignment.” |
| 4 | R, U, P, A | Yes | Yes | “The conditions are met and the assignment record covers this meter on 15 June.” |
| 5 | R, U, D | Yes | No | D explicitly rules out Lodge. It leaves the actual alternative plan unspecified. |
| 8 | N, U, A | No | Yes | N denies registration but A confirms assignment. Retain both facts and flag the discrepancy. |
| 14 | R, U, A2 | Yes | Unknown | A2 covers meter M2. Seek the assignment record for M1. |

For a replay, keep case 3’s answer and attach A to a new finding. The set of supporting records changes from `R U` to `A R U`. The application remains in the input for both reviews. The output alone says nothing about whether a message reached a customer or a bill changed.

## Run 24 cases

From the repository root, with Node.js installed, run

```sh
node experiments/tariff-eligibility/check.mjs
```

The [checker](../experiments/tariff-eligibility/check.mjs) reads [cases.json](../experiments/tariff-eligibility/cases.json) offline. Each line gives the case, eligibility, assignment, action and IDs of the records used. Expected findings and IDs are checked again with the inputs reversed, with duplicates and with a listing and application added. Tested with Node.js 24.14.0.

- **Support · 2 cases.** Both conditions and assignment are evidenced.
- **Hold · 18 cases.** Withhold the combined assertion. Report a known negative separately from a missing fact.
- **Review · 4 cases.** Preserve inconsistent records or an assignment alongside a failed condition for human review.

Conflicting values take precedence. Otherwise a failed condition rules out eligibility even when another condition is unknown. Missing information alone never yields a negative. This small exercise assumes the source records are trustworthy and the rule is fixed. It does not calculate bills, check a real account or add requirements to [VAP](https://github.com/veritaschain/vap-spec/blob/ae74a60af128c4951c02778f364597fbd9783317/spec/v1.2/VAP_Framework_Specification.md).

## Enquiry results

**Two financial years, two records.** The published **FY 2026–27** schedule includes
the category. The filing still awaiting a decision on 2 January 2027 concerned **FY 2027–28**.
A reviewer who sees only the most recent filing could give the wrong answer for a stay
in the earlier year. Select the schedule for the service date, then check the meter record.

VSO sent 29 individual technical enquiries on 1 January 2027. We asked for existing public examples and search instructions. The counts include public staff and document support offices that assist with regulation. They count contacts, including distinct desks at previously contacted institutions.

| Location | Enquiries | Examples of questions |
| --- | ---: | --- |
| India | 12 | How does a schedule distinguish a dwelling from a shared facility, or an available option from the selected one? |
| United States | 11 | How do representative bills, service boundaries and tariff riders relate to the underlying records? |
| Nigeria | 6 | Which feeder, service area or customer class does a change cover? |

As of 14:31:26 JST, one address had rejected the message. A separate request went to the state information desk for forwarding or a current contact. That makes **30 outgoing messages for 29 enquiries**. Forwarding remains unconfirmed. No delivery failure had been observed for the other 28 enquiries. No acknowledgement, substantive response, assessment or formal acceptance had been confirmed. This log omits recipient addresses and private correspondence.

### Has the proposed category been approved?

VSO initially recorded the category as pending after staff described a proposal awaiting a decision. A separate check found that the published order for the year in question already listed the category, subject to a condition on use.

On **2 January 2027**, staff corrected the year in their first reply. The order covers the category for the year VSO asked about. The pending proposal concerns **the following year**. VSO thanked the office and revised its finding to reflect the two periods.

Match the filing reference to the order and check its effective dates against the service period. Even if the category applies to the premises, a reviewer still needs a separate record showing which tariff the supplier assigned to the meter.

### Which supplier served this location?

Another office described a distribution area that covers only part of a region. VSO asked whether those boundaries also applied when the earlier order was in force. That question remains open. To check coverage, use a boundary record for the service date and locate the premises within it.

**1 January 2027, 18:01 JST.** Staff at **2 of 29** contacts replied. Receipt remains unconfirmed for **26** enquiries and forwarding after a delivery failure remains unconfirmed for **1**. VSO sent **2** replies in addition to the **30** original and routing messages. Neither office provided a technical assessment of VAP.

**2 January 2027, 10:58 JST.** The correction brought the total to **3 staff replies from 2 of 29 contacts**. Receipt remains unconfirmed for **26** enquiries and forwarding for **1**. VSO sent **33 messages** in all, comprising 29 enquiries, 1 routing request and 3 replies. Neither office assessed VAP.

## 日本語

### 適用条件を満たした宿泊施設は、その料金で契約済みか

AIが宿泊施設の掲載ページを見つけ、「すでに特別料金が適用されています」と回答したとします。この回答を確かめるには、**そのメーターに料金プランが設定されたと分かる記録**が必要です。

[前回の例](./2027-01-01-vap-tariff-timeline.md#日本語)では、使用日に有効な料金表の版を調べました。今回は版と使用日を固定し、施設が条件を満たすか、そのプランが実際に設定されているかを別々に調べます。

- [ラダックの公表資料](https://ladakh.gov.in/the-joint-electricity-regulatory-commission-jerc-for-the-uts-of-jammu-kashmir-and-ladakh-has-issued-the-tariff-order-for-ladakh-power-development-department-lpdd/)では、対象の宿泊施設について観光当局への登録と2026年9月1日からの適用を説明しています。予約サイトへの掲載だけでは登録を確認できません。
- [パンジャブ州の家庭向け料金表](https://docs.pspcl.in/docs/cecommercial2620260310162840576.pdf#page=20)では、ホームステイ施設の登録に加え、電力の使用目的も確認する必要があります。地域が変われば参照する料金表も変わります。
- [ナイジェリアのエヌグ州の資料](https://eerc.en.gov.ng/regulatory-instruments/order/mainpower-electricity-distribution-limited-tariff-order-2025)には、配電線別のサービス区分引下げに関する再検討が掲載されています。対象の配電線と期間を特定します。
- [米ノースカロライナ州の比較表](https://publicstaff.nc.gov/public-staff-divisions/energy-division/electric-section)は、夏と冬のモデル請求額を示しています。使用量の一致だけで個別の契約や請求額を特定することはできません。

### 同じ施設でも、別のメーターなら結論が変わる

ここからは架空の例です。料金プラン「Lodge」の条件を施設登録と対象用途の2つとします。2033年6月15日に、事業者Birchが運営する施設P7のメーターM1に、このプランが設定されていたかを調べます。

| 例 | 確認した記録 | 回答 |
| --- | --- | --- |
| 3 | 施設登録R、用途U、申請P | 条件は満たす。設定済みかは不明。 |
| 4 | 例3に設定記録Aを追加 | その日のM1への設定を確認できる。 |
| 5 | R、U、未設定を明示するD | 条件は満たすが、このプランは未設定。別の契約名は不明。 |
| 8 | 登録なしを示すN、用途U、設定記録A | 条件と設定が食い違う。両記録を残し、人が確認する。 |
| 14 | R、U、別メーターM2の設定記録A2 | 同じ施設でもM1への設定は不明。 |

例3から例4へ回答を変えたときは、最初の判定と、新たに確認した記録Aを両方保存します。AIが回答を作った後に、利用者がその回答を読んだか、実際の請求が変わったかは、さらに別の確認事項です。

[24件のテストデータ](../experiments/tariff-eligibility/cases.json)と[検証コード](../experiments/tariff-eligibility/check.mjs)を用意しました。条件と設定の両方を確認できた例が2件、両方そろったとは断定できない例が18件、矛盾の確認が必要な例が4件です。実在の請求額や法的な適用可否は判定しません。

### 技術照会の状況

**二つの年度を分けて確認します。** 公表済みの**2026–27年度**の料金表には対象区分が記載されています。
2027年1月2日時点で決定待ちだったのは**2027–28年度**の申請です。最新の申請だけを見ると、前年度の宿泊に関する回答を誤るおそれがあります。
利用日に適用される料金表を特定し、その後に個別のメーターの設定記録を照合します。

2027年1月1日 14:31:26（日本時間）時点で、インド12、米国11、ナイジェリア6の計29窓口へ公開資料の探し方や具体例を照会しました。規制実務を支える担当部署や、以前に別のテーマで連絡した機関の別窓口を含みます。

このうち1件は宛先が無効でした。州政府に転送または現行窓口の案内を別途依頼したため、メールは計30通です。転送完了は未確認です。ほかの28件には不達通知が届いていません。到達、担当者の回答、技術評価、正式受理や採用は確認されていません。上記の公表資料は、今回の照会への回答とは別に調査したものです。

#### 提案された料金区分は承認されたか

VSOは当初、申請が決定待ちとの回答を受け、料金区分も未決定と記録しました。一方、別途確認した照会年度の公表済みの命令には、用途に条件を設けた該当区分がすでに記載されていました。

**2027年1月2日**、担当者が最初の回答で示した年度を訂正しました。照会年度の命令には該当区分が含まれており、決定待ちの申請は**翌年度分**です。VSOは訂正に対してお礼を伝え、二つの記録の対象年度を区別して当初の判定を改めました。

申請番号を命令と照合し、適用期間を利用期間と照らし合わせます。対象の施設が条件を満たしても、事業者がそのメーターに設定した料金区分を確かめるには、別途設定記録が必要です。

#### この場所にはどの事業者が供給していたか

別の窓口から、ある地域の一部だけを含む配電区域について説明がありました。VSOは以前の命令が適用された時点でも同じ区域だったかを質問し、回答を待っています。対象かどうかを判断するには、利用日当時の区域を示す記録に施設の所在地を照らし合わせます。

**2027年1月1日 18:01（日本時間）時点**で、29窓口のうち2窓口の担当者から回答がありました。26件は到達未確認、1件は不達後の転送が未確認です。VSOは当初の照会と転送依頼の計30通とは別に、返信を2通送りました。どちらの回答にもVAPの技術評価は含まれていません。

**2027年1月2日 10:58（日本時間）時点**で、訂正を含む担当者の回答は**29窓口中2窓口から計3通**です。到達未確認は26件、転送未確認は1件のままです。VSOの送信は照会29通、転送依頼1通、返信3通の**計33通**です。どちらの窓口からもVAPの技術評価は受けていません。
