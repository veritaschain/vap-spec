# Do two receipts mean the model started twice?

**19 December 2026** · [日本語](#日本語) · [Enquiry totals at 02:02 JST][totals]

A deployment times out. The retry succeeds. The administrator now has two receipts
for the same software. Did the second request start another copy?

Look for the **start identifier** recorded by the system that ran the software.
In the [VSO exercise][retry], each start gets a unique identifier. A second delivery
of a receipt keeps that identifier. The software digest can be the same on every start.

| Records for the same operation and release | What the reviewer can establish |
| --- | --- |
| Two copies of the same receipt for S1 | One observed start. To rule out a second start, the records must cover the entire retry window. |
| S1 and S2, both linked to the same attempt | Two distinct starts. One attempt can cause both. |
| S1 linked to attempt A in one receipt and to B in another | The records conflict. Resolve the conflict before relying on a count. |

VeritasChain Standards Organization (VSO) reran the [eight retry tests][tests] locally.
All eight passed. The tests use simulated starts and assume the destination records
are trustworthy. The original sample’s runtime record lacks an attempt identifier.
The exercise cannot tell us whether that deployment involved a retry.

## What staff said and what VSO did

Since the [08:50 JST count on 18 December][previous], eighteen institutions have sent one staff reply each.
Seventeen replied for the first time in this series. The reply on a phased rollout followed
an earlier request for clarification. VSO sent fifteen emails in response to staff.

| Topic | Staff reply | VSO’s response or next step |
| --- | --- | --- |
| Model update after a timeout | After an earlier automatic acknowledgement, the team asked for more detail. | VSO explained how start identifiers distinguish a repeated confirmation from a second start. It asked for public guidance on keeping deployment records without retaining customer messages. [24 December follow-up](2026-12-16-vap-enquiries.md#did-the-retry-start-the-model-again) |
| Price before a correction | The office said it would consider the enquiry. | VSO clarified that the seller edits the price. It asked whether a capture should include the seller, product code, page address, earlier price, date, time and time zone. Guidance is pending. |
| Household electricity estimate | Staff explained how monthly use and household category affect the choice of rates. | VSO thanked the office and proposed checking the rates against the schedule, then using a screen capture to check whether both rates and their hours appeared. |
| Deletion by a service provider | Staff pointed to general guidance on intermediaries. | VSO thanked the office and explained that a statement covering active files leaves [backup deletion][copies] unresolved. |
| Deletion of source text and translations | A staff member acknowledged this specific enquiry and gave an estimated response time. | VSO acknowledged the timing and awaits an answer. |
| Scope, referrals and other correspondence (nine replies) | Examples included requests outside an office’s remit, an earlier referral of VCP material, a suggestion to try a different team and a decision to decline further discussion. | VSO sent nine thank-you emails. It sent no new enquiry to the suggested team. |
| Custody of records | A service team said it did not hold the records in question. It did not say how to identify the model used for a decision. | VSO recorded the reply. It came from a no-reply address, so VSO sent no follow-up. |
| Formal submission procedure | Staff explained how to submit a signed letter with supporting documents. | VSO acknowledged the instructions. It has yet to decide whether to proceed. It submitted no letter or supporting documents. |
| Archive renewal and a viewer advisory (two replies) | One office explained the limits of its certification remit. The other described purchasing procedures. | VSO recorded both replies. Neither addressed the technical question. VSO sent no further email on either. |

A separate enquiry also concerned duplicate receipts. VSO sent one email after a
standard acknowledgement to ask what records a reviewer could request. That enquiry
still awaits a first staff reply. The earlier acknowledgement for the model update
in the table was already in the count. A web form confirmation put another enquiry
back on the list awaiting a further reply.

A third notice described a different submission procedure. VSO could not confirm
staff authorship and counted it as an administrative notice. VSO put the enquiry
on hold without resubmitting it. Automatic responses to thank-you messages added
nothing to the totals.

Two replies on scope and referrals left technical questions open. In VSO’s [timing example][timing], an accurate answer
arrives after the decision. It cannot have informed that decision. In the
[publication exercise][display], a decision to hold an edit leaves open
which edition a reader could download. A dated copy from the public page would
help answer that question. VSO supplied these examples. Neither office reported evaluating them.

For the pricing questions, a capture establishes what appeared in one viewing context.
Identifying the operation that changed the page requires [separate evidence][display].
A capture alone cannot establish what another viewer saw or understood.

The procedural reply left the technical question about an update open. In VSO’s
[approval exercise][approval], two builds share a version label. In two trials the same
build starts, but the system checks a different approval in each. To distinguish the
trials, a reviewer needs the identifier of the approval the system actually checked.
The earlier automatic acknowledgement of that enquiry was already in the count.

In [VSO’s example][decision], the start record contains the digest of the build that ran.
To identify the build that produced a particular result, a reviewer also needs a record
linking that result to the run.

## How the count changed

| Measure | 18 Dec, 08:50 JST | Change | 19 Dec, 02:02 JST |
| --- | ---: | ---: | ---: |
| Institutions contacted | 1,026 | 0 | 1,026 |
| Emails sent | 1,104 | +16 | 1,120 |
| Institutions with a staff reply | 56 | +17 | 73 |
| Staff replies | 63 | +18 | 81 |
| Enquiries with an automated or standard administrative notice | 148 | +3 | 151 |
| Awaiting a first reply | 954 | −19 | 935 |
| Awaiting a further reply | 18 | +3 | 21 |
| All enquiries awaiting a reply | 972 | −16 | 956 |

Nineteen enquiries left the list awaiting a first reply. Seventeen received a first
staff reply, one delivery failed after two delay notices and one enquiry went on
hold after a procedural notice. The request for a signed letter is already among
the seventeen first replies. Four enquiries joined the list awaiting a
further reply. They concerned the model update after a timeout, a price correction,
translation records and a web form submission. The phased rollout enquiry left that list.

## Separate group

VSO tracks 88 other initial emails outside the table. By the 19 December
count, two institutions in this group had sent their first staff replies
since 08:50 JST on 18 December. VSO replied once to each and closed both
exchanges. One office declined technical review
of a software version question. VSO clarified the scope of that question.
In the other exchange, VSO sent a thank-you. A third office acknowledged
receipt. At that point, VSO was still waiting for a staff reply.

Neither of the two exchanges added a technical validation result.

**21 December update.** One more office replied for the first time. The question
concerned the difference between a software release date and when a site first
used that release. The office said the proposed test fell outside its remit.
VSO thanked the office and closed the enquiry. The reply clarified the scope
of the office’s work and gave no assessment of the test.

[VSO’s two-site example](2026-12-21-vap-payment-count.md#when-did-a-site-first-use-a-release)
shows why two copies of a receipt from one site cannot establish which build ran at the other.

**22 December update.** Two more institutions sent their first staff replies.
VSO replied to one. The other office pointed to general guidance without
assessing the proposed test. VSO matched that response to the same enquiry
as an earlier automatic acknowledgement and counted one staff reply.
VSO sent no follow-up on that enquiry.

**23 December update.** The office that had sent only a receipt notice by
19 December sent its first staff reply. It explained that technical
review of VAP fell outside its remit and suggested other places to ask.
VSO thanked the office and closed the exchange. The earlier notice and
the reply concern one enquiry. Only the reply counts as a staff response.

The figures below are cumulative. Each institution counts once in the fourth
column, even when its staff send several replies. These figures stay outside
the main enquiry totals.

| As of (JST) | Initial emails | VSO follow-ups | Institutions replying | Staff replies |
| --- | ---: | ---: | ---: | ---: |
| 19 December | 88 | 9 | 7 | 10 |
| 21 December | 88 | 10 | 8 | 11 |
| 22 December | 88 | 11 | 10 | 13 |
| 23 December | 88 | 12 | 11 | 14 |

### Does a missing receipt mean the installation failed?

In VSO’s proposed exercise, a rollout list names three simulated devices,
A, B and C. A sends two installation receipts and C sends one. Counting
receipts gives three. [Matching the identifiers](2026-12-16-vap-enquiries.md#can-three-records-cover-only-two-attempts)
shows that none covers B.

B’s installation is **unconfirmed**. The update might have succeeded
even if the receipt never arrived. To establish a failed attempt, look for
a failure recorded by the installer for B, the same release and the same
attempt. A later retry could have a different outcome. The office did
not assess this example or report a test result.

### What can a later retry establish?

**24 December update.** VSO sent one new enquiry to a different contact
about the three devices above. VSO asked what evidence would distinguish
a missing receipt from a failed or successful installation, and who could
review the proposed exercise. As of 20:09 JST, VSO was awaiting a reply.
This email falls outside both the group of 88 initial emails and the
[six groups contacted on 24 December](2026-12-24-vap-professional-review.md#six-groups-of-enquiries).

Suppose B reports success on a retry. The log can pass its integrity checks
and still leave the first attempt unresolved. Compare these possible records
for the same device and release. Assume the installer reliably identifies
each attempt and reports its outcome accurately.

| Record for B | What it establishes about the first attempt |
| --- | --- |
| The rollout list names B. Only the retry reports success. | The first outcome remains unknown. |
| The installer records a failure for the first attempt, then success for the retry. | The first attempt failed. The retry succeeded. |
| A delayed receipt records success and identifies the first attempt. | The first attempt succeeded even though the receipt arrived late. |

These are illustrative records. VSO proposed the device exercise and has
no test results to report for it.

## Was the check run?

In a separate exchange, VSO reviewed how a local test report described its limits.
VSO sent comments on the wording and did not run the other party’s test.
This exchange falls outside both enquiry counts.

A verifier can confirm that a record contains the expected status for a skipped
acceptance check. This comparison leaves open whether the recipient accepted the package.
VSO suggested reporting the check as `NOT_RUN` and the claim of acceptance as
`WITHHELD`. If the record is missing and the reviewer cannot tell whether the check
ran, the assessment is `BLOCKED` until evidence is available. Look for an execution
log before classifying the check as skipped.

The [21 December follow-up](2026-12-21-vap-review-findings.md) compares the public draft fields
with the description of the test. It also separates a file check from an assessment of the whole batch.

VSO reran its own [nine receipt tests][receipt-tests]. All nine passed. In cases 4 and 6
the renewal signature verifies. In case 4, the first receipt is present and its digest
differs from the one in the renewal. In case 6, the first receipt is missing, so the
reviewer cannot compare the two digests. Of these two cases, only case 4 establishes a mismatch.

VSO prepared this summary with AI assistance. No office reported validating VAP.
Receipt and referral establish neither approval nor adoption. VSO keeps correspondence
and identifying details private.

---

## 日本語

**2026年12月19日** · [日本時間2時02分時点の照会集計][totals-ja]

### 受領記録が2通あれば、モデルは2回起動したのか

ソフトウェアの配備がタイムアウトし、再試行は成功した。管理者の手元には同じソフトウェアの受領記録が2通ある。
再試行でもう一つ起動したかどうかを、どう確かめればよいだろうか。

手がかりは実行先が記録する**起動ごとの識別子**だ。[VSOの模擬試験][retry]では、起動するたびに別の識別子を割り当て、
同じ受領記録を再配信するときは元の識別子を保つ。ソフトウェアのダイジェストは何回起動しても同じ値になり得る。

| 同じ操作とリリースに関する記録 | 確認できること |
| --- | --- |
| S1の同じ受領記録が2通 | 観測できた起動は1回。2回目の起動がなかったと言うには、再試行を含む全期間の記録が必要。 |
| 同じ試行にS1とS2が対応 | 異なる起動が2回あった。1回の試行で両方が起こり得る。 |
| 一方の記録ではS1が試行Aに、もう一方では試行Bに対応 | 記録が矛盾するため、回数を確定する前に矛盾の解消が必要。 |

VeritasChain Standards Organization（VSO）が手元で[再試行のテスト8件][tests]を再実行し、全件が通った。
起動はすべて模擬で、実行先の記録を信頼できると仮定した。元のサンプルの実行記録には試行の識別子がないため、
その配備で実際に再試行があったかは、この試験では分からない。

### 担当者からの回答とVSOの対応

[12月18日8時50分の集計][previous]以降、18機関の担当者から各1通の返信があった。うち17機関は今回の照会で初めて返信した。
段階的な配備に関する1件は、先に補足を求められた照会への続報だった。VSOは担当者の返信に対して15通を送った。

| 論点 | 担当者からの回答 | VSOの対応と次の確認事項 |
| --- | --- | --- |
| タイムアウト後のモデル更新 | 自動受付の後、担当窓口から詳しい説明を求められた。 | 起動識別子を使って、同じ確認通知の再配信と2回目の起動を区別する例を伝えた。利用者のメッセージを保存せずに配備記録を残す方法について公表資料を尋ねた。[12月24日の続報](2026-12-16-vap-enquiries.md#再試行でモデルはもう一度起動したか) |
| 訂正前の販売価格 | 照会を検討するとの連絡があった。 | 価格を訂正するのは販売者だと補足した。画面の記録には販売者、商品コード、ページのURL、訂正前の価格、取得日時とタイムゾーンを含めればよいか尋ね、回答を待っている。 |
| 家庭向け電気料金の見積もり | 月間使用量と世帯区分が料金単価の選択にどう影響するか説明があった。 | お礼を伝えた。単価の選択は料金表と照合できる。両方の単価と適用時間が表示されたかは、別途画面の記録で確かめる。 |
| 委託先での削除 | 委託先の管理に関する一般的な資料を案内された。 | お礼とともに、稼働中のファイルだけを対象とした削除報告では[バックアップの削除][copies]は未確認と扱う旨を伝えた。 |
| 原文と翻訳文の削除 | 担当者から個別の受領連絡と回答時期の目安が届いた。 | 目安を了承し、回答を待っている。 |
| 対応範囲や窓口の案内など（9通） | 対応範囲外との説明、VCP資料の転送を終えたとの連絡、別の担当部署の案内、意見交換の辞退などがあった。 | 9機関にお礼を伝えた。紹介先への新規照会は行っていない。 |
| 記録の保管 | 窓口では対象の記録を保管していないとの回答があった。個別の判断に使ったモデルの特定方法には触れていなかった。 | 回答を記録した。送信専用アドレスからの連絡だったため、追加のメールは送っていない。 |
| 正式な提出手続き | 署名した文書と裏付け資料の提出方法について説明があった。 | VSOは案内を受け取った旨を伝えた。手続きに進むかは未定で、文書も資料も提出していない。 |
| 保管記録の更新と視聴者向けの告知（2通） | 1機関は認証業務の範囲を、もう1機関は調達手続きを説明した。 | いずれも技術的な質問への回答はなく、内容を記録した。追加のメールは送っていない。 |

受領記録の二重配信を扱った別の照会では、定型の受領通知を受けてVSOが1通送り、監査担当者がどの記録を求められるかを示す公表資料を尋ねた。
こちらは担当者からの初回返信を待っている。表のモデル更新に対する自動受付は前回までに集計しており、重ねて数えていない。
このほか、ウェブフォームの受付通知を受けた1件を再び続報待ちとした。

3件目は別の提出方法の案内だった。担当者が作成したか確認できず、事務連絡として数えた。
VSOは再提出せず、手続きの判断を保留している。お礼のメールへの自動返信は集計に加えていない。

対応範囲と窓口に関する2通では、技術的な問いが残った。
VSOの[時刻の例][timing]では、正しい回答でも判断の後に届けば、その判断には使えない。
[公開の模擬試験][display-ja]では、変更を保留した記録だけでは、読者がどの版をダウンロードできたかは分からない。
公開ページから取得したファイルを取得日時とともに保存すれば、確認の手がかりになる。いずれもVSOの例で、両機関から評価を行ったとの報告はない。

価格表示の例で、画面の記録から分かるのは、その閲覧条件で何が表示されたかだ。
変更を引き起こした操作を特定するには[別の証拠][display-ja]が要る。別の人が何を見てどう理解したかは、画面の記録だけでは分からない。

提出手続きの案内では、更新時の技術的な問いへの回答はなかった。VSOの[承認の模擬試験][approval]では、異なる二つのビルドが同じ版名を持つ。
2回の試行で同じビルドが起動しても、システムが照合した承認はそれぞれ異なった。両者を区別するには、実際に照合した承認の識別子が必要になる。
この照会への自動受付は以前の集計に含まれている。

[VSOの例][decision-ja]では、起動記録に実行したビルドのハッシュ値が残る。
個々の判断にどのビルドを使ったかを確かめるには、その判断と実行を結ぶ記録も必要になる。

### 集計の変化

| 項目 | 18日8時50分 | 増減 | 19日2時02分 |
| --- | ---: | ---: | ---: |
| 照会先の機関数 | 1,026 | 0 | 1,026 |
| 送信通数 | 1,104 | +16 | 1,120 |
| 返信した機関数 | 56 | +17 | 73 |
| 担当者の返信通数 | 63 | +18 | 81 |
| 自動通知または定型の事務連絡が届いた照会 | 148 | +3 | 151 |
| 初回返信待ち | 954 | −19 | 935 |
| 続報待ち | 18 | +3 | 21 |
| 回答待ちの合計 | 972 | −16 | 956 |

初回返信待ちから19件が外れた。17機関から初めて返信があり、遅延通知を2通受けていた1件で配信失敗が確定し、1件は事務連絡を受けて手続きの判断を保留した。
署名した文書の提出を求められた照会は、初めて返信のあった17件に含めた。
続報待ちにはタイムアウト後のモデル更新、販売価格、翻訳文の削除、ウェブフォームの4件が加わり、段階的な配備の1件が外れた。

### 別集計

上の表に含めていない初回送信88通について、12月18日8時50分から19日の集計までに2機関の担当者から初めて返信があった。
VSOは各機関に1通ずつ返信し、両方のやり取りを終えた。1機関からはソフトウェアのバージョンに関する技術的な確認は
対応範囲外との回答があり、VSOは質問の趣旨を補足した。もう1機関にはお礼を伝えた。
このほか、別の1機関から受付の事務連絡があった。12月19日時点では担当者の回答を待っていた。

この2件で新たな技術検証の結果は得られていない。

**12月21日追記**

別の1機関から初めて返信があった。ソフトウェアの公開日と各拠点でその版を初めて使った日を
区別する試験について、担当範囲外との説明を受けた。VSOはお礼を伝えて照会を終えた。
回答は担当範囲の説明に限られ、試験への評価はなかった。

[VSOの2拠点の例](2026-12-21-vap-payment-count.md#各拠点が初めてその版を使ったのはいつか)では、
一方の起動記録が2通あっても他方の稼働版が分からない理由を説明する。

**12月22日追記**

新たに2機関の担当者から初めて返信があり、VSOは一方の機関に返信した。
もう1機関からは一般向けの資料の案内があり、提案した試験への評価はなかった。
VSOは先に届いた自動受領通知と同じ照会への回答だと確認し、担当者の返信を1通だけ数えた。
この照会についてVSOから追加の連絡はしていない。

**12月23日追記**

12月19日時点で受付の連絡だけが届いていた機関から、担当者の初回返信があった。
VAPの技術評価は所管外との説明があり、ほかの相談先を紹介された。VSOはお礼を伝え、この照会を終えた。
先の受付通知と今回の回答は同じ照会に対応し、担当者の返信は今回の1通だけを数えた。

次の表は各時点の累計を示す。同じ機関の担当者から複数の返信があっても、返信した機関数には1機関として数える。
いずれも主集計には含めていない。

| 集計日（日本時間） | 初回送信 | VSOの追加連絡 | 返信した機関数 | 担当者の返信通数 |
| --- | ---: | ---: | ---: | ---: |
| 12月19日 | 88 | 9 | 7 | 10 |
| 12月21日 | 88 | 10 | 8 | 11 |
| 12月22日 | 88 | 11 | 10 | 13 |
| 12月23日 | 88 | 12 | 11 | 14 |

#### 受領記録がなければインストールは失敗か

VSOが提案した演習では、更新対象の一覧に模擬端末A、B、Cの3台がある。
インストールの受領記録がAから2通、Cから1通届く。合計は3通でも、
[識別子を照合する](2026-12-16-vap-enquiries.md#記録が3件でも試行が2件しか残っていないことはあるか)と、Bの記録がないと分かる。

Bへのインストールの成否は**未確認**となる。更新に成功しても受領記録が届かない場合がある。
失敗を確かめるには、インストーラーが残した失敗記録を探し、端末、更新する版、試行の識別子を照合する。
その後の再試行では結果が変わり得る。先方からこの例への評価や試験結果の報告はなかった。

#### 再試行の記録から何が分かるか

**12月24日追記**　VSOは上の端末3台の例について、別の窓口に新たに1通の照会を送った。
受領記録が届かない場合に、何を根拠にインストールの失敗や成功を確認できるか、
また誰に演習案の検討を依頼できるかを尋ねた。日本時間20時09分時点で回答を待っている。
この1通は、初回送信88通の集計にも[12月24日の全6回の集計](2026-12-24-vap-professional-review.md#全6回の送信状況)にも含めていない。

端末Bから再試行の成功が報告されたとする。ログの完全性を確認できても、初回の成否が分からない場合がある。
同じ端末に同じ版を導入した場合の記録を比べてみる。ここでは、インストーラーが試行を区別し、
それぞれの結果を正しく記録すると仮定する。

| 端末Bについて残った記録 | 初回の試行について分かること |
| --- | --- |
| 更新対象の一覧にBがあり、再試行の成功だけが記録されている。 | 初回の成否は未確認。 |
| インストーラーが初回の失敗と再試行の成功をそれぞれ記録した。 | 初回は失敗し、再試行で成功した。 |
| 遅れて届いた成功の受領記録に、初回の試行を示す識別子がある。 | 受領記録の到着は遅れたが、初回に成功していた。 |

表の記録は説明用の架空の例である。端末を使った演習は提案段階で、報告できる試験結果はない。

### 確認を実施したか

別件で、試験を実施した範囲が報告書から読み取れるか、VSOに相談があった。
VSOは文面を確認して修正案を返信した。先方の試験は実行していない。このやり取りはどちらの照会集計にも含めていない。

受領者の承諾を確認する手順を省いた場合、検証者は「未実施」を示す値が記録されているかを照合できる。
照合に成功しても、受領者が承諾したかは分からない。
そこでVSOは、確認は未実施（`NOT_RUN`）、承諾の有無については判断を留保（`WITHHELD`）と分けて記すよう提案した。
記録がなく、確認を実施したかも分からない場合は、証拠が得られるまで判定できない（`BLOCKED`）。
未実施と判断する前に、実行ログを確認する。

[12月21日の続報](2026-12-21-vap-review-findings.md#日本語)では公開草案の項目を試験の説明と照合した。
ファイル1件の確認と、一括処理した全体の網羅性の確認も分けて扱った。

VSOが自らの[受領記録のテスト9件][receipt-tests]を再実行したところ、全件が想定どおりの結果になった。
ケース4と6では、どちらも更新記録の署名は有効だった。ケース4では、最初の受領記録から計算したハッシュ値と
更新記録にある値が異なった。ケース6では最初の受領記録がなく、照合できなかった。この2件のうち、不一致を確認できたのはケース4だけだった。

VSOはAIの補助を受けて本記録を作成した。VAPの技術的な妥当性を検証したとの報告はない。
受領や転送は承認・採用を示すものではない。通信内容と相手を特定できる情報は非公開とした。

[totals]: 2026-12-16-vap-enquiries.md
[totals-ja]: 2026-12-16-vap-enquiries.md#日本語
[decision]: 2026-12-16-vap-enquiries.md#which-model-produced-the-insurance-quote
[decision-ja]: 2026-12-16-vap-enquiries.md#この保険料を算出したのはどのモデルか
[previous]: https://github.com/veritaschain/vap-spec/blob/707902f69edaf27cd597c53a396696e77ce02ed9/disclosures/2026-12-16-vap-enquiries.md
[receipt-tests]: ../experiments/ltep/ca01/first-party-results.md#receipt-controls
[approval]: ../experiments/ltep/ca01/first-party-results.md#approval-scope
[timing]: ../experiments/ltep/ca01/first-party-results.md#authority-lookups
[retry]: ../experiments/ltep/ca01/first-party-results.md#retry-evidence
[tests]: ../experiments/ltep/ca01/retry-evidence.test.mjs
[copies]: ../experiments/incident-retention-adapter/README.md#what-it-evaluates
[display]: ../experiments/publication-review/README.md#read-the-four-columns-separately
[display-ja]: ../experiments/publication-review/README.md#日本語
