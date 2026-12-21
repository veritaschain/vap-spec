# Reading the status fields in three Internet-Drafts

**21 December 2026** · [日本語](#日本語) · [Earlier review][earlier]

A reviewer opens a local test report and finds the expected value in its acceptance field.
Can the reviewer say that the recipient accepted the package?

**The field matched. The acceptance check never ran. The recipient’s decision remains unknown.**
All three statements can hold at once. They answer different questions.

VeritasChain Standards Organization (VSO) prepared this reading guide after reviewing
reporting terminology. It refers to specific public revisions of three individual Internet-Drafts.
The field names below belong to those examples. The comments cover wording only.
In preparing this guide, VSO did not run the author’s software, verify the signatures or reproduce the timings.
The review falls outside the [VAP enquiry counts][counts] and the [VCP pilot figures][pilots].

| Public text | Where to look | What to compare |
| --- | --- | --- |
| Migration receipts, revision 01 | [Section 7][transport] and [Appendix C][fields] | The procedure and the recipient’s decision |
| Frozen artifact seal, revision 00 | [Sections 5–7][seal] | The date on a file and the date of the seal |
| Cryptric, revision 01 | [Section 2][scope] and [Section 6][meter] | A reviewer’s check and the provider’s work |

## When the packet stayed local

The [migration receipts draft, revision 01, Section 7][transport] says the exercise involved
no transmission. [Appendix C][fields] records two values worth keeping together.

| Question | Finding | What supports it |
| --- | --- | --- |
| Does the recorded field equal the expected value? | `MATCH` | A reader can compare the field with the expected text. |
| Did the exercise run a recipient acceptance check? | `cmail_acceptance = NOT_RUN` | The exercise stopped before transmission. |
| Did the recipient accept the package? | `acceptance = WITHHELD` | The report makes no assertion about the recipient’s decision. |

VSO recommends keeping both field names visible in the narrative. Otherwise a reader
who sees only the first row could mistake a check of the record for evidence of consent.

**Change one fact.** Suppose the sender may have dispatched the package, but the reviewer
has no dispatch log or delivery evidence. [Section 10][semantics] uses `NOT_RUN` for an absent
delivery record in the local example. For the changed scenario, VSO would mark the delivery
assessment `BLOCKED` and ask for the dispatch record and a matching receipt. Missing evidence
alone cannot tell us that the sender skipped the operation. If the reviewer does have both
inputs and a comparison finds a difference, the result of that comparison is `MISMATCH`.

[Section 14][thanks] credits Tokachi Kamimura for comments on reporting terminology.
That acknowledgement covers wording only. It confers no co-authorship, independent validation
or endorsement by VSO or the IETF.

## Which date does the seal support?

The [frozen artifact draft, revision 00, Sections 5–7][seal] describes a package dated
29 September and a seal applied on 20 December. A reviewer can record the author’s reported
comparison for the December artifact while leaving the earlier history open.

| Question | Evidence to request | Limit of the published example |
| --- | --- | --- |
| Were these the same bytes on 29 September? | A dated observation binding the earlier copy to the bytes under review. | The December seal alone cannot establish the September contents. |
| Did the exercise test long-term custody of the key? | A record of the custody check and its scope. | The author reports that this check did not run. |
| Could this signer seal this artifact on 20 December? | A grant covering the signer or key, this artifact, this action and the relevant time. | VSO would withhold the authorization finding. A custody record alone would leave this question open. |

A missing grant is an unavailable input. The reviewer can record that gap without attributing
a refusal to the person who could have granted permission. If a new seal is added, preserve the
earlier record so that later evidence does not silently change the date of the original finding.

**What if a link arrives later?** Record a new event with its own time and package identifier.
Keep the original preparation record unchanged. Receiving a link, retrieving the bytes, checking
their digest and recording a recipient decision are four separate observations. A decision by
a sender testing their own mailbox says nothing about another recipient’s decision.
If the recipient has seen only the email, record that event and leave the package unassessed.

## How much of a batch was checked?

Consider the distinction between declared coverage and a reviewer’s check in
[Cryptric, revision 01, Section 2][scope]. Suppose a customer declares files A, B and C.
A reviewer obtains A and checks its inclusion under root R. VSO would put two entries
side by side in the audit record.

- **Checked scope** — the supplied file A and its inclusion under R.
- **Open question** — whether the package contains every file the source held at the agreed cutoff.

For the second question, obtain a separately maintained inventory for that cutoff.
If it lists A, B and C while the export lists A, A and C, the counts agree.
Comparing identifiers reveals the repeat and the missing B. The check on A can still stand.
The [attempt log example][attempts] applies the same comparison to deployment attempts.

The [synthetic figures in Section 6][meter] illustrate a different distinction.
Hold the order and provider work fixed. Checking zero files locally or checking A changes the
reviewer’s finding. One handoff at 100 cents plus two units of provider work at 25 cents
each still totals 150 cents. The 175-cent case adds one unit for an authorized provider
operation. To explain the extra 25 cents, look for the authorized operation identifier and a
record of the completed work. The arithmetic alone cannot establish either fact.

## A short review record

Keep the subject, source, procedure, observed result and open question together.
For example, a reviewer could report the following after inspecting the published fields.

| Item | Entry |
| --- | --- |
| Subject and source | Migration receipts, revision 01, Appendix C, `cmail_acceptance` |
| Procedure | Read the field and compare it with the description of the local exercise in Section 7. |
| Observation | The field says `NOT_RUN`. The exercise stopped before sending. |
| Conclusion | The field agrees with the description. Recipient acceptance remains `WITHHELD`. |
| Evidence that could change the conclusion | A recipient decision tied to this exact package and handoff. |

The [payment exercise][payment] uses the same approach to separate a request, an approval
and a change in a test balance. These examples introduce no VAP or VCP requirement.
VSO prepared this note with AI assistance.

---

## 日本語

### 三つのInternet-Draftで検証結果の欄を読み解く

**2026年12月21日** · [前回の検討][earlier-ja]

手元の試験報告書を開くと、受領者の承諾に関する欄に想定どおりの値が入っていた。
これで、受領者が資料を承諾したと言えるだろうか。

**欄の値は一致した。承諾の確認手順は実行しなかった。受領者の意思は分からない。**
この三つは同時に成り立つ。それぞれ確認の対象が異なるからだ。

VeritasChain Standards Organization（VSO）は報告用語の検討を踏まえ、
個人が提出した三つのInternet-Draftについて、公開版を指定して読み方をまとめた。
項目名は各草案の例で使われている。コメントの対象は用語に限られる。
本稿の作成にあたり、著者のソフトウェアの実行、これらの署名の検証、処理時間の追試は行っていない。
本稿による[VAPの照会集計][counts-ja]や[VCPの試行提案の件数][pilots-ja]の変更はない。

| 公開草案 | 参照箇所 | 比較する点 |
| --- | --- | --- |
| 移行時の受領記録、第01版 | [第7節][transport]と[付録C][fields] | 実施した手順と受領者の判断 |
| 保存資料への署名、第00版 | [第5〜7節][seal] | 資料に付いた日付と署名の日付 |
| Cryptric、第01版 | [第2節][scope]と[第6節][meter] | 検証者の確認と事業者の作業 |

### 送信しなかった場合と送信記録がない場合

[移行時の受領記録に関する草案第01版の第7節][transport]によると、試験は送信前に終了した。
[付録C][fields]には、並べて読むと意味が分かる二つの項目がある。

| 問い | 結果 | 根拠 |
| --- | --- | --- |
| 記録された値は想定と一致するか | `MATCH` | 欄の値と想定した文字列を照合できる。 |
| 承諾を確認する手順を実行したか | `cmail_acceptance = NOT_RUN` | 送信に進む前に試験を終えた。 |
| 受領者が承諾したか | `acceptance = WITHHELD` | 受領者の判断について結論を留保している。 |

VSOは本文でも二つの項目名の併記を勧める。1行目だけを読むと、
記録の照合を受領者の意思確認と取り違えるおそれがある。

**送信した可能性が残る場合はどうか。** [第10節][semantics]は、手元で完結した事例で配達記録がない状態を
`NOT_RUN` としている。送信の有無が分からず、送信ログも配達の証拠もない場合、VSOは配達の判定を
`BLOCKED`（必要資料の不足）とし、送信記録と対応する受領記録を求める。資料の欠落だけでは、
手順を省いたとは言えない。必要な両方の資料がそろい、照合して差が見つかった場合は
`MISMATCH`（不一致）と報告できる。

[第14節の謝辞][thanks]には報告用語へのコメントについて上村十勝の名前が記載されている。
謝辞の対象は用語への助言に限られる。共著、独立検証、VSOやIETFによる推奨を意味しない。

### 署名からどの日付まで遡れるか

[保存資料への署名を扱う草案第00版の第5〜7節][seal]には、9月29日付の資料に12月20日に署名した例がある。
12月の資料について著者が報告した照合結果を記録しても、9月からの履歴には未確認の部分が残る。

| 問い | 追加で確認する資料 | 公開例から言える範囲 |
| --- | --- | --- |
| 9月29日にも同じ内容だったか | 当時の複製と今回のデータを結び付ける、日付の裏付けがある記録 | 12月の署名だけでは9月の内容は確定できない。 |
| 鍵の長期保管を検証したか | 保管状況を検証した記録とその対象範囲 | 著者はこの確認を実施していないと報告している。 |
| 12月20日にこの資料へ署名する権限があったか | 署名者または鍵、資料、操作、対象時点を特定した権限の付与記録 | VSOは判断を留保する。鍵の保管記録だけでは権限は分からない。 |

権限の付与記録が見つからなくても、付与を拒否されたとは断定できない。
後日署名を追加した場合も、元の判定時点が分かるように以前の記録を残す。

**後からリンクが届いたらどうするか。** 元の準備記録を残し、新しい出来事に時刻と資料の識別子を付けて記録する。
リンクの受信、ファイルの取得、ダイジェストの照合、受領者の意思表示はそれぞれ別に確認する。
送信者が自分宛ての試験で承諾しても、別の受領者の意思は分からない。
受領者がメールを見ただけなら、メールの受信だけを記録し、資料自体は未評価とする。

### 一括処理のどこまでを確認したか

[Cryptric第01版の第2節][scope]は、依頼者が申告した対象と検証者が確認した対象を区別している。
依頼者がファイルA、B、Cを申告し、検証者がAを入手してルートRに含まれることを照合したとする。
VSOなら監査記録に次の2点を並べて記す。

- **確認した範囲**　提供されたファイルAと、AがルートRに含まれること。
- **未確認の点**　合意した締切時点に元のシステムにあった全ファイルがそろっているか。

後者には、同じ締切時点を対象に別途管理された一覧が必要になる。
元の一覧がA、B、Cで、出力がA、A、Cなら、件数は一致する。識別子を照合するとAの重複とBの欠落が分かる。
Aについて行った照合の結果は変わらない。[配備の試行記録の例][attempts-ja]でも同じ方法で比較できる。

[第6節の架空の料金例][meter]では、発注内容と事業者の作業を固定する。
手元での確認を0件からAの1件に増やすと検証結果は変わるが、引き渡し1件分の100セントと事業者の作業2単位分
（各25セント）の合計は150セントのままだ。175セントの例には事業者の作業が1単位加わる。
差額25セントを説明するには、承認された操作の識別子と、
その作業が完了した記録を確認する。金額が合うだけではどちらも確かめられない。

### 短い確認記録の例

対象、出典、手順、確認結果、残った問いを一緒に残す。公開済みの項目を読んだ場合、例えば次のように書ける。

| 項目 | 記録 |
| --- | --- |
| 対象と出典 | 移行時の受領記録に関する草案第01版、付録Cの `cmail_acceptance` |
| 手順 | 欄の値を読み、第7節の試験内容と照合した。 |
| 観測したこと | 値は `NOT_RUN`。試験は送信前に終了した。 |
| 結論 | 記録と説明は一致する。受領者の承諾については `WITHHELD` とする。 |
| 判断を変え得る資料 | この資料とその引き渡しを特定できる受領者の意思表示の記録。 |

[模擬送金の検証例][payment-ja]では、同じ考え方で指図、承認、テスト残高の変化を分けて確認する。
本稿はVSOがAIの支援を受けて作成した。VAP・VCPの要件に変更はない。

[earlier]: 2026-12-18-vap-enquiry-updates.md#was-the-check-run
[earlier-ja]: 2026-12-18-vap-enquiry-updates.md#確認を実施したか
[counts]: 2026-12-16-vap-enquiries.md#how-to-read-the-figures
[counts-ja]: 2026-12-16-vap-enquiries.md#照会を始めた日ごとの集計
[pilots]: 2026-12-21-vcp-payout-review.md#correspondence
[pilots-ja]: 2026-12-21-vcp-payout-review.md#連絡状況
[transport]: https://datatracker.ietf.org/doc/html/draft-jones-detached-ml-dsa-87-migration-receipts-01#section-7
[fields]: https://datatracker.ietf.org/doc/html/draft-jones-detached-ml-dsa-87-migration-receipts-01#appendix-C
[semantics]: https://datatracker.ietf.org/doc/html/draft-jones-detached-ml-dsa-87-migration-receipts-01#section-10
[thanks]: https://datatracker.ietf.org/doc/html/draft-jones-detached-ml-dsa-87-migration-receipts-01#section-14
[seal]: https://datatracker.ietf.org/doc/html/draft-jones-september29-frozen-artifact-seal-00#section-5
[scope]: https://datatracker.ietf.org/doc/html/draft-jones-cryptric-01#section-2
[meter]: https://datatracker.ietf.org/doc/html/draft-jones-cryptric-01#section-6
[attempts]: 2026-12-16-vap-enquiries.md#can-three-records-cover-only-two-attempts
[attempts-ja]: 2026-12-16-vap-enquiries.md#記録が3件でも試行が2件しか残っていないことはあるか
[payment]: 2026-12-21-vap-payment-count.md
[payment-ja]: 2026-12-21-vap-payment-count.md#日本語
