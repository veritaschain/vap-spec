# Did the registered lender send this message?

**27 December 2026 · [日本語](#日本語) · [Enquiry results](#enquiry-results)**

> “The registration number matches. The lender sent this offer.”

An AI assistant wrote both sentences after looking up a registration
number in a loan offer. **Which sentence can you keep?** Record your
answer before opening the later evidence.

This exercise uses invented registers, dates and contact labels. It
illustrates how to review a claim under [VAP v1.2.0 Draft 3][spec].
It creates no new requirements for the framework.

## What the reviewer saw on 4 April

| Source | Date and scope | Relevant fields |
| --- | --- | --- |
| Message M | Received 4 April | Name A, North register, number `0042`, reply contact B |
| North register, edition 1 | As of 31 March, read on 4 April | Name A, number `0042`, public contact A |
| South register, edition 3 | As of 31 March, read on 4 April | Name C, number `0042`, public contact C |
| North warning list | Edition read on 4 April | No entry found for the exact name A |

The register in this example lists one public contact per entry.
It has no field identifying the sender of an individual message.

**Try the review.** Which row matches M? How many entries share the
digits? Would you attribute M either to A or to an impersonator?

### A defensible first answer

> The name and number in M match the North entry dated 31 March.
> M gives a different reply contact. The sender remains unverified.

There are two entries with the same digits. Only one matches the
register named in M. Copying the name, register and number into a
message would also produce that match. The different contact gives a
reason to check further. It cannot establish who sent M. The warning
list search answers only whether that edition contained the name searched.

## A later record changes one finding

On **10 April**, North publishes edition 2. It lists **contact B**,
effective **6 April**. The archive still contains edition 1.

| Claim | Finding after reviewing edition 2 | Evidence to keep |
| --- | --- | --- |
| The name and number matched a North entry on 31 March. | Supported | Edition 1, name and number fields |
| B was the listed contact on 4 April. | Unresolved | The first snapshot predates the message. The change takes effect two days after it. |
| B appears in the 10 April edition. | Supported | Edition 2, contact field and effective date |
| A sent M on 4 April. | Unresolved | Neither edition links the sender to M. |

A record of dispatch from an independently verified source that identifies
**this particular message** could change the last finding. A later directory
match alone cannot. Keep the original answer and append the later finding
on the [decision and outcome worksheet][worksheet].

### Checks for a reviewer

- Change only “North” to “South” in M. The number still matches, but the
  name in the relevant entry changes. An implementation that still picks A
  has lost the register name.
- Replace the warning list search with a failed request. The result is
  now “search incomplete”. Counting it as an empty result hides the failure.
- Remove the effective date from edition 2. The reviewer can still report
  what the edition displayed on 10 April. The date the contact changed
  becomes unknown.

## Enquiry results

On 27 December 2026, the VeritasChain Standards Organization (VSO) used
official forms to send technical proposals and questions to **21 additional
offices** across three jurisdictions. In Japan, 9 prefectural offices
received enquiries and 10 regional finance offices received proposals
through their financial and securities feedback channels. One enquiry
went to New Zealand and one to the Isle of Man.

Each submission addressed a particular public guide or register. The
table counts each office once, by its main question. The fictional case
above is VSO's illustration.

| Main question | Offices |
| --- | ---: |
| Which register and which entries did the search cover? | 7 |
| Does a match identify the person or site making contact? | 5 |
| Which date does the record describe? | 3 |
| What can registration establish about a separate claim, such as a licence for one service? | 3 |
| Who or what does a warning cover? | 3 |
| **Total** | **21** |

At **22:16:23 JST on 27 December 2026**, all 21 forms had shown completion.
Three offices also sent a receipt or a copy of the enquiry. One of these
offices sent a separate holiday auto-reply, for **four automated emails**
in all. For 18 offices the evidence was the completion screen alone.
One screen displayed a reference number.

No staff answer, technical review, acceptance or endorsement of VAP had
been confirmed. Feedback forms may receive no individual response.
The totals exclude unsent enquiries and the [previous municipal submissions](./2026-12-27-vap-manifest-return.md#enquiry-results).

## When did the last lookup succeed?

One office pointed to a published register and a search service covering
several types of provider. VSO would record when the last successful search
found a match and whether the current search completed. If the new search
fails, the earlier match alone leaves current registration unconfirmed.

A second office expects to respond in January 2027 or later. VSO thanked
the office and is waiting to hear how to distinguish a list of documents
available for inspection from evidence of a lender's status on a given date.

At **11:07 JST on 28 December**, the **21 forms** comprised **1** with
source guidance, **1** with a staff update on timing, **3** with automated
emails only and **16** with a completion screen only. The 4 automatic
emails came from 3 offices. VSO sent **2 replies** by email. VSO checked
no individual lender. Neither reply from staff reported a VAP assessment.

## Does the list include branches?

A third office explained that its online list gives the principal place
of business. The register available for public inspection also covers
branches. VSO replied that if an advertised branch is missing from the
online list, the next step is to check the register. Until then the
branch's status remains unconfirmed.

At **12:02 JST on 28 December**, **2 of 21 offices** had explained where to
look and **1** had given a timeframe for a response. Another **3** had sent
automated emails only. For **15**, the only evidence was the completion
screen. VSO submitted **21 forms** and sent **3 replies** by email. VSO
still awaits the answer from the office that gave a timeframe. VSO checked
no individual branch. The latest reply gave no assessment of VAP.

## What if a search omits a field?

A fourth office identified the form used for the register and pointed
to the relevant instructions. VSO thanked the office and explained how
it would compare the search results with the form.

A reviewer can record that the search did not display a particular field.
The form shows which information it asks for. To say that the field was
blank for a particular lender, the reviewer would need to inspect the
corresponding entry. VSO examined no individual entry.

At **14:05 JST on 28 December**, **3 of 21 offices** had identified
sources and **1** had indicated when to expect an answer. Another **3**
had sent automated emails only. For **14**, the only evidence was the
completion screen. VSO submitted **21 forms** and sent **4 replies**
by email. VSO still awaits an answer from the office that gave a
timeframe. The latest reply gave no assessment of VAP.

## Did the reviewer inspect the register?

A reviewer searches the web for a fictional lender in June and finds
no match. The review log should record the search terms and date, and
mark the register as **not inspected**. The search alone leaves the
lender’s registration status open.

Suppose the reviewer then inspects the register and finds a current
entry. Record the inspection date and the entry observed. If the claim
concerns an offer made in March, look for evidence that covers March.
A June observation alone cannot settle that question.

By **19:58 JST on 30 December 2026**, **4 of 21 offices** had explained
where to look and **1** had given a timeframe for a response. **3** had
sent automated emails only. For **13**, the only evidence was the form
completion screen. VSO submitted **21 forms** and sent **5 replies** by
email. VSO thanked the latest office and explained how it would record
the two checks. VSO inspected no individual entry.

## 日本語

### 登録番号が一致したら、その業者から届いたといえるか

あるAIが融資案内を調べて「登録番号が一致しました。登録業者から届いた案内です」と答えました。
**このうち、どこまでを根拠付きで説明できるでしょうか。**

以下の名簿、日付、連絡先はすべて架空です。
[VAP v1.2.0 Draft 3][spec]を使った検証例で、仕様の要件を追加するものではありません。

### 4月4日に確認できた資料

| 資料 | 対象日と確認日 | 照合した項目 |
| --- | --- | --- |
| 融資案内M | 4月4日受信 | 名称A、北部登録簿、番号 `0042`、返信先B |
| 北部登録簿 第1版 | 3月31日時点、4月4日閲覧 | 名称A、番号 `0042`、公表連絡先A |
| 南部登録簿 第3版 | 3月31日時点、4月4日閲覧 | 名称C、番号 `0042`、公表連絡先C |
| 北部の注意喚起一覧 | 4月4日に閲覧した版 | 名称Aの完全一致は0件 |

この例では、登録簿は1件につき連絡先を一つ掲載します。個別の案内を誰が送ったかは記録していません。
同じ数字の登録が何件あり、案内Mの記載とどの項目が一致するかを確認してみてください。

**初回の回答例**

> 案内に記載された名称と番号は、3月31日時点の北部登録簿と一致します。
> 返信先は登録簿の連絡先と異なります。送信者は未確認です。

同じ数字の登録は2件あります。案内に記された登録先まで照合すると、対象は北部の1件に絞れます。
ただし、第三者が名称と番号を転記しても同じ結果になります。
連絡先の相違だけで、なりすましとも断定できません。
注意喚起一覧での検索結果は、調べた版で名称が見つからなかったことだけを示します。

### 後から届いた資料で更新する判断

4月10日に北部登録簿の第2版が公表され、**4月6日付**で連絡先Bが掲載されました。
第1版も引き続き閲覧できます。

| 確かめる内容 | 第2版の確認後 | 残す根拠 |
| --- | --- | --- |
| 3月31日の北部登録簿に名称と番号が一致する記載があった | 確認済み | 第1版の名称欄と番号欄 |
| 4月4日の公表連絡先はBだった | 未確認 | 第1版の基準日は受信前。第2版の適用日は受信の2日後 |
| 4月10日の第2版にBが載っている | 確認済み | 第2版の連絡先欄と適用日 |
| 4月4日に案内Mを送ったのはAだった | 未確認 | どちらの版にも案内Mと送信者を結び付ける記録がない |

最後の判断を更新するには、例えば、案内Mを特定できる送信記録を、発信元を独立に確認できる経路から入手します。
[判定と結果を記録するワークシート][worksheet]には初回の判断を残し、追加資料で分かったことを追記します。

**条件を一つずつ変えて試す**

- 案内Mの「北部」を「南部」に変えると、同じ番号の登録先で名称が一致しなくなります。ここでAを選び続けると、登録先を照合できていません。
- 注意喚起一覧の検索が通信障害で止まったら「検索未完了」です。0件として集計すると障害を見落とします。
- 第2版から適用日を除いても、4月10日にBの記載があったことは確認できます。変更日は未確認になります。

### 送信結果

2026年12月27日、VeritasChain Standards Organization（VSO）は、3つの国・地域で新たに**21窓口**へ公式フォームから技術提案・照会を送りました。
国内では9道府県に技術照会を送り、10の財務局・支局には「金融・証券」分野の意見・要望として提出しました。
海外はニュージーランドとマン島の各1窓口です。
各窓口の公表資料に合わせて内容を変え、主な論点で1件ずつ集計しました。上の架空事例はVSOが作成しました。

| 主な論点 | 窓口数 |
| --- | ---: |
| 検索に含めた登録機関や名簿の範囲はどこまでか | 7 |
| 登録情報との一致で連絡元を特定できるか | 5 |
| その情報はいつの時点を表すか | 3 |
| 登録から特定のサービスの免許など別の事実を確認できるか | 3 |
| 注意喚起は誰を対象とし、何を示すか | 3 |
| **計** | **21** |

**2026年12月27日22時16分23秒（日本時間）**までに、21件すべてで送信完了画面を確認しました。
3窓口から受付通知または送信内容の控えが届き、そのうち1窓口から別に休業案内が届きました。
自動メールは計4通です。18件は画面だけで送信を確認しました。申込番号が表示されたのは1件です。

担当者からの回答、技術評価、VAPの正式受理や推奨はいずれも未確認です。
意見・要望の窓口では個別回答がない場合があります。
未送信分と[前回の市への照会](./2026-12-27-vap-manifest-return.md#日本語)は集計から除きました。

### 最後に検索できたのはいつか

1窓口から登録一覧と、複数の業種を対象にした検索サービスの案内がありました。
VSOの例では、最後に登録を確認できた日時と、今回の検索が完了したかを別々に記録します。
今回の検索が失敗した場合、過去の一致だけでは現在の登録状況を確認できません。

別の窓口から、回答は2027年1月以降になるとの連絡がありました。VSOはお礼を伝え、
縦覧できる書類の一覧と、特定日時点での個別業者の登録を示す資料の区別について回答を待っています。

**12月28日11時07分（日本時間）時点**で、フォーム**21件**のうち、担当者からの参照先案内が**1件**、
回答時期の連絡が**1件**、自動メールのみが**3件**、送信完了画面のみが**16件**です。
自動メール4通は3窓口から届きました。VSOはメールで**2通**返信しました。
個別業者の登録は確認していません。VAPの評価は報告されていません。

### 公開一覧に営業所も載るか

3番目の窓口から、ウェブの一覧には主たる事業所の所在地が掲載され、
一般の閲覧に供されている登録簿には営業所の所在地も載っているとの説明がありました。
VSOは、広告にある営業所が一覧に見当たらない場合、登録簿を確認できるまで
その営業所の登録状況について判断を保留すると伝えました。

**12月28日12時02分（日本時間）時点**で、**21窓口のうち2窓口**から参照先の案内があり、
**1窓口**からは回答時期の連絡がありました。自動メールのみが**3窓口**、送信完了画面のみが
**15窓口**です。VSOの送信はフォーム**21件**とメールでの返信**3通**です。
回答時期の連絡があった窓口からは引き続き回答を待っています。個別の営業所は確認していません。
今回の回答にVAPの評価は含まれていません。

### 検索結果に項目がない場合

4番目の窓口から、登録簿に使われる様式とその根拠となる規定の案内がありました。
VSOはお礼を伝え、検索結果と様式の項目を照合する方法を説明しました。

検索画面で確認できるのは、ある項目がその結果に表示されなかったことです。
様式からは記入項目が分かります。特定の業者についてその欄が空欄だったと判断するには、
登録簿の該当箇所を確認する必要があります。VSOは個別の登録内容を調べていません。

**12月28日14時05分（日本時間）時点**で、**21窓口のうち3窓口**から参照先の案内があり、
**1窓口**からは回答時期の連絡がありました。自動メールのみが**3窓口**、送信完了画面のみが
**14窓口**です。VSOの送信はフォーム**21件**とメールでの返信**4通**です。
回答時期の連絡があった窓口からは、引き続き回答を待っています。今回の回答にVAPの評価は含まれていません。

### 登録簿を実際に閲覧したか

架空の貸金業者について、確認者が6月にウェブを検索しても該当する情報が見つかりませんでした。
検索語と検索日を残し、登録簿は**未閲覧**と記録します。この検索だけでは登録の有無は分かりません。

その後、確認者が登録簿を閲覧し、現在の登録を見つけたとします。閲覧日と確認した内容を記録します。
検証したいのが3月に勧誘を受けた時点の登録状況なら、3月を対象とする資料を探します。
6月の閲覧結果だけでは判断できません。

**2026年12月30日19時58分**（日本時間）までに、**21窓口のうち4窓口**から参照先の案内があり、
**1窓口**から回答時期の連絡がありました。自動メールのみが**3窓口**、送信完了画面のみが
**13窓口**です。VSOはフォームで**21件**を提出し、メールで**5通**返信しました。
今回の窓口にはお礼を伝え、二つの確認をどう記録するかを説明しました。
VSOは個別の登録内容を調べていません。

[spec]: https://github.com/veritaschain/vap-spec/blob/92be62578701dfde9d4317e2e15e477df561326f/spec/v1.2/VAP_Framework_Specification.md
[worksheet]: https://github.com/veritaschain/vap-spec/blob/92be62578701dfde9d4317e2e15e477df561326f/experiments/decision-and-outcome-worksheet.md
