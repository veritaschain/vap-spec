# Reporting inclusion and registration checks after a key rollover

**17 December 2026 · VSO research note** · [日本語](#日本語)

## What did the public files establish?

According to the [public description of SAG-CTR][materials], the policy owner supplies
a document to the Gatekeeper. The service uses the document’s SHA-256 digest as its
identifier. This explains the policy reference in the [16 December example][record].

| Check by VSO | Result |
| --- | --- |
| Hash the PDF and compare it with the policy identifier | Match |
| Hash the COSE statement and compare it with the entry ID in its URL | Match |
| Verify the COSE signature or check Receipt inclusion | Neither check ran |
| Repeat the registration checks for that statement | Not run |

VSO did not inspect the [separate evidence file][evidence] for this statement.
The two matches establish which public bytes correspond to the identifiers. They leave
open which policy applied and how the Gatekeeper evaluated the statement.

An auditor would first establish which policy the service had most recently committed
when it registered the statement. To repeat issuer authentication, the auditor would
need that policy, the Signed Statement and the authentication material it required,
including the applicable trust anchors. See [RFC 9943 §5.1.1.1][policy] and
[§5.1.1.2][audit].

## How would a runner report a missing policy?

The following **hypothetical** cases use the same Signed Statement, Receipt and service
key. Assume the runner verifies inclusion in each case. Supply the original issuer
authentication material in both A and B. Withhold only the historical policy in B.

| Case | Inclusion | Registration replay | Did the runner observe the expected outcome? |
| --- | --- | --- | --- |
| A. Policy available | Verified | Ran and reproduced the decision | Yes |
| B. Policy withheld | Verified | Ran and reported that the required policy was unavailable | Yes. The result is inconclusive as expected. |
| B again, replay skipped | Verified | Did not run | Unknown. The missing policy response was never tested. |

A runner can confirm that a verifier detects a missing input while leaving the original
registration decision unresolved. If the runner has all required inputs and reproduces
a **different** decision, record the conflict and both decisions.

## One report for both cases

Keep the input variation, expected result, checks attempted, observed result and reason
for each case in the output file. A summary row for the run can link to that file and
give its SHA-256. Checking that digest confirms which output file the runner
reported. Establishing that another party repeated the checks takes a separate run.

The [January round instructions][round] identify the specification revision and vectors
commit for a submission. Runners state who ran the checks and which implementation they
used. They describe the inputs before the result and give both sets of authorship labels.
[Issue 15][proposal] proposes a row per run and a separate status for checking the
report. A [further proposal][given] asks which facts the runner accepted without checking.
For example, a runner might verify inclusion with a supplied key while taking its
association with the service as given. In that proposal, `none` is an explicit statement.
A blank field leaves the question unanswered.

These cases illustrate reporting only. VSO has neither run these cases nor submitted
them to the round. They introduce no VAP or SCITT requirements.

## 日本語

### 公開ファイルから確認できた範囲

[SAG-CTRの公開説明][materials]によると、サービスはポリシーの所有者がGatekeeperに渡した文書の
SHA-256を識別子に使う。これにより、[12月16日の例][record-ja]にある識別子が何を指すかがわかる。

| VSOの確認項目 | 結果 |
| --- | --- |
| PDFのハッシュ値とポリシー識別子の照合 | 一致 |
| COSE形式のステートメントのハッシュ値とURLのエントリーIDの照合 | 一致 |
| COSE署名の検証と、受領証によるログへの包含の確認 | どちらも未実施 |
| 対象のステートメントについて登録時の検査を再現 | 未実施 |

ポリシーの文書と、個々の登録でGatekeeperが判断に使った証拠は別の資料である。
VSOは[別途保管される証拠ファイル][evidence]を調べていない。公開ファイル2点と識別子の対応は確認できた。
登録時にどのポリシーが有効だったか、Gatekeeperがどのように判定したかは未確認である。

監査人はまず、登録時点でサービスが最後に確定したポリシーを特定する。発行者の認証を再現するには、
そのポリシーと署名済みステートメント、当時のトラストアンカーなどポリシーが要求する認証資料が必要になる。
[RFC 9943の5.1.1.1節][policy]と[5.1.1.2節][audit]を参照。

### 過去のポリシーがない場合の報告例

以下は**仮想例**である。署名済みステートメント、受領証、サービスの鍵は同じで、
各試行でログへの包含を検証できたと仮定する。発行者の認証資料も共通とし、Bでのみ当時のポリシーを取り除く。

| 条件 | 包含 | 登録時の検査の再現 | 期待した結果を観測したか |
| --- | --- | --- | --- |
| A. 当時のポリシーあり | 検証済み | 検査を実行し、当時と同じ判定を得た | はい |
| B. 当時のポリシーなし | 検証済み | 検査を実行し、必要なポリシーがないと報告した | はい。想定どおり判定不能となった |
| Bで再現の検査を省略 | 検証済み | 未実施 | 不明。資料の不足を検出できるか確認していない |

Bでは、資料の不足を検出できることを確かめても、登録時の判定の妥当性はわからない。
必要な資料がそろっているのに当時と**異なる判定**が出た場合は、両方の判定と相違点を記録する。

### 二つのケースを一つの報告にまとめる方法

出力ファイルには、ケースごとに入力の違い、期待した結果、実行した検査、実際の結果と理由を残す。
実行単位の集計行に、そのファイルへのリンクとSHA-256を記載する。ハッシュ値の一致で確認できるのは
出力のバイト列までであり、第三者が検査を再実行したかどうかは別途確認する必要がある。

[1月の相互検証の案内][round]は、実行者、仕様の版、テストデータのコミット、実装、入力形式、
作成者との関係を示すラベル、結果などの報告方法を示している。
[Issue 15][proposal]では実行ごとに1行を使い、報告の確認状況を別に記す案が出ている。
[追加提案][given]は検証せずに前提とした事実も記録する。たとえば、提供された鍵で包含を検証する際に、
鍵が当該サービスのものだという説明はそのまま受け入れる場合がある。この案では `none` は該当なしの明示、空欄は未記載を意味する。

この仮想例は報告方法を示すために作成した。VSOはこの例を実行しておらず、相互検証への提出もしていない。
VAPやSCITTの要件に変更はない。

[materials]: https://mailarchive.ietf.org/arch/msg/scitt/TUB6SLVsOBcsTu8PdUuW-mTfQ2s/
[record]: ../2026-12-16/scitt-registration-replay.md
[record-ja]: ../2026-12-16/scitt-registration-replay.md#日本語
[evidence]: https://mailarchive.ietf.org/arch/msg/scitt/x2-0eqTotpBdEoMSgMyWAq1g6Ao/
[policy]: https://www.rfc-editor.org/rfc/rfc9943.html#section-5.1.1.1
[audit]: https://www.rfc-editor.org/rfc/rfc9943.html#section-5.1.1.2
[round]: https://github.com/Composable-Evidence-Criteria/action-ref-conformance/blob/02d67fe216441f15074dc9376f28517290d982ee/rounds/2027-01/README.md
[proposal]: https://github.com/Composable-Evidence-Criteria/action-ref-conformance/issues/15
[given]: https://github.com/Composable-Evidence-Criteria/action-ref-conformance/issues/15#issuecomment-7683050350
