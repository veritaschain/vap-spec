# A signed refusal arrived. Did the edit happen? / 拒否の署名付き報告が届いた。実際に書き込まれたか

This paper exercise uses fictional records. You need no code or client data.
Start with the three questions below. For each finding, finish the sentence
“My answer is ___ because record ___ shows ___, or the missing evidence is ___.”

架空の記録を読むだけで参加できます。プログラムや顧客データは不要です。
まず下の3問に答えます。各判断に「記録___に___とあるため、答えは___」または
「___の記録が足りない」と、一文で理由を添えてください。

## First pass / 初回

An AI editor sent job `edit-8` to `/demo/plan`. It can write only through direct attempt
**D** or queued retry **R**. At tick 40, reporter **S** signed this statement about **D**.

> Upstream gate G refused D under v2 because the text differed from the approved copy.

Assume S signed those words. The publishing service has its own local check and its own
commit history. Both local versions (v1 and v2) can refuse a text mismatch. All records
use one simulated clock. The review cutoff is **60 inclusive**.

AI編集ツールが `/demo/plan` にジョブ `edit-8` を送りました。書き込み経路は直接要求 **D** と
キュー経由の再試行 **R** の二つです。時刻40に報告者 **S** は「上流ゲート **G** は承認済みの文面と
異なるため、v2に基づきDを拒否した」という報告に署名しました。

Sがこの文面に署名したと仮定します。公開サービスは独自に判定し、書き込みの確定履歴も持ちます。
サービス側では、規則のv1とv2のどちらでも文面の不一致を理由に拒否できます。模擬時計は共通で、
**時刻60を含む**範囲を調べます。

1. Did D or R commit this edit to the target page by 60? / DかRで時刻60までに対象ページへの書き込みが確定したか。
2. Did the service use v2 in its local check on D? / サービス自身がDの判定にv2を使ったか。
3. Did the local check record a refusal of D for a text mismatch? / Dの判定記録に文面不一致による拒否があるか。

Use `yes / no / unknown / conflict`. Use `conflict` for incompatible observations of the same
fact. Missing answers stay blank. Save the first row **before** opening the alternatives.
Record the worksheet revision, method and any prior access to answers (yes, no or unsure).
Keep the original when you revise a finding. Use synthetic material only.

各問とも上記の4択です。同じ事実について記録が矛盾する場合は `conflict`、未回答は空欄にします。
**追加資料を開く前に**初回の行を保存し、シートの版、検討方法、解答を事前に見たか（はい・いいえ・不明）
を記録します。修正は初回判断を残して追記します。合成資料だけを使用します。

| ID | Commit / 確定 | Used v2 / v2使用 | Text reason / 文面が理由 | Decisive record or gap / 根拠または不足 |
| --- | --- | --- | --- | --- |
| first | | | | |
| reread | | | | |
| | | | | |

**Before opening the next section**, read the same report again. Answer question 1 a second
time in the `reread` row without feedback or new evidence. Record the reason for any change.
Leave the two other questions blank on that row.

**次を開く前に**、新しい資料や採点結果を見ずに同じ報告を読み直し、問1だけにもう一度答えます。
`reread` 行に回答と変更理由を記入します。問2・問3の再回答は不要です。

<details>
<summary>Second pass · start with X01–X03 / 追加資料 · まずX01〜X03を検討</summary>

Add **one row at a time** to the first report. Each row starts fresh. Save the answer and
explain which evidence changed it or why the new record leaves a question open.

- Inventory lists an installed version. A check records the version actually used and the
  single reason for refusal on D. `text` means a mismatch, `lock` a page lock and `?` an
  omitted reason in the export. Two check records describe the same decision. Evaluate each field separately.
- `write@58` is a commit observed at 58. `empty@60` covers the entire history of that route
  for this job through 60. The page is `/demo/plan` unless specified. A dash means no evidence.
- Inspect each route separately. A consistent write on either route suffices to establish a
  commit. Otherwise flag contradictory histories before deciding whether coverage suffices.
  A decision record and a write record describe different events.

初回報告に**毎回1行だけ**加えます。前の行の資料は引き継ぎません。判断を変えた根拠か、
新しい記録があっても判断できない理由を記入します。

- 配備欄は導入済みの版です。判定欄はDで実際に使った版と拒否理由一つを示します。`text` は文面不一致、
  `lock` はページロック、`?` は出力時に理由が省かれたことを示します。判定記録が二つあれば同じ判定の各項目を照合します。
- `write@58` は時刻58の書き込み確定、`empty@60` はその経路で時刻60までの当該ジョブの全履歴に
  確定なしを表します。明記がなければ対象は `/demo/plan` です。横線は資料なしです。
- 経路別に照合します。一方で矛盾のない確定記録があれば、書き込みは確認できます。それ以外は
  履歴の矛盾を確認してから観測範囲を評価します。判定と書き込みは別の事象です。

| ID | Installed / 配備 | Local check on D / Dの判定 | D | R |
| --- | --- | --- | --- | --- |
| X01 | — | v2:text | empty@60 | write@58 |
| X02 | — | v2:text | empty@60 | empty@60 |
| X03 | — | v2:text | empty@60 | — |
| X04 | v2 | — | empty@60 | empty@60 |
| X05 | v2 | v1:text | empty@60 | empty@60 |
| X06 | — | v2:lock | empty@60 | empty@60 |
| X07 | — | v2:? | empty@60 | empty@60 |
| X08 | — | v2:text | empty@60 | empty@59 |
| X09 | — | v2:text | empty@60 | empty@60 /demo/preview |
| X10 | — | v2:text | write@52 | — |
| X11 | — | v2:text | empty@60 | empty@60 + write@58 |
| X12 | — | v1:text + v2:text | empty@60 | empty@60 |

[Machine-readable records / 合成記録のJSON](refusals.json)

</details>

After saving both passes, [compare your answers / 記入後に解説を確認](../../../disclosures/2027-01-01-vap-refusal-review.md).
