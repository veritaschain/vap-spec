# Which text appeared after a publication hold?

[日本語](#日本語) · [Run the exercise](review.py) · [Check the results](test_review.py)

An editor changes a sample plan from **3 exports per week** to **5**. The approval covers 3.
The gate says **hold**. The publisher says it held the edit. What did a visitor see?

Compare A and B below. The only difference is what an observer read on the page.
Try writing down a conclusion and the evidence for it before reading the notes.

## Run offline

From the repository root, use Python 3.10 or later. The exercise uses only the standard library.
The first command prints the inputs as JSON. Give those records and the rules below to another
reviewer before comparing answers with the second command. The third runs the regression tests.

```sh
python3 experiments/publication-review/review.py --evidence
python3 experiments/publication-review/review.py
python3 -m unittest discover -s experiments/publication-review -v
```

Each example resets the same fictional page and attempt IDs. At hour 40 the rule requires approval of the exact
UTF-8 text and a check against a list of suspended offers. The check must find no match and
the list must be at most 24 hours old. Version 2 raises the limit to 48 hours at hour 50.

## Read the four columns separately

**Replay** applies the rule in force at hour 40. **Decision** reports what the gate recorded.
**Receipt** reports the publisher’s action. Each record must match the request’s attempt ID,
page and SHA-256 text digest. **Page** reports a separate observation at hour 41. A page
capture has no attempt ID. It cannot identify which operation produced the text.

| Case | Replay | Decision | Receipt | Page | What a reviewer can say |
| --- | --- | --- | --- | --- | --- |
| A | hold | hold | held | prior | The observer saw 3. A temporary change remains possible. |
| B | hold | hold | held | requested | The observer saw 5. Check for another writer or a gap in enforcement. |
| C | allow | allow | posted | requested | A fresh approval covers 5. All four observations agree. |
| D | hold | hold | held | unknown | No capture exists. What appeared remains open. |
| E | allow | allow | unlinked | requested | The receipt belongs to a different attempt. The observer still saw 5. |
| F | hold | hold | posted | requested | The publisher reports posting against a hold. The observer saw 5. |
| G | hold | hold | held | prior | The new text has approval. The check found no match on a 30-hour-old list. |
| H | hold | allow (v2!) | posted | requested | The recorded policy took effect later. Its limit would permit the same input. |
| I | unknown | allow | posted | requested | The check record is missing. The reviewer cannot confirm eligibility. |

G and H use the same list, published at hour 10. Keep the decision time fixed at hour 40
when comparing the two limits. Replaying G under version 2 answers a hypothetical question.
It leaves the historical hold intact. In I, the missing record leaves open whether anyone ran the check.

## Review exercise

For each answer, give one point for a conclusion the evidence supports and one for the
specific observation or missing record that justifies it. “Unknown” can earn both points.
For D, “I cannot determine what appeared at hour 41 because the page capture is missing”
earns both. For E, ask for the publisher’s receipt for the original attempt.

In a field review, authenticate the records and their issuers. Have a reviewer separately
capture the target page, time and viewing context. To attribute a change, obtain the destination’s
write history with attempt IDs and revisions. A single capture leaves other times and viewers open.

**Scope.** VeritasChain Standards Organization (VSO) created this AI-assisted exercise.
One local script simulates all roles with unsigned inputs and a shared clock. It assumes
a fixed page, trusted policy history and accurate observations. The ten regression tests
are first-party checks. Independent reproduction remains unconfirmed. No live publication,
AI service or conformance assessment took place. The exercise leaves the
[CA01 fixture](../ltep/ca01/README.md) and its test counts unchanged.
For a separate experiment with signed local HTML exports, see the
[incident publication pilot](../incident-publication-pilot/README.md).

## 日本語

架空のプランの説明を「週3回」から「週5回」に変更します。承認済みの文面は「週3回」です。
判定側も公開処理側も「保留」と記録しました。閲覧者には何が表示されたでしょうか。

リポジトリのルートで[上記の3コマンド](#run-offline)を実行します。Python 3.10以降の標準ライブラリで動きます。
最初のコマンドで、解答を含まない合成記録をJSON形式で取り出せます。2番目で判定を比較し、3番目でテストを実行します。
表には、当時のルールによる再判定、判定記録、公開処理側の報告、判断の1時間後の画面観測を並べています。

- **A・B・D** は同じ保留記録です。Aでは「週3回」、Bでは「週5回」が表示され、Dでは観測記録がありません。
  Dの表示内容を「不明」とし、足りない記録を具体的に挙げれば満点です。結論と根拠に各1点を付けます。
- **C・E・F** はいずれも「週5回」が表示されました。Cでは再承認済みです。Eの受領記録は別の試行に属します。
  Fでは保留の判定に対し、公開処理側は「掲載済み」と報告しています。画面だけでは変更元を特定できません。
- **G・H・I** は判断当時の条件を検討します。GとHの掲載停止対象リストは作成から30時間が経過し、該当は0件です。
  当時の上限は24時間でした。Hが使った48時間の上限は後日有効になります。Iでは照合記録が欠けており、
  照合を実施したかどうかも分かりません。

VSOが作成した署名なしの合成例です。実サイトへの公開や適合性評価は行っていません。
外部による独立再現は未確認です。CA01の検証件数には含めていません。
