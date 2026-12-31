# The pharmacy record says “inactive.” Did the store close?

**30 December 2026** · [日本語](#日本語) · [Practice data][cases] · [Enquiry results](#enquiry-results)

A register shows an inactive entry for Hill Pharmacy. An AI summary says the shop closed. Another entry shows an active registration at the same address under the same name. A revised summary says the pharmacy changed hands.

[New York’s guide to verification searches][ny] lists both an ownership transfer and discontinuing business in the state as possible explanations for an inactive pharmacy establishment. The label alone leaves the reason open. Even a matching storefront can point to a different registration.

## Review two claims separately

In this fictional exercise, Hill Pharmacy at 4 Lake Road had registration P17. For **30 June 2026**, ask two questions.

1. Did the register show **P17** as inactive that day?
2. Does a record for **P17** give an ownership transfer as the reason for that day’s change?

Use only the evidence in each row. All records are dated 30 June unless a different date is given. The imaginary reason records name one cause each. They illustrate what evidence could resolve the second question. The exercise assumes no particular agency publishes these fields.

| Case | Available records | Shown inactive? | Transfer recorded as reason? |
| --- | --- | --- | --- |
| A | P17 inactive | Yes | Unknown |
| B | A plus P18 active, same name and address | Yes | Unknown |
| C | B plus a transfer record for P17 | Yes | Yes |
| D | A plus a record giving business closure as the cause for P17 | Yes | No |
| E | A plus a transfer record for P71 | Yes | Unknown |
| F | A plus a transfer record for P17 dated 2 July | Yes | Unknown |
| G | P71 inactive | Unknown | Unknown |
| H | P17 inactive on 29 June | Unknown | Unknown |
| I | P17 active | No | Unknown |
| J | A plus two records for P17 giving different causes, transfer and closure | Yes | Conflict |

**A defensible summary for B** — “On 30 June, registration P17 appeared as inactive. P18 appeared as active at the same address. The records reviewed do not explain why P17 became inactive.”

For J, retain both references and ask which record supersedes the other. Sorting the rows or counting copies cannot resolve the conflict.

Use the [VAP review worksheet][sheet] once per claim. The [ten examples][cases] and [checker][check] use a simple rule for this exercise. Match the registration and date before evaluating each claim. A negative answer needs contrary evidence. An empty match gives `unknown`. Conflicting answers give `conflict`.

From the repository root, run `node experiments/pharmacy-records/check.mjs`. The checker repeats every case with reversed and duplicated rows. It only reads local synthetic data. The [VAP draft][spec] is unchanged.

## What else could a summary confuse?

- [Texas Pharmacy Search][tx] has separate search fields for a pharmacy and an owner. A name in the owner field alone cannot establish a second site.
- [Oklahoma’s lookup guide][ok] explains that an in-process entry is still awaiting final approval. Keep the date someone first saw the entry separate from the approval date.
- [Tennessee’s Board of Pharmacy][tn] lists a business change application and a separate pharmacist-in-charge statement. A change of the responsible pharmacist alone leaves the ownership question open.

## Enquiry results

VeritasChain Standards Organization (VSO) sent 27 individual technical enquiries to pharmacy licensing contacts in 26 US states and the District of Columbia. We asked for public references for fictional examples. Each email went to a different desk. The figures count messages and desks, including specialist offices at agencies previously contacted on other topics.

As of 18:41:01 JST on 30 December 2026, Oregon had acknowledged the email automatically. Tennessee’s automated notice required account setup before staff could see the enquiry. We did not create an account. No staff answer or delivery failure had been identified for this group. Delivery to the remaining 25 desks is unconfirmed. None of these counts establishes formal acceptance or endorsement.

## A related lesson from a separate enquiry

In a reply about online operator records, Colombia’s Coljuegos directed readers to its official channels and published administrative acts. It explained that it does not validate third-party frameworks such as VAP. Its reply conveys no institutional relationship. Our exercise for that setting asks whether an [official listing][co] covers the exact domain named in a summary. A shared brand alone leaves a second domain unverified.

## Did the permit cover an earlier period?

In this example, a public lookup shows the issue date, current status and current expiry
date. Suppose a pharmacy first received a permit in 2022 and the lookup
shows it as active in 2026. An AI summary says it was active throughout
2024. A gap followed by reinstatement could produce the same display.
Check a dated record for 2024 before making that claim.

VSO thanked the office for identifying the fields. By **22:05 JST on
30 December 2026**, staff at **1 of 27 desks** had replied. **2 desks**
sent automatic notices only, including one where staff access still
requires account setup. Delivery to **24** remained unconfirmed.
VSO sent **28 emails** (27 enquiries and 1 reply).

## Which permit does the listing show?

A second office supplied the lookup and said it had no field guide.
VSO thanked the office. If a directory groups several kinds of outlet
together, copy the permit description from the individual entry. Where
the description is missing, the directory heading alone cannot establish
that the outlet is a pharmacy.

By **23:11 JST on 30 December 2026**, staff at **2 of 27 desks** had
replied. **2 desks** sent **3 automatic notices** between them. One
sent an account setup notice and later a ticket receipt. The receipt
leaves staff access and review unconfirmed. Delivery to **23** remained
unconfirmed. VSO sent **29 emails** (27 enquiries and 2 replies).

## When did the permit cover the new address?

A pharmacy applies to move in April. A later search shows the new
address. An AI summary dates the start of coverage there to April.
The application dates the request. The later entry shows the address
at the time of the search. Neither establishes when coverage began.
Look for a dated decision that connects the permit to the new site.

An office confirmed that its public view does not show the date in
question. VSO thanked the office. By **00:08 JST on 31 December 2026**,
staff at **3 of 27 desks** had replied. **2 desks** sent only automatic
notices and delivery to **22** remained unconfirmed. VSO sent
**30 emails** (27 enquiries and 3 replies).

## Who holds the permit and when was it approved?

A pharmacy trades under one name. A subsidiary owns it and a
parent company owns the subsidiary. Keep the trade name,
direct owner and indirect owner separate. To name the permit
holder, check the permit record itself.

One office helped clarify the ownership example. Another explained
that its public search lacks the processing status assumed in the
exercise. VSO thanked both offices and corrected that assumption.
Keep the issue and renewal details under their own labels. The
first day a reviewer sees a record cannot establish the date of
final approval.

By **02:00 JST on 31 December 2026**, staff at **5 of 27 desks** had
replied. **2 desks** sent only automatic notices (**3 messages**)
and delivery to **20** remained unconfirmed. VSO sent **32 emails**
(27 enquiries and 5 replies).

## Does this number belong to the pharmacy?

A summary assigns a pharmacist’s licence number to the pharmacy
where the person works. An office explained that it licenses
people and facilities separately and uses different initial
letters for their numbers. VSO thanked the office.

Use the prefix as a clue in that register. Check the full number,
record type and holder together. A match to a pharmacist leaves
the facility’s registration open.

By **03:03 JST on 31 December 2026**, staff at **6 of 27 desks**
had replied. The latest desk sent automatic receipts for both the
enquiry and VSO’s reply. **1 desk** sent automatic notices only
(**2 messages**) and delivery to **20** remained unconfirmed.
VSO sent **33 emails** (27 enquiries and 6 replies).

## Where was the pharmacy on the inspection date?

A second office replied about a move. VSO thanked the office and
closed the enquiry. The earlier example asks when the permit began
to cover the new address. Here the question is which site an inspector
visited.

Suppose a register shows the new address in June. The inspection took
place in March. A move in February and a move in April could produce
the same June entry. Look for the site address on the March inspection
record or a dated address history for the same pharmacy. If neither
identifies the site in March, leave the location unconfirmed.

By **00:58 JST on 1 January 2027**, staff at **7 of 27 desks** had
replied. **1 desk** sent automatic notices only (**2 messages**).
Delivery to **19** remained unconfirmed. VSO sent **34 emails**
(27 enquiries and 7 replies).

## 日本語

### 薬局の登録が「非アクティブ」なら、店舗は閉店したのか

架空のヒル薬局の登録が非アクティブになった。AIは「閉店した」と要約した。店名と所在地が一致する別の有効な登録を見せると、今度は「所有者が変わった」と説明した。どこまで資料で確かめられるだろうか。

[ニューヨーク州の検索案内][ny]では、薬局の登録が非アクティブになる事情として、所有者の変更と州内での事業終了の両方を挙げている。表示だけから理由は特定できない。同じ店名と住所でも、登録番号が異なる場合がある。

### 表示と理由を別々に判定する

架空の薬局の登録番号をP17とする。2026年6月30日に、**P17は非アクティブと表示されていたか**。また、**その日の変更理由として所有者変更が記録されているか**。

各行に示した資料だけを使う。日付の指定がなければ6月30日の記録とする。理由を示す資料は演習用に作ったもので、各資料に一つの理由が記載されていると仮定した。実際に各当局がこうした項目を公開しているかは別途確認が必要になる。

| 例 | 資料 | 非アクティブ表示 | 所有者変更が理由か |
| --- | --- | --- | --- |
| A | P17が非アクティブ | はい | 不明 |
| B | Aに加え、同じ店名と住所のP18が有効 | はい | 不明 |
| C | Bに加え、P17の所有者変更を示す記録 | はい | はい |
| D | Aに加え、P17の理由を事業終了とする記録 | はい | いいえ |
| E | Aに加え、P71の所有者変更の記録 | はい | 不明 |
| F | Aに加え、7月2日付のP17の所有者変更の記録 | はい | 不明 |
| G | P71が非アクティブ | 不明 | 不明 |
| H | 6月29日にP17が非アクティブ | 不明 | 不明 |
| I | P17が有効 | いいえ | 不明 |
| J | Aに加え、P17の変更理由を所有者変更とする資料と事業終了とする資料 | はい | 矛盾あり |

**Bの要約例**　「6月30日、P17は非アクティブ、同じ住所のP18は有効と表示されていた。確認した記録からは、P17が非アクティブになった理由は分からない。」

Jでは両方の出典を残し、どちらかが訂正されたかを確かめる。並び順や同じ記録の複製数で理由を決めることはできない。

[確認シート][sheet]は主張ごとに1枚使う。[演習データ][cases]と[検証コード][check]では、登録番号と日付が一致する記録に絞って判定する。「いいえ」には反対の根拠が必要で、該当記録がなければ「不明」とする。リポジトリのルートで `node experiments/pharmacy-records/check.mjs` を実行すると、10例のほかに順序の反転と記録の重複も検証できる。[VAP仕様案][spec]の変更はない。

### 他の公開資料で確認できること

- [テキサス州][tx]は薬局名と所有者名に別々の検索欄を設けている。所有者名の記載だけで店舗数を増やす根拠にはならない。
- [オクラホマ州][ok]の手続き中の表示は、最終承認がまだ出ていないことを示す。検索で最初に見た日と承認日は分けて記録する。
- [テネシー州][tn]では事業者の変更申請と管理薬剤師の届出に別の様式がある。管理薬剤師の交代だけでは、所有者の変更は確認できない。

### 照会結果

VeritasChain Standards Organization（VSO）は、米国26州とワシントンD.C.の薬局免許担当27窓口へ、架空の演習に使える公開資料を個別に照会した。別件で接触した機関の専門部署を含む窓口数である。

2026年12月30日18:41:01（日本時間）時点で、オレゴン州から自動受付が届いた。テネシー州からは、担当者が照会を閲覧するにはアカウントの設定が必要との自動案内があり、登録は行っていない。この27件に対する担当者の回答と不達通知は確認されていない。ほか25窓口への到達は未確認で、送信件数から正式受理や支持を判断することはできない。

### 別件の回答から学べること

コロンビアのColjuegosは、事業者の許可状況について公式の公表情報と公示済みの行政文書を参照するよう案内した。同機関はVAPを含む第三者の枠組みを検証・承認せず、回答によって組織間の関係が生じることもないと説明した。VSOの演習では、[公式一覧][co]にあるドメインと要約中のドメインを照合する。同じブランドでも、別のドメインに許可が及ぶかは未確認として扱う。

### 過去の期間も許可は有効だったか

この例の公開検索には発行日、現在の状態、現在の有効期限が表示されます。架空の薬局が2022年に
初めて許可を受け、2026年の検索結果で「有効」と表示されたとします。AIは2024年を通して
有効だったと要約しました。途中に空白期間があり、その後に有効な状態に戻っても同じ表示に
なり得ます。要約を裏付けるには、2024年の状況が分かる日付入りの記録を確認します。

VSOは表示項目を説明してくれた窓口にお礼を伝えました。**2026年12月30日22時05分**（日本時間）
までに、**27窓口中1窓口**から担当者の返信がありました。自動通知のみの**2窓口**には、
担当者が照会を読むためにアカウント登録が必要な1窓口が含まれます。到達未確認は**24窓口**です。
VSOの送信は照会27通と返信1通の**計28通**です。

### 一覧から許可の種類を特定できるか

別の窓口から検索先の案内があり、項目の解説書は用意していないとの回答を得ました。
VSOはお礼を伝えました。複数の業態を含む一覧では、個別の登録欄から許可種別を
転記します。種別が空欄なら、一覧の見出しだけで薬局と判断することはできません。

**2026年12月30日23時11分**（日本時間）までに、**27窓口中2窓口**から担当者の返信がありました。
自動通知のみは**2窓口、計3通**です。登録案内の後に受付通知を送った窓口があります。
担当者が照会を閲覧し、内容を検討したかは未確認です。到達未確認は**23窓口**です。
VSOの送信は照会27通と返信2通の**計29通**です。

### 移転先で許可が有効になったのはいつか

薬局が4月に移転を申請し、後日の検索で新住所が表示されました。AIの要約は移転先で
許可が有効になったのを4月としています。申請書で分かるのは申請日、検索結果で
分かるのは検索時点の住所です。いつから許可が有効だったかを確かめるには、
移転先と許可を結び付け、効力発生日を示す決定書を探します。

ある窓口から、公開画面に該当の日付は表示されないと回答があり、VSOはお礼を伝えました。
**2026年12月31日0時08分**（日本時間）までに、**27窓口中3窓口**から担当者の返信がありました。
自動通知のみは**2窓口**、到達未確認は**22窓口**です。
VSOの送信は照会27通と返信3通の**計30通**です。

### 許可名義と承認日はどこで確かめるか

ある薬局が屋号を使って営業し、その薬局を所有する会社に親会社があるとします。
屋号、直接所有者、間接所有者は分けて記録します。許可名義は許可記録そのもので確かめます。

ある窓口の説明で、所有関係の例を整理できました。別の窓口によると、演習で想定していた
処理中という表示は公開検索にありません。VSOは両窓口にお礼を伝え、演習の前提を
訂正しました。発行と更新の情報はそれぞれの項目名に沿って記録します。確認者が
初めて記録を見た日だけでは、最終承認日を特定できません。

**2026年12月31日2時00分**（日本時間）までに、**27窓口中5窓口**から担当者の返信が
ありました。自動通知のみは**2窓口**（**3通**）、到達未確認は**20窓口**です。
VSOの送信は照会27通と返信5通の**計32通**です。

### 番号の名義は薬局か薬剤師か

要約が薬剤師の免許番号を勤務先の薬局の番号として記載したとします。ある窓口は、
個人と施設を別々に管理し、番号の先頭に異なる英字を使うと説明しました。
VSOはお礼を伝えました。

この登録簿では先頭の英字を検索の手がかりにします。番号全体と記録の種類、名義を
照合します。薬剤師本人と一致しても、施設の登録は引き続き未確認です。

**2026年12月31日3時03分**（日本時間）までに、**27窓口中6窓口**から担当者の返信が
ありました。今回の窓口からは照会時とお礼の後に自動受付も届きました。
自動通知のみは**1窓口**（**2通**）、到達未確認は**20窓口**です。
VSOの送信は照会27通と返信6通の**計33通**です。

### 検査日に薬局はどこにあったか

移転について別の窓口からも回答が届きました。VSOはお礼を伝えて照会を終えました。
先の例では、移転先で許可が有効になった時期を取り上げました。今回は検査員が
どの店舗を訪れたかを確認します。

六月に検索すると新住所が表示され、検査は三月に行われたとします。移転が二月でも
四月でも、六月の表示は同じになり得ます。三月の検査記録に記載された所在地か、
同じ薬局の日付付き住所履歴を調べます。いずれからも検査日の所在地が分からなければ、
未確認とします。

**2027年1月1日0時58分**（日本時間）までに、**27窓口中7窓口**から担当者の返信が
ありました。自動通知のみは**1窓口**（**2通**）、到達未確認は**19窓口**です。
VSOの送信は照会27通と返信7通の**計34通**です。

[ny]: https://www.op.nysed.gov/services/verifications/online-verification-searches
[tx]: https://www.pharmacy.texas.gov/DBSEARCH/phy_search.asp
[ok]: https://oklahoma.gov/pharmacy/licensees-applications/license-lookup/pharmacies.html
[tn]: https://www.tn.gov/health/licensure/pharm.html
[co]: https://coljuegos.gov.co/publicaciones/306375/juegos-operados-por-internet-autorizados/index.php
[sheet]: ../experiments/decision-and-outcome-worksheet.md
[spec]: ../spec/v1.2/VAP_Framework_Specification.md
[cases]: ../experiments/pharmacy-records/cases.json
[check]: ../experiments/pharmacy-records/check.mjs
