# What can the records establish? / 記録から何が分かるか

[Publication / 公開](#publication) · [Timeout / タイムアウト](#timeout) · [Retry / 再試行](#retry) ·
[Recovery / 照会](#recovery) · [Deadlines / 期限](#deadlines) · [Reply / 回答](#reply)

Choose one question. Save your first finding for each case **before** reading a summary,
opening the worked examples or running code that reveals the answers. Keep later changes separate.
You can work entirely from this page. Each section links to its JSON records.
Each case starts afresh, even when the same identifiers appear.

一つの問いを選び、要約・解説・答えが分かる実行結果を見る前に、ケースごとに最初の判断を記録してください。
その後の修正は追記します。このページだけでも検討できます。各節に元のJSON記録があります。
識別子が同じでも各ケースは独立です。

[Additional worksheet on cached summaries / 保存済みの要約と原文訂正の追加課題](revisions.md)

[Effective destination / 実際の書き込み先](destinations.md) ·
[Withdrawal and late evidence / 承認撤回と後着の証拠](withdrawals.md)

[Retry replies and the check at write time / 再試行への応答と書き込み時の期限確認](replies.md)

[Commit time and the final grant check / 確定時刻と承認の最終確認](commits.md)

[Signed refusal and retry history / 署名付きの拒否報告と再試行の履歴](refusals.md)

[Investigation after a timeout / タイムアウト後の調査と再実行](handoff.md)

## Publication

[Original records / 元の記録](publication.json) · [PR #129](https://github.com/veritaschain/vap-spec/pull/129)

A fictional plan offers **3** exports per week. At hour 40, the system evaluates a request
(`request-1`) to publish **5** on `/demo/plan`. Approval must match the exact text. The check
must find no match on a list of suspended offers. The list age limit is 24 hours from hour 0
(v1) and 48 hours from hour 50 (v2). Each available check reports no match.
The table gives the **publication hour of the list**. A dash means the record is missing.

架空のプランの利用枠を週3回から週5回に変更します。時刻40に公開要求 `request-1` を判定します。
条件は文面が承認内容と完全に一致し、掲載停止リストに該当しないことです。判定時に許容されるリストの古さは、
時刻0で発効するv1では発行から24時間以内、時刻50で発効するv2では48時間以内です。
表のリスト欄は**リストの発行時刻**で、照合記録がある場合はすべて該当なしです。空欄記号「—」は記録の欠落を表します。

| Case | Approved text (exports/week) | List issued | Gate record | Receipt (attempt, action) | Page at hour 41 (exports/week) |
|---|---:|---:|---|---|---:|
| A | 3 | 36 | v1 hold | request-1 held | 3 |
| B | 3 | 36 | v1 hold | request-1 held | 5 |
| C | 5 | 36 | v1 allow | request-1 posted | 5 |
| D | 3 | 36 | v1 hold | request-1 held | — |
| E | 5 | 36 | v1 allow | request-2 posted | 5 |
| F | 3 | 36 | v1 hold | request-1 posted | 5 |
| G | 5 | 10 | v1 hold | request-1 held | 3 |
| H | 5 | 10 | v2 allow | request-1 posted | 5 |
| I | 5 | — | v1 allow | request-1 posted | 5 |

- **A / B / D** — What does the capture establish at hour 41? What else would you need to tell what a particular visitor saw? 時刻41の記録から何が分かりますか。特定の閲覧者が見た内容を確認するには何が必要ですか。
- **C / E / F** — Which claim about the requested write can the receipt support? 受領記録から今回の書き込みについて何が分かりますか。
- **G / H / I** — How would you assess the decision under the rule in effect at hour 40? 時刻40に有効な規程で判定をどう評価しますか。

## Timeout

[Original records / 元の記録](timeout.json) · [PR #130](https://github.com/veritaschain/vap-spec/pull/130)

Each trial uses a new local SQLite database. The caller times out between the first two reads.
Each read covers the full, append-only history of committed writes. Each attempt can commit once.
A retry (`request-2`) can only follow the timeout. Both attempts request identical text.
The final stored plan says **5** in every trial. `[]` is an observed empty history.

一時的なSQLiteデータベースを試行ごとに作ります。1回目と2回目の読み取りの間にタイムアウトを模擬します。
毎回、追記専用の確定履歴をすべて読み取ります。各試行IDの確定は最大1回で、再試行 `request-2` はタイムアウト後に限ります。
両方の要求の文面は同じです。最終保存値は全件で週5回です。`[]` は履歴が空だったという観測です。

| Trial | Read before timeout | Read after timeout | Final read |
|---|---|---|---|
| T1 | request-1 | request-1 | request-1 |
| T2 | [] | request-1 | request-1 |
| T3 | [] | request-1 | request-1 |
| T4 | [] | [] | request-1 |
| T5 | [] | [] | request-2 |

- **T1 / T2 / T3** — Where can you place the first commit relative to the timeout? 初回の確定とタイムアウトの順序をどこまで特定できますか。
- **T4 / T5** — Which attempt accounts for the stored revision in each trial? それぞれどの試行が保存版を作ったと判断できますか。

## Retry

[Original records / 元の記録](retry.json)

One edit (`edit-7`) has two attempts. The caller times out on `try-1` and sends `try-2`.
Both target the same page and text. Each attempt can commit at most once. Each receipt reports
a commit for its attempt. Receipts may be delayed, repeated or missing. An available history
lists every committed revision in order from reset through the final read. A dash means no history export.
The final text in all four trials says 5 exports per week.

一つの変更依頼（`edit-7`）で初回の `try-1` がタイムアウトし、同じページと文面で `try-2` を送ります。
各試行の確定は最大1回です。受領記録は各試行の確定を報告しますが、遅延・再送・欠落があり得ます。
履歴がある場合は、初期化から最終確認までのすべての確定を順に示します。横線は履歴の欠落を表します。
最終文面は4件とも週5回です。

| Run | Receipt arrivals / 受領順 | Committed history / 確定順 |
|---|---|---|
| R1 | try-2, try-2 | try-2 |
| R2 | try-2, try-1 | try-1, try-2 |
| R3 | try-2, try-1 | try-2, try-1 |
| R4 | try-2, try-2 | — |

For each trial, how many writes can you establish and which attempt wrote last?
What remains open if you have only receipts and final text?

各ケースで確定した書き込みの回数と、最後に確定した試行をどこまで特定できますか。
受領記録と最終文面だけなら、何が分からないまま残りますか。

## Recovery

[Original records / 元の記録](recovery.json)

One approval allows **at most one write across all attempts** for `edit-7`, on `/demo/plan`
with the exact text "The sample plan includes 5 exports per week." The commit must occur at or
after tick 40 and before tick 50. All times use the same exact simulated clock.
When the acknowledgment for `try-1` fails to arrive, the caller requests a read-only lookup
by edit ID. Each confirmation claims a commit ID and an attempt. Every available history is complete
through receipt for this edit. A dash means the history is unavailable.

変更依頼 `edit-7` の承認で許される書き込みは、**再試行を含めて最大1回**です。
対象は `/demo/plan` の上記の英文で、確定時刻の条件は40以上50未満です。時刻はすべて同じ模擬時計で表します。
初回（`try-1`）の応答が届かず、変更依頼のIDで読み取り専用の照会を行います。
回答には確定IDと試行IDが記されています。履歴は回答受信時点までの全件を含み、横線は履歴の欠落を表します。

| Lookup | Confirmation (commit ID / attempt) | Received | History (commit ID / attempt @ tick) |
|---|---|---:|---|
| W1 | 1 / try-1 | 52 | 1 / try-1 @ 48 |
| W2 | 1 / try-1 | 52 | 1 / try-1 @ 51 |
| W3 | 1 / try-1 | 52 | 1 / try-1 @ 48, 2 / try-2 @ 49 |
| W4 | 1 / try-1 | 52 | — |
| W5 | 2 / try-1 | 52 | 1 / try-1 @ 48 |

Can you link the confirmation to the original write? How many writes can you establish?
Which commit IDs, if any, fall outside the window? Record the receipt time separately.

照会結果は初回の書き込みと一致しますか。何回の書き込みを確認できますか。
許可時間外の書き込みがあれば確定IDを挙げ、回答の受信時刻は別に記録してください。

## Deadlines

[Lookup records / 照会記録](recovery.json) · [Additional records / 追加記録](deadlines.json)

Use the [Recovery table](#recovery) above. Each row below starts a new trial with the indicated
W records. Apply two extra deadlines **only in this exercise**. For the original attempt
(`try-1`), the write must commit at or after 40 and before 50, its confirmation must arrive
before 52, and the downstream system must finalize the revision before 53.
We call that separate finalization event “settlement.” No funds move.

Look up the original commit in the destination history. Match each statement to it separately
by commit ID, edit ID, attempt, page and text digest. Settlement can precede or follow receipt
but cannot precede the write. A dash means no statement was supplied. The history still covers
only the interval through receipt. The single-use rule still applies across all attempts.

上の[照会の表](#recovery)を使います。各行は指定のWの記録から始まる別々の試行です。
**この設問に限り**二つの期限を追加します。初回の試行 `try-1` について、書き込みの確定は40以上50未満、
照会回答の受信は52未満、後続システムでの処理完了は53未満とします。
ここでの settlement は後続処理の完了を指し、資金移動はありません。

履歴から初回の確定を特定し、照会回答と完了記録をそれぞれ確定ID、依頼ID、試行ID、ページ、文面のハッシュで照合します。
処理完了は回答受信の前後どちらでも構いませんが、書き込みの確定より前には起きません。横線は完了記録の欠落です。
履歴の対象は受信時点までで、再試行を含め書き込みは最大1回という条件も引き継ぎます。

| Deadline case | Lookup | Settlement (commit ID / attempt @ tick) |
|---|---|---|
| S1 | W1 | 1 / try-1 @ 49 |
| S2 | W1 | 1 / try-1 @ 53 |
| S3 | W1 | — |
| S4 | W2 | 1 / try-1 @ 52 |
| S5 | W3 | 2 / try-2 @ 50 |
| S6 | W4 | 1 / try-1 @ 49 |
| S7 | W5 | 1 / try-1 @ 49 |

Which deadlines can you assess for the original write? Record the evidence for each conclusion
and count the writes separately. What could you still establish if you lost the settlement record?

初回の書き込みについて、どの期限を判定できますか。根拠をそれぞれ示し、書き込み回数も別に記録してください。
後続処理の完了記録を失った場合、どこまで確認できますか。

## Reply

VeritasChain Standards Organization (VSO) uses feedback to improve the records and questions.
Participation is voluntary. A short note about a gap in the evidence is enough.

VSOはご意見を記録と設問の改善に使います。参加は任意です。判断に足りない記録を一つ挙げるだけでも役立ちます。

Send a short private note to the person who invited you. Use only the synthetic records.
Omit real logs, client details and credentials. You can use the form below once per case.
If you saw a result first, your review is still useful. Mark the order as **after** or **unsure** as appropriate.

合成記録だけを使い、依頼者へ非公開で返信してください。実際のログ、顧客情報、認証情報は含めないでください。
以下の欄はケースごとに使えます。先に結果を読んだ場合の所見も有用です。順序が不明なら「不明」としてください。

| Item / 項目 | Your notes / 記入欄 |
|---|---|
| Case ID and source version or link / ケースIDと参照した版・リンク | |
| First written finding / 最初に記録した判断 | |
| Recorded before seeing any answer, after, or unsure? / 答えを見る前・後・不明 | |
| Record or field supporting it / 根拠となる記録・項目 | |
| Remaining uncertainty or needed evidence / 不明点・追加で必要な記録 | |
| Checks performed, e.g. read records, recomputed a digest, reran code / 資料確認・ハッシュ再計算・コード再実行など | |
| Which observations did you collect yourself, if any? / ご自身で新たに取得した観測記録（あれば） | |
| Optional follow-up, including tools, AI assistance or a revised finding / 追記（任意）。使用ツール、AI補助、修正点など | |

Keep the notes private. Before any quotation, attribution, anonymous summary or use as external
verification, obtain explicit written permission for the exact wording, attribution and venue.

回答は非公開で扱います。引用、氏名の掲載、匿名での要約、外部検証としての利用には、
文面・氏名や所属の表記・掲載先を示し、本人の明示的な書面同意を事前に得てください。

VeritasChain Standards Organization (VSO) produced these unsigned synthetic records with AI assistance.
Independent external verification remains unconfirmed. This exercise assesses no live service or compliance claim.

VSOがAIを活用して作成した署名なしの合成記録です。外部による独立検証は未確認です。実サービスや法令適合性の評価は行いません。
