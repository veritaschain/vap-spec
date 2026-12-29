# Proposed revision 2 of the counting criteria: reruns and independent implementations

**29 December 2026** · **Proposed for comment. Not adopted.** · First-party draft by VeritasChain
Standards Organization (VSO), operated by VeritasChain Co., Ltd. Prepared with AI
assistance. Not independently reviewed. [日本語](#日本語)

This document proposes new text for section 2 of the
[counting criteria proposed on 24 October 2026](2026-10-24-counting-criteria.md).
Sections 1, 3, 4 and 5 of that proposal would stay as they are. Neither document has
been adopted, and no published count changes.

## Why section 2 needs a revision

A [reproduction report](https://github.com/veritaschain/vcp-reproduction-kit/issues/2) for the
VCP reproduction kit was filed on 24 December 2026 (UTC). It raised two questions that the
October text does not answer.

1. **Is a rerun the same as a separate implementation?** The reporter ran VSO's code on VSO's
   test vectors, on their own server. The October text has one count for that and for a check
   made with the reporter's own verifier. The two establish different things.
2. **When is a report complete enough to count?** The October text does not say what happens
   when an automated agent carries out the run, or when VSO has not read the attached logs.

### This revision was written after the first report arrived

The October proposal was meant to fix the rules before any count moved from zero. This draft
does not have that protection. Its authors had read the report and knew where it would fall.

On the reporter's own statements, the October text could be read as counting that report once,
as an "independent verification or reproduction". Under this draft it could count only as a
rerun, and only after a log check. The draft therefore reduces what VSO could claim from the
report. Any later count that includes it would say that it was received before the rules were
adopted.

## Proposed text

> ### 2. Results reported from outside VSO
>
> Two counts are kept. They are never added together, or to the count in section 1.
>
> **2A. External rerun.** Counts when a party outside VSO and VeritasChain Co., Ltd. runs
> material that VSO supplied, such as code, test vectors or a kit, in an environment that the
> party controls, and reports the result. A rerun shows that a published result can be obtained
> elsewhere. It does not test whether the specification or VSO's code is correct.
>
> **2B. Verification by an independent implementation.** Counts when such a party checks
> evidence or test vectors with a verifier written from the public specification, without
> importing, copying or mechanically translating VSO's code. The count states who produced the
> evidence or vectors and the expected results. If VSO produced them, the count says so.
>
> **Conditions for both.**
>
> 1. *Independence.* Four factors are disclosed with the result: involvement in building or
>    running what is under test; control of the environment; ability to change or approve the
>    conclusion; and financial or contractual relationships. Payment alone neither establishes
>    nor excludes independence.
> 2. *No help from the producer.* Nobody on the VSO side explained or adjusted the run. Reading
>    public documentation is not help.
> 3. *Own record.* The party records the result itself, and the record is public or is
>    published with consent.
> 4. *Log check.* VSO has read the raw output supplied with the report and compared it with the
>    reported result. VSO publishes the date of the check, the files read with their SHA-256
>    digests, and any difference found, so that someone outside VSO can repeat the check. This is
>    a first-party check of consistency. It does not confirm that the run took place as
>    described.
> 5. *Automated runs.* A run carried out by an automated agent or a CI service can count when an
>    identified party outside VSO started it and answers for the report. A stable public
>    identifier is enough; a legal name is not required. The count states that the run was
>    automated. For 2B, the party also states whether AI tools wrote any of the
>    verifier and whether VSO's source code was given to them.
>
> A report that does not yet meet these conditions is listed as **received, not counted**, with
> the missing condition named.
>
> **Mismatches.** A report that finds a mismatch or a failure counts in the same way as one that
> finds a match. Each count gives the number of each.
>
> **Unit.** One party and one fixed version of the material make one entry. Repeated runs of the
> same version by the same party are one entry. Counts give both the number of entries and the
> number of parties.
>
> **Wording.** Each count says "as declared by the reporter", because VSO does not verify the
> independence statements. A rerun is not described as independent verification, validation or
> third-party certification.
>
> **Corrections.** If a report is withdrawn, or a disclosure proves wrong, the entry is removed
> or changed with a dated note.
>
> **Does not count.** Internal checks; reviews by staff or contractors of VeritasChain Co., Ltd.
> working on what is under test; and reading a case and giving a judgement without running or
> writing a verifier. Such readings may be listed by name as reviews, with no count.
>
> Neither count establishes conformance, certification, the correctness of the specification or
> suitability for production.

## What changes from the October text

| Point | October text | This draft |
| --- | --- | --- |
| Number of counts | One | Two, never added together |
| Rerun of VSO's own code | Not distinguished | 2A |
| Verifier written by the reporter | Not distinguished | 2B, with the origin of the vectors stated |
| Attached logs | Not mentioned | Must be read and compared before counting |
| Automated runs | Not mentioned | Can count when disclosed and an identified party answers for them |
| Mismatches | Not mentioned | Count in the same way as matches |
| Several runs by one party | Not mentioned | One entry for each fixed version |
| Reading a case without running anything | "Checks evidence" could include it | Listed by name, no count |
| Four independence factors | Required | Unchanged |

The split follows a distinction used elsewhere. ACM's
[artifact review policy, version 1.1](https://www.acm.org/publications/policies/artifact-review-and-badging-current)
separates results obtained by another team with the authors' artifacts ("reproduced") from
results obtained without them ("replicated"). 2A corresponds to the first. 2B falls between the
two when VSO supplied the vectors. ACM has no connection with this draft.

## How the draft would treat the report of 24 December

This is an illustration, not a decision.

| Condition | State on 29 December 2026 |
| --- | --- |
| Category | 2A. The report says that no implementation of the reporter's own was run |
| Independence | All four factors are answered by the reporter |
| No help from the producer | The reporter answers "No" |
| Own record | The reporter filed it publicly |
| Log check | **Not done.** Six files are attached |
| Automated run | Disclosed in the environment section. The form also says "I ran it myself". VSO has asked the reporter which description is right |
| Result | **Received, not counted** |

If the log check were done and the draft adopted, the entry could read: one external rerun by
one party, automated, no mismatches, as declared by the reporter, received before the criteria
were adopted. The 2B count would not change.

This draft does not assess the four contributions on the LTEP-CA01 case
([note of 15 December](2026-12-15-ca01-external-reviews.md)) or the later reviews of synthetic
cases.

## Choices made in this draft, open to comment

1. **VSO checks the logs first.** VSO is an interested party, so its check carries limited weight.
   Publishing the digests lets someone else repeat it. The alternative is to count nothing until
   a person outside VSO has read the logs.
2. **2B accepts vectors that VSO produced, and says so.** Agreement on VSO's own vectors can
   repeat VSO's own reading of the specification. When this draft was written, a search of this
   repository found no vectors for VAP or VCP produced by others. Requiring them now would keep
   2B at zero.
3. **"Independently reproduced" should mean 2B only.** Section 8 of the proposed
   [interim change-control procedure](../governance/CHANGE-CONTROL.md) uses that term and refers
   to the counting criteria. That text is under public review until at least
   2027-01-20 00:17 UTC and is not changed here. The point belongs in that review.
4. **A 14-day comment period comes before any decision.** The October text sets none. This draft
   was written with one report already in hand, which is a reason to ask others first.

## Comment period and adoption

The comment period runs for at least 14 full days. A notice in this repository's issues opens it
and names the exact text by commit and SHA-256 digest. It is not a review under VAP v1.2 §10.3 or
under the proposed interim procedure.

After it closes, adoption would need a dated decision by VSO, published in this directory. The
decision would answer the comments and list any change made to the text. If no comment arrives, it
would say so, and would not present silence as agreement. The criteria would apply to statements
made on or after the date of that decision. Earlier statements would not be re-scored.

---

## 日本語

**2026年12月29日** · **意見募集のための提案。未採択。** · VeritasChain株式会社が運営する
VeritasChain Standards Organization（VSO）による第一者の草案。AIの支援を受けて作成。
独立したレビューは受けていない。

[2026年10月24日に提案した集計基準](2026-10-24-counting-criteria.md)の第2項を置き換える案である。
第1項、第3項、第4項、第5項は変えない。どちらの文書も採択しておらず、公表済みの件数は変わらない。
英語版と日本語版が食い違う場合は、英語版を基準に直す。

### 第2項を見直す理由

2026年12月24日（UTC）に、VCP再現キットへの
[再現報告](https://github.com/veritaschain/vcp-reproduction-kit/issues/2)が届いた。
10月の案では答えが出ない点が二つある。

1. **再実行と、別に作った実装による検証は同じか。** 報告者は、VSOのコードとVSOのテストベクターを
   自分のサーバーで実行した。10月の案では、これと、報告者が自作した検証器による検査が同じ1件になる。
   両者が示すことは違う。
2. **報告がどこまでそろえば数えるのか。** 自動エージェントが実行した場合と、添付ログをVSOが
   読んでいない場合の扱いが、10月の案にはない。

**この改訂案は、最初の報告が届いた後に書いた。** 10月の案は、件数がゼロから動く前に規則を固定する
ためのものだった。この草案にその効果はない。作成者は報告を読み、どこに分類されるかを知っていた。
報告者の申告を前提にすると、10月の案では、この報告を「独立した検証・再現」1件と数える読み方ができる。
この草案では再実行としてしか数えられず、それもログ確認の後になる。つまり、VSOがこの報告から主張できる
範囲は狭くなる。後にこの報告を件数に含める場合は、基準の採択前に受け取ったことを併記する。

### 提案する本文

> **2. VSOの外部から報告された結果**
>
> 件数は二つに分ける。互いに足さず、第1項の件数にも足さない。
>
> **2A. 外部による再実行。** VSOとVeritasChain株式会社以外の者が、VSOの提供したもの（コード、
> テストベクター、キットなど）を自ら管理する環境で実行し、結果を報告した場合に数える。
> 公表された結果が別の場所でも得られることを示す。仕様やVSOのコードが正しいかどうかは検査しない。
>
> **2B. 独立した実装による検証。** 上記の者が、公開された仕様から書いた検証器で証拠やテストベクターを
> 検査した場合に数える。VSOのコードの取り込み、複製、機械的な翻訳は認めない。証拠・ベクターと期待値を
> 誰が作ったかを件数に併記し、VSOが作ったものならそう書く。
>
> **共通の条件**
>
> 1. *独立性*：対象の構築・実行への関与、環境の管理、結論を変更・承認できるか、金銭・契約関係の4点を
>    結果と一緒に開示する。報酬の有無だけで独立性を認めることも否定することもしない。
> 2. *作成者の助けがないこと*：VSO側の誰も、実行について説明や調整をしていない。公開文書を読むことは
>    助けに当たらない。
> 3. *自らの記録*：結果を自ら記録し、その記録が公開されているか、同意を得て公開される。
> 4. *ログ確認*：報告に添えられた出力をVSOが読み、報告された結果と突き合わせている。確認日、読んだ
>    ファイルとSHA-256、見つかった差異を公表し、VSO外部の者が確認し直せるようにする。これは第一者による整合性の確認で、実行が説明どおりに
>    行われたことを裏付けるものではない。
> 5. *自動実行*：自動エージェントやCIによる実行は、VSO外部の特定できる者が開始し、報告に責任を負う場合に
>    数えられる。継続して使われている公開の識別名でよく、実名は求めない。自動実行であることを件数に併記する。2Bでは、検証器の作成にAIを使ったか、VSOのソース
>    コードをAIに渡したかも開示する。
>
> 条件を満たしていない報告は、足りない条件を示して「**受領済み・未計上**」とする。
>
> **不一致**：不一致や失敗の報告も、一致の報告と同じように数え、それぞれの件数を示す。
>
> **単位**：一者と、固定した一つの版の組み合わせで1件とする。同じ者が同じ版を繰り返し実行しても1件である。
> 件数と報告者数の両方を示す。
>
> **書き方**：VSOは独立性の申告を検証しないため、「報告者の申告による」と書く。再実行を、独立した検証、
> 妥当性確認、第三者認証とは呼ばない。
>
> **訂正**：報告が撤回された場合や開示が誤りだった場合は、日付つきの注記を付けて削除または変更する。
>
> **数えないもの**：内部の確認。対象に携わるVeritasChain株式会社の従業員・委託先によるレビュー。
> 検証器を実行も作成もせず、事例を読んで判断を示したもの。最後のものはレビューとして名前を載せることは
> できるが、件数にはしない。
>
> どちらの件数も、適合、認証、仕様の正しさ、本番利用への適性を示さない。

### 12月24日の報告に当てはめた場合

例示であり、決定ではない。分類は2A（自作の実装は実行していないと報告に書かれている）。独立性の4点、
作成者の助けがないこと、自らの記録は、報告者が回答または公開している。自動実行は環境欄で開示されているが、
フォームには「自分で実行した」ともあり、どちらが正しいかをVSOから報告者に尋ねている。添付ファイル6点の
ログ確認は**済んでいない**。このため現状は「**受領済み・未計上**」となる。2Bの件数は変わらない。

LTEP-CA01への4件の寄与（[12月15日のメモ](2026-12-15-ca01-external-reviews.md)）と、その後の合成事例の
レビューは、ここでは評価しない。

### この案で選んだこと（意見を募集）

1. **ログは、まずVSOが確認する。** VSOは利害関係者なので、その確認の重みには限りがある。SHA-256を
   公表すれば、外部の者が確認し直せる。外部の者がログを読むまで一切数えない、という方法もある。
2. **2Bでは、VSOが作ったベクターも認め、そう明記する。** VSOのベクターとの一致は、VSO自身の仕様の
   読み方を繰り返しているだけの可能性がある。ただし、この案を書いた時点でこのリポジトリを検索しても、
   VAPとVCPについて他者が作ったベクターは見つからなかった。今必須にすると、2Bは0件のままになる。
3. **「Independently reproduced」は2Bだけを指すべきである。** [暫定の変更管理手続の案](../governance/CHANGE-CONTROL.md)の
   第8項がこの語を使い、集計基準を参照している。その文面は少なくとも2027年1月20日 00:17（UTC）まで
   公開レビュー中で、ここでは変えない。この点はそのレビューで扱う。
4. **決定の前に、14日間の意見募集を置く。** 10月の案に定めはない。この案は、報告が1件届いた後に書いた。
   先に外部の意見を聞く理由になる。

### 意見募集と採択

意見募集は、丸14日以上とする。このリポジトリのIssueに告知を出して始め、対象の本文をコミットとSHA-256で
特定する。VAP v1.2 §10.3のレビューでも、暫定手続の案にもとづくレビューでもない。

終了後に採択するには、VSOによる日付つきの決定をこのディレクトリで公開する。決定では、寄せられた意見に
答え、本文の変更点を列挙する。意見がなければそう書き、沈黙を賛成とは扱わない。基準は決定日以降の記述に
適用し、それ以前の記述は数え直さない。
