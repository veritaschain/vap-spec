# What does a search with no matches establish?

**28 December 2026** · [日本語](#日本語) · [Enquiry results](#enquiry-results)

A directory is about to publish **“The dietitian has no license.”**
The editor has a screenshot showing zero matches. What else should the
editor ask for?

## Repeat the search with one change

In this fictional register, D17 identifies one dietetics license. A clinic
profile links to D17 and gives its own address in East. The register's
city field describes the address on the license record. The clinic and
the license holder can have different addresses.

| Check | Register version | License | City filter | Response |
| --- | --- | --- | --- | --- |
| A, 10:00 | 8 April | D17 | East | Completed, zero matches |
| B, 10:02 | 8 April | D17 | None | Completed, one match. D17 is active and lists West. |
| C, 10:04 | Unknown | D17 | None | Request timed out before a response arrived |

**A** supports a narrow statement. No entry matched both conditions.
The screenshot alone leaves the license status unresolved.

**B** changes only the city filter on the same register version. A
defensible correction is **“The 8 April register lists D17 as active
in West.”** To connect D17 to the person on the clinic page, compare the
holder details with the profile. The number on that page could be wrong.

**C** adds no evidence about the license. Record the timeout and leave
the match count empty. Substituting zero would turn a failed request
into a claim about the register.

### What to keep for review

Keep the original AI sentence, the register and version, the lookup
time, the fields and filters used, the response state and any returned
count. Record the correction separately. If the register changed between
A and B, the reviewer can no longer attribute the difference to the
city filter alone.

The [VAP review worksheet][worksheet] has space for the initial finding
and a later correction. The [earlier case][previous] shows how to check
a credential on a particular date. Both examples use
[VAP v1.2.0 Draft 3][spec].

## Enquiry results

The VeritasChain Standards Organization (VSO) sent **66 individual
emails to 66 regulatory offices in eight jurisdictions** on 28 December.
Each office was asked for a public reference or search instruction
related to a fictional AI summary. No individual license check was
requested.

| Main question | Psychology | Chiropractic | Dietetics and nutrition | Total |
| --- | ---: | ---: | ---: | ---: |
| What could explain a search with no matches? | 9 | 8 | 8 | 25 |
| Which title or qualification does the record support? | 6 | 6 | 9 | 21 |
| Which date or period does the result cover? | 7 | 7 | 6 | 20 |
| **Offices** | **22** | **21** | **23** | **66** |

VSO contacted 46 offices in the United States, 12 in Canada, three in
New Zealand and one each in Barbados, Bermuda, Hong Kong, Malta and
the United Kingdom. Some jurisdictions were included in earlier rounds
on other subjects.

VSO checked every recipient and message body in sent mail. By **19:38:08 JST
on 28 December**, VSO had matched **20 authenticated automatic replies**
to 20 offices. Eight acknowledged receipt, eight gave holiday or absence
information and four provided instructions or response times. Each office
appears once. A notice that also confirmed receipt counts as an acknowledgement.

Four of the 20 replies lacked message references. VSO matched the
authenticated sender address and the original subject in each case.
Three others came from a different mailbox at the same domain and
referenced the original message.

One further notice matched the subject and original message identifier
but failed sender authentication. VSO left receipt unconfirmed for that
office. The other **45 offices** had sent no observed reply or failure
notice. VSO had seen no delivery failure, staff answer, technical
assessment or formal acceptance in this round. Automated notices do
not indicate endorsement. Contact details and correspondence remain private.

## Whose credential does the entry describe?

Two offices pointed VSO to public sources. VSO thanked each office and
explained how a reviewer could check two fictional directory entries.

- **Title.** Keep the credential as displayed beside the AI wording.
  A change from nutritionist certification to dietitian licensure changes
  the qualification the directory claims.
- **Holder.** Find the holder named on the license. An entry for a
  facility leaves the individual practitioner’s license unverified.

At **23:17 JST on 28 December 2026**, staff at **2 of 66** offices had replied.
One had already sent a closure notice. The other had sent no notice.
That leaves **19** with authenticated automatic notices only, **1**
with an unauthenticated notice and **44** with no observed reply or
failure notice. VSO sent **68 emails** (66 enquiries and 2 replies).
Neither reply reported an individual assessment or a test of VAP.

## When was the licence checked?

A third office identified a public licence search. VSO thanked the
office and described a fresh lookup for the fictional example. Record
when the search ran and which dates the entry covers. A publisher
can give last year’s result a new page date without checking the
licence again. Keep that publication date separate from both the
lookup time and the period of validity.

At **00:03 JST on 29 December 2026**, **3 of 66** offices had sent staff
replies. **19** had sent authenticated automatic notices only and **1**
had sent a notice whose origin VSO could not verify. **43** had sent no
reply or failure notice. VSO sent **69 emails** (66 enquiries and 3 replies).
The office identified a source. VSO did not check a person’s licence.

## Was the licence active on the service date?

A fourth office pointed VSO to the public search and asked what the enquiry meant.
VSO gave a fictional service date and asked whether the search shows dates or a history
that covers it. At 02:30 JST, VSO was waiting for the list of fields.
The question requires no personal lookup.

Try two histories. In one, the licence was active in March. In the other, it first
took effect in April. Both can show an active licence today. A current status alone
cannot decide between them. Look for a record covering the day of service.

By **02:30 JST on 29 December 2026**, staff at **4 of 66 offices** had replied.
**19** had sent authenticated automatic notices only, **1** had sent a notice of
unverified origin and **42** had sent no reply or failure notice. VSO sent
**70 emails** (66 enquiries and 4 replies), including the clarification.

## What did the two dates resolve?

The same office confirmed that the search shows the original licensure date and
the expiry date. VSO thanked the office and explained how it would use those fields.
This answered the question about the search. No individual licence was checked.

For the March example above, first issue in April rules out coverage by that licence
in March. First issue in January and expiry in December put the service date within
the range. A gap could still include that day. Check the status history before
reporting that the licence was active then.

By **03:05 JST on 29 December 2026**, the number of offices with staff replies remained
**4 of 66**. **19** had sent authenticated automatic notices only, **1** had sent a
notice of unverified origin and **42** had sent no reply or failure notice.
VSO sent **71 emails** (66 enquiries and 5 replies).

## What did the name search miss?

VSO clarified the question with a fictional nickname and thanked the office
after a follow-up. The exercise below is VSO’s own example. It describes
no particular search service.

A directory lists a psychologist as **Max Vale** and gives license **P17**.
Use one version of a fictional register with exact matches in each field.

| Field selected | Value entered | Result | What the reviewer can report |
| --- | --- | --- | --- |
| Given name | Max | 0 matches | No entry has that exact given name. |
| Family name | Vale | 2 matches, P17 and P42 | The surname leaves two candidates. |
| License number | P17 | 1 match, Maxwell Vale, active | The register lists P17 as active on the lookup date. |

Keep each field and value with its result. The first search cannot support
a claim that the psychologist is unlicensed. The last one establishes the
status of P17. Before attributing it to the person in the directory, check
that the profile and the register identify the same holder.

By **04:39 JST on 29 December 2026**, staff at **5 of 66 offices** had replied.
One office moved from automatic notices only to staff replies. VSO counted
it once across the clarification, the follow-up and repeated notices.
**18** offices sent authenticated automatic notices only,
**1** sent a notice of unverified origin and **42** sent no reply or failure
notice. VSO sent **73 emails** (66 enquiries and 7 replies).

## Who holds the specialty credential?

An office directed VSO to public rules for the profession. VSO
thanked the office and explained how to separate two claims.

In the fictional register above, D17 identifies a dietetics license.
The clinic offers a pediatric service. A summary adds a specialty
certification to the holder’s profile. Keep the service on the clinic
page. Before adding the specialty to the profile, look for a credential
that names both the holder and the specialty. The question remains open
even if D17 is active.

By **03:01 JST on 30 December 2026**, staff at **6 of 66 offices** had
replied. **18** sent authenticated automatic notices only, **1** sent
a notice of unverified origin and **41** sent no reply or failure notice.
VSO sent **74 emails** (66 enquiries and 8 replies).

## Whose name did the reviewer search for?

A directory searches for a clinic by its trading name and gets
no matches. Its summary says everyone working there lacks a
licence. Save the query, the search field and the result. For
a claim about a practitioner, look for a record linked to that
person. The original query leaves each person’s status open.

An office pointed VSO to a public lookup. VSO thanked the office
and described the limit of the fictional search. The exchange
did not establish how the live service matches clinic names.

By **05:01 JST on 31 December 2026**, staff at **7 of 66 offices**
had replied. **18** sent authenticated automatic notices only, **1**
sent a notice of unverified origin and **40** sent no reply or
failure notice. VSO sent **75 emails** (66 enquiries and 9 replies).

## How many offices have now replied?

By **06:00 JST on 1 January 2027**, staff at **8 of 66 offices**
had replied. VSO thanked the latest office and closed that enquiry.
A staff reply now accounts for the office previously listed only
under a notice of unverified origin. The earlier notice remains
unverified. Automatic messages add no further offices.

**18** offices sent authenticated automatic notices only and **40**
sent no reply or failure notice. VSO sent **76 emails** (66 enquiries
and 10 replies).

## 日本語

### 名簿検索で該当なし。どこまで言えるか

ある紹介サイトが、検索結果が0件だった画面を根拠に「この栄養士は免許を持っていない」と
掲載しようとしています。編集者は、公開する前に何を確認すべきでしょうか。

架空の名簿で、D17は一つの栄養士免許を指す番号です。クリニックの紹介ページには
D17と、クリニックの所在地である東市が載っています。一方、名簿の市名は免許に
登録された住所を指します。両者が同じとは限りません。

| 照会と時刻 | 名簿の版 | 免許番号 | 市の指定 | 結果 |
| --- | --- | --- | --- | --- |
| A　10時00分 | 4月8日版 | D17 | 東市 | 検索完了。該当0件。 |
| B　10時02分 | 4月8日版 | D17 | なし | 検索完了。該当1件。D17は有効で、登録地は西市。 |
| C　10時04分 | 不明 | D17 | なし | 応答を受け取る前にタイムアウト。 |

**A** から分かるのは、二つの条件を同時に満たす記録がなかったことです。
免許の有無はまだ分かりません。

**B** では名簿の版を変えず、市の指定だけを外しました。記事には、
**「4月8日版の名簿で、免許D17は有効と表示され、登録地は西市だった」**と書けます。
紹介ページの番号に誤記がある可能性もあるので、本人の資格として紹介する前に
名簿の名義とプロフィールを照合します。

**C** は免許について新しい情報を与えません。タイムアウトを記録し、該当件数は空欄にします。
ここに0を入れると、通信の失敗が「名簿に該当なし」という記録に変わってしまいます。

#### 再確認できるように残す項目

AIの原文、名簿名と版、照会時刻、検索項目と絞り込み条件、処理の成否、返された件数を残し、
訂正文は別に保存します。AとBの間に名簿が更新された場合、市の指定だけが結果を変えたと
断定することはできません。

[検証用ワークシート][worksheet]に最初の判断とその後の修正を記入できます。
[前回の例][previous-ja]では、ある時点での資格の確認方法を扱いました。
どちらも[VAP v1.2.0 Draft 3][spec]を使った検証例です。

### 照会結果

12月28日、VeritasChain Standards Organization（VSO）は、**8つの国・地域の66窓口**に
1通ずつメールを送りました。架空のAI要約を示し、各窓口の所管に応じて、参照できる公開資料や
検索方法を尋ねました。実在する個人の免許照会は依頼していません。

| 主な照会内容 | 心理職 | カイロプラクティック | 栄養士・栄養分野 | 計 |
| --- | ---: | ---: | ---: | ---: |
| 該当なしと表示された際に何を確認するか | 9 | 8 | 8 | 25 |
| 記録が裏付ける職名や資格は何か | 6 | 6 | 9 | 21 |
| 検索結果がどの時点・期間を示すか | 7 | 7 | 6 | 20 |
| **窓口数** | **22** | **21** | **23** | **66** |

米国46、カナダ12、ニュージーランド3、バルバドス、バミューダ、香港、マルタ、
英国が各1窓口です。過去に別分野で照会した国・地域も含みます。

送信済みの全件で宛先と本文を確認しました。**12月28日19時38分08秒（日本時間）**時点で、
**20窓口から送信元を認証できた自動返信**がありました。受信確認8件、休業・不在の案内8件、
手続や回答時間の案内4件です。1窓口を1件とし、受信確認と休業案内を兼ねるものは
受信確認に含めました。

このうち4件は返信元を示す参照情報がなかったため、認証済みの送信元アドレスと元の照会の
件名で照合しました。別の3件は同じドメインの別アドレスから届き、元のメールへの参照が
一致しました。

ほかに1件、件名と元のメールの識別情報が一致したものの、送信元の認証を通らなかった通知があり、
この窓口の受信は未確認としました。残る**45窓口**では返信も不達通知も確認していません。
今回の照会で不達通知、担当者からの回答、技術評価、正式受理は確認されていません。
自動返信はVAPへの支持を示すものではありません。連絡先と個別の通信内容は非公開です。

### 名簿は誰のどの資格を示しているか

2窓口から公開情報の案内が届きました。VSOはそれぞれにお礼を伝え、
架空の名簿の記載を確かめる方法を説明しました。

- **資格名**　名簿の表記をそのままAIの文と並べます。nutritionistの認定を
  dietitianの免許と言い換えると、名簿が示す資格の種類まで変わります。
- **名義**　免許の名義を確認します。施設名義の記録だけでは、個々の施術者が
  免許を持っているかは未確認です。

**2026年12月28日23時17分**（日本時間）時点で、**66窓口**のうち**2窓口**から担当者の返信がありました。
一方は休業通知が届いていた窓口、もう一方はそれまで通知のなかった窓口です。
送信元を確認できた自動通知のみが**19窓口**、送信元未確認の通知が**1窓口**、
返信も配信失敗通知もないのが**44窓口**です。VSOは照会66通と返信2通の**計68通**を送りました。
いずれの窓口からも個人の資格についての判断やVAPの試験結果は示されていません。

### 免許を確認したのはいつか

3窓口目から免許の公開検索を案内されました。VSOはお礼を伝え、架空の例では
改めて検索し、検索した日時と記載の対象期間を残すと説明しました。昨年の結果を再掲載しても、
免許を再確認したとは限りません。掲載日、検索日時、有効期間を別々に記録します。

**2026年12月29日0時03分**（日本時間）時点で、**66窓口**のうち**3窓口**から担当者の返信が
ありました。送信元を確認できた自動通知のみが**19窓口**、送信元未確認の通知が**1窓口**、
返信も配信失敗通知もないのが**43窓口**です。VSOの送信は照会66通と返信3通の**計69通**です。
先方は参照先を案内しました。VSOは個人の免許を照会していません。

### サービス提供日に免許は有効だったか

4窓口目の担当者から公開検索の案内と、照会の意図を確認したいとの連絡がありました。
VSOは架空のサービス提供日を示し、その日を含む期間や履歴が検索結果に表示されるかを尋ねました。
日本時間2時30分の時点では、検索項目についての回答を待っていました。個人の免許を調べる必要はありません。

3月に免許が有効だった場合と、4月に初めて有効になった場合を比べます。
今検索するとどちらも有効と表示され得ます。現在の状態だけでは区別できないため、
サービス提供日を含む期間の記録を探します。

**2026年12月29日2時30分**（日本時間）時点で、**66窓口中4窓口**から担当者の回答がありました。
送信元を確認できた自動通知のみが**19窓口**、送信元未確認の通知が**1窓口**、
返信も配信失敗通知もないのが**42窓口**です。VSOの送信は今回の補足を含め、照会66通と返信4通の**計70通**です。

### 二つの日付で何が分かったか

同じ窓口から、公開検索で初回の免許取得日と有効期限が分かると回答がありました。
VSOはお礼と二つの日付の使い方を伝えました。検索項目についての質問は解決しました。
個人の免許は調べていません。

上の3月の例では、初回の免許取得が4月なら、その免許は3月のサービス提供日を対象にできません。
初回の取得が1月で期限が12月なら、提供日はその範囲に入ります。ただし途中で無効だった期間に
提供日が含まれる可能性があるため、当日有効だったと記載するには状態の履歴を確認します。

**2026年12月29日3時05分**（日本時間）時点で、担当者から回答のあった窓口は**66窓口中4窓口**のままです。
送信元を確認できた自動通知のみが**19窓口**、送信元未確認の通知が**1窓口**、
返信も配信失敗通知もないのが**42窓口**です。VSOは照会66通と返信5通の**計71通**を送りました。

### 名前での検索は何を見落としたか

VSOは架空の愛称を例に質問の意図を補足し、追加の回答にお礼を伝えました。
以下はVSOが作成した演習です。特定の検索サービスの仕様を示すものではありません。

心理職の紹介ページに **Max Vale**、免許番号 **P17** とあるとします。
同じ版の架空の登録簿で、指定した欄に完全一致する値を検索します。

| 検索欄 | 入力値 | 結果 | 確認できたこと |
| --- | --- | --- | --- |
| 名 | Max | 0件 | 名が入力値に完全一致する登録はない。 |
| 姓 | Vale | 2件、P17とP42 | 姓だけでは候補が2件残る。 |
| 免許番号 | P17 | 1件、Maxwell Vale、有効 | 検索日に登録簿でP17は有効と表示された。 |

検索欄と入力値を結果ごとに残します。最初の検索だけで無免許とは判断できません。
最後に確認できたのはP17の状態です。紹介ページの人物の免許と判断するには、
ページの人物と登録簿の名義人が一致するかを別途確認します。

**2026年12月29日4時39分**（日本時間）までに、**66窓口中5窓口**から担当者の返信がありました。
質問の補足と追加の回答は、それまで自動通知のみだった同じ窓口とのやり取りです。
繰り返し届いた自動通知も含めて1窓口と数えます。送信元を確認できた自動通知のみが**18窓口**、
送信元未確認の通知が**1窓口**、返信も配信失敗通知もないのが**42窓口**です。
VSOは照会66通と返信7通の**計73通**を送りました。

### 専門資格を持つのは誰か

窓口から職種に関する公開規則を案内され、VSOはお礼を伝え、二つの記述の確認方法を示しました。

冒頭の架空の名簿で、D17は栄養士免許の番号です。クリニックが小児向けサービスを提供し、
AI要約がD17の名義人の紹介に小児分野の専門認定を加えました。サービスの記載は施設の紹介に残します。
個人の紹介に専門認定を加える前に、本人と専門分野が明記された資格記録を探します。
D17が有効でも、それだけでは専門認定は未確認です。

**2026年12月30日3時01分**（日本時間）までに、**66窓口中6窓口**から担当者の返信がありました。
送信元を確認できた自動通知のみが**18窓口**、送信元未確認の通知が**1窓口**、
返信も配信失敗通知もないのが**41窓口**です。VSOの送信は照会66通と返信8通の**計74通**です。

### 誰の名前で検索したか

名簿の作成者がクリニックの屋号で検索すると該当がなく、要約には勤務者全員が
無免許と書かれました。検索語、検索欄、検索結果を保存します。個人の免許について
記載するには、その人に結び付く記録を探します。元の検索だけでは各人の資格の有無は
分かりません。

ある窓口から公開検索の案内があり、VSOはお礼を伝えて、架空の検索例から判断できる
範囲を説明しました。実際の検索サービスが施設名を照合する仕組みは確認していません。

**2026年12月31日5時01分**（日本時間）までに、**66窓口中7窓口**から担当者の返信がありました。
送信元を確認できた自動通知のみが**18窓口**、送信元未確認の通知が**1窓口**、
返信も不達通知もないのが**40窓口**です。VSOの送信は照会66通と返信9通の**計75通**です。

### 担当者から回答があった窓口は何件か

**2027年1月1日6時00分**（日本時間）までに、**66窓口中8窓口**から担当者の回答がありました。
VSOは今回の回答にお礼を伝え、照会を終えました。以前は発信元未確認の通知だけがあった
窓口を、担当者から回答のあった窓口に移しました。先の通知自体は未確認のままです。
自動通知が別に届いても窓口数は増えません。

発信元を確認した自動通知のみは**18窓口**、回答も不達通知もないのは**40窓口**です。
VSOの送信は照会66通と返信10通の**計76通**です。

[spec]: https://github.com/veritaschain/vap-spec/blob/7fdc5a5b58a08c56d4db6c71e4f6f138f8a9828c/spec/v1.2/VAP_Framework_Specification.md
[worksheet]: https://github.com/veritaschain/vap-spec/blob/7fdc5a5b58a08c56d4db6c71e4f6f138f8a9828c/experiments/decision-and-outcome-worksheet.md
[previous]: https://github.com/veritaschain/vap-spec/blob/7fdc5a5b58a08c56d4db6c71e4f6f138f8a9828c/disclosures/2026-12-28-vap-therapy-registers.md
[previous-ja]: https://github.com/veritaschain/vap-spec/blob/7fdc5a5b58a08c56d4db6c71e4f6f138f8a9828c/disclosures/2026-12-28-vap-therapy-registers.md#日本語
