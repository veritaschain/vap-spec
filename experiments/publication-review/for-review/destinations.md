# Which page did the service write to? / 書き込み先はどちらのページか

[Input JSON / 入力データ](destinations.json) · [Answer form / 回答欄](#answer)

**Try D03 and D04 first.** Record one finding per row before reading the worked examples.
VeritasChain Standards Organization (VSO) prepared these unsigned, fictional records with AI assistance.
They reuse the text of [copy K](revisions.json). Each D case starts a new job, separate from the R cases.

**まずD03とD04を比較します。** 解説を読む前に、各行についてご自身の判断を記録してください。
VSOがAIの支援を受けて作成した署名のない架空の記録です。[要約K](revisions.json)の文面だけを使います。
Dの各例は独立したジョブで、Rの事例とは別です。

## Rules / 判定条件

- The editor grants permission to write K to **preview** only, from tick 9 up to but excluding tick 12.
  The grant stays unchanged. Evaluate it at the time of the write on a single exact clock.
- The caller sends K to the alias `bulletin`, times out and retries. The service may resolve that alias to
  `preview` or `live` on each attempt. The first attempt **F** can commit once at tick 10 or do nothing.
  The retry **R** can commit once at tick 12 or do nothing. Those are the only attempts for this job.
- The live page already showed “The limit is 10 units.” at tick 8. A separate observation at tick 13
  shows the same text. Even a write of identical text creates a new commit.
- Each service row gives **commit ID / attempt / effective destination**. A stable ID identifies one
  write across both routes. Repeated rows can describe that same write. `?` means missing (`null` in JSON).
  A complete export covers both attempts on both routes through tick 13. A partial export can omit writes.
  Take the declared coverage and the supplied values as given. Flag incompatible records for investigation.

- 編集者が許可したのは、時刻9以上12未満に要約Kを**プレビュー用ページ**へ書き込むことだけです。
  許可条件は変わりません。時刻は共通の時計で正確に分かり、書き込みが確定した時点で判定します。
- 呼び出し側は宛先 `bulletin` にKを送り、応答がないため再試行します。処理側が実際に使う宛先は試行ごとに
  `preview`（プレビュー用）か `live`（公開用）のいずれかです。初回 **F** は時刻10、再試行 **R** は時刻12に、
  それぞれ最大1回だけ書き込みが確定します。このジョブには他の試行はありません。
- 公開ページには時刻8の時点で「上限は10単位です」とあり、時刻13に別途確認した文面も同じです。
  同じ文面を書き込んでも、新たな確定記録が残ります。
- 処理側の記録は **確定ID / 試行 / 実際の宛先** の順です。両経路を通じ、同じIDは同じ1件を指します。
  `?` は未記録です。完全な出力は時刻13までの両試行・両経路の書き込みをすべて含み、一部の出力には抜けがあり得ます。
  観測範囲と記載値は所与とし、両立しない記録には印を付けます。

| ID | Coverage / 範囲 | Service rows / 処理側の記録 |
| --- | --- | --- |
| D01 | complete | — |
| D02 | partial | — |
| D03 | complete | c1/F/preview |
| D04 | complete | c1/F/live |
| D05 | complete | c1/R/preview |
| D06 | complete | c1/?/preview |
| D07 | complete | c1/?/live |
| D08 | partial | c1/F/preview |
| D09 | complete | c1/F/preview, c1/F/preview |
| D10 | complete | c1/?/preview, c2/?/preview |
| D11 | complete | c1/R/? |
| D12 | complete | c1/F/preview, c1/F/live |

## Answer

List every possible write count for this job. Then answer three questions. Did any write reach the live page?
Did the retry commit? Did any write fall outside the grant? Use `yes` if all compatible histories support a claim,
`no` if all rule it out and `unknown` if they disagree. If no history fits, use `conflict` for the entire row.

このジョブで確定し得る件数をすべて挙げ、①公開ページへ書いたか、②再試行で書いたか、③許可の範囲外の書き込みが
あったかを答えてください。記録と両立する経緯がすべて肯定なら `yes`、すべて否定なら `no`、両方あり得るなら
`unknown` です。両立する経緯が一つもなければ、その行全体を `conflict` とします。

```text
ID | count | live | retry | outside | decisive field or missing fact / 根拠または不足情報
   |       |      |       |         |
```

For a finding of `unknown`, describe two histories that fit. What record would distinguish them?
Save the case ID, repository revision, method and any prior access to the answers with your notes.
No personal data or submission is needed. Publication requires separate agreement.

`unknown` なら、両立する経緯を二通りと、区別に必要な記録を挙げてください。
事例番号・リポジトリの版・確認方法・解説を先に見たかを手元に残します。個人情報の記入や提出は不要です。
結果の公表には別途合意が必要です。

[Compare with VSO / VSOの結果と比較する](../../../disclosures/2026-12-29-vap-publication-review.md#results)
