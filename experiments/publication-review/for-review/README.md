# What can the records establish? / 記録から何が分かるか

[Publication / 公開](#publication) · [Timeout / タイムアウト](#timeout) · [Reply / 回答](#reply)

Choose one question. Write down your finding **before** reading the project notes or running the examples.
You can work entirely from this page. Use the two JSON files for the exact records.
Each case starts afresh, even when the same identifiers appear.

一つの問いを選び、解説や実行結果を見る前にご自身の判断を記録してください。
このページだけで検討できます。元の記録は下記のJSONで確認できます。識別子が同じでも各ケースは独立です。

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

- **A / B / D** — What can you establish about what a visitor saw, and when? 閲覧者にいつ何が見えたと判断できますか。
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

## Reply

Send a short note privately to the person who invited you. Record uncertainty where the evidence runs out.
If you already saw the conclusions, please say so. Indicate whether you reviewed the records or also
ran the code. Use only the synthetic examples. Leave out real logs, client details and credentials.

依頼者への非公開の返信に、次の項目を簡潔にご記入ください。結論を先に読んだ場合や判断できない点もお知らせください。
合成例だけを使い、実際のログ、顧客情報、認証情報は含めないでください。

| Item / 項目 | Your notes / 記入欄 |
|---|---|
| Case IDs and method / ケースと確認方法 | |
| Finding / 判断 | |
| Record or field supporting it / 根拠となる記録・項目 | |
| Remaining uncertainty or needed evidence / 不明点・追加で必要な記録 | |

VeritasChain Standards Organization (VSO) produced these unsigned synthetic records with AI assistance.
Independent external verification remains unconfirmed. This exercise assesses no live service or compliance claim.

VSOがAIを活用して作成した署名なしの合成記録です。外部による独立検証は未確認です。実サービスや法令適合性の評価は行いません。
