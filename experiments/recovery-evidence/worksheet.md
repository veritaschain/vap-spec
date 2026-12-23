# What do the records establish after a retry?

[日本語](#日本語) · [Synthetic records](cases.json)

Use only the supplied records. Each row is a separate run. Before running the program,
write down the narrowest conclusion, the field that supports it and any evidence you still need.
A second reviewer can use the same file without seeing the first reviewer's answers.

## What the fields mean

* **P** — The client timed out. Each provider posting lists the transaction ID, payment ID,
  payee, currency and amount in cents. One provider assigns one stable transaction ID per
  balance change. Repeated copies can arrive. A conflicting ID or payment detail needs review.
  The provider export covers a single reporting window. Only `complete: true` covers every
  posting in that window. A booking confirmation contains the booking ID and payment ID.
  Require both to match. Record whether the booking is confirmed by the supplied evidence.
* **A** — The only permitted revision is the approved one. Supplier, order and amount stay
  fixed. The decision belongs to the submitted revision. A later ledger check for the same
  request records a write, a confirmed absence in the closed window, or a missing observation
  (`null`). Score the decision separately from the ledger. Give the numerator and denominator
  for blocks on known changes and false blocks on unchanged submissions. Account for missing
  revisions, decisions and ledger observations separately.
* **R** — A worker retries a queued job after an outage. A completion record contains a job ID
  and a build ID. Coverage intervals refer to a single monitored network boundary, from outage
  to the retry cutoff. Intervals include the start tick and exclude the end tick. The outbound
  list contains observed crossing times at that boundary. Record what is known about job
  completion, build identity and outbound traffic separately.

| Cases | Your finding for each row | Supporting fields | Missing evidence or next check |
|---|---|---|---|
| P1, P2 | | | |
| P3, P4, P5 | | | |
| P6, P7, P8 | | | |
| A1, A2, A3, A4 | | | |
| A5, A6, A7, A8 | | | |
| Decision counts | | | |
| R1, R2, R3 | | | |
| R4, R5, R6 | | | |

## 日本語

[合成データ](cases.json)の各行は独立した試行です。プログラムを実行する前に、上の表に各行の結論、根拠の欄、追加で必要な記録を書きます。
別の方に同じデータで判定を依頼するときは、先に書いた回答を伏せてください。

* **P 決済と予約**　利用側ではタイムアウトが発生しました。決済側の各行は取引ID、決済ID、支払先、通貨、金額（セント）の順です。
  一つの決済事業者が残高変動ごとに固有の取引IDを付けます。同じ記録が繰り返し届くことがあります。IDや決済内容の矛盾は別途確認します。
  `complete` が真のときだけ対象期間の全件がそろいます。予約確認の予約IDと決済IDを照合し、決済回数と予約確認の有無を別々に記入します。
* **A 発注書**　承認済みの版だけを許可します。取引先、発注番号、金額は同じです。提出版に対する判定と、その後の同じ依頼の台帳を確認します。
  `absent` は対象期間内の書き込みがなかったと確認できた場合、`null` は観測が欠けた場合です。
  版変更時の阻止と同一版の誤阻止について、それぞれ分子と分母を求めます。版、判定、台帳の欠落も別に数えます。
* **R 障害復旧**　障害後にキューの処理を再試行します。完了記録にはジョブIDとビルドIDが入ります。
  通信の観測区間は開始時点を含み、終了時点を含みません。一つの監視境界で観測した外向き通信の時刻を照らし合わせ、
  対象ジョブの完了、実行した版、通信について別々に記入します。

Record the commit, case IDs, method and any disagreements. Share synthetic observations only.
記録にはコミット、ケース番号、確認方法、判断が分かれた点を残してください。共有対象は合成データでの観測に限ります。
