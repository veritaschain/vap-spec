# Two permit numbers. How many agencies?

**31 December 2026 · [日本語](#日本語) · [Enquiry results](#enquiry-results)**

An AI summary counts two collection agencies. A 2021 letter cites permit **71** and a 2024 register shows permit **92** for the same holder. Did the second permit replace the first?

**Keep the question open until a record connects the numbers.** A holder can have more than one permit. A change in numbering can also make one agency look like two.

## What would change your answer?

In this fictional exercise, the Bay register assigns one successor to each old permit for a given holder. Hill is a different issuer. All dates below are in July 2024. Each row captures the conclusion available on that day.

| Review day | New evidence available to the reviewer | Finding on the claim that Bay replaced 71 with 92 |
| --- | --- | --- |
| 7 July · N1 | Two Bay entries name A. Hill has a link between the same numbers for B. | **Open.** The link belongs to another issuer and holder. |
| 8 July · N2 | A Bay record for A explicitly links 71 to 92. | **Supported** by `LINK`. Save this finding with its date. |
| 9 July · N3 | Another Bay record for A links 71 to 87. | **Conflict** between `LINK` and `CLASH`. Check which source, if either, was corrected. |

A safer sentence for the third review is “We found two entries for A and conflicting records about which permit replaced 71.” Keep the 8 July finding so a reader can reproduce the earlier decision.

## Three questions for the source

| Question | Public example | Test in the exercise |
| --- | --- | --- |
| Who issued the number? | [North Carolina][nc] describes a 2021 system change that assigned replacement numbers to active agencies. Its display changed again in July 2024. | N1–N5 match the issuer, holder and identifier. The transition notice alone does not map an individual pair. |
| What does the principal licence cover? | [Maryland][md] explains how additional locations are disclosed under a principal office licence following a July 2023 change. | B1–B5 require a matching principal record and a disclosure for the named site and date. They test whether a disclosure is documented. Actual operations remain untested. |
| When was the filing received? | [Iowa][ia] describes a processing interval between receipt and online visibility of an approved notification. | F1–F4 check a receipt and a list separately. A 4 July list entry does not establish a 4 July filing. |

These examples draw on separate jurisdictions. Bay and Hill are invented. Their rules are teaching assumptions. The exercise makes no determination about any licence, debt, person or business.

## Replay the cases

Use the [worksheet][sheet] to write down the claim, the date it concerns and the evidence you have at the time. Run the [checker](../experiments/collection-records/check.mjs) from the repository root with Node.js 24.

```sh
node experiments/collection-records/check.mjs
```

The [14 cases](../experiments/collection-records/cases.json) use `seen` for the first day the reviewer had a copy, `on` for the date a filing, disclosure or list describes, and `cutoff` for the review date. The checker lists the supporting or conflicting record IDs. It replays every case with duplicate records in reverse order, then removes each cited record in turn. The example runs locally without network access.

## Enquiry results

On 31 December, VSO sent **22 separate technical enquiries** about collection records to 16 US state offices, three city offices in New York State and three Canadian provincial offices. Some parent agencies had received earlier enquiries on other topics.

By 06:35 JST, four offices had acknowledged receipt automatically. One of them assigned two ticket numbers to a single message. We counted one enquiry for that office. Delivery to the other 18 remained unconfirmed. We had seen no failure notice or staff answer for this group. An [earlier trade name enquiry](./2026-12-27-vap-ip-records.md#retry-of-the-trade-name-enquiry) sent to a second official address is tracked separately.

### Lessons from earlier correspondence

Two earlier enquiries help explain the checks above. In the [change of control example](./2026-12-30-vap-money-transmission.md#when-did-control-change), approval of a proposed change and evidence that it took place answer different questions. In the [provider directory example](./2026-12-16-vap-enquiries.md#what-can-a-provider-directory-establish), a referral tells the reviewer where to look. The reviewer still needs a record that addresses the claim.

The earlier exchanges are outside the count of 22. This note summarises VSO’s interpretation, omits private correspondence and makes no claim of approval, adoption or technical validation by an authority. The [VAP v1.2.0 Draft 3 specification][spec] is unchanged.

## Has the specialist reviewed the question?

An automated update said a specialist would receive an existing
enquiry. VSO kept it open. The notice confirms neither the handoff
nor a review. In the exercise, a date on a supporting document
alone cannot establish when the licensed address changed.

By **08:00 JST on 31 December 2026**, **4 of 22 offices** accounted
for **6 notices** (5 receipts and 1 routing update). Delivery to
**18** remained unconfirmed. VSO sent **22 emails** and received
no substantive answer or delivery failure notice.

## Does a shared manager identify the same agency?

An office explained that its public records do not show the manager
relationship. VSO thanked the office and closed the enquiry.

In the exercise, an AI summary combines two agencies because a
worksheet lists the same manager. Keep both licence numbers and
check the holder of each licence with the issuer. Leave the manager
relationship open until another source supports it.

By **06:00 JST on 1 January 2027**, staff at **1 of 22 offices** had
replied. **4** other offices accounted for **6** automatic notices.
Delivery to **17** remained unconfirmed. VSO sent **23 emails**
(22 enquiries and 1 reply).

## 日本語

### 許可番号が二つあれば、業者も二社か

AIが債権回収業者を二社と数えました。2021年の手紙には許可番号71、2024年の登録簿には同じ名義で92とあります。92は71の後継番号でしょうか。

**新旧の番号を結び付ける資料が見つかるまで、判定を保留します。** 同じ事業者が複数の許可を持つことも、採番方法の変更で一社が二社に見えることもあります。

架空の発行元Bayでは、同一名義の旧番号に対応する後継番号を一つと仮定します。Hillは別の発行元です。

| 確認日 | その日までに入手した資料 | 「Bayの71が92に変わった」という主張の判定 |
| --- | --- | --- |
| 2024年7月7日・N1 | Bayの記録はどちらもA名義。71と92を関連付ける資料はHill発行のB名義。 | **保留**。発行元と名義が違う。 |
| 7月8日・N2 | BayがAについて71から92への変更を記録した資料が届く。 | **裏付けあり**。資料IDは `LINK`。 |
| 7月9日・N3 | 同じ発行元・名義で71から87への変更を示す別の資料が届く。 | **矛盾あり**。`LINK` と `CLASH` の訂正履歴を調べる。 |

9日の要約には「A名義の記録が二つあり、71の後継番号について資料が一致しない」と書けます。8日の時点で何を根拠に判断したのかも追跡できるよう、前日の判定を残します。

### 公開資料に照らして確認する三つの点

- **発行元と番号（N1〜N5）**　[ノースカロライナ州][nc]は2021年のシステム移行に伴い、当時有効な債権回収業者の許可に新番号を付けました。2024年7月に表示方法も変更されました。制度の変更と、個々の新旧番号を結ぶ記録を区別します。
- **本店の免許と営業所（B1〜B5）**　[メリーランド州][md]は2023年7月の変更後、本店以外の所在地の届出方法を説明しています。演習では本店の記録と対象の営業所・日付が一致する届出を照合します。その日に実際に営業したかは別途確認が必要です。
- **届出の受領と一覧への掲載（F1〜F4）**　[アイオワ州][ia]は届出の受領からオンラインでの確認までに処理期間があると説明しています。7月4日付の一覧に名称が載っていても、受領日はその一覧だけでは分かりません。

[記入用シート][sheet]に、何を確かめたいのか、対象日、手元の資料を記入します。[14例のデータ](../experiments/collection-records/cases.json)の `seen` は資料の入手日、`on` は届出や一覧等の対象日、`cutoff` は判定の基準日です。上記のコマンドで[検証プログラム](../experiments/collection-records/check.mjs)を実行すると、判定に使った資料のIDも表示されます。複製と並べ替えに加え、根拠を一つずつ外した場合も確認します。

### 照会結果と過去の回答から得た知見

12月31日に、米国の16州の担当機関、ニューヨーク州内の3市、カナダの3州の計22窓口へ個別に照会しました。以前ほかのテーマで連絡した機関の別部署も含みます。

日本時間06:35までに4窓口から自動受付を確認しました。うち1窓口は1通に対して二つの番号を発行したため、照会は1件と数えました。ほか18窓口への到達は未確認です。この22件については不達通知と担当者からの回答は届いていません。[商号に関する照会の再送](./2026-12-27-vap-ip-records.md#再送の記録)は別に記録しています。

過去の照会には、今回の確認方法につながる例が二つあります。[送金業の支配権変更の例](./2026-12-30-vap-money-transmission.md#日本語)では、変更案の承認と、実際に変更が行われたことを別々の資料で確かめます。[事業者名簿の例](./2026-12-16-vap-enquiries.md#日本語)では、紹介された名簿は調査の出発点です。知りたい事実がそこに記載されているかは別途確認します。

過去の回答は今回の22件の集計から除きました。演習は架空の記録を使ったVSOの検討例で、当局による承認・採用・技術評価を示すものではありません。[VAP v1.2.0 Draft 3の仕様][spec]は変更していません。

### 専門担当者の確認は済んだか

受付済みの照会を専門担当者に回す予定との自動通知が届きました。
引き継ぎや審査が済んだかは分からないため、VSOは回答待ちとしました。
演習では、添付書類の日付だけで免許上の住所変更の発効日を確定できません。

**2026年12月31日8時00分**（日本時間）までに、**22窓口中4窓口**から**計6通**の通知
（受付5通、転送予定1通）が届きました。**18窓口**への到達は未確認です。
VSOの送信は**22通**で、質問への具体的な回答も不達通知も届いていません。

### 管理者が同じなら同じ事業者か

ある窓口から、公開記録では事業者と管理者の関係を確認できないと回答がありました。
VSOはお礼を伝え、照会を終えました。

演習では、作業表の管理者名が同じため、AIが二つの事業者を一つにまとめました。
両方の許可番号を残し、それぞれの名義を発行元の記録で確認します。
管理者との関係は、別の根拠が得られるまで未確認とします。

**2027年1月1日6時00分**（日本時間）までに、**22窓口中1窓口**から担当者の回答がありました。
ほかの**4窓口**からは自動通知が**6通**届き、**17窓口**は到達未確認でした。
VSOの送信は照会22通と返信1通の**計23通**です。

[nc]: https://www.ncdoi.gov/licensees/collection-agency-licensing
[md]: https://www.labor.maryland.gov/finance/industry/collag.shtml
[ia]: https://www.iowaattorneygeneral.gov/for-businesses/iowa-consumer-credit-code/debt-collector-notification
[sheet]: https://github.com/veritaschain/vap-spec/blob/a7c8db21495743ca3827137ea07a1d9f98a09e40/experiments/decision-and-outcome-worksheet.md
[spec]: https://github.com/veritaschain/vap-spec/blob/a7c8db21495743ca3827137ea07a1d9f98a09e40/spec/v1.2/VAP_Framework_Specification.md
