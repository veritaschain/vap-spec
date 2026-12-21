# Which invoice claims can you check? / 請求書の記録から何を確認できるか

**VSO · 21 December 2026 · Synthetic exercise / 合成演習**

Use the rows below without software, or export the signed examples with Node.js 24.
Write a separate answer for each question before opening the results.
Treat each row as a fresh case. Do not borrow a missing input from another row.

紙だけでも、Node.js 24で書き出した記録でも検討できます。各行は別の事例です。
ほかの行から不足資料を補わず、解答を見る前に判断を記入してください。

```sh
node experiments/invoice-review/review.mjs --evidence A1 A2 A3 A4 A5
node experiments/invoice-review/review.mjs --evidence R1 R2 R3 R4
```

## 1. The original invoice / 請求書原本

The signed match records USD 500 and a digest. Its signature verifies in all three rows.
Can you identify the original invoice bytes and recompute the total from those bytes?
照合記録には500米ドルと原本のダイジェストがあり、3行とも記録の署名は検証済みです。
原本との照合結果と、その原本から合計を再計算できるかを記入してください。

| ID | Material / 手元の資料 | Source / 原本照合 | Calculation / 再計算 |
|---|---|---|---|
| S1 | 4 × USD 125. Digest agrees / ダイジェスト一致 | | |
| S2 | Source no longer available / 原本の保存期間終了を想定 | | |
| S3 | 2 × USD 250. Digest differs / ダイジェスト不一致 | | |

## 2. A batch of three / 3件の一括処理

The target accepted batch B7 containing I7, I8 and I9. P means posted, X means rejected.
Count only receipts bound to the signed B7 request. What does each item’s evidence support?
処理先はI7、I8、I9を含むB7を受け付けました。Pは記帳、Xは拒否です。
署名付きのB7の依頼に対応する結果だけで、各明細について判断してください。

| ID | Target receipts / 処理先の記録 | I7 | I8 | I9 |
|---|---|---|---|---|
| B1 | I7 P, I8 X | | | |
| B2 | B1 + copy of I7 P + I9 P for B8 / I7の再送と別バッチのI9 | | | |
| B3 | I8 X, I7 P, I9 P | | | |
| B4 | I7 P, I8 X, I7 X | | | |

## 3. Work backwards from the ledger / 元帳から逆にたどる

Trace payment P7 to preparation E2 and vendor creation E1. Both events use account `svc`.
Compare the principals assigned to those events. Assume unique directory IDs within each row.
支払P7から支払準備E2、取引先登録E1の順にたどります。共有アカウントは同じです。
委譲先IDは各行の中で一意と仮定し、操作記録のつながりと委譲先の異同を別々に記入してください。

| ID | Evidence / 資料 | Linked events / 経路 | Principals / 委譲先 |
|---|---|---|---|
| D1 | E1 → D1, E2 → D2 | | |
| D2 | E1 → D1, E2 → D1 | | |
| D3 | E1 → D1, E2 present, no E2 grant / E2の委譲記録なし | | |
| D4 | P7 names E2, E2 absent / P7が参照するE2自体が欠落 | | |

## 4. An amended order / 発注書の変更

The match and approval name PO9 revision 3. Policy P1 requires the exact revision. All amounts are USD 500.
照合時と承認時の発注書はPO9第3版で、P1は同じ版を要求します。金額はすべて500米ドルです。

| ID | Posted order / 記帳時の発注書 | Difference / 相違点 | Covered / 承認の範囲内か |
|---|---|---|---|
| V1 | PO9 revision 3 / 第3版 | | |
| V2 | PO9 revision 4 / 第4版 | | |

## 5. Did the tool check the approval? / 実行前に承認を照合したか

The ledger records vendor V1 at tick 20 in every row. Clocks share one exact time scale.
Check the approved vendor, then the tool's reference to the exact signed approval and the order of events.
全行で元帳は時点20に取引先V1への記帳を示します。時計のずれはないと仮定します。
承認対象の一致、ツールが照合した承認書、照合と記帳の順序を区別してください。

| ID | Approved vendor / 承認先 | Tool observation / 照合記録 | Covered / 対象内か | Check and time / 判定と時点 |
|---|---|---|---|---|
| A1 | V1 | Absent / 記録なし | | |
| A2 | V1 | Allow at 19 / 19に許可 | | |
| A3 | V1 | Allow at 21 / 21に許可 | | |
| A4 | V2 | Deny at 19 / 19に拒否 | | |
| A5 | V1 | Allow at 19 for a different approval / 19に別の承認書で許可 | | |

## 6. One receipt, two questions / 一つの受領証で二つの照合

Use the [fixed example](receipt-example.json). All paths end at the signed four-entry root.
For the paper exercise the statement digest agrees, the first two entries yield root `7355…`,
`earlier` holds `7355…` and `alternate` holds `cb61…`. Only use the inputs listed in each row.
各経路の到達先は署名付きの4件時点のルートです。紙上では文書のダイジェストが一致し、
先頭2件のルートは `7355…`、別に保持する `earlier` は `7355…`、`alternate` は `cb61…` とします。
各行に指定された比較資料だけを使ってください。

| ID | Statement / 文書 | Earlier root / 過去ルート | Inclusion / 包含 | Consistency / 整合性 |
|---|---|---|---|---|
| R1 | Yes / あり | None / なし | | |
| R2 | Yes / あり | alternate | | |
| R3 | Yes / あり | earlier | | |
| R4 | No / なし | earlier | | |

For each answer give the decisive record, an assumption and what would change your finding.
Record your runtime, commands and differences if you ran code. Keep real transactions and personal data out.
各回答に根拠、仮定、結論を変え得る資料を添えてください。実行した場合は環境・コマンド・差分も記録し、
実際の取引情報や個人情報は含めないでください。

[Compare with VSO’s findings / VSOの結果と照合する](README.md#findings)
