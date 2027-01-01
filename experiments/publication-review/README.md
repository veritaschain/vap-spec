# Which text appeared after a publication hold?

[日本語](#日本語) · [Run the exercise](review.py) · [Check the results](test_review.py)

**Reviewing independently?** [Open the records and blank response form](for-review/README.md) before
reading the worked examples. All five exercises are available without Python.

独立検証に参加される方は、解説を読む前に[合成記録と回答欄](for-review/README.md)をご覧ください。Pythonは不要です。

[Two cases / R1・R9の2例](for-review/r1-r9.md) ·
[Full worksheet / 全12例](for-review/revisions.md) · [Worked examples / 解説](revisions.md)
Can the same sentence be reused after a correction? Did a hold identify the change?
原文の訂正後に同じ要約を再利用できるか、保留の理由から版の違いを特定できるかを検討します。

[Which page did the service write to? / 実際の書き込み先はどちらか](for-review/destinations.md)
Compare 12 destination and retry cases with the same visible text.
[Review questions and results / 論点と検証結果](../../disclosures/2026-12-29-vap-publication-review.md)

[Which write did the service report on retry? / 再試行への応答はどの書き込みを指すか](for-review/replies.md)
Compare the receipt, write count, expiry and evidence of the check across 14 cases.
[Results and SQLite runs / 結果と再現手順](../../disclosures/2026-12-29-vap-retry-replies.md)

[Was approval withdrawn before the write? / 書き込みの前に承認が撤回されたか](for-review/withdrawals.md)
Review the same retry at two cutoffs. Compare a refusal with the service history.
[Results and offline replay / 結果と再現手順](../../disclosures/2026-12-29-vap-withdrawal-review.md)

[Did the edit happen after a refusal? / 拒否報告と実際の書き込み](for-review/refusals.md)
Compare the gate report, the local rule and the retry history in twelve cases.
[Results and scoring / 結果と集計](../../disclosures/2027-01-01-vap-refusal-review.md)

[Can the next editor retry? / 引き継いだ編集者は再実行できるか](for-review/handoff.md)
Review ten alternatives after the same timeout. Save one judgment before opening the supplements.
[Results and SQLite runs / 結果と再現手順](../../disclosures/2026-12-31-vap-handoff.md)

[Did the transaction commit in time? / 編集の確定は期限に間に合ったか](for-review/commits.md)
Compare two passes over ten cases where the same conditional INSERT stages one row.
[Results and SQLite runs / 結果と再現手順](../../disclosures/2026-12-30-vap-commit-window.md)

An editor changes a sample plan from **3 exports per week** to **5**. The approval covers 3.
The gate says **hold**. The publisher says it held the edit. What did the observer see at hour 41?

Compare A and B below. The only difference is what an observer read on the page.
Try writing down a conclusion and the evidence for it before reading the notes.

## Run offline

From the repository root, use Python 3.10 or later. The exercise uses only the standard library.
The first command prints the inputs as JSON. Give those records and the rules below to another
reviewer before comparing answers with the second command. The third runs the full test suite.

```sh
python3 experiments/publication-review/review.py --evidence
python3 experiments/publication-review/review.py
python3 -m unittest discover -s experiments/publication-review -v
```

Each example resets the same fictional page and attempt IDs. At hour 40 the rule requires approval of the exact
UTF-8 text and a check against a list of suspended offers. The check must find no match and
the list must be at most 24 hours old. Version 2 raises the limit to 48 hours at hour 50.

## Read the four columns separately

**Replay** applies the rule in force at hour 40. **Decision** reports what the gate recorded.
**Receipt** reports the publisher’s action. Each record must match the request’s attempt ID,
page and SHA-256 text digest. **Page** reports a separate observation at hour 41. A page
capture has no attempt ID. It cannot identify which operation produced the text.
Establishing what another visitor saw requires evidence from that visitor's time and viewing context.

| Case | Replay | Decision | Receipt | Page | What a reviewer can say |
| --- | --- | --- | --- | --- | --- |
| A | hold | hold | held | prior | The observer saw 3. A temporary change remains possible. |
| B | hold | hold | held | requested | The observer saw 5. Check for another writer or a gap in enforcement. |
| C | allow | allow | posted | requested | A fresh approval covers 5. All four observations agree. |
| D | hold | hold | held | unknown | No capture exists. What appeared remains open. |
| E | allow | allow | unlinked | requested | The receipt belongs to a different attempt. The observer still saw 5. |
| F | hold | hold | posted | requested | The publisher reports posting against a hold. The observer saw 5. |
| G | hold | hold | held | prior | The new text has approval. The check found no match on a 30-hour-old list. |
| H | hold | allow (v2!) | posted | requested | The recorded policy took effect later. Its limit would permit the same input. |
| I | unknown | allow | posted | requested | The check record is missing. The reviewer cannot confirm eligibility. |

G and H use the same list, published at hour 10. Keep the decision time fixed at hour 40
when comparing the two limits. Replaying G under version 2 answers a hypothetical question.
It leaves the historical hold intact. In I, the missing record leaves open whether anyone ran the check.

To reproduce the ambiguity in I, start with C and keep the recorded decision, receipt and capture
fixed. Substitute G's stale check. The replay changes from **allow** to **hold**. Remove the check
from either export and both become exactly I. A missing or unusable issue time also leaves freshness
unknown. The other three observations remain available. A gate that requires proof of freshness
before posting should hold if it lacks that proof at decision time. A reviewer who sees a gap later
cannot determine from the gap alone what the gate had at the time.

## Review exercise

For each answer, give one point for a conclusion the evidence supports and one for the
specific observation or missing record that justifies it. “Unknown” can earn both points.
For D, “I cannot determine what appeared at hour 41 because the page capture is missing”
earns both. For E, ask for the publisher’s receipt for the original attempt.

In a field review, authenticate the records and their issuers. Have a reviewer separately
capture the target page, time and viewing context. To attribute a change, obtain the destination’s
write history with attempt IDs and revisions. A single capture leaves other times and viewers open.

**Scope of A–I.** VeritasChain Standards Organization (VSO) created this AI-assisted exercise.
One local script simulates all roles with unsigned inputs and a shared clock. It assumes
a fixed page, trusted policy history and accurate observations. The ten regression tests
are first-party checks. Independent reproduction remains unconfirmed. No live publication,
AI service or conformance assessment took place. The exercise leaves the
[CA01 fixture](../ltep/ca01/README.md) and its test counts unchanged.
For a separate experiment with signed local HTML exports, see the
[incident publication pilot](../incident-publication-pilot/README.md).

## Did the write commit before the timeout?

The caller times out. The stored plan later says **5 exports per week**. Did the first attempt
commit before the timeout, after it, or at all? These five trials start afresh with the same edit.
They examine storage. The question of what a visitor saw still needs a page capture.

Run the [SQLite exercise](timeout_review.py) from the repository root. The first command exports
the observations without revealing the order of operations. Try comparing T2 and T3 before
running the second command.

```sh
python3 experiments/publication-review/timeout_review.py --evidence
python3 experiments/publication-review/timeout_review.py
python3 -m unittest discover -s experiments/publication-review -p test_timeout_review.py -v
```

The writer inserts the edit in a transaction on a temporary SQLite database. A separate, fresh
read-only connection reads the committed history before the simulated timeout, again after it,
and once more after the writer closes. Each trial starts with an empty history. The first attempt
and the retry use different IDs for the same page and text digest.

| Trial | Before | After | Final | What the reads establish about the first attempt |
| --- | --- | --- | --- | --- |
| T1 | First | First | First | Committed before the timeout |
| T2 | Empty | First | First | Order unknown |
| T3 | Empty | First | First | Order unknown |
| T4 | Empty | Empty | First | Committed after the timeout |
| T5 | Empty | Empty | Retry | No commit by the first attempt through the final read |

**T2 commits just before the timeout. T3 commits just after it.** Both commits fall between
the same two reads. Every exported observation matches. A reviewer would need evidence ordering
the commit relative to the timeout, such as a common event sequence covering both.

In T5 the writer rolls back and the retry commits. The recorded history identifies the retry.
It leaves the reason for the first attempt’s absence open. Removing the attempt ID would leave
the same final revision number, page and digest as T4.

The [eight tests](test_timeout_review.py) assume complete snapshots of one append-only history,
one revision per successful attempt and a retry that can only follow the timeout. A missing
observation leaves a gap. An empty snapshot records zero commits through that read.
The reviewer flags conflicting histories, including a changed page or digest.

The transactions use real SQLite commits. The caller timeout is a marker in a fixed sequence.
There is no network request, measured latency or production publication. These are AI-assisted
VSO checks. Independent reproduction remains unconfirmed.

## Did the retry produce a second write?

The first attempt times out at the caller. A receipt for the retry arrives first.
The stored text always says **5 exports per week**. Can the reviewer close the first attempt?

Keep the edit ID (`edit-7`) stable and give each attempt its own ID. Link a late receipt to the
attempt it names. In this [separate experiment](retry_review.py), each row in the SQLite history
represents one committed write. A receipt can arrive twice. The history covers the entire trial
through the final read when available.

| Trial | Receipt arrivals | History in commit order | Finding |
| --- | --- | --- | --- |
| R1 | try-2, try-2 | try-2 | One write through the final read. The retry receipt arrived twice. |
| R2 | try-2, try-1 | try-1, try-2 | Two writes. The first attempt committed first and its receipt arrived last. |
| R3 | try-2, try-1 | try-2, try-1 | Two writes. The first attempt committed last. |
| R4 | try-2, try-2 | Missing | The retry reports success. The exact count and last writer remain open. |

R2 and R3 have identical receipt streams. Under the exercise rules the receipts establish two writes.
Only the revision history distinguishes their commit order.
For R4, either one or two writes could produce the observations. The tests construct both histories,
withhold the export and compare the remaining records. An empty export would contradict the receipt.

```sh
python3 experiments/publication-review/retry_review.py --evidence
python3 experiments/publication-review/retry_review.py
python3 -W error -m unittest discover -s experiments/publication-review -v
```

Each run uses a fresh in-memory SQLite database. Each insert commits separately.
The local script controls write order, simulated receipt delivery and the missing export.
It assumes a single edit, a fixed page and payload, and at most one commit per attempt.
Network timing and production retry safety are outside the scope of these AI-assisted VSO checks.
External reproduction remains unconfirmed.

## Did the write miss its deadline?

Try the [five records](for-review/README.md#recovery) before reading the findings.
The caller lost the first acknowledgment and requested a read-only lookup of `edit-7`.
Every confirmation arrived at tick 52. **W1 and W2 have identical confirmations.** Only the
destination history tells us which write met the deadline.

Here one approval allows at most one commit **per edit**, including any retries. The commit must
fall in the interval `[40, 50)` on one simulated clock. To link a confirmation to the first attempt,
match the commit ID, edit ID, attempt (`try-1`), page and SHA-256 digest of the exact UTF-8 text.
Count all commits in the complete history through receipt, including those for a different attempt.

| Case | Link to first attempt | Writes | What the history establishes |
| --- | --- | ---: | --- |
| W1 | Matched | 1 | Commit 1 at 48 met the deadline. The confirmation arrived after the window closed. |
| W2 | Matched | 1 | Commit 1 at 51 missed the deadline. |
| W3 | Matched | 2 | Both commits at 48 and 49 were in time. The second exceeded the single-use approval. |
| W4 | Unknown | Unknown | The history is missing. W1, W2 and W3 all fit the remaining records. |
| W5 | Conflict | 1 | The history lists commit 1 at 48. The confirmation names commit 2. |

`outside_window` lists commit IDs. An empty list means every observed write fell inside the window.
`null` means the check lacks usable history. A separate rule requiring confirmation by a deadline
would need its own check against receipt time.

```sh
python3 experiments/publication-review/recovery_review.py --evidence
python3 experiments/publication-review/recovery_review.py
python3 -W error -m unittest discover -s experiments/publication-review -v
```

In W1 the [script](recovery_review.py) commits once to a fresh SQLite database and reopens it
with `mode=ro` to recover the original ID. The lookup and history share one source. The database
enforces uniqueness per request and checks the supplied tick. W2–W5 vary the exported records
in memory to test the reviewer's conclusions. Only W1 describes the database run.
VSO simulated the clock and loss of the acknowledgment with AI assistance. The exercise tests
neither a live network nor compliance. Independent external reproduction remains unconfirmed.

## Did each event meet its deadline?

Start with the [seven comparisons](for-review/README.md#deadlines).
They reuse W1–W5 unchanged. The original rule covers the write at ticks 40 through 49.
For this exercise only, a confirmation must arrive before 52 and a separate downstream
finalization (settlement) must occur before 53. All three times use the same simulated clock.
The system can finalize the revision while the confirmation is still in transit.

| Comparison | Writes through receipt | Original commit | Confirmation | Settlement |
| --- | ---: | --- | --- | --- |
| S1 | 1 | Met | Late | Met |
| S2 | 1 | Met | Late | Late |
| S3 | 1 | Met | Late | Unknown |
| S4 | 1 | Outside | Late | Met |
| S5 | 2 | Met | Late | Unlinked |
| S6 | Unknown | Unknown | Unknown | Unknown |
| S7 | 1 | Met | Unlinked | Met |

S1–S3 have the same write at 48 and the same reply at 52. Only the settlement record changes.
S4 shows that finalizing by the deadline can coexist with a late write. In S5 the second write
exceeds the single-use limit and the settlement record belongs to that retry.

Each timing column concerns `try-1`. In S6 we can read 52 on the reply, but the missing history
prevents us from tying either statement to an actual write. In S7 the reply names a different
commit. We can still link the settlement directly to the history. A time before the linked
write is a conflict. The [script](deadline_review.py) reports no combined pass or fail.

```sh
python3 experiments/publication-review/deadline_review.py --evidence
python3 experiments/publication-review/deadline_review.py
python3 -W error -m unittest discover -s experiments/publication-review -v
```

These are VSO's AI-assisted synthetic comparisons. We generated the extra statements locally.
No downstream service ran and no funds moved. Independent external verification remains unconfirmed.

## Recording a review

Preserve the first written finding for each case. A finding first recorded after seeing
a published conclusion is a non-blind review. If the sequence is unclear, record it as unknown.
Track timing separately from method. Reading records, recomputing a digest, rerunning the supplied
program and gathering independent observations support different claims. Record any assistance
separately. Keep replies private under the [worksheet instructions](for-review/README.md#reply).

## 日本語

架空のプランの説明を「週3回」から「週5回」に変更します。承認済みの文面は「週3回」です。
判定側も公開処理側も「保留」と記録しました。時刻41に観測者が見た文面はどちらでしょうか。

リポジトリのルートで[上記の3コマンド](#run-offline)を実行します。Python 3.10以降の標準ライブラリで動きます。
最初のコマンドで、解答を含まない合成記録をJSON形式で取り出せます。2番目で判定を比較し、3番目でテストを実行します。
表には、当時のルールによる再判定、判定記録、公開処理側の報告、判断の1時間後の画面観測を並べています。
別の閲覧者が見た内容を確かめるには、その人の閲覧時刻や表示条件に対応した記録が必要です。

- **A・B・D** は同じ保留記録です。Aでは「週3回」、Bでは「週5回」が表示され、Dでは観測記録がありません。
  Dの表示内容を「不明」とし、足りない記録を具体的に挙げれば満点です。結論と根拠に各1点を付けます。
- **C・E・F** はいずれも「週5回」が表示されました。Cでは再承認済みです。Eの受領記録は別の試行に属します。
  Fでは保留の判定に対し、公開処理側は「掲載済み」と報告しています。画面だけでは変更元を特定できません。
- **G・H・I** は判断当時の条件を検討します。GとHの掲載停止対象リストは作成から30時間が経過し、該当は0件です。
  当時の上限は24時間でした。Hが使った48時間の上限は後日有効になります。Iでは照合記録が欠けており、
  照合を実施したかどうかも分かりません。

Cの決定・受領記録・画面を固定し、照合記録だけをGの古いものに置き換えると、再判定は許可から保留に変わります。
どちらからも照合記録を除くとIと一致します。発行時刻だけが欠けても鮮度は不明です。
判断時に鮮度を確認できなければ保留すべき条件でも、後日受け取った資料の欠落だけでは当時の状況を確定できません。

VSOが作成した署名なしの合成例です。実サイトへの公開や適合性評価は行っていません。
外部による独立再現は未確認です。CA01の検証件数には含めていません。

### 書き込みはタイムアウト前に確定したか

[追加の実験](#did-the-write-commit-before-the-timeout)では、一時的なSQLiteデータベースで実際に書き込み、
タイムアウトを模した時点の前後と最後に、それぞれ別の接続から確定済みの履歴を読みます。
5通りとも最後に保存された文面は「週5回」です。画面に何が表示されたかは別途確認が必要です。

- **T1・T4** では、最初の書き込みがタイムアウトの前と後のどちらで確定したかが分かります。
- **T2・T3** では、確定の順序が逆でも観測記録がすべて一致します。判定はどちらも「不明」です。
- **T5** では、最終確認までに確定したのは再試行だけです。最初の試行が記録にない理由までは分かりません。

この判定は、毎回の読み取りで確定済みの全履歴が得られ、過去の記録が変わらないという前提に依存します。
読み取り自体が欠けた場合は、その時点の履歴が空だったとは判断できません。

### 再試行で書き込みが二重になったか

[追加の4例](#did-the-retry-produce-a-second-write)では、同じ変更依頼 `edit-7` の初回と再試行に
別々のIDを付けます。遅れて届いた受領記録は、その記録が指す試行に結び付けます。
どの例も最終文面は「週5回」で、最初に届くのは再試行の受領記録です。

- **R1** では再試行の受領記録が2回届きます。最終確認までの書き込みは1回です。
- **R2・R3** は受領順が同じで、異なる試行の受領記録から各2回の書き込みを確認できます。
  履歴を照合すると、最後に確定したのはR2では再試行、R3では初回です。
- **R4** は履歴が欠落しています。1回と2回のどちらでも同じ観測が得られ、最後の書き込みも特定できません。
  完全な履歴が空なら、確定を報告する受領記録と矛盾します。

SQLiteのメモリ内データベースで各書き込みを個別に確定します。受領記録の配送と履歴の欠落は模擬しています。
実際の通信時間や本番での再試行の安全性は評価していません。
VSOがAIを活用して行った試験で、外部による独立再現は未確認です。

### 書き込みは期限に間に合ったか

[設問と記録](for-review/README.md#recovery)では、変更依頼ごとに再試行を含めて最大1回、
時刻40以上50未満の確定を許可します。照会結果の受信時刻はすべて52です。
確定ID、依頼ID、試行ID、ページ、文面のSHA-256を照合し、書き込みの回数と時刻は受信までの全履歴から確認します。

- **W1・W2** は照会結果が同一です。履歴上の確定時刻はW1が48で期限内、W2が51で期限後です。
- **W3** では照会結果が初回の書き込みと一致します。時刻48と49に計2回確定しており、承認の上限を超えます。
- **W4** は履歴がなく、W1からW3のどの場合とも区別できません。回数と期限内の確定は不明です。
- **W5** の履歴には時刻48の確定ID 1だけがあり、照会結果の確定ID 2とは一致しません。

[試験](#did-the-write-miss-its-deadline)のうち、W1はSQLiteに1件書き込み、読み取り専用で照会した結果です。
履歴と照会結果は同一のデータベースに由来します。W2からW5は出力後の記録を変えた合成例です。
時刻と応答の欠落は模擬しています。VSOがAIを活用して行った試験で、外部による独立再現は未確認です。

### どの期限を確認できるか

[追加の7例](for-review/README.md#deadlines)ではW1からW5の記録をそのまま使います。
書き込みの確定は40以上50未満とし、この設問だけ照会回答の受信は52未満、後続処理の完了は53未満とします。
いずれも同じ模擬時計で、初回の書き込みについて個別に評価します。

- **S1・S2・S3** は確定が48、受信が52で同一です。後続処理は順に期限内、期限後、不明です。
- **S4** では確定が遅れても後続処理は期限内です。**S5** では書き込みが2回あり、完了記録は再試行分です。
- **S6** では回答の受信時刻は読めますが、履歴がなく初回の確定と結び付けられません。
  **S7** では回答の確定IDが違っても、履歴と後続処理の完了記録は直接照合できます。

[結果と実行手順](#did-each-event-meet-its-deadline)を参照してください。
VSOがAIを活用して作成した合成記録です。外部サービスの実行や資金移動はなく、外部による独立検証は未確認です。

### レビューの記録

ケースごとに最初の判断を残します。公表済みの答えを見た後に初めて判断を記録した場合は非盲検、
前後関係を確認できない場合は不明とします。閲覧順と作業内容は別々に記録します。
資料の確認、ハッシュの再計算、提供コードの再実行、独自の観測を区別し、補助を受けた範囲も明記します。
回答は[記入欄の案内](for-review/README.md#reply)に従い非公開で扱います。
