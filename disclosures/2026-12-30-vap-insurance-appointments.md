# Does “Inactive” mean the agent’s license expired?

**30 December 2026** · [日本語](#日本語) · [Enquiry results](#enquiry-results)

An AI assistant sees **Inactive** in a New York agent search. It writes, “The agent’s license expired before the quote, so the agent had no appointment with North.” The search took place a day after the quote. How much of that sentence can a reviewer defend?

## Read the field in its own register

The [New York Department of Financial Services search help][ny] distinguishes three facts that the sentence collapses.

| Search field or value | What the help page tells the reviewer |
| --- | --- |
| Inactive, for an agent | The agent is currently licensed. The register has no company appointment on file. |
| Expired | The license is no longer current. |
| Licensed Since | The date may refer to the initial license or to reinstatement. |

A reader who maps “Inactive” to “Expired” loses the distinction between a license and an appointment. Even a correct reading of today’s entry leaves yesterday’s appointment history open.

## Review one quote twice

These are invented records. The IDs are local to the exercise. All times use the same clock. The exercise evaluates claims about records and makes no determination about permission to sell insurance.

**First pass.** Quote Q7 names agent P4 and insurer North at 14:00 on 6 May. A saved search for P4 at 09:00 on 7 May shows “Inactive” and a “Licensed Since” date of 2 March. Only the quote, the search result and the field definitions are available.

> At the 7 May lookup, the register described P4 as licensed with no company appointment on file. We cannot tell from this result whether P4 had an appointment with North at 14:00 on 6 May or whether 2 March was the original issue date.

**Second pass.** A history extract arrives on 8 May. It links P4 to North under appointment A9, effective from 1 April until 16:00 on 6 May. It records the end of the appointment separately from the date the extract was generated.

| Claim | First pass | With the history extract |
| --- | --- | --- |
| The register described P4 as licensed at lookup. | Supported | Supported |
| P4 had an appointment with North at 14:00 on 6 May. | Unresolved | Supported by A9 for P4 and North |
| The 2 March entry was the first license ever issued. | Unresolved | Still unresolved |
| The person who prepared Q7 checked the appointment before sending it. | Unresolved | Still unresolved |

Keep the first review. The later extract changes one finding. It supplies no record of a check by the person who prepared the quote.

**Try changing one field.** Replace North with South on A9. The dates still cover 14:00, but the appointment with North is unresolved again. A reviewer needs both the matching parties and the applicable time interval.

## Three checks before reusing the example

- **What does the view omit?** [Illinois][il] explains that its agency search does not display the lines of authority held by individual agents. An empty field on the agency entry cannot settle which lines an individual holds.
- **Does the source contain history?** [British Columbia’s directory][bc] identifies the agencies a licensee can represent today. It excludes the history of that authority.
- **Where would the evidence be kept?** [Alaska’s appointment guidance][ak] describes lists kept by the parties and says the division does not require an appointment filing. A search of division records alone cannot rule out the relationship.

For each claim, save the jurisdiction, record type, identifiers, field definition, lookup time and effective dates. Where a source omits a field, record that limit. Use the [VAP worksheet][sheet] to keep the two passes separate. The [commit timing exercise][timing] poses a related question about evidence of a check at a specific moment. Both exercises are illustrative and add no requirements to [VAP v1.2.0 Draft 3][spec].

## Enquiry results

VSO sent 50 individual technical questions about insurance registers and licensing records. We counted distinct desks, including departments of institutions contacted previously on other topics. All examples used fictional facts. No individual record search was requested.

| Location | Messages sent | Automated or routine notices by 10:27:25 JST |
| --- | ---: | ---: |
| United States, 40 states and the District of Columbia | 41 | 15 |
| Canada, five provinces | 5 | 4 |
| Hong Kong | 1 | 1 |
| Ireland | 1 | 0 |
| Bermuda | 1 | 0 |
| Cayman Islands | 1 | 0 |
| **Total** | **50** | **20** |

The notices included holiday closures, response estimates and routing guidance. At the cutoff on 30 December 2026 we had seen no substantive replies or delivery failure notices for this group. We cannot confirm delivery to every desk, formal acceptance, technical evaluation or endorsement. The examples above use published guidance available before the enquiries.

## Which insurer appointed the producer?

An office identified the public lookup and explained that the insurer
reports the end of an appointment. VSO thanked the office. For a past
quote, find a dated record connecting that insurer to that producer
on the quote date. A current licence alone leaves the relationship on
that day unverified. The reply did not establish whether all historical
end dates appear in the public view.

Another office pointed to appointment details in a public record.
VSO thanked the office. If the summary view shows only licence status,
check the detailed entry before concluding that the producer has no
appointments. This check does not require private account access.

By **23:16 JST on 30 December 2026**, staff at **2 of 50 desks** had
replied. One had already sent a notice. **19** sent only automatic
or routine notices and **29** had no reply or failure notice. VSO
sent **52 emails** (50 enquiries and 2 replies).

## When did the current designation begin?

One office identified the start date for the current responsible
producer in the agency record. Another explained that a public
lookup shows current appointments without the history needed for
an earlier quote. A third identified systems to consult and later
confirmed that they also provide company information. Identifying
the company still leaves continuity after renewal open. VSO thanked
each office.

Consider an agency renewal in March and a designation effective in
May. That designation began too late to establish who held the role
in March. An earlier term for the same person is still possible.
To check a quote, look separately for evidence that the particular
insurer appointed the producer for the period containing the quote.

By **00:12 JST on 31 December 2026**, staff at **5 of 50 desks** had
sent **6 replies**. **17** desks sent only automatic or routine notices
and **28** had no reply or failure notice. VSO sent **56 emails**
(50 enquiries and 6 replies). Automatic receipts for follow-ups do
not increase the number of staff replies.

## Whose deadline is it?

In a fictional file, an insurer appoints an agency and a producer
who works there. The producer has a renewal deadline. The agency
licence has no expiry date. Keep the two appointments separate by
matching the holder type and the corresponding licence. A blank date
in a partial export would still need checking before a reviewer could
say that no expiry applies.

One office explained the distinction between agency and individual
appointments. Another clarified the absence of an agency expiry date.
A third identified a lookup for company appointments. A work history
alone leaves the current relationship with each insurer open.

A fourth office forwarded the question. Its specialist then explained
that the effective date shown for a designation change is the date
that office processed it. VSO thanked the specialist in a single
reply covering both messages. For that record, read the effective
date directly and keep the request date separate.

By **01:08 JST on 31 December 2026**, **9 of 50 desks** had sent
**11 staff messages**, including the referral and the subsequent
answer. **17** sent automatic or routine notices only and **24** had
no reply or failure notice. VSO sent **60 emails** (50 enquiries
and 10 replies).

## Which agency did the producer join?

Two agencies have similar names. An affiliation entry names one
of them, but the summary links to the other agency’s licence.
Compare the business identifier in both records when available.
If only the names are visible, leave the match open and record
which identifier is missing.

One office described how the business can identify itself and
explained that an affiliation update can follow the change. VSO
thanked the office. The reply did not establish that the same
identifier appears in both public views. A reviewer still needs
evidence of when the affiliation took effect.

By **02:00 JST on 31 December 2026**, **10 of 50 desks** had sent
**12 staff messages**. The latest desk had already sent an automatic
notice. **16** sent only automatic or routine notices and **24** had
no reply or failure notice. VSO sent **61 emails** (50 enquiries
and 11 replies).

## What does an agency affiliation establish?

A summary says that a producer who belongs to an agency has an
appointment with one of its insurers. An office explained that
the individual licence has separate sections for affiliations
and appointments. Check for the named insurer in the appointment
section. An affiliation alone leaves the appointment open.

This example assumes a blank agency field. The follow-up below
covers the exception for limited lines.

Another office explained why its agency view has no lines of
authority. In that register, identify the designated responsible
producer for the quote date. Compare the effective date of the
relevant line on the individual record with the quote date.
A blank agency field cannot establish that every agent lacked
that line. VSO thanked both offices.

By **03:07 JST on 31 December 2026**, **12 of 50 desks** had sent
**14 staff messages**. One of the latest desks had already sent an
automatic notice. **15** sent only automatic or routine notices and
**23** had no reply or failure notice. VSO sent **63 emails**
(50 enquiries and 13 replies).

## What if the agency lists a limited line?

The office that explained the agency search clarified an exception.
Some limited lines can appear on the business record. VSO thanked
the office and corrected its earlier description of an empty field.

Try the same quote with the line visible on the agency record.
Identify the designated responsible producer on that date. Check
the same line and effective date on that person’s licence. If the
individual record is missing, report what the agency entry shows
and leave the individual check open.

By **04:03 JST on 31 December 2026**, **12 of 50 desks** had sent
**15 staff messages**. The clarification came from a desk already
counted. **15** sent automatic or routine notices only and **23**
had no reply or failure notice. VSO sent **64 emails** (50 enquiries
and 14 replies).

## Does a new surname mean a second licence?

An older printout and a later search result show different
surnames. An office explained that a name change leaves the
producer’s licence number unchanged in its register. VSO thanked
the office and clarified that the exercise uses fictional records.
The office did not validate any data.

Compare the numbers in the same register. If they match, keep both
dated names with the licence. Check the effective period separately
before reporting the producer’s status on a particular date.

By **06:01 JST on 31 December 2026**, **13 of 50 desks** had sent
**16 staff messages**. **15** sent automatic or routine notices only
and **22** had no reply or failure notice. VSO sent **65 emails**
(50 enquiries and 15 replies).

## Which line of insurance goes with which insurer?

An office explained that its search shows licence details and
company affiliations separately. Updates can take time to appear.
VSO thanked the office and closed the enquiry.

Suppose the entry lists lines A and B and insurers X and Y.
An AI summary assigns both lines to each insurer. To support the
claim about line A and insurer X, look for a record naming the
agent, insurer X and line A together for the period in question.
If the lists omit the pairing, leave that claim unresolved.

By **02:02 JST on 1 January 2027**, **14 of 50 desks** had sent
**17 staff messages**. **15** sent automatic or routine notices only
and **21** had no reply or failure notice. VSO sent **66 emails**
(50 enquiries and 16 replies).

## 日本語

### 「Inactive」は保険募集人の免許切れを意味するか

ニューヨーク州の保険募集人の検索結果を見たAIが「見積もりの前に免許が失効していたため、ノース社からの委任はなかった」と要約した。画面の表示は「Inactive」。検索したのは見積もりの翌日だ。この説明をどこまで裏付けられるだろうか。

### 表示の意味をその登録簿で確かめる

[ニューヨーク州金融サービス局の検索ヘルプ][ny]では、次の項目を区別している。ここでは、保険会社が募集人を代理人に指定する関係（appointment）を「委任」と表記する。

| 表示 | 読み取れること |
| --- | --- |
| Inactive（保険代理人の場合） | 免許は有効。登録簿に保険会社からの委任の記載がない。 |
| Expired | 現在は免許が有効ではない。 |
| Licensed Since | 初めて免許を受けた日と、免許が復活した日のどちらもあり得る。 |

「Inactive」を「免許切れ」と訳すと、免許の状態と委任の記録を混同してしまう。表示を正しく読めても、前日の委任関係はまだ分からない。

### 同じ見積もりを2回検証する

以下は架空の事例で、識別番号は演習用に設定した。時刻はすべて同じ時間帯で示す。検証の対象は資料から読み取れる事実に限り、保険販売の可否は判断しない。

**1回目**　5月6日14時の見積書Q7に募集人P4と保険会社ノース社の記載がある。翌7日9時に保存したP4の検索結果には「Inactive」とあり、「Licensed Since」は3月2日になっている。手元にあるのは見積書、検索結果、項目の定義だけだ。

> 5月7日の検索時点では、P4の免許は有効で、保険会社からの委任の記載はなかった。5月6日14時にノース社から委任を受けていたか、3月2日が初回の免許取得日だったかは、この資料からは分からない。

**2回目**　5月8日、委任履歴の抜粋が届いた。記録A9には、ノース社からP4への委任期間が4月1日から5月6日16時までと記されている。委任の終了日時と履歴の出力日は別々に記録されている。

| 確かめたいこと | 1回目 | 履歴を入手した後 |
| --- | --- | --- |
| 検索時点でP4の免許が有効と表示されていたか | 確認できた | 確認できた |
| 5月6日14時にノース社からP4への委任があったか | 未確認 | A9の当事者と期間が一致した |
| 3月2日が初回の免許取得日だったか | 未確認 | 未確認 |
| 見積書を作った人が送付前に委任を確認したか | 未確認 | 未確認 |

初回の判断はそのまま残す。後から届いた履歴で変わったのは1項目だけだ。作成者が送付前に何を確認したかは、履歴からは分からない。

**条件を一つ変えてみる**　A9の会社名をサウス社に置き換える。期間内に14時が含まれていても、ノース社からの委任は再び未確認になる。時刻と当事者の両方を照合する必要がある。

### ほかの登録簿でも使う前に確かめる3点

- **画面に表示される範囲**　[イリノイ州][il]の代理店の検索結果には、個々の保険募集人の取扱保険種目が表示されない。代理店の欄が空でも、個人の取扱種目の有無は判断できない。
- **過去の履歴の有無**　[カナダ・ブリティッシュコロンビア州の名簿][bc]には、現在どの代理店を代表できるかが載る。過去の履歴は掲載対象外だ。
- **記録の保管先**　[アラスカ州の案内][ak]では、関係者が委任の一覧を保管し、州当局への委任の届出は必須ではないと説明している。州の記録だけを検索しても委任がなかったとはいえない。

主張ごとに、管轄、記録の種類、識別番号、項目の定義、検索時刻、有効期間を残す。掲載範囲に限りがある場合は、その制約も記す。[VAPの検証シート][sheet]で初回と再確認後の判断を分けて記録できる。[データベースへの確定時刻を検証する演習][timing]も、特定の時点で確認を行った証拠を扱っている。いずれも[VAP v1.2.0 第3草案][spec]に要件を追加するものではない。

### 今回の照会結果

米国40州とワシントンD.C.の41窓口、カナダ5州の5窓口、香港、アイルランド、バミューダ、ケイマン諸島の各1窓口に、架空の事例に基づく質問を1通ずつ送った。過去に別件で連絡した機関の別部署も含む。実在の個人の記録の照会は依頼していない。

| 照会の主題 | 送信数 | 自動返信・定型案内 |
| --- | ---: | ---: |
| 保険会社の委任や代理店への所属 | 15 | 9 |
| 免許・取扱種目・役割の範囲 | 12 | 3 |
| 有効期間と日付の意味 | 9 | 2 |
| 申請・更新・発行の区別 | 8 | 4 |
| 個人や事業者の識別 | 6 | 2 |
| **合計** | **50** | **20** |

2026年12月30日10時27分25秒（日本時間）時点で、年末の休業、回答の目安、連絡先などの案内が届いた。この50通について個別の質問への回答と不達通知は届いていない。全件の到達、正式受理、技術評価、推奨はいずれも確認されていない。検証例には照会前から公開されていた資料を使った。

### どの保険会社が募集人を選任したか

ある窓口から公開検索の案内と、選任の終了は保険会社が届け出るとの説明を受け、
VSOはお礼を伝えた。過去の見積もりでは、見積日にその保険会社と募集人を結び付ける
日付入りの記録を探す。現在の免許だけでは当日の選任関係は分からない。過去の終了日が
すべて公開画面に表示されるかは今回の回答では確認できなかった。

別の窓口からは、選任情報を公開記録の詳細画面で確認できるとの案内があり、VSOは
お礼を伝えた。一覧に免許の状態しか表示されていなくても、選任なしと判断する前に
詳細画面を確認する。この確認に本人用アカウントへのアクセスは必要ない。

**2026年12月30日23時16分**（日本時間）までに、**50窓口中2窓口**から担当者の返信が届いた。
うち一方は先に通知を送っていた。自動通知や定型連絡のみは**19窓口**、返信も不達通知も
ないのは**29窓口**だった。VSOの送信は照会50通と返信2通の**計52通**だった。

### 現在の責任者の指定はいつ始まったか

ある窓口から、代理店の登録情報に現在の責任者の指定開始日が載るとの説明があった。
別の窓口は、公開検索に表示されるのは現在の選任状況で、過去の見積日にさかのぼるには
履歴が足りないと説明した。さらに別の窓口が検索先を案内し、続報で会社情報も掲載されていると
説明した。会社を特定できても更新後に選任が続いたかは未確認である。VSOは各窓口にお礼を伝えた。

例えば、代理店の更新が3月で、現在の責任者の指定が5月に発効したとする。
この指定から3月時点の責任者を特定することはできない。同じ人が以前にも指定されていた
可能性は残る。見積もりについては、その日を含む期間に当該保険会社がその募集人を
選任していたことを示す記録を別に探す。

**2026年12月31日0時12分**（日本時間）までに、**50窓口中5窓口**から担当者の返信が
**6通**届いた。自動通知や定型連絡のみは**17窓口**、返信も不達通知もないのは**28窓口**だった。
VSOの送信は照会50通と返信6通の**計56通**だった。お礼への自動受付は担当者の返信に含めていない。

### その期限は誰に適用されるか

架空の事例で、保険会社が代理店とその所属募集人をそれぞれ選任したとする。
募集人には更新期限があり、代理店の免許には有効期限がない。名義人の種別と
対応する免許情報で二つの選任を区別する。抜粋したデータの日付が空欄なら、
期限の適用がないと判断する前に確認が必要になる。

ある窓口は代理店と個人の選任の違いを説明し、別の窓口は代理店免許に有効期限が
ないことを確認した。さらに別の窓口が保険会社の選任情報の検索先を案内した。
勤務履歴だけでは、各社との選任関係が今も続いているかは分からない。

別の窓口は質問を担当者に転送した。続いて担当者から、責任者の変更について公開記録に
表示される効力発生日は、その窓口が変更を処理した日だとの回答があった。VSOは転送と
回答に対してまとめてお礼を伝えた。この記録では効力発生日の欄を読み、申請日と分けて扱う。

**2026年12月31日1時08分**（日本時間）までに、**50窓口中9窓口**から転送の連絡とその後の
回答を含めて担当者の返信が**11通**届いた。自動通知や定型連絡のみは**17窓口**、
返信も不達通知もないのは**24窓口**だった。VSOの送信は照会50通と返信10通の**計60通**だった。

### 募集人が所属したのはどの代理店か

名前の似た代理店が二つあり、募集人の所属記録にある代理店とは別の代理店の
免許を要約が参照している。両方の記録に事業者の識別番号があれば照合する。
名称しか確認できない場合は同一性の判断を保留し、足りない識別情報を記録する。

ある窓口が、事業者が自身を識別する方法と、所属変更の後に記録が更新される場合が
あることを説明した。VSOはお礼を伝えた。二つの公開画面に共通の識別番号が載るかは
確認できていない。所属変更の効力発生日にも別の裏付けが必要になる。

**2026年12月31日2時00分**（日本時間）までに、**50窓口中10窓口**から担当者の返信が
**12通**届いた。今回の窓口からは先に自動通知が届いていた。自動通知や定型連絡のみは
**16窓口**、返信も不達通知もないのは**24窓口**だった。
VSOの送信は照会50通と返信11通の**計61通**だった。

### 代理店への所属から何が分かるか

代理店に所属する募集人を、その代理店が扱う保険会社の一社が選任したと要約が述べている。
ある窓口によると、個人の免許記録には所属欄と選任欄がある。選任欄に該当の保険会社名が
あるか調べる。所属だけが分かっている場合、選任の有無は未確認とする。

この例では代理店の種目欄が空白とする。限定種目が表示される例外は後述する。

別の窓口は、代理店の画面に取扱種目が表示されない理由を説明した。この登録簿では
見積日時点で責任者に指定されていた募集人を特定し、個人の記録にある該当種目の
効力発生日を見積日と照合する。代理店の欄が空白というだけで、全員がその種目を
扱えなかったとは判断できない。VSOは両窓口にお礼を伝えた。

**2026年12月31日3時07分**（日本時間）までに、**50窓口中12窓口**から担当者の連絡が
**14通**届いた。今回のうち一方の窓口からは先に自動通知が届いていた。自動通知や
定型連絡のみは**15窓口**、返信も不達通知もないのは**23窓口**だった。
VSOの送信は照会50通と返信13通の**計63通**だった。

### 代理店にも限定種目が表示されたらどうするか

代理店の検索について説明した窓口から、例外について補足があった。一部の限定種目は
事業者の記録にも表示されることがある。VSOはお礼を伝え、欄が空白になる場合に
ついて先の説明を訂正した。

同じ見積もりで、代理店側に種目が表示される場合を試す。見積日時点の指定責任者を特定し、
個人の免許で同じ種目とその効力発生日を確かめる。個人の記録がなければ、代理店の記載を
報告し、責任者本人については未確認とする。

**2026年12月31日4時03分**（日本時間）までに、**50窓口中12窓口**から担当者の連絡が
**15通**届いた。今回は集計済みの窓口からの補足だった。自動通知や定型連絡のみは
**15窓口**、返信も不達通知もないのは**23窓口**だった。
VSOの送信は照会50通と返信14通の**計64通**だった。

### 姓が変わると免許も増えるか

古い印刷記録と後日の検索結果で姓が異なる。ある窓口によると、その登録簿では
氏名が変わっても募集人の免許番号は変わらない。VSOはお礼を伝え、架空の記録を
使う演習だと説明した。窓口によるデータの検証は行われていない。

同じ登録簿で免許番号を比較する。一致すれば、同じ免許に両方の氏名とそれぞれの
記録日を残す。特定の日に免許が有効だったかを述べるには、有効期間も調べる。

**2026年12月31日6時01分**（日本時間）までに、**50窓口中13窓口**から担当者の連絡が
**16通**届いた。自動通知や定型連絡のみは**15窓口**、返信も不達通知もないのは
**22窓口**だった。VSOの送信は照会50通と返信15通の**計65通**だった。

### どの保険種目と保険会社が対応するか

担当者によると、検索結果には免許の詳細と保険会社との関係が別々に表示され、
更新が反映されるまで時間がかかる場合がある。VSOはお礼を伝えて照会を終えた。

保険種目の欄にAとB、保険会社の欄にX社とY社があるとする。AIは両社について
両方の種目を扱うと要約した。X社の種目Aを扱うという記述を裏付けるには、
対象期間について募集人、X社、種目Aを結び付ける記録を探す。一覧から
対応関係が分からなければ、この記述は未確認とする。

**2027年1月1日2時02分**（日本時間）までに、**50窓口中14窓口**から担当者の連絡が
**17通**届いた。自動通知や定型連絡のみは**15窓口**、返信も不達通知もないのは
**21窓口**だった。VSOの送信は照会50通と返信16通の**計66通**だった。

[ny]: https://myportal.dfs.ny.gov/nylinxext/psSearchHelp.alice?helpCode=PROSEARCHHELP
[il]: https://idoi.illinois.gov/companies/agent-lookup.html
[bc]: https://www.insurancecouncilofbc.com/licensee-directory/
[ak]: https://www.commerce.alaska.gov/web/ins/Licensees/CompanyAppointments
[sheet]: https://github.com/veritaschain/vap-spec/blob/0454bb73608454e9feae834391985e7f956049e1/experiments/decision-and-outcome-worksheet.md
[timing]: https://github.com/veritaschain/vap-spec/blob/0454bb73608454e9feae834391985e7f956049e1/disclosures/2026-12-30-vap-commit-window.md
[spec]: https://github.com/veritaschain/vap-spec/blob/0454bb73608454e9feae834391985e7f956049e1/spec/v1.2/VAP_Framework_Specification.md
