# Whose licence is on the wall?

**30 December 2026 · [日本語](#日本語) · [Enquiry results](#enquiry-results)**

> An AI summary says, “Both counters hold their own money transmitter licences.”

On 6 October, a reviewer has a licence entry for **L** and a notice issued by **L** for the **North** counter. The notice says **S** operates North on L’s behalf. S also operates **South** under the same brand.

**What can the reviewer say about South on 6 October?** Write one sentence before opening the next record.

<details>
<summary>Open the copy received on 11 October</summary>

The second notice also covers 6 October. L issued it for S at South.
With both the licence entry and this notice, the reviewer can now document S’s role at South on 6 October. Keep the original review open on that point and date the update 11 October. Neither notice establishes whether S has a separate licence.

</details>

The [North Carolina banking regulator’s FAQ][nc] explains who issues the certificate for each location where a licensee uses a delegate. The licensee issues it. One licence can cover multiple locations. The examples below use invented records and identifiers. The two-document test is an exercise design choice. Actual certificates and public registers may show different fields.

## Replay the review

Each example asks about a single day (`on`). The reviewer can use only copies available by `cutoff`. In this exercise an observation covers one day. An empty evidence list leaves the claim **unresolved**. A negative finding needs evidence of its own.

| Cases | Question | Finding |
| --- | --- | --- |
| C1–C2 | Who appears as the licensee? | The entry names L. S’s own licence status remains open. |
| C3–C5 | Which counter can the reviewer link to L? | North on the first review. South after the second copy arrives. Both copies concern 6 October. |
| C6 | What if only the North notice survives? | The missing licence entry leaves one part of the link unverified. |
| P1–P3 | When does P appear on the registry? | The reviewer sees P on the applicant list on 6 October and on the registry on 10 October. The first day of registration remains open. |
| R1–R3 | What did the reviewer actually check? | A web search for Q returned no match on 6 October. A register inspection found Q on 10 October. The inspection tells us nothing conclusive about 6 October. |

Run the [checker](../experiments/transfer-records/check.mjs) from the repository root with Node.js 24. It reads the [12 cases](../experiments/transfer-records/cases.json) locally.

```sh
node experiments/transfer-records/check.mjs
```

The checker prints the record IDs supporting each claim. It repeats each test with reordered, duplicated records and removes each supporting record in turn. It also tests changes to the issuer, operator and day. Use the [review worksheet][sheet] to preserve the initial finding and the reason for a later change.

## Two other ways a date can mislead

**Application and registration.** The Bank of Canada publishes a [list of applicants][app] and a separate [registry of payment service providers][reg]. Record the list searched, the date observed and any effective date the source explicitly gives. The first time a reviewer sees a name can be much later than the event.

**Search and inspection.** An earlier [lender-register enquiry][lender] raised a question about historical status. The [Isle of Man’s public guidance][iom] explains how to inspect the register during office hours. A staff clarification on 30 December described a current register and individual consideration of requests for earlier information. No historical extract was obtained. In R1, save the search terms and the unsuccessful search. In R3, add a separate inspection event. Leave the earlier registration question open.

## Enquiry results

On 30 December, VSO sent **21 individual emails** to money services and financial regulation desks in 19 US states, Guam and Hong Kong. VSO also submitted **one enquiry** through the Bank of Canada’s retail payments supervision contact form. The questions concerned public sources for agent relationships, locations, licence changes and registration dates. Some agencies had received earlier questions on other subjects.

As of 20:13 JST, Hong Kong Customs had automatically acknowledged one email. The Bank of Canada form showed a confirmation and generated a receipt email for the same enquiry. Delivery to the other 20 desks remained unconfirmed. No failure notice or substantive reply to these 22 enquiries had been observed.

These counts describe contact points. The earlier lender-register reply is outside the 22. The exercise is illustrative and makes no claim of regulatory approval or endorsement. The [VAP v1.2.0 Draft 3 specification][spec] is unchanged.

## When did control change?

An office pointed to a checklist and the applicable legislation.
A follow-up explained that the business also reports when the change
has taken place. VSO thanked the office and described how the reviewer
would distinguish the records.

In the exercise, record the filing, the amendment approval and any
notice of no objection separately. If the business later reports
completion, look for the date of execution in that report. The date
someone sent the report may be later. Which dates a member of the
public can see for a particular transaction remains open.

By **23:18 JST on 30 December 2026**, **1 of 22 desks** had sent
**2 staff replies**. **2** sent only automatic confirmations and
delivery to **19** remained unconfirmed. VSO sent **23 emails**
(21 enquiries and 2 replies) and submitted **1 form**. The form
confirmation and receipt concern the same enquiry.

## When did the provider first appear on the register?

A provider appears on a list of applicants. Later a reviewer
finds the same provider on the register. Save the name and date
of each list. A dated entry can show registration on that date.
The reviewer’s first visit cannot establish when the entry first
appeared. Look for a publication history or a dated change record.

An office forwarded the question to another team. VSO thanked
the office. Whether a public source shows the first listing date
remains open. The referral and earlier form receipt concern the
same enquiry.

By **04:03 JST on 31 December 2026**, **2 of 22 desks** had sent
**3 staff replies**, including the referral. **1** sent only an
automatic confirmation and delivery to **19** remained unconfirmed.
VSO sent **24 emails** (21 enquiries and 3 replies) and submitted
**1 form**.

## Did the trade name apply on the receipt date?

An office directed VSO to sources for trade names. It does not
publish a history of when each name first appeared against a licence
number. VSO thanked the office and closed this enquiry. The earlier
question about a provider’s first listing remains separate.

In the exercise, a receipt predates the first directory copy showing
the name. Record the licence number, the name and when the reviewer
saw them together. To apply the name to the earlier receipt, look
for evidence linking them on that date. The first observation alone
cannot date the start of that relationship.

By **02:02 JST on 1 January 2027**, **3 of 22 desks** had sent **4 staff
replies**, including the earlier referral. **1** sent only an automatic
confirmation and delivery to **18** remained unconfirmed. VSO sent
**25 emails** (21 enquiries and 4 replies) and submitted **1 form**.

## Did the same party control the company throughout?

An office explained that its public licence search gives an incomplete
history of control. A company can keep its legal name and identifiers
through a change in control. VSO thanked the office and closed the enquiry.

In the exercise, the same name and licence number appear at the start
and end of a period. Use them to match the company across records.
To establish continuous control, look for dated evidence of who held
control and which intervals each record covers. If a gap remains,
leave continuity unverified.

By **04:03 JST on 1 January 2027**, **4 of 22 desks** had sent
**5 staff replies**, including the earlier referral. **1** sent only an automatic
confirmation and delivery to **17** remained unconfirmed. VSO sent
**26 emails** (21 enquiries and 5 replies) and submitted **1 form**.

## Does the activity identify the licence?

VSO asked how a register would display two licences for the same
company. An office explained that one licence can already cover
the activity in question. VSO thanked the office and explained
how the exercise would distinguish the activity from the licence.

In the exercise, a counter offers currency exchange. Record the
activity, the licence type as displayed and the identifier. An
exchange entry alone leaves a claim about a broader money
transmitter licence unverified. Look for a record naming that
licence and its holder.

By **07:04 JST on 1 January 2027**, **5 of 22 desks** had sent
**6 staff replies**, including the earlier referral. **1** sent only an
automatic confirmation and delivery to **16** remained unconfirmed.
VSO sent **27 emails** (21 enquiries and 6 replies) and submitted
**1 form**.

## 日本語

### 店頭に掲示された証明書は、誰の免許を示すか

AIが「北店と南店はそれぞれ自社の送金業免許を持つ」と要約しました。10月6日に確認できたのは、L社名義の免許記録と、L社が北店に発行した証明書です。北店ではS社がL社の代理で送金業務を行います。南店も同じS社が同じ屋号で運営しています。

**10月6日の時点で南店についてどこまで書けるでしょうか。**

10月11日に南店の証明書が届きました。こちらも10月6日の関係を示しています。これで南店でもS社がL社の代理を務めていたことを資料で確認できます。10月6日の初回判定は「資料不足」のまま残し、11日付で判断を更新します。S社自身が別の免許を持っているかは、引き続き未確認です。

[米ノースカロライナ州の公式FAQ][nc]によると、免許を持つ事業者が代理店の各営業場所に証明書を発行し、一つの免許で複数の場所を扱えます。ここでは架空の資料を使い、免許記録と店舗別の証明書を照合します。この組み合わせは演習用に設定したものです。

| 例 | 確認すること | 判定 |
| --- | --- | --- |
| C1〜C2 | 免許の名義 | 記録が示すのはL社。S社自身の免許の有無は保留。 |
| C3〜C5 | 同じ屋号の別店舗 | 初回に確認できるのは北店。後から届いた資料で、南店についても6日の関係を確認できる。 |
| C6 | 北店の証明書だけが残った場合 | L社の免許記録を照合できないため、確認は未完了。 |
| P1〜P3 | 申請者と登録事業者 | 6日に申請者一覧、10日に登録簿でP社を確認。登録開始日はこの2回の観測だけでは分からない。 |
| R1〜R3 | ウェブ検索と登録簿の閲覧 | 6日の検索では該当なし。10日の閲覧でQを確認。6日の登録状況は保留。 |

[カナダ銀行の申請者一覧][app]と[決済サービス事業者の登録簿][reg]を例に、調べた一覧の名称、閲覧日、資料に明記された効力発生日を分けます。

[マン島の貸金業者登録簿の公式案内][iom]には窓口で閲覧できる時間帯が記載されています。[以前の照会][lender]に対する12月30日の回答では、登録簿は現時点の記録で、過去の情報の照会は個別に検討するとの説明がありました。過去の記録そのものは取得していません。検索で見つからなかったときは検索条件と結果を残し、後日登録簿を閲覧したら、その日付と結果を別に記録します。

[全12例](../experiments/transfer-records/cases.json)は、対象日（`on`）と資料の入手期限（`cutoff`）を分けています。各資料が示す期間は演習上1日です。[検証プログラム](../experiments/transfer-records/check.mjs)を上記のコマンドで実行すると、判定に使えた資料のIDか、保留を示す `unresolved` が表示されます。[記入用シート][sheet]に初回判定と修正理由を残せます。

### 照会状況

12月30日に米国19州、グアム、香港の21窓口に個別メールを送信し、カナダ銀行の小口決済監督窓口に公式フォームで1件提出しました。照会したのは、代理関係、店舗、免許の変更、登録日を確認できる公開資料の有無です。別件で連絡した機関の別部署も含みます。

日本時間20:13までに香港海關から自動受付が届き、カナダ銀行では送信完了画面と受付メールを確認しました。後者は同じ照会のため1件と数えます。残る20件は到達未確認です。今回の22件について、不達通知や担当者による内容面の回答は確認されていません。

22件は今回の照会窓口の数です。マン島からの回答は別件です。当局による承認や推奨を示すものではありません。[VAP v1.2.0 Draft 3の仕様][spec]に変更はありません。

### 経営権が移ったのはいつか

窓口から手続きのチェックリストと法令の案内があり、続報で、事業者は経営権が
移った後にも報告するとの説明がありました。VSOはお礼を伝え、記録の区別を説明しました。

演習では、申請、変更の承認、異議がない旨の通知を分けて記録します。
後日、事業者から完了報告があれば、本文で取引の実行日を確認します。
報告の送信日は実行日より後のことがあります。個別の取引について一般の人が
どの日付を閲覧できるかは未確認です。

**2026年12月30日23時18分**（日本時間）までに、**22窓口中1窓口**から担当者の返信が
**2通**ありました。自動通知のみは**2窓口**、到達未確認は**19窓口**です。
VSOは照会21通と返信2通の**計23通**を送り、別にフォームで**1件**提出しました。
完了画面と受付メールは同じ照会に対応します。

### 登録簿に初めて掲載されたのはいつか

ある事業者が申請者一覧に載り、その後、確認者が登録簿でも同じ事業者を見つけました。
各一覧の名称と日付を保存します。日付のある登録記録は、その日の登録状況を裏付けます。
初めて閲覧した日だけでは初回掲載日は分かりません。公開履歴や日付入りの変更記録を探します。

ある窓口が照会を担当部署へ転送し、VSOはお礼を伝えました。初回掲載日が公開資料で
分かるかは回答待ちです。今回の取次ぎと先のフォーム受付は同じ照会に対応します。

**2026年12月31日4時03分**（日本時間）までに、**22窓口中2窓口**から取次ぎを含めて
担当者の返信が**3通**ありました。自動受付のみは**1窓口**、到達未確認は**19窓口**です。
VSOは照会21通と返信3通の**計24通**を送り、別にフォームで**1件**提出しました。

### 領収書の発行日にその屋号を使っていたか

担当者から屋号の確認先を案内されました。この窓口では、屋号が免許番号に初めて
紐付いた日を示す履歴は公開していません。VSOはお礼を伝え、この照会を終えました。
先の事業者の初回掲載日に関する照会とは別件です。

演習では、屋号を確認できる最も古い登録簿の写しよりも前に領収書が発行されています。
免許番号、屋号、両者を一緒に確認した日を記録します。過去の領収書にその屋号を
当てはめるには、発行日時点の対応関係を示す資料を探します。初めて確認した日だけでは、
いつからその屋号を使っていたかは分かりません。

**2027年1月1日2時02分**（日本時間）までに、**22窓口中3窓口**から先の取次ぎを含めて
担当者の返信が**4通**ありました。自動受付のみは**1窓口**、到達未確認は**18窓口**です。
VSOは照会21通と返信4通の**計25通**を送り、別にフォームで**1件**提出しました。

### 期間を通じて同じ者が会社を支配していたか

担当者によると、公開の免許検索では支配関係の履歴をすべて確認できません。
会社を支配する者が変わっても、法人名や識別番号が変わらない場合があります。
VSOはお礼を伝え、この照会を終えました。

演習では、期間の初めと終わりに同じ法人名と免許番号が記載されています。
これらを使って両記録の会社を照合します。支配関係の継続を確認するには、
誰がいつ会社を支配していたかを示す日付入りの資料を探し、各資料がどの期間を
カバーするかを調べます。空白期間が残れば、継続の有無は未確認とします。

**2027年1月1日4時03分**（日本時間）までに、**22窓口中4窓口**から先の取次ぎを含めて
担当者の返信が**5通**ありました。自動受付のみは**1窓口**、到達未確認は**17窓口**です。
VSOは照会21通と返信5通の**計26通**を送り、別にフォームで**1件**提出しました。

### 業務内容から免許の種類は分かるか

VSOは、同じ会社が二種類の免許を持つ場合の登録簿の表示について尋ねました。
窓口からは、一つの免許で対象業務を行える場合があると説明を受けました。
VSOはお礼を伝え、演習で業務内容と免許の種類を区別する方法を説明しました。

演習では、窓口で両替を扱っています。業務内容、登録簿に表示された免許の種類、
識別番号を別々に記録します。両替の登録だけでは、より広い業務を対象とする
送金業の免許を持つかどうかは未確認です。その免許と名義人を示す記録を探します。

**2027年1月1日7時04分**（日本時間）までに、**22窓口中5窓口**から先の取次ぎを含めて
担当者の返信が**6通**ありました。自動受付のみは**1窓口**、到達未確認は**16窓口**です。
VSOは照会21通と返信6通の**計27通**を送り、別にフォームで**1件**提出しました。

[nc]: https://nccob.nc.gov/financial-institutions/money-transmitters/money-transmitter-frequently-asked-questions
[app]: https://www.bankofcanada.ca/regulatory-oversight/retail-payments/list-of-applicants/
[reg]: https://www.bankofcanada.ca/regulatory-oversight/retail-payments/psp-registry/
[iom]: https://www.gov.im/categories/business-and-industries/oft-licensing-and-registration/moneylenders-registration
[lender]: ./2026-12-27-vap-lender-registers.md
[sheet]: https://github.com/veritaschain/vap-spec/blob/2b67abdbdaeb57c2b9ee1bebe2bc69bd70d775d5/experiments/decision-and-outcome-worksheet.md
[spec]: https://github.com/veritaschain/vap-spec/blob/2b67abdbdaeb57c2b9ee1bebe2bc69bd70d775d5/spec/v1.2/VAP_Framework_Specification.md
