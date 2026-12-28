# How many specialists does the directory show?

**28 December 2026** · [日本語](#日本語) · [Enquiry results](#enquiry-results)

An AI directory tells a patient **“Two specialists are available at the
clinic today.”** It cites two rows from a professional register. How many
people can the reviewer identify, and what does the register say about
their qualifications?

## Count people, credentials and locations separately

In this exercise, the fictional register assigns one stable identifier to
each practitioner. It lists one row per practice location. All names,
codes and dates in the example are synthetic.

| Copy retrieved on 3 June | Practitioner ID | Profession | Location | Specialist field |
| --- | --- | --- | --- | --- |
| Row 1 | P17 | Dentist | East | Blank |
| Row 2 | P17 | Dentist | West | Blank |

On 6 June, the clinic website lists a specialist service at East. On
9 June, a directory editor republishes the two rows without running a
new register search. The editor adds the website text to both profiles.

| Part of the AI claim | Finding | What to check next |
| --- | --- | --- |
| Two people | The two rows identify **one person** in this register. | Retain the register name and the meaning of P17. A number issued by another register may identify someone else. |
| Specialists | **Unknown.** A blank field leaves the qualification open. | Find a specialist entry for that practitioner. The website describes a service at a location. |
| Available today | **Unknown.** The last search was on 3 June. | Check the provider’s schedule for the day in question. A current registration alone cannot establish availability. |

A sentence the records support is **“On 3 June the register listed one
dentist at two locations.”** One practitioner is identifiable. The
number of specialists available today is still unknown. Reporting zero
specialists would also go beyond the evidence.

**Change one fact.** Suppose P17 identifies a practice instead of a person.
Now the two rows establish two locations for one practice. The number of
people becomes unknown. Save the definition of the identifier alongside
the source copy so another reviewer can reproduce that change in the answer.

This is a [VAP v1.2.0 Draft 3][spec] review exercise. Use the
[worksheet][worksheet] to keep the original sentence and the correction
together. The [earlier directory example][previous] looks at which record
a service actually checked when it refreshed a page.

## Enquiry results

On 28 December, the VeritasChain Standards Organization (VSO) sent
**48 individual emails to 48 regulatory offices in 10 jurisdictions**.
Each office received a question about a fictional record within its remit.
VSO asked for public guidance on interpreting the fields, without requesting
any individual’s records or an endorsement.

| Main question | Dental professions | Optometry and dispensing | Total |
| --- | ---: | ---: | ---: |
| Who or what does the entry identify? | 8 | 9 | 17 |
| Which qualification does it support? | 9 | 7 | 16 |
| What period does the evidence cover? | 7 | 8 | 15 |
| **Offices** | **24** | **24** | **48** |

| Jurisdiction | Offices |
| --- | ---: |
| United States | 25 |
| Canada | 12 |
| Hong Kong, Malaysia, Nigeria | 2 each |
| India, New Zealand, Singapore, South Africa, United Kingdom | 1 each |

VSO checked all 48 sent copies. At **19:14:36 JST**, four offices had sent
automatic acknowledgements and three had sent closure or absence notices.
One acknowledgement lacked the original subject and reply reference. VSO
matched it by sender and timing to the only enquiry sent to that mailbox.
For **41 offices**, delivery remained unconfirmed. No delivery failure,
staff answer, assessment or endorsement had been reported at that cutoff.

The geographic count describes this round only. It includes jurisdictions
contacted earlier on other subjects. Office correspondence remains private.

## Which course did the registrant complete?

An office pointed to guidance on required training and renewal. It
explained that it does not provide individual course histories.
VSO thanked the office and outlined the check for the fictional profile.
Read the public entry for registration status. To confirm completion of
a named course, look for a separate record identifying the course and
the participant. If it is missing, leave completion unknown.

At **00:03 JST on 29 December 2026**, **1 of 48** offices had sent a
staff reply, **4** had acknowledged receipt automatically and **3**
had sent closure or absence notices. Delivery remained unconfirmed for
**40**. VSO sent **49 emails** (48 enquiries and 1 reply). VSO did
not request anyone’s course history.

## Whose specialty license?

VSO asked how to check a dental specialty that an AI directory inferred
from a clinic’s description. An office pointed to its public search and
published rules. Staff explained that the search lists dentist licenses
and specialty licenses separately. VSO thanked the office and described
how it would match the specialty entry to the dentist.

Return to the fictional register above, where **P17** identifies a person.
The clinic advertises a service at East. The directory adds the corresponding
specialty to P17’s profile. What can a reviewer confirm on 9 June?

| Evidence available | Finding for P17 |
| --- | --- |
| Dentist entry for P17 and the clinic’s service page | P17 is listed as a dentist. The specialty remains unverified. |
| Add P17’s license for that specialty, valid on 9 June | The specialty is verified for P17 on that date. |
| Change only the specialty license holder to P42 | The specialty is verified for P42. It remains unverified for P17. |

Keep the license type, holder and effective dates together. Even the
second case leaves availability at East on 9 June open. VSO did not
check any individual license or appointment schedule.

**Published follow-ups as of 04:49 JST on 29 December 2026.** This note
now documents staff replies from **2 of 48 offices**. One had already
acknowledged receipt automatically, so **6 of the 7** offices that sent
automatic notices appear here with only those notices. VSO sent **50 emails**
across the exchanges documented here (48 enquiries and 2 replies).
Neither staff response assessed VAP.

## 日本語

### 名簿から専門資格者の人数は分かるか

AIを使った案内サービスが、登録簿の2行を根拠に「この診療所では本日、専門資格を持つ
歯科医師2人が対応できます」と表示しました。登録簿から確認できるのは何人でしょうか。
その人の資格や本日の予定も分かるでしょうか。

この架空の登録簿では、1人に一つの識別子を割り当て、勤務先ごとに1行ずつ表示します。
以下の記号や日付はすべて設例用です。

| 6月3日に取得した記録 | 個人識別子 | 職種 | 勤務先 | 専門資格欄 |
| --- | --- | --- | --- | --- |
| 1行目 | P17 | 歯科医師 | 東院 | 空欄 |
| 2行目 | P17 | 歯科医師 | 西院 | 空欄 |

6月6日、診療所のウェブサイトに東院の専門サービスが掲載されました。
6月9日、案内サービスの編集者は登録簿を再検索せず、保存済みの2行を再掲載し、
両方のプロフィールに専門サービスの説明を加えました。

| AIの記述 | 確認できること | 次に必要な資料 |
| --- | --- | --- |
| 2人 | この登録簿で特定できるのは**1人**です。 | 登録簿の名称とP17の定義を残します。他の登録簿では同じ番号が別人を指すことがあります。 |
| 専門資格 | **不明**です。空欄だけで資格の有無は判断できません。 | 本人に対応する専門資格の記録を調べます。サイトにあるのは東院のサービス案内です。 |
| 本日対応可能 | **不明**です。最後の検索日は6月3日です。 | 当日の担当予定を確認します。有効な登録だけでは当日の予定まで分かりません。 |

この資料から書けるのは**「6月3日の登録簿では、歯科医師1人に2か所の勤務先が記載されていた」**
という一文です。本日対応できる専門資格者の人数は未確認です。0人と断定する根拠もありません。

**条件を一つ変えてみます。** P17が診療所に割り当てられた識別子なら、2行から確認できるのは
一つの診療所の2拠点です。人数は不明に変わります。別の検証者が判定の違いをたどれるよう、
識別子の定義も資料の写しと一緒に保存します。

[VAP v1.2.0 Draft 3][spec]の検証例です。元の一文と訂正文は[記入シート][worksheet]で対応付けます。
[先の名簿の設例][previous-ja]では、画面の更新時に実際に確認された記録を調べます。

### 照会結果

12月28日、VeritasChain Standards Organization（VSO）は、**10の国・地域の48窓口に
個別の技術照会メールを48通**送りました。各窓口が所管する登録情報について架空の例を示し、
読み方の参考になる公開資料を尋ねました。個人の登録情報の提供やVAPへの支持は求めていません。

| 主な問い | 歯科関連 | 検眼・眼鏡関連 | 計 |
| --- | ---: | ---: | ---: |
| 登録が指す人や施設をどう特定するか | 8 | 9 | 17 |
| どの資格まで確認できるか | 9 | 7 | 16 |
| 記録がどの時点や期間を裏付けるか | 7 | 8 | 15 |
| **窓口数** | **24** | **24** | **48** |

| 国・地域 | 窓口数 |
| --- | ---: |
| 米国 | 25 |
| カナダ | 12 |
| 香港、マレーシア、ナイジェリア | 各2 |
| インド、ニュージーランド、シンガポール、南アフリカ、英国 | 各1 |

全48通の送信記録を照合しました。**日本時間19時14分36秒時点**で、自動受付が4窓口、
休業・不在の案内が3窓口です。自動受付のうち1通は元の件名と返信参照情報がなかったため、
送信元と時刻を、その窓口への唯一の照会と照合しました。残る**41窓口**への到達は未確認です。
この時点で不達通知、担当者からの回答、VAPの評価や支持は確認していません。

国・地域数は今回の照会分です。以前に別の分野で照会した国・地域も含みます。
個別の通信内容は非公開です。

### 登録記録から特定の講座の修了は分かるか

窓口から、必須研修と更新要件の案内があり、個別の受講履歴は提供していないとの説明を
受けました。VSOはお礼を伝え、架空のプロフィールを確認する手順を説明しました。
公開欄では登録状況を確認します。特定の講座を修了したことを確かめるには、
講座と受講者を特定できる修了記録が別に必要です。記録がなければ修了の有無は未確認です。

**2026年12月29日0時03分**（日本時間）時点で、**48窓口**のうち担当者の返信が**1窓口**、
自動受付が**4窓口**、休業・不在通知が**3窓口**、到達未確認が**40窓口**です。
VSOの送信は照会48通と返信1通の**計49通**です。個人の受講履歴は求めていません。

### 専門免許は誰のものか

VSOは、AIが診療所のサービス案内から推定した歯科医師の専門資格をどう確認できるか尋ねました。
窓口からは公開検索と関連法令の案内があり、検索結果には歯科医師免許と専門免許が別々に
表示されるとの説明を受けました。VSOはお礼を伝え、専門免許の名義人と歯科医師本人を
照合する方法を説明しました。

上の架空の登録簿で、**P17** が個人を指す場合に戻ります。診療所が東院でのサービスを案内し、
AIがその分野の専門資格をP17のプロフィールに追記しました。6月9日時点で何を確認できるでしょうか。

| 手元の根拠 | P17について確認できること |
| --- | --- |
| P17の歯科医師免許の記録と診療所のサービス案内 | P17が歯科医師であることは確認できる。専門資格は未確認。 |
| その分野の専門免許の記録を追加。6月9日に有効で、名義人はP17 | P17がその日に専門資格を持っていたことを確認できる。 |
| 専門免許の名義人だけをP42に変更 | 専門資格を確認できるのはP42。P17の専門資格は未確認。 |

免許の種類、名義人、有効期間を一緒に記録します。二つ目の例でも、6月9日に東院で対応できたかは
分かりません。VSOは個人の免許や実際の診療予定を調べていません。

**2026年12月29日4時49分（日本時間）時点の公開分**では、**48窓口中2窓口**から担当者の回答が
ありました。うち1窓口からは先に自動受付が届いていました。自動通知があった**7窓口のうち6窓口**は
本記録では自動通知のみです。VSOの送信は公開分で照会48通と返信2通の**計50通**です。
いずれの担当者の回答もVAPを評価したものではありません。

[spec]: https://github.com/veritaschain/vap-spec/blob/283cd4712db75382d6c3579852cdb442f7dfdaff/spec/v1.2/VAP_Framework_Specification.md
[worksheet]: https://github.com/veritaschain/vap-spec/blob/283cd4712db75382d6c3579852cdb442f7dfdaff/experiments/decision-and-outcome-worksheet.md
[previous]: https://github.com/veritaschain/vap-spec/blob/283cd4712db75382d6c3579852cdb442f7dfdaff/disclosures/2026-12-25-vap-professional-registers.md#follow-the-claim-to-the-right-entry
[previous-ja]: ./2026-12-25-vap-professional-registers.md#本日確認済みは何を確認したのか
