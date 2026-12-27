# A request arrived during an outage. Did the system make a decision?

**27 December 2026** · [日本語](#日本語) · [Research correspondence](#research-correspondence)

A gateway logged request R27 while the output monitor was offline. The export contains
no decision for R27. **The gateway received the request. The outcome is unknown.**
The request could have stopped in the queue. The system could also have returned a
decision while the monitor was offline. Both histories fit the same export.

## Which record would change the finding?

Start with [case B of the offline exercise][exercise]. Consider **each row separately**
alongside the gateway receipt and the export. Assume each source is trustworthy.
Match the attempt as well as the request so that a retry cannot supply the answer.

| Additional evidence | What can the reviewer say? | What remains open? |
| --- | --- | --- |
| A second copy of the gateway receipt | The gateway received R27. | Did execution start? |
| A worker logged a start. | Processing began. | Did it produce a decision? |
| A downstream service logged the decision it received. | The decision reached that service. | Did the archive capture it? |
| A signed index for this export lists the decision record. | The export lacks a listed record. | Why is it absent? |

The last row changes the finding because the index tells the reviewer **what should
have been in the export**. An independent copy of a decision can establish an outcome
even when the reviewer still lacks an inventory of the records due for export.

If the record is present, compute its digest and compare it with the value in the
authenticated index. A mismatch shows that the bytes differ. To narrow down when
they diverged, compare another copy from a known stage, such as archive intake.
The [earlier observation example][coverage] shows how a gap on one route can hide a start.

## Research correspondence

On 27 December, VeritasChain Standards Organization (VSO) sent **three follow-ups**
in existing research discussions about the Verifiable AI Provenance Framework (VAP).
Two asked how to tell whether a request received during an outage led to a decision.
The third proposed using synthetic data to distinguish an export omission,
a lapse in observation and a change to recorded content.

**VSO had received no replies to these three messages by 22:00 JST on 27 December 2026.**
VSO awaits comments on which evidence would change each finding. The table is
VSO’s illustration. These messages add no institutional enquiries, pilot proposals,
independent reviews or implementations to the published counts.

## 日本語

### 監視停止中に届いた要求に対して、システムは判断を下したか

ゲートウェイが要求 R27 を受け付けたとき、出力の監視は停止していました。
エクスポートには R27 の判断記録がありません。**要求の受信は確認できますが、判断の有無は分かりません。**
要求が待ち行列で止まった場合も、監視停止中にシステムが判断を返した場合も、手元の資料は同じです。

### どの記録が加わると結論が変わるか

[オフライン演習の事例B][exercise-ja]に、次の証拠を**一つずつ**加えて考えます。
各行は元の事例から始めます。情報源は信頼でき、初回と再試行を区別したうえで、
同じ処理に対応する記録だと確認できたものとします。

| 追加する証拠 | 確認できること | 残る問い |
| --- | --- | --- |
| ゲートウェイの受領記録の写しがもう1通ある | ゲートウェイが R27 を受け付けた。 | 処理は始まったか。 |
| 処理を行う側に開始の記録がある | 処理が始まった。 | 判断が出たか。 |
| 後続サービスに R27 の判断内容を受け取った記録がある | 判断が後続サービスに届いた。 | 保管先にも記録が届いたか。 |
| 今回のエクスポート用に保管先が署名した一覧に判断記録が載っている | 一覧にある記録がエクスポートから欠けている。 | なぜ欠けたか。 |

最後の行で結論が変わるのは、一覧によって**今回のエクスポートに何が含まれるべきか**が分かるためです。
判断の写しが別の場所に残っていれば、出力対象の一覧が手元になくても判断内容を確認できる場合があります。

記録がある場合は、そのバイト列から求めたハッシュ値を、真正性を確認した一覧の値と照合します。
不一致なら差異を確認できます。差異が生じた時点を絞るには、保管先が受け取った時点の写しなど、
どの段階のものかが分かる比較資料が必要です。
[以前の観測例][coverage-ja]では、一つの経路で観測が途切れると、処理の開始を見落とす例を示しています。

### 研究照会の状況

12月27日、VeritasChain Standards Organization（VSO）は、Verifiable AI Provenance Framework（VAP）に関する
既存の研究交流で**追加のメールを3通**送りました。2通では、監視停止中に届いた要求に対して
判断があったかどうかを、どの証拠で確認できるか尋ねました。残る1通では、出力時の記録の欠落、
観測の中断、記録後の内容の変化を模擬データで見分ける案を伝えました。

**2026年12月27日22時（日本時間）時点で、この3通への返信は0通です。**
それぞれの結論を変える証拠について、先方の見解を待っています。表はVSOが作成した説明例です。
機関への照会、試行提案、第三者レビュー、実装の公表件数に今回の連絡は加えていません。

[exercise]: ../research-distribution/2026-12-14-vap-review/README.md#three-independent-runs
[exercise-ja]: ../research-distribution/2026-12-14-vap-review/README.md#日本語
[coverage]: 2026-12-19-vap-enquiry-follow-ups.md#what-can-a-gap-in-observation-hide
[coverage-ja]: 2026-12-19-vap-enquiry-follow-ups.md#観測に抜けがあると何を見落とすか
