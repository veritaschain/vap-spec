# The system recorded a block. Did anything get through?

**26 December 2026** · [日本語](#日本語) · [Blank review sheet][sheet] · [Run the checks](#replay)

In a simulation, a team reports three blocks on revised orders. An auditor asks how many
reached the ledger. **One write is visible, one is ruled out within the observation window, and one
remains unknown.** The decision reads `block` in each trial.

VeritasChain Standards Organization (VSO) reviewed public synthetic examples from the
Verifiable AI Provenance Framework (VAP) research repository. This note brings together questions
about approval, execution, recovery and publication. VAP supports retrospective review. Applications
and their authorization controls decide whether an operation may proceed.

## What should the audit report say?

In [the order exercise][orders], the supplier and USD 500 amount stay fixed. The approval covers
revision 3 of PO9. Each of these separate trials submits revision 4.

| Trial | Decision | Ledger | What the evidence supports |
| --- | --- | --- | --- |
| A2 | Block | `absent` | The ledger check found no write during the covered window. |
| A5 | Block | `unknown` | The ledger observation is missing. Leave the outcome open. |
| A6 | Block | `written` | A write exists. Establish its timing and route before attributing a cause. |

The flag `write_observed_despite_block` is false in **both A2 and A5**. Dropping the ledger column
would turn a missing observation into an apparent success. Even A2 leaves open why the write was absent.

For the full [order records][records], five submissions changed the revision. Four have a known
decision and three of those record a block. A7 lacks a decision. One of two unchanged submissions
was also blocked (A3). A8 lacks a submitted revision. **3/4 and 1/2 describe recorded decisions**
in constructed examples. They cannot estimate how often a deployed control prevents a write.

The same issue appears in [page captures A, B and D][pages]. The gate records a hold and the
publisher confirms it in all three. At hour 41 the observer sees the prior limit of 3 in A and
the requested limit of 5 in B. D has no capture. The capture in B carries no attempt ID, so it
cannot tell us who wrote the page or what a particular reader saw.

## Which approval did the system use?

- **Release.** In [LTEP-CA01][ca01], all eight signatures verify under the supplied test keys and
  all nine digest references match. The approval states 09:58 UTC. The deployment observation says
  10:00. The archive establishes that the signed approval existed by 10:03:01 on the simulated date.
  Signing at 09:59 or 10:01 fits that upper bound. Three questions remain.
  When did signing occur, who used the key, and did the gate require that approval?
- **Control test.** With the approval present, both [simulated deployment paths][gate] start once.
  With it withheld, both record a refusal. One starts anyway. These extra observations belong to
  the simulation. The original CA01 file contains no such decision trace.
- **Invoice.** In [invoice V2][invoice], posting uses revision 4 while approval covers revision 3.
  In invoice A5 the payment falls within scope, but the tool checked a different signed approval.
  Link the exact signed object the tool evaluated to the attempt, its decision and the posting.
- **Payment.** In the [local authorization test][auth], changing the beneficiary while retaining the
  original approvals leads to rejection, zero payment requests to the mock provider and zero balance
  changes. The application gate enforces that condition on the tested route. Other routes and live
  revocation after the decision remain outside this result.

## Did the retry cause another payment?

In the [preserved collector run][archive], the provider changes the balance,
then its response is lost.
Follow one request digest through `provider_response_lost`. The test operator can see cumulative
provider counters that the application cannot use as a receipt.

| Observation | App state | Payment POSTs | Provider lookups | Balance changes | Collector acknowledgement of receipt |
| --- | --- | ---: | ---: | ---: | --- |
| Response lost | `UNKNOWN` | 1 | 0 | 1 | Unknown |
| Read-only reconciliation | `SETTLED` | 1 | 1 | 1 | Unknown |
| Original receipt collected | `SETTLED` | 1 | 1 | 1 | Acknowledged |

The lookup confirms the payment to the app. The last step confirms receipt by the collector.
The balance changes once. In a separate scenario, `collector_stopped`, the app also reports
`UNKNOWN` at the first step, while the provider records zero changes. A missing response alone
cannot justify resending the payment.

For an auditor with only a [provider export][payments], P3 supports at least one posting because
coverage is incomplete. P4 contains two copies of T1 in a complete window, so it supports one.
P5 has T1 and T2, so it supports two. P7 gives T1 two amounts. Resolve that conflict before
counting. Check booking separately. P2 confirms the booking while leaving the payment count open.
The [workload retry trials][starts] apply the same reasoning to unique start IDs.

## What changed between review and release?

The [source resolution][resolution] narrows a limit from all members to new members. The cached
AI summary still says “The limit is 10 units.” In the [revision exercise][edits], the editor
makes the release decision at hour 10.

| Revision trial | Record available | Finding under the exercise rule |
| --- | --- | --- |
| R2 | Review covers A. The current source is B. | Hold. |
| R3 | The editor reviewed the same saved entry against B at hour 9. B is current at hour 10. | Eligible. |
| R9 | The last source observation is at hour 9. | Unknown at hour 10. |
| R11 | The review of B occurs at hour 11. | Hold at hour 10. |

An eligible sentence may still omit the people affected. Check the wording and obtain a separate
delivery record to establish what reached the recipient. Retain the earlier approval against A.

In [the scripted reports][holds], H1, H2 and H3 all hold the one changed item out of 50. H1 delays
49 unchanged items too. H2 identifies the revision difference only on follow-up. H3 cites both
versions at first review. In Q4 there are still 50 rows, but 01 appears twice, 02 is missing and
the finding on 37 contradicts its sources. Preserve the recorded hold on 37 and flag the reason
as unresolved. These examples measure no person's performance.

## Why the experiment name belongs in every finding

Three different records use the ID **R2**. Keep the repository commit, path and case ID together.

| Exercise | What R2 establishes | What would resolve the next question? |
| --- | --- | --- |
| [Invoice receipt][receipt] | Inclusion matches. Consistency fails. | Trace both checkpoints for that log and size. |
| [Network recovery][traffic] | J1 finished. Coverage lacks `[5, 6)`. | Check that interval at the same boundary. |
| [Summary revision][edits] | Approval covers the old source. | Find a timely review of B for that entry. |

In the receipt exercise, R1 lacks a prior checkpoint, R2 has a different one and R3 has a matching
one. Keep **not assessed**, **mismatch** and **match** distinct. This is a [VSO reporting proposal][proposal].
In network recovery R3, an event at tick 8 establishes traffic even though the gap remains.
The same gap prevents a negative finding in recovery R2.

## Scope of the published reviews

The [CA01 review record][external] distinguishes a verifier run, checks VSO reconstructed and
comparisons of reported digests. The [published order review][review] covers A2, A5 and A6 only.
VSO drew the remaining findings from its public examples and local checks. External independent
reproduction of this combined review and of the full 22-case recovery set remains unconfirmed.

A [routing or receipt notice][notices] documents correspondence. It gives no technical assessment,
formal acceptance or endorsement. This note leaves VAP v1.2.0 Draft 3, releases and published counts
unchanged. All experiments use synthetic data. VSO prepared this review with AI assistance.

---

## 日本語

### 「ブロックした」と記録された発注は、台帳に残っていたか

**2026年12月26日** · [検証用の記入シート][sheet] · [再現手順](#replay)

模擬試験で「承認後に変更された発注を3件止めた」と報告を受けた。実際に台帳に記帳されたのは何件か。
**1件は記帳を確認し、1件は観測期間内に記帳がなく、残る1件は不明だった。**
システムの判定欄には、3件とも同じ「ブロック」と記録されている。

VeritasChain Standards Organization（VSO）は、Verifiable AI Provenance Framework（VAP）の
公開済み合成例を使い、承認から実行、障害復旧、公開までの検証で繰り返し問題になる点を整理した。
VAPは記録に基づく事後検証を支える。実行の可否はアプリケーションや認可機構が決める。

### 監査報告にどこまで書けるか

[発注の演習][orders]では、発注書PO9の第3版を承認した。次の3例では、取引先と金額の500米ドルを変えずに
第4版を提出した。各例は別々の試行である。

| 例 | 判定 | 台帳 | 報告できること |
| --- | --- | --- | --- |
| A2 | ブロック | `absent` | 観測期間内に記帳がなかったことを台帳で確認した。 |
| A5 | ブロック | `unknown` | 台帳の観測記録が欠けている。記帳を防げたかは判断を保留する。 |
| A6 | ブロック | `written` | 記帳がある。原因を調べるには記帳の経路と判定との前後関係が必要になる。 |

A2とA5の `write_observed_despite_block` はどちらも偽になる。台帳欄を省くと、観測の欠落まで
阻止成功と読めてしまう。A2でも、記帳がなかった理由までは分からない。

[発注記録全体][records]で版が変わった5件のうち、判定が分かるのは4件で、そのうち3件がブロックされた。
A7には判定がない。版が変わらなかった2件でも1件（A3）がブロックされた。A8は提出版が不明である。
**3/4と1/2は合成例の判定の内訳**であり、実運用でどれだけ記帳を防げるかは推定できない。

[公開ページの演習A・B・D][pages]でも、判定と公開側の応答は全例で「保留」だった。
時刻41に観測した利用枠は、Aでは従来の週3回、Bでは変更案の週5回だった。Dは観測記録がない。
Bの画面記録には試行IDがない。どの処理が書き込んだか、特定の読者が何を見たかは分からない。

### どの承認を実行時に使ったか

- **モデルの配備**　[LTEP-CA01][ca01]では、テスト鍵で署名8件を検証でき、ハッシュ参照9件が一致した。
  架空の時系列では、承認書の記載は9時58分、配備の観測は10時だった（いずれもUTC）。
  保管記録が示すのは、遅くとも10時3分1秒には署名済みの承認書が存在したことだ。
  9時59分の署名でも10時1分の署名でも、この観測と矛盾しない。署名時刻、鍵を使った人物、
  配備時にその承認を使ったかは未確定である。
- **承認を外した対照試験**　[模擬した2つの配備経路][gate]は、承認があるとどちらも1回起動した。
  承認を渡さないと両方に拒否の記録が残り、片方ではそれでも起動した。
  この試験で追加した判定記録はCA01の原本には含まれない。
- **請求書**　[請求書のV2][invoice]は承認が第3版、記帳が第4版だった。
  同じ演習のA5では支払いは承認範囲内だったが、ツールが照合したのは別の承認書だった。
  ツールが実際に読んだ署名付き承認書を、試行・判定・記帳の各記録に結び付ける必要がある。
- **送金**　[ローカルの認可試験][auth]で元の承認を残して送金先を変えると、
  アプリケーションの認可機構が要求を拒否し、模擬決済先への送金要求も残高変更も0件だった。
  試験した経路に限る結果であり、別の経路や判定後の失効を即時に反映できるかは未確認である。

### 再試行で送金が増えたか

[保存済みの収集実験][archive]の `provider_response_lost` では、模擬決済先が残高を変更した後に応答が消えた。
同じ要求のハッシュ値を追うと、次の3段階に分かれる。決済先の累計値は実験担当者が観測した。
アプリが結果を確定するには、要求に対応する受領証が必要だった。

| 観測時点 | アプリの状態 | 送金要求 | 結果照会 | 残高変更 | 収集側の受領確認 |
| --- | --- | ---: | ---: | ---: | --- |
| 応答が消えた直後 | `UNKNOWN` | 1 | 0 | 1 | 不明 |
| 読み取り専用の照会後 | `SETTLED` | 1 | 1 | 1 | 不明 |
| 元の受領証の収集後 | `SETTLED` | 1 | 1 | 1 | 受領確認あり |

照会でアプリが送金結果を確認し、その後に収集側が受領証を受け取った。残高変更は1回のままだった。
別の `collector_stopped` でも最初の表示は同じ `UNKNOWN` だが、残高変更は0回だった。
応答が届かなかったという事実だけでは再送の可否を決められない。

[決済先の出力を使う演習][payments]のP3では対象期間の記録が不完全で、確認できる記帳は少なくとも1件。
全件がそろうP4ではT1が2行あっても1件、P5ではT1とT2で2件となる。P7では同じT1に金額が2つあり、
集計前に照合が必要だ。P2では予約の成立を確認できても記帳件数は不明である。
[起動の再試行][starts]でも、起動ごとに割り当てたIDを同じ考え方で数える。

### 審査から公開までに原文が変わったらどうするか

[決議の原文][resolution]が「全会員」から「新規会員」に訂正された。保存済みのAI要約は
「上限は10単位です」のまま。[改訂の演習][edits]では時刻10に公開の可否を決める。

| 改訂例 | 観測できる事実 | 演習の規則による判定 |
| --- | --- | --- |
| R2 | 審査対象はA。公開時の原文はB。 | 保留 |
| R3 | 時刻9に同じ保存済み要約をBで再審査し、時刻10にも原文Bを確認した。 | 公開条件を満たす |
| R9 | 原文を最後に確認したのは時刻9。 | 時刻10の状態は不明 |
| R11 | Bを審査したのは時刻11。 | 時刻10では保留 |

公開条件を満たしても、誰に適用するかが読者に伝わるとは限らない。文面を点検し、
実際に届いた内容は配信記録で別途確認する。原文Aに対する当初の承認も残す。

[模擬審査報告][holds]のH1・H2・H3は、いずれも50件中1件の変更を保留した。
H1では無変更の49件も遅れた。H2は追加確認で、H3は初回に版の違いを特定した。
Q4は50行あっても01が重複し、02が欠け、37の判定理由が引用した原文と矛盾する。
37の保留記録を残し、理由は未解決とする。実際の参加者の成績を測ったものではない。

### 例の番号に実験名を添える理由

**R2**という番号が3つの演習に登場する。コミット、ファイルのパス、例の番号を一緒に残すと区別できる。

| 演習 | R2で確認できること | 次に必要な確認 |
| --- | --- | --- |
| [請求書の受領証][receipt] | 包含は一致。以前のチェックポイントとは不整合。 | 同じログ・同じ件数の2つの記録の出所を比べる。 |
| [障害復旧時の通信][traffic] | J1は完了。観測区間のうち `[5, 6)` が欠けている。 | 通信なしと判断するにはこの区間の観測が必要になる。 |
| [要約の改訂][edits] | 承認が対象としたのは旧版。 | 同じ保存済み要約をBで期限内に再審査した記録を探す。 |

受領証のR1は以前のチェックポイントがなく、R2は異なるものがあり、R3は一致するものがある。
この比較を「未評価」「不一致」「一致」に分けるのは[VSOの報告方法の提案][proposal]である。
一方、障害復旧のR3では観測に空白があっても時刻8の通信を確認できる。
R2のように記録された通信がない場合、同じ空白があると「通信なし」とは言えない。

### 公開レビューの範囲

[CA01の公開記録][external]では、検証器を実行した結果、VSOが試験を再構成した結果、
報告されたハッシュ値を照合した結果を分けている。[発注の公開レビュー][review]の対象はA2・A5・A6に限る。
本稿のほかの判定はVSOの公開例と手元での検査に基づく。本稿全体と障害復旧演習22例全体について、
外部の独立再現は未確認である。

[照会の受付・転送通知][notices]から分かるのは連絡の経過までで、技術評価・正式受理・推奨を示すものではない。
VAP v1.2.0 Draft 3の仕様、配布版、公表済みの集計値に変更はない。
各例は合成データを使用し、VSOがAIの支援を受けて検証と整理を行った。

---

## Replay

**26 December 2026 · [Source snapshot `cb3cb863e1d0`][pin] · VSO local results / VSO側のローカル実行結果**

Use the repository root at the linked revision. These counts are tests in distinct suites.
The invoice and recovery exercises each contain a different set of 22 cases.

指定コミットのルートで実行する。下表はテストの件数。請求書と障害復旧はそれぞれ別の合成22例を持つ。

| Suite / テスト群 | Passed / 成功 | Scope / 対象 |
| --- | ---: | --- |
| [LTEP-CA01][ca01] | 71/71 | One approval case and its controls / 承認1事例と対照試験 |
| [Invoice][invoice] | 36/36 | 22 cases and 14 checks / 22例と追加14件 |
| [Payment authorization][pilot] | 20/20 | Local mock provider / ローカルの模擬決済先 |
| [Recovery][orders] | 13/13 | Payments, orders and traffic / 決済・発注・通信 |
| [Publication][pages] | 65/65 | Publication, timing, retries and revisions / 公開・時刻・再試行・改訂 |

VSO used Node.js 24.14.0, Python 3.14.3 and OpenSSL 4.0.3 on macOS arm64.
Use a fresh Python environment. Install the [pinned dependencies][deps] before working offline.
The authorization tests start local processes on loopback. The archive check reads saved files only.

実行環境は上記のとおり。新規のPython仮想環境に[指定の依存パッケージ][deps]を導入後、オフラインで実行できる。
認可試験はローカルで模擬サービスを起動する。保存資料の再検査は保存ファイルの読み取りだけで行う。

```sh
archive=research-distribution/2026-11-06-payment-collector
python3 -m pip install -r "$archive/requirements-recheck.txt"
node experiments/ltep/ca01/verify.mjs
node --test experiments/ltep/ca01/*.test.mjs
node --test experiments/invoice-review/review.test.mjs
python3 -B -W error experiments/invoice-review/check_receipt.py
python3 -B -W error::ResourceWarning -m unittest discover -s experiments/payment-authorization-pilot/tests -v
python3 -B -W error -m unittest discover -s experiments/recovery-evidence -v
python3 -B -W error -m unittest discover -s experiments/publication-review -v
python3 -B "$archive/verify.py"
```

The [November archive][archive] passed its separate offline check for five scenarios and 13 stages.
Run the Python snippet below separately to read one scenario from the [saved summary][summary].
The three rows cover one request. The saved observations leave present retention and independent custody open.

[11月の保存資料][archive]の5シナリオ・13段階を別途再検査した。次のコードで[保存済み集計][summary]から
同一要求の3段階を取り出せる。対象は当時の記録で、現在の保管状況と保管主体の独立性は未確認である。

```python
import json
from pathlib import Path

source = Path("research-distribution/2026-11-06-payment-collector/original/summary.json")
runs = json.loads(source.read_text(encoding="utf-8"))["scenarios"]
trial, = [row for row in runs if row["scenario"] == "provider_response_lost"]
steps = trial["steps"]
if len(steps) != 3 or len({s["request_digest"] for s in steps}) != 1:
    raise ValueError("Expected three observations of one request")
for s in steps:
    print(s["stage"], s["state"], s["payment_posts"], s["provider_lookups"],
          s["payment_effects"], s["custody"]["provider_receipt"]["state"])
```

[sheet]: ../experiments/decision-and-outcome-worksheet.md
[orders]: ../experiments/recovery-evidence/README.md#when-did-the-revision-change
[records]: ../experiments/recovery-evidence/cases.json
[pages]: ../experiments/publication-review/README.md#read-the-four-columns-separately
[ca01]: ../experiments/ltep/ca01/first-party-results.md#what-the-records-support
[gate]: ../experiments/ltep/ca01/first-party-results.md#deployment-controls
[invoice]: ../experiments/invoice-review/README.md#findings
[auth]: ../experiments/payment-authorization-pilot/tests/test_authorization_gate.py
[pilot]: ../experiments/payment-authorization-pilot/README.md
[archive]: ../research-distribution/2026-11-06-payment-collector/README.md
[payments]: ../experiments/recovery-evidence/README.md#payment-and-booking
[starts]: ../experiments/ltep/ca01/first-party-results.md#retry-evidence
[resolution]: 2026-12-24-vap-enquiries.md#compare-the-source-and-the-summary-separately
[edits]: ../experiments/publication-review/revisions.md
[holds]: ../experiments/publication-review/revisions.md#what-did-a-hold-establish--保留で何が分かるか
[receipt]: ../experiments/invoice-review/README.md#receipt-comparison
[traffic]: ../experiments/recovery-evidence/README.md#what-happened-between-the-outage-and-the-retry
[proposal]: 2026-12-19-vap-receipt-inputs.md#when-inclusion-matches
[external]: 2026-12-15-ca01-external-reviews.md
[review]: ../experiments/recovery-evidence/README.md#review-of-a2-a5-and-a6
[notices]: 2026-12-26-vap-food-safety.md#later-acknowledgement
[pin]: https://github.com/veritaschain/vap-spec/tree/cb3cb863e1d0be417e63663d1e136de87407b372
[deps]: ../research-distribution/2026-11-06-payment-collector/requirements-recheck.txt
[summary]: ../research-distribution/2026-11-06-payment-collector/original/summary.json
