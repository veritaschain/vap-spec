# The retry returned the first receipt. Did the service write twice?

**29 December 2026** · [日本語](#日本語) · [Try the worksheet first][sheet] · [Results](#results) · [Run locally](#run-locally)

An AI agent saves an edit, times out and retries. The service returns the first write’s receipt.
Can the editor close the incident as a single save?

In **L01**, the complete history shows one save. In **L02**, the export could have omitted a second
save. In **L03**, two saves committed. The same receipt correctly identifies the first write in all
three. The receipt answers which result came back. The service history answers how many writes landed.

VeritasChain Standards Organization (VSO) prepared 14 unsigned synthetic cases with AI assistance
for research on the Verifiable AI Provenance Framework (VAP). The results below are VSO’s own local
checks. **Independent external reproduction remains unconfirmed.** This exercise changes no VAP
requirements. It makes no finding about a production service, adoption or interoperability.

## What should a reviewer ask for?

1. **Keep the two attempts distinct.** Save one operation ID across retries and a separate ID per
   attempt. Record which attempt received the response and which attempt and commit it names.
   Check the operation, page and exact text as well. L10 shows why a matching commit number alone
   can mislead. The reference conflicts with the export. Both writes remain visible.
2. **Ask what the service export covers.** In L07, L08 and L14, a conditional insert at expiry
   affects zero rows. L14 also contains a write through a different path. A refusal on one path
   settles that path alone. To exclude another write, identify the attempts, routes and time range
   covered, and who observed the effect. Two reports copied from one source share its limitations.
3. **Separate timing from enforcement.** In L04 and L05 the service checks g1 and writes at tick 49.
   Only L05 supplies evidence tying the check to the writing statement. At tick 50, g1 has expired.
   L06 shows how an earlier check can go stale. L09 performs a conditional insert using an obsolete
   version that still allows it. Record the version actually consulted and the one in force.

The [earlier withdrawal exercise][previous] asks when permission ended and when the reviewer learned
about it. Here the expiry is known from the start. The grant permits one write. A second write can
fall **inside** the time window and still exceed that limit. A confirmation at 52 provides no write time.

## Results

**Source** checks the reference in the reply to B against the service rows. **B wrote** asks whether
a second write occurred. **Window** uses g1’s expiry. **Check** names the version evidenced by a
conditional insert that produced that second write. A missing link leaves the check unknown.
An absent second write makes its time and check inapplicable.

| ID | Source | B wrote | Window | Check |
| --- | --- | --- | --- | --- |
| L01 | original | no | n/a | n/a |
| L02 | original | unknown | unknown | unknown |
| L03 | original | yes | inside | unknown |
| L04 | retry | yes | inside | unknown |
| L05 | retry | yes | inside | current |
| L06 | retry | yes | outside | unknown |
| L07 | original | no | n/a | n/a |
| L08 | original | unknown | unknown | unknown |
| L09 | retry | yes | outside | stale |
| L10 | conflict | yes | inside | current |
| L11 | unknown | unknown | unknown | unknown |
| L12 | conflict | no | n/a | n/a |
| L13 | retry | yes | unknown | unknown |
| L14 | original | yes | outside | unknown |

L11 and L12 both name a missing second write. Only L12 rules it out. L13 confirms the second write
but supplies no time. The 49 precheck fits a write on either side of expiry.

### From one write to an incident review

- Record the first observation, delivery of the alert, the stop request and the last observed
  effect separately. A quick alert says little about how long writes continued. State which
  paths the observations covered and when monitoring ended.
- Give containment and recovery separate sign-offs. An observer can confirm that a path stopped
  serving traffic while the restored version on an isolated worker still needs checking.
- For a repeat review, retain the original report, input version, method and evidence cutoff.
  Compare the decision, requested effect and destination observation separately. A worksheet
  review, a run of the supplied checker and a test on another system answer different questions.

## 日本語

**再試行で初回の受領証が返ったとき、保存は1回で済んだと言えるか。**

初回の保存後に応答が届かず、AIエージェントが再試行します。L01〜L03の応答はすべて初回の確定を
正しく参照しています。L01は全経路の履歴から1回と分かります。L02は部分的な履歴のため2回目の
可能性が残り、L03では実際に2回の保存が記録されています。

VeritasChain Standards Organization（VSO）がAIの支援を受けて作成した署名のない合成14例です。
[結果表](#results)はVSO側のローカル実験の結果です。**外部の独立検証は未確認です。**
VAPの仕様変更はなく、実サービスの制御、導入実績、相互運用性は評価していません。

- **参照先を照合する。** 共通の操作ID、試行ごとのID、応答を受けた試行、参照先の試行と確定IDを
  分けて残します。ページと文面も照合します。L10では応答の参照先が履歴と矛盾しても、
  2回の書き込みを確認できます。L11とL12は履歴の網羅範囲によって判断が分かれます。
- **拒否の範囲を確かめる。** L07、L08、L14で同じSQL文の挿入件数は0件です。
  L14では別の経路から保存されました。全経路での不実行を判断するには、観測の対象、期間、記録元を
  確かめます。同じ記録を転記した複数の資料には、元の記録と同じ限界があります。
- **期限と確認方法を分ける。** L04とL05はいずれも時刻49に事前確認と保存があり、
  書き込んだSQL文で現行の承認を照合した証拠があるのはL05です。L06は事前確認後に期限を迎え、
  L09では旧版を参照して期限後に保存しました。L13は保存時刻が不明です。
  [前回の撤回課題][previous]と異なり失効時刻は既知です。期限内でも2回目の保存は回数制限を超えます。

事故対応では、最初の観測、通知の到着、停止要求、最後に観測した影響を別々に残します。
新しい処理が止まったことと、隔離された処理系も含めて復旧したことは個別に確認します。
追試では入力の版、手法、証拠の締切、元の報告を保存し、判断・要求・実際の反映を照合します。
シートの読解、付属コードの実行、別システムでの試験は区別して記録します。

## Run locally

Python 3.10+ and the standard library suffice. From the repository root, run the following commands.
リポジトリ直下で実行します。Python 3.10以上の標準ライブラリのみを使います。

```sh
python3 experiments/publication-review/reply_review.py --evidence
python3 experiments/publication-review/reply_review.py --case L07 --case L08 --case L14
python3 experiments/publication-review/reply_review.py
python3 -W error -m unittest discover -s experiments/publication-review -v
```

The [program][code] uses fresh in-memory SQLite databases. The inserts are real. The clock stays
fixed during each statement. Timeouts, reply delivery and omissions are simulated. The program
also varies the claimed reference independently of the writes. This tests the evidence available
to a reviewer. Actual elapsed time between a predicate check and durable commit remains unmeasured.

メモリ上のSQLiteで挿入を実行します。各SQL文の実行中は模擬時計を固定します。
時間切れ、応答の到着、記録の欠落は模擬し、応答の参照先も独立に変えています。
条件確認から永続化までに実際に経過した時間は測定していません。

[Inputs / 入力][inputs] · [Worksheet / 検証シート][sheet] · [Code / コード][code] · [Tests / テスト][tests]

[sheet]: ../experiments/publication-review/for-review/replies.md
[inputs]: ../experiments/publication-review/for-review/replies.json
[code]: ../experiments/publication-review/reply_review.py
[tests]: ../experiments/publication-review/test_reply_review.py
[previous]: 2026-12-29-vap-withdrawal-review.md
