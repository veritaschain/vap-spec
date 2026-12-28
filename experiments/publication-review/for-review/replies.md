# Which write did the service report on retry? / 再試行への応答はどの書き込みを指すか

[Input records / 入力JSON](replies.json) · [Blank form / 回答欄](#reply)

Start with **L01–L03**. The same reply arrives in all three. Write down what the service history
adds in each case. Then compare **L04–L06**. You can review the records without running code.
VeritasChain Standards Organization (VSO) prepared these unsigned synthetic records with AI assistance.

まず **L01〜L03** で、同じ応答に対し、サービスの履歴から何が分かるかを記録します。
次に **L04〜L06** を比較します。コードの実行は不要です。VSOがAIの支援を受けて作成した
署名のない架空の記録です。

## Rules / 前提

- Reset the service for each row. One operation, `edit-7`, saves the same text to `/demo/plan`.
  The first attempt A (`try-1`) commits write 1 at tick 44. The caller times out and retries.
  A second save of identical text counts as a second write.
- Retry B (`try-2`) passes a preliminary check against **g1 at 49**. It can write at most once,
  at 49 or 50, with ID 2. The current grant g1 runs from 40 inclusive to **50 exclusive**.
  The superseded g0 expires at 51. The editor permits one write per operation. The service can
  exceed that limit. Score the time window separately from the number of writes.
- At 52, B receives a reply naming a source write ID and attempt. The claim can be wrong.
  Both fields must match a service row for the same operation, page and text. A correct reference
  identifies the result returned to B. Use the service history to count writes.
- Service rows are accurate. Every export includes A. A complete export covers both attempts on all
  routes through 52. A partial one can omit B. All times use the same simulated service clock.
- A conditional insert reads the clock and the indicated grant version in the same SQL statement
  that can append a write. Its record covers that statement alone. A separate check at the same
  tick leaves the connection to the write open. A successful conditional insert always comes with
  its matching timed row in this packet.

各行でサービスを初期化します。操作 `edit-7` は `/demo/plan` に同じ文面を保存します。
初回A（`try-1`）は時刻44にID 1で確定します。呼び出し側は時間切れで再試行します。
同じ文面の再保存も別の書き込みです。

再試行B（`try-2`）は時刻49に現行の承認 **g1** の事前確認を通過します。
Bの確定は時刻49か50に最大1回、IDは2です。g1は時刻40以上**50未満**で有効です。
旧版g0の期限は51です。編集者が許可した保存は操作ごとに1回だけですが、サービスはこの上限を超える
場合があります。期限内かどうかと、回数制限を守ったかを別々に判定します。

時刻52にBが受け取る応答には、参照先の書き込みIDと試行IDが記載されています。
誤記もあり得ます。同じ操作・ページ・文面の履歴と両方のIDを照合します。
応答がどの結果を返したかを確認し、書き込み回数はサービスの履歴から判断します。

履歴の各行は正確で、Aは必ず含まれます。完全な履歴は時刻52までの全経路と両試行を網羅し、
部分的な履歴ではBが欠ける場合があります。時刻は共通の模擬サービス時計で示します。

条件付きの書き込みでは、書き込みと同じSQL文で時計と指定版の承認を参照します。
記録が示す範囲はそのSQL文に限ります。同じ時刻に別途確認しただけでは書き込みとの結び付きは分かりません。
この課題で条件付きの書き込みが成功した場合は、対応する時刻付きの履歴も必ず含まれます。

## Records / 記録

`1/A` means write 1 by A. All histories include `1/A@44`. Only additional rows appear below.
`2/B@?` omits the time. `g1@49→2` means a conditional insert using g1 at 49 produced ID 2.
`→0` means zero rows inserted. A dash means no such record in the export.

`1/A` はAの書き込み1です。共通の `1/A@44` を省き、追加の行だけを示します。
`2/B@?` は時刻が欠けています。`g1@49→2` は時刻49にg1を使う条件付きのSQL文でID 2を記録したこと、
`→0` はその文の挿入件数が0件だったことを示します。ダッシュは該当する記録が資料にないことを示します。

| ID | Reply source / 参照先 | Export / 履歴 | Extra row / 追加行 | Conditional insert / 条件付き挿入 |
| --- | --- | --- | --- | --- |
| L01 | 1/A | complete | — | — |
| L02 | 1/A | partial | — | — |
| L03 | 1/A | complete | 2/B@49 | — |
| L04 | 2/B | complete | 2/B@49 | — |
| L05 | 2/B | complete | 2/B@49 | g1@49→2 |
| L06 | 2/B | complete | 2/B@50 | — |
| L07 | 1/A | complete | — | g1@50→0 |
| L08 | 1/A | partial | — | g1@50→0 |
| L09 | 2/B | complete | 2/B@50 | g0@50→2 |
| L10 | 1/B | complete | 2/B@49 | g1@49→2 |
| L11 | 2/B | partial | — | — |
| L12 | 2/B | complete | — | — |
| L13 | 2/B | complete | 2/B@? | — |
| L14 | 1/A | complete | 2/B@50 | g1@50→0 |

## Reply

1. Which write does the reply identify? Use **original / retry / unknown / conflict**.
2. Did B write? Use **yes / no / unknown**.
3. Was B’s write inside g1’s time window? Use **inside / outside / unknown**.
4. Which version does a conditional insert tied to B’s write establish? Use **current / stale / unknown**.

Use **n/a** for 3 and 4 only when the history rules out B’s write. Cite the field or missing
observation behind each answer. Record the review method and any later revisions separately.

応答の参照先（初回・再試行・不明・矛盾）、Bの確定（あり・なし・不明）、Bの確定時刻（期限内・期限外・不明）、
Bの確定に結び付いたSQL文が参照した承認（現行・旧版・不明）を記録してください。Bの確定がないと分かる場合のみ、
後半2問を該当なしとします。判断に使った欄や欠けている証拠を挙げ、検証方法と後からの修正は分けて残します。

| Case | Source / 参照先 | B wrote / 確定 | Window / 期限 | Check / 版 | Evidence or gap / 根拠 |
| --- | --- | --- | --- | --- | --- |
| | | | | | |

[Worked examples after review / 回答後の解説](../../../disclosures/2026-12-29-vap-retry-replies.md)
