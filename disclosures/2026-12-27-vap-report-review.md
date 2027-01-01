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

## Can a correct rate hide a missing event?

On **1 January 2027** (JST), VSO recalculated the sum and rate in
a published example and reported that both figures agreed. VSO used
the published counts and duration. It did not replay the underlying trace.

Consider a separate example. A recorder logs **20** calls in **4**
seconds. The arithmetic gives **5** recorded calls per second.
If an independent record shows that a required call was omitted before
the recorder sealed the log, the completeness check fails. Without a
source for that comparison, leave the check blocked. In either case,
withhold a rate for the full execution.

If the same authenticated record arrives twice, count one execution.
Preserve conflicting content under the same identifier
for review. Count a fresh run with its own evidence in its own time
window. Check authority to start the run, delivery, verification,
acceptance and settlement separately.

## Which record tells us what the trace should contain?

On **1 January 2027** (JST), a follow-up described a plan to require
an independent record of expected events. The contributor also
reported local tests with synthetic data. VSO has not replayed the
underlying trace.

For the example above, identify the source that defines the required
events for this execution. A second total from the same recorder
cannot reveal a call the recorder missed. If the trace contains an
unknown operation type or the full time window has zero or negative
duration, retain the observations and withhold the rate. Record why
the rate is unavailable separately from the coverage finding.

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

**Same total, two findings.** In a local check, VeritasChain Standards Organization (VSO)
expected `[A, B, C]` and observed `[A, B, B]`. Both lists have three entries.
B appears twice at positions `[1, 2]`, counting from zero. C is missing, so its
list of positions is `[]`. Check the content of each B row separately. There is
no C row to assess.

A decision to return the report gives the editor no specific instructions.
Save the findings before writing the summary. Then let a separate reader see
only the summary. Compare the corrections the reader can name with the original
findings. Score detection, inclusion in the summary and recovery by the reader
separately. Without a reader, the last step remains unobserved.

**Where did the correction first appear?** Suppose the saved findings mention
only the extra East row and the missing West row. The summary adds that East
closed at 17:00. A reader who identifies 17:00 has recovered the correct time.
Credit the reader, verify the time against the source and mark the summary as
the first review document to give the correction. Leave the saved findings
unchanged. They provide no evidence that the inspection caught the time error.

## Did the summary omit a correction?

The reader says nothing about restoring West. Did the writer leave that correction out?
To find out, check the complete summary the writer saved. To assess what the reader
could recover, compare the reader’s answer with the copy they received. Keep both versions.

In the revised procedure, each judgment about the summary points to the saved
message and records the exact passages that support it, when available.
This lets a reviewer check whether the wording conveys only part of a correction
or contradicts it.

VSO exported synthetic scores from JSON to CSV and read them back. Two cases
show why the status matters.

| What the reviewer could check | Status | Excerpts in JSON | Excerpts in CSV |
| --- | --- | --- | --- |
| The full summary was checked. It omits the correction. | `ABSENT` | `[]` | `[]` |
| No text was available to assess. | `UNKNOWN` | `null` | Empty cell |

The first record retained its reference to the complete summary. An empty cell
alone cannot establish an omission. If only part of the text survives, preserve
any relevant passages and mark the overall judgment `UNKNOWN`.

## Review scope

On 26–27 December (JST), VSO received six technical messages and sent six
replies. One exchange concerned repeated delivery records. Five concerned
report review. Earlier feedback supported separate scores for detection,
reporting and reader recovery. VSO proposed recording where each correction
first appeared and confirmed that the revised procedure preserves evidence
for each judgment.

### Who checks the rows and scores the records?

VSO agreed to check the expected identifiers against the rows in their original
order and to score the records independently after the answer key is opened.
These are separate tasks in the proposed four-case exercise.

1. **Before opening the key**, preserve the inspection findings, final summary,
   copy received and independent reader’s answers for each of the four cases.
2. **After opening the key**, each reviewer saves their scores before comparing
   them. That way, a later agreement cannot hide an initial disagreement.

### What does each participant receive?

The coordinator agreed to prepare the records for the row check, manage the
separate AI sessions and recruit a reader who has seen neither the cases nor
the study design. Both reviewers agreed to save their scores before discussing them.

| Task | Input for that task |
| --- | --- |
| Check the rows | VSO gets the expected identifiers and the original row sequence. The key stays sealed. |
| Review content and write summaries | Each AI session receives only the material assigned to its task. |
| Read the summaries | The independent reader gets only the delivered copies and neutral instructions. |

VSO acknowledged the plan and is waiting for the coordinator’s confirmation
and the row data. Reader selection and the start of the exercise remain unconfirmed.

A useful next check would start with a summary that includes every recorded
correction. Make two independent changes to that baseline, omitting one
correction in one version and adding a new correction in the other. Compare
each version with the baseline to isolate the effect on the reader’s response.

VSO used synthetic data for both local checks. VSO did not run or score the
four cases, test a delivery service or estimate reliability. The published counts
of institutional enquiries, pilot proposals and implementation results remain
unchanged. VAP and VCP requirements also remain unchanged.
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

### 計算が正しくても記録に漏れはあるか

**2027年1月1日**（日本時間）、VSOは公開例の操作回数と経過時間から合計と毎秒の回数を
再計算し、両方が記載値と一致したと回答した。元の実行記録の再生は行っていない。

別の例を考える。**4秒**間に**20回**の呼び出しを記録した場合、記録上は毎秒**5回**になる。
記録の確定前に必須の呼び出しが抜けたと独立の資料から分かれば、完全性の検査は不合格となる。
照合元の資料がなければ検査を保留する。どちらの場合も実行全体の毎秒の回数は確定できない。

同じ認証済みの実行記録を再度取り込んでも、実行は一度だけ数える。同じ識別子で内容が
食い違えば両方を残し、調査する。別の実行を示す証拠があれば、その実行の時間枠で計測する。
実行開始の権限、配送、検証、受入、決済はそれぞれ個別に確認する。

### 実行記録に何が含まれるべきかをどう確かめるか

**2027年1月1日**（日本時間）の続報で、必要な事象を独立した資料で示すことを要件にする案が
示された。提案者は合成データを使った手元での試験も報告した。VSOは元の実行記録を再生していない。

上の例では、この実行に必要な事象をどの資料が定めているかを確認する。
同じ記録装置の出力から合計を計算し直しても、その装置が取りこぼした呼び出しは見つからない。
種類が不明な操作がある場合や、計測区間全体の長さがゼロ以下の場合は、観測結果を残し、
毎秒の回数の提示は控える。その理由は、必要な事象をすべて記録したかどうかの判定とは別に残す。

### 編集者は修正点をすべて読み取れるか

日報には営業所ごとに1行ずつ載せる決まりです。別に管理する一覧には東と西の2営業所があります。
原記録によると東の閉所時刻は17時です。日報には東の行が二つあり、片方に17時、もう片方に18時とあります。

| 確認項目 | 所見 | 編集者に伝える修正内容 |
| --- | --- | --- |
| 対象と件数 | 東が2行あり、西が抜けています。 | 東を1行にし、西は西の原記録から復元します。 |
| 記載内容 | 東の2行目の閉所時刻が誤っています。 | 東は17時を残します。東の余分な行から西の時刻を推定しません。 |

営業所名をキーにして行をまとめる前に、出現回数を数えます。行の位置を残せば、東の2行をそれぞれ確認できます。
西は行がないので、時刻の正誤を評価できません。

**総数が同じでも誤りは2件あります。** VeritasChain Standards Organization（VSO）が手元で試した例では、
一覧の `[A, B, C]` に対して実際の記録は `[A, B, B]` でした。どちらも3件です。
位置を0から数えると、Bは `[1, 2]` の2か所にあり、Cは0件で位置の一覧は `[]` です。Bの2行はそれぞれ内容を確認します。
Cは行がないので内容を評価できません。

差し戻しの判断だけでは、編集者は何を直すべきか分かりません。
要約を書く前に所見を保存し、別の読み手には要約だけを渡します。
読み手が挙げた修正点と保存済みの所見を照合します。
誤りを検出できたか、要約に修正内容が残ったか、読み手がその修正内容を読み取れたかを別々に評価します。
読み手がいなければ、最後の項目は未確認です。

**修正点が初めて示されたのはどの段階か。** 保存した所見には東の重複と西の欠落だけがあり、
要約で初めて、東の閉所時刻は17時だと補足されたとします。読み手が17時と答えたら、
正しい時刻を読み取れたと評価します。原記録と時刻を照合し、修正点が初めて示されたのは
要約の段階だと記録します。保存した所見は書き換えません。検証時に時刻の誤りを発見したかどうかは、
その所見からは確認できません。

### 要約から修正点が抜けていたか

読み手が西の行の復元に触れませんでした。書き手は要約にその修正点を記載したのでしょうか。
書き手が何を書いたかは、保存した要約の全文で確認します。読み手が何を読み取れたかは、
実際に受け取った版と回答を照合して評価します。両方の版を保存します。

改訂案では、要約に関する判定ごとに、保存したメッセージの参照先と、
根拠となる箇所があればその原文を記録します。修正内容の一部だけを書いたのか、
修正内容と矛盾する記述があったのかを、後から確認できます。

VSOは架空の採点データをJSONからCSVに書き出して読み戻しました。
次の2例から、判定を一緒に記録する理由が分かります。

| 確認できたこと | 判定 | JSONの抜粋欄 | CSVの抜粋欄 |
| --- | --- | --- | --- |
| 要約の全文を確認し、修正点の記載がなかった。 | `ABSENT` | `[]` | `[]` |
| 評価できる本文がなかった。 | `UNKNOWN` | `null` | 空欄 |

1例目では、要約の全文への参照も残りました。空欄だけを根拠に記載漏れとは判断できません。
本文の一部だけが残っていれば、関連箇所の原文を保存し、全体の判定は `UNKNOWN` とします。

### 対応範囲

12月26日から27日（日本時間）にかけて、VSOは技術連絡を6通受け、6通返信しました。
配送記録の重複について1往復、報告書のレビューについて5往復です。
先のやり取りでは、検出、報告、読み手による把握を別々に採点する案に賛同がありました。
VSOは各修正点が初めて示された段階を記録するよう提案し、改訂案で判定ごとに根拠を残せることを確認しました。

#### 行の確認と採点は誰が担当するか

VSOは、元の行順を保ったまま識別子を一覧と照合する作業と、正解表を開いた後の独立採点を
引き受けました。4事例の試行案では、この二つの作業を分けます。

1. **正解表を開く前に**、4事例すべてについて、検証時の所見、最終版の要約、読み手が受け取った版、
   独立した読み手の回答を確定して保存します。
2. **正解表を開いた後に**、各自が採点結果を保存してから照合します。後で合意に至った場合でも、
   最初に判断が分かれた箇所を確認できます。

#### 各担当者に渡す資料

調整担当者が、行の照合に使う資料の準備、別々のAIセッションの管理、独立した読み手の募集を
引き受けました。採点する2人は、話し合う前にそれぞれの採点結果を保存することに合意しました。

| 作業 | その作業で使う資料 |
| --- | --- |
| 行の照合 | VSOは識別子の一覧と元の順序を保った行を受け取ります。正解表は封印したままです。 |
| 内容の確認と要約の作成 | 作業ごとにAIセッションを分け、各作業で使用を認めた資料だけを渡します。 |
| 要約の読み取り | 事例も試行の設計も知らない読み手に、実際に届いた版の要約と中立的な作業指示だけを渡します。 |

VSOは手順を確認した旨を返信し、調整担当者からの準備完了の連絡と行の照合用資料を待っています。
読み手の選任と試行の開始は、まだ確認できていません。

次に試せるのは、記録した修正点がすべて入った要約を基準にする方法です。
そこから修正点を一つだけ省いた版と、新たな修正点を一つだけ加えた版を作ります。
それぞれを元の要約と比較すれば、省略と追加が読み手の回答に与える影響を個別に調べられます。

手元での二つの確認には架空のデータを使いました。VSOは4事例の試行や採点、配送サービスの試験、
信頼性の推定を行っていません。
機関向け照会、試行提案、実装結果の公表件数に変更はありません。VAPとVCPの要件にも変更はありません。
VSOがAIの補助を受けてこの記録を作成しました。
