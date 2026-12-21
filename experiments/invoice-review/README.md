# What can an auditor establish about a USD 500 invoice?

[Start with the blank worksheet / 日英の記入用シート](worksheet.md) · [日本語](#日本語) ·
[Fixed receipt](receipt-example.json) · [Expected results](expected.json)

An agent matches invoice I7 to purchase order PO9. The ledger records a USD 500 payment.
The amount stays the same throughout. Would you notice that the purchase order changed, that a
tool checked a different approval, or that one item in a batch has no recorded outcome?

VeritasChain Standards Organization (VSO) designed 22 synthetic examples for the
Verifiable AI Provenance Framework (VAP) research programme. Each row resets the scenario.
The first five groups concern the business records. The last applies the
[receipt reporting proposal](../../disclosures/2026-12-19-vap-receipt-inputs.md#when-inclusion-matches)
to a small local log. These are first-party, AI-assisted exercises. External independent
reproduction remains unconfirmed. No VAP requirement, profile, release or implementation count changes.

## Run offline

From the repository root, use Node.js 24.14 or later. The examples use built-in modules.
The first command prints a review packet without the answers. Replace the IDs with any rows
from the worksheet. The second prints all findings. The third checks them and the controls.

```sh
node experiments/invoice-review/review.mjs --evidence R1 R2 R3 R4
node experiments/invoice-review/review.mjs
node --test experiments/invoice-review/review.test.mjs
```

[The generator](cases.mjs) creates fresh Ed25519 keys in memory. To compare identical bytes,
select the rows together in one command. Save that packet if a second reviewer needs the same
bytes. Public test keys travel with it. The private keys stay in memory. The findings repeat
across runs even though signatures and digests change. For a stable input use the fixed file below.

## Findings

| Cases | Result | What the reviewer can say |
|---|---|---|
| S1–S3 | Same signed record in all three | Only S1 supports recalculation from the original line items. S2 lacks the input. S3 supplies different bytes with the same total. |
| B1–B2 | I7 posted, I8 rejected, I9 unknown | In B2 a duplicate I7 receipt adds no outcome. A receipt for I9 belongs to a different signed request. |
| B3–B4 | B3 accounts for all three. B4 has a conflict for I7. | Retain both contradictory reports. Their arrival order cannot determine what the target did. |
| D1–D2 | Distinct principals in D1, same principal in D2 | The shared service account alone cannot resolve who held each delegation. |
| D3–D4 | Principals unknown in both | D3 has both events but lacks a grant. The D4 ledger row points to a missing preparation event. Investigate the gap before inferring a bypass. |
| V1–V2 | Covered in V1. Revision differs in V2. | Revision 3 was matched and approved. Posting against revision 4 falls outside this exact-revision rule. The amount still agrees. |
| A1–A3 | In scope in all three | Only A2 shows a linked allow before posting. A1 lacks the observation. In A3 the observed allow came later. |
| A4 | Out of scope, deny before posting | The signed approval covers vendor V2. The ledger still shows V1. Investigate the posted payment despite the refusal. |
| A5 | In scope, check unlinked | The tool checked a different signed approval. Timing and a matching payment ID cannot repair that link. |

### How to review the five business questions

1. **Source availability.** Verify the match record under the matcher key. Hash the exact UTF-8 source bytes.
   Only after a digest match, compare invoice and vendor IDs and multiply units by unit price in cents.
   Withholding the document models expiry. It supplies no evidence of destruction, anonymity or lawful retention.
2. **Target outcome.** Verify the sender's batch and the target's acceptance separately.
   Group target receipts by signed batch digest and item ID. Keep unique terminal outcomes per item.
   Count unrelated receipts separately. A repeated report gives no count of actual writes.
3. **Delegated authority.** Start from ledger payment P7, follow its preparation ID to E2 and then the vendor link
   to E1. Check event, task, account and vendor on each directory grant. The two event rows are assumed
   observations. Distinct directory principals alone cannot establish distinct human operators.
4. **Approval scope.** Compare attempt, invoice, order, revision, vendor, cents, currency and policy across
   the signed match, approval and posting. P1 requires equality and an allow. V2 changes only the posted revision.
   This exercise compares revision identifiers and assumes each names one immutable version.
5. **Approval use.** Follow the payment, attempt and digest of the signed approval in the tool observation.
   Compare its tick to the ledger tick. Even an earlier linked allow leaves causal enforcement open.
   A test of enforcement would also need controlled refusals and observations of every relevant execution path.
   See the separate [CA01 execution experiment](../ltep/ca01/first-party-results.md#execution-evidence).

## Receipt comparison

[The fixed sample](receipt-example.json) is 2,301 bytes. Its SHA-256 is
`ff16ef2570b31950cadad8c4db2d592570a01c578175a85d2bf0560078390709`.
Keep the proof bytes fixed and vary the outside material available to each reviewer.

| Case | Statement | Previously held checkpoint | Inclusion | Consistency |
|---|---|---|---|---|
| R1 | Present | Unavailable | Match | Not assessed |
| R2 | Present | Alternate two-entry root | Match | Mismatch |
| R3 | Present | Matching two-entry root | Match | Match |
| R4 | Unavailable | Matching two-entry root | Not assessed | Match |

R2 uses a different, correctly signed checkpoint for the same log and size.
R4 has the digest inside the proof but lacks the signed statement needed to recompute it.
The timing of prior possession is stipulated. The sample cannot establish who retained a checkpoint or when.

### Recompute the fixed sample

Run the [second calculation](check_receipt.py) with Python 3.10+ and OpenSSL 3+ on the path.
It checks the file digest, four Ed25519 signatures, all four leaves, both prefix paths and the two earlier roots.

```sh
python3 experiments/invoice-review/check_receipt.py
```

For a separate implementation, let H be SHA-256. Decode hexadecimal and Base64 values to bytes.
Use the exact UTF-8 bytes of each parsed `text` string. Verify its signature over those bytes with the
designated key. Use `matcher` for the statement and `log` for the three checkpoints.

1. Compute the statement digest as H(text bytes || decoded signature). Compare it with the inclusion digest.
2. Leaves A, B and C use H of the literal UTF-8 strings `entry A`, `entry B`, `entry C` as their input digests.
   D uses the signed statement digest. Each leaf is H(0x00 || input digest). Each parent is H(0x01 || left || right).
   The prefixes 0x00 and 0x01 are single bytes.
3. Check the inclusion path for D using C and AB. For both consistency paths compute AB from A and B,
   then combine AB with CD. Every path must reach the signed current root for log `demo-4` at size four.
   A bad signature, a missing required path or a divergent current root stops this exercise before reporting.
4. At size one the earlier root is A. At size two it is AB. Compare a separately held, verified checkpoint
   only at its own log and size. With no such input, leave that comparison unassessed.

| Value | SHA-256 in the fixed sample |
|---|---|
| Signed statement | `5216acbb81b3f0a91b82cebfdc133dfa0170827b141c4aeebc11930301034af1` |
| Two entries | `7355d4f0b23be51f352381d47adb660be6ba87c794bdba4a240445dcb9822a79` |
| Four entries | `2770bf12a965eb7feca6e8ce73e97fc792bb4506780e8e7211c0dc40e1bff5eb` |

The fixed tree uses explicit sibling values to illustrate reporting. It has no external log,
trusted timestamp, registration policy or production trust store. The program only handles the
exercise's own records. It makes no interoperability or conformance claim. The outputs describe
individual comparisons. VAP's core verification algorithms are unchanged.

## Run record

On 21 December 2026 VSO ran [36 tests](review.test.mjs) with Node.js 24.14.0 on macOS arm64.
All 22 expected assessments and 14 additional checks passed. Two fresh runs produced identical
assessment JSON. VSO also checked the fixed sample with Python 3.14.3 and OpenSSL 3 and 4.
One process generates all simulated roles. The tests cannot attest to the truth or completeness
of the original observations. No payment system was contacted. These results are separate from
the [CA01 test count](../ltep/ca01/first-party-results.md#recheck-on-21-december-2026).

## 日本語

**500米ドルの請求書について、どこまで確認できるか。**
[解答欄付きの演習](worksheet.md)では、各行を独立した事例として扱います。
実行する場合は上記のコマンドで同時に比較したい行を指定してください。実行ごとにテスト鍵が変わります。
同じ署名とダイジェストで再計算するには、同じ出力か[固定サンプル](receipt-example.json)を使います。

| 事例 | 判断の根拠と限界 |
|---|---|
| S1〜S3 | 署名は3例とも検証できます。原本から再計算できるのはS1です。S2は原本なし、S3は同額でも別の明細です。保存期間終了を模した例で、消去の完了までは確認できません。 |
| B1〜B4 | B1とB2の3件目は結果不明です。別バッチの受領証は使えません。B3は全件の結果がそろい、B4の1件目は記帳と拒否が競合します。 |
| D1〜D4 | 元帳から支払準備と取引先登録をたどります。委譲先はD1で別、D2で同一です。D3は委譲記録、D4は支払準備の記録が欠けており、委譲先が同一かは不明です。 |
| V1〜V2 | V1は承認範囲内です。V2は照合・承認した第3版から記帳時に第4版に変わり、金額が同じでも規則P1の条件を外れます。 |
| A1〜A5 | 記帳前に当該承認書の許可判定を確認できるのはA2です。A1は記録なし、A3は記帳後、A4は別の支払先に対する承認で拒否後も記帳、A5は別の承認書を照合しています。A2でも判定が実行を制御したかは未確認です。 |
| R1〜R4 | R1〜R3では同じ文書の包含が一致し、過去ルートとの照合は順に未評価・不一致・一致です。R4は整合性が一致しても、文書が手元になく包含の照合は未評価です。 |

署名や現在ルートの共通検査に失敗した場合は、過去ルートがない場合と区別して処理を中止します。
固定例の再計算では、署名4件、包含経路、二つの整合性経路を確認します。過去にルートを保管した時点は仮定です。

2026年12月21日、VSOはAIの補助を受けて合成22例と追加14件の計36テストを実施し、全件が通りました。
PythonとOpenSSLによる再計算もVSO内での確認です。外部の独立検証は未確認です。
実際の送金は行っていません。VAPの仕様・採用状況・CA01の集計に変更はありません。
