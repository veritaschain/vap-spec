# Who called the bids for lot 17?

**2 January 2027 · [日本語](#日本語) · [Enquiry results](#enquiry-results)**

An AI summary says, “P1 called the bids for lot 17.” The licence names P1. So does the schedule.
Then the sale log arrives. **It names P2.**

A reviewer can now write, “P1 was scheduled to call lot 17 at Sale-4. The sale log lists P2 as the caller.”
Keep the reference to each record. A late substitution could explain the difference, but the three records alone do not explain why it happened.

## Try the review

Start with the licence and schedule in the first row. For each subsequent row, change only the log evidence. All identifiers and events are fictional.

| Case | Evidence for Sale-4, lot 17 | What can the reviewer say about the caller? |
| --- | --- | --- |
| 3 | Licence `L1` and schedule `S1` name P1. | **Missing.** Neither records who called the bids. |
| 10 | Add log `N`. It has a caller field with no name. | **Unnamed.** Retain the reference to the incomplete entry. |
| 5 | Use log `C2` instead. It names P2. | **Recorded as P2.** Keep P1 as the scheduled caller. |
| 12 | Keep `C2` and add `C1` (P1) and `C3` (P2). | **Conflict.** Preserve all three references. Two entries for P2 could repeat the same mistake. |

For a second test, compare cases 15 and 16. Both review the same four records. One asks about **Sale-5, lot 17**, the other about **Sale-4, lot 18**. Both return P3. The supporting references must change from `X` to `Y`. A test that checks only the name would miss a citation to the wrong sale.

### How to reproduce it

Run this command from the repository root with Node.js. The [checker](../experiments/auction-records/check.mjs) reads [16 local cases](../experiments/auction-records/cases.json) without network access or additional packages.

```sh
node experiments/auction-records/check.mjs
```

Case 5 prints these three findings, shown here on separate lines.

```json
{
  "holder":    ["recorded", "P1", "L1"],
  "scheduled": ["recorded", "P1", "S1"],
  "called":    ["recorded", "P2", "C2"]
}
```

Each array contains a finding, a person or firm identifier (or `null`), then the matching record IDs.

- Match a licence by issuer, number and role. A firm can have the same number in a different category.
- Match the schedule and log independently by sale, lot and role. A clerk or organiser listed for the same lot does not identify the caller.
- Reverse the input, duplicate the IDs and remove each record type in turn. Reordering and repetition preserve every finding. Removing the logs clears only `called`.

The exercise assumes one caller per lot. If two people split a lot, record the intervals they covered before comparing their entries. The checker reports what the supplied records say. It cannot authenticate them, determine licence validity or establish authority to act.

### Why these distinctions matter

[Virginia’s Auctioneers Board](https://www.dpor.virginia.gov/boards/auctioneers) lists individual and firm licences separately. [New Zealand’s registration guidance](https://auctioneers.mbie.govt.nz/becoming-a-registered-auctioneer/who-needs-to-register/) describes when employees of a registered company may be exempt from individual registration. [Windsor’s licensing page](https://citywindsor.ca/city-hall/licensing-and-registration/business-licences/auctioneer) includes a per-event licence. [Croydon’s conditions](https://www.croydon.gov.uk/sites/default/files/2021-01/auction-registration-conditions.pdf#page=1) ask for advance details of individual trading sessions. These are different questions about a person, a firm, an event and a plan.

This fictional exercise extends [the person–firm example](2027-01-01-vap-credential-links.md). Use the [review worksheet](../experiments/decision-and-outcome-worksheet.md) to keep the first assessment and its correction. The exercise adds no requirements to [VAP v1.2 Draft 3](../spec/v1.2/VAP_Framework_Specification.md).

## Enquiry results

On 2 January 2027, the VeritasChain Standards Organization (VSO) asked for public examples or blank forms that could help a reviewer distinguish these records. The sources above were researched independently.

| Destination | Distinct enquiries | Automated replies observed |
| --- | ---: | ---: |
| United States, 23 states including local offices | 31 | 4 |
| United Kingdom, England | 8 | 2 |
| Canada, Ontario | 5 | 1 |
| New Zealand | 1 | 1 |
| **Total** | **45** | **8** |

As of **16:56:16 JST**, 45 enquiries had generated 47 outgoing messages. Two original addresses rejected mail. Each enquiry was sent once to a different official address and counted once. Both replacement routes are among the 37 with delivery unconfirmed.

Eight automated replies included one ticket number. Two replies had sender authentication discrepancies and remain unverified. No staff assessment, formal acceptance or endorsement was observed. These counts describe enquiries to offices, including specialist teams at previously contacted institutions.

## 日本語

### ロット17の競りを進めたのは誰か

AIが「ロット17の競りはP1が進めた」と要約しました。免許にも予定表にもP1の名前があります。ところが、後から届いた**進行記録にはP2**と書かれています。

ここで書けるのは「競売会Sale-4のロット17は、予定表ではP1が担当。進行記録には担当者としてP2の記載がある」までです。直前に交代した可能性はありますが、この3点だけでは理由まで分かりません。

| 例 | 手元にある架空の記録 | 進行担当者について言えること |
| --- | --- | --- |
| 3 | 免許 `L1` と予定表 `S1` はともにP1 | **記録なし。** だれが実際に競りを進めたかは不明。 |
| 10 | 進行記録 `N` が加わる。担当者欄は空白 | **氏名の記載なし。** 空欄だった記録の参照先を残す。 |
| 5 | `N` の代わりにP2と記した `C2` がある | **記録上はP2。** 予定担当者のP1も残す。 |
| 12 | `C2` に加えて `C1` はP1、`C3` はP2と記載 | **記録が矛盾。** 同じ誤記を転記した可能性があるため、多数決で決めず3件とも残す。 |

例15と16では、同じ4件の記録を使って「Sale-5のロット17」と「Sale-4のロット18」を調べます。どちらも答えはP3です。ただし根拠は前者が `X`、後者が `Y`。**人名だけを採点すると、別の競売会の記録を引用した誤りを見逃します。**

### 検証方法

リポジトリのルートで `node experiments/auction-records/check.mjs` を実行します。[検証プログラム](../experiments/auction-records/check.mjs)は[架空の16例](../experiments/auction-records/cases.json)を使い、外部通信や追加パッケージを必要としません。出力は判定、人物・事業者の識別子（特定できない場合は `null`）、該当する記録の識別子の順です。

- 免許名義人は発行元・免許番号・区分で照合します。番号が同じでも、個人と事業者を区別します。
- 予定表と進行記録はそれぞれ競売会・ロット・役割で照合します。書記や主催者の名前から進行担当者を推定しません。
- 入力順を逆にしても、同じ識別子を重ねても結果が変わらないことを確かめます。進行記録を除くと、免許名義人と予定担当者の判定だけが残ります。

この例は1ロットにつき進行担当者1人を想定します。途中交代がある場合は担当した時間帯を分けて照合します。検証の対象は与えられた記録の記載内容です。記録の真正性、免許の有効性、行為の適法性は判定しません。

[米国バージニア州](https://www.dpor.virginia.gov/boards/auctioneers)は個人と事業者の免許を分けて案内しています。[ニュージーランド](https://auctioneers.mbie.govt.nz/becoming-a-registered-auctioneer/who-needs-to-register/)には登録企業の従業員が個人登録を免除され得る場合の説明があります。[カナダのウィンザー市](https://citywindsor.ca/city-hall/licensing-and-registration/business-licences/auctioneer)には開催ごとの免許区分があり、[英国のクロイドン区](https://www.croydon.gov.uk/sites/default/files/2021-01/auction-registration-conditions.pdf#page=1)は個々の開催予定の事前通知を扱っています。これらの公開資料はVSOが独自に調べました。

[個人と事業者の関係を確かめる例](2027-01-01-vap-credential-links.md#日本語)の続編です。[確認シート](../experiments/decision-and-outcome-worksheet.md)には初回の判断と訂正の両方を残せます。[VAP v1.2 草案第3版](../spec/v1.2/VAP_Framework_Specification.md)に新たな要件は加えていません。

### 照会状況

2027年1月2日、VSOは米国23州の州・地方窓口31件、英国8件、カナダ5件、ニュージーランド1件の計45件について、公開例や未記入の様式を照会しました。以前に別件で連絡した機関の専門部署も含みます。

日本時間同日**16:56:16**時点で送信は47通です。当初の宛先で拒否された2件は別の公式窓口へ各1通送り、照会件数は各1件として集計しました。自動返信8件のうち1件で受付番号が発行され、2件は送信元認証に不一致がありました。代替窓口2件を含む残り37件は到達未確認です。担当者による技術評価、正式受理、支持表明は確認していません。
