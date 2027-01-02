# Did the inspector pass the scale after the repair?

**VeritasChain Standards Organization (VSO) · 2 January 2027 · [日本語](#日本語)**

On 5 March, an AI summary says, **“Inspector I recorded a pass for scale X after repair R1.”**
The shop has two scales. The file contains three passes. Which entry, if any, supports that sentence?

## Review the first four records

All records are fictional and refer to shop S in March 2026. Each record was visible on the day of the event.

| Day | Source | Device | Who | What the record says |
| --- | --- | --- | --- | --- |
| 1 | P1 | X | Inspector I | Test passed |
| 2 | R1 | X | Repairer M | Repair completed |
| 3 | T1 | X | Repairer M | Test after R1 passed |
| 4 | Y1 | Y | Inspector I | Test passed |

Write a one-sentence summary for the shop owner in the [review worksheet][worksheet]. Cite the records you used. Keep this first answer when you open the next two entries.

<details>
<summary>Check the wording and reveal the later inspection results</summary>

**On 5 March**, a supported account would be “M repaired scale X on 2 March and recorded a passing test on 3 March (R1, T1). The file does not yet show a pass from inspector I for X after that repair.”

Each apparent match misses something different. P1 predates the repair. T1 names M as the tester. Y1 concerns the other scale.

| Day | Source | Device | Who | Test linked to R1 |
| --- | --- | --- | --- | --- |
| 6 | F1 | X | Inspector I | Failed |
| 8 | P2 | X | Inspector I | Passed |

**On 6 March**, the only matching inspection is a failure. **On 8 March**, R1 and P2 support the original claim for the first time. Preserve F1 in the history. It matters to anyone asking how many attempts it took.

</details>

## What the checker answers

The [checker][checker] looks for **at least one** passing test that cites the specified repair, matches the shop and device, names the specified inspector in the inspector role, and occurs on a later day by the selected cutoff. The dates here lack times, so a same-day record cannot establish order.

| Cutoff | Answer | IDs returned |
| --- | --- | --- |
| 5 March | `unverified` | R1 |
| 6 March | `fail-only` | R1, F1 |
| 8 March | `pass-recorded` | R1, P2 |

The IDs identify the repair and evidence for this narrow question. For the full sequence, retain all [source rows][cases]. A later failure would leave the historical pass on record. A question about the **most recent** test would need a different check.

Run these commands from the repository root with Node.js. The first runs the suite. The second reads the supplied claim for 5 March.

```sh
node experiments/repair-and-retest/check.mjs
node experiments/repair-and-retest/check.mjs experiments/repair-and-retest/cases.json
```

To replay the other two dates, change only `claim.cutoff` in a copy of the JSON to `2026-03-06` or `2026-03-08` and pass that file as the argument.
The suite checks 24 cases. It repeats the three dates over all 720 orders of the six records, with and without an exact duplicate. Incompatible copies of one visible ID produce `conflict`. A missing actor produces `incomplete`.

## What to ask when reading a real record

| Question | Public material that prompted it |
| --- | --- |
| Which mark is visible on this particular scale? | [Kyoto Prefecture][kyoto] illustrates marks on the scale plate. [Fukushima Prefecture][fukushima] describes a periodic inspection pass sticker. |
| Which check followed the repair? | [Shiga Prefecture][shiga] discusses the effect of a fresh verification mark after repairs on the inspection timetable. [Oxfordshire Trading Standards][oxford] describes re-verification after rejection or repairs. |
| Does this date describe an appointment or a result? | [Essex County Council][essex] describes how to book verification or calibration. |

These are prompts for a reviewer using [VAP v1.2 Draft 3][vap]. The exercise defines its own matching rule. It makes no assumption that every repair requires a separate inspection, that every record carries a repair ID, or that a recorded pass establishes current fitness for trade.

## Enquiry results

On 2 January 2027, VSO sent **11 individual requests for public examples**, eight to prefectural offices in Japan and three to local Trading Standards services in the United Kingdom. We checked each sent message against its intended address and text.

At **20:29:55 JST**, one UK office had returned automated guidance. We had observed no reply from the other ten offices and no delivery failure. Delivery to those ten remains unconfirmed. We have received no substantive staff response, technical evaluation or formal acceptance. VSO created the example independently.

## 日本語

### 修理後に検査員が合格と記録したのは、どのはかりか

3月5日、AIが「修理R1の後、検査員Iは、はかりXを合格と記録した」と要約しました。店舗SにはXとYの2台があります。2026年3月の架空の記録から、5日時点で書けることを確かめます。

| 日付 | 記録 | 内容 | 要約を確認する際の注意点 |
| --- | --- | --- | --- |
| 1日 | P1 | 検査員IがXを合格と記録 | 修理より前の結果 |
| 2日 | R1 | 修理担当者MがXの修理を完了 | ここが照合の起点 |
| 3日 | T1 | 修理担当者MがR1後のXを試験し合格と記録 | 試験したのはM |
| 4日 | Y1 | 検査員IがYを合格と記録 | 対象は別のはかり |

**5日時点**で裏付けられるのは「Mが2日にXを修理し、翌日の試験で合格と記録した」という内容です。検査員Iが修理後のXを合格とした記録は、まだ見当たりません。

**6日**には、R1を参照する検査員Iの不合格記録（F1）が加わります。**8日**に同じ検査員がXを合格と記録し（P2）、初めてR1とP2で当初の要約を裏付けられます。不合格だった経緯も追えるよう、F1を残し、[ワークシート][worksheet]に判断が変わった日と根拠を追記します。

この[検証プログラム][checker]が調べるのは、指定した修理より後に、同一店舗・同一機器について指定の検査員による合格記録が一度でもあったかです。日付しかないため、修理と同日の試験は前後関係を判定できません。現在の使用可否や直近の検査結果は別途確認が必要です。[検証用データ][cases]には24例を収録し、主要な3つの基準日について、6件の記録の全720通りの並び順と重複の有無を検証します。

実際の資料を読む際は、[京都府の銘板の表示例][kyoto]、[福島県の定期検査合格シール][fukushima]、[滋賀県の修理後の検定と定期検査の説明][shiga]が手掛かりになります。英国でも[オックスフォードシャーの再検定の案内][oxford]や[エセックスの予約方法][essex]を参考にしました。ここで示した照合条件は教材用です。各地域の制度や検査義務は個別に確認してください。

### 公開資料の照会状況

2027年1月2日に日本の府県の担当窓口8件、英国の地方自治体の計量担当3件に、公開されている記載例や解説を個別に照会しました。日本時間20:29:55時点で英国の1窓口から自動案内があり、残る10窓口は応答・到達ともに未確認です。不達通知、担当者からの実質回答、技術評価、正式受理はいずれも確認していません。

[worksheet]: ../experiments/decision-and-outcome-worksheet.md
[vap]: ../spec/v1.2/VAP_Framework_Specification.md
[cases]: ../experiments/repair-and-retest/cases.json
[checker]: ../experiments/repair-and-retest/check.mjs
[kyoto]: https://www.pref.kyoto.jp/keiryou/q-a.html
[shiga]: https://www.pref.shiga.lg.jp/keiryou/13391.html
[fukushima]: https://www.pref.fukushima.lg.jp/sec/32110a/kaimono-keiryou.html
[oxford]: https://www.westoxon.gov.uk/media/d4fd35fb/oxon-trading-standards-business-services-brochure.pdf#page=2
[essex]: https://www.essex.gov.uk/business/trading-standards/trading-standards-businesses/weights-and-measures-calibration/how-book
