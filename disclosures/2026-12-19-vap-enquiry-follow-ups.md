# Which build produced the quote?

**19 December 2026, 05:00 JST** · [日本語](#日本語) · [Enquiry totals][totals]

A public rating manual can help a reviewer check how an insurer calculated a premium.
Which software build assigned the risk class for one particular quote?

## Where to look

In the [first exchange][earlier], staff pointed to public rating manuals. VeritasChain
Standards Organization (VSO) thanked the team and explained that identifying the build
would require a record linking it to the quote.

In a second reply, the team said the insurer keeps that link. A public filing may
include it if the insurer has disclosed it. The team said proprietary details may
remain unavailable. The reply identified where to look. It supplied no quote or
build record, and VSO sent no further email.

## What would establish the link?

Suppose two builds share a version label. In VSO’s [synthetic approval test][test],
a reviewer can distinguish them by comparing the manifest digests. A separate
observation shows which build started. To identify the build that produced a quote,
the reviewer still needs to connect **that quote to that run**. For example, a quote
record could carry the same run identifier as the execution record containing the
build digest. A public manual alone leaves that question open.

VSO reran the seven approval scope tests. All seven passed. The tests used synthetic
data. They did not reproduce a real quote or establish that any insurer uses this design.

## Count

Since the [02:02 JST snapshot][previous], the [17 December group][totals] went from
33 to 34 staff replies. The overall count rose from **81 to 82 replies**. The number of institutions
that replied stayed at 73. The enquiry was already closed. The totals remain
1,026 institutions contacted, 1,120 emails sent and 956 enquiries awaiting a reply.

VSO prepared this summary with AI assistance. The correspondence remains private.
The reply provides no evidence of validation, approval or adoption of VAP.

---

## 日本語

**2026年12月19日 5時00分（日本時間）時点** · [照会集計][totals-ja]

### この見積もりに使ったソフトウェアはどの版か

公開の料率マニュアルは、保険料の計算方法を確かめる手がかりになる。
では、ある見積もりでリスク区分を判定したソフトウェアの版は、どうすれば分かるだろうか。

### 記録の保管先

[最初のやり取り][earlier-ja]で、担当者から公開の料率マニュアルを案内された。
VeritasChain Standards Organization（VSO）はお礼を伝え、使った版を特定するには
個別の見積もりとその版を結ぶ記録が必要だと説明した。

2通目の返信によると、この対応関係を保管するのは保険会社だ。保険会社が開示していれば
公開の届出資料に含まれることもあるが、営業秘密に当たる技術情報は公開されない場合がある。
記録の所在についての説明があり、個別の見積もりや版の記録は提供されなかった。VSOは追加のメールを送っていない。

### 見積もりと実行を結ぶには

同じ版名のビルドが二つあるとする。VSOの[承認に関する模擬試験][test]では、
対象ファイルの一覧を記したマニフェストのハッシュ値で両者を区別できる。どちらが起動したかは別の観測記録で確かめる。
個別の見積もりにどちらを使ったかを知るには、さらに**その見積もりと実行を結ぶ記録**が必要になる。
例えば、見積もりの記録とビルドのハッシュ値を含む実行記録に、同じ実行識別子を残す方法がある。
公開の料率マニュアルだけでは、この対応関係は分からない。

VSOが承認の対象を確認するテスト7件を再実行したところ、全件が想定どおりの結果になった。
模擬データを使った試験で、実際の見積もりの再現や保険会社での採用状況の確認は行っていない。

### 集計

[2時02分時点][previous]から、[12月17日に照会したグループ][totals-ja]の担当者の返信は33通から34通に増えた。
全体の返信は**81通から82通**に増え、返信した機関数は73のまま。すでに完了していた照会のため、
照会先1,026機関、送信1,120通、回答待ち956件は変わらない。

VSOはAIの補助を受けてこの要約を作成した。個別の通信内容は非公開とした。
今回の返信はVAPの検証、承認、採用を示すものではない。

[totals]: 2026-12-16-vap-enquiries.md#how-to-read-the-figures
[totals-ja]: 2026-12-16-vap-enquiries.md#照会を始めた日ごとの集計
[previous]: https://github.com/veritaschain/vap-spec/blob/ddbf99263c1be7004574e247450794d55af79e1f/disclosures/2026-12-16-vap-enquiries.md
[earlier]: 2026-12-18-vap-review-questions.md#what-the-correspondence-covered
[earlier-ja]: 2026-12-18-vap-review-questions.md#照会への回答とvsoの対応
[test]: ../experiments/ltep/ca01/first-party-results.md#approval-scope
