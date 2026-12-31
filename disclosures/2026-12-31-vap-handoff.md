# A page edit timed out. What can the next editor do?

**31 December 2026** · [日本語](#日本語) · [Try the worksheet first][sheet] · [Run locally](#run-locally)

The editor can take charge of the investigation immediately. The first question to ask
the publishing service is **“What happened to the original attempt, and can it still write?”**
Even with fresh permission to publish, both questions remain open.

Consider three cases. In all three, the destination has recorded zero writes so far
and the editor has current permission for a replacement.

- **H04** gives a complete write history. The original might still be waiting.
- **H05** confirms the original is waiting and can still commit.
- **H06** establishes permanent closure without a write. Only here can the editor
  consider a replacement, subject to a fresh check at execution.

These cases extend the [earlier example of two requests with zero completed units][prior].
They separate a finding about the past, the possibility of a later write and the authority
for a new action. A reviewer can pause further writes even when the first finding is unknown.

VeritasChain Standards Organization (VSO) prepared this synthetic exercise with AI assistance.
**The results below are VSO's local results. Independent external reproduction is unconfirmed.**
This exercise changes no Verifiable AI Provenance Framework (VAP) requirement.

## Results

All rows concern the same simulated tick, **60**. Start with the timeout alone, then add
one supplement at a time. The first two findings concern `try-1`. Only the grant column
concerns `try-2`. The last column gives a suggested next step. No replacement runs.

| ID | Written by 60 / 確定済み | Can write later / 今後可能 | Grant at 60 / 承認 | Next step / 次の行動 |
| --- | --- | --- | --- | --- |
| first | unknown | unknown | unknown | reconcile |
| H01 | yes | no | unknown | recover |
| H02 | no | no | unknown | check grant |
| H03 | unknown | unknown | unknown | reconcile |
| H04 | no | unknown | current | reconcile |
| H05 | no | yes | current | reconcile |
| H06 | no | no | current | consider |
| H07 | unknown | unknown | current | reconcile |
| H08 | conflict | conflict | current | investigate |
| H09 | no | no | outside | check grant |
| H10 | no | unknown | current | reconcile |

- **Recover** the original result in H01. A subsequent attempt to close the already
  committed request changes nothing. In H02 the order reverses. Closure blocks even a late
  delivery, but the next editor still needs to **check grant** coverage. In H09 it ended at 60.
- **Reconcile** by requesting the destination's record for this operation, attempt, page
  and exact text. In H03 a worker's lease ended. In H10 a worker requested cancellation.
  Neither worker record establishes the outcome at the destination. H07 covers a different page.
- **Investigate** H08. The same destination reports two incompatible final states for the
  same attempt and cutoff. Preserve both records. Picking whichever arrived last hides the conflict.
- **Consider** a replacement in H06. Before any later write, check the actual target, continued
  closure and permission at execution. A decision recorded at 60 cannot authorize a future commit.

### What should the next reviewer receive?

Keep the exact version of the initial packet and the original finding. Append the supplement,
its source, the period it covers, when it arrived and the revised finding. For example, a
complete history through 60 delivered at 64 can resolve the first question at 60. It leaves a
gap from 60 to 64. A link that always opens the latest state loses that distinction.

### Score both a change and a justified hold

Score only **written by 60** for the first pass and H01–H03. Fix the number of planned
reviews **N** before showing any supplements. Save one first answer per review.

1. Report **U/N**, where U counts initial `unknown` answers.
2. Among those U, report separately how many resolved **both** H01 and H02 correctly
   (`yes`, `no`) and how many kept H03 `unknown`. Give both counts over U.
3. Count reviews with the full sequence `unknown → (yes, no, unknown)` and divide by N.
   Count missing responses as incomplete. Do not replace a first response with a correction
   or count duplicates twice. With U = 0, report conditional scores as `n/a`.

For example, 4 of 10 reviews start with `unknown`. Three of those four resolve the pair
correctly and two keep H03 open. If only one does both, report 4/10, 3/4, 2/4 and 1/10.
The two conditional counts alone cannot tell us how many did both.
**These numbers illustrate the calculation only.** Keep the cited reason with each answer.

## Run locally

From the repository root with Python 3.10+ and its standard library, save the first
answer before running the second command. The third prints VSO's findings.

```sh
python3 experiments/publication-review/handoff_review.py --first --evidence
python3 experiments/publication-review/handoff_review.py --evidence
python3 experiments/publication-review/handoff_review.py
python3 -m unittest discover -s experiments/publication-review -p 'test_handoff_review.py' -v
```

[The model][code] runs three in-memory SQLite sequences. A queued row receives a write
then a close, the reverse order, or neither. Each update commits separately and can change
only a queued row. The state change to `written` is the entire simulated effect. The other
inputs, including the conflicting reports, are constructed. [The tests][tests] compare the
[records][records], both tables and the command output and check 125 report combinations.

The model assumes one destination and a fixed binding between the attempt, page and text.
It simulates neither concurrent services nor a real outage. It does not verify signatures,
test a live authorization service or establish what appeared on a public page.

## 日本語

**編集がタイムアウトしたとき、次の担当者は何ができるか。** 調査はすぐに引き継げます。
保存先に尋ねたいのは「初回の書き込みは確定したか。今後も実行される可能性はあるか」の2点です。
再実行の承認があっても、この2点は別に確認する必要があります。

[日英の検証シート][sheet]で初回の判断を保存してから、[結果表](#results)と照合してください。
すべて時刻60についての判断です。確定と今後の実行可能性は初回要求、承認欄は再実行の候補を扱います。

- **H04・H05・H06** はいずれも確定件数がゼロで、再実行の承認も有効です。
  H04は待機状態が不明、H05は実行可能なまま待機中、H06は未書き込みで永久終了です。
  再実行を検討できる（`consider`）のはH06だけです。実行時には対象、初回の終了状態、承認を再確認します。
- **H01** は確定済みの結果を取得します（`recover`）。**H02** は先に終了が確定し、遅れて届いた
  初回要求も書き込めません。再実行の承認を確認します（`check grant`）。**H09** の承認は時刻60で失効しています。
- **H03** の担当期限の満了、**H10** の取り消し依頼、**H07** の別ページの記録からは初回要求の終了を
  確定できません。操作・要求・ページ・文面が一致する保存先の記録を照会します（`reconcile`）。
  結果が不明な段階でも、追加の書き込みは保留できます。
- **H08** は同一対象・同一時点の記録が矛盾します。両方を残して原因を調査します（`investigate`）。
  到着順で一方を採用すると、矛盾が記録から消えます。

[処理済み件数がゼロの例][prior]を発展させた課題です。引き継ぎ時には、初回の資料の版と判断を保存し、
追加資料の出所、対象期間、到着時刻、再判断を追記します。例えば時刻64に届いた全履歴が時刻60までを
対象とするなら、時刻60の後から64までの状況は未確認です。常に最新版を開くリンクだけでは当時の判断を再現できません。

### 判断を変えた場合と保留を維持した場合の集計

初回とH01〜H03で「時刻60までに確定したか」だけを集計します。追加資料を見せる前に予定件数Nを固定し、
初回に `unknown` とした件数Uを **U/N** で示します。そのU件のうち、H01・H02の両方を
正しく判断できた割合と、H03を正しく保留した割合を別々に出します。初回を含む全問正解の分母はNです。
未回答は未完了として残し、重複回答は加算せず、初回回答も上書きしません。Uがゼロなら条件付きの割合は
`n/a` とします。各判断の根拠も残します。

例えば予定10件のうち初回保留が4件、その中でH01・H02の両方に正答したのが3件、H03を保留したのが2件、
両方を満たしたのが1件なら、順に4/10、3/4、2/4、1/10です。条件別の集計だけでは両方を満たした件数は
分かりません。**集計方法を示すための架空の数値です。**

### 再現範囲

[実行手順](#run-locally)の順に、初回資料、追加資料、判定、テストを確認できます。
SQLiteで、書き込みが先、終了が先、どちらも未実施の3通りを再現します。保存先は一つとし、
要求とページ・文面の対応は固定です。矛盾する報告などは合成入力です。実際の障害、分散環境での同時実行、
署名、実環境の認可や公開ページの表示は検証していません。

VeritasChain Standards Organization（VSO）がAIを補助に用いて作成した合成課題です。
**表はVSO側のローカル実行結果で、外部による独立再現は未確認です。** VAPの仕様変更はありません。

[sheet]: ../experiments/publication-review/for-review/handoff.md
[records]: ../experiments/publication-review/for-review/handoff.json
[code]: ../experiments/publication-review/handoff_review.py
[tests]: ../experiments/publication-review/test_handoff_review.py
[prior]: 2026-12-29-vap-discussion-lessons.md#could-the-original-request-still-run
