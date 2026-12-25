# What does a key's authorisation interval govern?

**25 December 2026 · VSO research note, unadopted** · [日本語](#日本語)

A signature carries no time. An independent observer first saw it at 1000. The key was authorised
from 900 to 1800. Was the key authorised for that signature? It may have been made at 850.

## Position proposed for VSO experiments

**An interval does not interpret itself. The record, or the verifier's policy, must say what it governs.**

| The interval governs | Seen before the start | Seen inside it | Seen at or after the end |
| --- | --- | --- | --- |
| **Acceptance** | not authorised | authorised | unresolved |
| **Signing** | not authorised | authorised only with an independent lower bound at or after the start, else unresolved | unresolved |
| **Not stated** | not authorised | as for signing | unresolved |

Intervals include the start and exclude the end. Never take the time from the signer's own claim alone.

The two readings part company in one place only: seen inside the interval, with no lower bound at or after the start.
[model.py](model.py) checks this over all 1,944 combinations of small integers. It also checks that the signing rule
says yes or no exactly when every possible signing time agrees.

## Why not simply pick acceptance?

- Precedent favours it. [ETSI EN 319 102-1 V1.4.1][etsi] §5.5.4 compares the earliest proven existence time with the certificate's
  start, and [sigstore-go][sigstore] compares a verified timestamp with a key's window. Neither asks for a lower bound.
- It admits a signature made before the key was authorised. In the model that stays possible in all 450 combinations
  where the readings differ. A certificate issuer or a trust root can choose to accept that. A bare record has not said so.
- VAP candidate P13 §4 already points this way. It treats anchor time as an upper bound only, leaves dependent checks `INDETERMINATE`,
  and lets a policy that explicitly governs registration time use that time.

Signing is not an impossible standard. A signature over a tree root cannot be older than the tree's contents. If a covered entry
carries an independent not-before time of 900 or later, both readings answer yes. This is our inference. No case tests it yet.

## What the existing VSO work does

| Work | Compares the key or policy interval with | States what the interval governs? |
| --- | --- | --- |
| P13 §4 (candidate text) | Authenticated anchor or registration time | Yes, for policy selection |
| LTEP H01–H06, J11 | Upper bound, for the **policy version** | Yes. Upper bound alone is `INDETERMINATE` |
| LTEP H07–H11 | Upper bound against the time a key was lost | Yes, for the end. The start is not examined |
| CP-008 review vectors | A fixed instant equal to the synthetic receipt time | **No.** The end is inclusive, unlike elsewhere |
| Incident evidence, publication and retention pilots | A time stated in the signed record itself | Partly. The evidence contract says this proves no historical time |
| Log key history, KH-10 | Witness time | No, so the answer is open |

LTEP and KH-10 therefore do not contradict each other. LTEP never asks whether a signature might predate the key's start.

## Suggested follow-up

1. **Log key history (vcp-spec).** Keep KH-10 open. Say that the record does not state what its interval governs.
   Consider a case with an entry that supplies a lower bound.
2. **VCP-CP-2026-008 §3, item 3.** It says to check the signer "under the configured time policy". Ask that the policy state what an
   authorization interval governs, whether the end is inclusive, and that the check is unassessed when no trusted time is available.
   In the review vectors, `time-missing` and `receipt-missing` leave only the time or the receipt unresolved. The authority check still passes.
   The overall result, `UNASSESSED`, is unaffected.
3. **P13 open point 8.** Add the start of a key's interval to the timing questions at the next revision.

This note changes no specification, candidate text, fixture or review. It was prepared with AI assistance and has had no independent review.
P13 itself is untouched because the next-revision working draft pins its digest.

## 日本語

署名に時刻がなく、第三者が最初に見たのが1000、鍵の認可期間が900から1800とする。署名は850に作られたかもしれない。
この鍵は、その署名について認可されていたと言えるか。

**提案する立場：期間は、それだけでは意味が決まらない。何を縛る期間かを、記録か検証側のポリシーが明示する。**

| 期間が縛るもの | 開始前に観測 | 期間内に観測 | 終了以後に観測 |
| --- | --- | --- | --- |
| **受け入れ** | 認可なし | 認可あり | 判定不能 |
| **署名** | 認可なし | 開始以後を示す独立した下限があれば認可あり、なければ判定不能 | 判定不能 |
| **記載なし** | 認可なし | 「署名」と同じ | 判定不能 |

- 二つの読み方が分かれるのは、期間内に観測され、開始以後を示す下限がない場合だけである。小さな整数の全1,944通りで確かめた。
- 先例（ETSI、sigstore-go）は「受け入れ」に寄る。ただし認可前に作られた署名も通す。それを許すかどうかは、記録やポリシーが決めることである。
- P13 第4節の候補文は、すでに同じ方向を示している。アンカー時刻は上限にとどまり、登録時刻を縛ると明示したポリシーだけがその時刻を使える。
- LTEP と KH-10 は矛盾していない。LTEP が厳しく扱うのはポリシー版の選択で、鍵の開始時刻は問うていない。
- 「署名」の読みも満たせる。ルートへの署名は木の中身より古くならないので、900以後と独立に分かる記録が木にあれば下限になる（VSOの推論。試験は未作成）。

仕様、候補文、試験データ、公開レビューは変更しない。AIの支援を受けて作成し、独立したレビューは受けていない。

[etsi]: https://www.etsi.org/deliver/etsi_en/319100_319199/31910201/01.04.01_60/en_31910201v010401p.pdf
[sigstore]: https://github.com/sigstore/sigstore-go/blob/6d9f61911c6ffc67472e1ca3f80451492b10a39d/pkg/verify/signed_entity.go#L738-L745
