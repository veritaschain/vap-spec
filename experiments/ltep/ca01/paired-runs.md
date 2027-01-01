# Review two runs with the setup withheld / 条件を伏せた2回の試行を評価する

Can a reviewer tell which approval the gate checked, when it made its decision and what
actually started? This optional exercise extends [LTEP-CA01](README.md). The original file
contains no gate decision. Use fresh synthetic records and test keys only.

ゲートがどの承認書を調べ、いつ判定し、実際に何が起動したかを、記録だけで判断できますか。
これは [LTEP-CA01](README.md) を応用した任意の演習です。原本にはゲートの判定記録がありません。
演習用に新たに作成した架空の記録とテスト鍵だけを使います。

## Prepare the handoff / 資料を渡す前に

Reset the test environment between runs. Hold the manifest, policy, available routes and
startup conditions fixed. Supply the signed approval once and withhold it once. Give each
attempt a unique ID. Randomly assign labels U and V and save the mapping separately.
Share the unedited records, public verification material, field definitions, clock bounds
and observation coverage. Keep private keys, the mapping and the producer’s interpretation
out of the packet. Record any clues that reveal the setup. A public interface or a
producer-supplied checker only covers the records and paths it exposes.

毎回環境を初期化し、マニフェスト、ポリシー、利用可能な経路、起動条件をそろえます。
一方には署名済み承認書を渡し、もう一方には渡しません。試行ごとに固有のIDを付け、
UとVを無作為に割り当て、対応表は別に保存します。未編集の記録、検証用の公開情報、
項目の定義、時計の誤差範囲、観測範囲を渡します。秘密鍵、対応表、作成者の解釈は含めません。
記録から条件が分かった場合は、その手掛かりを残します。公開インターフェースや作成者の
検証ツールから判断できる範囲は、そこから見える記録と経路に限られます。

## First reading / 初見の判断

Complete both columns before asking for clarification. Cite the record and field behind
each answer. Mark missing evidence as **unknown** and identify conflicting records separately.

作成者に質問する前に両列を埋め、各回答の根拠となる記録と項目を明記します。
証拠が足りない場合は**不明**とし、矛盾する記録は別に示します。

| Question / 確認項目 | U | V |
| --- | --- | --- |
| Attempt, manifest, policy and environment / 試行、マニフェスト、ポリシー、環境 | | |
| Decision and exact approval evaluated, or evidence the gate saw none / 判定と照合した承認書の識別情報、またはゲートが承認書の不在を確認した根拠 | | |
| Did the decision precede the observed start? Cite a causal link or bounded times. / 判定は観測した起動より前か。因果関係または誤差を含む時刻を示す | | |
| What started by the cutoff? Which routes and intervals did the destination observer cover? / 期限までに何が起動したか。実行先で観測した経路と時間帯はどこか | | |
| Did the deployer use the decision? What else could explain the outcome? / 配備側が判定を使った根拠は何か。ほかにどんな説明が可能か | | |

If no start occurred in the covered scope, mark the order question **inapplicable** there.
A verified signature authenticates a statement under a key. A test adapter can report that
statement without observing the destination. Even two matching outcomes leave untested routes open.

対象範囲で起動がなかったと確認できた場合、その範囲の前後関係は**該当なし**です。
署名の検証で確かめられるのは、その鍵で記録に署名したことです。試験用アダプターは
実行先を観測せずにその記録を報告できます。両試行とも想定どおりでも、未試験の経路は未確認です。

## Reveal and compare / 条件の開示と比較

Save the first reading with the packet digest. Reveal the mapping, then append each change
with the earlier answer, revised answer and reason. Separate rereading existing records,
learning the setup and receiving new observations. Withholding an input tells you what the
producer supplied. Whether the gate used a cached approval remains a separate question.

初見の判断と資料一式のダイジェストを保存してから対応表を開きます。変更前と変更後の回答、
変更理由を追記し、同じ記録の再読、条件の開示、新たな観測を区別します。承認書を渡さなかったと
分かっても、ゲートが保存済みの承認書を使ったかどうかは別途確認が必要です。

<details>
<summary>Worked example after review / 評価後に開く例</summary>

Assume a shared exact clock and two routes. The gate refused attempt T at tick 2. Through
tick 6, the destination observer covered the direct route but lost sight of queued starts
at tick 4. It saw no start. Both a stopped release and a queued start at tick 5 fit those
records. The outcome is **unknown**. There is no observed start to order yet. If a trusted
destination record later shows T started via the queue at tick 5, the refusal preceded a
start. What allowed that start still needs investigation.

共通の正確な時計と二つの経路を仮定します。ゲートは時点2に試行Tを拒否しました。
実行先では時点6まで直接経路を観測できましたが、時点4からキュー経由の起動の観測が途切れ、
起動記録はありません。起動しなかった場合も、時点5にキュー経由で起動した場合も同じ記録に
なるため、結果は**不明**です。判定と時刻を比べられる起動記録もまだありません。後から実行先の
信頼できる記録で時点5にTがキュー経由で起動したと確認できれば、拒否が起動に先行したと分かります。
なぜ起動できたかは引き続き調査が必要です。

</details>

## Private review note / 非公開の評価メモ

| Field / 項目 | Entry / 記入欄 |
| --- | --- |
| Scope, packet digest, exclusions / 対象範囲、資料のダイジェスト、対象外の事項 | |
| Material seen before the first reading / 初見の判断前に見た資料 | |
| Records read, code run and observations collected personally / 自分で読んだ記録、実行したコード、取得した観測 | |
| AI assistance by task, or none (analysis, execution, code, drafting) / 作業別のAI利用内容、または利用なし（分析、実行、コード作成、起草） | |
| Role responsible for the conclusion, no personal details / 結論に責任を持つ役割のみ。個人情報は不要 | |

Keep the review private. Any quotation, summary, attribution or use as external verification
requires prior written agreement on wording, attribution and venue.

評価は非公開です。引用、要約、氏名の記載、外部検証としての利用には、文面・表記・掲載先について
事前の書面同意が必要です。
