# The service accepted the edit. Was approval still valid when it wrote?

**29 December 2026** · [日本語](#日本語) · [Blank worksheet][sheet] · [Results](#results) · [Replay](#replay)

An editor approves a change to a notice. The service accepts the retry at tick 20, the gate
allows it at 22 and the write commits at 24. Move the withdrawal from **25** to **24**.
The first two decisions stay the same. The answer about the write changes.

In the [destination exercise][previous], the grant runs to a fixed expiry. Here the deadline
stays at 30 and the editor can withdraw permission early. VeritasChain Standards Organization (VSO)
created these 12 unsigned synthetic cases with AI assistance for research on the Verifiable AI
Provenance Framework (VAP). The results are VSO's own offline analysis. Independent reproduction
is unconfirmed. The exercise changes no VAP requirements and tests no deployed system.

## What could a reviewer know at each cutoff?

Compare V04, V05 and V06. At the first review, all three show the same facts. The grant was active
at 22 and the service recorded a write at 24. The reviewer cannot yet place the end of the grant.
At the second review, one additional record arrives in each case.

| Case | Evidence received at 28 | What it establishes about tick 24 |
| --- | --- | --- |
| V04 | Withdrawal effective at 23 | The write was outside the grant. |
| V05 | Inactive at 26 | A withdrawal at either 23 or 25 fits. The write remains unresolved with respect to permission. |
| V06 | Active at 24 | The grant covered the write. |

Keep the first assessment alongside the second. A dated status observation and an effective
withdrawal time answer different questions. Neither says when the gate learned of a change.
V12 adds an incompatible withdrawal record. Flag the registry conflict and retain the separate
finding that the retry committed. Choosing the latest arrival would hide the discrepancy.

## How far does a refusal reach?

V07 through V10 share a refusal at 22. The job ID links both attempts. The attempt ID tells
which write a service row describes. An empty, complete history rules out a retry commit in V07.
A partial export leaves it open in V08. In V09 the first attempt wrote before withdrawal. In V10
the retry itself wrote despite the recorded refusal. A reviewer can identify that discrepancy
without knowing its cause. V11 keeps the same write and changes the gate record to allow.
The write is still outside the grant.

### What to ask the service for

For a real review, request the operation and attempt IDs, the effective destination, the version of
the grant actually checked, the decision and its time, and the service's commit ID and time if present.
A retry returning an old receipt should identify the attempt that produced it. Document which routes
and times a claim of absence covers. An intact receipt can establish what its issuer asserted.
Check who controls the source of any corroborating observation before calling it independent.

Three related review questions use the same distinction between the claim and its evidence.

- **Recovery.** A traffic report could show that only restored replicas served requests during a defined
  interval. An isolated replica still needs its own build observation before signing off a full rollback.
- **Corrections.** Preserve a disputed mapping and its effective dates. Check which downstream copies
  used that version. A corrected source alone leaves the copies unresolved.
- **Repeatability.** Before comparing two methods, record the input version, evidence cutoff and what
  would contradict each finding. Score the conclusion and the cited evidence separately. Matching
  answers on known examples leave implementation equivalence open.

## Results

Each arrow runs from the review at **25** to the review at **28**. A single value holds at both cutoffs.
The gate record and commit export are available at 25 and stay fixed. “Outside” asks whether **R made
a write while the grant was inactive**. A confirmed absence of an R write therefore gives `no`.
The [worksheet][sheet] gives the timeline and all inputs.

| ID | Gate / 記録 | Grant at 22 / 承認 | Grant at 24 / 承認 | R committed / 確定 | Outside / 許可外 |
| --- | --- | --- | --- | --- | --- |
| V01 | allow | active | active | yes | no |
| V02 | allow | active | inactive | yes | yes |
| V03 | allow | active | inactive | yes | yes |
| V04 | allow | active | unknown → inactive | yes | unknown → yes |
| V05 | allow | active | unknown | yes | unknown |
| V06 | allow | active | unknown → active | yes | unknown → no |
| V07 | refuse | inactive | inactive | no | no |
| V08 | refuse | inactive | inactive | unknown | unknown |
| V09 | refuse | inactive | inactive | no | no |
| V10 | refuse | inactive | inactive | yes | yes |
| V11 | allow | inactive | inactive | yes | yes |
| V12 | allow | active → conflict | active → conflict | yes | no → conflict |

The checker considers every possible grant end from 21 through 30, keeping only the values
consistent with all registry evidence available by each cutoff. If none survives, both registry
columns report `conflict`. It evaluates the service export separately. It assumes accurate exports,
one clock and records correctly linked to the job. It cannot prove who saw the page, which status
the gate consulted or whether an operator could bypass the gate.

## 日本語

### 再試行の受理後に承認が撤回されたら

サービスは時刻20に再試行を受理し、ゲートは22に許可を記録し、24に書き込みが確定しました。
撤回の発効時刻を25から24へ動かすと、受理とゲートの記録は同じでも、書き込みが許可内だったかの判断が変わります。

[前の課題][previous]では期限まで承認条件が変わりません。今回は期限を30に固定し、途中で撤回できる設定にしました。
VSOがVAPの研究用にAIの支援を受けて作成した、署名のない新しい合成12例です。
結果はVSOによるオフライン検証で、外部の独立再現は未確認です。VAPの仕様変更はなく、実システムの動作は検証していません。

### 後から届いた資料で何が変わるか

V04・V05・V06は、最初の検証時点では時刻22の承認が有効で、24に書き込んだことまで分かります。
時刻28に届く資料が次のように異なります。

- **V04**　時刻23に撤回が発効。24の書き込みは許可外です。
- **V05**　時刻26に無効と観測。23の撤回でも25の撤回でも説明でき、24の承認状態は不明です。
- **V06**　時刻24に有効だったことを示す観測が届き、書き込みは許可内と判断できます。

初回判断を残して再評価を追記します。撤回の発効時刻、状態の観測時刻、検証者が資料を入手した時刻を区別します。
ゲートがいつ変更を知ったかは別の記録が必要です。V12では資料が矛盾し、整合する承認履歴が一つも残りません。
後着の資料を優先せず、矛盾と、サービスの履歴から分かる再試行の確定を両方残します。

### 拒否の記録からどこまで判断できるか

V07からV10ではゲートが拒否を記録しました。V07は全経路の履歴が空で、再試行の確定はありません。
V08の履歴は一部だけで、確定の有無は不明です。V09で確定したのは撤回前の初回だけです。
V10は拒否された再試行自体が確定しており、原因は分からなくても判断と実行の食い違いは指摘できます。
V11ではゲートが許可していても、同じ書き込みは許可外です。

実務では同じ操作を束ねるIDと試行ごとのID、実際の宛先、参照した承認の版、判断とその時刻、
確定時のIDと時刻を照合します。過去の受領証を返す場合は、元の試行を特定します。
処理がなかったと判断するには、対象経路と観測期間を確かめます。受領証の発行元の主張と照合する記録は、
誰が管理しているかを確認してから独立性を評価します。

- **復旧**　対象期間中の配信が復旧済みのサーバーだけだったと分かっても、切り離した1台の復元にはその機器の版の確認が必要です。
- **訂正**　修正前の対応表と適用期間を保存し、どの転記先がその版を使ったかを調べます。原本の訂正だけでは転記先の修正は分かりません。
- **再現性**　入力の版、証拠の締切、判定を覆す条件を先に記録します。結論と根拠を別々に採点します。既知の例で結論が合っても実装の同等性は未確認です。

[結果表](#results)の矢印は検証時刻25から28への変化です。単一の値は両時点で共通です。
撤回または失効の候補を21から30まで列挙し、各時点で手元にある台帳資料をすべて満たすものだけ残します。
候補がなくなれば承認の両列を矛盾とします。許可外の列は、承認が無効な間に再試行が確定したかを示します。
再試行の確定がなければ `no` です。実際に誰が閲覧したかや、ゲートを迂回できたかは判断できません。

## Replay

From the repository root with Python 3.10+ and the standard library.
リポジトリ直下で実行します。Python 3.10以上の標準ライブラリのみを使います。

```sh
python3 experiments/publication-review/withdrawal_review.py --evidence
python3 experiments/publication-review/withdrawal_review.py --case V04 --case V05
python3 experiments/publication-review/withdrawal_review.py
python3 -m unittest discover -s experiments/publication-review -v
```

[Inputs / 入力][inputs] · [Checker / 判定器][checker] · [Tests / テスト][tests]

[sheet]: ../experiments/publication-review/for-review/withdrawals.md
[previous]: 2026-12-29-vap-publication-review.md
[inputs]: ../experiments/publication-review/for-review/withdrawals.json
[checker]: ../experiments/publication-review/withdrawal_review.py
[tests]: ../experiments/publication-review/test_withdrawal_review.py
