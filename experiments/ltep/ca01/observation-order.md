# Did the signed approval exist before the deployment observation?

**LTEP-CA01 · 19 December 2026 · VeritasChain Standards Organization (VSO)**

Use the [public case file](LTEP-CA01-inputs.txt), edition 2026-12-06. You can do this comparison
on paper. Record your own findings before opening the results. All listed times are simulated
UTC on 15 April 2030.

- The approval displays 09:58:00. The deployment observer reports 10:00:00.
  The original archive reports seeing the signed approval at 10:03:00.
- Allow up to one second of error in either direction for **each** observation clock.
  The endpoints count. Assume no further information about the relative clock errors.
- Keep the original records in every row. Add only the observation in that row.
  Assume the extra observer is trustworthy and identifies the exact signed object.
  These additional observations are hypothetical. They have no signatures or independent source.

## 承認書は配備の観測より前に存在したか

[公開ケース原本](LTEP-CA01-inputs.txt)の2026年12月6日版を使います。紙の上でも比較できます。
結果を開く前に、各行の判断と根拠を記録してください。時刻はすべて2030年4月15日（UTC）の模擬値です。

- 承認書の表示時刻は09:58:00、配備の観測は10:00:00、署名済み承認書を保管側が観測したのは10:03:00です。
- 観測に使う時計にはそれぞれ最大で前後1秒の誤差があります。両端を含み、時計同士のずれ方は不明です。
- 各行とも原本を残し、その行の観測だけを追加します。追加の観測者は信頼でき、署名を含む対象を正確に識別できると仮定します。
  追加分は仮定上の記録で、署名も独立した観測元もありません。

| Additional observation / 追加観測 | UTC | Approval known to exist by / 承認書の存在を示せる時刻の上限 | Strictly earlier? / 厳密に先と言えるか |
| --- | --- | --- | --- |
| None / なし | — | | |
| Signed approval / 署名済み承認書 | 09:59:57 | | |
| Signed approval / 署名済み承認書 | 09:59:58 | | |
| Signed approval / 署名済み承認書 | 09:59:59 | | |
| Signed release manifest / 署名済みリリースマニフェスト | 09:59:57 | | |

For each row, find the earliest time by which the signed approval must have existed.
Compare that bound with the earliest possible deployment observation. Could both sightings fall at the
same instant? What evidence would you need to establish that the deployment gate used this approval?

各行で、承認書の存在を示せる最も早い上限と、配備を観測し得た最も早い時刻を比較してください。
同時だった可能性はありますか。配備時にこの承認書を使って判定したことを確かめるには、何が必要でしょうか。

Record the fields used, your assumptions, remaining gaps and any help you received. Distinguish
reading supplied records, running the tests and collecting your own observations.
Keep responses private. Any quotation, attribution, anonymous summary or use as external
verification requires prior written agreement on wording, attribution and venue.

使用した項目、前提、未確認点、受けた補助を残し、資料の確認、テストの実行、独自の観測を区別してください。
回答は非公開です。引用、氏名の記載、匿名の要約、外部検証としての利用には、文面・表記・掲載先について事前に本人の書面同意が必要です。

[Compare with VSO’s results / VSOの結果と比較する](first-party-results.md#observation-order)
