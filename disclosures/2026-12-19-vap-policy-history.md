# Which policy governed the original check?

**19 December 2026 · Updated 23 December 2026** · [日本語](#日本語)

VeritasChain Standards Organization (VSO) sent one request for technical
feedback on the Verifiable AI Provenance Framework (VAP). VSO asked two
questions.

1. How should a verifier use a record of an AI decision at runtime? Should
   the verifier assess the record as evidence, use it to support another
   claim, compare observations against it or keep it outside the assessment?
2. When the rules change, what should accompany the original result so a
   reviewer can tell which policy the verifier applied?

## What the reply added

The first respondent suggested treating a runtime observation as evidence
when the way it was collected and protected ties it to the system that
produced it. The respondent proposed linking each result to the policy
identifier and version, its digest and the time of the check, with the
policy itself kept in a separate archive.

VSO replied that an auditor should be able to distinguish the observation,
the verifier’s result and any later statement about them. For example, a
log can record that it received a result. A reviewer should still be able
to identify who made the original assessment.

VSO also proposed recording which policy the verifier used to assess the
evidence and which policy the relying party used to act on the result.
Under this proposal, each check would identify the digest algorithm.
The archive would retain the exact policy bytes and the inputs needed to
repeat the check. If the verifier reassesses the evidence under a revised
policy, VSO would preserve that assessment as a separate result.
If the original policy or required inputs are missing, a reviewer can report
the earlier result but cannot claim to have reproduced it.

VSO invited further feedback. These exchanges establish no consensus or adoption.

## Can a reproducible result authorize a payment today?

On 22 December, a second respondent asked how an automated system should
decide whether it can still rely on an earlier assessment. VSO replied that
the system should preserve the original result and record a separate decision
for the action it is considering now.

The verifier assesses evidence. The relying party applies its own policy to
the result when deciding whether to act. [RFC 9334, Section 3][roles] describes
those roles. [Section 10][freshness] explains how a policy can limit the age
of a result.

Suppose a payment service requires an assessment no more than five minutes
old. At 11:00, it reproduces the earlier assessment from saved inputs. In this
example, those inputs suffice to repeat the check even if the original time
is unknown. Replaying the check does not reset the assessment time.

| Original assessment time | What the service can establish at 11:00 | Action under the example policy |
| --- | --- | --- |
| 10:00 | The assessment is 60 minutes old. | Withhold automatic release. The age limit was exceeded. |
| Unknown, with no other time evidence | The service cannot establish the age. | Withhold automatic release. The age is unknown. |

Both decisions stop the payment from going out automatically. The first
records a failed requirement. The second records missing evidence. A system
that stores only the original positive result loses that distinction.

VSO proposed linking the new decision to the original result and recording the
requested action, current policy version, decision time, outcome and reason.
The five-minute limit is illustrative. This example describes a proposal for
VAP. It is separate from the historical policy tests below.

## What if only the payment rule changes?

A third respondent pointed out that the service can change its own rule
without asking the verifier to reassess the evidence. VSO replied with a
comparison that holds the time and the assessment constant.

At 11:00 the service considers a result issued at 10:57. Only the maximum
age allowed by the service varies.

| Maximum age | Age of the same result | Does it meet the age requirement? |
| --- | --- | --- |
| Five minutes | Three minutes | Yes, with two minutes to spare. |
| Two minutes | Three minutes | No, it exceeds the limit by one minute. |

Only one rule governs the actual decision. In a follow-up, VSO proposed
recording the policy identifier as well as its version alongside a reference
to the original result. Two different policies can both have a version 1.
The two rows illustrate alternative rules. The verifier issued just one result,
and meeting the age requirement alone would not establish that a payment went out.

### Which revision did the service apply?

A further reply stressed that a reviewer needs to identify the revision the
payment service actually used. VSO offered this example.

At 11:00 the service applies revision 7. By 11:05 the link to the current
policy points to revision 8. What can a reviewer establish at 11:05?

| Record available to the reviewer | Finding about the 11:00 decision |
| --- | --- |
| The decision records the policy identifier and revision 7 alongside a reference to the original assessment. | The reviewer knows to retrieve revision 7. The entry alone cannot show that the service enforced it. |
| Only the link survives. No history connects a revision to the decision. | The applied revision is unknown. Opening the link now retrieves revision 8. |

To check the decision against the rule, the reviewer still needs the text of
the recorded revision and the inputs the service used. This example concerns
one decision on an existing assessment. It adds no test case.

### Which requests should appear in the log?

The same respondent raised a gap that can arise before a service commits
its records. VSO suggested comparing request identifiers against a separate
record of what the service accepted.

Suppose every accepted request must have a log entry by the end of a
reporting period. An independent intake register lists A, B and C for
that period. The completed log lists A and C. Receipts for A and C alone
cannot tell a reviewer to look for B. The comparison flags B for
investigation. It cannot tell the reviewer why B is missing.

A reviewer would first need to check which intake channels and time
periods the register covers. Requests missing from both sources would
escape this comparison. Both examples are hypothetical and fall outside
the tests below.

### What if every listed request matches?

The third respondent added that the comparison depends on the quality
of the intake register itself. VSO proposed reporting which channels and
period it covers, what supports its completeness and which integrity
checks, if any, the reviewer performed.

Consider a separate example. For a given day the web register lists two
requests, W1 and W2. Both appear in the service log. The reviewer has no
intake register for the mobile app.

| Question | Finding | What supports it |
| --- | --- | --- |
| Do the listed web requests appear in the log? | Both match. | W1 and W2 appear in both sources. |
| Did the register capture every web request? | Unresolved. | The comparison starts with the register. It cannot reveal a request missing from both sources. |
| Did the log capture every mobile request? | Unassessed. | The reviewer has no list of accepted mobile requests to compare. |

The next step is to check how the service recorded web requests and
protected the register from changes. Assessing mobile coverage would
require a source that also covers the app. This is an illustration,
separate from the tests below.

### What can the reviewer still report?

On 22 December the third respondent drew a parallel between the two examples.
VSO replied that the reviewer can still identify the original result and
report the matches for listed requests. The last column shows what a
reviewer would need to investigate each remaining question.

| Available record | What the reviewer can report | What would support a further finding |
| --- | --- | --- |
| A payment decision identifies the original Attestation Result but links only to the latest payment policy. | The original result is identifiable. The policy revision the payment service applied is unknown. | A record tying that decision to the policy identifier and revision the service used. |
| Both web requests listed for the day appear in the log. | Both listed requests match. The reviewer cannot tell whether the web register is complete, and mobile coverage remains unassessed. | Evidence of how the web register captured requests and a separate source covering mobile intake for that day. |

The payment service can change its rule without a new assessment by the
verifier. The examples illustrate reporting choices and add no tests.
In all, three people sent six technical replies to one request. VSO answered all six.

## Separate preservation enquiry

VSO asked whether it could submit a short comparison of
[Long-Term Evidence Preservation (LTEP)][ltep] with existing evidence record
and preservation service models, and which channel to use. The comparison
would identify overlaps and gaps. LTEP remains a research proposal. VSO has
sent the enquiry only and awaits a reply.

These exchanges fall outside both [December enquiry counts][counts].

## Was the renewal late?

In a separate technical exchange on 23 December, VSO explained why a reviewer
should record three findings separately. What did the evidence available at
the time support? Can the relying party accept the decision today? Did the
evidence remain protected in the meantime? Learning of a key compromise later
can change the second answer even when the original record stays the same.

Consider the first renewal in [VSO’s model][model]. It must occur before
day 80. The second renewal meets its deadline in all four cases below.
An upper bound of day 81 means the first renewal happened **by** day 81.
Both day 79 and day 80 fit that description. Only day 79 meets the deadline.

| Case | Evidence for the first renewal | Continuity result |
| --- | --- | --- |
| H14 | By day 79, with a matching link to the earlier record | `VALID` |
| H15 | By day 81, with the same link | `INDETERMINATE` |
| H17 | No independent upper bound, with the same link | `INDETERMINATE` |
| H19 | By day 79, but the link conflicts with the earlier record | `INVALID` |

H15 leaves the time range too wide. H17 supplies no upper bound at all.
To establish a late renewal, a reviewer would need evidence placing it
on or after day 80.

VSO reran its [existing model cases][checker]. The four results above match
the [published expectations][expected] and form part of the 28 cases in that run.
VSO did not run any external test cases. H17 starts with an unknown upper
bound. How a verifier handles a record with the timestamp itself omitted
remains an open test.

## Which time is missing?

In a follow-up, VSO asked which protection deadlines a reviewer could
establish. A check can confirm that a timestamp covers the bytes presented
to the verifier. A record needed to establish a deadline could still be
missing from those bytes.

Two existing cases in [VSO’s model][checker] illustrate different gaps.
The model takes the timing facts as inputs.

| Case | Question | What the reviewer knows | What is missing | Result |
| --- | --- | --- | --- | --- |
| H10 | Did the evidence exist before the key could have been compromised? | The evidence existed by day 20. | The earliest possible compromise time. | `INDETERMINATE` |
| H17 | Did the first renewal meet its deadline? | The renewal had to occur before day 80. | An independent upper bound on the renewal time. | `INDETERMINATE` |

In H10 the reviewer needs the cutoff. In H17 the reviewer needs a time
to compare with the cutoff. If a required deadline cannot be established
from any trusted source, VSO would leave continuity unresolved and report
any successful check of the stored bytes separately.

VSO requested a breakdown by case, recounted the reported outcomes and
replied that a key reference alone cannot establish which records were
preserved. For example, a directory may identify the key used to sign an
approval even when the approval itself is missing. The reviewer still
needs the rule that specifies which records must be present and what
substitutes, if any, it permits.

VSO did not run the external software or independently reproduce its results.
The two rows above come from the same [28 local cases][expected].

## A check performed by day 101

Suppose a record says the verifier used version 2. A reviewer knows the
check took place by day 101. Is that enough?

In VSO’s [synthetic policy model][model], version 1 applies before day 100
and version 2 applies from the start of day 100. Day 99 and day 100 both fall
within that time limit. The applicable policy differs between the two days.

| Case | Possible day of the check | Version in the record | Result for that version |
| --- | --- | --- | --- |
| H02 | Any day up to and including 101 | 2 | `INDETERMINATE` |
| H04 | 99 through 101 | 1 | `INDETERMINATE` |
| H03 | Exactly 100 | 2 | `VALID` |
| H24 | Exactly 100 | 1 | `INVALID` |

H03 and H24 use the same day. The declared version alone changes the result.
For H04, keeping both policy versions still leaves the day of the check
unresolved. A reviewer needs a time bound that places the check on one
side of the change.

VSO ran `model_cases()` in the [local checker][checker]. All 28 H-series
results matched the [published expectations][expected]. The four rows above
show how the model compares a version claim with a supplied time interval.
It assumes the policy schedule and time bounds in these rows. It cannot
show which rules a live verifier actually executed. VSO ran this comparison
with AI assistance. No external review or adoption is implied.

---

## 日本語

### 最初の判定にはどの基準を使ったか

2026年12月19日、VeritasChain Standards Organization（VSO）は、
Verifiable AI Provenance Framework（VAP）について技術的な意見を求めるメールを1通送った。
論点は二つある。

1. AIが実行時に下した判断の記録を、検証者はどう扱うか。検証する証拠、別の主張を裏付ける情報、
   比較のための参照値のいずれかに当たるか。それとも評価の対象外か。
2. 判定基準が変わった後でも、検証者が当時どの版を使ったかを確認できるようにするには、
   判定結果とともに何を残すとよいか。

### 技術的な回答とVSOの返信

最初の回答者は、実行時の観測記録をどのシステムが生成したかを収集・保護の方法から確認できる場合に、
その記録を証拠として扱うよう提案した。判定結果には基準の識別子と版、ダイジェスト、
判定時刻を結び付け、基準の原文は別に保管する案も示された。

VSOは、監査時に観測記録、検証者の判定結果、後から加わる説明を区別できるようにしたいと返信した。
例えば、ログに判定結果の受領を記録すると、登録に関する事実が一つ加わる。その際も、元の判定を
誰が行ったかをたどれるようにする。

また、検証者が証拠を評価した基準と、結果を利用する側が行動を決めた基準を分けて記録するよう提案した。
判定ごとにダイジェストの計算方法を記録し、当時の基準をバイト単位で保存して、再現に必要な入力も残す。
検証者が改訂後の基準で証拠を再評価したときは、その結果を別に残す。当時の基準や必要な入力が欠けている場合、
過去の判定結果を報告することはできても、その判定を再現したとは言えない。

VSOは引き続き意見を求めた。これらのやり取りから合意や採用は確認できない。

### 過去の判定を再現できれば今の支払いを許可できるか

12月22日、別の回答者から、過去の判定を今も利用できるか、自動処理を行うシステムはどう判断するのかと
質問があった。VSOは、当時の判定結果をそのまま残し、今求められている操作について別に判断を記録する案を返信した。

検証者は証拠を評価する。その結果を利用する側は、自らの基準を当てはめて実行の可否を決める。
[RFC 9334第3節][roles]はこの役割分担を、[第10節][freshness]は結果の古さを基準に照らして判断する方法を説明している。

例えば、支払いの自動実行には直近5分以内の判定が必要だとする。ここでは元の判定時刻が不明でも、
保存した入力があれば同じ判定を再現できると仮定する。11時に再現しても、元の判定時刻は変わらない。

| 元の判定時刻 | 11時に確認できること | この例での対応 |
| --- | --- | --- |
| 10時 | 判定から60分が経過している。 | 許容時間を超えたため、自動実行を見送る。 |
| 不明で、ほかに時刻の証拠もない | 判定からの経過時間を確かめられない。 | 経過時間が不明のため、自動実行を見送る。 |

どちらも支払いは自動実行されない。前者では条件を満たさないことが分かり、後者では判断に必要な証拠が足りない。
元の判定で条件を満たしたという記録だけでは、この違いが残らない。

VSOは、今回の判断を元の判定結果に結び付け、求められた操作、現行基準の版、判断時刻、結論、理由を記録するよう提案した。
5分という制限は説明用の仮定である。この例はVAPへの提案であり、以下の模擬試験には含まれない。

### 支払い側の基準だけが変わるとどうなるか

3人目の回答者は、検証者が証拠を再評価しなくても、支払いサービス側は自らの基準を変更できると指摘した。
VSOは、判定結果と確認時刻を固定して比較する例を返信した。

11時に、10時57分に発行された判定結果を使うとする。支払いサービスが許容する経過時間だけを変えてみる。

| 経過時間の上限 | 同じ判定からの経過時間 | 時間の条件を満たすか |
| --- | --- | --- |
| 5分 | 3分 | 満たす。上限まで2分ある。 |
| 2分 | 3分 | 満たさない。上限を1分超えている。 |

実際の判断に適用する基準は一つである。VSOは追加の返信で、元の判定結果への参照とともに、
適用した基準の識別子と版を記録するよう提案した。異なる二つの基準にどちらも第1版があり得るためである。
表の2行は基準を変えた場合の比較で、検証者が発行した判定結果は1件だけである。
時間の条件を満たしていても、それだけで支払いが実行されたとは分からない。

#### 支払いの判断に使った基準はどの版か

支払いサービスが実際に適用した版を、後から特定できるようにする必要があるとの補足があった。
VSOは次の例を返信した。

11時にサービスは第7版を適用した。11時05分には、最新版へのリンクが第8版を指している。
11時05分に調べると、何が分かるか。

| 確認できる記録 | 11時の判断について分かること |
| --- | --- |
| 判断の記録に、元の判定結果への参照とともに、基準の識別子と第7版が残っている。 | 照合すべき版は第7版と分かる。記録だけでは、サービスがその基準どおりに動作したかは分からない。 |
| リンクだけが残り、判断と版を結ぶ履歴がない。 | 適用した版は不明。今リンクを開くと第8版が表示される。 |

判断が当時の基準に沿っていたかを確かめるには、記録された版の本文と、サービスが判断に使った入力も必要になる。
この例は既存の判定結果に基づく一つの判断を扱っており、試験件数には含めていない。

#### ログに残るはずの依頼をどう確かめるか

同じ回答者は、サービスが記録を確定する前に依頼が抜け落ちる可能性も指摘した。
VSOは、ログとは独立した受付台帳と依頼の識別子を照合する方法を提案した。

例えば、受け付けた依頼をすべて対象期間の終了までにログに記録する決まりだとする。
同じ期間の受付台帳にはA、B、Cがあり、確定したログにはAとCがある。
AとCの受領証だけでは、Bを探す必要があると気付けない。台帳との照合でBが調査対象になるが、欠落の原因までは分からない。

まず、台帳がどの受付経路と期間をカバーしているかを確かめる必要がある。
両方に残らなかった依頼はこの照合では見つからない。二つの例はいずれも仮定で、以下の試験には含まれない。

#### 台帳の全件がログにあれば何が分かるか

3人目の回答者から、受付台帳自体をどこまで信頼できるかについて補足があった。
VSOは、台帳が対象とする受付経路と期間、記録に漏れがないと判断する根拠、台帳の改変について実際に確認した範囲を示すよう提案した。

別の例を考える。ある日のウェブ受付台帳にはW1とW2の2件があり、どちらもサービスのログにある。
検証者の手元にモバイルアプリの受付台帳はない。

| 確認したいこと | 結果 | 根拠 |
| --- | --- | --- |
| ウェブ受付台帳の各依頼がログにあるか | 2件とも一致 | 台帳とログの両方にW1とW2がある。 |
| ウェブ経由の全依頼が台帳に載ったか | 未確定 | 台帳を起点とする照合では、両方から漏れた依頼を見つけられない。 |
| モバイルアプリ経由の全依頼がログにあるか | 未評価 | アプリで受け付けた依頼の一覧がなく、照合できない。 |

次に、ウェブで受け付けた依頼の記録方法と、台帳の改変を防ぐ仕組みを確認する。
アプリの記録範囲を評価するには、アプリでの受付を対象にした資料が必要になる。この仮の例は以下の試験に含まれない。

#### 記録の一部が欠けても何を報告できるか

12月22日、3人目の回答者が二つの例の共通点を指摘した。
VSOは、元の判定結果を特定できることと、台帳に載った依頼の一致は引き続き報告できると返信した。
表の右端には、残る疑問を調べるために必要な資料を示した。

| 手元の記録 | 報告できること | さらに確認するために必要な資料 |
| --- | --- | --- |
| 支払いの判断記録には、元の判定結果（Attestation Result）への参照と支払い基準の最新版へのリンクが残る。 | 元の判定結果は特定できる。支払いサービスが適用した版は不明。 | 当該の判断と、実際に使った基準の識別子および版を結び付ける記録。 |
| その日のウェブ受付台帳に載る2件がログにある。 | 記載された2件は一致。ウェブ台帳に漏れがないかは未確定で、アプリ経由の依頼は未評価。 | ウェブ台帳への記録方法を確認できる資料と、当日のアプリ経由の受付を確認できる別の資料。 |

支払いサービスは、検証者が改めて判定しなくても支払い基準を変更できる。
以上は報告方法の例で、試験件数には含めていない。
一つの照会に3人から計6通の技術的な回答があり、VSOは6通すべてに返信した。

### 長期保全に関する別の照会

VSOは、[長期証拠保全（LTEP）][ltep]と既存の証拠記録・保全サービスのモデルを比べ、
重複する点や不足する点をまとめた短い資料をレビューに提出できるか、どの窓口を使えばよいかを尋ねた。
LTEPは研究段階の提案である。今回は照会だけを送り、回答を待っている。

いずれのやり取りも[12月の二つの照会集計][counts-ja]の対象外である。

### 証拠の更新は期限に遅れたか

12月23日の別の技術的なやり取りで、VSOは三つの判定を分けて記録する理由を説明した。
当時の証拠からどこまで判断できたか。今もその判断を受け入れられるか。その間、証拠の保護が続いていたか。
元の記録が同じでも、後から鍵の漏えいが判明すると、二つ目の答えは変わり得る。

[VSOの模擬試験][model]では、1回目の更新を80日目に入る前に行う必要がある。
次の4件では、いずれも2回目の更新は期限内に行われた。1回目の更新が**81日目まで**と分かっても、
79日目と80日目の両方があり得る。この二つのうち期限に間に合うのは79日目だけである。

| ケース | 1回目の更新について分かること | 保護の継続性 |
| --- | --- | --- |
| H14 | 79日目までに更新し、直前の記録への参照も一致 | `VALID` |
| H15 | 81日目までに更新し、参照は一致 | `INDETERMINATE` |
| H17 | 独立した証拠から更新時刻の上限を確定できず、参照は一致 | `INDETERMINATE` |
| H19 | 79日目までに更新したが、直前の記録への参照が不一致 | `INVALID` |

H15では更新日を絞り切れず、H17では上限自体が分からない。
遅れを確定するには、更新が80日目以降だったと示す証拠が必要になる。

VSOは[既存の模擬試験][checker]を再実行した。上の4件は再実行した28件の一部で、結果は[公表済みの期待値][expected]と一致した。
外部の試験ケースは実行していない。H17でモデルに渡すのは時刻の上限が不明という条件である。
タイムスタンプ自体を省いた記録を検証器がどう扱うかは、今後の試験課題である。

### どの時刻が分からないのか

その後、VSOは証拠の保護期限をどこまで確定できるかを尋ねた。
手元のデータ全体がタイムスタンプの対象だと確認できても、期限を特定するための記録がその中にあるとは限らない。

[VSOの既存の模擬試験][checker]から、不足する情報が異なる2件を示す。時刻に関する条件はモデルへの入力である。

| ケース | 問い | 分かっていること | 不足している情報 | 判定 |
| --- | --- | --- | --- | --- |
| H10 | 鍵が漏えいし得た時点より前に証拠が存在したか | 証拠は20日目までに存在した | 鍵が漏えいし得た最も早い時点 | `INDETERMINATE` |
| H17 | 1回目の更新は期限に間に合ったか | 80日目に入る前に更新する必要がある | 独立した証拠に基づく更新時刻の上限 | `INDETERMINATE` |

H10では期限が分からず、H17では期限と比べる時刻が分からない。
必要な期限を信頼できる情報源から確定できない場合、VSOは保護の継続性を判定不能とし、
保存データについて確認できたことを別に報告する案を示した。

VSOはケース別の結果を依頼し、届いた報告を再集計した上で、鍵を特定できても何が保存されたかは分からないと返信した。
例えば、承認記録が欠けていても、署名に使う鍵は台帳から特定できる場合がある。
次に確認するのは、どの記録を必須とし、何を代わりに認めるかを定めた規則である。

VSOは外部のソフトウェアを実行しておらず、その結果も独自には再現していない。
表の2件は[既存の模擬試験28件][expected]に含まれる。

### 101日目までに判定したと分かる場合

記録には第2版を使ったとある。判定が101日目までに行われたと分かれば、その記載を裏付けられるだろうか。

VSOの[模擬試験][model]では、100日目に入る前は第1版、100日目の開始時からは第2版を適用する。
99日目の判定も100日目の判定も101日目までに行われているが、適用する版は異なる。

| ケース | 判定が行われた可能性のある日 | 記録上の版 | その版についての判定 |
| --- | --- | --- | --- |
| H02 | 101日目以前 | 第2版 | `INDETERMINATE` |
| H04 | 99〜101日目 | 第1版 | `INDETERMINATE` |
| H03 | 100日目と確定 | 第2版 | `VALID` |
| H24 | 100日目と確定 | 第1版 | `INVALID` |

H03とH24は判定日が同じで、記録上の版だけが違う。H04では基準を両方とも保存していても、
判定がどちらの版の適用期間に入るかは確定できない。区別するには、判定時点をいずれかの期間に絞れる証拠が要る。

VSOが[検証コード][checker]の `model_cases()` を実行したところ、H系列28件の結果がすべて
[公開済みの期待値][expected]と一致した。表の4件は、基準の切り替え時点と判定日の範囲を前提に、
記録上の版と照合した例である。実際のサービスで検証者がどの基準を使ったかは分からない。
VSOがAIの補助を受けて実施した比較であり、外部レビューや採用を示すものではない。

[roles]: https://www.rfc-editor.org/rfc/rfc9334.html#section-3
[freshness]: https://www.rfc-editor.org/rfc/rfc9334.html#section-10
[counts]: 2026-12-16-vap-enquiries.md#how-to-read-the-figures
[counts-ja]: 2026-12-16-vap-enquiries.md#照会を始めた日ごとの集計
[ltep]: ../proposals/ltep/README.md
[model]: ../experiments/ltep/historical-policy.md#1-distinguish-the-historical-questions
[checker]: ../experiments/ltep/historical_policy.py
[expected]: ../experiments/ltep/historical_expected.json
