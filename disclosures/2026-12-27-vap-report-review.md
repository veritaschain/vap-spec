# When should a reviewer count both rows?

**27 December 2026** · [日本語](#日本語) · [Review scope](#review-scope)

Two rows with the same identifier can document **one delivery**. In a daily report,
a repeated identifier can itself be **a finding**. These fictional examples illustrate
two questions for a reviewer using the Verifiable AI Provenance Framework (VAP).

## Was the package delivered twice?

A provider finishes its local checks at 09:00. An authenticated record documents
delivery at 09:07. At 09:12 a reviewer receives another copy of that record.
The event ID, handoff and authenticated content all match.
The recipient checks one file against the package root and gets a match.

| Question | What the record supports |
| --- | --- |
| When did the provider finish? | Its local work ended at 09:00. Keep the start of that work separate from dispatch of the finished package. |
| How many deliveries does the evidence support? | One. Keep the 09:12 observation and link it to the 09:07 event. |
| What did the recipient check? | One file matched the committed root. An [independent inventory](2026-12-21-vap-evidence-checks.md#what-should-one-audit-row-show) would be needed to check source completeness. |
| Did the recipient accept the package? | The records show neither acceptance nor refusal. |
| Did the provider work again? | The repeated record supplies no evidence of a new execution. With the same work and elapsed time, the measured rate stays the same. |

If the agreed milestone is delivery, the 09:07 record meets it. If the milestone
requires a recipient acknowledgement, that evidence is still missing. Neither
milestone by itself establishes a decision to accept the contents.

**Change one fact.** If the same scoped ID now identifies different authenticated
content, flag a conflict and preserve both versions. Counting another delivery
would leave the conflict unresolved. A new execution would need its own record.

## Can an editor recover every correction?

Suppose a daily report must include one row per depot. An independent roster lists
East and West. The source log shows that East closed at 17:00. The report contains
two East rows, one showing 17:00 and the other 18:00.

| Check | Finding | What the editor needs |
| --- | --- | --- |
| Membership | East appears twice, West is missing. | Keep one East row. Restore West from its own source record. |
| Content | The second East row gives the wrong closing time. | Retain 17:00 for East. Do not use the extra East row to infer a time for West. |

Count the rows before indexing them by depot. Keep each row’s position so a reviewer
can check both East entries. There is no West value in the report to assess.

A decision to return the report gives the editor no specific instructions.
Save the findings before writing the summary. Then let a separate reader see
only the summary. Compare the corrections the reader can name with the original
findings. Score detection, inclusion in the summary and recovery by the reader
separately. Without a reader, the last step remains unobserved.

## Review scope

On 26–27 December (JST), VeritasChain Standards Organization (VSO) received
two technical messages and sent two replies. One concerned the interpretation of
repeated delivery records. The other concerned how to evaluate a review summary.
VSO proposed the distinctions above. A useful next check would compare the
same summary with and without one correction and see which actions a reader can recover.

These are paper examples. VSO did not test a delivery service, score a pilot
or estimate reliability. The exchanges add no institutional enquiries, pilot proposals
or implementation results to the published counts. They change no VAP or VCP requirement.
VSO prepared this note with AI assistance.

---

## 日本語

### 識別子が同じ行を2回数えるのはどんなときか

**2026年12月27日**　[対応範囲](#対応範囲)

同じ識別子の行が二つあっても、証拠で確認できる配送は**1回**だけかもしれません。
一方、報告書では**行の重複自体が誤り**になることがあります。
VAPを使う検証者が何を数えるかによって判断がどう変わるか、二つの架空の例で考えます。

### パッケージは2回届いたか

事業者は9時に手元の確認作業を終えました。認証済みの記録によると、配送は9時07分です。
9時12分に検証者が同じ記録をもう一度受け取りました。同じ引き渡しの範囲で、
どちらの記録も同じイベントIDと同じ内容を示しています。受取側は1ファイルをパッケージのルートと照合し、一致を確認しました。

| 確認したいこと | 記録から言えること |
| --- | --- |
| 事業者の作業はいつ終わったか | 手元の作業は9時に完了しました。作業の開始時刻と完成品の発送時刻は分けて記録します。 |
| 配送の証拠は何回分あるか | 1回分です。9時12分に記録を再び受け取った事実を残し、9時07分の配送に結び付けます。 |
| 受取側は何を確認したか | 1ファイルが確定済みのルートと一致しました。対象の全件が含まれるかを確認するには[別に管理した一覧](2026-12-21-vap-evidence-checks.md#監査記録を1行だけ抜き出しても何が分かるか)が必要です。 |
| 受取側は受け入れたか | 受入も拒否も確認できません。 |
| 事業者はもう一度作業したか | 同じ記録の再受信だけでは、追加の実行は確認できません。作業量と経過時間が同じなら、処理速度も変わりません。 |

合意した条件が配送なら、9時07分の記録で条件を満たします。受取側の受領確認が条件なら、その証拠が足りません。
いずれも、それだけでは内容を受け入れたという判断までは確認できません。

**条件を一つ変えます。** 同じ範囲の同じIDに対して認証済みの内容が異なるなら、
矛盾として両方を保存します。配送をもう1回と数えても矛盾は解消しません。
新たな実行を認定するには、その実行の記録が必要です。

### 編集者は修正点をすべて読み取れるか

日報には営業所ごとに1行ずつ載せる決まりです。別に管理する一覧には東と西の2営業所があります。
原記録によると東の閉所時刻は17時です。日報には東の行が二つあり、片方に17時、もう片方に18時とあります。

| 確認項目 | 所見 | 編集者に伝える修正内容 |
| --- | --- | --- |
| 対象と件数 | 東が2行あり、西が抜けています。 | 東を1行にし、西は西の原記録から復元します。 |
| 記載内容 | 東の2行目の閉所時刻が誤っています。 | 東は17時を残します。東の余分な行から西の時刻を推定しません。 |

営業所名をキーにして行をまとめる前に、出現回数を数えます。行の位置を残せば、東の2行をそれぞれ確認できます。
西は行がないので、時刻の正誤を評価できません。

差し戻しの判断だけでは、編集者は何を直すべきか分かりません。
要約を書く前に所見を保存し、別の読み手には要約だけを渡します。
読み手が挙げた修正点と保存済みの所見を照合します。
誤りを検出できたか、要約に修正内容が残ったか、読み手がその修正内容を読み取れたかを別々に評価します。
読み手がいなければ、最後の項目は未確認です。

### 対応範囲

12月26日から27日（日本時間）にかけて、VeritasChain Standards Organization（VSO）は
技術連絡を2通受け、2通返信しました。論点は、同じ配送記録を再び受け取ったときの扱いと、
検証結果の要約を評価する方法です。VSOは上記の区別を提案しました。
次に試せるのは、修正点を一つだけ省いた要約と元の要約を比較し、読み手がどの修正を挙げられるか確かめる方法です。

今回は紙上の例です。配送サービスの試験、試行結果の採点、信頼性の推定は行っていません。
機関向け照会、試行提案、実装結果の公表件数に変更はありません。VAPとVCPの要件にも変更はありません。
VSOがAIの補助を受けてこの記録を作成しました。
