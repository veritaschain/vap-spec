# VSO's correspondence with ITU-T in 2026

**28 December 2026** · First-party record by VeritasChain Standards Organization
(VSO), operated by VeritasChain Co., Ltd. Prepared with AI assistance from the
emails held by VSO. Not independently reviewed. · [日本語](#日本語)

VSO sent one liaison statement to ITU-T Study Group 17 (SG17) in August 2026.
**The reply said that SG17 planned no follow-up, and the document was not
registered in the ITU-T database.** VSO has since joined the mailing list of an
SG17 focus group, FG-TIDA, and has no record of submitting a contribution to it.

No ITU-T group has adopted, endorsed or technically assessed the Verifiable AI
Provenance Framework (VAP), and VSO has no liaison relationship with ITU-T.

## Correction to earlier wording

This repository said that the liaison statement was "returned by the TSB", the
ITU-T secretariat. The emails do not say that. They record a review with no
follow-up planned, and a separate answer that the document was not registered.

The specification also says that the statement was measured against "a
demonstrated interoperability requirement". The reply did not use the word
"demonstrated". It named three things that could have justified new work, joined
by "or", and found none of them in the material.

The [README](../README.md#recorded-status) now follows the emails. The text of
[VAP v1.2](../spec/v1.2/VAP_Framework_Specification.md) §11.4 and Appendix D
(F-1) is fixed by digest and stays as published, with a
[known-issues entry](../spec/v1.2/README.md#known-issues-in-v12-informative).

## The liaison statement to SG17

| Date (UTC) | From | What the email records |
| --- | --- | --- |
| 16 August, 02:21 | VSO | Sent VSO-LS-SG17-001 to the SG17 secretariat, addressed to Question 7/17 with copies to Questions 16/17 and 10/17. For information. No action or reply date requested |
| 17 August, 09:29 | SG17 secretariat | SG17 had reviewed the information and planned no follow-up |
| 17 August, 09:37 | VSO | Accepted the assessment and asked whether the document had been registered |
| 17 August, 09:41 | SG17 secretariat | It was not registered in the ITU-T database |

The reply called the evidencing of human oversight an interesting issue. It gave
these reasons for taking no action:

- The current work programme foresees no new work on the framework or its
  evidence mechanisms.
- The statement mainly presented an approach developed within VSO. It asked for
  no action, collaboration or new study item.
- The topics may overlap with activities in other standards bodies and industry
  groups.
- The material did not present a well-defined standardization problem, an
  interoperability requirement or implementation experience that would justify
  new work.

The reply cites no meeting or document number. VSO told the secretariat that it
would return only with material that meets those three points. As of today it has
no external implementation to report, so it has not returned.

### Reading the statement today

The [PDF as sent](../research-distribution/2026-08-16-itu-t-sg17/VSO-LS-SG17-001_v1.0.pdf)
is unchanged: 64,555 bytes, SHA-256
`953c7f5a66b3fb5040d56878b258ce45148adf794d7f487027ce9d59e1c750e5`.
The document states that it is not confidential and has no distribution
restriction. Three points need to be read with later information:

- **"Current published specification" (§5).** The statement describes VAP v1.2
  this way. This repository first published v1.2 Draft 3 on
  [28 September 2026](https://github.com/veritaschain/vap-spec/commit/1267670a7f46284e141d190e802eb93bdee092e6),
  six weeks after the statement was sent.
- **Divergent record sets (§5.1).** The statement says that a verifier holding
  the anchor can detect different record sets shown to different parties. Whether
  that holds depends on the anchor target. See the
  [known issue recorded on 4 December](../spec/v1.2/README.md#known-issues-in-v12-informative).
- **Description of VSO (§2).** VSO is an initiative operated by VeritasChain Co.,
  Ltd., a Japanese company. The statement does not say so.

## FG-TIDA

The ITU-T Focus Group on Trust and Identity for Humans and Agentic AI
([FG-TIDA](https://www.itu.int/en/ITU-T/focusgroups/tida/Pages/default.aspx))
works under SG17.

| Date (UTC) | What the emails record |
| --- | --- |
| 26 October | VSO asked to join the mailing list |
| 30 October | The secretariat confirmed that VSO had been added |
| 15 November | VSO asked which working group suits a discussion of evidence for AI-agent actions, and whether a written contribution can be considered if its author does not attend |
| 4 December | VSO asked about the deadline, the submission route and written participation for the January 2027 meeting |

VSO found no direct reply to the last two emails as of 28 December. The
[TIDA DataTracker](https://tida-datatracker.org/) now answers the question about
the deadline: 19 January 2027, 23:59 UTC, for the meeting in Geneva on
26–27 January.

Being on the mailing list is not membership of ITU-T, and it implies no view by
the focus group on VAP.

## What this record leaves out

The emails are summarised, not reproduced, and the people who wrote them are not
named. The record covers the liaison statement to SG17 and the messages about
FG-TIDA only. VSO's [notice of 23 January 2026](https://veritaschain.org/vso/announcements/#2026-01-23-bfb7577955)
about a discussion with the SG17 chair is a separate event. It created no liaison
relationship.

No requirement, field, conformance level or published count changes.

---

## 日本語

### 2026年のITU-Tとのやり取り

**2026年12月28日** · VeritasChain株式会社が運営する VeritasChain Standards
Organization（VSO）による第一者の記録。VSOが保管するメールをもとに、AIの支援を受けて
作成した。独立したレビューは受けていない。

VSOは2026年8月、ITU-T 第17研究委員会（SG17）にリエゾン文書を1通送った。
**回答は「SG17として対応は予定しない」というもので、文書はITU-Tのデータベースに
登録されていない。** その後、SG17の下にあるフォーカスグループ FG-TIDA の
メーリングリストに加わったが、寄書を提出した記録はない。

ITU-Tのいずれのグループも、Verifiable AI Provenance Framework（VAP）を採択、支持、
技術評価していない。VSOとITU-Tの間にリエゾン関係はない。

### これまでの表記の訂正

このリポジトリは、リエゾン文書が事務局（TSB）から「返送された（returned by the TSB）」と
書いていた。メールにそのような記載はない。書かれているのは、内容を検討したうえで対応を
予定しないという回答と、文書は登録されていないという別の回答である。

仕様書は、判断の基準の一つを「実証された（demonstrated）相互運用性の要件」とも書いている。
回答に「実証された」という語はない。回答は、新しい作業を正当化しうるものを三つ「または」で
並べ、送付資料にはいずれも見当たらないとした。

[README](../README.md#recorded-status)はメールの内容に合わせて改めた。
[VAP v1.2](../spec/v1.2/VAP_Framework_Specification.md) の §11.4 と付録D（F-1）は
ハッシュ値で固定しているため公開時のまま残し、
[既知の問題](../spec/v1.2/README.md#known-issues-in-v12-informative)に記載した。

### SG17へのリエゾン文書

| 日時（UTC） | 送信者 | メールの内容 |
| --- | --- | --- |
| 8月16日 02:21 | VSO | VSO-LS-SG17-001 をSG17事務局に送付。宛先は課題7/17、写しは課題16/17と10/17。情報提供が目的で、対応も回答期限も求めていない |
| 8月17日 09:29 | SG17事務局 | SG17は内容を検討し、対応を予定しない |
| 8月17日 09:37 | VSO | 評価を受け入れ、文書が登録されたかを照会 |
| 8月17日 09:41 | SG17事務局 | ITU-Tのデータベースには登録されていない |

回答は、人による監督を証拠で示すという論点を興味深いものとしたうえで、対応しない理由を
次のように挙げた。

- 現在の作業計画は、このフレームワークや証拠の仕組みに関する新しい作業を予定していない。
- 文書の中心はVSO内部で開発した手法の紹介で、対応、協力、新しい研究項目のいずれも
  求めていない。
- 取り上げた論点は、他の標準化団体や業界団体の活動と重なる可能性がある。
- 新しい作業を正当化するだけの、明確な標準化課題、相互運用性の要件、実装経験の
  いずれも示されていない。

回答に会合名や文書番号の記載はない。VSOは、この三点を満たす資料がそろった場合に限って
改めて提出すると伝えた。現時点で報告できる外部実装はなく、再提出はしていない。

#### いま読むときの注意

[送付したPDF](../research-distribution/2026-08-16-itu-t-sg17/VSO-LS-SG17-001_v1.0.pdf)は
そのまま掲載した（64,555バイト、SHA-256
`953c7f5a66b3fb5040d56878b258ce45148adf794d7f487027ce9d59e1c750e5`）。
文書自体に、機密情報を含まず配布制限もないと明記している。次の三点は、その後の情報と
あわせて読む必要がある。

- **「現在公開されている仕様」（§5）**：文書はVAP v1.2をこう呼んでいる。このリポジトリが
  v1.2 Draft 3 を最初に公開したのは
  [2026年9月28日](https://github.com/veritaschain/vap-spec/commit/1267670a7f46284e141d190e802eb93bdee092e6)で、
  送付の6週間後である。
- **相手ごとに異なる記録の提示（§5.1）**：文書は、アンカーを持つ検証者なら検出できると
  している。実際に検出できるかどうかはアンカー先による。
  [12月4日に記録した既知の問題](../spec/v1.2/README.md#known-issues-in-v12-informative)を参照。
- **VSOの説明（§2）**：VSOは日本の会社である VeritasChain株式会社が運営する取り組みである。
  文書にはその記載がない。

### FG-TIDA

「人とエージェント型AIのための信頼とアイデンティティに関するフォーカスグループ」
（[FG-TIDA](https://www.itu.int/en/ITU-T/focusgroups/tida/Pages/default.aspx)）は、
SG17の下で活動している。

| 日付（UTC） | メールの内容 |
| --- | --- |
| 10月26日 | VSOがメーリングリストへの参加を依頼 |
| 10月30日 | 事務局が登録の完了を連絡 |
| 11月15日 | AIエージェントの行動に関する証拠を議論するにはどの作業部会が適切か、著者が出席しない寄書も検討されるかをVSOが照会 |
| 12月4日 | 2027年1月の会合について、提出期限、提出経路、書面での参加方法をVSOが照会 |

最後の2通への直接の返信は、12月28日時点で見つかっていない。期限については
[TIDA DataTracker](https://tida-datatracker.org/) に掲載がある。1月26〜27日の
ジュネーブ会合に向けた提出期限は、2027年1月19日 23:59（UTC）である。

メーリングリストへの登録はITU-Tの会員資格ではなく、VAPに対するフォーカスグループの見解を
示すものでもない。

### この記録に含めていないもの

メールは要約であり、原文は転載していない。書き手の氏名も記していない。対象は、SG17への
リエゾン文書とFG-TIDAに関するやり取りに限る。SG17議長との対話に関する
[2026年1月23日のお知らせ](https://veritaschain.org/vso/announcements/#2026-01-23-bfb7577955)は
別の出来事で、これによってリエゾン関係が生じたわけではない。

要件、フィールド、適合レベル、公表済みの件数はいずれも変わらない。
