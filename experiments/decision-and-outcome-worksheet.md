# What happened after the decision? / 判定後に何が起きたか

**VSO · 26 December 2026 · [Public inputs / 使用する公開版][pin]**

Choose one comparison. Record your first finding before reading the explanations or running the checkers.
Use one copy of the form per claim. Keep changes to your answer in the second section.
The exercises use synthetic data. There is no need to submit anything or identify yourself.

次から1組を選び、解説を読んだり検証器を実行したりする前に最初の判断を記入してください。
確かめたい主張ごとに記入欄を複製し、照合後の修正は別欄に残します。
すべて合成例です。回答の提出や個人情報の記入は不要です。

## Choose a comparison / 比較する記録

1. [LTEP-CA01](ltep/ca01/LTEP-CA01-inputs.txt) · [Case worksheet / 個別シート](ltep/ca01/LTEP-CA01-worksheet.txt)<br>
   What is the latest time by which the signed approval existed? What establishes use by the gate?<br>
   署名付き承認書は遅くともいつまでに存在しましたか。配備時に使ったと判断するには何が必要ですか。
2. [Recovery / 発注・決済・通信](recovery-evidence/worksheet.md) · [Records / 記録](recovery-evidence/cases.json)<br>
   Compare A2, A5 and A6. What can you say about each ledger? For P3–P5, give a count or a lower bound.<br>
   A2・A5・A6で台帳について何が分かりますか。P3〜P5では記帳の件数か下限を記入してください。
3. [Saved payment history / 保存した決済履歴][summary]<br>
   Find `provider_response_lost`. At each step, what could the app, provider and collector each establish?
   Which counters are cumulative? Compare the first step with `collector_stopped`.<br>
   各段階でアプリ・決済先・収集側が確認できた事実と累計値を区別し、
   `provider_response_lost` と `collector_stopped` の初回記録を比べてください。
4. [Publication / 公開](publication-review/for-review/README.md) · [Corrections / 改訂][revision]<br>
   Compare page observations A, B and D. Then compare revision trials R2, R3 and R11.
   Which record establishes what a recipient received? When, if ever, did H1–H3 identify the change?<br>
   A・B・Dで観測したページと、改訂例R2・R3・R11の公開判断を別々に検討してください。
   実際に届いた内容を示す記録はありますか。H1〜H3で変更を特定できたのはいつですか。
5. [Invoice / 請求書](invoice-review/worksheet.md) · [Recovery / 障害復旧](recovery-evidence/worksheet.md) ·
   [Corrections / 改訂][revision]<br>
   Write three separate findings for R2. Could another reader locate each record from your answer?<br>
   3種類のR2について、別の読者が元の記録を特定できるように判断を1件ずつ記入してください。

## First assessment / 初回の判断

| Field / 項目 | Your notes / 記入欄 |
| --- | --- |
| Commit, path, case ID and input version / コミット・パス・事例番号・入力版 | |
| Claim and decision time / 確かめたい主張・判断時点 | |
| Approved object, version and policy / 承認対象・版・適用規則 | |
| Attempt ID, decision and evidence of use / 試行ID・判定・判定が使われた根拠 | |
| Destination observation and exact field / 処理先の観測・根拠となる項目 | |
| Covered interval, routes and gaps / 観測区間・経路・空白 | |
| Count or bound, unit, exclusions and conflicts / 件数または上下限・単位・除外・矛盾 | |
| Finding in one sentence and missing evidence / 結論を1文で・不足する記録 | |

## After comparison / 照合後

| Field / 項目 | Your notes / 記入欄 |
| --- | --- |
| Manual check, existing checker or separate implementation / 手作業・既存検証器・別実装 | |
| Command, tool version, inputs and assistance used / コマンド・環境・入力・使用した支援 | |
| Differences, exact fields and any change of view / 相違点・該当項目・判断の変更 | |
| What remains open and the next observation needed / 未確認の点・次に必要な観測 | |

Keep the original assessment and any supporting output private unless you decide to share them.
If you wish to publish a result, agree separately on the exact wording, attribution and destination.
A completed sheet alone provides no permission to publish.

初回の判断と出力は、共有を決めるまで手元に保管してください。公表を希望する場合は、
掲載文面・氏名等の表記・掲載先について別途合意します。シートの記入だけで公開に同意したことにはなりません。

[Compare with VSO's findings / VSOの解説と照合する](../disclosures/2026-12-26-vap-decisions-and-outcomes.md)

[pin]: https://github.com/veritaschain/vap-spec/tree/cb3cb863e1d0be417e63663d1e136de87407b372
[summary]: ../research-distribution/2026-11-06-payment-collector/original/summary.json
[revision]: publication-review/for-review/revisions.md
