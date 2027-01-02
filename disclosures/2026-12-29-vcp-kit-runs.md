# What did the two VCP kit runs establish?

**29 December 2026** · [日本語](#日本語)

**Update, 2 January 2027.** The two kit runs and the [separate verifier comparison](#what-did-the-first-comparisons-show) answer different questions.
Read the [external report](https://github.com/veritaschain/vcp-sdk/issues/32#issuecomment-8281147910) alongside
[VSO’s check of the eight tables](https://github.com/veritaschain/vcp-sdk/issues/32#issuecomment-8296325992).
The check confirms the reported totals. The tables alone cannot establish when or where the verifiers ran.
VSO counted the recorded Python results without recomputing each comparison.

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

## What did the first comparisons show?

**1 January 2027.** VSO received the comparison it had requested. Two
separately written VCP 1.2 verifiers used the same SDK test data. The
reporter said an AI tool wrote both verifiers from the specification
and that the first results were saved before the sessions read the
expected answers.
The exercise was partly blind. The starter guide and file names gave
clues about some checks. The available session logs are incomplete.

Python counted **5,200 cases** in `vectors.json`. Go counted
**5,219 values**. Both counted **114 cases** in `hostile.json`.
Each row shows the matches and mismatches for one run under the
reporter's scoring rules. In **19** Python cases the expected field
names a category and rejecting the input counts as a match.

| Stage | Verifier and settings | `vectors` matches | `vectors` mismatches | `hostile` matches | `hostile` mismatches |
| --- | --- | ---: | ---: | ---: | ---: |
| First | Python | 5,167 | 33 | 71 | 43 |
| First | Go | 5,172 | 47 | 73 | 41 |
| First | Go, exact integers | 5,208 | 11 | 82 | 32 |
| Later | Python | 5,167 | 33 | 75 | 39 |
| Later | Go | 5,172 | 47 | 74 | 40 |
| Later | Python, exact integers | 5,184 | 16 | 97 | 17 |
| Later | Go, exact integers | 5,213 | 6 | 91 | 23 |
| Later | Python, SDK interpretations and adjusted settings | 5,200 | 0 | 114 | 0 |

Only the last row shows agreement throughout. By then the expected
answers were known and the verifier used the SDK interpretation guide.
That result cannot tell us whether the specification alone leads to the
same answers.

VSO recounted the match flags in the **8** result tables and found no
difference from the reported totals. VSO did not rerun either verifier
or independently establish the order in which the sessions read the
materials. The next review should identify which differences depend
on the specification, the schema or SDK settings.

VSO records this comparison as received. The counting criteria remain
a proposal. The earlier kit report still covers two runs of the supplied
code. This comparison adds no kit run or claim of independent verification.

## 日本語

**2026年12月29日**

**2027年1月2日追記**　キットの実行2回と[別々に作成した検証器の比較](#初回の比較で何が分かったか)は、確認した対象が異なります。
[外部からの報告](https://github.com/veritaschain/vcp-sdk/issues/32#issuecomment-8281147910)と
[VSOによる結果表8件の照合](https://github.com/veritaschain/vcp-sdk/issues/32#issuecomment-8296325992)で集計値は一致しました。
表だけでは実行時刻や環境は確認できません。Pythonについては、記録済みの判定を数え直し、各行の比較は再実行していません。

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

### 初回の比較で何が分かったか

**2027年1月1日**、VSOが依頼した比較結果が届きました。別々に作成した
二つのVCP 1.2検証器に、同じSDKのテストデータを与えたものです。
報告者によると、どちらもAIツールが仕様書を基に作成し、初回の結果は
期待値を読む前に保存したとのことです。ただし、
入門ガイドやファイル名から一部の検査内容を推測できたため、完全なブラインド
試験ではありません。作業ログにも省略があります。

`vectors.json` では、Pythonは**5,200件のケース**、Goは**5,219個の値**を
数えました。`hostile.json` では、どちらも**114件のケース**を数えました。
報告者の採点方法に従い、期待値との一致数と不一致数を実行ごとに示します。
Pythonのうち**19件**は期待値の欄が分類名で、入力を拒否すると一致と数えます。

| 段階 | 検証器と設定 | `vectors` 一致 | `vectors` 不一致 | `hostile` 一致 | `hostile` 不一致 |
| --- | --- | ---: | ---: | ---: | ---: |
| 初回 | Python | 5,167 | 33 | 71 | 43 |
| 初回 | Go | 5,172 | 47 | 73 | 41 |
| 初回 | Go、整数を正確に保持 | 5,208 | 11 | 82 | 32 |
| 後続 | Python | 5,167 | 33 | 75 | 39 |
| 後続 | Go | 5,172 | 47 | 74 | 40 |
| 後続 | Python、整数を正確に保持 | 5,184 | 16 | 97 | 17 |
| 後続 | Go、整数を正確に保持 | 5,213 | 6 | 91 | 23 |
| 後続 | Python、SDKの解釈文書を参照して設定を変更 | 5,200 | 0 | 114 | 0 |

全件が一致したのは最終行だけです。この時点ではすでに期待値を読み、SDKの
解釈文書も参照していました。仕様書だけで同じ結果になるかは分かりません。

VSOは結果表**8件**の一致判定を数え直し、報告された集計値と一致することを
確認しました。検証器の再実行や、各セッションが資料を読んだ順序の独自確認は
行っていません。次の確認点は、どの差が仕様書、スキーマ、SDKの設定に
由来するかです。

VSOはこの比較を受領済みとして記録します。集計基準は提案段階です。
既報の再現キットの報告は配布コードを二度実行した結果を扱っています。
今回の比較でキットの実行回数は増えず、独立検証の実績にも計上していません。
