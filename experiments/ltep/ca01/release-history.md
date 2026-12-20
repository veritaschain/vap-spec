# What happened between the observations? / 観測の間に何が起きたか

**LTEP-CA01 · 20 December 2026 · VeritasChain Standards Organization (VSO)**

Each row starts a fresh simulation. Only the identities of the approval and build come from
the [public case](LTEP-CA01-inputs.txt). Treat the extra records as truthful within their stated
coverage. They are hypothetical and unsigned. Write down your answers before reading the results.

各行は別々の合成試験です。[原本](LTEP-CA01-inputs.txt)から使うのは承認書とビルドの識別情報です。
追加記録は仮定上のもので、署名はありません。明記した範囲では記録が正しいと仮定します。
結果を見る前に、各行の判断と根拠を残してください。

## A. Was the same approval active throughout? / 同じ承認は有効なままだったか

Use exact ticks 8 through 12, including both ends. A change takes effect at the start of a tick.
The authority reports status after the change. The decision is at tick 12. Compare two rules.
One asks only whether the approval is active at 12. The other requires it to be active at every
tick from 8 through 12. Mark each answer **yes**, **no** or **unknown**.

時点8から12までを両端を含めて調べます。状態は各時点の冒頭でのみ変わり、記録は変更後の状態を示します。
「判定時点12で有効」と「8から12まで常に有効」の二つの条件を、はい・いいえ・不明で評価してください。

**A** = active / 有効　 **S** = suspended / 停止　 **?** = no observation / 欠測

| Case | 8 | 9 | 10 | 11 | 12 | At 12 / 判定時 | Throughout / 全区間 |
|---|---|---|---|---|---|---|---|
| A1 | A | A | A | A | A | | |
| A2 | A | S | S | A | A | | |
| A3 | A | ? | ? | ? | A | | |
| A4 | ? | ? | S | ? | ? | | |

## R. What reached the destination? / 実行先で何回起動したか

In every row the gate consumed the same permit on attempt A, sent one dispatch and recorded
confirmation as pending. The caller timed out. The gate rejected retry B with that permit.
Delivery can fail or repeat. Each delivery starts one workload. The destination assigns a unique
ID to each start and preserves the ID when it sends another copy of the same record.

各行ともゲートは試行Aで許可を一度消費し、起動指示を一度送って確認待ちと記録しました。
呼び出し側のタイムアウト後、同じ許可を使った再試行Bを拒否しました。指示は届かない場合も、
重複して届く場合もあります。実行先では到着ごとに一度起動し、起動ごとに固有のIDを付けます。
同一記録の再送ではIDは変わりません。

Count distinct starts for this operation through the end of the observation window.
All rows refer to the same build and signed approval. A complete export covers every start
in the window. Record the minimum count and the exact count, if known.

対象は観測終了時点までの同一操作・同一ビルド・同一承認書に対応する起動です。完全な履歴は
期間内のすべての起動を含みます。確認できる最小回数と、確定できる場合は総数を記入してください。

| Case | Coverage / 観測範囲 | Start ID (attempt) / 起動ID（試行） | Minimum / 下限 | Total / 総数 |
|---|---|---|---|---|
| R1 | Complete / 完全 | Empty / 空 | | |
| R2 | Complete / 完全 | S1 (A) | | |
| R3 | Complete / 完全 | S1 (A), S2 (A) | | |
| R4 | Partial / 一部 | S1 (A) | | |
| R5 | Complete / 完全 | S1 (A), S1 (A) | | |

For each finding, note the records and assumptions you relied on, any tools you used and
whether you ran code. Keep responses private. Any quotation, anonymous summary, attribution
or use as external verification requires prior written agreement on wording, attribution and venue.

各判断で使った記録・前提・補助ツール・コード実行の有無を記録してください。回答は非公開です。
引用、匿名要約、氏名の記載、外部検証としての利用には、文面・表記・掲載先について事前の書面同意が必要です。

[Compare with VSO’s results / VSOの結果と比較する](first-party-results.md#release-history)
