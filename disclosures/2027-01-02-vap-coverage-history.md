# Today’s policy is active. What did the record say about 8 January?

**2 January 2027 · [日本語](#日本語) · [Enquiry results](#enquiry-results)**

On 20 January an AI assistant checks a policy and reports that it was active when a contractor worked on 8 January. **Which record supports the earlier date?** Two histories give the same answer for today and different answers for the contractor’s workday.

## Read the same workday three times

In this fictional 2026 example, employer E1 has policy A. Each version replaces the previous list of periods in full. The dates below are inclusive for readability. The [data file][cases] uses an exclusive end date, so a period ending at 6 January covers 5 January as its last day.

| Search at the end of | Latest version seen | Days listed in January | Is 8 January listed? |
| --- | --- | --- | --- |
| 9 January | A1, seen 1 January | 1–31 | Yes |
| 14 January | A2, correction seen 12 January | 1–5 | Unverified |
| 20 January, first history | A3-gap, seen 18 January | 1–5 and 10–31 | Unverified |
| 20 January, alternative history | A3-back, seen 18 January | 1–5 and 6–31 | Yes |

The last two rows are alternatives. In each, the reviewer first sees the reinstatement on **18 January**. Its effective date is **10 January** in one and **6 January** in the other. Asking about 20 January hides that difference.

> **Suggested review note for the first history**
>
> On 9 January, A1 listed the 8 January workday. By 20 January the available record had changed. A3-gap lists the second period from 10 January, so I cannot verify 8 January from this record. I would ask for the effective date on the reinstatement notice before relying on the assistant’s conclusion.

Retain the workday, employer and policy reference, the query as run, the precise source version and its periods, and when the reviewer saw it. Keep the original observation when a correction arrives. The observation date alone cannot tell us when a source first published a change. A real review may need the time zone, time of day, search scope and relevant site or worker category.

### Why the search matters

[New York][ny] describes daily updates based on insurer filings. [Missouri][mo] warns of reporting delays and provides a separate search for self-insurance. [Connecticut][ct] explains which self-insurance arrangements its service omits. An empty result cannot establish that an employer was uninsured. VSO reviewed these public guides independently.

A clearance letter, registration result and insurance policy answer different questions. For a letter, identify which period the issuer addressed. For a registration search, record whether the start date is shown. Preserve these limits when using the [review worksheet][sheet] with the [Verifiable AI Provenance Framework][vap]. This optional exercise makes no determination about coverage, liability or entitlement and adds no specification requirements.

## Run the check offline

With Node.js 20 or later, run this command from the repository root.

```sh
node experiments/coverage-history/check.mjs
```

The [checker][check] runs 18 cases in both row orders, then compares the two histories against an independent calendar for all **496** January pairs where the workday is on or before the search. Exactly **56** pairs differ. Four workdays (6–9 January) can be distinguished on fourteen search dates (18–31 January).

To test the example by hand, make a copy of [cases.json][cases]. Remove the row with ID `A3-back` and pass the copy’s path as the first argument. The checker prints `["unverified","A3-gap"]`. Restore the original and remove `A3-gap` instead to obtain `["listed","A3-back"]`.

- `listed` means the latest visible version contains the workday. `unverified` means the supplied records do not establish that match.
- `incomplete` flags missing or invalid dates or a broken sequence, such as A3 without A2.
- `conflict` flags incompatible histories, including both version 3 rows supplied together. The checker never resolves that ambiguity by file order.

The exercise assumes a single source with numbered replacements. A complete sequence within a file cannot prove that the reviewer collected every update from the source.

## Enquiry results

On 2 January 2027, VSO asked **59 offices in seven countries and territories** for existing guidance or sample records. The recipients included regulators, public workers’ compensation bodies and government enquiry services. The unit counted here is the programme office. Some parent organisations have received enquiries on other topics.

| Destination | Offices | Example of the question |
| --- | ---: | --- |
| United States, 42 states and the District of Columbia | 43 | Can a later correction change what a search shows for the same day? |
| Canada, six provinces and one territory | 7 | Which work period does a clearance letter address? |
| Australia, three states and two territories | 5 | How do the dates on a replacement certificate relate to earlier work? |
| Hong Kong, Malaysia, South Africa and the United Kingdom (Northern Ireland) | 4 | What does a notice, registration check, letter of good standing or insurance certificate establish about a past date? |

As of **19:33 JST**, five offices had acknowledged receipt automatically and one had sent an automated holiday notice. Delivery to the remaining 53 offices was unconfirmed. One rejected message was sent to an alternative address for the same office, bringing the total to 60 sends. No staff assessment, formal acceptance or endorsement was confirmed.

## 日本語

### 今日有効な保険で、1月8日の勤務まで確認できるか

1月20日、AIが保険の検索結果を見て、「1月8日の勤務も対象です」と答えました。確認したいのは、**どの時点で見た、どの版の記録に、1月8日が含まれていたか**です。

架空の事業者E1の保険Aを例にします。記録は更新のたびに全期間を置き換えます。表では期間の最終日を含めて表示し、[検証データ][cases]では終了日をその翌日としています。

| 検索日 | その日までに確認した最新版 | 記載された1月の期間 | 8日の記載 |
| --- | --- | --- | --- |
| 9日 | 1日に確認したA1 | 1〜31日 | あり |
| 14日 | 12日に確認した訂正版A2 | 1〜5日 | 確認できず |
| 20日、履歴① | 18日に確認したA3-gap | 1〜5日、10〜31日 | 確認できず |
| 20日、履歴② | 18日に確認したA3-back | 1〜5日、6〜31日 | あり |

最後の2行は、復活の効力が生じる日だけを変えた別々の履歴です。いずれも、復活を確認したのは18日で、20日は記載期間に入っています。8日を確認するには、復活日が10日か、6日にさかのぼるかを区別する必要があります。

履歴①を担当した人は、9日に見たA1を保存し、訂正後の判断を別に記録します。たとえば「9日に確認したA1には8日が含まれていた。20日に確認できるA3-gapでは、次の期間が始まるのは10日。8日については復活通知の効力発生日を確認するまで判断を保留する」と書けます。

[ニューヨーク州][ny]は保険会社の届出に基づく日次更新、[ミズーリ州][mo]は報告の遅れ、[コネティカット州][ct]は検索対象外となる自家保険について説明しています。検索で見つからないだけでは無保険と判断できません。証明書の発行日、登録の確認日、証明の対象期間も区別します。

[検証プログラム][check]はデータの並びを反転させて18例を再確認し、勤務日が検索日以前となる1月の全496通りを2つの履歴で比較します。結果が分かれるのは、勤務日が6〜9日の4日間で、検索日が18〜31日の14日間に当たる**56通り**です。途中の版が欠けた場合や、同じ版番号で内容が異なる場合も区別します。

この例は[VAP][vap]の[確認用ワークシート][sheet]に沿った教材です。実際の保険の適用や給付の可否を判定するものではありません。

### 照会状況

2027年1月2日、規制当局、労災補償の公的機関、行政の相談窓口など、7か国・地域の59窓口へ公開資料や記載例を照会しました。米国43、カナダ7、オーストラリア5、香港、マレーシア、南アフリカ、英国（北アイルランド）各1です。

同日19:33（日本時間）時点で、自動受信確認が5件、休業の自動案内が1件ありました。残る53件は到達未確認です。宛先を拒否された1件は同じ機関の別窓口へ送り直し、計60通となりました。担当者の技術評価、正式受理、支持はいずれも確認していません。

[vap]: ../spec/v1.2/VAP_Framework_Specification.md
[sheet]: ../experiments/decision-and-outcome-worksheet.md
[cases]: ../experiments/coverage-history/cases.json
[check]: ../experiments/coverage-history/check.mjs
[ny]: https://www.wcb.ny.gov/content/ebiz/icempcovsearch/icempcovsearch_overview.jsp
[mo]: https://labor.mo.gov/DWC/are-you-covered
[ct]: https://portal.ct.gov/wcc/knowledge-base/articles/services/coverage-verification-service
