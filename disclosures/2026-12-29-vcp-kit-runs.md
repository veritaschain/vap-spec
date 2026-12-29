# What did the two VCP kit runs establish?

**29 December 2026** · [日本語](#日本語)

The VeritasChain Standards Organization (VSO) asked who ran the
VeritasChain Protocol (VCP) reproduction kit and whether the runs
also tested a separate implementation.

The reporter confirmed that an automated session ran the supplied
kit twice on the reporter’s server. Both runs used the supplied code.
The reporter also confirmed that neither run exercised a separate
implementation against the test vectors.

**One report, two runs.** This clarification adds no report or run.
The matching results describe what the supplied code produced in
another environment. To compare implementations, a reviewer would
need results from separately written code on the same vectors.

VSO has proposed counting criteria and has yet to adopt them. It
publishes no count of independent verifications or reproductions.

## What counts as a run?

A plan to try the kit adds no result. Suppose a reviewer starts the
first script and it stops before any test runs. Record the attempted
command, kit revision and error. Mark the tests as unrun. If a later
revision works, keep the first attempt and the later output separate.

When reviewing a report, also check what help VSO provided before or
during the attempt. A note about a fix documents assistance. Check
the run record to see which revision the reviewer actually used.

The existing total remains **one report covering two runs**. The
example above is hypothetical.

## 日本語

**2026年12月29日**

VeritasChain Standards Organization（VSO）は、VeritasChain Protocol（VCP）の
再現キットを誰が実行したか、別の実装も試したかを報告者に確認しました。

報告者は、自身のサーバーで自動化されたセッションが配布キットを
2回実行したと説明しました。どちらも配布されたコードを使い、別の実装に同じテストベクトルを
入力する試験は行っていません。

**報告は1件、実行は2回です。** 今回の補足で件数は増えません。
結果の一致が示すのは、別の環境で配布コードを実行したときの出力です。
実装同士を比較するには、別に書いたコードに同じテストベクトルを入力した結果が必要です。

VSOの集計基準は提案段階です。VSOは独立した検証や再現の件数を公表していません。

### 実行予定と実行結果をどう区別するか

キットを試す予定だけでは実行結果は増えません。架空の例で、最初のスクリプトが
テスト開始前に止まったとします。試したコマンド、キットの版、エラーを記録し、
テストは未実行とします。後の版で動いた場合も、最初の試行と後の出力を分けて残します。

報告を確認する際は、試行前や試行中にVSOがどんな支援をしたかも確認します。
修正の案内は支援の記録です。確認者が実際に使った版は実行記録で確かめます。

既報の件数は**報告1件、実行2回**のままです。
