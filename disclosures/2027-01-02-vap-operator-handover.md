# One operator leaves. What changed at the site?

**VeritasChain Standards Organization (VSO) · 2 January 2027 · [日本語](#日本語)**

An AI summary says, **“A left the site on 10 January and C took over.”**
It cites an end entry for A and an application from C. Would you publish that sentence on 12 January?

Use the first five entries below. Write down which part of the sentence you can support, the IDs you would cite and what you still need. The [review worksheet][worksheet] has room to keep that first answer when new evidence arrives.

## Read the register as it stood on 12 January

In this fictional register, all entries concern site S in January 2026. Each date is the first day the row is visible. A start lists one operator for one work area. An end names the start it closes.

| First visible | ID | Operator | Area | Entry |
| --- | --- | --- | --- | --- |
| 2 Jan | A1 | A | East | Start |
| 3 Jan | A2 | A | West | Start |
| 4 Jan | B1 | B | East | Start |
| 8 Jan | C0 | C | East | Application |
| 10 Jan | E1 | A | East | End linked to A1 |

<details>
<summary>Compare your answer with the evidence, then reveal the sixth row</summary>

A defensible summary on 12 January would read as follows.

> A’s East entry closed on 10 January (A1, E1). The register still lists A in West (A2) and B in East (B1). For C in East, the only entry so far is an application (C0).

Two checks matter. Following E1 back to A1 keeps A2 and B1 untouched. Looking for a start for C prevents a filing from becoming a reported handover.

On **14 January**, the register adds **C1**, a start for **C in East**. C is now listed there. C1 contains no link saying C replaced A. The 12 January answer still stands, and the identity of any predecessor remains an open question.

</details>

## Reproduce the check

From the repository root, run the [checker][checker] on the [fictional register][cases] with Node.js. The first command runs the tests. The second evaluates the supplied claim for C in East.

```sh
node experiments/operator-handover/check.mjs
node experiments/operator-handover/check.mjs experiments/operator-handover/cases.json
```

| Claim about site S | Cutoff (inclusive) | Result | Evidence |
| --- | --- | --- | --- |
| C in East | 12 Jan | `application-only` | C0 |
| A in East | 12 Jan | `ended` | A1, E1 |
| A in West | 12 Jan | `listed` | A2 |
| B in East | 12 Jan | `listed` | B1 |
| C in East | 14 Jan | `listed` | C1 |

To replay the last row, copy the JSON file, change only `claim.cutoff` to `2026-01-14` and pass that copy to the second command.
The 20 cases include a missing start, a conflicting identifier and a date that does not exist. The checker repeats the first four queries in all 720 orders of the six rows, both with and without an exact duplicate.

The example allows one start and at most one linked end per site, area and operator. An empty match is `unverified`. A missing target is `incomplete`. A link to a start in another scope is a `conflict`. The outputs describe the supplied records only. Establishing who worked on site, who replaced whom or when a permit legally took effect requires separate evidence.

## Why keep these fields?

- **Operator and area.** The [US EPA construction FAQ][epa] discusses projects with multiple operators and notices covering multiple lots. [Vermont’s form][vt] identifies the authorization in section A and the departing co-permittee in section C.
- **Scope of the change.** [California’s guidance][ca] covers sales of part of a site. [Otago Regional Council][otago] distinguishes transfers of a whole consent from transfers of part of it.
- **Time of observation.** [Minnesota’s FAQ][mn] describes a delay before a termination appears in the public search. In a real review, keep the filing date, effective date and first observed date separate whenever the sources distinguish them.

These materials informed the questions. The fictional register illustrates a review technique for [VAP v1.2 Draft 3][vap]. It implements no jurisdiction’s permitting rules and adds no requirements to the draft.

## Enquiry results

On 2 January 2027, VSO asked **67 public offices in seven countries** for existing public examples or guidance. Each question concerned a particular form, register or procedure. The count includes regulatory programmes, regional boards, municipal teams and help desks. Different offices can belong to the same agency.

| Country | Offices |
| --- | ---: |
| United States | 51 |
| Canada | 5 |
| New Zealand | 5 |
| Australia | 2 |
| United Kingdom | 2 |
| Ireland | 1 |
| Malta | 1 |

The US total includes one federal programme, 37 state programmes, nine California regional boards, three city offices and the District of Columbia.

As of **20:16:45 JST**, five offices explicitly acknowledged receipt, including two that issued reference numbers. Six more sent automated guidance, absence notices or a brief courtesy reply. The remaining 56 had no observed response. We verified 70 sent messages. Three attempts failed, one in Nebraska and two in Malta, including an initial transcription error. We used published alternative contacts for both offices. Delivery to the replacement addresses remains unconfirmed.

No substantive staff response, technical assessment, formal acceptance or endorsement had been confirmed. The examples above are VSO’s own work.

## 日本語

### A社が東区画を離れたら、現場全体の記録はどう変わるか

AIが「1月10日にA社が現場を離れ、C社が引き継いだ」と要約しました。根拠はA社の終了記録とC社の申請です。1月12日時点で、どこまで裏付けられるでしょうか。

架空の現場Sについて、2026年1月に各記録が初めて台帳に現れた日を使います。まず1月12日時点の判断と根拠のIDを[ワークシート][worksheet]に残し、14日に増えた情報を別に記録します。

| 1月12日時点の対象 | 台帳から読み取れること | 根拠 |
| --- | --- | --- |
| A社・東区画 | 2日の開始記録を10日の終了記録が指定している | A1、E1 |
| A社・西区画 | 3日の開始記録が残っている | A2 |
| B社・東区画 | 4日の開始記録が残っている | B1 |
| C社・東区画 | 8日の申請のみ確認できる | C0 |

**終了を確認できるのはA社の東区画の記録だけです。** 14日になるとC社の東区画の開始記録（C1）が加わります。C1には前任者の記載がないため、A社からC社への引き継ぎを裏付けるには、両者を結び付ける別の資料が必要です。12日時点の判断はそのまま保存します。

[米国EPA][epa]の複数事業者の例、[バーモント州][vt]の共同許可名義人の終了届、[カリフォルニア州][ca]の用地の一部売却、[オタゴ地方議会][otago]の一部移転、[ミネソタ州][mn]の検索結果への反映の遅れを参考にしました。現場・区画・事業者を組み合わせ、資料で確認できる場合は提出日、発効日、閲覧できた日を区別します。

[検証用データ][cases]と[検証プログラム][checker]は上記のコマンドで実行できます。20例に加え、主要4件について6行の全720通りの並び順を試し、同じ行を1件重複させても結果が変わらないことを確認します。対象は架空の台帳に記録された内容です。現実の工事の完了や許可の法的効力は判定しません。

### 公開資料に関する照会結果

2027年1月2日、米国51、カナダ5、ニュージーランド5、オーストラリア2、英国2、アイルランド1、マルタ1の計67窓口に、各機関の様式や手続に即した公開例を尋ねました。集計単位は規制当局の担当部門、地域委員会、自治体、システム相談窓口などで、同一機関の別窓口を含みます。

日本時間**20:16:45**時点で、受信を明示した自動返信は5窓口（照会番号付き2件）、自動案内・不在通知・謝辞のみが6窓口、応答未確認が56窓口です。送信は計70通。ネブラスカ州で1通、マルタで初回の転記誤りを含む2通が不達となり、それぞれ公開された別窓口に送り直しました。変更先への到達は未確認です。担当者による実質回答、技術評価、正式受理、推奨はいずれも確認していません。

[vap]: ../spec/v1.2/VAP_Framework_Specification.md
[worksheet]: ../experiments/decision-and-outcome-worksheet.md
[cases]: ../experiments/operator-handover/cases.json
[checker]: ../experiments/operator-handover/check.mjs
[epa]: https://www.epa.gov/npdes/construction-general-permit-cgp-frequent-questions
[vt]: https://dec.vermont.gov/sites/dec/files/wsm/stormwater/docs/StormwaterConstructionDischargePermits/Notice%20of%20Termination%20of%20Co-Permittee.pdf#page=1
[ca]: https://www.waterboards.ca.gov/water_issues/programs/stormwater/construction/cgp-faq.html
[otago]: https://www.orc.govt.nz/consents-and-compliance/consent-help-and-user-guides/information-for-consent-holders/after-a-consent-is-granted
[mn]: https://www.pca.state.mn.us/business-with-us/construction-stormwater-permit-faqs
