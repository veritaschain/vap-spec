# Which build produced the quote?

**19 December 2026, 08:04 JST** · [日本語](#日本語) · [Enquiry totals][totals]

A public rating manual can help a reviewer check how an insurer calculated a premium.
Which software build assigned the risk class for one particular quote?

## Where to look

In the [first exchange][earlier], staff pointed to public rating manuals. VeritasChain
Standards Organization (VSO) thanked the team and explained that identifying the build
would require a record linking it to the quote.

In a second reply, the team said the insurer keeps that link. A public filing may
include it if the insurer has disclosed it. The team said proprietary details may
remain unavailable. The reply identified where to look. It supplied no quote or
build record, and VSO sent no further email.

## What would establish the link?

Suppose two builds share a version label. In VSO’s [synthetic approval test][test],
a reviewer can distinguish them by comparing the manifest digests. A separate
observation shows which build started. To identify the build that produced a quote,
the reviewer still needs to connect **that quote to that run**. For example, a quote
record could carry the same run identifier as the execution record containing the
build digest. A public manual alone leaves that question open.

VSO reran the seven approval scope tests. All seven passed. The tests used synthetic
data. They did not reproduce a real quote or establish that any insurer uses this design.

## Deletion after an account change

Before registering an enquiry, an office asked what VSO does and why VSO had
contacted it. VSO explained its work on public technical specifications and
cited the office’s publications on digital learning. VSO asked for a link to
any guidance on documenting deletion. VSO awaits a reply and has no confirmation
of registration. VSO did not request a technical assessment.

Suppose a learner changes accounts. The platform deletes the learner’s inputs,
but a teacher still holds an exported report. A reviewer needs to know which
copies the deletion record covers and how long the teacher keeps the report.
A deadline alone cannot show that anyone deleted a copy.

VSO reran all 45 tests for its [retention adapter][retention]. All passed.
In one test, moving the observation time past the deadline changed the deadline
status without adding any evidence of deletion. The tests used synthetic data.

## Which copies does a deletion record cover?

VSO compared four synthetic cases with its [retention adapter][retention].
In each case the request covered active files, the provider log and backups.
The provider attested to deleting only the active files and explicitly excluded
the other two locations. The deadline had passed.

VSO kept the request and the attestation fixed. Only the locations in the
retention statement varied. The adapter flagged a need for more evidence in
three of the four cases.

| Locations in the retention statement | More evidence needed for those locations | Deletion outside the attestation |
| --- | --- | --- |
| Active files | No | Unknown |
| Active files and provider log | Yes | Unknown |
| Active files and backups | Yes | Unknown |
| All three | Yes | Unknown |

In the first row, the attestation covers every location in the retention statement.
The wider request still has two unresolved locations. A reviewer would need
evidence for the log and backups before reporting what happened to either.

To repeat this [synthetic check][fixture], create a `FreshFixture` with its
default request and call `attestation()` once. Test one `statement()` per run.
Set `locations` to `["active"]`, then add `"provider-log"`, `"backup"` or both.
Check for `COMPLETION_EVIDENCE_NEEDED_BY_CUTOFF` in `follow_up_reasons`.
VSO did not inspect a live service.

## Which times can a reviewer report?

An archive signs a receipt for an approval. Later it signs a renewal that
includes the digest of the first signed receipt. If the renewal signature
verifies, can a reviewer report both observation times for the approval?

A team reviewed the example and explained why changing the first receipt’s
signed time breaks the link to both observations. It had no public sample
report of its own. It pointed to [ETSI TS 119 102-2][report] on validation
reports and [ETSI EN 319 102-1][poe] on evidence that an object existed at
a given time. VSO thanked the team and closed the enquiry. The team did
not report running the tests.

VSO reran its [nine receipt tests][receipts]. All passed. Two cases show why
the report needs a separate result for the renewal’s link to the first receipt.

| First receipt | First receipt signature | Renewal signature | Digest of first signed receipt matches renewal | Observation times supported for the approval |
| --- | --- | --- | --- | --- |
| Original | Valid | Valid | Yes | First observation and renewal |
| Time advanced by one second without signing again | Invalid | Valid | No | Neither |

The original approval is unchanged in both cases. In the second case, the
renewal contains the digest of the original receipt. The reviewer has different
bytes in hand. Neither observation establishes the exact time of signing.

## Three other replies

- **Outsourced model update.** An office acknowledged the example without
  assessing VAP. VSO thanked the team and closed the enquiry. On 22 December,
  a [question about responsibilities](2026-12-16-vap-enquiries.md#who-checks-an-outsourced-model-update) reopened it.
  VSO closed it again that day after the office explained the limits of its remit.
  In a separate [CA01 check][artifact], VSO flipped one bit in the synthetic file
  representing the model. The change was made in memory.
  All eight record signatures still verified. The file digest disagreed with
  the manifest, deployment record and runtime record.
- **Payment instruction.** A team described a process for assessing proposed
  operations. VSO clarified that the [transfer][payment] was fictional and
  asked only about public guidance on linking an approved amount and destination
  to a transfer confirmation. That question remains open. VSO reran 20 tests.
  In one, a lost response left the payment outcome unknown until a lookup
  confirmed settlement. The simulation recorded one transfer.
- **Retry after a timeout.** Staff forwarded the question to specialists.
  VSO thanked the team and awaits a technical reply. VSO reran
  [eight retry tests][retry]. The same final model file can follow either a second start
  or a stored response. A reviewer needs a record linking each distinct
  start to an attempt and evidence that the observation covered both attempts.

All of these checks used synthetic data. All 20 payment tests and all eight
retry tests passed. The replies contain no report of independent reproduction.

## What can a gap in observation hide?

A research contact forwarded an earlier proposal to colleagues and plans to consult
them in the new year. VSO thanked the contact by email and restated the question.
If a record is missing, what evidence distinguishes an action that never happened
from one that the observer missed?

In VSO’s [synthetic example][observation], an observer watches two routes over two
time intervals. In one trial the model never starts after a refusal. In the other,
the same refusal is followed by a start on the queued route in the later interval.
Omit that interval on that route and the
same three empty observations remain in both trials. A reviewer needs to check which
routes and times the observer covered before ruling out a start.

VSO reran its nine execution evidence tests. All nine passed. The contact confirmed
forwarding the proposal. No external review or reproduction was confirmed. VSO awaits
further contact. This earlier enquiry falls outside both December counts.

## Count

Since the [02:02 JST snapshot][previous], staff at six institutions replied
for the first time and one sent a second reply. The [total][totals] rose
from **81 to 88 replies** and from 73 to 79 institutions replying. VSO sent
six follow-ups. Three enquiries closed and three now await a further reply.
The insurance enquiry was already closed.

At 08:04 JST, the totals were 1,026 institutions contacted, 1,126 emails sent and 953 enquiries
awaiting a reply. Of these, 929 awaited a first reply and 24 a further reply.
The [later update](2026-12-16-vap-enquiries.md#three-submission-routes) records one resend after this cutoff.

VSO prepared this summary with AI assistance. The correspondence remains private.
These exchanges provide no evidence of validation, approval or adoption of VAP.

---

## 日本語

**2026年12月19日 8時04分（日本時間）時点** · [照会集計][totals-ja]

### この見積もりに使ったソフトウェアはどの版か

公開の料率マニュアルは、保険料の計算方法を確かめる手がかりになる。
では、ある見積もりでリスク区分を判定したソフトウェアの版は、どうすれば分かるだろうか。

### 記録の保管先

[最初のやり取り][earlier-ja]で、担当者から公開の料率マニュアルを案内された。
VeritasChain Standards Organization（VSO）はお礼を伝え、使った版を特定するには
個別の見積もりとその版を結ぶ記録が必要だと説明した。

2通目の返信によると、この対応関係を保管するのは保険会社だ。保険会社が開示していれば
公開の届出資料に含まれることもあるが、営業秘密に当たる技術情報は公開されない場合がある。
記録の所在についての説明があり、個別の見積もりや版の記録は提供されなかった。VSOは追加のメールを送っていない。

### 見積もりと実行を結ぶには

同じ版名のビルドが二つあるとする。VSOの[承認に関する模擬試験][test]では、
対象ファイルの一覧を記したマニフェストのハッシュ値で両者を区別できる。どちらが起動したかは別の観測記録で確かめる。
個別の見積もりにどちらを使ったかを知るには、さらに**その見積もりと実行を結ぶ記録**が必要になる。
例えば、見積もりの記録とビルドのハッシュ値を含む実行記録に、同じ実行識別子を残す方法がある。
公開の料率マニュアルだけでは、この対応関係は分からない。

VSOが承認の対象を確認するテスト7件を再実行したところ、全件が想定どおりの結果になった。
模擬データを使った試験で、実際の見積もりの再現や保険会社での採用状況の確認は行っていない。

### アカウント変更後の削除

照会の登録に先立ち、VSOの活動と、その窓口を選んだ理由について質問があった。
VSOは公開技術仕様の策定に取り組んでいることを説明し、先方が公表したデジタル学習に関する資料に触れた。
削除の記録方法について公開資料があればリンクを案内してほしいと伝え、続報を待っている。
登録完了は未確認で、VSOは技術評価を依頼していない。

例えば、学習者がアカウントを変更した際、サービス側が入力データを削除しても、
教員の手元には書き出した学習報告書が残ることがある。削除記録がどの複製を対象とするか、
教員が報告書をいつまで保管するかを別々に確かめる必要がある。保存期限を過ぎたことだけでは削除を証明できない。

VSOは[保存条件を調べるプログラム][retention]のテスト45件を模擬データで再実行し、全件が想定どおりの結果になった。
うち1件では、観測時点を保存期限の後に移すと、期限の判定だけが変わり、削除を示す証拠は増えなかった。

### 削除記録はどの複製を対象にするか

VSOは[保存条件を調べるプログラム][retention]で、模擬データを使って4通りの比較を行った。
いずれも、削除依頼の対象は稼働中のファイル、事業者のログ、バックアップの3か所で、保存期限は過ぎていた。
事業者の削除完了報告は稼働中のファイルだけを対象とし、ログとバックアップを明示的に除外していた。

削除依頼と完了報告を固定し、保存条件に記した対象だけを変えた。
4通りのうち3通りで、プログラムは削除の証拠が追加で必要だと判定した。

| 保存条件に記した対象 | この範囲で追加の証拠が必要か | 完了報告の対象外の削除状況 |
| --- | --- | --- |
| 稼働中のファイル | 不要 | 不明 |
| 稼働中のファイルと事業者のログ | 必要 | 不明 |
| 稼働中のファイルとバックアップ | 必要 | 不明 |
| 3か所すべて | 必要 | 不明 |

1行目では、保存条件に記した対象がすべて完了報告に含まれる。それでも当初の削除依頼のうち2か所は未確認のままだ。
ログとバックアップについて結論を出すには、それぞれを対象とした証拠が必要になる。

[模擬データの生成コード][fixture]で再現するには、初期設定の削除依頼を含む `FreshFixture` を作り、
`attestation()` を1回呼ぶ。各回で `statement()` を一つだけ使い、`locations` は `["active"]` を基本に、
`"provider-log"`、`"backup"`、または両方を加える。`follow_up_reasons` に
`COMPLETION_EVIDENCE_NEEDED_BY_CUTOFF` が含まれるかを確認する。VSOは実際のサービスを調べていない。

### どの時刻を報告できるか

保管サービスが承認文書の受領証に署名する。後日、最初の署名付き受領証のハッシュ値を含む更新受領証にも署名する。
更新時の署名が有効なら、二つの観測時刻をどちらも承認文書に結び付けて報告できるだろうか。

事例を読んだ担当部署から、最初の受領証の時刻を書き換えると、どちらの時刻も裏付けられなくなる理由について説明があった。
独自に公開している報告書の見本はないとのことで、検証報告書については[ETSI TS 119 102-2][report]、
ある時点で対象が存在したことの証明については[ETSI EN 319 102-1][poe]の案内を受けた。
VSOはお礼を伝え、この照会を終えた。先方が試験を実行したとの報告はない。

VSOは[受領証のテスト9件][receipts]を再実行し、全件が想定どおりの結果になった。
うち2件を比べると、更新受領証と最初の受領証の対応関係を個別に報告する理由が分かる。

| 最初の受領証 | 初回受領証の署名 | 更新時の署名 | 最初の署名付き受領証のハッシュ値と更新受領証の記載 | 承認文書に結び付く観測時刻 |
| --- | --- | --- | --- | --- |
| 元のまま | 有効 | 有効 | 一致 | 初回と更新時 |
| 時刻を1秒進め、再署名しない | 無効 | 有効 | 不一致 | どちらも裏付けられない |

どちらの例でも承認文書は変わっていない。2例目では、更新受領証が元の受領証のハッシュ値を保持しているのに対し、
手元にあるのは変更後の受領証だ。観測時刻から承認文書に署名した正確な時刻は分からない。

### ほかの3件の返信

- **委託先でのモデル更新**　技術評価を伴わない受領の連絡があり、VSOはお礼を伝えて照会を終えた。
  12月22日、[役割分担についての質問](2026-12-16-vap-enquiries.md#委託先が更新したモデルを誰が確認するか)を受けて照会を再開し、先方から対応範囲の説明を受けて同日中に終了した。
  別途、VSOが[CA01の照合][artifact]でモデルに見立てた模擬ファイルをメモリ上で1ビット変更すると、
  記録の署名8件はすべて有効なまま、ファイルのハッシュ値がマニフェスト、配備記録、実行記録の3か所で一致しなくなった。
- **送金指図**　事業計画の審査手続きについて案内があった。VSOは[架空の送金例][payment-ja]であることを説明し、
  承認した金額と送金先を送金確認に結び付ける記録について、公表資料を探していると伝えた。この点は続報を待っている。
  VSOが再実行したテスト20件のうち1件では、応答が失われて送金結果が不明になり、照会によって決済完了を確認できた。
  模擬環境で記録された送金は1回だった。
- **タイムアウト後の再試行**　専門部署へ転送したとの連絡があった。VSOはお礼を伝え、技術的な回答を待っている。
  VSOが再実行した[再試行のテスト8件][retry]では、再度起動した場合も保存済みの応答を返した場合も、
  最終的なモデルファイルは同じになり得る。区別するには、個々の起動と試行を結ぶ記録に加え、
  両方の試行を漏れなく観測したかを確かめる必要がある。

これらの試験ではすべて模擬データを使用した。送金の20件と再試行の8件もすべて想定どおりの結果になった。
先方が独自に再現したとの報告はない。

### 観測に抜けがあると何を見落とすか

別件で、以前に送った研究交流の提案を関係者に転送し、年明けに相談する予定だと連絡があった。
VSOはメールでお礼を伝え、研究上の問いを改めて示した。記録がないとき、操作が行われなかった場合と
観測者が見逃した場合を、どのような証拠で区別できるだろうか。

[VSOの模擬試験][observation]では、二つの経路を前半と後半に分けて観測する。
一方の試行では起動要求が拒否され、モデルは起動しなかった。もう一方では同じ拒否の後、後半の時間帯にキュー経由でモデルが起動した。
キュー経由の後半の観測を省くと、どちらの試行でも起動が記録されていない同じ3件の観測結果が残る。
起動しなかったと判断する前に、観測した経路と時間帯を確かめる必要がある。

VSOは実行の証拠を調べるテスト9件を再実行し、全件が想定どおりの結果になった。
先方から確認できたのは提案の転送までで、外部レビューや再現試験の実施は確認していない。VSOは続報を待っている。
この照会は12月の二つの集計の対象外とした。

### 集計

[2時02分の集計][previous]以降、6機関から初回の返信、1機関から2通目の返信があった。
[全体の返信][totals-ja]は**81通から88通**に、返信した機関は73機関から79機関に増えた。
VSOは追加連絡を6通送った。3件は完了とし、3件は続報待ちに移した。保険の照会はすでに完了していた。

8時04分時点で照会先1,026機関、送信1,126通、回答待ち953件。内訳は初回返信待ち929件、続報待ち24件。
集計後に送った1通は[再送の記録](2026-12-16-vap-enquiries.md#提出方法を確認した3件)に含めた。

VSOはAIの補助を受けてこの要約を作成した。個別の通信内容は非公開とした。
今回のやり取りはVAPの検証、承認、採用を示すものではない。

[totals]: 2026-12-16-vap-enquiries.md#how-to-read-the-figures
[totals-ja]: 2026-12-16-vap-enquiries.md#照会を始めた日ごとの集計
[previous]: https://github.com/veritaschain/vap-spec/blob/ddbf99263c1be7004574e247450794d55af79e1f/disclosures/2026-12-16-vap-enquiries.md
[earlier]: 2026-12-18-vap-review-questions.md#what-the-correspondence-covered
[earlier-ja]: 2026-12-18-vap-review-questions.md#照会への回答とvsoの対応
[report]: https://www.etsi.org/deliver/etsi_ts/119100_119199/11910202/01.04.01_60/ts_11910202v010401p.pdf#page=13
[poe]: https://www.etsi.org/deliver/etsi_en/319100_319199/31910201/01.03.01_60/en_31910201v010301p.pdf
[receipts]: ../experiments/ltep/ca01/first-party-results.md#receipt-controls
[artifact]: ../experiments/ltep/ca01/README.md#reproduce-the-byte-checks
[payment]: ../experiments/payment-authorization-pilot/README.md#read-the-two-results-separately
[payment-ja]: ../experiments/payment-authorization-pilot/README-ja.md#決済結果と承認判定を分けて読む
[retry]: ../experiments/ltep/ca01/first-party-results.md#retry-evidence
[fixture]: ../experiments/incident-retention-adapter/fixture_support.py
[retention]: ../experiments/incident-retention-adapter/README.md#what-it-evaluates
[observation]: ../experiments/ltep/ca01/first-party-results.md#execution-evidence
[test]: ../experiments/ltep/ca01/first-party-results.md#approval-scope
