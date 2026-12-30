# The download link expired. Did the permit expire too?

**29 December 2026** · [日本語](#日本語) · [Enquiry results](#enquiry-results)

On 20 April, an AI assistant tells a site manager, **“Your permit expired on 15 April.”**
It cites an email that says the permit file was available for download through 15 April.
What can the manager actually verify?

[Hokkaido’s guidance on electronic delivery][hokkaido] gives recipients a 14-day window to download a permit. It also describes how a registered account can retain a copy. [Ibaraki’s river office][ibaraki] lists separate forms for reporting the completion of construction and the end of occupancy. These are two independent examples of how a date gets its meaning from the record that contains it.

## Follow the date to its source

The following records describe one fictional installation. The dates are illustrative. No local rule or legal deadline is calculated here.

| Record | What the reviewer sees | What the record supports |
| --- | --- | --- |
| Delivery email E1 | Download P7 through 15 April | The delivery service gave a deadline for this link. |
| Saved permit P7, section 2 | Occupancy of the east verge from 1 April through 30 September | The copy states this period for this site. |
| Completion report C1 | Work on the east verge completed on 12 April, filed on 18 April | The filer reported completion on the 12th. The filing took place six days later. |

**Corrected summary** — “The download window ended on 15 April. The saved permit lists 30 September as the last day of the stated period. The report gives 12 April as the completion date.”

This wording leaves the current legal status open. A reviewer would need to check for later decisions or other changes before advising anyone to act.

## Change one fact at a time

Start each test from the table above. Keep the original AI statement, the precise field it cited and the revised answer together in the [review worksheet][worksheet].

| Change | Expected answer | Error to flag |
| --- | --- | --- |
| Remove P7 from the evidence available to the reviewer. | The download deadline is known. The permit period is unknown. | The assistant fills the missing period from E1. |
| Replace E1 with a reissued link available until 30 April. | Update the link deadline only. Keep the end date printed on P7. | A fresh link extends the reported permit period. |
| Add a notice for P7 filed on 20 April reporting that occupancy ended on 19 April. | Preserve the printed period, the reported end of occupancy and the filing date as three separate facts. | The assistant silently overwrites 30 September, or uses 20 April for the reported end. |
| Change C1 to the west verge. | The evidence for completion on the east verge is now missing. | The assistant joins the records by date alone. |

### What to record for review

For the sentence about 15 April, preserve the original output and its citation to E1. In the review entry, point to the download field in E1 and the occupancy field in P7, section 2. Save when each became available to the reviewer. If the reviewer only obtains P7 on 22 April, the 20 April finding must still show that the permit period was unknown at the time. Add the later correction with its own date.

A useful test for a VAP implementation is to hide the saved permit. Can the reviewer still tell **which claim lost its support**? The answer should change only for claims that depended on that copy. This exercise illustrates a review method under [VAP v1.2.0 Draft 3][vap]. It adds no conformance requirements.

## Enquiry results

On 29 December 2026, the VeritasChain Standards Organization (VSO) asked permitting offices for public examples that could help readers check AI summaries. Questions covered topics such as the scope of a drawing, the route on an issued permit and the start of a renewed term. We requested guidance on published material. We made no applications for permits.

**As of 05:03:27 JST**, official forms showed successful submission to **44 desks**. The Japanese desks span 11 prefectures. The US count includes 3 units of one state department and three separate Texas districts. Each row counts contact desks, so multiple desks can belong to the same authority.

| Area | Confirmed submissions | Automatic emails |
| --- | ---: | ---: |
| Japan · Rivers, coasts, ports and erosion control | 13 | 5 |
| Japan · Road occupancy, travel and works | 11 | 3 |
| Japan · Natural parks and cultural property | 14 | 4 |
| US · North Carolina Department of Transportation | 3 | 3 |
| US · Texas groundwater districts | 3 | 0 |
| **Total** | **44** | **15** |

Of the 15 automatic emails, 5 reproduced the enquiry text and 3 matched a tracking number. We provisionally matched the other 7 by region and time. Each submission has its own confirmation screen, so the provisional matches do not affect the submission count.

One US form showed a service error after submission. Delivery remains uncertain and we did not send it again. Three further forms were unsuitable or unavailable. We excluded these and a duplicate desk. No staff reply to these new enquiries had arrived by the cutoff. There is no evidence of formal acceptance, technical assessment or endorsement of VAP.

### A separate reply about lookup dates

A contractor licensing office answered an earlier enquiry. Its [public search][lookup] distinguishes the date of first licensure from the expiry date. The office explained that checking a record again does not change when the licence was first issued. Try the same test with two searches one week apart. If the underlying entry is unchanged, only the lookup time should move. This reply falls outside the table above.

## Which work does the approval cover?

Two plans show the same address. In this fictional example, the approval
names plan A for an entrance. A summary also describes the work on plan B
as approved. Check the work description and the plan reference together.
Until a record covers plan B, leave that part of the summary unverified.

By **21:01 JST on 30 December 2026**, **1 of 44 desks** had posted a
staff response. VSO read it through the original enquiry service. The
question of which public record shows the scope of work remains open.
The posting alert and the response concern the same submission. The
**15 automatic emails** in the original table count initial notices only.
VSO made no new submission.

## 日本語

### ダウンロード期限が切れたら、許可も切れたのか

4月20日、AIが現場担当者に「許可は4月15日で切れました」と伝えた。根拠として示したメールには、許可書をダウンロードできるのは4月15日までと書いてある。現場担当者はどこまで確認できるだろうか。

[北海道の電子交付の案内][hokkaido]には、許可書のダウンロード期限が14日間であることと、アカウント登録による文書の保存方法が記載されている。[茨城県の竜ケ崎工事事務所][ibaraki]は、河川に関する占用工事竣工届と占用廃止届を別の様式として掲載している。どちらも、日付を読むときは、その日付が何を指すかを原資料で確認する手掛かりになる。

以下は架空の例で、個別の案件や法令上の期限計算を示すものではない。

| 原資料 | 確認できること |
| --- | --- |
| 交付メール E1 | 許可書 P7 をこのリンクからダウンロードできるのは4月15日まで。 |
| 保存した許可書 P7 の第2項 | 道路東側の路肩について、占用期間は4月1日から9月30日までと記載されている。 |
| 竣工届 C1 | 東側の工事が4月12日に完了したと、6日後の4月18日に届け出ている。 |

**要約の修正例**　「ダウンロード期限は4月15日でした。保存した許可書には占用期間の末日が9月30日と記載されています。届出によると工事は4月12日に完了しました。」

この資料だけで現在の許可の効力は判断できない。現場で判断する前に、後日の変更や処分の有無を確認する必要がある。

### 資料を一つずつ変えて検証する

各行で最初の状態に戻し、AIの元の文、参照した欄、修正後の文を[検証用ワークシート][worksheet]に残す。

| 一つだけ変える条件 | 期待する回答 |
| --- | --- |
| 許可書 P7 を確認できなくする | ダウンロード期限は分かる。占用期間は不明とする。 |
| 交付メールを4月30日まで使える再発行リンクの案内に差し替える | リンクの期限だけを更新し、許可書に記載された9月30日は維持する。 |
| 4月19日に占用を廃止したとする4月20日付の届出を加える | 許可書の記載、届け出た廃止日、届出日を分けて表示する。 |
| 竣工届 C1 の対象を西側に変える | 東側の竣工を示す資料が不足したと判断する。 |

### 検証記録に残すこと

4月15日を許可期限とした元の出力と、AIが参照した交付メール E1 を保存する。検証記録には E1 のダウンロード期限の欄と P7 第2項の占用期間の欄を示し、各資料を確認できた日時も残す。仮に P7 を入手できたのが4月22日なら、4月20日時点の記録には「占用期間は不明」と残し、後日の訂正を日付付きで追記する。

許可書を外したとき、**どの主張が根拠を失ったか**を読者が追えるかが検証のポイントになる。[VAP v1.2.0 Draft 3][vap] の活用例であり、適合要件の追加はない。

### 今回の照会結果

2026年12月29日、VeritasChain Standards Organization（VSO）は、AIの要約を原資料と照合するため、図面の対象範囲、許可された経路、更新後の期間などを確認できる公開資料を各担当窓口に尋ねた。個別の許可申請は行っていない。

**日本時間05:03:27現在**、公式フォームで**44窓口**への送信完了を確認した。日本は11道県、米国はノースカロライナ州交通局の3部署とテキサス州の地下水管理3機関。集計の単位は担当窓口であり、同じ行政機関の複数部署を含む。

| 分野 | 送信完了 | 自動通知 |
| --- | ---: | ---: |
| 河川・海岸・港湾・砂防 | 13 | 5 |
| 道路の占用・通行・工事 | 11 | 3 |
| 自然公園・文化財 | 14 | 4 |
| 米国の道路許認可 | 3 | 3 |
| 米国の地下水利用許可 | 3 | 0 |
| **合計** | **44** | **15** |

自動通知15通のうち、5通は本文、3通は受付番号が一致した。残る7通は地域と時刻で暫定的に照合した。送信件数は各フォームの完了画面で確認しており、自動通知の数を加算していない。

米国の1窓口は送信操作後に障害が表示された。到達が不明のため再送していない。このほか、手続の目的や受付制限により3窓口で送信を見送った。これらと重複した1窓口は集計から除いた。今回の照会に対する担当者からの回答は集計時点で届いていない。VAPの正式受理、技術評価、推奨を示す事実も確認されていない。

### 以前の照会に対する回答

建設業の免許を担当する窓口から、[公開検索][lookup]上の初回免許日と有効期限は別の項目で、再検索しても初回免許日は変わらないとの説明があった。1週間あけて同じ登録を照会し、登録内容に変更がなければ、照会日時だけが変わるかを検証できる。この回答は今回の集計に含めていない。

### 承認はどの工事に及ぶか

架空の例で、同じ住所を記した図面が2枚ある。承認書には出入口の工事を示す図面Aが記載されている。
要約には図面Bの工事も承認済みとある。工事内容と参照図面を照合し、図面Bの工事を対象とする記録が
見つかるまでは、要約のその部分を未確認とする。

**2026年12月30日21時01分**（日本時間）までに、**44窓口中1窓口**から担当者の回答があり、
VSOは照会に使ったサイトで内容を確認した。工事の対象範囲をどの公開資料で確認できるかは
未解決である。回答の掲載通知と回答本文は同じ照会に対応する。当初の表の自動メール**15通**は
初回の通知だけを数えている。VSOは追加の照会を送っていない。

[lookup]: https://search.cloud.commerce.tn.gov/

[hokkaido]: https://www.pref.hokkaido.lg.jp/kn/sbs/dk/kyoninkashinsei.html
[ibaraki]: https://www.pref.ibaraki.jp/doboku/ryudo/kasen/kasen-youshiki-download.html
[worksheet]: https://github.com/veritaschain/vap-spec/blob/ecf45f267923dfe8fa2ff95b91d1bf56c335b12e/experiments/decision-and-outcome-worksheet.md
[vap]: https://github.com/veritaschain/vap-spec/blob/ecf45f267923dfe8fa2ff95b91d1bf56c335b12e/spec/v1.2/VAP_Framework_Specification.md
