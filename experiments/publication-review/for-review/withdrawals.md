# Was approval still valid when the retry wrote? / 再試行の確定時に承認は有効だったか

[Input JSON / 入力記録](withdrawals.json) · [Reply form / 回答欄](#reply)

Start with **V01 and V02**. Then compare **V04 and V05**. Save a finding at tick 25 before
using anything received later. No code is needed. VeritasChain Standards Organization (VSO)
prepared these unsigned, fictional records with AI assistance.

まず **V01とV02**、次に **V04とV05** を比べます。時刻25までに届いた資料だけで最初の判断を残してから、
後着の資料を扱います。コードの実行は不要です。VSOがAIの支援を受けて作成した署名のない架空の記録です。

## Timeline / 時系列

Each row starts a new job. One approval `g6` covers both attempts of edit `notice-6` on `/hours`.
Each attempt may write once under the same grant.
The sign reads “Doors open at noon.” before and after. Saving identical text counts as a write.

- **18** — Approval begins. It expires at **30**, exclusively. An earlier withdrawal takes effect
  at its stated integer tick. There is no reinstatement. Everyone uses one exact clock.
- **19** — The first attempt `F` can write once. The caller times out and retries.
- **20** — The service accepts retry `R`. The grant is known to be active at this point.
- **22** — The gate records its decision for R. The gate may err. Its record alone establishes
  neither the grant's state nor the outcome. The service can write despite a refusal.
- **24** — R can write once. Permission is required at this instant. No other writes are possible.
- **25** — The reviewer has the gate record and service export. A complete export covers both
  attempts on all routes through 25. A partial one may omit writes. Each listed write is accurate.
- **28** — Reassess the same events with any additional registry evidence. Preserve the first finding.

各行は独立です。操作 `notice-6` の初回と再試行は、同じ承認 `g6` で `/hours` を更新します。
同じ承認で各試行は最大1回確定できます。
前後の表示はどちらも “Doors open at noon.”（正午開場）です。同じ文面の保存も1回と数えます。

- **18**　承認開始。時刻30に失効します。それより早く撤回した場合、撤回時刻を含めて以降は無効です。
  再付与はなく、共通の時計で整数時刻を正確に記録します。
- **19**　初回 `F` の書き込み確定はこの時点で最大1回。呼び出し側は時間切れで再試行します。
- **20**　サービスが再試行 `R` を受理。この時点の承認は有効と分かっています。
- **22**　ゲートがRの許可または拒否を記録。誤判定や拒否後の確定もあり得るため、これだけでは承認状態も実行結果も確定できません。
- **24**　Rの書き込み確定はこの時点で最大1回。ここで承認が有効である必要があります。他に書き込みはありません。
- **25**　検証者がゲート記録とサービスの履歴を入手。`complete` は時刻25までの全経路・両試行を網羅します。
  `partial` は漏れがあり得ます。記載された確定記録は正確とします。
- **28**　初回の判断を保存し、後から得た台帳資料を加えて同じ事象を再評価します。

## Records / 記録

Read `A22@25` as “active at 22, evidence received by the reviewer at 25”.
`I` means inactive at the observation time. `W` gives the exact time withdrawal took effect.
Use all available notices together. Evidence arrival says nothing about what the gate consulted.
A dash means the export lists no writes.

`A22@25` は時刻22に有効だった証拠が時刻25に検証者に到着したことを示します。`I` は観測時点で無効、
`W` は撤回の発効時刻です。届いた資料すべてを照合してください。検証者への到着時刻からゲートの参照内容は分かりません。
「—」は履歴に確定記録がないことを示します。

| ID | Registry / 台帳 | Gate at 22 / 判断 | Export / 履歴 | Writes / 確定 |
| --- | --- | --- | --- | --- |
| V01 | W25@25 | allow | complete | R |
| V02 | W24@25 | allow | complete | R |
| V03 | W23@25 | allow | complete | R |
| V04 | A22@25, W23@28 | allow | complete | R |
| V05 | A22@25, I26@28 | allow | complete | R |
| V06 | A22@25, A24@28 | allow | complete | R |
| V07 | W21@25 | refuse | complete | — |
| V08 | W21@25 | refuse | partial | — |
| V09 | W21@25 | refuse | complete | F |
| V10 | W21@25 | refuse | complete | R |
| V11 | W21@25 | allow | complete | R |
| V12 | A24@25, W23@28 | allow | complete | R |

## Reply

For each cutoff, assess the grant at 22 and at 24. Did R commit? Did R commit outside the grant?
Use `active / inactive / unknown / conflict` for the grant and `yes / no / unknown / conflict` for the two
write questions. Use `unknown` when compatible histories disagree and `conflict` when none fits the
relevant evidence. If no single timeline fits all registry records, mark both grant columns as conflicting.
Preserve findings supported by other records. Cite the decisive field or gap.

各締切で、時刻22と24の承認状態、Rの確定の有無、Rによる許可外の確定の有無を判断します。
承認は有効・無効・不明・矛盾、確定については「はい・いいえ・不明・矛盾」で回答します。
整合する経緯が複数あり結論が分かれる場合は不明、該当する証拠を同時に満たせない場合は矛盾とします。
全台帳資料を満たす経緯がなければ承認の両列を矛盾とし、
他の記録から独立に判断できることは残します。根拠か不足する記録も添えてください。

| ID | As of / 締切 | Grant at 22 / 承認 | Grant at 24 / 承認 | R committed / 確定 | R outside / 許可外 | Why / 根拠 |
| --- | --- | --- | --- | --- | --- | --- |
|     | 25 | | | | | |
|     | 28 | | | | | |

[Worked comparison after review / 回答後の解説](../../../disclosures/2026-12-29-vap-withdrawal-review.md)
