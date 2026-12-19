# Which policy governed the original check?

**19 December 2026** · [日本語](#日本語)

VeritasChain Standards Organization (VSO) sent one request for technical
feedback on the Verifiable AI Provenance Framework (VAP). Two questions
remain open.

1. How should a verifier use a record of an AI decision at runtime? Should
   the verifier assess the record as evidence, use it to support another
   claim, compare observations against it or keep it outside the assessment?
2. When the rules change, what should accompany the original result so a
   reviewer can tell which policy the verifier applied?

VSO awaits feedback on those questions before deciding how to describe the
record in a profile. VSO has no confirmation of receipt or review.
This request falls outside both [December enquiry counts][counts].

## A check performed by day 101

Suppose a record says the verifier used version 2. A reviewer knows the
check took place by day 101. Is that enough?

In VSO’s [synthetic policy model][model], version 1 applies before day 100
and version 2 applies from the start of day 100. Day 99 and day 100 both fall
within that time limit. The applicable policy differs between the two days.

| Case | Possible day of the check | Version in the record | Result for that version |
| --- | --- | --- | --- |
| H02 | Any day up to and including 101 | 2 | `INDETERMINATE` |
| H04 | 99 through 101 | 1 | `INDETERMINATE` |
| H03 | Exactly 100 | 2 | `VALID` |
| H24 | Exactly 100 | 1 | `INVALID` |

H03 and H24 use the same day. The declared version alone changes the result.
For H04, keeping both policy versions still leaves the day of the check
unresolved. A reviewer needs a time bound that places the check on one
side of the change.

VSO ran `model_cases()` in the [local checker][checker]. All 28 H-series
results matched the [published expectations][expected]. The four rows above
show how the model compares a version claim with a supplied time interval.
It assumes the policy schedule and time bounds in these rows. It cannot
show which rules a live verifier actually executed. VSO ran this comparison
with AI assistance. No external review or adoption is implied.

---

## 日本語

### 最初の判定にはどの基準を使ったか

2026年12月19日、VeritasChain Standards Organization（VSO）は、
Verifiable AI Provenance Framework（VAP）について技術的な意見を求めるメールを1通送った。
論点は二つある。

1. AIが実行時に下した判断の記録を、検証者はどう扱うか。検証する証拠、別の主張を裏付ける情報、
   比較のための参照値のいずれかに当たるか。それとも評価の対象外か。
2. 判定基準が変わった後でも、検証者が当時どの版を使ったかを確認できるようにするには、
   判定結果とともに何を残すとよいか。

VSOはこの記録をプロファイルでどう扱うか検討するため、意見を待っている。
確認できたのは送信までで、先方の受領やレビューは未確認。この1通は[12月の二つの照会集計][counts-ja]には含めていない。

### 101日目までに判定したと分かる場合

記録には第2版を使ったとある。判定が101日目までに行われたと分かれば、その記載を裏付けられるだろうか。

VSOの[模擬試験][model]では、100日目に入る前は第1版、100日目の開始時からは第2版を適用する。
99日目の判定も100日目の判定も101日目までに行われているが、適用する版は異なる。

| ケース | 判定が行われた可能性のある日 | 記録上の版 | その版についての判定 |
| --- | --- | --- | --- |
| H02 | 101日目以前 | 第2版 | `INDETERMINATE` |
| H04 | 99〜101日目 | 第1版 | `INDETERMINATE` |
| H03 | 100日目と確定 | 第2版 | `VALID` |
| H24 | 100日目と確定 | 第1版 | `INVALID` |

H03とH24は判定日が同じで、記録上の版だけが違う。H04では基準を両方とも保存していても、
判定がどちらの版の適用期間に入るかは確定できない。区別するには、判定時点をいずれかの期間に絞れる証拠が要る。

VSOが[検証コード][checker]の `model_cases()` を実行したところ、H系列28件の結果がすべて
[公開済みの期待値][expected]と一致した。表の4件は、基準の切り替え時点と判定日の範囲を前提に、
記録上の版と照合した例である。実際のサービスで検証者がどの基準を使ったかは分からない。
VSOがAIの補助を受けて実施した比較であり、外部レビューや採用を示すものではない。

[counts]: 2026-12-16-vap-enquiries.md#how-to-read-the-figures
[counts-ja]: 2026-12-16-vap-enquiries.md#照会を始めた日ごとの集計
[model]: ../experiments/ltep/historical-policy.md#1-distinguish-the-historical-questions
[checker]: ../experiments/ltep/historical_policy.py
[expected]: ../experiments/ltep/historical_expected.json
