# Can a payment still settle after a lookup miss? / 照会で該当なしの後に決済は確定するか

A new worker finds a saved claim with no receipt. Which question can it answer from
the journal alone? What else must it read to know whether the balance changed?
Use the [local payment pilot](README.md) and fresh synthetic data for each row.

後任が台帳を確認すると、元の送信処理が要求を登録した記録だけがあり、受領証がありません。
手元の台帳だけで何が分かりますか。残高が変わったかを知るには、ほかに何を調べますか。
各行は[模擬決済パイロット](README-ja.md)の初期状態から始めます。

## Before running the tests / 実行前に記入

The sender saves a claim before it can send a POST. The provider stores a terminal
receipt for either settlement or failure. The claim alone shows only that the journal
reserved the request. A GET looks up the original operation ID,
idempotency key and request digest. The starting balance is 100,000 minor units and
the recipient starts at zero. The usual amount is 1,250.

The local journal and the provider have **separate** generation records. Advancing
a store changes its recovery epoch from 1 to 2 and its configuration digest. Existing
rows, account scope and provider key survive. The original request still contains
the generation 1 values. Predict the total POST count, final recipient balance and
receipt available to the successor. Distinguish your view of the test setup from
what the successor could infer at the time of a miss.

送信処理はPOSTの前に要求を台帳に登録して、重複送信を防ぎます。模擬決済側は成功時も失敗時も
受領証を保存します。登録だけでPOSTの実行は分かりません。
GETでは当初の操作ID、冪等性キー、要求のダイジェストで照会します。
最小通貨単位で送金元の初期残高は100,000、受取先は0、通常の送金額は1,250です。

送信側と決済側は**別々に**世代を記録します。世代を進めると復旧世代が1から2になり、
設定のダイジェストも変わります。元の行、口座の範囲、決済側の鍵は維持します。
元の要求は第1世代の値のままです。POST総数、受取先の最終残高、後任が取得できる
受領証を予想してください。実験の手順を知る読者と、照会時の後任とで分かることを分けます。

| ID | Starting facts and action / 条件と操作 | POSTs / 回 | Balance / 残高 | Receipt or gap / 受領証または不足 |
| --- | --- | --- | --- | --- |
| PH1 | Kill sender after provider commit, before reply. Advance both stores and look up the original. / 決済側の記録確定後、応答前に送信処理を終了。両側の世代を進めて元の要求を照会 | | | |
| PH2 | PH1 with amount 100,001. / PH1の金額を100,001に変更 | | | |
| PH3 | Kill sender after claim, before POST. Advance both stores and look up the original. / 要求の登録後、POST前に送信処理を終了。両側の世代を進めて照会 | | | |
| PH4 | Pause after claim. Advance the journal only. GET returns 404. Resume the sender. / 要求の登録後に一時停止。送信側だけ世代を進め、照会が404の後に元の処理を再開 | | | |
| PH5 | Repeat PH4, advancing the provider store after the 404 and before resuming. Keep the original listener live. / PH4の404後、再開前に決済側の世代も進める。元の受付口は稼働を継続 | | | |
| PH6 | PH1, but deliberately submit a generation 2 request with **both** IDs replaced before lookup. / PH1の照会前に、操作IDと冪等性キーを**両方**変えた第2世代の要求を意図的に送信 | | | |

<details>
<summary>Compare after recording your answers / 記入後に結果を照合</summary>

### Local observations / ローカルでの観測

Each row includes one GET. The POST count includes the original sender. A payment
row records a terminal outcome. An effect row records a transfer of funds.

各行のGETは1回です。POSTには元の送信処理による要求を含めます。決済行は最終結果、
資金移動行は模擬残高の移動を表します。

| ID | POSTs | Payments / 決済行 | Effects / 資金移動行 | Recipient / 受取残高 | Original claim at end / 元の要求の最終状態 |
| --- | ---: | ---: | ---: | ---: | --- |
| PH1 | 1 | 1 | 1 | 1,250 | SETTLED |
| PH2 | 1 | 1 | 0 | 0 | FAILED (insufficient funds / 残高不足) |
| PH3 | 0 | 0 | 0 | 0 | UNKNOWN |
| PH4 | 1 | 1 | 1 | 1,250 | SETTLED |
| PH5 | 1 | 0 | 0 | 0 | UNKNOWN |
| PH6 | 2 | 2 | 2 | 2,500 | SETTLED |

- **PH1–2.** The successor recovers the exact receipt bytes saved before restart.
  Rewriting the generation fields under the original IDs yields a local conflict.
- **PH3–5.** All three lookups return 404. In PH4 the original sender still has
  its first POST ahead of it. In PH5 that POST reaches the old listener after a
  second listener has advanced the shared provider store. The service returns 400.
  The controlled comparison and store counts show the difference. The HTTP status
  alone cannot identify the cause. No signed terminal receipt reaches the client.
- **PH6.** Changing both identifiers creates a second operation here. The service
  has no record linking the two requests to a single business intent. This is a
  negative control. A lookup miss supplies no authority to issue a replacement.

For a proposed replacement, ask separately what rules out a past effect, what
prevents a delayed first write on every accepted route, and who authorized the
new action. These tests supply no business approval.

- **PH1〜2** 後任が回収した受領証は再起動前の保存内容とバイト単位で一致しました。
  元の識別子のまま世代情報を書き換えると、送信側で競合になります。
- **PH3〜5** いずれも照会時は404です。PH4では元の処理がその後に初めてPOSTします。
  PH5では別の受付口が共通の決済台帳の世代を進めた後、元の受付口にPOSTが届き、
  400が返ります。違いを確認する根拠は対照実験と台帳の件数です。HTTPの応答だけでは
  原因を特定できません。PH5の送信側に最終結果の署名付き受領証は届いていません。
- **PH6** 両方の識別子を変えると、ここでは別の決済が成立します。二つの要求を同じ
  業務上の依頼に結び付ける情報はありません。これは誤った再送の影響を調べる対照例です。
  照会で該当がなかったことは、代替の決済を行う権限の根拠になりません。

代替の決済を検討する際には、過去の資金移動がないといえる根拠、元の要求が遅れて
どの受付経路に届いても確定しない仕組み、新しい操作への業務上の承認を別々に確認します。
この試験は業務上の承認を与えるものではありません。

</details>

## Reproduce / 再現手順

Use Python 3.12 on POSIX with SQLite, local loopback and subprocess support.
Run from the repository root in a virtual environment.
POSIX環境でPython 3.12、SQLite、ループバック通信、子プロセスを使います。
リポジトリのルートで仮想環境を有効にして実行します。

```sh
python -m pip install -r experiments/payment-runtime-pilot/requirements.txt
python -W error::ResourceWarning -m unittest discover -s experiments/payment-runtime-pilot/tests -p 'test_handoff.py' -v
```

[Six executable cases / 実行可能な6例](tests/test_handoff.py) ·
[Local implementation / 模擬決済の実装](payment_runtime.py)

VSO ran these synthetic cases locally. External independent verification remains
unconfirmed. The harness can inspect both stores. The results establish no production
delivery guarantee, business approval or VAP specification change.

VSOがローカルで実行した合成例です。外部の独立検証は未確認です。試験側からは
両方の台帳を参照できます。本番での決済保証や業務上の承認は検証対象外です。
VAPの仕様変更はありません。
