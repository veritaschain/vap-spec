# VAP technical enquiries about model changes

**16 December 2026, 21:58 JST (12:58 UTC)** · First-party record by
VeritasChain Standards Organization (VSO), operated by VeritasChain Co., Ltd.
[日本語](#日本語)

**18 of the 117 enquiries** VSO opened on 14 December received a direct reply.
Those 18 enquiries account for **23 messages from staff**. VSO is awaiting
97 first replies and 5 follow-ups. None of the replies included a technical
validation of VAP.

## What changed since 15 December

Since the [17:40 JST update][last], seven contacts replied for the first time
and three sent further replies. VSO sent nine more emails. Two enquiries in
the latest exchange illustrate why the count of replies differs from the count
of enquiries.

- A team that had already acknowledged receipt could not take up the e-money
  screening proposal. It suggested approaching payment service providers or
  electronic money issuers directly and confirmed that no enquiry form was needed.
- A first reply on data minimisation pointed to a sandbox application route.
  The team had no capacity to advise on the example at present.

VSO thanked both teams and closed both enquiries. Only the second added to the
number of enquiries with a direct reply. VSO made no commitment
to contact providers or apply to the sandbox.

Another reply addressed change control. If an alert points to an earlier
approval, can the firm show which release it authorised, how it tested the
change and how it checked the impact on customers? The response discussed
what a firm should be able to explain. It left the technical cause open.

## Question for reviewers

Can an auditor establish that a particular model was approved **before** it
ran? In the [synthetic LTEP-CA01 case](../experiments/ltep/ca01/README.md),
eight signatures verify and nine digest references match. The approval
record states 09:58 UTC. The deployment observer recorded 10:00, and the
archive first observed the signed approval at 10:03. Allowing for the
archive clock's one-second tolerance, the signed approval existed by
10:03:01. The signature could have been made before or after deployment.

VSO asked regulators, innovation teams and research organizations which
evidence they would examine and where to direct a technical discussion.
The enquiries concern the [VAP v1.2 draft](../spec/v1.2/VAP_Framework_Specification.md).
The [recorded experiments](../experiments/ltep/ca01/first-party-results.md)
show how to test the example.

The [offline review guide](../research-distribution/2026-12-14-vap-review/README.md) includes the case note
and draft specification as PDFs. Its separate exercise on missing observations is outside the enquiry count.

## Status of the 14 December enquiries

Each column counts each enquiry once, by its status at that time (JST).
The first six rows make up the **102 enquiries still awaiting a reply** in
the latest column. The earlier figures come from the [14 December record][previous]
and the [02:00][morning] and [17:40][last] updates on 15 December.

| Status | 14 Dec, 23:12 | 15 Dec, 02:00 | 15 Dec, 17:40 | 16 Dec, 21:58 |
| --- | ---: | ---: | ---: | ---: |
| Awaiting a first direct reply | 109 | 105 | 104 | 97 |
| Receipt acknowledged, further handling pending | 2 | 2 | 2 | 2 |
| Material sent, awaiting a response | 1 | 2 | 2 | 1 |
| Proposed call awaiting confirmation | 0 | 1 | 1 | 0 |
| VSO clarified scope, awaiting follow-up | 0 | 0 | 1 | 1 |
| Written feedback requested in place of a call | 0 | 0 | 0 | 1 |
| Eligibility guidance received | 1 | 1 | 1 | 1 |
| Limits on individual advice clarified | 2 | 2 | 2 | 5 |
| Another authority identified | 0 | 1 | 1 | 1 |
| Prior forwarding confirmed | 0 | 1 | 1 | 1 |
| Call cancelled, scheduling closed | 0 | 0 | 0 | 1 |
| References received after submitting a checklist | 0 | 0 | 0 | 1 |
| General feedback on change control received | 0 | 0 | 0 | 1 |
| Proposal declined, alternative route suggested | 0 | 0 | 0 | 2 |
| Inactive mailbox | 1 | 1 | 1 | 1 |
| Unresolved delivery failure | 1 | 1 | 1 | 1 |
| **Total** | **117** | **117** | **117** | **117** |

### How VSO counted the messages

- **117 enquiries** comprised 84 new proposals, 7 VAP follow-ups and 26
  introductions to VAP after earlier VCP correspondence. Later enquiries,
  including the separate question about a formal letter, are outside this count.
- **142 outgoing emails** comprised 128 on 14 December, 10 on 15 December
  and 4 on 16 December. These include resends and follow-ups. One of the
  seven delivery failures remains unresolved.
- **23 direct replies** include multiple messages about the same enquiry.
  The 14 automatic responses and two calendar notices are separate.

The [14 December record][earlier] and [15 December account][morning] document
the earlier replies. One request for supporting material led VSO to share
[its tests with synthetic data][tests].

A sent message alone cannot confirm delivery. The
[proposed counting criteria, §4](2026-10-24-counting-criteria.md#4-submission-to-a-regulatory-authority)
describe separate evidence for a regulatory submission. This record makes no
count of regulatory submissions and establishes no approval, adoption,
implementation or conformance. Correspondence and recipient details remain private.

---

## 日本語

**2026年12月16日 21時58分（日本時間）時点**。VeritasChain株式会社が運営する
VeritasChain Standards Organization（VSO）が12月14日に送った照会117件のうち、
**18件に担当者から計23通の返信**があった。初回返信待ちは97件、次の連絡待ちは5件。
VAPの技術的な妥当性を検証したとの報告はない。

### 15日17時40分からの変化

[前回集計][last]以降、7件に初めて返信があり、すでに返信のあった3件にも続報が届いた。
VSOが追加で送ったメールは9通。直近の2件は、同じ照会への続報と初回返信の違いを示している。

- 電子マネー取引の監視に関する提案では、先に受領を連絡していた窓口から、今回は対応が難しく、
  照会フォームの提出も不要との回答があった。決済サービス事業者や電子マネー発行者に直接相談する方法を案内された。
- 個人データの最小化に関する照会には、今回初めて返信があった。現時点では個別に助言する余力がなく、
  サンドボックスへの申請方法を案内された。

VSOは両方の窓口にお礼を伝え、照会を終えた。返信のあった照会の件数に新たに加わったのは後者だけ。
事業者への相談やサンドボックスへの申請は約束していない。

別の回答では、アラートが古い承認記録を参照していた場合の変更管理が話題になった。
どの版の稼働を承認し、変更後の動作と顧客への影響をどう確かめたかを、事業者が説明できるかが論点となった。
技術的な原因についての判断は示されていない。

### 技術照会の内容

稼働したモデルが稼働前に承認されていたと、第三者はどこまで確認できるか。
[合成事例 LTEP-CA01](../experiments/ltep/ca01/README.md) では、署名8件を検証でき、
ハッシュ値の参照9件が一致する。承認記録の記載時刻は9時58分、デプロイの観測は
10時、保管機関が署名済みの承認記録を初めて観測したのは10時3分だった（すべてUTC）。
保管機関の時計の誤差を考慮すると、10時3分1秒までに署名済みの承認記録が存在したことは
確認できる。デプロイ前に署名されたかどうかは、この証拠だけでは判断できない。

VSOは規制当局、イノベーション窓口、研究機関などに、検討すべき証拠や適切な相談先を照会した。

[オフライン閲覧ガイド](../research-distribution/2026-12-14-vap-review/README.md#日本語)から、
CA01の事例と仕様書をPDFで入手できる。同梱の観測に関する演習は照会件数に含めていない。

### 12月14日の照会に対する回答状況

各時点で照会1件を1つの区分に計上した。最新列の上から6行が**回答待ちの計102件**に当たる。
過去の数値は[14日23時12分][previous]、[15日2時][morning]、[同日17時40分][last]の記録による。
時刻はすべて日本時間。

| 状況 | 14日23時12分 | 15日2時00分 | 15日17時40分 | 16日21時58分 |
| --- | ---: | ---: | ---: | ---: |
| 初回返信待ち | 109 | 105 | 104 | 97 |
| 受領連絡後の対応待ち | 2 | 2 | 2 | 2 |
| 資料送付後の回答待ち | 1 | 2 | 2 | 1 |
| 面談候補の確認待ち | 0 | 1 | 1 | 0 |
| 趣旨を説明後、次の連絡待ち | 0 | 0 | 1 | 1 |
| 面談を辞退し、メールでの回答待ち | 0 | 0 | 0 | 1 |
| 参加条件の案内を受領 | 1 | 1 | 1 | 1 |
| 窓口の対応範囲を確認 | 2 | 2 | 2 | 5 |
| 別の所管当局の案内を受領 | 0 | 1 | 1 | 1 |
| 別の当局への転送を確認 | 0 | 1 | 1 | 1 |
| 面談の取消を確認し、調整を終了 | 0 | 0 | 0 | 1 |
| チェックリスト提出後、参考規定の案内を受領 | 0 | 0 | 0 | 1 |
| 変更管理に関する一般的な見解を受領 | 0 | 0 | 0 | 1 |
| 今回は対応困難、別の相談方法の案内を受領 | 0 | 0 | 0 | 2 |
| 窓口停止 | 1 | 1 | 1 | 1 |
| 不達未解決 | 1 | 1 | 1 | 1 |
| **合計** | **117** | **117** | **117** | **117** |

### 照会とメールの数え方

- **照会117件**の内訳は、新規提案84件、VAPの既存相談7件、VCPの連絡先へのVAPの紹介26件。
  公式書簡の提出形式に関する別件など、15日以降に始めた照会は含めていない。
- **送信142通**の内訳は、14日128通、15日10通、16日4通。再送と同じ照会への返信を含む。
  不達通知7件のうち1件は未解決。
- **担当者からの返信23通**には、同じ照会への複数回の回答も含む。自動応答14通と会議通知2通は別に扱った。

[14日の記録][earlier]と[15日2時時点の記録][morning]に、それまでの回答の経緯をまとめた。
そのうち1件では、依頼を受けて[合成データによる試験][tests]を共有した。

送信記録だけでは相手先での受領は確認できない。
[集計基準案の第4項](2026-10-24-counting-criteria.md#4-submission-to-a-regulatory-authority)
を踏まえ、この記録では規制当局への提出件数を集計していない。
承認、採用、実装、適合性のいずれも示さない。宛先と通信内容は非公開とする。

[earlier]: https://github.com/veritaschain/vap-spec/blob/e1b3d7489efa23e788ebb03e32d5181e6300acde/disclosures/2026-12-14-vap-outreach.md
[previous]: https://github.com/veritaschain/vap-spec/blob/3b4fab86d62261661716b2782f9f056c4ba82b0b/disclosures/2026-12-14-vap-outreach.md
[morning]: https://github.com/veritaschain/vap-spec/blob/a06626ed5e8689caebe1172aeb089a8904274090/disclosures/2026-12-14-vap-outreach.md
[last]: https://github.com/veritaschain/vap-spec/blob/a6243b40575197064fd29e77982c9497f0e522f6/disclosures/2026-12-14-vap-outreach.md
[tests]: ../experiments/ltep/ca01/first-party-results.md#attempt-coverage-and-custody
