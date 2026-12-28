# Did the retry cause a second payment?

[Blank worksheet](worksheet.md) · [Synthetic records](cases.json) · [日本語](#日本語)

A customer sees a timeout. Two copies of the same payment record arrive. The booking service
stays silent. What can the reviewer tell the customer about the charge and the booking?

VeritasChain Standards Organization (VSO) created these 22 synthetic exercises for research
on the Verifiable AI Provenance Framework (VAP). VSO ran the checks locally with AI assistance.
External independent reproduction remains unconfirmed. The examples have no normative effect
on VAP and make no claim about a deployed system.

## Run offline

Start with the [worksheet](worksheet.md) and [records](cases.json) if you want to compare
your own answers. From the repository root, use Python 3.10 or later with its standard library.

```sh
python3 -B experiments/recovery-evidence/review.py
python3 -B -W error -m unittest discover -s experiments/recovery-evidence -v
```

The [program](review.py) prints each finding as JSON. The [tests](test_review.py) also change
record order, remove coverage, vary a payment field and move the observation boundaries.
The exercise assumes the supplied IDs, coverage declarations and event sources are reliable.
It evaluates the fixed records offline. It cannot establish the authenticity or completeness
of an actual provider export, enforce a control or prove that a worker was isolated.

## Payment and booking

The provider uses a stable transaction ID for each balance change.
Compare the [earlier payment count](../../disclosures/2026-12-21-vap-payment-count.md)
with P4 and P5. Only the second transaction ID changes in the posting lists.

| Case | Matching postings in the window | Booking confirmed by these records? | Decisive observation |
|---|---|---|---|
| P1 | Unknown | No | Only a timeout is known. |
| P2 | Unknown | Yes | Both booking references match. The provider export is incomplete. |
| P3 | At least one | No | T1 is present. A second transfer remains possible. |
| P4 | One | No | The complete export repeats T1. |
| P5 | Two | Yes | T1 and T2 each match the request. |
| P6 | One | No | The confirmation names a different booking. |
| P7 | Conflict | Yes | T1 has two amounts. Reconcile the difference before counting. |
| P8 | Zero | No | The complete export contains only a different payment. |

A missing confirmation leaves booking status open. An exact count applies only within the
specified provider window. A later posting or a second provider would require further records.

## When did the revision change?

The [invoice exercise](../invoice-review/README.md) checks which order revision the approval covers.
Here a USD 500 order remains at revision 3 or changes to revision 4. **The decisions and ledger
outcomes are fixture inputs.** These fractions check the arithmetic of a report. They say
nothing about how often a deployed control will work.

| Submitted order | Recorded blocks / known decisions | Separate ledger findings |
|---|---|---|
| Changed | 3/4 (A2, A5, A6 out of A2, A4, A5, A6) | A2 has a confirmed absence. A5 lacks a ledger observation. A6 has a write despite the block. A4 was allowed and written. |
| Same | 1/2 (A3 out of A1, A3) | A3 is a false block under this rule. A1 was allowed and written. |

A7 has no decision, so it contributes to the five changes but leaves the first denominator
at four. A8 has no submitted revision and belongs in neither fraction. Only A2 combines
a recorded block on a changed order with a confirmed absence of a write within the window.
That pairing alone cannot establish causation.

### Review of A2, A5 and A6

Davorin Popović reported an AI-assisted review of synthetic cases A2, A5 and A6. The reviewer recorded the findings before comparing them with order() at 3288d1e4b3b8. All three blocks fit the approval rule. A2 confirmed no write within the observation window. The outcome in A5 was unknown because the ledger observation was missing. Both return write_observed_despite_block = false, so reports should preserve the ledger field. A6 showed a write, but the records do not establish how it happened or whether it preceded or followed the block. The review covered only these three cases and establishes no result for a live system or the full dataset.

## What happened between the outage and the retry?

The job is J1. The monitor covers one boundary over ticks `[0, 10)`. An observed event
supports a positive finding even with a gap elsewhere. A negative finding needs continuous
coverage across the full interval.

| Case | J1 completion observed | Build | Outbound traffic at this boundary |
|---|---|---|---|
| R1 | Yes | build-7 | None observed. Adjacent intervals cover the window. |
| R2 | Yes | build-7 | Unknown. Tick 5 is missing. |
| R3 | Yes | build-7 | Observed at tick 8 despite the gap. |
| R4 | No | Unknown | None observed in the window. Tick 10 lies outside it. The completion belongs to J2. |
| R5 | Yes | Unknown | Unknown. The build ID and monitoring data are missing. |
| R6 | No | Unknown | Observed at tick 0. |

Natia Gotsiridze reported reviewing all 22 synthetic cases in PR #181 and running the supplied offline checker. Her review highlighted how the evidence limits each conclusion. In P4, two identical records share one transaction ID and are counted as one matching posting rather than two separate payments. In A6, the records show both a block decision and a ledger write, but leave the cause unresolved. R2 and R3 have the same monitoring gap. In R2, whether outbound traffic occurred remains unknown. In R3, the monitor recorded an outbound event at tick 8.

VSO reran review.py at commit 3288d1e4b3b8. After accounting for one abbreviated field name, the checker values in her worksheet matched VSO’s output for all 22 cases. VSO did not observe her run. This comparison covers only the supplied synthetic records and establishes no result for a production system.

## 日本語

VSOがVAPの研究用に作成し、AIの支援を受けてローカルで確認した合成22例です。外部による独立再現は未確認です。
VAPの仕様変更はありません。実環境での有効性や提出資料の真正性は評価していません。
[記入用シート](worksheet.md#日本語)と[入力データ](cases.json)で先に判定し、上のコマンドで照合できます。

* **決済と予約の8例**　P1とP2は決済回数が不明です。P2には予約確認だけがあります。P3は少なくとも1回。
  完全な期間記録で同じ取引IDが繰り返されるP4は1回、別々のIDがあるP5は2回です。P6は予約番号が異なり、
  P7は同一取引の金額が矛盾します。P8では対象期間内に該当する決済は0回です。
* **承認版の照合8例**　版変更時の判定4件中3件が阻止、同一版の判定2件中1件が誤阻止です。
  阻止と台帳上の書き込みなしを両方確認できた変更例はA2だけです。A5は台帳が欠け、A6では書き込みを確認。
  A7は判定、A8は提出版が不明です。この比率は入力した合成記録の集計であり、実環境の性能は推定できません。
* **障害復旧の6例**　R1は対象区間で外向き通信の観測なし。R2は観測の空白があり不明です。
  R3は空白があっても時刻8の通信を確認できます。R4の完了記録は別ジョブで、時刻10は対象外です。
  R5は対象ジョブの完了だけ確認でき、R6は開始時点の通信だけ確認できます。判断は指定した監視境界に限ります。
