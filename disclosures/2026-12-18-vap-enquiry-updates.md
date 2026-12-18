# Do two receipts mean the model started twice?

**18 December 2026, 20:05 JST** · [日本語](#日本語) · [Enquiry totals][totals]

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

Since the [08:50 JST count][previous], ten institutions have sent one staff reply each.
Nine replied for the first time in this series. The reply on a phased rollout followed
an earlier request for clarification. VSO sent eight emails in response to staff.

| Topic | Staff reply | VSO’s response or next step |
| --- | --- | --- |
| Price before a correction | The office said it would consider the enquiry. | VSO clarified that the seller edits the price. It asked whether a capture should include the seller, product code, page address, earlier price, date, time and time zone. Guidance is pending. |
| Household electricity estimate | Staff explained how monthly use and household category affect the choice of rates. | VSO thanked the office and proposed checking the rates against the schedule, then using a screen capture to check whether both rates and their hours appeared. |
| Deletion by a service provider | Staff pointed to general guidance on intermediaries. | VSO thanked the office and explained that a statement covering active files leaves [backup deletion][copies] unresolved. |
| Deletion of source text and translations | A staff member acknowledged this specific enquiry and gave an estimated response time. | VSO acknowledged the timing and awaits an answer. |
| Scope and referrals (four replies) | Two offices explained limits on individual assessment or review of a phased rollout. One confirmed it had already forwarded the VCP material. One declined further discussion. | VSO thanked all four. No further action is planned. |
| Archive renewal and a viewer advisory (two replies) | One office explained the limits of its certification remit. The other described purchasing procedures. | VSO recorded both replies. Neither addressed the technical question. VSO sent no further email on either. |

VSO also sent one email after a standard acknowledgement. VSO asked for public guidance
on records that could distinguish two starts from two copies of one receipt. That enquiry
still awaits a first staff reply. A separate web form confirmation put an existing
enquiry back on the list awaiting a further reply. These two notices count once each.
An automatic response saying a thank-you would not be forwarded added no new enquiry or notice.

For the pricing questions, a capture establishes what appeared in one viewing context.
Identifying the operation that changed the page requires [separate evidence][display].
A capture alone cannot establish what another viewer saw or understood.

## How the count changed

| Measure | 08:50 JST | Change | 20:05 JST |
| --- | ---: | ---: | ---: |
| Institutions contacted | 1,026 | 0 | 1,026 |
| Emails sent | 1,104 | +9 | 1,113 |
| Institutions with a staff reply | 56 | +9 | 65 |
| Staff replies | 63 | +10 | 73 |
| Enquiries with an automated or standard administrative notice | 148 | +2 | 150 |
| Awaiting a first reply | 954 | −10 | 944 |
| Awaiting a further reply | 18 | +2 | 20 |
| All enquiries awaiting a reply | 972 | −8 | 964 |

Nine institutions replied for the first time and one delivery failed after two delay
notices. This reduced the number awaiting a first reply by ten. The price, translation
and web form enquiries joined the list awaiting a further reply. The phased rollout
enquiry left it.

VSO tracks 88 other initial emails separately. In that group, one office declined
technical review of a software version question. VSO clarified the scope and closed
the exchange. Another office acknowledged receipt and assigned a reference.
That enquiry still awaits a staff reply. The separate group now has eight follow-ups
and nine staff replies from six institutions. The table excludes that group.

VSO prepared this summary with AI assistance. No office reported validating VAP.
Receipt and referral establish neither approval nor adoption. VSO keeps correspondence
and identifying details private.

---

## 日本語

**2026年12月18日 20時05分（日本時間）時点** · [照会集計][totals-ja]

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

[8時50分の集計][previous]以降、10機関の担当者から各1通の返信があった。うち9機関は今回の照会で初めて返信した。
段階的な配備に関する1件は、先に補足を求められた照会への続報だった。VSOは担当者の返信に対して8通を送った。

| 論点 | 担当者からの回答 | VSOの対応と次の確認事項 |
| --- | --- | --- |
| 訂正前の販売価格 | 照会を検討するとの連絡があった。 | 価格を訂正するのは販売者だと補足した。画面の記録には販売者、商品コード、ページのURL、訂正前の価格、取得日時とタイムゾーンを含めればよいか尋ね、回答を待っている。 |
| 家庭向け電気料金の見積もり | 月間使用量と世帯区分が料金単価の選択にどう影響するか説明があった。 | お礼を伝えた。単価の選択は料金表と照合できる。両方の単価と適用時間が表示されたかは、別途画面の記録で確かめる。 |
| 委託先での削除 | 委託先の管理に関する一般的な資料を案内された。 | お礼とともに、稼働中のファイルだけを対象とした削除報告では[バックアップの削除][copies]は未確認と扱う旨を伝えた。 |
| 原文と翻訳文の削除 | 担当者から個別の受領連絡と回答時期の目安が届いた。 | 目安を了承し、回答を待っている。 |
| 対応範囲と転送の確認（4通） | 2機関が個別の技術評価や段階的な配備に関する照会への対応範囲を説明した。1機関はVCP資料を転送済みと回答し、1機関は意見交換を辞退した。 | 4機関にお礼を伝えた。追加の対応予定はない。 |
| 保管記録の更新と視聴者向けの告知（2通） | 1機関は認証業務の範囲を、もう1機関は調達手続きを説明した。 | いずれも技術的な質問への回答はなく、内容を記録した。追加のメールは送っていない。 |

このほか、VSOは定型の受領通知を受けて1通送った。2回の起動と同じ受領記録の二重配信を区別するために
どの記録を確認すべきか、公表資料を尋ねた。担当者からの初回返信を待っている。別の照会ではウェブフォームの受付通知が届き、
再び続報待ちとした。この2件は事務連絡として各1件を数えた。お礼のメールを転送しない旨の自動返信は、照会数にも通知数にも加えていない。

価格表示の例で、画面の記録から分かるのは、その閲覧条件で何が表示されたかだ。
変更を引き起こした操作を特定するには[別の証拠][display-ja]が要る。別の人が何を見てどう理解したかは、画面の記録だけでは分からない。

### 集計の変化

| 項目 | 8時50分 | 増減 | 20時05分 |
| --- | ---: | ---: | ---: |
| 照会先の機関数 | 1,026 | 0 | 1,026 |
| 送信通数 | 1,104 | +9 | 1,113 |
| 返信した機関数 | 56 | +9 | 65 |
| 担当者の返信通数 | 63 | +10 | 73 |
| 自動通知または定型の事務連絡が届いた照会 | 148 | +2 | 150 |
| 初回返信待ち | 954 | −10 | 944 |
| 続報待ち | 18 | +2 | 20 |
| 回答待ちの合計 | 972 | −8 | 964 |

初回返信待ちが10件減ったのは、9機関から初めて返信があり、遅延通知を2通受けていた1件で配信失敗が確定したためだ。
続報待ちには販売価格、翻訳文の削除、ウェブフォームの3件が加わり、段階的な配備の1件が外れた。

別に追跡している初回送信88通のうち、1機関からソフトウェアのバージョンに関する技術的な確認には対応していないとの返信があった。
VSOは質問の趣旨を補足してやり取りを終えた。別の1機関からは受付番号の発行を知らせる事務連絡があり、担当者の回答を待っている。
このグループの累計は追加連絡8通、6機関の担当者からの返信9通で、上の表には含めていない。

VSOはAIの補助を受けて本記録を作成した。VAPの技術的な妥当性を検証したとの報告はない。
受領や転送は承認・採用を示すものではない。通信内容と相手を特定できる情報は非公開とした。

[totals]: 2026-12-16-vap-enquiries.md
[totals-ja]: 2026-12-16-vap-enquiries.md#日本語
[previous]: https://github.com/veritaschain/vap-spec/blob/707902f69edaf27cd597c53a396696e77ce02ed9/disclosures/2026-12-16-vap-enquiries.md
[retry]: ../experiments/ltep/ca01/first-party-results.md#retry-evidence
[tests]: ../experiments/ltep/ca01/retry-evidence.test.mjs
[copies]: ../experiments/incident-retention-adapter/README.md#what-it-evaluates
[display]: ../experiments/publication-review/README.md#read-the-four-columns-separately
[display-ja]: ../experiments/publication-review/README.md#日本語
