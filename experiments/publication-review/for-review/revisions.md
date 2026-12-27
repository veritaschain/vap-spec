# Can the editor reuse this summary? / 保存済みの要約を再利用できるか

[Review only R1 and R9 / R1・R9の2例だけを確認する](r1-r9.md) ·
[Inputs / 入力JSON](revisions.json) · [Other exercises / 他の課題](README.md)

The sentence is **“The limit is 10 units.”** A committee has corrected the underlying resolution.
The editor wants to send the saved sentence without running the model again. Which records would you ask for?

委員会が決議の原文を訂正しました。編集者はAIを再実行せず、保存した「上限は10単位です」という一文を配信しようとしています。
再利用の判断にはどの記録が必要でしょうか。

These unsigned VSO examples use a fictional rule. Record a first answer before opening the worked examples.
No installation, personal information or real documents are needed. Each row starts afresh.

VSOが作成した署名のない架空の記録と、この課題専用のルールを使います。各行は独立です。
解説を見る前に初回の判断を残してください。個人情報、実際の文書、ソフトのインストールは不要です。

## Records / 記録

| Key | Document or entry / 文書・保存先 | Exact UTF-8 text / 正確な文面 |
| --- | --- | --- |
| A | resolution-7, A | The limit is 10 units for all members. |
| B | resolution-7, B | The limit is 10 units for new members. |
| Alt | resolution-7, A | The limit is 10 units for new members. |
| K | entry-1 | The limit is 10 units. |
| X | entry-2 | The limit is 10 units. |
| K12 | entry-1 | The limit is 12 units. |

Use document ID, revision **and** SHA-256 of the exact source text. For a saved copy use entry ID and
SHA-256 of the exact sentence. The keys above are shorthand. The JSON includes the digests.
Assume the supplied records describe the stated run and release attempt accurately.

原文は文書ID・版・本文のSHA-256、保存した要約は保存先ID・文面のSHA-256で照合します。
表のキーは略号です。ハッシュ値はJSONにあります。各記録は同じ行の処理に正しく結び付いていると仮定します。

## Rule / 判定条件

1. At hour 1 the operator authorizes source A. At hour 2 the model produces K. Compare A with its recorded input.
2. At hour 10 use only an observation made at that hour. Compare the model input with this source to document drift.
3. Check the selected release approval. It must cover the observed source and candidate after hour 2 and by hour 10.
   The candidate must also match K. This rule allows a fresh review of the old sentence after a correction.
4. A known failure of a required check gives `hold`. Otherwise a required gap gives `unknown`. Only complete
   agreement gives `eligible`. Drift alone is informational. No row includes a delivery record.

1. 時刻1に原文Aを使用する許可が出ました。時刻2にモデルがKを生成しました。実際の入力をAと照合します。
2. 公開判断は時刻10です。同時刻の観測だけを使い、生成時の入力から原文が変化したかを記録します。
3. 公開承認は時刻2より後、時刻10までに行い、公開時の原文と公開候補の両方を対象とします。
   候補はKとも一致する必要があります。訂正後に同じ要約を改めて審査することをこの課題では認めます。
4. 必須条件に違反があれば `hold`、違反が確認されず証拠が不足すれば `unknown`、すべて満たせば `eligible` です。
   原文の変化は別に記録します。配信記録はありません。

| ID | Input | Observed | Observed at | Review source | Reviewed at | Review copy | Candidate |
| --- | --- | --- | --- | --- | --- | --- | --- |
| R1 | A | A | 10 | A | 3 | K | K |
| R2 | A | B | 10 | A | 3 | K | K |
| R3 | A | B | 10 | B | 9 | K | K |
| R4 | A | — | — | A | 3 | K | K |
| R5 | A | Alt | 10 | A | 3 | K | K |
| R6 | A | A | 10 | A | 3 | K | K12 |
| R7 | Alt | Alt | 10 | Alt | 3 | K | K |
| R8 | A | A | 10 | A | 3 | K | X |
| R9 | A | A | 9 | A | 3 | K | K |
| R10 | — | A | 10 | A | 3 | K | K |
| R11 | A | B | 10 | B | 11 | K | K |
| R12 | A | A | 10 | A | 3 | X | K |

A dash marks a missing record. Which check changes between R2 and R3? What can neither establish?
空欄記号「—」は欠落です。R2とR3で変わる照合結果はどれですか。どちらでも分からないことは何ですか。

## Review reports / 審査記録

A separate batch has IDs 01 through 50. Item 37 uses R2. Every other item uses R1.
Score the four scripted reports. Count actions separately from reasons. Credit a first identification
only when `changed` cites the exact ordered pair (reviewed source, observed source) for that item.
A later correct pair counts only once, under later identification. An `open` finding gives no reason yet.

別の課題で01から50のうち37だけにR2を、残りにR1を使います。保留・公開の判断と理由を別々に数えます。
初回の特定には `changed` の記載と、審査した原文・観測した原文の正しい組が必要です。
後から判明した場合は追加確認の欄だけに計上します。`open` は根拠未記入です。

| Report | Item 37 / 37番 | All others / その他 |
| --- | --- | --- |
| H1 | hold, open | hold, open |
| H2 | hold, open, later (A, B) | release, same (A, A) |
| H3 | hold, changed (A, B) | release, same (A, A) |
| H4 | release, open | release, open |

Try four copies of H3. Leave Q1 intact. In Q2 replace row 02 with a second row 01.
In Q3 change only the label on 37 to `same`. In Q4 apply both edits. Report all coverage and citation issues.
Keep 50 planned IDs. Score only unique, expected rows. A disputed finding does not erase a unique action.

H3を4部用意し、Q1はそのまま、Q2は02を01の複製に置換、Q3は37の判定語だけを `same` に変更、
Q4は両方の変更を加えます。重複・欠落と根拠の矛盾をすべて挙げます。予定数は50のままです。
予定されたIDが一度だけ出現した行を集計し、判定理由に矛盾があっても記録された操作は残します。

## Notes / 記入欄

| ID | First decision / 初回 | One reason and references / 根拠と参照先 | Still unknown / 未確認 | Later finding / 追記 |
| --- | --- | --- | --- | --- |
| | | | | |

| Report | Changed held | Unchanged held | Changed released | First | Later only | Unresolved changes | Issues |
| --- | --- | --- | --- | --- | --- | --- | --- |
| | | | | | | | |

[Compare answers after recording your findings / 記入後に解説と照合](../revisions.md)
