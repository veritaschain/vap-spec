# The AI summary is on the live page. Did this job put it there?

**29 December 2026** · [日本語](#日本語) · [Try the worksheet first][sheet] · [Results](#results) · [Replay](#replay)

An editor authorizes a preview. An agent sends a request to `bulletin`, times out and tries again.
The live page shows the exact sentence the editor reviewed. **It already showed that sentence before the job.**
Which record would change what you could tell the editor?

This review brings together recurring questions about AI summaries, delegated actions, retries and corrections.
VeritasChain Standards Organization (VSO) developed the questions and synthetic examples with AI assistance
for research on the Verifiable AI Provenance Framework (VAP). The answers below are VSO's analysis.
The new exercise has no confirmed independent reproduction. It changes no VAP requirements.

## What did the editor approve?

In the [source and summary exercise][revisions], A says “The limit is 10 units for all members.”
K says “The limit is 10 units.” A simple editorial test is to hide A and ask who is subject to the limit.
K gives the number but leaves that question open.

- **R1.** The hour-10 observation matches A and the hour-3 review covers A and K. VSO's replay returns
  `eligible`. A reader still lacks the audience qualifier. Restoring it changes the copy that needs review.
- **R3.** The source now limits the rule to new members. The editor reviewed K against that revision at hour 9.
  The same sentence passes again. A reviewer should record what the wording leaves out even after reapproval.
- **R9.** The last observation is at hour 9. The exercise returns `unknown` at hour 10.
  An editor can pause release. A fresh observation at hour 11 could support a new decision.
  Recovering a trustworthy observation **made at hour 10** could change the historical assessment.
  Record when the observation was made and when it became available to the reviewer.

These cases contain no delivery evidence. The [new exercise][sheet] borrows K's text and starts a separate job.

## Which action did the service take?

The grant covers **preview** during ticks 9 through 11. The only possible commits are the first attempt
at tick 10 and the retry at tick 12. Both requests use the same alias. The service records the effective
destination after it resolves the alias. Compare three complete exports, each with one commit.

| Case | Service record | What to tell the editor |
| --- | --- | --- |
| D03 | First attempt, preview | The job wrote to preview within the grant. The live text was already present. |
| D04 | First attempt, live | The job wrote to the live page even though the visible text stayed the same. |
| D05 | Retry, preview | The destination matched. The grant had expired when the write committed. |

An audit that compares only the requested alias or the final text gives the same answer in all three cases.
Ask for the effective destination, the attempt ID and the time of the write. A service that only echoes
the caller's request leaves the effective destination open. Even a confirmed write leaves reader delivery open.

## Which conclusions survive a missing record?

**D06 and D07** each have one commit with no attempt ID. In D06 the write reached preview.
Both a permitted first attempt and an expired retry fit the record. In D07 the single write went to live.
The attempt remains unknown, yet the destination alone establishes a write outside the grant.

**D09 and D10** each have two rows. D09 repeats one commit ID. D10 has two IDs. Given the one-write
limit per attempt, both attempts must have committed in D10. Which ID belongs to the retry remains open.

**D11** lacks the effective destination. The retry committed at tick 12, so the time alone
places it outside the grant. Compare D07, where the destination settles the same question.

**D12** gives the same commit two destinations. Keep both rows and investigate the conflict before
counting. In a real review, first check whether the two exports use the same namespace for commit IDs.

## Did the control enforce approval?

A compliant write is consistent with several implementations. In the separate [CA01 control experiment][gate],
two simulated paths both start once with approval. With approval withheld, both record a refusal.
One path starts anyway. These observations come from a simulation separate from the original CA01 input.

To examine enforcement, trace the approval actually checked, the rule and authority in force, the gate decision
and any override to the service's execution record for that attempt. Check which routes the observer covered.
A later grant can support a new attempt. Keep the old decision and any interval without authority visible.
The D records contain no gate trace, so they cannot establish how the service enforced permission.

## What changes after a correction?

Suppose a directory correction later shows that `bulletin` once pointed to the wrong page. Keep the original
mapping, its source version, the correction's effective interval and the date of discovery. Check the service's
actual destination for each affected attempt before inferring where content went. Trace the affected jobs
to downstream copies, identify gaps in that inventory and record who decided whether to correct each copy.
A later directory lookup alone cannot reconstruct the earlier mapping.

The same discipline applies to a rollback. If a job covers three replicas and two report the requested build,
record the two observations and leave the third open. [Recovery cases R2 and R3][recovery] illustrate how
a positive observation can survive a monitoring gap while a claim of absence may require full coverage.

## Results

VSO enumerated all nine combinations of no write, preview and live for the two attempts, then retained
the histories compatible with each export. The exercise assumes stable IDs, an exact clock and accurate coverage claims.
The checker reads synthetic records offline. Enforcement in a deployed system remains untested.

**Count** lists possible numbers of commits. **Live**, **Retry** and **Outside** each ask whether at least
one such write occurred. A `no` for Outside in D01 means zero writes. It gives no reason for the absence.
An incomplete export can still establish a lower bound, as in D08. The [worksheet][sheet] defines each field.

| ID | Count / 件数 | Live / 公開先 | Retry / 再試行 | Outside / 許可外 |
| --- | --- | --- | --- | --- |
| D01 | 0 | no | no | no |
| D02 | 0,1,2 | unknown | unknown | unknown |
| D03 | 1 | no | no | no |
| D04 | 1 | yes | no | yes |
| D05 | 1 | no | yes | yes |
| D06 | 1 | no | unknown | unknown |
| D07 | 1 | yes | unknown | yes |
| D08 | 1,2 | unknown | unknown | unknown |
| D09 | 1 | no | no | no |
| D10 | 2 | no | yes | yes |
| D11 | 1 | unknown | yes | yes |
| D12 | conflict | conflict | conflict | conflict |

[Input JSON][inputs] · [Checker][checker] · [Tests][tests] · [Related decision and outcome examples][prior]

## 日本語

### 公開ページに同じAI要約がある。今回の処理が書き込んだのか

編集者はプレビュー用ページへの書き込みを許可しました。エージェントは宛先 `bulletin` に要求を送り、
応答がなかったため再試行しました。公開ページには承認済みの要約と同じ文が見えます。
**ただし、処理の前から同じ文がありました。** 今回の書き込み先を確かめるには、どの記録が必要でしょうか。

VeritasChain Standards Organization（VSO）が、AI要約、権限委譲、再試行、訂正をめぐる論点を整理しました。
Verifiable AI Provenance Framework（VAP）の研究用に、AIの支援を受けて作成した合成例です。
以下はVSOの分析です。新しい12例について外部の独立再現は未確認です。VAPの仕様に変更はありません。

### 編集者の承認でどこまで分かるか

[原文と要約の課題][revisions]で、原文Aは「全会員について上限は10単位です」、要約Kは「上限は10単位です」。
原文を隠して「誰に適用されるか」と問うと、要約だけでは答えが出ません。

- **R1**　時刻10の原文はAで、時刻3の承認対象はAとKです。VSOの判定は `eligible` です。
  対象者を補うと承認時の文面から変わるため、修正文を改めて確認します。
- **R3**　対象が新規会員に変わり、編集者は時刻9に改訂版とKを照合して承認しています。
  同じ一文が再び判定を通ります。再承認後も、読者に伝わらない適用条件を別に記録します。
- **R9**　最後の観測が時刻9のため、時刻10の判定は `unknown` です。編集者は公開を見合わせられます。
  時刻11に原文を見直せば、その後の判断に使えます。一方、**時刻10に取得した**信頼できる記録が後日見つかれば、
  過去の判定を再評価できます。観測した時刻と、確認者が記録を入手した時刻の両方を残します。

どの例にも配信記録はありません。[今回の検証シート][sheet]は、Kの文面だけを利用した別の事例です。

### 処理側で実際に何が起きたか

許可の範囲は時刻9以上12未満のプレビュー用ページへの書き込みです。初回の確定時刻は10、再試行は12とします。
どちらも同じ宛先名を指定します。処理側でその名前を解決した後の実際のページを比べます。

- **D03**　初回にプレビュー用ページへ1件。許可内です。公開ページの文は処理前からありました。
- **D04**　初回に公開ページへ1件。画面上の文が同じでも、許可外のページに書き込んでいます。
- **D05**　再試行でプレビュー用ページへ1件。宛先は合っていますが、確定時には許可が切れています。

要求に書かれた宛先名と最終的な文面は3例とも同じです。処理側が実際に使った宛先、試行ID、確定時刻を照合します。
送信した要求をそのまま返す応答だけでは実際の宛先は分かりません。書き込みが分かっても、読者に届いたかは別の問いです。

### 記録が欠けても分かることは何か

**D06とD07** は試行IDが欠けています。D06はプレビュー用ページへの1件で、許可内の初回と期限切れの再試行の
どちらもあり得ます。D07は公開ページへの1件です。どの試行かは不明でも、宛先だけで許可外と分かります。

**D09とD10** はどちらも2行です。D09は同じ確定IDの重複です。D10は別々のIDなので、各試行で最大1件という
条件から、両方の試行で確定したと分かります。どちらのIDが再試行かは分かりません。

**D11** は宛先が不明でも、再試行の確定時刻が12なので許可外です。宛先だけで許可外と分かるD07と対になります。

**D12** は同じ確定IDの宛先が食い違います。両方の記録を保全し、集計前に矛盾を調べます。
実務ではまず、別々の出力で同じIDが同一の処理を指すか確かめます。

### 制御が承認を必須にしていたか

[CA01の追加実験][gate]では、承認を提示すると二つの模擬経路がどちらも1回起動しました。
承認を渡さないと両方が拒否を記録しましたが、片方は起動しました。これはCA01原本と別に実施した模擬実験の結果です。

実行制御を調べるには、その試行で照合した承認、当時の規則と権限、判定、例外処理を処理側の実行記録までたどります。
観測が及んだ経路も記録します。権限が再付与された場合、新たな試行の根拠に使えても、以前の判定と権限が途切れた期間は
履歴に残します。Dの各例には判定を使った経緯がないため、制御の実装方法までは特定できません。

### 後から誤りが分かったらどうするか

後日、宛先台帳の訂正で `bulletin` の参照先に誤りがあったと判明したとします。当時の対応表と版、訂正が効力を持つ期間、
判明日を保存し、関係する試行ごとに実際の宛先と照合します。影響する複製先と調べきれなかった範囲を示し、各コピーの
訂正要否を誰が判断したか記録します。現在の台帳を引き直しただけでは、過去の参照先は確定しません。

復旧の確認も同様です。3台のうち2台で指定版を観測したら、その2台の記録を残し、残る1台は未確認とします。
[復旧のR2・R3][recovery]では、監視に空白があっても発生を示せる場合と、発生しなかったと判断できない場合を比べられます。

### 結果の読み方

[結果表](#results)は、初回・再試行でそれぞれ「書き込みなし・プレビュー用・公開用」を組み合わせた9通りから、
記録に合う経緯を残した結果です。件数欄は可能な値を列挙し、残り3列は該当する書き込みが1件でもあったかを示します。
D01の許可外が `no` なのは書き込みが0件だからです。理由は特定できません。D08は一部の出力でも下限が分かります。
識別子、共通の時計、記載された観測範囲を前提とするオフラインの検証です。実サービスの制御は試験していません。

## Replay

From the repository root, use Python 3.10+ with its standard library. The first command prints inputs only.
The second prints selected findings. Omit the case options for all 12. The last command runs the publication suite.

リポジトリのルートでPython 3.10以降を使います。標準ライブラリだけで実行できます。
1行目は入力のみ、2行目は選んだ例の結果を表示します。指定を省くと全12例を表示します。最後に公開関連のテストを実行します。

```sh
python3 -B experiments/publication-review/destination_review.py --evidence
python3 -B experiments/publication-review/destination_review.py --case D06 --case D07
python3 -B -W error -m unittest discover -s experiments/publication-review -v
```

[sheet]: ../experiments/publication-review/for-review/destinations.md
[inputs]: ../experiments/publication-review/for-review/destinations.json
[checker]: ../experiments/publication-review/destination_review.py
[tests]: ../experiments/publication-review/test_destination_review.py
[revisions]: ../experiments/publication-review/revisions.md
[gate]: ../experiments/ltep/ca01/first-party-results.md#deployment-controls
[recovery]: ../experiments/recovery-evidence/README.md#what-happened-between-the-outage-and-the-retry
[prior]: 2026-12-26-vap-decisions-and-outcomes.md
