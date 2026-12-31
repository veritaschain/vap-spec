# Was the entry in the log by the deadline?

**24 December 2026** · [日本語](#日本語)

A reviewer has a copy of a log entry and a signed checkpoint, a summary
of the log at a particular size. A witness has countersigned the checkpoint.
Both signatures verify with the supplied public keys. After a hypothetical
key change, the reviewer still has the old log key but no independent record
showing that the log authorised it for this checkpoint.

Can the reviewer use the witness’s time to place the entry before a deadline?

## One checkpoint, two policies

Consider a simplified timeline. The clock times illustrate the order of events
in the test. Both reviewers trust the witness’s clock and allow no clock error.

| Time | Evidence available |
| --- | --- |
| 09:00 | The witness countersigns a checkpoint. An inclusion proof places the entry in that log state. |
| 09:30 | The deadline falls between the two checkpoints. |
| 10:00 | A later checkpoint also covers the entry. A consistency proof links the two log states. |

In this example the witness signed the time, log identity, tree size and root. The
countersignature does not identify the log key the witness accepted.
The two reviewers therefore need to state whose judgement they rely on.

| What the reviewer requires | Finding for 09:30 |
| --- | --- |
| The policy authorises this witness to authenticate checkpoints for this log. | The entry was present by 09:00 on the strength of that delegation. The exact insertion time remains unknown. |
| The policy requires independent evidence that the old log key was authorised for the earlier checkpoint. | Presence by 09:30 remains unestablished. The 10:00 observation alone cannot settle the earlier question. |

Under the second policy, retain the successful signature and proof checks.
Ask for a trusted record tying the old key to this log and covering the
earlier checkpoint. Until then, the evidence leaves open when the entry
first appeared. It gives no reason to conclude that the entry arrived late.

## What VSO checked

VeritasChain Standards Organization (VSO) asked how the choice of trust
policy affects a review of historical evidence for the VeritasChain
Protocol (VCP). One technical reply clarified that the example takes
both public keys as trusted inputs and models no key rotation or validity
periods. The reply recommended documenting those assumptions.

VSO reran two synthetic cases offline. The 16 input files matched the
published checksums. The log and witness signatures verified, as did
inclusion in the five-entry log and consistency with the eight-entry log.
The two policies above change the assumptions used to interpret those
results. The exercise supplied no historical authorisation record.

This was one technical question and one reply. The exchange
falls outside the [regulatory enquiry totals](2026-12-24-vap-accountancy-charities.md#seven-groups-of-enquiries).
This example concerns a log checkpoint. It changes no VCP requirement
and makes no finding about a live service or a particular receipt.
See also [the inputs for a separate receipt comparison](2026-12-19-vap-receipt-inputs.md#one-receipt-two-reviewers).

## What if only the later checkpoint survives?

On **1 January 2027** (JST), a contributor reported a separate
synthetic comparison in the same public discussion. Removing the
earlier checkpoint left the other inputs unchanged. The earliest
observation available to the reviewer moved forward.

Using the illustrative times above, suppose only the **10:00**
checkpoint survives. Under the same trust assumptions, that record
establishes presence by **10:30**. It leaves presence at **09:30**
unresolved. Losing the earlier record supplies no evidence that the
entry was absent then.

VSO has not rerun this comparison. The earlier offline checks remain
separate. The report adds no regulatory enquiry or staff reply.

VSO prepared this note with AI assistance.

---

## 日本語

### 期限までにその記録はログに入っていたか

**2026年12月24日**

監査人の手元に、ログの記録と、ある件数に達した時点のログの状態を示す署名付きの
チェックポイントがある。第三者の立会人（witness）もこれに連署した。
手元の公開鍵でログの署名と立会人の連署をどちらも検証できた。

ここで、後日ログの鍵が更新されたと仮定する。旧公開鍵は残っているが、そのチェックポイントに
署名する権限が当時の鍵にあったと示す独立した資料はない。立会人が記した時刻を根拠に、
期限までにこの記録がログに含まれていたと言えるだろうか。

### 同じチェックポイントを二つの方針で読む

次の時刻は試験での前後関係を示す説明用の例である。どちらの監査人も立会人の時計を信頼し、
許容する時刻のずれをゼロとする。

| 時刻 | 確認できること |
| --- | --- |
| 9時 | 立会人がチェックポイントに連署した。包含証明により、その時点のログに対象の記録が含まれると分かる。 |
| 9時30分 | 二つのチェックポイントの間に判定の期限がある。 |
| 10時 | 後のチェックポイントにも対象の記録が含まれる。整合性証明で二つのログの状態を照合できる。 |

立会人が署名したのは、時刻、ログの識別子、件数、ルートハッシュである。
この連署だけでは、立会人がどのログ鍵を受け入れたかを特定できない。
そこで、監査人は誰の判断を根拠にしたかを明記する。

| 監査人が採用する方針 | 9時30分の期限についての判定 |
| --- | --- |
| このログのチェックポイントが真正かどうかの判断を、この立会人に委ねる。 | その信頼を根拠に、遅くとも9時には記録があったと判断できる。正確な登録時刻は分からない。 |
| 先のチェックポイントに署名する権限が旧鍵にあったことを、独立した資料で確かめる。 | 9時30分までに記録があったかは未確認。10時の記録だけでは期限までの存在を判断できない。 |

二つ目の方針でも、署名と証明の検証に成功した結果は残す。
次に、このログで旧鍵を使う権限が先のチェックポイントにも及んでいたと確認できる資料を求める。
その資料がない段階で、登録が遅れたとは判断できない。

### VSOが確認した範囲

VeritasChain Standards Organization（VSO）は、VeritasChain Protocol（VCP）に関連して、
過去の証拠を検証する際に信頼の置き方で判定がどう変わるかを尋ねた。技術回答では、
この例が両方の公開鍵を信頼済みとし、鍵の更新や有効期間を扱っていないことが明確になった。
この前提を明記するよう提案もあった。

VSOは模擬事例2件をオフラインで再検証した。入力ファイル16件が公開された照合値と一致した。
ログの署名と立会人の連署、5件時点での対象記録の包含、8件時点との整合性を確認した。
上の二つの方針では、同じ検証結果を読む際の前提を変えた。当時の鍵の権限を示す資料は試験に含まれない。

技術上の質問1件と回答1件は、[規制当局への照会集計](2026-12-24-vap-accountancy-charities.md#全7回の送信状況)に含めていない。
この例はログのチェックポイントを扱う。VCPの要件に変更はなく、稼働中のサービスや個別の受領証の評価も行っていない。
[別の受領証の照合に必要な資料](2026-12-19-vap-receipt-inputs.md#同じ受領証を確認する二人の例)も参照されたい。

### 後のチェックポイントしか残っていない場合はどうなるか

**2027年1月1日**（日本時間）、同じ公開討議で、参加者から別の模擬比較の報告があった。
早い方のチェックポイントだけを除き、それ以外の入力を変えずに比べると、
手元の資料で確認できる最も早い観測時刻が後ろにずれた。

上の例の時刻を使い、**10時00分**のチェックポイントだけが残ったとする。
信頼の前提が同じなら、**10時30分**までに記録がログに入っていたことは確認できる。
一方、**9時30分**までに入っていたかは未確認である。早い方の記録が失われても、
その時点でログに記録がなかったという根拠にはならない。

VSOはこの比較を追試していない。先に実施したオフラインの確認とは区別し、
規制当局への照会件数や担当者の回答件数には加えない。

VSOはAIの支援を受けて本稿を作成した。
