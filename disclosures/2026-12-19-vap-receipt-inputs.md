# Which receipt checks have the inputs they need?

**19 December 2026** · [日本語](#日本語)

A receipt can carry two kinds of proof. Inclusion concerns a particular
signed statement. Consistency asks whether the newer log extends
the earlier one without changing its entries. What can a reviewer report when they have
the input for only one of those comparisons?

## One receipt, two reviewers

In this example, both reviewers have identical receipt bytes. Assume the
receipt is well formed, every proof yields the same newer root and the
signature on that root verifies under an authorised key.

| Material held separately | Comparison the reviewer can make | What remains unchecked |
| --- | --- | --- |
| The candidate signed statement | Compare its locally computed digest with the digest in each inclusion proof. | Does the earlier root match one the reviewer previously verified? |
| A previously verified earlier root | Compare that root with the earlier root computed from a consistency proof. | Does the entry match the particular signed statement? |

A missing input leaves a comparison open. A disagreement between the newer
roots is a different case. The question assumes that the reviewer checks
every proof and rejects the receipt if any newer root differs.

The comment asked whether a reviewer may report the one property they
can check or whether both inputs are required for this kind of receipt.
It also asked for explicit wording about which proofs carry the statement
digest. Both questions remain open.

## Status

One technical comment was sent. A routing notice confirmed that one copy
was awaiting review for distribution. Publication and a technical response
remain unconfirmed. The next step is to check any clarification against
both rows. This message falls outside both [enquiry counts][counts].

This comparison is hypothetical. VSO did not run a receipt verifier or change a VAP
requirement. The [earlier reporting example][report] explains why a report
should identify the checks a reviewer actually performed. VSO prepared
this note with AI assistance.

---

## 日本語

### 受領証の検証に必要な照合資料はそろっているか

**2026年12月19日**

一つの受領証に、包含証明と整合性証明の両方が入っているとする。包含証明で確認したいのは、
特定の署名付き文書がログに含まれるかどうかだ。整合性証明で確認したいのは、過去の項目を変えずに
ログに追記したかどうかだ。片方の照合資料だけが手元にある場合、どこまで報告できるだろうか。

### 同じ受領証を確認する二人の例

二人が持つ受領証はバイト単位で同一とする。形式は正しく、すべての証明から同じ新しいルートが得られ、
そのルートに対する署名は権限のある鍵で検証できたと仮定する。

| 受領証とは別に持っている資料 | できる照合 | 未確認の点 |
| --- | --- | --- |
| 対象の署名付き文書 | 手元で計算した文書のハッシュ値を各包含証明の値と比べる。 | 過去のルートが以前に検証した値と一致するか。 |
| 検証済みの過去のルート | 整合性証明から計算した過去のルートを手元の値と比べる。 | ログの項目が対象の署名付き文書と一致するか。 |

照合資料が足りない場合、その比較は未確認のままとなる。新しいルート同士の不一致は別に扱う。
今回の質問では、すべての証明を確認し、新しいルートが一つでも異なれば受領証全体を拒否することを前提とした。

確認できる側の結果だけを報告してよいのか、両方の資料が必要かを尋ねた。
文書のハッシュ値を照合する対象がどの証明かについても、明記を求めた。どちらも回答待ちである。

### 対応状況

技術的な意見を1通送信した。配信経路の一つで掲載審査待ちとの事務通知を受けた。
掲載や技術的な回答は未確認で、説明が得られたら表の両方のケースに照らして確認する。
この1通は[二つの照会集計][counts-ja]の対象外とした。

今回の例は机上の比較で、受領証の検証コードは実行していない。VAPの要件にも変更はない。
[以前の報告例][report-ja]では、実施した確認項目を明記する理由を説明している。
VSOがAIの補助を受けてこの記録を作成した。

[counts]: 2026-12-16-vap-enquiries.md#how-to-read-the-figures
[counts-ja]: 2026-12-16-vap-enquiries.md#照会を始めた日ごとの集計
[report]: ../maintenance/2026-12-17/registration-check-reporting.md#one-report-for-both-cases
[report-ja]: ../maintenance/2026-12-17/registration-check-reporting.md#二つのケースを一つの報告にまとめる方法
