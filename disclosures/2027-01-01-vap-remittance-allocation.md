# One transfer, two reports. What did the payment cover?

[日本語](#日本語) · [Run the exercise](#run-the-exercise) · [Enquiry results](#enquiry-results)

A business has filed two unclaimed property reports for $70 and $30. The receiving office records a $100 transfer. An AI assistant marks both reports paid.

**The amounts add up. Which record connects the transfer to each report?** Before accepting the answer, check whether the office allows one transfer to cover both reports. Then check which revisions the payment covers.

## What the public guides tell a reviewer

These documents illustrate different workflows. Each applies in its own context.

| Source | Evidence to keep |
| --- | --- |
| [California State Controller, Remit Report checklist](https://sco.ca.gov/Files-UPD/upd_holder_remit_report_checklist.pdf#page=1) | The portal and email can confirm the same report submission. The checklist describes the funds transfer separately. |
| [Wisconsin Department of Revenue, holder FAQ, question 16](https://www.revenue.wi.gov/Pages/FAQS/ucp-holders.aspx) | Entering payment information twice can initiate two withdrawal requests. Count completed debits using the transaction records. |
| [Arizona Form 650UP instructions, section 6](https://azdor.gov/sites/default/files/document/FORMS_UNCLAIMEDPROPERTY_650UP_i.pdf#page=1) | The form can flag a payment covering several reports. The flag alone does not give the amount for each report. |
| [Mississippi State Treasury, reporting module, page 13](https://treasury.ms.gov/wp-content/uploads/2021/09/Holder-Reporting-Module-9-10-2021.pdf#page=13) | For a payment covering several reports, the example asks the holder to itemize the split. Keep the holder’s instructions separate from evidence that the office applied them. |
| [Alberta, cash value transfers](https://www.alberta.ca/unclaimed-property) | Alberta directs holders to pay for each submission separately. An allocation rule borrowed from another office could give the wrong answer. |
| [South Australia, lodgement and reconciliation](https://treasury.sa.gov.au/Our-services/unclaimed-monies/Lodge-unclaimed-money-with-DTF) | Use the lodgement number to connect approval, the final payment and its reconciliation with the original entries. |

## Replay the decision

The following records are fictional. Cedar is the receiving office and Kite is the reporting business. Revision A2 for $70 supersedes A1 for $80. Report B1 for $30 remains current. Each case starts with that same report history and reviews **one** transfer, T8, in US dollars.

| ID | Record |
| --- | --- |
| I | Kite instructs a $100 transfer. |
| R | Cedar records receipt of $100 for T8. |
| X | The allocation record attributes $70 of T8 to A2. |
| Y | The allocation record attributes $30 of T8 to B1. |

Try case 3 in the [VAP worksheet](https://github.com/veritaschain/vap-spec/blob/c9f0a0d295f1136370f09ba3f2df928bc28aecbd/experiments/decision-and-outcome-worksheet.md) before looking at case 4. Write down which claim you can support and what evidence is missing.

| Case | Evidence | Rule | Finding |
| --- | --- | --- | --- |
| 2 | I | Split allowed | Receipt is unconfirmed. The unallocated amount is unknown. |
| 3 | I, R | Split allowed | Receipt is confirmed. All $100 remains unallocated in the available evidence. |
| 4 | I, R, X, Y | Split allowed | Credit $70 to A2 and $30 to B1. The remainder is zero. |
| 7 | R, X, Z | Split allowed | Z assigns only $29.99 to B1. Keep the outstanding cent visible. |
| 10 | O, R, Y | Split allowed | O targets superseded A1. Hold the batch for review. |
| 21 | I, R, X, Y | Single report | The same evidence as case 4 now conflicts with the rule. Hold both allocations. |
| 22 | Q, X | Single report | In this separate scenario Q confirms $70 and X assigns it all to A2. This says nothing about B1. |

Between cases 3 and 4, **the evidence changed**. Between 4 and 21, **only the rule changed**. Keep the original answer, the rule used, the IDs considered and the reason for any correction. A reviewer who sees only the final balance cannot reconstruct those differences.

## Run the exercise

From the repository root with Node.js installed, run

```sh
node experiments/remittance-allocation/check.mjs
```

The [checker](../experiments/remittance-allocation/check.mjs) reads [22 cases](../experiments/remittance-allocation/cases.json) offline. The inputs use whole cents. Tested with Node.js 24.14.0. Each result lists the amount received, credits, unallocated amount, issues and IDs considered or ignored. Reversing input order or repeating the same evidence IDs leaves the result unchanged.

| State | Cases | Interpretation |
| --- | ---: | --- |
| `unconfirmed` | 4 | No matching receipt establishes the amount received. |
| `unallocated` | 1 | A receipt exists but no amount has been attributed. |
| `partial` | 3 | Some of this transfer remains unallocated. |
| `allocated` | 3 | The full transfer is accounted for. Other balances can still be open. |
| `review` | 11 | The checker withholds all credits for this transfer and lists the issues. |

For each undisputed receipt, **credited cents + unallocated cents = received cents**. An unknown or disputed balance is `null`. Repeated copies of one ID count once. Two distinct receipt IDs for the same transfer require review even if the amounts match.

The fixture assumes one receipt per transfer and at most one allocation per current report revision. It does not verify a bank ledger, model refunds or judge compliance. These are exercise rules. They add no requirements to the [VAP specification](https://github.com/veritaschain/vap-spec/blob/c9f0a0d295f1136370f09ba3f2df928bc28aecbd/spec/v1.2/VAP_Framework_Specification.md).

## Enquiry results

On 1 January 2027, VSO sent 57 individual requests for public guidance to unclaimed property reporting and oversight offices. The questions covered correction histories, withdrawal requests, cash receipts, securities delivery and matching a payment to report entries.

| Location | Offices contacted |
| --- | ---: |
| United States | 47 |
| Australia | 8 |
| Canada | 2 |

At 14:43:39 JST, eight offices had sent automated messages, including four with response estimates. No delivery failure had been observed. Delivery to the other 49 offices remained unconfirmed. There was no substantive review or formal acceptance. The counts refer to contacts, including specialist teams at previously contacted institutions. The public sources above were researched independently.

These were technical enquiries using fictional examples. VSO filed no property report, made no payment and requested no owner data. Recipient addresses and correspondence remain private.

## 日本語

### 送金1件で報告書2件を入金済みと判断できるか

企業が持ち主に返せずに保管している財産について、70ドルと30ドルの報告書を提出しました。受取側に100ドルの入金記録があります。AIは両方を入金済みとしました。

**金額の合計は合っています。では、どの記録が各報告書への充当額を示しているでしょうか。** まず、提出先が一括送金を扱うか確認し、次にどの版の報告書にいくら充当されたかを調べます。

[米アリゾナ州の様式](https://azdor.gov/sites/default/files/document/FORMS_UNCLAIMEDPROPERTY_650UP_i.pdf#page=1)には複数の報告書をまとめた支払いを示す欄があります。[ミシシッピ州の研修資料](https://treasury.ms.gov/wp-content/uploads/2021/09/Holder-Reporting-Module-9-10-2021.pdf#page=13)は、送金額をどう分けるかの明細を扱っています。一方、[カナダのアルバータ州](https://www.alberta.ca/unclaimed-property)は提出ごとに支払うよう案内しています。[南オーストラリア州](https://treasury.sa.gov.au/Our-services/unclaimed-monies/Lodge-unclaimed-money-with-DTF)は、提出番号を使った送金と当初の届出内容との照合を案内しています。

### 記録の追加とルールの変更を区別する

架空の事業者Kiteが提出した報告書A1は80ドルでした。その後、70ドルのA2に差し替えられました。もう1件のB1は30ドルです。同じ送金T8について、確認できる証拠と適用するルールを変えます。

| 例 | 確認できた情報 | 判断 |
| --- | --- | --- |
| 2 | 送金指示Iのみ | 入金は未確認。未配分額も不明。 |
| 3 | 100ドルの入金記録Rを追加 | 入金を確認。100ドルの配分先は未確認。 |
| 4 | A2へ70ドル、B1へ30ドルを充当した記録X・Yを追加 | 一括送金を認める条件では、残額は0ドル。 |
| 7 | B1に充当したのは29.99ドル | 未配分の1セントを残す。 |
| 10 | 旧版A1への充当記録がある | 全体の計上を保留し、対象の版を確認する。 |
| 21 | 例4と同じ証拠で、提出ごとに支払いが必要な条件に変更 | 2件への充当を保留し、人が確認する。 |
| 22 | 別の例で、入金70ドルをすべてA2に充当 | この送金の残額は0ドル。B1の支払状況は分からない。 |

例3から4では証拠が増えました。例4と21で変わったのは判断に使うルールだけです。訂正前の回答、証拠の識別子、適用ルールを残すと、判断が変わった理由を後から追えます。

[架空の22例](../experiments/remittance-allocation/cases.json)と[検証コード](../experiments/remittance-allocation/check.mjs)で、入金未確認4件、全額未配分1件、一部配分3件、全額配分3件、要確認11件を検証しました。入力順を逆にしても、同じ識別子の証拠を重ねても結果は変わりません。未確認や矛盾のある残額はゼロと区別します。実際の送金や法令適合性の判定は行いません。

### 技術照会の集計

2027年1月1日 14:43:39（日本時間）時点で、米国47州、オーストラリア8窓口、カナダ2州の計57窓口に公開事例や手引きを尋ねました。過去に別のテーマで連絡した機関の専門部署を含みます。自動返信は8件で、そのうち4件に回答時期の目安がありました。ほかの49件は到達未確認です。不達通知、実質回答、技術評価、正式受理は確認されていません。実際の財産報告や送金は行っていません。
