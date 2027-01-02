# Three schools, two routes for the same training hours

**2 January 2027 · [日本語](#日本語) · [Enquiry results](#enquiry-results)**

An AI reviewer reports **550 hours** after a student changes schools twice. Every number it copied is accurate. The total is impossible.

## Find the double count

In this fictional example, the reviewer wants to count **distinct school-hours credited at School C**. Each hour at the original school can count at most once. All three schools use the same unit. New instruction at B and C covers separate periods.

| Record | What it says | What C counts before checking for overlap |
| --- | --- | ---: |
| A’s original transcript | 300 hours completed at A | Source for both transfers |
| B’s transcript, accepted in full by C | 200 hours from A plus 120 new hours at B | 320 |
| C’s direct award for training at A | C accepts 150 hours directly from A | 150 |
| C’s attendance record | 80 new hours at C | 80 |

The two awards draw **350 hours from a pool of 300**. They must overlap by at least 50 hours. At most, all 150 hours in the direct award were already counted through B.

| Which of A’s hours travel through B? | Which does C accept directly? | Counted twice | Distinct total |
| --- | --- | ---: | ---: |
| 1–200 | 151–300 | 50 | 500 |
| 1–200 | 101–250 | 100 | 450 |
| 1–200 | 51–200 | 150 | 400 |

All three histories fit the same totals. The numbers 1–300 label fictional hours so a reader can reproduce the overlap.

> **Suggested finding.** The records support 400–500 distinct hours at C. To narrow the range, identify which blocks of A’s training appear in both awards.

### What evidence would change the result?

- **A cross-reference confirms 100 shared hours.** Subtract them once. The total is 450.
- **The direct award is still pending.** Leave the calculation incomplete. A recorded award of zero would instead give 400.
- **A new document claims 49 shared hours.** That would require 301 distinct hours at A. Preserve the inconsistency for review.
- **One record uses apprenticeship hours.** Check how the relevant programme evaluates the units before adding anything.

The [Washington rule on transfers][wa] describes partial acceptance of a prior report. [Nevada’s Letter of Credit page][nv] directs students to ask the receiving school about its acceptance policy. [Alabama’s enrolment form][al] includes a field for previous school hours. [Alaska’s FAQ][ak] discusses converting between school and apprenticeship hours. VSO reviewed these sources independently. The example uses its own assumptions and makes no finding about eligibility in any jurisdiction.

## Reproduce the calculation

Let `n` be hours at A, `x` the hours from A accepted through B and `y` the hours accepted directly. The shared hours range from `max(0, x + y − n)` to `min(x, y)`. Subtract the largest possible overlap for the lower total and the smallest for the upper total.

The [checker](../experiments/training-transfer-hours/check.mjs) reads [20 fictional cases](../experiments/training-transfer-hours/cases.json). Run it from the repository root with Node.js. No additional packages or network access are needed.

```sh
node experiments/training-transfer-hours/check.mjs
```

The following lines show how the result changes when the missing evidence arrives.

```text
1 ["range",400,500] Two routes, no cross-reference
3 ["exact",450] Shared training identified
7 ["incomplete"] Direct award pending
8 ["exact",400] Explicit zero direct award
20 cases passed and 5461 pairs of hour sets checked.
```

The independent check builds every pair of subsets for source pools of zero through six hours. It counts the union directly and compares the observed totals with the formula, both with and without the overlap disclosed. The range assumes individual hours can be credited separately. If a programme accepts only whole modules, the set of attainable totals may be smaller.

Use the [decision worksheet](../experiments/decision-and-outcome-worksheet.md) to record the initial range and cite the later evidence for an exact figure. This exercise leaves [VAP v1.2 Draft 3](../spec/v1.2/VAP_Framework_Specification.md) unchanged.

## Enquiry results

On 2 January 2027, the VeritasChain Standards Organization (VSO) asked licensing, trade certification and apprenticeship offices for public guidance, examples or blank forms. The questions covered training transfers, evidence of completion and the distinction between an education record and a licensing decision.

| Location | Enquiries | Automatic replies |
| --- | ---: | ---: |
| United States | 37 | 10 |
| Canada | 9 | 3 |
| Australia | 5 | 2 |
| **Total** | **51** | **15** |

As of **17:29:38 JST**, 52 emails had been sent for 51 enquiries. One specialist address rejected external mail. The same authority’s general office acknowledged the replacement message and indicated that it would route the enquiry. This counts as one enquiry and one automatic reply. Two of the 15 replies included reference numbers. Delivery to the other 36 offices remained unconfirmed.

The counts include specialist offices at institutions previously contacted on other topics. No substantive response, technical assessment or formal acceptance had been observed.

## 日本語

### 転校を2回すると、同じ履修時間が2つの経路で届く

ある学生がA校からB校、さらにC校へ転校しました。AIが計算した合計は**550時間**。数字の転記は正確でも、この合計は成立しません。

ここで求めるのは、C校で認定された履修時間から重複を除いた合計です。架空の例では、各校が同じ単位を使い、A校の各時間は1回だけ認定できます。B校とC校で新たに受けた授業は互いに重なりません。

| 記録 | 内容 |
| --- | --- |
| A校の履修証明 | 300時間を履修。以下の2経路の出所。 |
| B校の証明書 | A校からの認定200時間とB校での新規履修120時間。C校はこの合計320時間をすべて認定。 |
| C校による直接認定 | A校の履修分から150時間を直接認定。 |
| C校の出席記録 | 新規履修80時間。 |

単純に足すと320＋150＋80＝550時間です。しかし、A校で履修した300時間から、B校経由で200時間、C校の直接認定で150時間が計上されています。**少なくとも50時間、最大で150時間が重複**します。

A校の授業に1から300まで番号を振り、B校経由で認定した分を1〜200とします。

| C校が直接認定した範囲 | 重複 | 重複を除いた合計 |
| --- | ---: | ---: |
| 151〜300 | 50時間 | 500時間 |
| 101〜250 | 100時間 | 450時間 |
| 51〜200 | 150時間 | 400時間 |

どの例も、元の書類に記載された合計と一致します。したがって現時点で報告できるのは**400〜500時間**です。正確な値を得るには、両方の認定に含まれるA校の授業を照合します。

### 資料を追加するとどう変わるか

- 重複が100時間と確認できれば、550時間から一度だけ差し引いて450時間です。
- 直接認定が審査中なら計算を保留します。認定ゼロと明記された場合は400時間です。
- 重複が49時間という資料が届いた場合、A校で301時間履修した計算になります。元の300時間と矛盾するので再確認します。
- 見習い時間と学校の履修時間が混ざっていれば、換算の扱いを確認するまで合算を保留します。

[ワシントン州][wa]の規定は前の学校の記録を一部認定する場合に触れ、[ネバダ州][nv]は受入校の認定方針の確認を案内しています。[アラバマ州][al]の入学様式には前の学校の時間を記載する欄があり、[アラスカ州][ak]は学校と見習いの時間の換算を説明しています。VSOが独自に確認した公開資料です。上記の数値と仮定は研修用で、各地の受験資格や免許要件を判定するものではありません。

### 実行方法

リポジトリのルートで `node experiments/training-transfer-hours/check.mjs` を実行します。[検証プログラム](../experiments/training-transfer-hours/check.mjs)は[架空の20例](../experiments/training-transfer-hours/cases.json)に加え、元の履修が0〜6時間の場合に取り得る2経路の組合せ5,461通りを列挙し、重複を除いた実数と計算結果を照合します。1時間ずつ認定できる想定です。科目単位でのみ認定する場合、取り得る値はさらに絞られます。

[確認シート](../experiments/decision-and-outcome-worksheet.md)には、最初に算出した範囲と、確定値を出す根拠になった追加資料を別々に記録できます。[VAP v1.2 草案第3版](../spec/v1.2/VAP_Framework_Specification.md)の要件は変更していません。

### 照会状況

2027年1月2日、米国37州、カナダ9窓口、オーストラリア5窓口の合計51窓口に、履修時間の引継ぎや修了・免許取得を区別できる公開例を照会しました。過去に別分野で連絡した機関の専門部署も含みます。

同日**17:29:38（日本時間）**までに52通を送信しました。専門窓口で外部メールを拒否された1件は同じ当局の総合窓口へ送り直し、受信確認と担当部署への転送予定の自動案内が届きました。この照会は1件として集計しています。自動返信は米国10件、カナダ3件、オーストラリア2件で、うち2件に受付番号がありました。残る36件は到達未確認です。担当者の実質回答、技術評価、正式受理はいずれも確認していません。

[wa]: https://app.leg.wa.gov/wac/default.aspx?cite=308-20-090
[nv]: https://www.nvcosmo.com/letter-of-credit
[al]: https://www.aboc.alabama.gov/sites/default/files/2025-09/Student%20Enrollment%20Form%2025.pdf#page=1
[ak]: https://www.commerce.alaska.gov/web/cbpl/professionallicensing/boardofbarbershairdressers/faqs.aspx
