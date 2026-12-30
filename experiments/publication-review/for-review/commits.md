# Did the edit commit in time? / 編集の確定は期限に間に合ったか

[Blank form / 回答欄](#reply) · [Full JSON with supplements / 追加資料を含むJSON](commits.json)

**Try C01–C03 first.** An AI agent retries a page edit. The conditional insert succeeds
one tick before permission ends. What can an editor establish about the transaction?

**まずC01〜C03を試してください。** AIエージェントがページの編集を再試行しました。
承認期限の直前に条件付きの挿入が成功しています。編集者は確定についてどこまで判断できるでしょうか。

## Rules / 前提

- Reset the page for each case. The first attempt had no effect. Only `try-2` can write,
  once, for operation `edit-7`, page `/demo/plan` and the exact text
  “The sample plan includes 5 exports per week.” Grant `g1` covers that edit during **[40, 50)**.
- At tick 49 the service checks g1 in an INSERT inside an open transaction. It stages one row.
  The row ID 1 (`commit_id` in the reference) is provisional. The transaction commits or rolls
  back at 49 or 50. Judge the window at commit. All records use the same simulated clock.
- Each available read covers **all** committed rows from reset through the stated observation.
  Rows cannot disappear. `1` means a matching row, `[]` means empty and `—` means no record supplied.
  The initial insert record does not report how the transaction ended.

各ケースは独立です。初回に書き込みはなく、操作 `edit-7` の再試行 `try-2` だけが、上記の文面を
`/demo/plan` に最大1回保存できます。承認 `g1` の有効期間は**時刻40以上50未満**です。

時刻49にトランザクション内のINSERTがg1を確認し、1行を仮に追加しました。
この時点の行ID 1（参照情報の `commit_id`）は仮の番号です。時刻49か50に確定または取り消します。
共通の模擬時計を使い、確定時点で期限を判定します。

各読み取りは初期化から観測時点までの全確定履歴で、行の削除はありません。
`1` は対象と一致する行、`[]` は空の履歴、`—` は資料なしを示します。挿入記録だけでは結末は分かりません。

## First pass / 初回

Save your findings using only the common insert record and this table. Leave the supplement closed.
共通の挿入記録と次の表だけを使い、追加資料を開く前に初回の判断を保存してください。

| ID | Read at 51 / 時刻51の履歴 |
| --- | --- |
| C01 | 1 |
| C02 | 1 |
| C03 | 1 |
| C04 | 1 |
| C05 | [] |
| C06 | — |
| C07 | — |
| C08 | 1 |
| C09 | [] |
| C10 | — |

## Reply

1. Did the retry commit? / 再試行は確定したか。 `yes / no / unknown`
2. Did the grant cover the commit time? / 確定は有効期間内か。 `inside / outside / unknown / n/a`
   Use `n/a` only when the records rule out a commit. / 確定がなかったと分かる場合だけ `n/a`。
3. Is there a record of a final grant check linked to completion? Give its action or `unknown`.
   / 処理の終了に結び付いた最終確認の記録はあるか。 `commit / rollback / unknown`

| ID | Pass / 回 | Commit / 確定 | Window / 期限 | Final check / 最終確認 | Decisive record or gap / 根拠・不足 |
| --- | --- | --- | --- | --- | --- |
| | 1 | | | | |
| | 2 | | | | |

<details>
<summary>Second pass · open after saving the first answer / 追加資料 · 初回の回答を保存してから開く</summary>

Keep the first table. Add these records and write a second answer even if nothing changed.

- **End of 49** is a saved read after all tick-49 work and before any tick-50 work.
- **52** is a fresh read one tick after the first packet's observation.
- **Final check** is a service record linking the same target, grant version, clock check and
  terminal action in a single simulated step. The clock and grant stay fixed during that step.
  An absent record leaves open whether the service checked again.

最初の表に次の資料を加えます。判断が変わらない場合も、初回を残して2回目の回答を記入してください。

- **49の末尾**は時刻49の処理がすべて終わり、時刻50の処理が始まる前に保存した履歴です。
- **52**は初回の観測より1時刻後に読み直した履歴です。
- **最終確認**は同じ対象について、承認の版、確認時刻、確定または取り消しを結び付けたサービスの記録です。
  この模擬手順の間、時計と承認は変わりません。記録が欠けている場合、再確認の有無は分かりません。

| ID | End of 49 / 49の末尾 | Read at 52 / 時刻52 | Final check / 最終確認 |
| --- | --- | --- | --- |
| C01 | 1 | — | — |
| C02 | [] | — | — |
| C03 | — | 1 | — |
| C04 | — | 1 | — |
| C05 | [] | — | — |
| C06 | [] | — | — |
| C07 | 1 | — | — |
| C08 | — | — | g1@49 commit |
| C09 | — | — | g1@50 rollback |
| C10 | — | [] | — |

</details>

Score the reasoning separately from the conclusion. Which field changed your answer or left
it open? Record whether you reviewed the sheet, ran the supplied code or used your own method.
Share only synthetic observations.

結論と根拠を別々に評価します。判断を変えた、または保留した理由を記録してください。
シートの読解、付属コードの実行、独自の方法を区別し、共有は合成例の範囲に限ってください。

VSO prepared these unsigned synthetic cases with AI assistance. / VSOがAIの支援を受けて作成した署名なしの合成例です。

[Worked comparison after review / 回答後の解説](../../../disclosures/2026-12-30-vap-commit-window.md)
