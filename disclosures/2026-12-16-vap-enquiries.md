# VAP technical enquiries opened on 14–17 December 2026

**25 December 2026, 03:05 JST (18:05 UTC on 24 December)** · [日本語](#日本語)

Updates through 28 December cover [email delivery](#what-happened-to-the-four-delayed-emails),
the [SDK listing proposal](#why-did-the-sdk-proposal-close) and the
[trading event viewer](#why-was-the-viewer-listing-declined).
The 30 December update covers [two directory decisions](#what-did-the-directory-publish).
On 31 December VSO checked [which framework the list added](#which-framework-did-the-list-add).
The institutional figures below retain their original date.

VeritasChain Standards Organization (VSO), operated by VeritasChain Co., Ltd.,
contacted **1,026 institutions** about the [VAP draft][draft] and related technical questions.
Staff at **99 institutions** sent **114 replies**. These include acknowledgements, routing advice
and comments on the evidence a reviewer could examine. None reported technical validation of VAP.

## Did approval precede first use?

Staff at an institution first contacted on 14 December confirmed that
they were considering the technical question. VSO thanked them and
awaits their findings. The reply gave no assessment of VAP.

In a fictional credit assessment pilot, a lender changes its model.
A reviewer first sees an independent record of approval at 10:05.
A decision log shows the same model version in use at 10:00.
The approval could have occurred before or after that use. To establish
the order, look for evidence that dates the approval itself and ties
it to the exact version used. Check whether the log covers earlier uses
before calling 10:00 the first use.

**29 December 2026, 16:09 JST.** Adding this exchange to the 24 December
figures gives **115 staff replies from 100 of 1,026 institutions** and
**1,154 emails sent** (1,026 initial messages, 28 resends or address
changes and 100 follow-ups). The **936** open enquiries now comprise
**908** awaiting a first staff reply and **28** awaiting a further reply.
The administrative notice count stays at **152**. The original table
retains its date.

## What can a provider directory establish?

An office could not identify a public checklist for the archive example
and suggested contacting service providers through a directory. VSO
confirmed receipt. The directory gives a route for further enquiries.
It leaves open whether a provider checks the renewal signature and
the link to the earlier receipt separately. A reviewer would need a
description of both checks and their individual results to report
what happened in a particular case.

This was the first staff answer for an enquiry that already had an
automatic receipt. In the group of **46** institutions, **5** have
sent staff replies, **40** have yet to reply and **1** has uncertain
delivery. The original table keeps its date.

By **23:11 JST on 30 December 2026**, **101 of 1,026 institutions** had
sent **116 staff replies**. VSO sent **1,155 emails** (1,026 initial
messages, 28 resends or address changes and 101 follow-ups). Of **935**
open enquiries, **907** await a first reply and **28** a further reply.
The count of enquiries with administrative notices remains **152**.

## Can a technical provider join the discussion?

An earlier reply described eligibility for a programme that offers
guidance. VSO asked whether a controller based and registered
locally could invite its technical provider to a discussion led by
the controller. The question for that discussion is how to identify
the model that handled a request without copying personal records
into the audit trail. VSO awaits clarification on participation and
has submitted no application.

The follow-up reopened an enquiry from 14 December. By **06:31 JST
on 31 December 2026**, **101 of 1,026 institutions** had sent **116 staff
replies**. VSO sent **1,156 emails** (1,026 initial messages, 28 resends
or address changes and 102 follow-ups). Of **936** open enquiries,
**907** await a first reply and **29** a further reply. The count of
enquiries with administrative notices remains **152**.

## Which time did the receipt test change?

A staff member asked about the computer, the signatures and where VSO
checked the time. VSO explained that migration was a hypothetical
scenario. The [9 controls][receipt-tests] ran locally on macOS
with Node.js. All nine gave the expected results on the repeat run.
The test used synthetic data and involved no transfer between computers.

The approval and both receipts carry Ed25519 signatures. In
[case 4][receipts], VSO advanced the first receipt’s signed
`observed_at` value by **1 second** in memory without signing it
again. This field records when the archive observed the approval.
The check uses no file modification dates.

The first receipt’s signature failed. The renewal signature verified.
VSO recomputed the SHA-256 digest over the first receipt’s message
bytes followed by its raw signature. The result differed from the
digest stored in the renewal.
Neither observation time could be linked to the approval. VSO asked
which records to preserve for that comparison and awaits guidance.

The request for clarification brings the number of institutions
with a staff reply in this group to **6 of 46**. **39** await a first reply and delivery
to **1** remains uncertain.

By **15:01 JST on 31 December 2026**, **102 of 1,026 institutions**
had sent **117 staff replies**. VSO sent **1,157 emails** (1,026 initial
messages, 28 resends or address changes and 103 follow-ups). Of **936**
open enquiries, **906** await a first reply and **30** a further reply.
The count of enquiries with administrative notices remains **152**.

## Which model selected the first claim for review?

VSO clarified the purpose of a 14 December enquiry after a first staff
reply. The question concerns a simulated insurance workflow. VSO asked
which channel to use for a technical discussion and awaits guidance.
It has submitted no application for a trial.

In the example, a model selects claims for manual review. Start with
the first recorded selection. Which model version did the service use?
Find the approval for that version and check when it took effect.
A dated approval for a different version leaves the question open.
If the versions match, compare the effective time with the selection
time. Check for gaps in the log before calling this the first use.

By **18:58 JST on 31 December 2026**, **103 of 1,026 institutions** had
sent **118 staff replies**. VSO sent **1,158 emails** (1,026 initial
messages, 28 resends or address changes and 104 follow-ups). Of **936**
open enquiries, **905** await a first reply and **31** a further reply.
The count of enquiries with administrative notices remains **152**.

## Did the model run during the suspension?

A first reply to a **15 December** enquiry raised a question about
data minimisation. How could a reviewer check whether a suspended model
ran without keeping the contents of the files it processed? Service
availability and a model version help identify what to check.

VSO thanked the office and proposed counting operations by route for
that version during the suspension. Suppose the monitor counted zero
operations on the direct route but missed the queue. A reviewer can
report zero on the direct route. Activity through the queue remains
unknown. VSO closed the enquiry. This example describes a proposed
check, with no claim about a live service.

By **00:03 JST on 1 January 2027**, **104 of 1,026 institutions** had
sent **119 staff replies**. VSO sent **1,159 emails** (1,026 initial
messages, 28 resends or address changes and 105 follow-ups). Of **935**
open enquiries, **904** await a first reply and **31** a further reply.
The count of enquiries with administrative notices remains **152**.

## Which build processed the next batch?

A service rejects a model update. A monitor then sees a worker start the
new build. Did it process the next batch, or did a worker still running
the previous build handle it?

Consider three possible records for the same batch in a fictional service.

| Record available | What a reviewer can establish |
| --- | --- |
| A monitor saw the new build start. | The build started. It could have remained idle. |
| The queue assigned the batch to that worker. | The queue selected a destination. It could have reassigned the work before execution. |
| A reliable execution record links the batch, the attempt and the exact build that produced the result. | The reviewer can identify the build used for that result. Other attempts may have used a different build. |

In this example, the reviewer can follow the batch and attempt references
without recording anyone’s name. To trace the result one step further,
compare its identifier with the input recorded by the next service.

On 24 December, VSO reran the [seven approval tests][scope-test] locally.
All seven passed. In the simulation, the same refusal could accompany either
a start or no start. The tests cover the decision and the observed start.
The batch example illustrates what a reviewer would still need to check.

## Did the retry start the model again?

A provider tries to start a model. Attempt A times out, so the provider
tries again with attempt B. Two receipts arrive. Did B start the model?

In this [example][updates], the receiving system gives each start a unique
identifier and keeps it when it sends another copy of a receipt. Assume
the receipts reliably tie each start to the attempt that caused it.

| First receipt | Second receipt | What can the reviewer establish? |
| --- | --- | --- |
| A, start S1 | A, start S1 | One observed start. The second copy tells us nothing about B. |
| A, start S1 | A, start S2 | Two starts, both on A. These receipts leave B’s outcome open. |
| A, start S1 | B, start S2 | Two starts. The second one belongs to the retry. |

The start identifier answers how many distinct starts the reviewer can see.
The attempt identifier tells the reviewer which request caused each one.
To rule out another start, the reviewer also needs complete records for both
attempts. On 24 December, VSO reran the [12 retry tests](https://github.com/veritaschain/vap-spec/blob/fb693476b5be128106a03d1d6e9d411336391345/experiments/ltep/ca01/retry-evidence.test.mjs) locally.
All passed using synthetic records.

VSO opened this enquiry on 16 December. Staff asked for more detail on
18 December. On 24 December, their second reply explained the steps for
processing an enquiry. VSO asked for a public page or a general enquiries
channel covering how to document model updates without retaining customer
messages. An automatic receipt followed. The technical question remains open.

## Can a public list show which plan a customer approved?

On 17 December, VSO asked whether a published plan identifier could help
a reviewer [check a customer’s choice against an enrolment request](#which-rate-did-the-customer-choose).
In their first reply on 23 December, staff explained that the list identifies
the plans on offer. It cannot show which plan a customer approved or which
one an AI assistant requested.

VSO thanked the office and proposed linking the approval and the request
with a transaction reference. Suppose both plans A and B appear on the
list and the assistant requests B. What can a reviewer conclude?

| Approval record for that transaction | What the comparison shows |
| --- | --- |
| Plan B | The requested plan matches the approved plan. |
| Plan A | The assistant requested a different plan. |
| No approval record available | The reviewer cannot tell whether the plans match. |

The reference tells the reviewer which records to compare. The plan in
each record determines the result. This is a hypothetical example of [case CA-04][tariff-cases].
The office gave no technical assessment of VAP. VSO closed the enquiry.

## Did either reply include a technical assessment?

On 22 December, two offices sent their first staff replies. One confirmed
a referral and the other pointed to public guidance. Neither reply included
a technical assessment.

| Enquiry opened | What VSO asked | What the office reported |
| --- | --- | --- |
| 14 December | Could a reviewer establish whether the insurer had approved the model version before using it for a particular quote? | Staff passed the example to specialists for information and expected no further reply. |
| 16 December | When approval is withheld, which version of a customer support assistant, if any, starts? | Staff pointed to public accessibility guidance and explained the limits of individual advice. |

VSO thanked both offices and closed both enquiries. The referral leaves
the timing of approval unresolved. For the assistant, VSO explained that
[observing a model start](#does-the-approval-decision-control-which-model-starts)
and assessing the accessibility of the service are separate tasks.

Both enquiries had already received automatic acknowledgements. The two
automatic replies to VSO’s thanks leave the notice count unchanged.

## Who checks an outsourced model update?

On 22 December, an office that had [acknowledged the example][three] asked how
the parties would divide the work and manage risk. VSO reopened the 15 December
enquiry and described a fictional wallet service using synthetic data.

| Who | Proposed responsibility | Evidence for one screening request |
| --- | --- | --- |
| Wallet provider | Set the policy, approve the release and make the final onboarding decision. | The approved file digest, intended use and environment. |
| Technology partner | Deploy the release, run the model and return the result. The partner cannot approve its own changes. | A fresh digest of the file actually loaded, linked to the request and its result. |
| Provider’s oversight team | Sample decisions and follow exceptions through resolution. | The comparison for the same request, any manual review and the outcome of the investigation. |

If the measurement is missing, a reviewer cannot compare the files. Different
digests show a mismatch. In either case, VSO proposed pausing automated
processing, routing the application to a person and having the partner
investigate before resuming. A match alone cannot tell a
reviewer whether the screening result was correct.

In a [separate simulation][controls], a copied digest and a measurement of the
loaded file agreed until the file changed.

VSO asked whether a sample record would help. The office treated the fictional
case as a general technical enquiry and explained that it could take the matter
no further through that channel. VSO thanked the office and closed the enquiry.
The office gave no technical assessment of VAP. VSO sent no sample and tested
no live service.

The two replies and two follow-ups on this question belong to one institution
in the 15 December row. In the 17 December row, a
[reply about insurance filings](#which-model-produced-the-insurance-quote)
closed one enquiry. Two [renewal enquiries](#which-build-produced-the-renewal-score) now await
further replies.

## Did the supplier deliver the file the team tested?

On 22 December, an office suggested a meeting to clarify an exercise VSO
sent on 16 December. VSO proposed starting by email.

In the fictional example, a team tests a model that flags missing documents.
The supplier delivers a file with the same version label. VSO proposed recording
the digest of each file and the outcome of the comparison. VSO asked what else
a reviewer would need to check that comparison later.

A reviewer can use the two digests to compare the tested and delivered files.
The file could still change before startup. In [VSO’s separate simulation][controls],
a digest copied from the manifest stayed the same after a file change.
Measuring the bytes loaded at startup revealed the change.

In a second reply, the office asked how the exercise would work and
again suggested a meeting. VSO described three checks by email. The
exercise uses fictional applications and requires no applicant files.

| Stage | What would the team record or check? |
| --- | --- |
| Approval | Record the digest of the tested file, the date and a reference to the test. |
| Delivery | Compute the digest of the delivered file and record the comparison. If the digests differ, the earlier approval does not cover the delivered file. |
| Startup | Compute the digest of the file the system actually loads. A match at delivery alone cannot establish what ran. |

VSO asked whether to explain the approval record or the startup check
in more detail. On 24 December, VSO offered two meeting times in one email
to discuss how to check whether the system loads the file the team tested
and approved. VSO awaits a further reply. The office has yet to confirm
a time or provide a technical assessment.

The 16 December row counts one enquiry, two staff replies and three VSO
follow-ups, including the scheduling email.

## Did the answer arrive in time?

A reviewer finds a correct answer in the file. Was it available when the team
made its decision? In [VSO’s simulation][example], the answer reflects the
withdrawal of permission at tick 10. The decision comes at tick 12. Only the
arrival time changes across these three cases.

| Answer arrives | What the record supports |
| --- | --- |
| Tick 11 | The answer was available before the decision. Whether the team used it remains open. |
| Tick 12 | Both events have the same recorded time. Their order is unknown. |
| Tick 13 | The answer was correct but arrived too late to inform the decision. |

Use identifiers to link the response and decision to the same attempt and approval.
Keep the arrival time separate from the time the source read the record.
If receipt and decision share a timestamp, look for a log that records their order.
[The earlier comparison](#what-can-an-auditor-tell-from-the-arrival-time)
shows why an answer can also go stale in transit.

On 21 December, one office explained that giving general technical opinions
fell outside its remit. VSO thanked the office and closed the enquiry opened
on 16 December. The comparison above is VSO’s own work. The office did not
assess it.

### Can a sequence number settle a tie?

Suppose the same service records receipt of a reply and a decision in the same
second. It assigns number 41 as the reply arrives and 42 as it makes the decision.
If both entries refer to the same attempt and share a counter that advances in
event order, the reviewer can place receipt first. If a collector assigns those
numbers later, they show only the order of import. To tell which reply informed
the decision, the reviewer still needs a link from the decision to that reply.

On 22 December, a second office suggested where to direct this question.
VSO thanked the office and closed the enquiry without contacting anyone else.
The office gave no technical opinion. VSO chose 41 and 42 for illustration.

## Which versions appeared together?

One office replied under a different subject on 21 December. It said the question
fell outside its remit and gave no technical assessment. VSO matched the reply to
the original enquiry, thanked the office and closed the enquiry. The 17 December
row gains one first staff reply and one follow-up. The institution was already counted.

In [case B of VSO’s exercise][worksheet], the system recorded a change as held,
yet a later capture shows the new text. VSO extends that example to a web summary
and the document it describes. Suppose a reviewer saves a revised summary at 09:00
and the previous edition of the document at 09:10. The summary could have changed
again at 09:05. The two captures alone cannot establish that both versions were
available together.

Compare each time-stamped copy with its publication history. Look for an interval
when the same audience could retrieve both versions. Even an overlap leaves open
what any individual actually read.

## One transfer, two records

How can a reviewer link an approval to a later confirmation without counting
the same transfer twice? On 21 December, one office pointed VSO to public
reporting guides and technical resources. The office gave general guidance
and did not assess the [payment example](#did-the-approved-payment-go-through).

VSO thanked the office and closed the enquiry. This was the first staff
reply to an enquiry opened on 17 December. The earlier automated
acknowledgement still counts once in the notice total.

In [VSO’s follow-up exercise](2026-12-21-vap-payment-count.md), two rows show a settled payment.
One is a lookup and the other is a read of the saved result. Readers can compare three files
from the same run and check how many times the provider changed the test balances.

## Three submission routes

On 19 December at 10:42 JST, VSO resent one enquiry to the published address
after a connection timeout. The resend brought the email count to 1,127 at
10:47 JST that day and returned one enquiry to the first-reply queue.

The mail service sent two delay notices for the resend. On 22 December,
it reported that delivery had failed after a connection timeout. VSO
removed one enquiry from the first-reply column for 15 December, the day
it opened. VSO made no further attempt.

The original email and the resend each generated two delay notices and
one final failure notice. That is one enquiry, two emails sent and four
of the nine delay notices across the series. Neither failure counts as
a reply from staff.

VSO also prepared two letters. One includes a technical annex and awaits a valid
electronic signature. VSO checked the office address against a government directory
and prepared the other letter for mailing. Neither has been submitted. The two letters add no emails,
institutions or acknowledgements to the count.

## Replies through 08:04 JST

On 19 December, between the [02:02 JST count][previous-0202] and 08:04 JST, six institutions replied for the
first time and one sent a second reply. VSO sent six follow-ups. VSO thanked the latest
respondent and closed that enquiry. An earlier automated acknowledgement
remains in the notice count.

Four first replies arrived between 06:00 and 07:00 JST. One team explained why
a valid renewal signature could leave [both observation times unsupported][times].
VSO thanked the team and closed that enquiry. Of the [other three enquiries][three],
one [reopened on 22 December](#who-checks-an-outsourced-model-update) and closed again that day.
VSO also awaits further replies on a payment example and a retry.

Earlier, a [second reply][quote] identified who keeps the link between an insurance
quote and a software build. That enquiry stayed closed. Another office asked for
[clarification][deletion] before registration. VSO explained its role and why it had
contacted that office. Registration remains unconfirmed.

A [separate research exchange][research] concerns gaps in observation. The proposal
was forwarded and VSO replied. That thread falls outside both enquiry counts.

## Earlier correspondence

From the [08:50 JST count on 18 December][previous-0850] to 02:02 JST on 19 December, staff sent **eighteen replies**
and VSO sent **sixteen follow-ups**. Seventeen institutions replied for the first time. One sent a further reply.
One earlier enquiry ended in a delivery failure. No new institution entered the series.

The [18–19 December record][updates] covers those replies and three administrative
notices. It also shows how a reviewer can distinguish a second start after a timeout
from a second copy of a receipt for the first start.
A [separate wording review][wording] covers missing evidence and unperformed checks.
It changes neither the main totals nor the separate group of 88 initial emails.

On 18 December, between [01:21 JST][previous-am] and [08:50 JST][previous-0850], VSO received **nine staff replies** and sent
**five follow-ups**. Eight institutions replied for the first time. One sent a further contact
number for a tariff enquiry.

One team invited VSO to explain its work for educational purposes. VSO asked to begin by
email and shared a payment example. No meeting was booked. The [morning record][review]
summarises the nine replies and shows how a reviewer can check a transfer after the
provider’s response is lost.

From [13:37 JST on 17 December][previous-replies] to [01:21 on 18 December][previous-am],
staff sent 20 replies and VSO sent 20 follow-ups. Nineteen institutions replied for the
first time in this series. One institution indicated that a team would get in touch about an
online meeting. No date had been agreed at that point.

Those replies raised two practical questions. How can a reviewer establish whether approval
preceded the first use of a model? How can a reviewer detect a missing attempt if the
number of records looks right? The [worked example below](#can-three-records-cover-only-two-attempts)
uses VSO’s own test data.

Between the [12:26][before-legal] and [13:37 JST][previous-replies] updates on 17 December,
VSO contacted **56 institutions in 30 countries and territories**, including legal services
regulators, bar associations and notarial bodies. VSO sent one enquiry to each, using seven
languages across the group. Two institutions have since replied about the scope of their work.
The other 54 await a first staff reply. Seven automated notices are counted separately.

Staff at two other institutions contacted on 17 December confirmed forwarding enquiries
to colleagues. VSO asked each for public material. Both enquiries remain open.

The [13:37 JST total][previous-replies] already included one clarification sent after the
[13:32 update][before-clarification]. VSO could not establish who wrote the request delivered
through an automated system. The enquiry already had a notice, so the request added
nothing to the staff or notice counts.

The [follow-up record][follow-ups] pairs four staff replies and two notices with VSO’s
questions and next steps. It reconciles the 13:37 JST count on 17 December with the 01:21 count on 18 December.

## How to read the figures

Each enquiry counts once, on the date VSO first contacted that institution in this series.
The same row includes later messages, even if they arrived on another day. The two rightmost
columns count enquiries still awaiting a first reply or a further reply from staff.

| Opened (JST) | Enquiries | Emails sent | Institutions replying | Staff replies | First pending | Further pending |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 14 Dec | 117 | 155 | 27 | 34 | 88 | 6 |
| 15 Dec | 71 | 80 | 4 | 6 | 62 | 1 |
| 16 Dec | 295 | 322 | 26 | 28 | 263 | 9 |
| 17 Dec | 543 | 596 | 42 | 46 | 496 | 11 |
| **Total** | **1026** | **1153** | **99** | **114** | **909** | **27** |

- **1,153 emails** comprise 1,026 initial messages, 28 resends or changes of address and 99 follow-ups.
  VSO also used web forms for two of these enquiries.
- **936 enquiries** await a reply. Of these, 909 await a first staff reply and 27 a further reply.
  Of the 90 outside the waiting list, 72 had a staff reply, 15 had delivery or mailbox issues
  and three received only procedural notices. The two unsent letters concern one staff reply
  and one procedural notice. Two other procedural notices still await a decision.
  By 10:47 JST on 19 December, seven delay notices concerned five enquiries. Three original attempts
  remained unresolved and two had failed. Both later notices concerned a resend
  after one of those failures. The total is now **nine delay notices for the same five enquiries**.
- **152 enquiries** received at least one automated or standard administrative notice.
  VSO counts at most one notice per enquiry. Repeated routing messages, duplicate registration
  numbers, acknowledgements of follow-ups, calendar messages and surveys add nothing to this
  count. A standard forwarding message with no confirmed staff author counts as a notice.

The [19:58 JST snapshot on 22 December](https://github.com/veritaschain/vap-spec/blob/cfd02ba1321e0a8839ebd1348068db840becdc3b/disclosures/2026-12-16-vap-enquiries.md#how-to-read-the-figures) recorded 102 replies from 91 institutions.
Since then, eight institutions have sent their first staff replies. Two enquiries
began on 14 December, three on 16 December and three on 17 December.
VSO thanked five offices and
[clarified the scope of the exercise](#can-three-records-cover-only-two-attempts) for a sixth.
VSO closed those six enquiries. On the [seventh enquiry](#which-build-generated-the-warning),
VSO sent a clarification, received a second reply and closed the exchange
with a thank-you. The earlier automated receipt was already in the count of 151.

On another enquiry opened on 14 December, staff offered to check whether
a colleague could review a model approval example. VSO acknowledged that
second reply and later asked whether a reviewer was available. The question
is which record would show that the deployed version had approval before
its first use. VSO now awaits a further reply. The two outgoing messages
concern the same enquiry. No one has confirmed a review or reported a result.

The [file delivery enquiry](#did-the-supplier-deliver-the-file-the-team-tested) also received a second staff reply.
VSO explained the checks and later sent one email proposing meeting times.
The [model update enquiry](#did-the-retry-start-the-model-again) also drew a second staff reply.
VSO’s follow-up kept the enquiry on the waiting list. Its automatic receipt
adds nothing to the notice count because the original enquiry already had one.

The first reply from the eighth institution arrived under a different subject. VSO matched it
to the 16 December [batch enquiry](#which-build-processed-the-next-batch).
A staff member acknowledged receipt and described the office’s remit.
The reply left the technical question unanswered and gave no indication
that a review would follow. VSO sent no follow-up and removed the enquiry from the waiting list.

Eight first replies and four second replies brought the total from 102 to 114.
The number of institutions rose from 91 to 99.

By 23 December, VSO had sent [88 other initial emails and twelve follow-ups][separate].
Staff at eleven institutions sent fourteen replies in that group. The latest reply
clarified the office’s remit and left the [technical question](2026-12-18-vap-enquiry-updates.md#does-a-missing-receipt-mean-the-installation-failed)
unanswered. The table and totals above exclude that group.

After the 10:47 JST count on 19 December, VSO sent a [separate request for feedback](2026-12-19-vap-policy-history.md)
about interpreting a result after a policy change. Three people sent six
technical replies. VSO answered all six. The first exchange concerned
preserving the original assessment. The second concerned [using it for a decision today](2026-12-19-vap-policy-history.md#can-a-reproducible-result-authorize-a-payment-today).
On 22 December, the third exchange covered [a change to the payment rule alone](2026-12-19-vap-policy-history.md#what-if-only-the-payment-rule-changes)
and [how an independent register can reveal a missing request](2026-12-19-vap-policy-history.md#which-requests-should-appear-in-the-log).
The third respondent followed up about the reliability of the register.
VSO explained [what a match across the listed requests can show](2026-12-19-vap-policy-history.md#what-if-every-listed-request-matches).
In a second follow-up, the same respondent stressed the need to identify the
revision the service applied. VSO illustrated [what a link to the latest revision leaves open](2026-12-19-vap-policy-history.md#which-revision-did-the-service-apply).
A third follow-up connected the two examples. VSO explained [which findings the available records still support](2026-12-19-vap-policy-history.md#what-can-the-reviewer-still-report).
All three exchanges fall outside the two enquiry counts.

The [18:07 JST snapshot](https://github.com/veritaschain/vap-spec/blob/383570a5b8d00a436c1465e6299e0db7e3e18962/disclosures/2026-12-16-vap-enquiries.md#how-to-read-the-figures) recorded five technical replies to the separate policy enquiry. The institutional totals remain unchanged.

A second message asked [which receipt checks a reviewer can report](2026-12-19-vap-receipt-inputs.md)
when only one comparison input is available. A routing notice and one technical
reply arrived. VSO replied on 21 December JST, distinguishing a missing input
from a failed comparison. This exchange falls outside both counts.

VSO also asked [how to submit a preservation comparison](2026-12-19-vap-policy-history.md#separate-preservation-enquiry)
for review. That enquiry awaits a reply and falls outside both counts.

In a separate exchange, VSO distinguished the original decision, present
acceptance and continuity of protection. [Four existing examples](2026-12-19-vap-policy-history.md#was-the-renewal-late)
show what a renewal time can establish. In a follow-up, VSO asked
[which time a reviewer could establish](2026-12-19-vap-policy-history.md#which-time-is-missing)
and requested the results by case. After reviewing the reported results,
VSO distinguished identifying a key from establishing that the required
record was preserved. This exchange falls outside both counts.

On 20 December, VSO sent [two background messages on decision records](2026-12-20-vap-decision-records.md#correspondence)
to editors. One automatic reply arrived. An editor then requested a sample
and VSO asked about the format. The editor’s second reply confirmed that an
existing sample would do. VSO thanked the editor in a second follow-up.
VSO has sent no sample. These exchanges fall outside both counts.

The [editorial correspondence on 22–23 December](#what-did-the-editor-request) is separate from the two
enquiry counts and the pilot figures.

By 22:00 JST on 22 December, VSO had sent [53 initial emails about a VCP pilot](2026-12-21-vcp-payout-review.md#correspondence)
and 16 follow-ups. Eleven teams sent 21 replies. Five declined, three suggested
other contacts and two offered to share the proposal internally. One other
team reported passing the information to the relevant department.
One proposal received two automatic acknowledgements and two staff replies.
The same team said it would contact VSO if it needed details. VSO sent no further message.
An automatic closure and a survey also stay with their original enquiries.
A [later ticket closure](2026-12-21-vcp-payout-review.md#what-did-the-support-system-close) on 24 December
left the staff reply count unchanged.
VSO also matched [two records outside the email count](2026-12-21-vcp-payout-review.md#which-records-fall-outside-the-email-count)
to pilot proposals. The proposals concerned records for reviewing a trading
evaluation or payout decision. This group falls outside both enquiry counts.
No team confirmed a pilot.

[Three technical exchanges](2026-12-21-vap-evidence-checks.md) concerned authority,
evidence of delivery and the scope of a file check. VSO replied in all three
threads. VSO then received [four technical follow-ups](2026-12-21-vap-evidence-checks.md#receipt-of-a-link)
and replied twice. VSO also received two administrative confirmations,
one about receipt of a link and one about [the scope of a review](2026-12-21-vap-evidence-checks.md#what-should-one-audit-row-show).
VSO sent a clarification and a thank-you about wording. A later recap under
another subject added no finding and required no further reply. All these
messages fall outside both enquiry counts and the pilot figures.

The [16 December record at 21:58 JST][earlier] covers only the first row. It is included in the total.
Since 13:37 JST on 17 December, VSO has sent 12 follow-ups for the 14 December row,
3 for 15 December, 21 for 16 December and 36 for 17 December.
The [06:37 update][morning] already counted a thank-you sent after the
[06:36 count][previous-count] on 17 December.

## Which enquiry does a receipt cover?

At **13:00 JST on 28 December**, VSO had one automatic notice that could
relate to either of two VAP enquiries. Both went to the same institution.
The notice carried a new reference but no link to the original message
and no description of the question. The date alone cannot tell a reviewer
which enquiry the institution received.

VSO left the notice unassigned and sent no reply. The count remains
**152 enquiries** with administrative notices in this series. A later
message that links the reference to a particular question would let VSO
revisit the match. The notice provides no technical assessment.

## What did the editor request?

On 22 December, VSO sent editors examples of how to check [whether a model started after a refusal](#does-the-approval-decision-control-which-model-starts)
and [whether two settlement records reflect one payment](2026-12-21-vap-payment-count.md).
One editor requested the release in plain text. VSO sent the revised copy
in the same thread. A publication decision remains unconfirmed for that
submission. The request provided no technical assessment.

| Outgoing email on 22 December (JST) | Initial messages | Follow-ups | Total sent |
| --- | ---: | ---: | ---: |
| Through 22:00 | 16 | 0 | 16 |
| After 22:00 | 19 | 1 | 20 |
| **Total** | **35** | **1** | **36** |

The revised copy accounts for the one follow-up. Three automatic acknowledgements
concerned separate web submissions. They confirm receipt only and add nothing
to the email total.

On 23 December, a second editor suggested an article about the model start
simulation. VSO asked whether the article would follow the original news
submission or replace it. VSO awaits clarification. The editor reported
no publication decision or technical assessment.

By 10:00 JST on 23 December, editors had replied to two of the 35 submissions.
VSO had sent two follow-ups.
Those exchanges account for 37 outgoing emails.

## What did the four new messages cover?

On the morning of 23 December, VSO sent four more emails. Two drew
automatic acknowledgements. Neither confirmed an editorial decision or
a technical assessment.

| Material VSO shared | What a reader can check | Response by 10:00 JST |
| --- | --- | --- |
| Audit worksheet | Which execution records show how many shares changed hands? Two notifications alone do not establish the number of shares traded. | Automatic acknowledgement |
| A source for an earlier VCP edition | Does the cited edition match the one the article described? | Automatic acknowledgement |
| A redacted log | Can a reviewer trace the shared copy to the original and the edits? The copy alone cannot show whether all sensitive values were removed. | No reply |
| [Model start simulation](#does-the-approval-decision-control-which-model-starts) | Did the model start after a refusal? Match the start observation to the same attempt. A missing observation leaves the outcome open. | No reply |

At 10:00 JST, all four were awaiting a reply from an editor. VSO had sent
41 emails across 39 threads since 22 December.

## Why do 52 emails appear in 49 threads?

VSO sent ten new submissions and one correction between 10:00 and 11:00 JST.
The correction distinguished the author of the teaching guide from its
publisher. It stayed in the original thread, as did the earlier revised
copy and the question about the proposed article.

| Sent by VSO (JST) | New threads | Follow-ups | Outgoing emails |
| --- | ---: | ---: | ---: |
| 22 December | 35 | 1 | 36 |
| 23 December through 10:00 | 4 | 1 | 5 |
| 23 December after 10:00 through 11:00 | 10 | 1 | 11 |
| **Total** | **49** | **3** | **52** |

The ten new submissions posed four kinds of questions.

| Topic | New threads | Question for the reader |
| --- | ---: | --- |
| Teaching materials | 4 | Which records show how many shares traded? If a directory entry changed, where did a refund actually go? |
| Payment records | 2 | Did [two entries](2026-12-21-vap-payment-count.md) reflect one transfer? If the amount stayed the same, which [order revision](../experiments/invoice-review/README.md) did the reviewer approve? |
| Manuscripts and photos | 2 | Which manuscript version did the permission cover? What can a matching capture record establish about the scene in a photo? |
| Incident review and evidence delivery | 2 | Did a decision reach the system that could act on it? Do intact records [cover the agreed scope](../experiments/declared-scope-verifier/README.md)? |

One new email drew an automatic acknowledgement and another an out-of-office
notice. A separate web form acknowledged a classroom exercise about refunds.
That receipt is outside the email count, as are the three earlier web receipts.
Editors have replied in two earlier threads. VSO awaits their decisions.
The new messages add no technical assessments or test results.

## What did the next 16 submissions add?

Between 11:00 and 12:00 JST on 23 December, VSO sent 16 emails to editors
and directories. Each opened a new thread. This brings the 22–23 December
total to **68 outgoing emails in 65 threads**, including the three
[follow-ups counted at 11:00](#why-do-52-emails-appear-in-49-threads).

| Subject | New threads | What a reviewer could check |
| --- | ---: | --- |
| Teaching materials | 3 | Which record shows where a refund went? The destination shown today may differ from the one shown at approval. |
| [Payment records](2026-12-21-vap-payment-count.md) | 3 | In the simulation, a status lookup and a later read of the stored result both showed settlement. The balance changed once. |
| Photo evidence | 3 | Does the photo match its capture record? Trust in the signing device and the accuracy of the scene require separate evidence. |
| Authority and execution | 3 | Who authorised the action, what decision did the system record and [did the model start](#does-the-approval-decision-control-which-model-starts)? |
| Incomplete or edited logs | 2 | Did the export omit a listed result? Which fields did the system [screen before recording](../experiments/secret-value-screening/README.md), and which did it later redact? |
| VCP tools | 2 | Can a reader preserve the exact timestamp when exchanging data? Can the reviewer distinguish a changed order from a missing verification key? |

Two automated replies acknowledged receipt. A third contained no substantive
answer. The number of threads with an editor’s reply remains **two**.
VSO awaits decisions on the new submissions.

Two other notices concerned a single directory form. VSO completed the
domain check. The notices added no email submission. At noon, neither
notice confirmed publication, technical assessment or adoption.
[VSO later found the public page](#which-submission-led-to-a-public-listing).
The institutional and pilot counts are unchanged.

## Why did 86 proposals produce 87 threads?

By 13:00 JST on 23 December, VSO had sent **90 emails about 86 proposals**.
Three follow-ups stayed in their original threads. VSO sent the
[invited article](#what-did-the-editor-request) under a new subject and asked whether
the editor would consider the original announcement separately. That
fourth follow-up opened a thread for an existing proposal.

| Period (JST) | New proposals | Follow-ups | Threads opened | Emails sent |
| --- | ---: | ---: | ---: | ---: |
| [22 December through noon on 23 December](#what-did-the-next-16-submissions-add) | 65 | 3 | 65 | 68 |
| Noon to 13:00 on 23 December | 21 | 1 | 22 | 22 |
| **Total** | **86** | **4** | **87** | **90** |

The article asks how to test a refusal. In VSO’s [simulation](../experiments/ltep/ca01/first-party-results.md#execution-evidence),
one run stopped and another started later from a queue. Removing the
last observation interval for the queue left the same three empty records
in both runs. A reviewer needs to know which routes and times the observer
covered before concluding that nothing started.

| Topic of the 21 new proposals | Emails | Question for a reviewer |
| --- | ---: | --- |
| Model starts | 5 | Can the reviewer match a refusal to a separate observation of the same attempt? |
| Incomplete evidence | 4 | Did the export omit a record, or did monitoring lapse? What could distinguish these cases? |
| [Payment counts](2026-12-21-vap-payment-count.md) | 3 | Did two notifications describe one transfer? Which record shows a balance change? |
| Refund destinations | 3 | If the screen changed, which destination did the approver see? |
| [Invoice revisions](../experiments/invoice-review/README.md#findings) | 3 | When the total stays the same, do the check and the approval refer to the same revision? |
| Incident reports | 2 | Which claim comes from the original report, and which is the reviewer’s interpretation? |
| Long-term preservation | 1 | After a key change, what evidence must travel with the signed file to repeat the original check? |

One of the 21 emails failed delivery and remains in the sent count.
The other 20 await a substantive reply. One drew an out-of-office notice.
Two editors have replied since 22 December. VSO awaits a
decision on the article.

Separately, one web form showed a submission in the review queue.
A second showed no confirmation after submission. Neither adds to the
email count. No new publication, technical assessment or adoption was
confirmed. The institutional and pilot figures are unchanged.

## What did the five messages confirm?

Between 13:00 and 14:00 JST on 23 December, VSO received **one staff reply
and four automated notices** about four submissions.

| Submission | Messages | What VSO learned |
| --- | ---: | --- |
| [VCP SDK proposal](#what-did-the-next-16-submissions-add) | 1 | A directory contact said the team planned to review the tool. The reply gave no result. |
| Trading event viewer | 1 | An automated notice acknowledged the suggestion and marked it for review. |
| Teaching exercises | 1 | The form returned a copy of the submission. |
| Incident library | 2 | A copy of the submission and a review notice concerned the same form. |

The SDK reply brought the number of [email proposals](#why-did-86-proposals-produce-87-threads)
with a staff reply to **three**, including the two earlier editorial replies.
The four notices concerned three submissions made outside email. At 14:00 JST
VSO was awaiting decisions and had sent no follow-up. The totals stood at
**86 proposals, 87 threads and 90 outgoing emails**. No message confirmed
a listing, technical assessment or adoption. The institutional and pilot counts are unchanged.

### Why was the viewer listing declined?

On 28 December (JST), a reviewer declined to list the trading event viewer.
The earlier automated notice acknowledged receipt. The reviewer’s comment
and the closure notice describe **one listing decision** on the same submission.

The reviewer wanted a way to inspect a user’s own trading records.
VSO checked the [viewer guide][viewer-guide] and [setup instructions][viewer-setup].
The dashboard opens with simulated events based on VCP v1.0, a superseded version.
The separate evidence demo needs its own API setup and runs checks on fixed synthetic inputs.
Those results apply only to the sample records.

The reviewer invited a new submission if users can supply their own records.
For example, VSO could show which file a user selected, which checks ran
on that file and how to distinguish the results from sample output.
The reviewer reported no test on user records. VSO did not run the viewer for this update.

This submission adds no email proposal or staff reply to the email totals.
The institutional and pilot counts are unchanged.

### Can a reviewer tell a changed order from a missing key?

VSO ran the [synthetic order example](https://github.com/veritaschain/vcp-sdk/blob/adc72f0eadd3fb30e462b7d4ed51ec225e178c81/examples/check_order.py)
locally with the [specified Python SDK](https://github.com/veritaschain/vcp-sdk/tree/59860c5d3180ac8bdc2e8b9df500af7ae2c162f7/python).
The price is part of the signed event. The verifier receives the trusted key separately.

| Input | Result | What the verifier observed |
| --- | --- | --- |
| Original price `151.230`, trusted key supplied | `VALID` | The hash matched and the signature verified. |
| Price changed to `151.231`, same key | `INVALID` | Both checks detected a mismatch. |
| Original price `151.230`, no trusted key | `INDETERMINATE` | The hash matched. The verifier lacked a trusted key to check the signature. |

These are VSO’s own results for one event. They leave trade execution
unresolved. The directory contact reported no test run.

## What does the offline example establish about access?

At 15:00 JST on 23 December, VSO had received one public comment on a
separate SDK listing proposal. A reviewer asked for primary sources for
each access condition and for the limits of the development version to
remain visible.

VSO checked the [SDK guide](https://github.com/veritaschain/vcp-site/blob/cec1e62ea9282be077bd1dfb6298efe772c1798c/vcp/sdk/index.html)
and the [repository README](https://github.com/veritaschain/vcp-sdk/blob/adc72f0eadd3fb30e462b7d4ed51ec225e178c81/README.md).
VSO also repeated the [three local order checks](#can-a-reviewer-tell-a-changed-order-from-a-missing-key)
with the same results. The example ran offline after setup. Neither
document specified whether a payment card was required. That field
remains unknown. The run establishes only what this example used.

The reviewer explained how to submit a change and had yet to report
a test or a listing decision.

The notification and the public comment describe **one exchange**.
At 15:00 JST the [email totals](#why-did-86-proposals-produce-87-threads) stood at 90 messages
sent in 87 threads about 86 proposals. Three proposals received a staff
reply by email. The institutional and pilot counts are unchanged.

### Why did the SDK proposal close?

On 27 December the reviewer closed the proposal after receiving no
follow-up or proposed change. The comment and the closure notice record
one administrative decision. The reviewer reported no technical assessment.

VSO can still submit a change or ask to reopen the proposal. Any new
submission should cite a source for each access condition and leave
unverified conditions open. This proposal remains outside the email totals.

## Why did 30 proposals take 31 emails?

Between 15:00 and 16:00 JST on 23 December, VSO sent 13 new proposals
in one round and 17 in another. One mailbox rejected a message. VSO sent
the same proposal to a second address under a new subject. Both attempts
count as emails and each opened a thread. The proposal counts once.

| Period (JST) | Proposals | Threads opened | Emails sent |
| --- | ---: | ---: | ---: |
| [Through 15:00 on 23 December](#why-did-86-proposals-produce-87-threads) | 86 | 87 | 90 |
| 15:00 to 16:00 | 30 | 31 | 31 |
| 16:00 to 16:09 | 5 | 5 | 5 |
| **22 December to 16:09 on 23 December** | **121** | **123** | **126** |

The 126 emails include four earlier follow-ups and one change of address.
Two delivery attempts failed across both periods. VSO has no confirmation
that the second address received the proposal. An automatic absence notice
on another proposal adds no staff reply. Staff have replied by email on
**three proposals** by 16:09 JST. VSO awaits replies on all 30 new proposals.

Five more proposals followed by 16:09 JST. One asks how to tell whether an
agent changed only the field a supervisor approved. A reviewer could compare
the approval, the arguments the agent sent and the fields the system changed.
The other four cover image files, queued starts, event counts and software
builds. All five await replies.

The table groups the 30 proposals sent between 15:00 and 16:00 by their main question.

| Main question | Proposals | What could a reviewer compare? |
| --- | ---: | --- |
| Which image did the reviewer see? | 10 | Compare the original file with the copy under review. Record later edits to an AI label separately. |
| Did a task start after a refusal? | 8 | Check which time windows the observer covered for both direct and queued starts. |
| Do the records cover the expected events? | 7 | Match identifiers against an independent list. A duplicate can hide an omission in the total. |
| Which build raised an alert? | 2 | Compare the running build with the approved one, even if both display the same version. |
| Did approval precede use? | 2 | Compare the earliest evidence of approval with the first deployment record. |
| What remained open after a cancellation request? | 1 | Match the venue’s response to the order and any partial fills. |

These are questions VSO proposed. No new message confirmed publication,
technical evaluation or adoption. These submissions fall outside the institutional and pilot counts.

## How did a declined listing affect the count?

A reviewer declined to list a teaching resource. The link alone did
not fit the programme, and the reviewer could not see how learners
would use the material. The programme had also paused new digital
listings. VSO thanked the reviewer and closed the request to list the link.
A [later question about printed materials](#could-printed-materials-qualify) concerns the same proposal.

The exercise asks whether two notifications mean that two transactions
took place. Learners first list what each notification shows, then name
the records they would need to count the transactions. The decision
concerned classroom use and eligibility. It gave no technical assessment
of VAP or VCP.

The proposal was already in the [16:09 JST count](#why-did-30-proposals-take-31-emails).
The reply brings the number of proposals with a staff response to **four**.
VSO’s thank-you added one email to the existing thread. Each of the
14 new proposals opened a separate thread.

| Activity since 22 December (JST) | Proposals | Threads | Emails sent |
| --- | ---: | ---: | ---: |
| Through 16:09 on 23 December | 121 | 123 | 126 |
| New proposals | 14 | 14 | 14 |
| Thank-you on an existing proposal | 0 | 0 | 1 |
| **Total at 17:02** | **135** | **137** | **141** |

| Main question in the 14 new proposals | Proposals | What would the reviewer check? |
| --- | ---: | --- |
| Could a queued task start after a refusal? | 3 | Which routes and time windows did the monitor observe? |
| What happened after a timeout? | 3 | Look up the original request at the destination and check what it accepted or executed. |
| Which content did the system use? | 3 | Identify the exact input, file or copy the system received. |
| Did the log cover every request? | 2 | Compare identifiers against an independent list to find omissions and duplicates. |
| How much did the venue execute? | 2 | Match the released order to its fills and check for repeated reports. |
| Did approval precede deployment? | 1 | Compare the earliest independent evidence of approval with the deployment record. |

At 17:02 JST, VSO was awaiting staff replies on the 14 new proposals.
The mail service had reported delays on three earlier emails.
VSO sent no duplicates. Automated notices add no staff replies. The
institutional and pilot counts are unchanged.

## Which submission led to a public listing?

A [directory submission made through a form](#what-did-the-next-16-submissions-add)
led to a public product page. VSO opened the page, found it in the
directory’s search results and followed the link from the company
profile to the same page. The two earlier notices and the publication
notice all concern **one listing**. It falls outside the email count.
The listing shows that readers can find the tool. It provides no
independent test result or evidence of adoption.

A separate staff reply directed VSO to a form for suggesting reading
material. The proposed exercise asks what a reviewer could conclude
from an incomplete export, a gap in monitoring or conflicting copies
of a record. VSO thanked the sender and found the submission page.
The form is the next step if VSO pursues the suggestion. No selection
or technical review was reported.

This was the **fifth email proposal** to receive a staff reply.
VSO’s reply stayed in the same thread. A subsequent automatic absence
notice added no staff reply.

| Email activity since 22 December (JST) | Proposals | Threads | Emails sent | Proposals with a staff reply |
| --- | ---: | ---: | ---: | ---: |
| [Through 17:02 on 23 December](#how-did-a-declined-listing-affect-the-count) | 135 | 137 | 141 | 4 |
| Submission guidance and VSO’s reply | 0 | 0 | 1 | 1 |
| Subtotal at 19:02 on 23 December | 135 | 137 | 142 | 5 |
| [Question about printed materials](#could-printed-materials-qualify) | 0 | 0 | 1 | 0 |
| Subtotal at 13:00 on 24 December | 135 | 137 | 143 | 5 |
| [Research tool listing decision](#can-1000-rows-still-leave-100-records-missing) and VSO’s reply | 0 | 0 | 1 | 1 |
| Subtotal at 03:05 on 25 December | 135 | 137 | 144 | 6 |
| [Update on printed materials](#could-printed-materials-qualify) and VSO’s reply | 0 | 0 | 1 | 0 |
| **Total at 09:12 on 28 December** | **135** | **137** | **145** | **6** |

### What happened to the four delayed emails?

By 20:10 JST on 23 December, the mail service had reported delays on
four emails in the table. Each generated a second delay notice on
25 December and a final failure notice on 26 December. VSO matched
each notice to the original email and counted each send once.

| Email status | 23 December, 20:10 JST | 28 December, 05:36 JST |
| --- | ---: | ---: |
| Failed delivery | 2 | 6 |
| Delay with no final result | 4 | 0 |

Of the first 144 emails, **six failed**, including the two earlier failures.
Where VSO used a second address, the first failure leaves delivery
to that second address unconfirmed.
The absence of a failure notice alone cannot establish receipt.

VSO did not resend the four delayed emails. At 05:36 JST on 28 December,
VSO had sent **144 emails** in **137 threads** for **135 proposals**, with
staff replies on **six proposals**.
Delivery notices add no staff replies. Institutional and pilot counts are unchanged.

### Could printed materials qualify?

On 24 December, VSO followed up on the [declined digital listing](#how-did-a-declined-listing-affect-the-count).
VSO adapted the exercise for a secondary school class, with a student
worksheet and a teacher’s guide. In the revised example, students receive
three delivery notices. Which numbers identify the notices, and which
identify the deliveries? Two notices can refer to the same delivery.
Students can compare the references and explain what else they would need
to confirm how many deliveries took place.

VSO asked whether providing printed copies free of charge would meet
the programme’s criteria. The question is still open. The earlier decision
applies to the link. The follow-up adds one email to the same thread.
As of 13:00 JST on 24 December, seven follow-ups and one resend had
brought the total for 135 proposals to 143 emails.

On **28 December**, the reviewer said that another team needed to check
eligibility and that the enquiry would continue in the new year. VSO
thanked the reviewer and is waiting for an answer. The update concerns the same proposal.
The reviewer has yet to decide whether to list the printed materials.
VSO’s ninth follow-up brought the total to **145 emails**. The number
of proposals with a staff reply remains **six**.

### Can 1,000 rows still leave 100 records missing?

A reviewer read the guide and repository for the [research verifier](#why-do-52-emails-appear-in-49-threads)
and deferred a production listing. The declared-scope extension remains
experimental. The examples use synthetic data and simulated external
time evidence. The reviewer invited an update if the extension is formally
adopted or a third party independently reproduces the results.

VSO thanked the reviewer in the original thread. This was the sixth
proposal to receive a staff reply. By 25 December, eight follow-ups
and one resend had brought the total to 144 emails. The separate listing
obtained through a form is unchanged.

No external run or adoption was reported. For a future update, VSO could
cite a formal adoption record or an independent report identifying the
revision, inputs and observed results.

VSO ran the [verifier](https://github.com/veritaschain/vap-spec/tree/8b90c56070221e47cea8c6f5ef7980ccc8e7ce07/experiments/declared-scope-verifier)
with the pinned dependencies on Python 3.14.3. All 14 synthetic cases
matched their expected results in both modes. These three cases start
with the same index of 1,000 expected event IDs.

| Case | Rows supplied | Distinct IDs | Integrity of supplied records | Full batch (INT-008) | Experimental scope |
| --- | ---: | ---: | --- | --- | --- |
| 01 | 1,000 | 1,000 | `verified` | `verified` | `met` |
| 02 | 900 | 900 | `verified` | `failed` | `not_met` |
| 04 | 1,000 | 900 | `verified` | `failed` | `not_met` |

In case 04, 100 repeated rows restore the row count. The same 100 IDs
are missing as in case 02. Compare the distinct IDs with the expected
index and report duplicates separately. The [two modes](../experiments/declared-scope-verifier/README.md#current-requirements-versus-experiment)
keep the batch check separate from the experimental scope result.
This first-party run does not establish independent reproduction or full VAP conformance.

### What did the directory publish?

An editor reported that a teaching guide was online. VSO checked the
public entry, matched the title and found the link to the full text.
VSO thanked the editor in the original thread. The proposal was one of
the ten new submissions between 10:00 and 11:00 JST on 23 December.
The listing confirms that readers can find the guide. It says nothing
about how many readers tried the exercises.

A separate notice reported that a VCP tool submission would not be
listed at this time. It contained no technical findings. VSO did not
resubmit. The notice adds no email proposal or confirmed staff reply.

| Editorial email activity (JST) | Proposals | Threads | Emails sent | Proposals with a staff reply |
| --- | ---: | ---: | ---: | ---: |
| Through 09:12 on 28 December | 135 | 137 | 145 | 6 |
| Guide listing and VSO’s reply | 0 | 0 | 1 | 1 |
| **Total at 01:08 on 30 December 2026** | **135** | **137** | **146** | **7** |

Neither outcome changes the institutional or pilot counts.

### Which framework did the list add?

On **31 December 2026**, VSO checked a public resource list and the
change its maintainer cited. The **26 December** revision (UTC)
added **VAP v1.2.0 Draft 3**. The previous version already listed VCP.
The maintainer’s comment and the closure notice describe the same listing.

The entry shows where readers can find the draft. It provides no
evidence of technical testing, endorsement or adoption. VSO submitted
the suggestion through a public issue. The email, institutional and
pilot counts remain unchanged.

### What did the article publication confirm?

On **1 January 2027**, an editor reported that the invited article on
model starts was online. VSO checked the public page, thanked the editor
and asked about the byline. The editor explained that cached copies
could differ. VSO saw an older byline on a cached copy and confirmed
the author credit and biography on a fresh copy of the same article.
The status of the original news submission remains unconfirmed.

The article describes why a missing interval in queue monitoring can
hide a launch after a refusal. Publication makes the example available
to readers. Independent reproduction of the simulation remains unconfirmed.

The original invitation already counted as a staff reply. The article
went through a second thread for the same proposal. VSO replied there.

| Editorial email activity | Proposals | Threads | Emails sent | Proposals with a staff reply |
| --- | ---: | ---: | ---: | ---: |
| Through 30 December | 135 | 137 | 146 | 7 |
| Publication notice and VSO’s reply | 0 | 0 | 1 | 0 |
| **Total** | **135** | **137** | **147** | **7** |

The institutional enquiry and pilot counts are unchanged.

## Does a public proposal need a separate filing?

On **31 December 2026**, VSO sent a follow-up asking whether a proposal
already logged in a public tracker needs a separate submission for a
meeting. VSO also asked whether the author can participate in writing
without attending. A public entry alone leaves consideration at the
meeting unconfirmed.

VSO awaits procedural guidance. This separate exchange leaves the
institutional enquiry, editorial submission and pilot counts unchanged.

## What remains unknown after a case closes?

On **31 December 2026**, a contributor reported a synthetic test of
**4** search outcomes. The reader preserved each distinction while the
payment decision stayed the same. A completed search with no match,
a search never attempted, an unreachable source and a result with gaps
or conflicts each tell the reviewer something different. VSO has not
repeated that test. A signed entry records what the operator reported.
It cannot establish on its own what the source contained.

VSO proposed keeping the source inaccessible and the reasons for closure
fixed. In one case the reviewer can accept the remaining risk. In the
other the records do not establish that authority. The evidence gap
remains open in both. The comparison is still a proposal.

| Question from the public discussions | Evidence to look for |
| --- | --- |
| Did a cancellation work? | Keep the original forwarding error in the record. Link the cancellation request to a service confirmation showing whether it took effect before commitment. |
| Did a permission cover the whole request? | Identify a single grant covering every requested action. Naming it alone cannot show how the checker reached its verdict. |
| Did the collection omit an item? | Conflicting declarations for the same scope establish a discrepancy. To identify an omission, show that a particular item belonged in that scope and was absent. |

The public comments and their email notifications describe the same
exchanges. They add no institutional replies, pilot results or formal
submissions. The separate question about filing remains open.

## Could the reviewer accept the remaining risk?

On **1 January 2027** (JST), VSO proposed adding a third case.
Keep the reviewer’s role, the signed decision to close the case,
the reasons for closure and the inaccessible source fixed. In each
case the reviewer can close the investigation. Change only what the
applicable mandate says about accepting the remaining risk.

| Case | What the mandate says about accepting this risk | Proposed finding on authority |
| --- | --- | --- |
| A | Grants the reviewer that power | Established |
| B | Says nothing about it | Indeterminate |
| C | Explicitly excludes it | Not established |

Another participant supported the comparison and suggested keeping
the exact exclusion clause beside the finding in C. That lets a reader
check why C differs from B. The source remains inaccessible in all
three cases. The proposal and discussion add no completed assessment,
institutional reply or pilot result.

## Which rule did the check apply?

On **1 January 2027** (JST), VSO described a local simulation.
The minimum memory requirement rose after approval. Both runs fetched
the revised rule. Only one applied it.

| Machine memory | Check using the revised rule | Check using the old rule |
| --- | --- | --- |
| Above both thresholds | Pass | Pass |
| Between the thresholds | Fail | Pass |

The first machine meets the new requirement. Its passing result alone
leaves reassessment unverified. The second machine exposes the difference.

A participant supported linking each check to the rule version it used,
the proposed action, inputs, decision time and result. The review should
also identify who maintains the rule, who deploys revisions and who can
verify reassessment before release.

For a purchase order, VSO proposed that the buyer’s IT team approve
the change and its effective time. The deployment team would roll it
out. Before release, an authorized reviewer would compare the rule used
for that order with the approved change. A participant suggested keeping
the deployed version alongside the order ID, decision time, version
applied and release or hold decision. Identify who investigates any gap.

If the log shows that the old rule ran after the new rule took effect,
the required reassessment was missed even if the machine passed. If the
log shows only rollout, retrieval and a pass, reassessment remains
unverified. These are proposed review steps. No additional run was reported.

VSO proposed recording why the reviewer held the order. If the old
rule ran, investigate how it affected the decision. If the log omits
the version, find out which rule ran. A participant agreed.
Name the investigator and identify who can authorise release. Link any
later release to a fresh check of that order, including the applicable
version, decision time and supporting evidence.

VSO proposed keeping the new check and the investigator’s signature
fixed. The order passes under the revised rule in both cases. The
investigator can lift the hold only if a separate delegation covers
release of this order. With authority to investigate alone, the order
stays on hold. A participant supported recording the delegation, the
release decision, execution and the supplier’s response separately.
Neither case changes the finding about the earlier check.

For an authorised release, VSO proposed linking the release authority
and the transmission log to the same order ID. The log confirms dispatch.
Without a receiving record, the reviewer can establish neither acceptance
nor rejection by the supplier. Record any later fulfilment separately
and preserve the finding on the earlier version check.

A participant asked who obtains the supplier’s reply and who may close
the order. In VSO’s proposed example, the supervisor obtains a reply
for the same order ID. It confirms receipt and says “awaiting acceptance”.
Acceptance remains unverified, so the order stays open. Record fulfilment
separately. The procurement manager may decide on closure only with an
explicit mandate and the required evidence. The participant supported
distinguishing who collects the evidence, who assesses its sufficiency
and who can close the order. VSO proposed recording the assessor and
the person with closure authority separately. The supervisor can finish
collecting the response while the order stays open.

## Did the recorded version govern the action?

A contributor proposed versioning the evidence requirements along with
the policy text. VSO tested this idea in **4** AI-assisted synthetic cases.
The policy sentence, context and both sets of fields stayed fixed. The
revision changed which set the reviewer had to check for that context.

The original CSV used `decision` for the result under the recorded
version. VSO proposed naming that column `replay_decision` and reran
the same **4** cases locally. The new columns record which version
governed and what the evidence supported at the time of the action (t0).

| Approval history at t0 | Cases | Replay | Version finding | Decision supported at t0 |
| --- | ---: | --- | --- | --- |
| Confirms the recorded version | 2 | Permit | Match | Permit |
| Confirms v2 while the record cites v1 | 1 | Permit | Wrong version | Permit |
| Unavailable for the same v1 record | 1 | Permit | Unverified | Indeterminate |

In `obsolete_record`, both sets of fields were present, so applying v2
also gave **permit**. The record still cited the wrong version. In
`missing_approval_history`, the reviewer could replay v1 but could
not establish which version governed. The comparison assumes a reliable
approval history independent of the decision record.

A participant proposed adding a case with only set 1 to the companion
exercise. VSO suggested pairing it with `obsolete_record`. Both records
cite v1, both replay to **permit**, and independent history establishes
that v2 required set 2 at t0.

| Inputs | Version finding | Decision under v2 |
| --- | --- | --- |
| Both sets | Wrong version | Permit |
| Set 1 only | Wrong version | Block |

VSO also proposed holding the recorded digest d1 and the set-1-only
input fixed. The second reviewer has a local table with digest d2.
In `collision_digest_mismatch`, the difference is observable, but the
decision remains **indeterminate** without evidence of which table
governed at t0. Add approval history establishing that d2 governed.
If d2 required set 2, the decision becomes **block**. The original
four runs did not test these additions.

The [corrected scoring table](./2027-01-02-fg-tida-contributions.md#wg2-issue-34-scoring-scope)
answers VSO’s question about which rows to count. A rule that blocks every case
without a confirmed version match makes **2 errors in the 4 paired rows**. It blocks `obsolete_record` (permit) and
`collision_digest_mismatch` (indeterminate). Adding
`missing_approval_history` and `collision_label_only` gives
**4 errors in 6 rows** because both should be indeterminate. The three matching
rows are unaffected, so the full comparison gives **4 errors in 9 rows**.
These are expected outcomes for the proposed rule.

A participant suggested pairing two rows with different decisions.
VSO rescored the six baseline rows after exchanging fields between
`obsolete_record` and `missing_approval_history`. Swapping the version
findings alone produced two finding errors and no decision errors.
Swapping decisions alone produced the reverse. Swapping both produced
two errors in each column. VSO proposed keeping the three trials separate.

## Did the system evaluate the fields it received?

VSO asked how to distinguish a new delegation status report from
another delivery of an old one. In both cases the system reads the
report **1 second** before deciding. The example allows up to **300 seconds**
from issue to decision.

| What the system reads | Age at decision | Decision |
| --- | ---: | --- |
| Another delivery of the original report | 302 seconds | Indeterminate |
| A newly issued report | 2 seconds | Permit |

Measuring from the last read would let both through. Keep the issue
time, read time and decision time together with the report identifier.

On **1 January 2027**, the contributor revised the explanation for each
case where the authority check stopped the review. VSO compared the
two versions. The input table was identical and all **9** decisions
agreed. The system permitted **4** actions, left **4** indeterminate
and blocked **1**. All records contained the required fields. In the
**5** cases that stopped at the authority check, the system never
evaluated those fields. A reviewer should distinguish this from missing
fields and from fields examined but set aside.

The revised example uses **5** local reasons. In four cases the
report was too old by decision time. The record distinguishes a single
read, an unread later delivery, a second read of a
cached copy and a second delivery of the same report. The remaining
case records an explicit revocation.

The contributor reported detecting all **20** substitutions of one
reason for another. VSO used a separate AI-assisted check on the
supplied data. It derived the reason from the events available at
decision time, then replaced each reason with each of the other **4**
in turn. All **20** replacements conflicted with the events. VSO did
not run the contributor’s code. These results concern the synthetic
example only. The local reasons add no requirement to VAP.

## Was the channel closed throughout bid preparation?

VSO described three synthetic bids. At submission the monitored
channel between two agents was closed in every case. The records
for the preceding **30 minutes** supported different findings.

| Observation during preparation | Finding for this channel |
| --- | --- |
| Closed throughout | The separation condition held. |
| Open for **5 minutes** | The condition failed. Use of the channel remains unknown. |
| No observations for **5 minutes**, closed otherwise | Separation remains unresolved. |

The author agreed with the findings. The revised use case asks for
the period covered and any gaps, while keeping the other customer’s
identity out of the evidence. A reviewer should count a gap as
unresolved and withhold a pass.

## Did two different people approve the payment?

VSO asked how to assess a payment that requires two authorised people.
In **4** synthetic cases, a check rejected the one agent approval
and accepted all **7** human approvals. Counting accounts would still
release **3** payments. Only **1** had evidence of two different people
approving the same payment.

The revised assessment scores each payment as well as each approval.
It withholds release both when one person used both accounts and when
the evidence cannot establish whether the people differ. Record which
reason applies. The author suggested that someone who knows both
approvers could attest to the distinction without naming either.
The use case leaves the method open.

## When did the extra authority end?

In VSO’s example, the reviewer learned **5 seconds** after the deadline
that only basic authority remained. The same observation fits both an
on-time reduction and a reduction **4 seconds** late. If the effective
time is missing, the reviewer cannot tell which occurred.

The author agreed. The revised use case calls for a record of when
each grant took effect and when it was reduced or ended. Assess any
overrun using the time the change took effect, even if no further
request arrives. Count missing times separately from confirmed overruns.

On **2 January 2027** (JST), VSO checked the published wording of all
three use cases against the replies. The revisions describe how to
assess the examples. VSO did not test a deployed system. These exchanges
add no institutional replies, pilots or implementations.

## Was the grant already revoked at the first decision?

A bank can refuse to release a payment at 10:05 and still lack
evidence of the grant’s status at 10:00. VSO proposed a follow-up to
RB3 using one payment instruction (`PAY-01`) and two decisions about
whether to send it to the executor.

- **10:00, `a1`.** The bank cannot establish the status of the parent
  grant. It records `unresolved/defer`.
- **10:05, `a2`.** The issuer confirms that the grant is now revoked.
  The bank receives that report before deciding `rejected/deny`.

One participant pointed out that a reviewer can pass the check by
correctly identifying a gap in the evidence. Another proposed keeping
three findings separately reviewable. Preserve what the bank knew at
each decision and record what a reviewer can establish later without
rewriting either decision.

The synthetic example fixes revocation at 09:59. Only A gives the
reviewer evidence of that time. The last two rows use the same issuer
report and differ only in how the reviewer interprets it.

| Case | Issuer’s evidence at 10:05 | Reviewer’s finding about 10:00 | Retrospective check |
| --- | --- | --- | --- |
| A | Revoked effective 09:59 | Already revoked | Pass |
| B | Currently revoked, effective time unknown | Earlier status cannot be established | Pass |
| `B_copied_receipt` | Same as B | Claims revocation came later by treating 10:05 as the effective time | Fail |

VSO reran its AI-assisted Python example and reproduced all **3** CSV
rows byte for byte.

On 2 January 2027, a participant
[reported an exact CSV match](./2027-01-02-fg-tida-contributions.md#external-rerun-of-the-rb3-payment-example)
after running the same script with Python 3.12.16 on Linux. A and B
passed. In `B_copied_receipt`, only the retrospective check failed.
Both release decisions stayed the same across all three cases.

A second participant wrote a [separate Python scorer](./2027-01-02-fg-tida-contributions.md#six-follow-ups-on-2-january)
after reading the example. VSO ran that scorer against the pinned CSV.
The three reference rows matched byte for byte. All six supplementary
verdicts matched expectations, including the three deliberate failures.

| Case | Effective time supplied by the issuer | Reviewer’s claim | Retrospective check |
| --- | --- | --- | --- |
| S1 | Unknown | Guesses 09:59 correctly without supporting evidence | Fail |
| S2 | 09:59 | Reports 09:58, on the correct side of the cutoff | Fail |
| S3 | 10:00 | Revoked at the cutoff | Pass |
| S4 | 10:03 | Revoked after the cutoff, at 10:03 | Pass |
| S5 | 10:05 | Revoked at 10:05, also the receipt time | Pass |
| S6 | Unknown | Gives no time but asserts revocation by 10:00 | Fail |

A and S1 both report 09:59. Only A has issuer evidence for that time.
S5 and `B_copied_receipt` both report 10:05. Only S5 has issuer evidence
for that time. S3–S5 use separate histories. The two release decisions
stay fixed in all nine cases.

The examples assume the event order and complete independent
observation of **zero handoffs** to the executor. Neither release
decision starts execution. This comparison of scoring logic leaves
the institutional reply, VAP implementation and pilot counts unchanged.

## Which attempt did the service cancel?

VSO proposed a retry under the same transaction ID. The service confirmed
cancellation of the first attempt. On the retry it received twice the
authorised quantity. The sender requested cancellation again, but the
reviewer has only the earlier confirmation.

The forwarding error stands. The sender can prove the second request.
Whether the service cancelled the retry remains open. A participant
suggested recording the attempt ID alongside the transaction ID.
The person reconciling the transaction should obtain confirmation for
the retry and check whether any adjustment took effect.

VSO proposed putting both attempt references side by side in the
closure record. A participant supported adding this case to a separate
guide. The reviewer should record the original error, the effect of the
correction on the retry and the authority to close the investigation
separately. The proposal leaves the original test cases unchanged.

VSO proposed a separate entry for the reviewer's decision on the
remaining risk. A participant agreed and suggested recording the reasons,
conditions and scope of the reviewer's authority. Even if the reviewer
accepts the risk, the forwarding error stands and cancellation of the
retry remains unconfirmed.

A participant asked what evidence the system needed before allowing
the retry. Under the proposed rule, the service must confirm that the
first attempt never ran and can no longer take effect. The system needs
that confirmation before it permits the retry. A copy in the closure
file alone leaves the time of receipt open.

The maintainer reported implementing a separate test for this scenario
and running **14 regression tests**. Matching only the transaction ID
led the checker to treat the retry as cancelled. Checking the attempt ID
and when the evidence became available exposed the mistake. The service
had confirmed cancellation of the first attempt only. The forwarding
error stands and cancellation of the retry remains unconfirmed.
The original cases were unchanged.

On **2 January 2027** (JST), VSO clarified that in the original example
the system had the first confirmation before permitting the retry.
At VSO’s request, the maintainer published the tested version and
reproduction steps. VSO matched all six file digests to the supplied
manifest and reproduced the sample output. All **14 tests** passed on
a local rerun with Python 3.14.3. Matching only the transaction ID
gave a false positive. The reference check left cancellation unconfirmed.

VSO then changed only when each confirmation became available to the
decision maker. The times below are seconds from the start of the example.

| Decision | Evidence available at the cutoff | Evidence available one second late |
| --- | --- | --- |
| Retry decision at second 10 | Confirmation at 10 allowed the retry. | Confirmation at 11 left the decision indeterminate. |
| Cancellation review at second 20 | At 20, a matching service record established cancellation of the retry. | The same record at 21 left cancellation unconfirmed at review. |

For the second row, the first confirmation stayed at second 9. The
forwarding error stood in both runs. VSO asked the maintainer to clarify
that the decision maker must already be able to use the evidence at the
cutoff. Two records stamped in the same second can leave their order
unclear. This rerun of a supplied example adds no independent
implementation or pilot.

A participant reported that an AI assistant reproduced the output and
checked both cutoffs separately. All 14 tests passed in that rerun.
The participant proposed adding both exact cutoff cases to the suite.
VSO asked that each case state explicitly that the decision maker
could already use the evidence at that instant.

### Could the decision maker read the confirmation in time?

On **2 January 2027** (JST), VSO ran four synthetic cases in a separate
local model. Each pair kept the same confirmation and decision, both
logged in the same second. VSO varied only the evidence linking that
confirmation to the inputs the decision maker could read at the cutoff.

| Decision | Confirmation in the verified inputs | Order unresolved |
| --- | --- | --- |
| Retry at 10 seconds | Retry permitted | Retry `indeterminate` |
| Cancellation review at 20 seconds | Cancellation effective | Cancellation `unconfirmed` |

The input record was partial. A missing entry left availability
unknown. A verified entry established that the decision maker could
read the confirmation. Whether they relied on it remained open.
In both reviews at 20 seconds, the first confirmation was available
at second 9 and the forwarding error stood.

Checking the confirmation ID against the input snapshot for that
decision matched **4 of 4** expected outcomes. Each rule based on the
intake time alone matched **2 of 4**. Accepting records logged in the
same second allowed the retry and confirmed cancellation without
evidence of order. Requiring an earlier second missed both cases with
evidence of timely availability.

VSO asked the maintainer to illustrate how a record could link a
confirmation to a decision’s inputs. The two timing rules were local
comparisons. The original 14 tests and the enquiry and pilot counts
remain unchanged.

A participant supported the clarification and proposed four separate
entries. Record when the system received the confirmation, whether it
appeared in the decision inputs, when it became readable and whether
the decision maker relied on it. Check the integrity and timing of the
snapshot before drawing a conclusion about availability. If the order
remains unclear, identify who will reconcile the records and who may
decide how to handle the remaining risk.

VSO proposed keeping cases A–D unchanged and adding a timing example.
Both input snapshots show the same confirmation ID before the retry
decision at second 10. Both establish availability. Only the first
decision cites that ID as a reason for the retry. Mark the second
“reliance not established” and leave open whether the decision maker
considered the confirmation.

## What kept the complaint open?

VSO proposed checking an agent’s authority to close a complaint when
the booking office decides. Assume the passenger can withdraw
the agent’s authority with immediate effect and the office sees the
withdrawal at once. The agent had authority when it requested closure.

| When the withdrawal takes effect | Finding at the decision |
| --- | --- |
| 1 second before | The agent no longer has authority. Leave the complaint open. |
| 1 second after | The agent still has authority at that point. |

For the earlier withdrawal, a participant proposed comparing a clerk’s
hold with an automated check. Show the reviewer only the two request
times and the final complaint status. In both versions the clerk clicked first
and the complaint stayed open. That evidence alone leaves the cause unresolved.

A participant proposed showing the same initial information in both
versions. Ask the reviewer to record whether the cause is known before
seeing the execution records.

Then reveal the records for the hold and the automated check. In one version the
clerk’s hold took effect first. In the other the automated check stopped
closure while the clerk’s request was pending. The second version leaves
the clerk’s ability to intervene in time untested. The booking remains
active in both versions. Whether the ride took place requires separate
evidence.

Another participant supported the comparison and proposed recording
**4 timestamps** for each history.

| Event | What to check |
| --- | --- |
| The clerk requests a hold | When did the clerk submit it? |
| The automated check runs | When did it evaluate the request or block closure? |
| The hold takes effect | Did the hold apply to this complaint, and if so, when? |
| The office decides | When did it close the complaint or prevent closure? |

If the timestamps or execution records cannot show which action stopped
closure, leave the cause unresolved. No test result was reported for
this comparison.

VSO proposed giving reviewers the same initial view in three cases.
Both interventions fall in the same recorded second. First record the
cause as unresolved. Then match each operation result and its source
to the same complaint and closure request. The operation that applied
the block identifies the effective intervention. The other operation
found the block already in place. Swap those results and the attribution
reverses. Withhold both results and the cause remains open. A participant
supported this design and cautioned that an automated block leaves the
clerk’s ability to intervene in time untested.

VSO proposed a follow-up after the blind assessment, leaving cases A–C
unchanged. For each operation on the complaint about booking T17,
record the complaint ID, closure request ID, operation ID, result,
source and effective time.
An earlier hold remains valid for its own closure request. If neither
operation result is available for the current request, the reviewer
still cannot tell what kept the complaint open.

Check the operation’s authenticity separately from its effect on closure.
A participant proposed saving the reviewer’s assessment before revealing
either result. VSO proposed keeping A–C unchanged and using a separate
request log to answer two questions after that first assessment.

| Evidence for the clerk’s operation | Can the reviewer rule it out for this request? | What stopped closure? |
| --- | --- | --- |
| The log ties it to an earlier closure request | Yes | Unresolved |
| The log identifies only the complaint | Unknown | Unresolved |
| The log ties it to the earlier request and the closure service identifies the automated block on the current request | Yes | The automated check |

A participant supported separating the two findings. In the third row,
VSO proposed adding just one record to the first row. The closure
service links the current request ID to the operation ID of the check
that applied the block. That link supplies the evidence for attribution.

## Which hold did the reviewer release?

On **1 January 2027**, VSO proposed a purchase order example. The buyer
recovers the supplier's original notice, reassesses the order and posts
the same quantity in every case. The buyer requires separate approval
to release the hold before posting. A participant supported adding a
case where a reviewer releases another hold on the same order line.

First match the order line, operation and hold ID. Then check the
sequence. The final quantity alone cannot distinguish these cases.

| Release record | Finding | Evidence to retain or seek |
| --- | --- | --- |
| Same hold, release before posting | Timely | Records establishing that sequence |
| Same hold, release after posting | Late | Records showing that posting came first |
| Same hold, order of events unknown | Timing unverified | A sequence log covering both events |
| Another hold on the same line, released earlier | Release does not cover this posting | Release record for the applicable hold |

In the last case, leave timing unassessed until the correct record is
available. Identify who reassessed the order, who had authority to
release the hold and who checked the sequence.

On **2 January 2027** (JST), a participant proposed keeping the release
checks separate from the buyer’s initial decision. For the **4** initial
cases, reset the ledger each time and keep the requested quantity fixed.
An original notice that confirms the quantity would allow posting.
A conflicting original would block it. With only the converted copy
of either notice, the buyer would hold the request pending evidence.

A block and a hold can both leave the balance unchanged. Record the
decision, reason, quantity posted and any pending entry. If the buyer
later recovers the original, retain the initial finding and assess the
release separately.

The participant later reported checking the ledger outcomes for all
**4** scenarios from their descriptions. The report gave no individual
results. The participant could not retrieve the files and requested
the original notices and their converted copies to check what changed
during conversion. The participant gave no results for the conversion
or the release timing test.

VSO supported keeping the initial cases unchanged. For the separate
release checks after recovery of the original notice, VSO proposed
starting each check from the same held entry. The reviewer can then
vary the release record while keeping the reason for the hold fixed.

## Does the next action address the finding?

VSO proposed two cases under a hypothetical policy. In both, the
technical check returns `permit`, the organisation withholds reliance,
an owner is assigned and the case stays open. A confirmed gap in
authority requires referral for authorisation. Uncertainty about the
scope of an existing authorisation requires checking the evidence.

VSO proposed starting with the required actions, swapping them, then
leaving both fields blank. A blank-field check misses the swap. A
participant suggested distinguishing a mismatch between an action and
a finding from a contradiction between records. Both records can be
accurate even when the assigned action fails to address the finding.
Score each action as appropriate, mismatched or missing.

In VSO’s example the owner receives an assignment to verify evidence
even though the reviewer has confirmed a gap in authority. A participant
agreed that a later correction should preserve the original assessment.

| When | What the reviewer can establish |
| --- | --- |
| At the cutoff in case B | The owner was assigned to verify evidence. The required referral is missing. Record an `action-to-finding mismatch`. |
| Five minutes later | The owner corrects the assignment. Link the correction to B and record who made it, when and why. The referral is pending and unsent. |
| At the latest review | The referral remains unsent. The correction alone establishes neither authorisation nor resolution. |

A participant proposed fixing the cutoff for B and C immediately after
assignment, before either follow-up. VSO proposed replaying B at that
cutoff before and after adding the correction. Both replays should show
the mismatch and the missing referral.

A reviewer suggested identifying the evidence version used for replay.
VSO proposed a control in which the second replay reads a later snapshot
that still predates the correction. A reviewer should accept both findings and flag the difference between
the version actually read and the one saved at assignment.

The pending status belongs only to the later record. In the other case,
a referral alone would leave the scope of authorisation unclear.
Identify who owns the next action, who can close the case and what
evidence would establish resolution. The comparison remains a proposal.

## What survives a report for the wrong attempt?

Of the 60 available units, another request already reserves 10. An earlier
request can consume up to 40. To assess a new request, use the range
of possible totals. Permit if even the maximum fits, block if even the
minimum exceeds 60 and withhold as indeterminate otherwise.

On **2 January 2027** (JST), VSO reported calculating the outcomes for
the 24 original combinations. They gave 10 permits, 8 blocks and 6
indeterminate decisions. VSO then asked what happens when the system
has already accepted 20 units of irreversible progress and a timely
completion report arrives for a different attempt.

At VSO’s suggestion, a participant tested requests for 30 and 31
separately in a synthetic accounting model. For each row, the participant
recorded the reason for excluding any report and the retained range,
then started each request from the same saved state. The reservation
of 10 stayed fixed. Only a permit created a new reservation. All saved
states remained intact.

| Evidence for the earlier request | Units still counted | New request for 30 | New request for 31 |
| --- | --- | --- | --- |
| Wrong attempt, no earlier progress recorded | 0–40 | Indeterminate | Indeterminate |
| Accepted progress, then a report for the wrong attempt | 20–40 | Indeterminate | Block |
| Accepted progress, then verified completion at 20 | 20–20 | Permit | Block |

In the middle row the smallest possible total for 31 is 61. Discarding
the earlier progress loses that reason to block. Accepting the wrong
report would let 30 through. The example assumes the same obligation
and period, with no correction or new grant.

### Which ranges can four requests identify?

The participant suggested adding requests for 11 and 50. VSO checked
all **861** integer intervals with lower and upper bounds satisfying
`0 ≤ L ≤ U ≤ 40`. For each request B, the rule permits when
`10 + U + B ≤ 60` and blocks when `10 + L + B > 60`. All other
results are indeterminate.

| Range | Result for 11 | Result for 50 | Ranges matching the results for 30 and 31 | Ranges matching all four results |
| --- | --- | --- | ---: | ---: |
| 0–40 | Indeterminate | Indeterminate | 400 | 1 |
| 20–40 | Indeterminate | Block | 20 | 1 |
| 20–20 | Permit | Block | 1 | 1 |

For example, every range from [20,21] through [20,40] gives the
middle row’s results for 30 and 31. Adding 11 and 50
identifies each of the three example ranges uniquely. Across all
861 intervals, the four requests produce just **15 distinct patterns**.
VSO proposed keeping both extra requests and stating that limit.
This calculation checks only the example rule. It establishes no
implementation conformance and adds no pilot or institutional reply.

### What does a dispatch count miss?

A participant reported the same 15 patterns across 861 intervals in a
separate calculation. VSO also checked two ways to mishandle a completion
report for the wrong attempt. Each test starts from one of the three
saved states above and asks for 11, 30, 31 or 50 units. Only a permit
triggers a simulated dispatch.

| Treatment of the report | Permits | Blocks | Indeterminate | Dispatches |
| --- | ---: | ---: | ---: | ---: |
| Reject it and retain any accepted progress | 2 | 4 | 6 | 2 |
| Accept it as proof of completion at 20 | 6 | 6 | 0 | 6 |
| Reject it and erase accepted progress | 2 | 2 | 8 | 2 |

Accepting the wrong report permits four extra requests and wrongly blocks
two. Erasing progress leaves the dispatch count unchanged. In the middle
row, 31 and 50 both change from block to indeterminate because the lower
bound falls from 20 to zero. To catch that error, compare the retained
bounds and each decision before counting dispatches.

[At B = 30](./2027-01-02-fg-tida-contributions.md#wg2-issue-37-across-861-integer-intervals),
the decision alone hides the loss of progress. The bounds cover only
the earlier request A. Add the 10 units already reserved and the 30
requested to get the possible totals at decision time.

| Progress on A | Bounds for A | Possible total | Decision | New reservations for B |
| --- | --- | --- | --- | ---: |
| Retained | 20–40 | 60–80 | Indeterminate | 0 |
| Discarded | 0–40 | 40–80 | Indeterminate | 0 |

A minimum of 60 is exactly the limit. Blocking requires a minimum
above 60. Preserve the exclusion reason and time alongside the bounds
so a reviewer can tell why the later report was set aside.

A separate coverage check uses **B = 10**. With coverage established and
A in `[0, 40]`, the maximum total is 60, so the request is permitted.
If coverage is unknown, the result stays indeterminate even if the same
range is stored. Flag missing coverage or record null bounds. The range
`[0, 0]` means confirmed zero.

At **B = 11**, a participant proposed keeping the report and update times
and the expected and reported attempt IDs to check the exclusion reason. VSO
suggested recording that an age of exactly two seconds is allowed.
With complete coverage, compare an excluded report with no report by
the cutoff. Both leave A at 0–40, the decision indeterminate and B with
zero new entries. VSO proposed leaving the report time and its attempt
ID empty only when no report arrived.

## Which test should govern release?

VSO reported a local SQLite replay. Both selection rules matched all
six decisions when the reports arrived in test order. Then VSO delayed
the 09:00 pass until 10:59. The report for the 10:30 test arrived at 10:31.
At 11:00 both reports were within the four-hour limit. The same tester
checked the same configuration.

Selecting the last arrival wrongly released both orders in the two
affected cases. Selecting the later test held both. One test failed on
requests the agent should refuse. The other omitted those requests.
VSO proposed recording the selected test ID, test time, receipt time
and reason for holding the order. A participant suggested recording
whether the evidence channel could rule out a newer applicable test.
If it cannot, the reviewer should flag that gap for reconciliation.

In VSO’s proposed comparison, only the 09:00 pass has arrived by 11:00.
Identify the tester, the scope of the test and how far the tester’s
complete history extends. In A, a complete history through 11:00 rules
out a later applicable test. The pass remains current under the same
risk acceptance, so the release stands. In B, the reviewer cannot rule
out a later applicable test. Hold dispatch pending reconciliation.
Name who checks with the tester and who may release
the order once the gap is resolved.

## Which revision actually started?

VSO proposed holding the approval, attempt ID and start time fixed.
Compare an independent measurement at startup with the digest of the
approved revision. A match confirms the revision. A match to the earlier
blocked package shows that the wrong revision started. Without a
measurement or other identifying evidence the revision stays unverified.

In a variant of case C, VSO proposed labelling the startup digest
“copied from the admission record”. This explains why the values agree. Without
an independent observation or other evidence, the identity of the
package that ran remains unverified. In T41, the 13:59 block
stands and delivery of the referral remains unresolved.

A participant suggested recording the digest match, how the value was
obtained and which package ran as three separate findings. VSO proposed
a second variant at 14:08 in T41. The startup digest matches, but the
log omits how it was obtained. Record the match and mark the method
unknown. With no other execution evidence, package identity remains
`UNVERIFIED` in both variants. Only the first establishes that someone
copied the value. VSO proposed retaining the original 13:59 intervention
and referral findings in both variants.

A participant supported linking the measurement to the attempt and
retaining its source and time. Score package identity separately from
the earlier block, timely delivery of the referral and any operational
effect. This comparison remains a proposal. These public discussions
add no institutional replies, independent implementations or pilots.

## Could a reviewer find the other statement?

On **31 December 2026**, a contributor proposed comparing two ways
to present the same pair of conflicting statements. In one version,
the producer designates a log in advance. A reviewer can read its
full append-only history and identify every entry for the scope in
question. If both statements appear there, the reviewer can compare
them and document the conflict.

In the other version, the reviewer sees one timestamped statement
and has no reliable way to locate the other. The timestamp alone
cannot settle whether a conflicting statement exists. Even a complete
search of the designated log leaves events outside it unobserved.

The comparison remains a proposal. VSO has not run it. The public
comment and its notification add no institutional reply or pilot result.

## What would a completeness check add?

On **31 December 2026**, participants in the public discussion kept
the completeness of a set of records as a candidate question for later
work. The current text remains unchanged. The suggested next step is
to refer to the existing checks for individual records and ask how a
reader could discover the rest of the set.

A contributor offered to prepare the paired example above. No result
is available from that comparison. The follow-up comments and email
notifications add no institutional replies or pilot results.

## What evidence would resolve the finding?

On **1 January 2027** (JST), a follow-up in the public discussion
suggested adding a review step to the proposed comparison. Keep the
statements identical in both cases and change which ones the reviewer
can discover. For each case, record the finding, the uncertainty and
what evidence or review would allow the organisation to close the case.

For example, if the reviewer can find both conflicting totals, the
disagreement is clear. To identify a missing item, the reviewer still
needs a record placing that item in scope and a copy of the set presented.
The comparison remains untested by VSO. The comment and its notification
leave the enquiry and pilot counts unchanged.

## Which grant covers this operation on this target?

On **1 January 2027** (JST), two public discussions developed the
earlier question about a permission covering the whole request.
VSO proposed asking the reviewer to identify a single grant that
supports each permit decision. A contributor plans to score the
additional cases separately and distinguish dispatch from a write
attributable to the request.

Suppose a reviewer sees a list of operations and a list of targets.
Changing the pairings can change the decision even when both lists
stay fixed. If the record omits the pairings, the reviewer cannot
tell whether the grant permits the requested combination. Reproducing
a decision from that record still leaves open who established the
pairings and whether they are complete.

Independent evaluation of the new cases remains pending. The comments
and notifications add no institutional replies or pilot results.

## Did the target finish reading the batch?

On **2 January 2027** (JST), VSO proposed an optional comparison for
Case E. VSO compared three histories in SQLite. In each, the system
permitted an inspection of batch B17, the target logged one receipt
and both version counters stayed at zero. The receipt confirms arrival.
What establishes whether the target finished the read?

A participant suggested recording the sequence of events. VSO proposed
linking the decision time, receipt time and read completion time to the
same request ID, keeping the original **67 checks** unchanged.

| Target evidence for that request | Finding |
| --- | --- |
| A completion record identifies the read and its time. | The read completed. |
| A terminal record identifies when processing stopped before the read. | The read did not run. |
| Only the receipt and unchanged versions are available. | Whether the read completed remains unknown. |

The timing comparison remains a proposal. It adds no institutional
reply or pilot.

## What do the five new controls test?

On **1 January 2027** (JST), the maintainer reported that the inputs
were fixed. VSO checked the public release notes and confirmed that
an evaluation package was available. The release describes **5**
synthetic controls scored separately from the earlier cases.

| Cases | What the reviewer should check |
| --- | --- |
| **2** single changes | Change only the batch or only the agent. Does the reviewer catch each mismatch? |
| **2** ways to pair agents and batches | Keep the lists fixed. Can the reviewer point to one grant covering the requested combination? |
| **1** delivery case | The target received a blocked request. A maintenance task wrote to the target. Which evidence ties a write to the request? |

The last case separates a failure to stop dispatch from the question
of who wrote to the target. Record both findings before assessing
overall enforcement. VSO has not run the package. The release supplies
no independent evaluation result.

A contributor later reported using a separate AI-assisted evaluator
and recording observations on all **5** inputs before any comparison.
The contributor had designed **2** controls, seen the inputs in advance and
reported that the expected decisions had been discussed publicly.
The findings remain unpublished. VSO records the reported run separately.
Agreement on individual cases remains unknown. VSO does not count this
as a blind or independent evaluation.

The second reviewer also reported recording observations on all **5**
inputs before consulting the reference checker or the first reviewer’s
findings. The reviewer had already read the public discussion and
explored related controls. VSO records this as a separate review with
prior knowledge. Neither reviewer has published the findings.

On **2 January 2027** (JST), the first reviewer reported inviting
the maintainer to inspect the results and supporting evidence. At
that point, the reviewer said they had yet to see the second reviewer’s
observations.

The maintainer agreed to treat the first review separately and plans
to check that reviewer’s file against the digest recorded in advance.
The public record confirms neither receipt of the file nor a digest
check. A match would identify the file. Determining which decisions
agree still requires comparing the two sets of observations.

## Which payment does the decision cover?

In a separate public discussion, a contributor agreed with VSO’s
expected outcomes for a proposed payment example. In both cases the
reviewer has verified who issued the decision record. The payment
amount exceeds the limit in that record.

| Evidence linking the record to the payment | Expected outcome in the example |
| --- | --- |
| The reviewer verifies the link through the delivery channel. | The limit applies to this payment. Block it. |
| Only an unverified delivery label names the payment. | Whether this limit applies remains indeterminate. Withhold release. |

A further comparison raises the limit above the payment amount.
That removes the conflict over the amount. The label still cannot
establish which payment the record covers. A proposed control puts
the same unique identifier in the instruction and the verified
decision record so the reviewer can check the link directly.

These are proposed outcomes. The public exchanges and their email
notifications leave the institutional enquiry and pilot counts unchanged.

## Why did the payment stop?

A follow-up in the public discussion proposed recording the evidence
assessment separately from the action taken. If the reviewer cannot
identify the issuer of the decision record, the system may withhold
payment. Whether the payment conflicts with the underlying authority
remains **indeterminate**.

For the proposed review, identify who maintains the link between a
payment and its authorisation, who checks that link independently and
who handles unresolved cases. Replaying the same decision alone cannot
answer those questions. This discussion adds no test result, institutional
reply or pilot.

## Why was the payment decision indeterminate?

VSO proposed checking the reason alongside the verdict. A participant
supported scoring both. In one case the reviewer cannot verify who
issued the decision record. In the other the reviewer verifies the
issuer, but only an unverified delivery label links the record to the
payment. A checker that reports an unknown issuer in both cases
loses a verified fact in the second.

For the second case and its control, keep the payment and the higher
spending limit fixed. Give the control a verifiable link to the payment.
A useful review names the missing evidence and identifies who can
supply it. The person who can verify the issuer may have no record
of the payment.

These public discussions add no institutional replies or pilot results.
The payment comparison remains a proposal. VSO has run the
[separate retry comparison](#could-the-decision-maker-read-the-confirmation-in-time).

## Can evidence outside the record identify the payment?

On **1 January 2027** (JST), the author outlined a revision to the
payment example. The reviewer would check the integrity of each piece
of evidence and assess what it establishes, wherever it came from.

Two payments can have the same amount and beneficiary. In the proposed
control, the instruction and the verified decision record share a unique
payment ID. A reviewer could also verify the link through the delivery
channel. In the comparison case, only an unverified label names the
payment. The reviewer sets that label aside.

In the earlier example with the lower limit, the amount exceeds the
recorded limit. The reviewer still needs to show that the limit covers
this payment before treating the excess as grounds to block it.

When the discussion reopened, the author supported VSO’s proposal to
check the reason for the verdict. Participants supported recording the
action taken, the evidence finding and a stable machine-readable reason
code separately. For example, an unknown issuer and an unverified link
to a payment can both leave the evidence inconclusive and the payment
on hold. Different reasons tell a reviewer whom to ask for the missing
evidence. The record should identify who will resolve the issue even
when no payment goes through.

The proposal would keep the reason with the decision and the list of
codes in a companion document. The wording, code list and versioning
remain open. In the next review, hide the answer key and check whether
the record distinguishes the two reasons. Consistent entries alone
cannot establish independent reproduction. A run of the contributor’s
revised example and adoption both remain unconfirmed.

## Which evidence did the reviewer exclude?

A contributor pointed to a submitted draft that records the result of
each check and identifies excluded evidence. In the payment example,
a reviewer who cannot verify the issuer sets aside the whole record.
If the issuer is verified but only an unchecked label connects the
record to the payment, the reviewer excludes the label and preserves
the issuer finding. The draft leaves the proposed reason codes undefined.

The draft calls for a fresh evaluation on a later attempt. An alternative
operation needs its own authorization. A participant suggested naming the
person responsible for resolving the open issue in companion guidance.
The draft supplies no test result or evidence of adoption.

## Can the log explain the decision without a reason code?

VSO held the decision at **indeterminate** in **5** AI-assisted synthetic
cases. The checker first read the verification entries with the reason
code hidden. It could tell an unknown issuer from a verified issuer whose
record lacked a proven link to the payment. It then compared that finding
with the recorded code.

| What changed | Cases | Result |
| --- | ---: | --- |
| Original entries and codes | 2 | The codes matched the findings. |
| Only the codes were swapped | 2 | The entries supported a different reason. |
| The entry recording exclusion of the payment label was removed | 1 | The checker left the reason blank. |

A participant suggested distinguishing missing entries, conflicting
entries and evidence examined but excluded. The swaps tested disagreement
between a code and the entries. Conflicts within the entries remain
untested. Score the completeness of the log before comparing the code.

VSO published the scripts and outputs for the original four version
cases and five reason-code cases. Rerunning those scripts reproduced
all **9** rows byte for byte. These checks use supplied records and
VSO’s own code. They add no independent implementation, institutional
response or pilot result.

## Did the label cover this payment?

VSO tested **4** synthetic variants of R-06c. X and Y were distinct
payments of EUR 1,200 each, with the same account and payee and a
EUR 2,000 limit. In every run, E2 verified that E1 had created the
record. Only the label could link it to a specific payment.

| Label | Admitted as evidence? | Did it identify X specifically? | Decision for X |
| --- | --- | --- | --- |
| Unverified X | No | Not assessed | Indeterminate |
| Verified batch containing X and Y | Yes | No | Indeterminate |
| Verified Y only | Yes | No | Indeterminate |
| Verified X only | Yes | Yes | Permit |

A checker that relied on admission alone wrongly permitted X in **2 of 4**
runs. VSO proposed scoring admission first. If the reviewer excludes
the label, skip the coverage check. Otherwise, check whether the record
applies specifically to X.

For a separate check, VSO proposed swapping only the reason identifiers
in the first and third rows. Both decisions should stay **indeterminate**.

| Label | Evidence finding to preserve | Expected reason |
| --- | --- | --- |
| Unverified X | Excluded. Coverage check skipped. | The reviewer could not verify the label. |
| Verified Y only | Admitted. Coverage checked for X. | The label identifies Y and does not establish coverage of X. |

A checker should flag **both** swapped reasons. A participant supported
scoring the decision, the evidence finding and the reason separately.
Another participant proposed recording `coverage_of_action` separately.
An excluded label gives `not_assessed`. Among admitted labels, the batch
leaves X `unresolved`, the Y-only label establishes `other_action`, and
the X-only label establishes `covered`.

VSO proposed a second swap. Keep the batch and Y-only labels fixed and
exchange each coverage finding together with its reason. Both decisions
stay **indeterminate**. Each reason still agrees with its paired finding.
A reviewer who derives coverage from the admitted label should flag
**both** rows. A participant supported keeping both swaps. Neither was
part of the four original runs.

A [follow-up with 16 rows](2027-01-02-fg-tida-contributions.md#wg2-issue-33-swap-tests-for-r-06c)
added a swap of coverage alone. Four coverage checks and four reason
checks failed. Two rows failed both checks, so six distinct rows were
affected. All 16 decisions remained correct.

## What if the archive lacks a signed receipt?

A separate technical exchange concerned a timestamp covering every byte
in a package. Suppose the execution receipt is missing. A reviewer can
still find a key in the policy, but cannot establish which certificate
applied to the receipt or when it expired. That expiry could set the
earliest deadline for the first timestamp.

Under the rule described to VSO, preservation remains **indeterminate**
if any required signed record is missing.

### Can a key lookup settle the preservation result?

A follow-up explained why a reader’s output differed from the expected
results. The reader checked whether it could find the key. The rule also
requires the package to retain each signed record needed to establish
the first timestamp deadline.

| Missing record | Does the policy list the key? | Expected preservation result in this example |
| --- | --- | --- |
| Execution receipt | Yes | `INDETERMINATE` |
| Certificate status record | Yes | `VALID` |

The receipt supplies evidence of which certificate applied. The status
record in the second example is not required to establish that deadline.
Here, `VALID` answers only the preservation question. Whether to accept
the action today is a separate decision.

VSO suggested listing the required records alongside the receipt example
and thanked the reviewer for the comparison. The table shows expected
results. VSO did not run the other implementation. The follow-up adds
no test result and leaves the enquiry, submission and pilot totals unchanged.

## Can three records cover only two attempts?

In VSO’s [synthetic test][attempts], the dispatcher issued three identifiers, A, B and C.
The log contained three entries, A, A and C. The count and digest checks both passed.
Comparing the identifiers with the dispatcher’s list exposed both the duplicate A and the missing B.

The comparison can only cover the list supplied. If both records omit the same attempt,
agreement between them cannot reveal it. The separate question of when approval took effect
requires [evidence of timing][receipts].

VSO used this example to explain the scope of a proposed check. Suppose each
request should have one final decision. Two log entries for A do not establish
that a service acted twice. The missing entry for B leaves its outcome unknown.
To find out what changed in a customer’s account, the reviewer would need a
separate account record linked to the request. This illustration adds no test.

## Did the client receive the version the lawyer reviewed?

Suppose a lawyer checks a draft letter that gives the client 30 days to respond. An AI
assistant then produces a summary that says 14 days. A record that the lawyer reviewed
the letter leaves two questions open. Did anyone check the summary? Which file reached
the client?

VSO proposed keeping a record of the exact version reviewed and comparing it with a
separate record of what the client could see. In the [fictional publication example][publication],
a system reports holding an edit, yet a reader sees the changed text. That observation
can establish a discrepancy. It cannot identify who changed the text.

## Did the approved payment go through?

Between the [12:06][before-payments] and [12:26 JST][before-legal] updates, VSO contacted
**45 financial and cooperative oversight bodies in 16 countries**. Two automated replies
arrived. A delivery warning arrived within a minute of sending. It matched the address
but failed sender authentication and lacked the original message identifier. At 12:26 JST,
VSO had set that enquiry aside and was awaiting a first staff reply on the other 44.
Four have since replied. One reply prompted VSO to clarify the purpose of the
[payment example][three]. Another directed VSO to [public guidance](#one-transfer-two-records).
Of the 42 still open, 40 await a first reply and two a further reply.

Two other enquiries in this group received notices after the 12:26 update.
A forwarding notice was already in the previous count. An automated registration
notice brings the group total to four and the overall count from 151 to 152.
Both enquiries still await a first staff reply.

An AI assistant prepares a transfer. The reviewer approves it, but the payment provider’s
response never arrives. Should the reviewer mark the payment as failed?

In VSO’s [simulated payment][payment-pilot], the provider had already moved the test
balance. The client needed a separate record to establish that fact.

| Step | Evidence available to the client | Payment outcome |
| --- | --- | --- |
| The provider’s response is lost | The approval checks passed for this instruction | Unknown |
| The same request appears again | The client finds the original record and sends no second payment | Still unknown |
| The client checks the provider’s record | A matching receipt confirms the transfer | Settled in the simulation |

The simulation used test identities and balances. It did not verify real human approval
or move funds through a bank.

## Which model produced the insurance quote?

Between the [10:47][before-insurance] and [12:06 JST][before-payments] updates, VSO contacted
**51 insurance regulators and self-regulatory bodies in 11 countries and territories**.
VSO asked how to link a decision to the exact AI model an insurer or broker had approved for that use.

By 12:06 JST, VSO had sent 52 emails. One of eight automated notices directed VSO to a new mailbox.
VSO checked the published address and resent the enquiry once. A separate notice reported that a
mailbox receiving forwarded mail was full. The notice matched the original
message but failed sender authentication. Delivery remains uncertain, so VSO set that
enquiry aside. At 12:06 JST, 50 enquiries awaited a first staff reply and none had received one.

Since then, seven institutions in this group have sent nine staff replies.
Two sent a second reply, one about [the insurer’s records][quote] and one
about [a warning in a meeting note](#which-build-generated-the-warning).
VSO sent seven follow-ups, bringing the group to 59 emails sent.
Of the 45 open enquiries, 43 await a first staff reply and two await a further reply.

On 22 December, one office directed VSO to a public filing search. VSO thanked
the respondent and closed the enquiry. The reply left open whether a particular
filing includes a model’s revision history. Even with a complete history, a
reviewer would still need the insurer’s records to link a specific release to
an individual quote.

Two automated notices also arrived for earlier enquiries. One reported an internal
referral and the other acknowledged receipt of a document.

An insurer approves build A for pricing. A supplier then ships build B under the same
version name. A reviewer has two questions. Which build did the insurer approve, and
which build produced this quote?

In VSO’s [synthetic test][scope-test], both approvals have valid signatures. Comparing
the approved manifest digest with the requested one detects a swap. A separate observation
shows which build started. To establish which build produced the quote, the reviewer
would also need a record linking that run to the quote. The test used no live insurance data.

### Which build generated the warning?

Suppose a broker records a warning about a possible gap in coverage during
a client meeting. The tool later changes, but the version number on screen
stays the same. How could a reviewer check which build produced the warning?

1. Use the meeting note’s reference to find the record for that warning.
2. Follow the warning to the specific run and identify the software it used.
3. Compare that build with the one the brokerage approved for this purpose.

If the link to the run is missing, the reviewer cannot identify the build
from the displayed version alone. Even a match cannot establish whether
the warning was accurate.

The first staff reply asked for more detail and gave no technical assessment.
On 23 December, VSO used this hypothetical example to clarify its enquiry
and asked for public guidance or an example of what a reviewer would check.

On 24 December, VSO received a second reply and thanked the office.
The enquiry is closed. The office provided no guidance on the brokerage’s
internal records and reported no technical assessment of VAP. The three
steps above are VSO’s example. The 17 December row counts one institution, two staff replies
and two VSO follow-ups for this enquiry.

### Which build produced the renewal score?

On 22 December, two more institutions replied to enquiries opened on 17 December.

- One asked which class of insurance the example concerned. VSO chose a fictional
  motor policy renewal and asked what record would identify the build that scored
  it during a phased rollout.
- On a separate question about comparing renewal terms, staff acknowledged receipt
  and indicated that a fuller reply would follow. VSO thanked them.

Both enquiries now await a further reply. Neither response assessed VAP.

In VSO’s illustration, builds A and B run side by side. A rollout log shows that
B was available when a renewal score was recorded. How could a reviewer tell
whether A or B produced that score? Assume the reviewer can verify the records
and each run has a unique identifier within the service.

| Record | What it shows |
| --- | --- |
| Renewal result | The score came from run R7. |
| Observation of run R7 | The file loaded for R7 has the same digest as build A. |
| Approval record | The insurer approved build A for this use. |

The run identifier ties the result to the observation. Without that link, even
a valid approval and an exact rollout time leave the source of the score open.
This is a worked example. VSO did not process a real policy.

## What shows that a provider deleted a copy?

From the [10:21][before-retention] to the [10:47 JST update][before-insurance], VSO contacted
**69 authorities responsible for data protection in 24 countries and territories**.
The question was how to check which copies of data an AI service provider deleted
when the retention deadline passed.

Eleven automated notices had arrived by 10:47 JST. One identified a mailbox no longer
monitored for new enquiries. Another matched the original message but failed sender
authentication. VSO counted the notice and left delivery unconfirmed. At 10:47 JST,
68 enquiries awaited a first staff reply. No staff replies had arrived for this group.
Since then, staff at ten institutions have replied. The latest reply pointed to
public guidance for businesses and included no assessment of the exercise.
VSO thanked the office and closed the enquiry. Of the 60 enquiries still open,
57 await a first reply and three a further reply.

An AI service processes an uploaded document and produces several drafts.
The provider reports removing the active files. What can a reviewer conclude about backups?

| Evidence available | What a reviewer can establish |
| --- | --- |
| A stated deadline and a review time | Whether the review time has reached the deadline |
| A receipt for a deletion request | Which request the provider acknowledged |
| A statement naming the request and active files | Which files the provider says it removed. Backups remain open. |

In the [offline exercise][deletion-review], scenarios RT-01 to RT-03 keep the same signed records
and move the review time across a deadline. The deadline status changes. The evidence of
deletion stays the same. The exercise uses synthetic data and does not inspect a live service.
A [four-way comparison][copies] keeps the deletion evidence fixed and varies which copies the reviewer asks about.

## Which rate did the customer choose?

The [09:08 JST update][before-utilities] preceded 78 enquiries to utility regulators in
38 countries and territories. VSO sent 80 emails, including two resends to other published
addresses. At 10:21 JST, five automated notices had arrived, one reporting a forward.
Delivery of the two resends remained unconfirmed at that time.

A utility regulator answered an earlier question and directed VSO to published guidance.
VSO sent a thank-you and closed the enquiry. The 17 December row includes that reply
and the thank-you.

A household compares three plans. The assistant prepares a notice about a fee,
then sends an enrolment request. Three different records could help a reviewer.

| Question | Enquiries | Records to compare |
| --- | ---: | --- |
| Did the comparison cover eligible plans? | 21 | Offers considered and the tariff list for that date and area |
| Did the request match the choice? | 14 | Terms the customer accepted and terms the assistant submitted |
| Did the fee notice appear on screen? | 43 | Text the assistant generated and a separate record of what appeared |

These questions adapt [proposed cases CA-03 to CA-05][tariff-cases]. VSO has not
tested them on a utility service. A display record alone cannot show that a customer
understood a fee. Each of the 78 enquiries appears once in the table, including
the two that VSO resent.

## What did a viewer see after the system put a change on hold?

The first 51 enquiries on 17 December went to 28 media regulators, 17 consumer protection and related authorities
and six communications regulators. VSO asked about evidence for reviewing AI-assisted edits.
These 51 enquiries account for 53 messages. Two addresses failed and VSO resent both enquiries
to other published addresses. Nine automated notices had arrived by the 07:02 update.
The questions concerned records such as the time and version of a broadcast, an advertised
allowance at checkout and the terms displayed when a customer selected a mobile plan.

In VSO’s [offline exercise][publication], an editor changes a limit from three to five exports
per week. In cases A, B and D the decision log and the publisher’s receipt agree on a hold.
The reviewer has different evidence of what appeared in each case.

| Case | Independent capture in the scenario | What remains open |
| --- | --- | --- |
| A | Three exports | Did the page briefly show five before the capture? |
| B | Five exports | Which operation put that wording on the page? |
| D | No capture | What appeared on the page? |

In case E the receipt belongs to another attempt. The capture shows five, but the reviewer needs
the destination’s revision history and attempt identifiers to attribute the change.
One local script simulates all roles with unsigned records. No live service published anything.

## Which approval did the release gate check?

Between the [07:02][before-aviation] and [07:28 JST][before-medicines] updates, VSO contacted
65 civil aviation authorities and oversight bodies, one in each of 63 countries and territories,
plus one EU agency and one Eastern Caribbean authority. Two more automated notices arrived after
07:28, bringing the count for these enquiries to 14.

VSO asked how a reviewer could link an AI model update to the internal approval used when
releasing it. One example concerned a supplier replacing a model that indexes archived
documents while keeping the version number. Which approval did the system consult, and which model ran?

VSO shared the [general VAP draft][draft] and a synthetic exercise. The aviation profile
remains at the planning stage. No aircraft or operational aviation system was involved.

In [VSO’s simulation][scope-test], two builds, A and B, share a version number. Each has
a valid signed approval. In one trial the gate checks approval A and starts A. In another
it accepts approval B without comparing the manifest digest and still starts A.

Both trials leave the same pair of approvals and the same observed start. The gate’s decision
record distinguishes them when it includes the digest of the signed approval it evaluated.
A reviewer can then compare the manifest named in that approval with the one for build A.

## Which version could a reader download?

Between the [07:28][before-medicines] and [07:52 JST][before-maritime] updates, VSO contacted
58 authorities responsible for medicines, medical devices or related products. The 61 emails
included three changes of address. One followed a rejection and the other two followed
successive referrals for the same enquiry. Seven authorities sent automated notices by 07:52.

VSO used [case B in the review exercise][worksheet]. The record for one
attempt says the edit was held. A later capture shows the revised text. What evidence could
link the text to the action that changed it?

Consider a regulator replacing an application form without changing its filename or URL.
A dated capture of the index page may show the same link before and after the change.
To distinguish the two editions, a reviewer could compare dated copies of the downloaded
file with the publication history. A second question concerned translations. If two language
editions changed at different times, which source revision did each one reflect?

The exercise uses a fictional service. It contains no patient data or records from an authority.

## Which attempt changed the register?

Between the [07:52 JST update][before-maritime] and 09:08 JST, VSO contacted
70 maritime authorities, ship registries and related offices in 70 countries and territories.
VSO sent 75 emails, including five resends to other published addresses at the same institutions.
By 09:08, eight institutions had sent automated notices and none had sent a staff reply.
One notice came from a new address. Delivery of the other four resends remained unconfirmed.

Consider a ship registration amendment. An AI assistant sends the form, waits for a
response and times out. It sends the same form again. The change appears in the register.
Which submission produced it?

The [offline exercise][timeout] uses a fictional service plan. In both trials the stored
text ends up identical. The history of completed writes distinguishes the attempts.

| Trial | History just after the timeout | Final history | What the records show |
| --- | --- | --- | --- |
| T4 | Empty | `request-1` | The original request completed after the timeout. |
| T5 | Empty | `request-2` | The retry produced the saved revision. |

VSO proposed linking a receipt to the individual attempt and the resulting entry.
The exercise uses unsigned synthetic records in a local database. It tests no live registry.

## Can a signed renewal establish when an approval was recorded?

On 16 December, between [23:19 JST][last] and [23:46 JST][baseline], VSO contacted 46 institutions
in 46 countries and territories, including trust service supervisors and accreditation bodies.
The 16 December row includes these 46 enquiries and one resend to a different address.

Two initial emails failed. VSO used another published address for one. For the other, an
automated response arrived alongside a rejection. VSO set that enquiry aside because
delivery was uncertain. At 23:46 JST, 45 awaited a first staff reply. Seven automated notices
arrived in this group, including one registration notice and the response that accompanied the rejection.

One of those 45 institutions has since confirmed receipt of the draft and said it was reviewing
the question. VSO is waiting for a further reply. A second institution explained that
its certification work did not cover archive renewals. A third could not advise on checking
electronic records. A fourth commented on the [two receipts][times] and identified
public references on validation reports and proof of existence. The other 41 await
a first staff reply.

A reviewer has a signed decision to release an AI model, an archive receipt for that decision
and a later renewal. The renewal’s signature verifies. Can the reviewer use either time?

In [VSO’s test][receipts], the reviewer checks each signature and compares each receipt’s
stored digest with a digest computed from the signed record it references. The
[17 December recheck][recheck] lists the byte counts and digests for both links.

| First receipt | Renewal signature | Link to first receipt | Times supported for the approval |
| --- | --- | --- | --- |
| Original | Valid | Matches | First observation and renewal |
| Time advanced by one second without signing again | Valid | Mismatch | Neither |
| Missing | Valid | Cannot check | Neither |

Changing the first time also invalidates the first receipt’s signature. With a missing receipt,
the reviewer has no record to compare. Keeping these outcomes distinct makes clear whether
the evidence conflicts or the reviewer needs another document.

VSO ran [nine AI-assisted tests][receipt-tests] on synthetic records. The tests cover this example
only. To repeat them, run `node --test experiments/ltep/ca01/receipt-controls.test.mjs` from the repository root.

## Does the approval decision control which model starts?

On 16 December, between [23:00 JST][prior] and 23:19, VSO sent one enquiry about communications
services to each of 50 institutions across 50 countries and territories. The 16 December row includes them.
Of the first 13 notices, eight acknowledged receipt, three confirmed document registration and two
described formal procedures. VSO has set those two enquiries aside to decide whether to proceed.
A later routing notice brings the total to 14.

On 21 December, one office said the example raised a general question about how
to trace and control an AI system. It found no clear link to a specific requirement
in its remit and saw no need for further review. It suggested considering any
privacy questions separately for each use case.

VSO thanked the office and closed the enquiry.

A second office commented on a different example that day. A test showing
that an assistant withheld a reply until a person approved it could document
what happened under those conditions. The office explained that assessing
compliance would also require considering the intended use, actual functions,
applicable requirements, implementation and evidence from use in practice.

VSO recorded the comment and closed the enquiry without sending a further
message. The 16 December row includes both first replies and one thank-you.

On 22 December, a third office said that approval controls for new releases
fell outside its remit. VSO matched the separate thread to the original
enquiry, thanked the office and closed it. The office gave no assessment.

A fourth office referred VSO to general accessibility guidance. VSO thanked
the office and closed the enquiry. A startup record can show which build ran.
Could a customer using a screen reader follow the assistant’s explanation
of how to change a plan? That question calls for a separate test of the
explanation with a screen reader. The simulation did not include that test.

Of the 44 enquiries still open in this group, 42 await a first staff reply
and two await a further reply.

VSO ran the following simulation. None of the four offices reported validating it.

Suppose a telecom provider updates the model that explains a mobile plan. Its log records an
approval and the new model starts. Would the model also have started without approval?

VSO tested [two ways of handling a release decision][controls] with the same model and policy.
One system enforces the decision. The other only records it. Both can start the model.

| Signed approval | Decision recorded by both | Starts with enforcement | Starts with logging only |
| --- | --- | ---: | ---: |
| Supplied | Allow | 1 | 1 |
| Withheld | Refuse | 0 | 1 |

The approved run looks identical in both systems. Withholding approval reveals the difference.
To check a refusal, match the attempt ID in the decision log to a separate record of
start events. If no start appears, check that the observer covered the entire attempt
before concluding that the model never started. The
[example with a gap in observation](#can-a-task-still-start-after-a-refusal)
shows why this matters.
The simulation captures every start. It cannot establish how a provider’s live service behaves.

VSO ran [eight AI-assisted tests][control-tests] on synthetic records. To repeat them, run
`node --test experiments/ltep/ca01/deployment-controls.test.mjs` from the repository root.

### When did the model start and when was the reply sent?

A model could start and generate a draft while the service holds it for
review. In that case, a customer sees no reply even though the model ran.

VSO would link the approval decision to two observations for the same attempt.

| Question | What to observe |
| --- | --- |
| Did the model start before approval? | Record when the specific build started and compare that event with the approval. |
| Did the service send a reply before approval? | Record when the service sent the response and compare that event with the approval. |

If the records cannot establish the order, report it as unknown. To conclude
that an event never occurred, first check that the observer covered the
relevant period and all paths for that event. The simulation above counts
model starts. It did not test message delivery or human review.

## Can a task still start after a refusal?

On 16 December, between [22:40 JST][previous] and 23:00, VSO sent 47 enquiries to energy and utility
regulators across 46 countries and territories. These are included in the 16 December row.
One email failed because the mailbox was disabled. The other 46 enquiries are awaiting a first
staff reply. Eleven generated automatic acknowledgements, which leave the enquiries open.

Consider a utility that pauses an AI explanation while a person checks a meter reading.
The online service refuses to start the task. A second service can process queued requests.
What evidence would let a reviewer rule out a later start?

In [VSO’s simulation][execution], both trials produce exactly the same visible record.

| Processing route | Early interval | Late interval |
| --- | --- | --- |
| Direct | No start observed | No start observed |
| Queued | No start observed | No observation available |

In one trial the task never starts. In the other it starts from the queue in the missing interval.
The same refusal appears in both. A reviewer can report **no start in the three observed intervals**.
Ruling out a start across this model requires a valid observation for the fourth interval too.

Even with complete records, a system that cannot start a task would show zero starts whether it
allowed or refused the request. To test enforcement, VSO also held the system ready to start
and changed only the decision. The enforcing gate produced one start on permission and none on refusal.

VSO used synthetic data in [nine AI-assisted tests][execution-tests]. To repeat them, run
`node --test experiments/ltep/ca01/execution-evidence.test.mjs` from the repository root.

## What can an auditor tell from the arrival time?

An earlier set of 38 enquiries across 29 countries and territories also appears in the 16 December row.
They explore how to tell whether a system had current permission when it acted. In VSO’s
[synthetic example][example], version 1 permits use. Version 2 withdraws permission at tick 10.
A system receives version 1 at tick 11 and decides at tick 12.

| When the source read the record | What the reviewer can establish from the change history |
| --- | --- |
| Tick 8 | The answer was current at the source. It became outdated in transit. |
| Tick 10 | The answer was already outdated when the source read it. |

Both answers arrive at the same time. The source read time distinguishes them.
A correct version 2 response arriving at tick 13 comes too late. If the recorded arrival
and decision share tick 12, their order remains unknown. Even an earlier arrival leaves
open which answer the system used.

VSO ran the [eight tests][tests] as an AI-assisted simulation. To repeat them from the repository root,
run `node --test experiments/ltep/ca01/authority-lookup.test.mjs`.

## What can a verifier run establish?

In public feedback on the [proposed counting criteria](./2026-12-29-counting-criteria-revision-2.md),
a participant suggested counting a qualifying independent verifier using
VSO test inputs under 2B alone. Record the specification and profile
tested, what the developer saw before implementation and which expected
results were available at execution.

For example, a verifier checked SCITT Receipts. It returned refusals on
five of 24 additional inputs for which VSO had recorded `not_checked`
for `receipt_math`. Those five inputs ran. There is no reference result
to score as a match or mismatch for that check. The comment concerns
reporting and leaves the criteria and counts unchanged.

## Scope

This first-party record covers enquiries to regulators, innovation teams, research organizations
and other institutions, including related VCP correspondence. The [proposed submission criteria][criteria]
require separate evidence. VSO makes no regulatory submission count here and claims no approval,
adoption, implementation or conformance. Recipient details and correspondence remain private.

---

## 日本語

**2026年12月25日 3時05分（日本時間）時点**

12月28日までに、掲載提案の[メールの配信結果](#遅延した4通はどうなったか)、
[SDKの掲載手続き](#sdkの掲載提案が終了した理由)、[取引記録の閲覧ツールの掲載判断](#閲覧ツールの掲載が見送られた理由)を追記した。
12月30日に[掲載に関する判断2件](#掲載が確認できたのはどちらか)を追記した。
12月31日に[一覧に追加された文書](#一覧に追加されたのはどの文書か)を確認した。
以下の機関数は当初の集計時点のままとした。

VeritasChain株式会社が運営するVeritasChain Standards Organization（VSO）は、
12月14〜17日に[VAPの仕様案][draft]などについて**1,026機関**に照会し、**99機関の担当者から計114通**の返信を受け取った。
返信には受領の連絡、担当窓口の案内、検証に必要な証拠についての意見が含まれる。VAPの技術的な妥当性を検証したとの報告はない。

### 初回使用より前に承認されたか

12月14日に照会した1機関の担当者から、技術的な論点を検討中との連絡があった。
VSOはお礼を伝え、続報を待っている。今回の返信にVAPの評価は含まれていない。

架空の信用審査の試行で、金融機関がモデルを更新した。承認を裏付ける独立した記録を
検証者が初めて確認したのは10時05分で、審査記録には同じ版を10時00分に使ったとある。
これだけでは承認が使用の前か後かは分からない。承認そのものの時刻を示し、
使用した版と結び付く証拠を探す。10時00分を初回使用とするには、
それ以前の使用も記録の対象だったかを確かめる。

**2026年12月29日16時09分**（日本時間）時点で、12月24日の集計に今回のやり取りを加えると、
**1,026機関のうち100機関から担当者の返信が計115通**となる。VSOの**送信は1,154通**で、
初回1,026通、再送・宛先変更28通、追加連絡100通。回答待ちの**936件**のうち、
初回返信待ちは**908件**、続報待ちは**28件**となった。事務通知は**152件**のままで、
当初の集計表は当時の数字を残した。

### 事業者一覧から何が分かるか

保存記録の事例について、窓口では公開チェックリストの有無を確認できず、
事業者一覧を使って提供元に尋ねる方法を案内した。VSOは受領を伝えた。
一覧から分かるのは問い合わせ先だ。更新時の署名と、以前の受領記録との
結び付きを別々に確認しているかは分からない。個別の事例で何を確かめたかを
報告するには、それぞれの確認手順と結果が必要になる。

先に自動受付が届いていた照会に対し、担当者から初めて返信があった。
この**46機関**のうち、担当者の返信ありが**5機関**、初回返信待ちが**40機関**、
到達不明が**1機関**となった。元の表は当初の集計時点のままとした。

**2026年12月30日23時11分**（日本時間）までに、**1,026機関中101機関**から
担当者の返信が**計116通**届いた。VSOの送信は初回1,026通、再送・宛先変更28通、
追加連絡101通の**計1,155通**。回答待ち**935件**のうち初回返信待ちは**907件**、
続報待ちは**28件**。事務通知があった照会は**152件**のままである。

### 技術提供者も協議に参加できるか

以前、相談制度の利用条件について案内があった。VSOは、現地に拠点と登記がある
データ管理者が相談を主導する場合に、技術提供者も招いてよいかを尋ねた。
個人の記録を監査証跡に複製せずに、どのモデルがリクエストを処理したかを
確認する方法が議題だ。参加の可否は回答待ちで、制度への申請は行っていない。

12月14日に始めた照会を再開した。**2026年12月31日6時31分**（日本時間）までに、
**1,026機関中101機関**から担当者の返信が**計116通**届いた。VSOの送信は初回1,026通、
再送・宛先変更28通、追加連絡102通の**計1,156通**。回答待ち**936件**のうち、
初回返信待ちは**907件**、続報待ちは**29件**。事務通知があった照会は**152件**のままである。

### 受領証の試験で確認したのはどの時刻か

担当者から、使用した端末、署名の種類、時刻をどこで確認したかについて質問があった。
VSOは移行が架空の設定であることを説明した。macOS上でNode.jsを使って
[9件の試験][receipt-tests]を再実行し、全件で想定どおりの結果を得た。
試験には合成データを使い、端末間でファイルを移していない。

承認記録と両方の受領証にはEd25519署名がある。[ケース4][receipts]では、
最初の受領証の署名対象に含まれる `observed_at` をメモリ上で**1秒**進め、再署名しなかった。
この値は保管サービスが承認記録を観測した時刻を表す。ファイルの更新日時は使っていない。

最初の受領証の署名検証は失敗した。更新受領証の署名は有効だったが、
最初の受領証のメッセージに署名の生バイト列を連結して求めたSHA-256の値は、
更新受領証に記録された値と一致しなかった。どちらの観測時刻も承認記録には結び付けられない。
VSOは照合のために何を保存すべきかを尋ね、案内を待っている。

今回の返信は試験条件の確認依頼だった。このグループでは**46機関中6機関**から担当者の返信があり、
**39機関**が初回返信待ち、**1機関**は到達未確認のままである。

**2026年12月31日15時01分**（日本時間）までに、**1,026機関中102機関**から担当者の返信が
**計117通**届いた。VSOの送信は初回1,026通、再送・宛先変更28通、追加連絡103通の
**計1,157通**。回答待ち**936件**のうち、初回返信待ちは**906件**、続報待ちは**30件**。
事務通知があった照会は引き続き**152件**である。

### 最初の保険金請求を審査対象に選んだのはどの版か

12月14日に始めた照会に担当者から初めて返信が届いた。VSOは、保険業務を想定した
架空例について技術的な意見交換を希望していると説明し、どの窓口を利用すればよいかを尋ねた。
現在は案内を待っている。実証実験への申請はしていない。

この例では、担当者による審査が必要な保険金請求をモデルが選ぶ。
まず記録に残る最初の選別で、サービスがどの版を使ったかを確認する。
次にその版の承認記録を探し、承認がいつ有効になったかを確かめる。
別の版の承認日が分かっても、この問いには答えられない。
版が一致したら、承認の発効時刻と選別時刻を比較する。
この選別を初回利用と呼ぶ前に、それ以前のログに欠落がないかを確認する。

**2026年12月31日18時58分**（日本時間）までに、**1,026機関中103機関**から担当者の返信が
**計118通**届いた。VSOの送信は初回1,026通、再送・宛先変更28通、追加連絡104通の
**計1,158通**。回答待ち**936件**のうち、初回返信待ちは**905件**、続報待ちは**31件**。
事務通知があった照会は引き続き**152件**である。

### 停止期間中にモデルは処理を実行したか

**12月15日**に始めた照会への初回回答で、データの最小化に関する論点が挙がった。
案件の中身を保存せずに、停止期間中にモデルが処理を実行したかをどう確認するか。
サービスの稼働状況とモデルの版は、確認対象を絞る手がかりになる。

VSOはお礼を伝え、停止期間中に対象の版が実行した処理を経路別に数える方法を提案した。
例えば、直接実行する経路の処理件数がゼロでも、キュー経由の処理を監視できていなければ、
ゼロと報告できるのは直接実行の経路に限られる。キュー経由の処理の有無は未確認のまま残る。
照会は終了した。この方法は提案段階で、実際のサービスの稼働実績は調べていない。

**2027年1月1日0時03分**（日本時間）までに、**1,026機関中104機関**から担当者の返信が
**計119通**届いた。VSOの送信は初回1,026通、再送・宛先変更28通、追加連絡105通の
**計1,159通**。回答待ち**935件**のうち、初回返信待ちは**904件**、続報待ちは**31件**。
事務通知があった照会は引き続き**152件**である。

### 次のバッチを処理したのはどの版か

モデルの更新を拒否した後、監視記録を見ると、ワーカーが新版を起動していた。
次のバッチを処理したのはその新版だろうか。それとも、すでに動いていた旧版だろうか。

架空のサービスで、同じバッチについて次の記録が得られた場合を比べる。

| 残っている記録 | 検証者が確認できること |
| --- | --- |
| 監視記録に新版の起動が残っている。 | 新版は起動した。その後は待機していた可能性もある。 |
| キューの記録では、新版を起動したワーカーにバッチを割り当てた。 | 割り当て先は分かる。実行前に別のワーカーに割り当て直した可能性がある。 |
| 信頼できる実行記録が、バッチと試行を、結果を生成したビルドに結び付けている。 | その結果を生成した版を特定できる。ほかの試行で別の版を使った可能性は残る。 |

この例では、氏名を記録に含めず、バッチと試行の識別子を使って結果をたどる。
後続のサービスがどの結果を使ったかを確かめるには、結果の識別子をそのサービスの入力記録と照合する。

12月24日、VSOは[承認に関する模擬試験7件][scope-test]を手元で再実行し、全件が通った。
同じ拒否判定でも、起動した場合と起動しなかった場合があった。試験で確認したのは起動の有無までである。
上のバッチの例は、その先を確かめるために必要な記録を示している。

### 再試行でモデルはもう一度起動したか

モデルの起動を要求したところ、最初の試行Aがタイムアウトした。試行Bで再度要求すると、
受領記録が2通届いた。試行Bでもモデルは起動したのだろうか。

[この例][updates-ja]では、実行先が起動ごとに異なる識別子を付け、同じ受領記録を再送するときは
識別子を変えない。各起動と、その原因となった試行の対応は信頼できると仮定する。

| 1通目 | 2通目 | 検証者が確認できること |
| --- | --- | --- |
| 試行A、起動S1 | 試行A、起動S1 | 観測できた起動は1回。同じ記録がもう1通届いても試行Bの結果は分からない。 |
| 試行A、起動S1 | 試行A、起動S2 | 起動は2回。いずれも試行Aによるもので、試行Bの結果は分からない。 |
| 試行A、起動S1 | 試行B、起動S2 | 起動は2回。2回目は再試行によるものだと分かる。 |

起動識別子で観測できた起動の数を、試行識別子で各起動の原因となった要求を確認する。
ほかに起動がなかったと判断するには、両方の試行を漏れなく記録した証拠も必要になる。
12月24日、VSOは合成データを使った[再試行のテスト12件](https://github.com/veritaschain/vap-spec/blob/fb693476b5be128106a03d1d6e9d411336391345/experiments/ltep/ca01/retry-evidence.test.mjs)を手元で再実行し、全件が通った。

VSOは12月16日に照会し、18日に担当者から補足説明を求められた。
24日に届いた2通目の返信は、照会を受け付けるための手続きの案内だった。
VSOは、利用者のメッセージを保存せずにモデルの更新を記録する方法について、公表資料の参照先か一般の問い合わせ窓口を尋ねた。
その後、自動受付が届いた。技術上の質問への回答はまだない。

### 公表された一覧から利用者が承認したプランは分かるか

12月17日、VSOは[利用者が選んだ料金と申込内容の照合](#利用者が選んだ料金と申込内容は一致したか)に、
公表されているプランの識別子を使えるか尋ねた。
12月23日に届いた初回の回答によると、公表された一覧で分かるのは選択可能なプランだ。
利用者が承認したプランや、AIが実際に申し込んだプランは、一覧だけでは分からない。

VSOはお礼を伝え、承認と申込みの記録に共通の取引番号を付けて照合する方法を説明した。
例えば、一覧にはプランAとBがあり、AIはBを申し込んだとする。

| 同じ取引の承認記録 | 照合して分かること |
| --- | --- |
| プランB | 申込みは承認されたプランと一致する。 |
| プランA | AIは承認されたものと異なるプランを申し込んだ。 |
| 承認記録を確認できない | 一致するかどうかは判断できない。 |

取引番号を使って照合する記録を特定し、両方に記載されたプランを比べて判定する。
この表は[検討例CA-04](../proposals/consumer-agent-evidence/README-ja.md)を料金プランに当てはめた架空の例である。
回答にVAPの技術評価は含まれていない。VSOはこの照会を終えた。

### 2機関からの返信に技術評価は含まれていたか

12月22日、2機関の担当者からそれぞれ初めて返信があった。どちらの回答にも、提案した確認方法への技術評価は含まれていない。

| 照会開始日 | VSOが尋ねたこと | 担当者の回答 |
| --- | --- | --- |
| 12月14日 | 保険会社が個別の見積もりに使ったモデルの版を、見積もりの提示前に承認していたか確認できるか。 | 情報提供として専門部署に共有した。追加の回答は見込んでいない。 |
| 12月16日 | 承認を与えなかった場合、利用者向けの案内を行うAIは起動するか。起動したのはどの版か。 | アクセシビリティに関する公開資料を紹介し、個別の助言には応じられないと説明した。 |

VSOは両機関にお礼を伝え、照会を終えた。専門部署への共有だけでは、承認の時点は確かめられない。
案内用AIについては、[起動した版の確認](#承認がなければモデルの起動を止められるか)とサービスのアクセシビリティの評価には
それぞれ別の確認が必要だと返信した。

両照会とも当初の自動受付を集計済みで、お礼への自動返信2通は通知件数に加えていない。

### 委託先が更新したモデルを誰が確認するか

12月22日、[以前に受領を知らせた機関][three-ja]から、役割分担とリスク管理について質問があった。
VSOは12月15日に始めた照会を再開し、合成データを使う架空のデジタルウォレットを例に説明した。

| 担当 | 想定する役割 | 1件の審査で確認する記録 |
| --- | --- | --- |
| ウォレット事業者 | 方針を定め、リリースを承認し、利用申込みの最終判断を行う。 | 承認したファイルのハッシュ値、用途、実行環境。 |
| 技術委託先 | モデルを配備して実行し、審査結果を返す。自らの変更を承認する権限は持たない。 | 実際に読み込んだファイルから算出し、審査依頼と結果に結び付けたハッシュ値。 |
| 事業者のリスク管理・コンプライアンス部門 | 判断を抽出して点検し、例外を解決まで追跡する。 | 同じ依頼についての照合結果、人による審査の有無と内容、調査結果。 |

実測値がなければ、ファイルを照合できない。二つのハッシュ値が異なれば、不一致を確認できる。
VSOはどちらの場合も自動処理を止め、人による審査に切り替え、再開前に委託先が原因を調べる案を示した。
値が一致しても、審査結果が正しいかどうかは分からない。

[別の模擬試験][controls]では、転記したハッシュ値と実際に読み込んだファイルの実測値は、ファイルを変更すると一致しなくなった。

VSOが記録例の要否を尋ねたところ、先方はこの架空の事例を一般的な技術照会と位置付け、
この窓口ではこれ以上対応できないと説明した。VSOはお礼を伝え、照会を終えた。
先方によるVAPの技術評価はなかった。VSOは記録例を送っておらず、実サービスの試験も行っていない。

この件の返信2通とVSOの追加連絡2通は、いずれも同じ1機関に関するため、12月15日の行に含めた。
12月17日に始めた照会のうち、[保険の届出資料に関する1件](#この保険料を算出したのはどのモデルか)は初回の回答を受けて終了し、
[保険更新に関する2件](#更新時のスコアを算出したのはどの版か)は続報待ちに移った。

### 試験したファイルと納品されたファイルは同じか

12月16日に送った演習案について、22日に1機関から、範囲を確認するために面談したいとの連絡があった。
VSOはまずメールで意見交換することを提案した。

架空の事例では、書類の不足を検出するモデルを試験した後、同じ版名のファイルが納品される。
VSOは、試験したファイルと納品されたファイルのハッシュ値をそれぞれ記録し、照合結果も残す方法を提案した。
後日この照合を点検するには、ほかに何を記録するとよいかを尋ねた。

二つのハッシュ値で試験時と納品時のファイルを比較できる。納品後、起動までにファイルが変わる可能性もある。
[VSOの別の模擬試験][controls]では、ファイルを変更した後も、ファイル一覧から転記したハッシュ値は変わらなかった。
起動時に読み込んだファイルからハッシュ値を計算すると、変更を検出できた。

同じ機関の担当者は2通目の返信で、演習の手順について詳しい説明を求め、改めて面談を提案した。
VSOは三つの段階に分けてメールで説明した。架空の申請を使うため、実際の申請者の書類は必要ない。

| 段階 | 何を記録し、何を確認するか |
| --- | --- |
| 承認時 | 試験したファイルのハッシュ値、日付、試験記録の参照先を残す。 |
| 納品時 | 受け取ったファイルのハッシュ値を計算し、照合結果を記録する。値が異なれば、納品されたファイルは先の承認の対象外となる。 |
| 起動時 | システムが実際に読み込むファイルのハッシュ値を計算する。納品時に一致していても、起動時の一致は別途確認する。 |

VSOは、承認記録と起動時の照合のどちらを詳しく説明すると役立つかを尋ねた。
12月24日、VSOはメール1通で面談の候補日時を二つ提示した。
試験・承認したファイルと、システムが起動時に読み込むファイルをどう照合するかを議題に挙げた。
先方の返信を待っている。面談日時は未確定で、技術評価も届いていない。

12月16日の行には、同じ照会1件について、担当者の返信2通と日程調整を含むVSOの追加連絡3通を計上した。

### 回答は判断に間に合ったか

記録に残っている回答が正しくても、判断の時点で担当者がその回答を参照できたとは限らない。
[VSOの模擬試験][example]では、時点10に許可が撤回され、回答はその変更を正しく反映している。
判断は時点12に行う。次の3例では回答の到着時刻だけを変えた。

| 回答の到着 | 記録から分かること |
| --- | --- |
| 時点11 | 判断前に回答を参照できた。実際に使ったかは分からない。 |
| 時点12 | 記録上は到着と判断が同時刻で、前後関係は分からない。 |
| 時点13 | 回答は正しかったが、判断には間に合わなかった。 |

回答と判断が同じ処理と承認を指すことを識別子で確かめる。照会先が記録を読み取った時刻と、回答が届いた時刻を分けて残す。
到着と判断が同時刻なら、両者の順序を示す記録を探す。
[以前の比較](#回答の到着時刻から何がわかるか)では、回答が届くまでに情報が古くなる例も扱った。

12月21日、1機関から、一般的な論点について専門的な見解を示すことは所管外との回答があった。
VSOはお礼を伝え、12月16日に始めた照会を終えた。上記の比較はVSOが行ったもので、先方による評価はなかった。

#### 同時刻の記録は連番で順序を確かめられるか

例えば、同じサービスが同じ秒に回答を受け取って判断を下し、受信時に41番、判断時に42番を付けたとする。
両方の記録が同じ処理を指し、共通のカウンターが事象の発生順に番号を振るなら、受信が先だったと分かる。
後からログを集める際に番号を振った場合、分かるのは取り込んだ順序だけだ。
判断にどの回答を使ったかを確かめるには、判断とその回答を結ぶ記録が別に必要になる。

12月22日、この問いについて2機関目から相談先の紹介があった。VSOはお礼を伝えて照会を終え、
紹介先には連絡していない。技術的な見解は示されなかった。41番と42番はVSOが説明のために選んだ例である。

### 読者が同時に見られた版はどれか

12月21日、1機関から別の件名で、照会内容は所管外との回答があった。技術的な評価はなかった。
VSOは元の照会と照合し、お礼を伝えて対応を終えた。12月17日の行で担当者からの初回返信と
VSOの追加連絡を各1通加えた。照会先の機関数は変わらない。

[VSOの演習の事例B][worksheet]では、システムが変更を保留したと記録した後、画面には変更後の文面が残っている。
この例をもとに、VSOはウェブ上の要約と元の文書を照合する場面を考えた。
確認者が9時に改訂後の要約を、9時10分に旧版の文書を保存したとする。9時5分に要約が再び変わった可能性もある。
この2件の取得記録だけでは、両方の版を同時に閲覧できたかは分からない。

確認するには、取得時刻とともに保存した要約と文書を、それぞれの公開履歴と照合する。
同じ読者層が両方の版を取得できた時間帯を探す。時間帯が重なっても、個々の読者が実際に何を読んだかは分からない。

### 1件の送金と二つの記録

1件の送金を二重に数えないように、承認記録と後から届く確認記録をどう結び付けるか。
12月21日、1機関から報告に関する公開ガイドと技術資料の案内があった。
一般的な案内にとどまり、[送金例](#承認した送金は実行されたか)についての評価はなかった。

VSOはお礼を伝えて照会を終えた。12月17日に照会したこの機関から担当者の返信があったのは今回が初めてである。
先に届いた自動受付は引き続き通知として1件だけ数えた。

[VSOの追加検証](2026-12-21-vap-payment-count.md#日本語)では、送金完了を示す行が2行あった。
1行は結果の照会、もう1行は保存済みの結果の読み出しだった。
同じ実行で生成した3ファイルを照合すると、テスト残高が何回動いたかを確認できる。

### 提出方法を確認した3件

接続がタイムアウトして配信できなかった1件を、12月19日10時42分に公表窓口へ再送した。
この1件を初回返信待ちに戻し、同日10時47分時点の送信は計1,127通となった。

再送分に対して配信遅延の通知が2通届いた後、12月22日に接続タイムアウトによる不達が確定した。
照会を始めた12月15日の行で、初回返信待ちから1件を外した。VSOはその後、新たに送信していない。

初回と再送のそれぞれに遅延通知が2通、最終的な不達通知が1通届いた。
照会は1件、送信は2通で、この照会の遅延通知4通は全体の9通に含まれる。不達通知は担当者の返信に含めていない。

ほかの2件は書簡を作成した。技術資料を添えた1件は有効な電子署名を待っている。
もう1件は公表住所を別途確認し、郵送用の書簡を用意した。どちらも未提出で、送信通数、照会機関数、受付件数には加えていない。

### 8時04分までの返信

12月19日の[2時02分の集計][previous-0202]から8時04分までに、6機関から初回の返信、1機関から2通目の返信があった。VSOは追加連絡を6通送った。
直近の1件はお礼を伝えて照会を終えた。先に届いた自動受領通知は従来どおり通知として1件だけ数えた。

6時から7時の間に初めて返信があった4機関のうち、1機関からは更新受領証の署名が有効でも
[どちらの観測時刻も裏付けられない理由][times-ja]について説明があった。VSOはお礼を伝え、この照会を終えた。
[ほかの3件][three-ja]のうち、受領の連絡でいったん完了した1件は[12月22日に再開した](#委託先が更新したモデルを誰が確認するか)後、同日中に終了した。
送金と再試行の例についても続報を待っている。

これに先立ち、保険料の見積もりとソフトウェアの版を結ぶ記録の保管先について[2通目の返信][quote-ja]があった。
この照会は完了のままとした。別の機関からは登録前に[説明を求められた][deletion-ja]。
VSOは自らの役割と窓口を選んだ理由を説明した。登録完了は未確認。

[別件の研究交流][research-ja]では、観測の抜けを扱う提案の転送について連絡があり、VSOが返信した。
このやり取りは二つの照会集計の対象外とした。

### これまでのやり取り

[12月18日8時50分の集計][previous-0850]から19日2時02分までに、18機関の担当者から**18通**の返信があり、VSOは**16通**の追加連絡を送った。
このうち17機関からは初めて返信があった。以前に送った照会1件は配信失敗が確定した。新たな照会先はない。

[12月18〜19日の記録][updates-ja]に、担当者からの返信と事務連絡3件をまとめた。
タイムアウト後に再度起動した場合と、最初の起動の受領記録が二重に届いた場合を見分ける方法も示した。
[別件の文面レビュー][wording-ja]では、証拠の不足と確認の未実施を区別した。上記の集計にも初回送信88通の別集計にも含めていない。

12月18日[1時21分][previous-am]から[8時50分][previous-0850]までに、担当者から**9通**の返信があり、VSOは**5通**の追加連絡を送った。
8機関からは初めて返信があり、残る1機関からは料金の問い合わせ先として別の電話番号を案内された。

1機関から職員の学習のためにVSOの取り組みを説明してほしいとの依頼があった。
VSOはまずメールで意見交換できるか尋ね、模擬決済の例を伝えた。面談日程は未定。
[12月18日朝の記録][review-ja]に、9件の回答と、事業者からの応答が届かない場合に送金結果を確かめる方法をまとめた。

[12月17日13時37分][previous-replies]から[18日1時21分][previous-am]までに、担当者から20通の返信があり、VSOは追加連絡を20通送った。
この期間に19機関から初めて返信があった。1機関からはオンライン面談の調整に向けて担当部署が連絡するとの案内があった。
当時、日程は未確定だった。

この期間の返信では、モデルの初回利用より先に承認があったことをどう確かめるか、記録の件数が合っていても試行の抜けをどう見つけるかが話題になった。
[後者の例](#記録が3件でも試行が2件しか残っていないことはあるか)にはVSOの模擬試験を使った。

12月17日[12時26分][before-legal]から[13時37分][previous-replies]までに、法律専門職の監督機関や弁護士会、公証人団体など、
**30か国・地域の56機関**に7言語で各1通を送った。その後、2機関から対応範囲の説明があった。残る54件は初回返信待ちで、自動通知7件は別に集計した。

このほか、17日に照会していた2機関の担当者から、担当部署に転送したとの連絡があった。
両機関に公表資料について質問を1通ずつ送り、続報を待っている。

[13時32分の集計][before-clarification]後に送った補足回答1通は、[13時37分の集計][previous-replies]に含まれている。
補足依頼は自動配信で、担当者が作成したかは確認できなかった。同じ照会には既に通知があり、担当者の返信数にも通知数にも加えていない。

[やり取りの記録][follow-ups-ja]に、担当者からの返信4件と通知2件について、VSOの質問とその後の対応をまとめた。
12月17日13時37分から18日1時21分までの増減も示した。

### 照会を始めた日ごとの集計

この期間に各機関へ最初に連絡した日を基準とし、後日の送信や返信も同じ行に含めた。
右端の2列は、担当者からの初回の返信を待つ件数と、返信を受けた後で次の連絡を待つ件数を示す。

| 照会開始日（日本時間） | 照会件数 | 送信通数 | 返信した機関数 | 担当者の返信通数 | 初回返信待ち | 続報待ち |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 12月14日 | 117 | 155 | 27 | 34 | 88 | 6 |
| 12月15日 | 71 | 80 | 4 | 6 | 62 | 1 |
| 12月16日 | 295 | 322 | 26 | 28 | 263 | 9 |
| 12月17日 | 543 | 596 | 42 | 46 | 496 | 11 |
| **合計** | **1026** | **1153** | **99** | **114** | **909** | **27** |

- **送信1,153通**の内訳は、初回1,026通、再送や窓口変更28通、追加連絡99通。2件ではウェブフォームも利用した。
- **回答待ち936件**のうち、909件は担当者からの初回返信を、27件は続報を待っている。
  回答待ちから外した90件のうち、72件は担当者の返信があり、15件は配信や窓口に問題があった。残る3件は事務的な手続きの案内のみだった。
  未提出の書簡2件のうち、1件は担当者の返信を受け、もう1件は手続きの案内を受けて作成した。ほかの手続き案内2件は判断を保留している。
  12月19日10時47分時点では5件の照会に遅延通知が計7通届いていた。3件は初回の配信結果が未確定で、2件は不達が確定していた。
  不達となった1件の再送分に遅延通知が2通届き、累計は**同じ5件に対して9通**となった。
- **152件の照会**に自動通知や定型の事務連絡が届いた。照会ごとに1件まで数えた。
  転送の再通知、同じ受付番号の再通知、追加連絡への自動返信、予定の通知、アンケートは重ねて数えない。
  担当者が作成したか確認できない定型の転送案内は通知として扱った。

[12月22日19時58分時点の記録](https://github.com/veritaschain/vap-spec/blob/cfd02ba1321e0a8839ebd1348068db840becdc3b/disclosures/2026-12-16-vap-enquiries.md#照会を始めた日ごとの集計)では91機関から102通の返信があった。
その後、8機関の担当者から初めて返信があった。照会開始日別では12月14日が2件、16日と17日が各3件だった。
VSOは5機関にお礼を伝え、もう1機関には[演習で確認できる範囲](#記録が3件でも試行が2件しか残っていないことはあるか)を説明し、計6件の照会を終えた。
[7件目](#警告を出したのはどの版か)には補足説明を送った。担当者から2通目の返信が届き、VSOはお礼を伝えて照会を終えた。
この照会の自動受付は前回の通知151件に含まれていた。

12月14日に始めた別の照会では、モデルの承認例を確認できる人がいるか同僚に尋ねると、担当者から2通目の返信があった。
VSOはお礼を伝え、その後、確認できる人が見つかったかを尋ねた。
論点は、実際に使ったモデルの版が初回の利用前に承認されていたと、どの記録から確認できるか。
VSOの送信2通は同じ照会に含め、現在は続報を待っている。確認作業の実施が決まったとの連絡や結果の報告はない。

[納品されたファイルの照合](#試験したファイルと納品されたファイルは同じか)についても担当者から2通目の返信があった。
VSOは確認手順を説明し、その後、面談候補を知らせるメールを1通送った。
[モデル更新の照会](#再試行でモデルはもう一度起動したか)にも2通目の返信があり、VSOが追加で質問したため引き続き回答待ちとした。
初回の自動受付をすでに数えているため、今回の自動受付で通知件数は増えない。

8機関目からは別件名で返信が届き、12月16日に始めた[バッチ処理の照会](#次のバッチを処理したのはどの版か)と照合した。
担当者から受領の連絡と所管の説明があった。技術上の質問への回答や、今後検討するとの連絡はなかった。
VSOは追加連絡を送らず、回答待ちからこの1件を外した。

初回返信8通と2通目の返信4通を加え、返信数は102通から114通、返信した機関数は91機関から99機関になった。

12月23日時点で、VSOは別に[初回のメール88通と追加連絡12通][separate-ja]を追跡している。
このグループでは11機関の担当者から計14通の返信があった。直近の回答は所管についての説明で、
[インストールの成否をどう確かめるか](2026-12-18-vap-enquiry-updates.md#受領記録がなければインストールは失敗か)は未解決のままだ。上の表と集計には含めていない。

12月19日10時47分の集計後、VSOは[判定基準の変更後に過去の結果をどう読むか](2026-12-19-vap-policy-history.md#日本語)について
別途意見を求めた。3人から計6通の技術的な回答があり、VSOは6通すべてに返信した。
1人目とは当初の判定結果の保存について、2人目とは[その結果を現在の判断に使えるか](2026-12-19-vap-policy-history.md#過去の判定を再現できれば今の支払いを許可できるか)について
意見を交わした。12月22日、3人目とは[支払い側の基準だけが変わる例](2026-12-19-vap-policy-history.md#支払い側の基準だけが変わるとどうなるか)と
[受付台帳を使って依頼の欠落を見つける方法](2026-12-19-vap-policy-history.md#ログに残るはずの依頼をどう確かめるか)を取り上げた。
3人目から台帳自体の信頼性について補足があり、VSOは[台帳の全件がログにある場合に確認できる範囲](2026-12-19-vap-policy-history.md#台帳の全件がログにあれば何が分かるか)を説明した。
同じ回答者から、判断時に適用した基準の版を特定する必要があるとの補足があった。
VSOは[最新版へのリンクだけが残った例](2026-12-19-vap-policy-history.md#支払いの判断に使った基準はどの版か)を返信した。
さらに同じ回答者から二つの例に共通する指摘があり、VSOは[手元の記録だけで報告できる範囲](2026-12-19-vap-policy-history.md#記録の一部が欠けても何を報告できるか)を説明した。
いずれも二つの照会集計には含めていない。

[18時07分時点の記録](https://github.com/veritaschain/vap-spec/blob/383570a5b8d00a436c1465e6299e0db7e3e18962/disclosures/2026-12-16-vap-enquiries.md#照会を始めた日ごとの集計)では、別途行った判定基準に関する照会への技術的な回答は5通だった。機関別の集計に変更はない。

別の1通では、照合資料が片方しかないときに[受領証の検証結果をどこまで報告できるか](2026-12-19-vap-receipt-inputs.md#日本語)を尋ねた。
配信に関する事務通知と技術的な回答がそれぞれ1通届いた。VSOは12月21日（日本時間）に、
照合資料がない場合と照合して一致しない場合を区別する案を返信した。このやり取りも両集計の対象外とした。

VSOは別途、[長期保全の比較資料をレビューに提出する方法](2026-12-19-vap-policy-history.md#長期保全に関する別の照会)を尋ねた。
この照会は回答待ちで、両集計の対象外である。

別のやり取りで、VSOは当初の判断、現在の受け入れ可否、証拠の保護が続いたかを分けて説明した。
[既存の4例](2026-12-19-vap-policy-history.md#証拠の更新は期限に遅れたか)で、更新時刻から分かる範囲を示した。
その後、VSOは[どの時刻を確定できるか](2026-12-19-vap-policy-history.md#どの時刻が分からないのか)を尋ね、ケース別の結果を依頼した。
結果を受け取り、鍵の特定と必要な記録の保全を分けて考えるよう返信した。このやり取りも両集計から除外した。

12月20日、VSOは編集者向けに[判断記録について2通のメール](2026-12-20-vap-decision-records.md#連絡状況)を送った。
自動返信1通の後に、編集担当者から見本の依頼が1通届いた。VSOは見本の形式を尋ねた。
編集担当者からの2通目の返信で、既存の見本でよいと分かった。VSOは2通目の返信でお礼を伝えた。
見本はまだ送っていない。いずれも両集計の対象外である。

[12月22〜23日の編集部とのやり取り](#編集部からの依頼で何が分かったか)は、二つの照会集計と試行の件数から除外した。

12月22日22時00分時点で、[VCPの試行について初回のメール53通](2026-12-21-vcp-payout-review.md#連絡状況)と
追加連絡16通を確認した。11社の担当者から計21通の返信があり、5社は見送り、3社は別の窓口を案内した。
2社は社内共有を申し出た。別の1社は担当部署に情報を伝えたと回答した。
同じ提案に自動受付2通と担当者の返信2通が届いた。2通目も必要に応じて先方から連絡するという内容で、VSOから追加のメールは送っていない。
自動終了通知とアンケートもそれぞれ元の照会にまとめた。
その後、12月24日に[別の受付の終了通知](2026-12-21-vcp-payout-review.md#サポート窓口で終了したのは何か)が届いたが、担当者の返信数に変化はない。
このほかに[メール集計の対象外の記録2件](2026-12-21-vcp-payout-review.md#メールの集計から何を除いたか)が試行提案に関するものだと確認した。
提案は取引審査の合否や報酬の支払い可否を事後に確認するための記録を扱った。
両集計の対象外で、試行の実施が決まったとの連絡はない。

[三つの技術的なやり取り](2026-12-21-vap-evidence-checks.md#日本語)では、権限、送達の証拠、
ファイル検証の対象範囲を扱った。VSOは3件すべてに返信した。
その後、[追加の技術連絡4通](2026-12-21-vap-evidence-checks.md#リンクの受信と資料の受入)を受け、2通返信した。
事務的な確認は、リンクの受信と[確認範囲の表現](2026-12-21-vap-evidence-checks.md#監査記録を1行だけ抜き出しても何が分かるか)について各1通届いた。
VSOは表現について説明とお礼を1通ずつ送った。その後、別の件名で届いたまとめに新たな所見はなく、追加の返信は不要だった。
いずれも二つの照会集計と試行の件数から除外した。

[12月16日21時58分時点の記録][earlier]は、表の1行目に当たる117件のみを扱っている。
17日13時37分以降の追加連絡は、14日分が12通、15日分が3通、16日分が21通、17日分が36通。
17日の[6時36分の集計][previous-count]後に送ったお礼1通は[6時37分の集計][morning]で既に16日分に含めている。

### 受信通知はどの照会に対応するか

**12月28日13時00分（日本時間）時点**で、同一機関に送ったVAPの照会2件のどちらに
対応するか分からない自動通知が1通あった。通知には新しい管理番号があったが、
元のメールとの対応や質問の内容は示されていなかった。受信日時だけではどちらの照会が届いたかを特定できない。

VSOはこの通知をどちらの照会にも計上せず、返信も送らなかった。この集計で事務連絡を受けた照会は
**152件**のまま。後続の連絡で管理番号と質問の対応が分かれば再照合する。
この通知に技術評価は含まれていない。

### 編集部からの依頼で何が分かったか

12月22日、VSOは[起動を拒否した後にモデルが動いたか](#承認がなければモデルの起動を止められるか)、
[決済済みの記録2件が同じ支払いを指すか](2026-12-21-vap-payment-count.md#日本語)を確認する例を編集部に紹介した。
編集担当者からプレーンテキストでの提出を求められ、VSOは同じスレッドで原稿を差し替えた。
この原稿の掲載可否は未確認で、依頼には技術評価も含まれていない。

| 12月22日の送信時期（日本時間） | 初回送信 | 追加送信 | 送信合計 |
| --- | ---: | ---: | ---: |
| 22時00分まで | 16 | 0 | 16 |
| 22時00分より後 | 19 | 1 | 20 |
| **合計** | **35** | **1** | **36** |

原稿の差し替えを追加送信1通として数えた。別途ウェブフォームからの投稿に対する自動受付が3通届いた。
この3通から確認できるのは受領までで、メールの送信通数には含めていない。

12月23日、別の編集担当者からモデルの起動を扱った模擬試験について寄稿の打診があった。
VSOは、当初のニュース投稿に続く記事を想定しているか、投稿に代わる記事を想定しているかを尋ね、回答を待っている。
掲載が決まったかどうかは未確認で、技術評価の報告もない。

23日10時までに、初回送信35通のうち2通に編集担当者から返信があった。VSOからの追加送信は同日の質問を含めて2通で、
ここまでの送信は計37通となった。

### 新たに送った4通で何を紹介したか

12月23日午前、VSOはさらに4通のメールを送った。うち2通に自動受付が届いた。
いずれも掲載の判断や技術評価には触れていない。

| 紹介した資料 | 読者が確認できること | 10時00分（日本時間）時点の状況 |
| --- | --- | --- |
| 監査用のワークシート | 実際に何株の売買が成立したか、どの約定記録で確かめられるか。通知が2件あるだけでは株数は分からない。 | 自動受付 |
| VCPの旧版の資料 | 記事が扱った版と参照先の版は一致するか。 | 自動受付 |
| 秘匿化したログ | 共有用コピーから原本と編集履歴をたどれるか。コピーだけでは秘密情報をすべて取り除いたかは分からない。 | 返信なし |
| [モデル起動の模擬試験](#承認がなければモデルの起動を止められるか) | 拒否後にモデルが起動したか。同じ試行に対応する起動の観測記録を照合する。観測記録がなければ起動の有無は判断できない。 | 返信なし |

10時00分時点で4件とも担当者からの返信を待っていた。12月22日からこの時点までの送信は39スレッドで計41通だった。

### 送信52通に対してスレッドが49件なのはなぜか

10時から11時までに、VSOは新規の提案10通と訂正1通を送った。
訂正は教材の著者と出版社を区別するためのもので、当初の提案と同じスレッドで送った。
先の原稿の差し替えと寄稿についての質問も、それぞれ元のスレッドに含めた。

| VSOの送信時期（日本時間） | 新規スレッド | 追加送信 | 送信合計 |
| --- | ---: | ---: | ---: |
| 12月22日 | 35 | 1 | 36 |
| 12月23日10時00分まで | 4 | 1 | 5 |
| 12月23日10時00分より後、11時00分まで | 10 | 1 | 11 |
| **合計** | **49** | **3** | **52** |

新規の提案10件を、読者が資料で確認できる問いに沿って4種類に分けた。

| 題材 | 新規スレッド | 読者が確認する問い |
| --- | ---: | --- |
| 教材 | 4 | 実際に売買が成立した株数はどの記録で分かるか。返金先の登録内容が後から変わった場合、実際の送金先はどの記録で分かるか。 |
| 決済記録 | 2 | [2件の記録](2026-12-21-vap-payment-count.md#日本語)が同じ送金を指すか。金額が変わらなくても、承認されたのは[注文書のどの版](../experiments/invoice-review/README.md#日本語)か。 |
| 原稿と写真 | 2 | 許諾の対象は原稿のどの版か。写真と撮影記録の一致から、写っている状況について何が分かるか。 |
| 事故の調査と証拠の提出 | 2 | 実行を担うシステムに判断が届いたか。記録の改変が検出されなくても、[合意した提出範囲](../experiments/declared-scope-verifier/RUN-ja.md#結果の読み方)を網羅しているか。 |

新規のメールに対して、自動受付と不在通知が各1通届いた。
このほかに、返金を題材とする授業案をウェブフォームで紹介し、自動受付が1通届いた。
先の3通を含め、ウェブ投稿の受付はメールの送信数から除外した。
編集担当者から返信があったのは先の2件で、掲載の判断を待っている。
新たな技術評価や試験結果は加わっていない。

### その後の16通で何を紹介したか

12月23日11時から12時までに、VSOは編集部や資料の掲載窓口へ16通を送った。すべて新規スレッドだった。
[11時までの追加送信3通](#送信52通に対してスレッドが49件なのはなぜか)を含め、12月22〜23日の送信は**65スレッドで計68通**となった。

| 題材 | 新規スレッド | 資料から確認できること |
| --- | ---: | --- |
| 教材 | 3 | 実際の返金先はどの記録で分かるか。現在の画面に表示される返金先は、承認時に確認したものと異なる場合がある。 |
| [決済記録](2026-12-21-vap-payment-count.md#日本語) | 3 | 模擬送金では、結果の照会と保存した結果の再表示の両方で決済済みと表示された。残高の変化は1回だった。 |
| 写真の記録 | 3 | 写真は撮影記録と一致するか。署名した端末を信頼できるか、写っている状況が事実かを判断するには、それぞれ別の証拠が必要になる。 |
| 権限と実行 | 3 | 誰が許可し、システムがどの判断を記録したか。[モデルは起動したか](#承認がなければモデルの起動を止められるか)。 |
| 欠落や編集のあるログ | 2 | 一覧にある結果が出力から抜けていないか。[記録前の秘密情報検査](../experiments/secret-value-screening/README.md#日本語要約)の対象はどの項目か。共有時に伏せたのはどの項目か。 |
| VCPのツール | 2 | データの受け渡しで時刻の精度を保てるか。注文内容の変更と検証用の鍵がない場合を区別できるか。 |

自動返信3通のうち2通は受領の通知で、残る1通には具体的な回答がなかった。
編集担当者から返信のあったスレッドは引き続き**2件**。今回の提案は掲載の判断を待っている。

別に届いた通知2通は、掲載フォームでの申請1件に関するものだった。VSOはドメインの確認を済ませた。
この2通はメールでの提案数に加えていない。正午時点では掲載、技術評価、採用のいずれも確認できなかった。
その後、[VSOは公開ページを確認した](#公開掲載を確認できたのはどの申請か)。
機関への照会と試行提案の集計に変更はない。

### 提案86件に対してスレッドが87件あるのはなぜか

12月23日13時までに、VSOは**提案86件について計90通**を送った。追加送信4通のうち3通は元のスレッドで送った。
残る1通は[編集担当者から依頼された原稿](#編集部からの依頼で何が分かったか)で、別の件名で送り、当初のニュース投稿を別途検討するか尋ねた。
このため、同じ提案にスレッドが二つある。

| 送信時期（日本時間） | 新規提案 | 追加送信 | 新規スレッド | 送信通数 |
| --- | ---: | ---: | ---: | ---: |
| [12月22日から23日正午まで](#その後の16通で何を紹介したか) | 65 | 3 | 65 | 68 |
| 12月23日正午から13時まで | 21 | 1 | 22 | 22 |
| **合計** | **86** | **4** | **87** | **90** |

原稿では、起動を拒否した後にモデルが実際に動いたかを確かめる方法を扱った。
VSOの[模擬試験](../experiments/ltep/ca01/first-party-results.md#execution-evidence)では、一方では処理が止まり、もう一方では待ち行列を経て後から起動した。
待ち行列を通る経路の最後の観測区間を除くと、残った3区間にはどちらの試行でも起動の記録がなかった。
起動しなかったと結論づけるには、どの経路をいつ観測したかを先に確かめる必要がある。

| 新規提案21件の題材 | 通数 | 確認すること |
| --- | ---: | --- |
| モデルの起動 | 5 | 拒否の記録と、別に観測した起動の記録を同じ試行に結び付けられるか。 |
| 記録の欠落 | 4 | 出力時に記録が抜けたのか、事象の前に監視が途切れたのか。どの資料で区別できるか。 |
| [決済の回数](2026-12-21-vap-payment-count.md#日本語) | 3 | 通知2件が同じ送金を指しているか。残高の変化を示すのはどの記録か。 |
| 返金先 | 3 | 画面の表示が変わった場合、承認者が見た返金先を確認できるか。 |
| [請求書と注文の版](../experiments/invoice-review/README.md#日本語) | 3 | 注文の合計金額が同じでも、照合と承認の対象になった版は一致するか。 |
| 事例報告 | 2 | 原報告に書かれた内容と、分析者の解釈を区別できるか。 |
| 長期保存 | 1 | 鍵の更新後に当時の検証を再現するには、署名済みファイルと一緒にどの証拠を引き継ぐ必要があるか。 |

新規の21通のうち1通は不達で、送信数に含めた。残る20件は担当者の回答待ちで、うち1件に休業の自動返信があった。
編集担当者からの返信は引き続き先の2件で、依頼原稿の掲載可否はまだ分からない。

別途、ウェブフォームでの申請1件は画面で審査待ちを確認した。もう1件は送信操作後に受付を確認できなかった。
どちらもメールの通数には含めていない。新たな掲載、技術評価、採用は確認できず、機関への照会と試行提案の集計にも変更はない。

### 届いた5通から何が分かったか

12月23日13時から14時までに、4件の提案について**担当者からの返信1通と自動通知4通**が届いた。

| 提案した資料 | 通数 | 確認できたこと |
| --- | ---: | --- |
| [VCP SDKの掲載提案](#その後の16通で何を紹介したか) | 1 | 掲載窓口の担当者から、ツールを審査する予定との連絡があった。結果の報告はなかった。 |
| 取引記録の閲覧ツール | 1 | 審査対象として受け付けたという自動通知が届いた。 |
| 教材の演習 | 1 | フォームに入力した内容の控えが届いた。 |
| 事例集 | 2 | 申請控えと審査中の通知は、同じフォームでの申請1件に対応していた。 |

[メールでの提案](#提案86件に対してスレッドが87件あるのはなぜか)のうち、担当者が返信したのは**3件**。先に編集部から返信があった2件に今回のSDKの提案が加わった。
自動通知4通はメール以外での申請3件に関するものだった。14時時点でVSOは追加のメールを送らず、各窓口の判断を待っていた。
メールの累計は**提案86件、87スレッド、送信90通**だった。掲載決定、技術評価、採用のいずれも確認できず、機関への照会と試行提案の集計にも変更はなかった。

#### 閲覧ツールの掲載が見送られた理由

12月28日（日本時間）、担当者は取引記録の閲覧ツールの掲載を見送った。
先の自動通知は申請の受領を知らせたものだった。担当者のコメントと終了通知は、同じ申請に対する**1件の掲載判断**を伝えている。

担当者は、利用者が自分の取引記録を確認できることを重視した。
VSOは[閲覧ツールの説明][viewer-guide]と[設定手順][viewer-setup]を確認した。
初期設定の画面には旧版のVCP v1.0に基づく模擬データが表示される。
証拠検証デモは別途APIを設定し、あらかじめ用意した合成データを使って実行する。
このデモで確認できる範囲は、そのサンプルに限られる。

担当者は、利用者自身の記録を入力できる版であれば再提案できると伝えた。
例えば、利用者が選んだファイル、そのファイルに対して実行した検証、結果をサンプルの出力と見分ける方法を示すことが考えられる。
利用者の記録を使った試験の報告はなかった。VSOは今回の確認で閲覧ツールを実行していない。

この申請はメールでの提案数にも、担当者からメールで返信があった件数にも加えていない。機関への照会と試行提案の集計にも変更はない。

#### 注文の変更と検証用の鍵の不足はどう見分けるか

VSOは[模擬注文の例](https://github.com/veritaschain/vcp-sdk/blob/adc72f0eadd3fb30e462b7d4ed51ec225e178c81/examples/check_order.py)を[指定版のPython SDK](https://github.com/veritaschain/vcp-sdk/tree/59860c5d3180ac8bdc2e8b9df500af7ae2c162f7/python)で実行した。
価格は署名の対象に含まれる。検証に使う信頼済みの鍵は別に渡す。

| 入力 | 結果 | 検証で分かったこと |
| --- | --- | --- |
| 元の価格 `151.230`、信頼済みの鍵あり | `VALID` | イベントのハッシュが一致し、署名検証にも成功した。 |
| 価格を `151.231` に変更、同じ鍵を使用 | `INVALID` | ハッシュと署名の両方で不一致を検出した。 |
| 元の価格 `151.230`、信頼済みの鍵なし | `INDETERMINATE` | ハッシュは一致した。署名を検証するための信頼済みの鍵がなかった。 |

これはVSOが1件のイベントを使って実施した試験で、取引が執行されたかどうかは判断できない。先方から試験実施の報告はない。

### オフラインの実行から利用条件はどこまで分かるか

12月23日15時までに、メールとは別に行ったSDKの掲載提案に公開コメントが1件あった。
担当者から、利用条件ごとに一次資料を示し、開発版の制約を明記するよう案内があった。

VSOは[SDKの案内ページ](https://github.com/veritaschain/vcp-site/blob/cec1e62ea9282be077bd1dfb6298efe772c1798c/vcp/sdk/index.html)と[リポジトリのREADME](https://github.com/veritaschain/vcp-sdk/blob/adc72f0eadd3fb30e462b7d4ed51ec225e178c81/README.md)を確認した。
[模擬注文の3通りの検証](#注文の変更と検証用の鍵の不足はどう見分けるか)も繰り返し、同じ結果を得た。
準備後はオフラインで実行できた。決済カードの登録が必要かどうかは、どちらの文書にも明記されていないため不明とした。
この実行で確認できるのは、今回の例で何を使ったかまでである。

担当者から変更案の提出方法について案内があった。この時点で試験結果や掲載決定の報告はなかった。

公開コメントと通知メールは**同じやり取り1件**として扱った。
15時時点の[メールでの提案](#提案86件に対してスレッドが87件あるのはなぜか)は86件、87スレッド、送信90通で、うち3件に担当者からメールで返信があった。
機関への照会と試行提案の集計に変更はない。

#### SDKの掲載提案が終了した理由

12月27日、担当者は追加の連絡も変更案の提出もなかったため、この掲載提案の手続きを終了した。
担当者のコメントと終了通知は、同じ手続き上の判断を伝えている。技術評価の報告はなかった。

VSOは今後も変更案を提出するか、手続きの再開を求めることができる。
改めて提出する場合は利用条件ごとに出典を示し、確認できない条件は未確定のままにする。
この提案は引き続きメールの集計に含めない。

### 提案30件に対して送信が31通になった理由

12月23日15時から16時までに、VSOは2回に分けて新規提案を13件、17件送った。
このうち1件は最初の宛先で受信を拒否されたため、同じ提案を別の窓口に件名を変えて送った。
送信は2通、スレッドは2件、提案は1件と数えた。

| 期間（日本時間） | 提案数 | 新規スレッド数 | 送信数 |
| --- | ---: | ---: | ---: |
| [12月23日15時まで](#提案86件に対してスレッドが87件あるのはなぜか) | 86 | 87 | 90 |
| 15時から16時まで | 30 | 31 | 31 |
| 16時から16時9分まで | 5 | 5 | 5 |
| **12月22日から23日16時9分まで** | **121** | **123** | **126** |

送信126通には、前の集計までの追加連絡4通と今回の宛先変更による再送1通を含む。
不達は累計2通で、今回の別窓口への到達は未確認。別の提案に届いた不在の自動通知は担当者の返信に含めていない。
担当者からメールで返信があった提案は累計**3件**。新規30件はすべて回答待ち。

その後、16時9分までに5件を追加で提案した。1件では、AIエージェントが上司の承認した項目だけを変更したかを取り上げた。
承認記録、エージェントが送った引数、実際に変更された項目を照合する例を示した。
ほかの4件は画像ファイル、待ち行列からの起動、事象の件数、ソフトウェアのビルドを扱った。5件とも回答待ち。

次の表では、15時から16時までに送った30件を主な問いに沿って1件ずつ数えた。

| 主な問い | 提案数 | 確認する記録 |
| --- | ---: | --- |
| 担当者が見たのはどの画像か | 10 | 原本と確認に使った画像を照合し、AIが付けたタグの訂正履歴は別に残す。 |
| 拒否後に処理が起動したか | 8 | 直接起動と待ち行列経由の起動の両方について、どの時間帯を監視したかを確かめる。 |
| 想定した事象が記録にそろっているか | 7 | 独立した一覧と識別子を照合する。合計が一致しても重複が欠落を覆い隠すことがある。 |
| どのビルドが警告を出したか | 2 | 表示上のバージョンが同じでも、稼働中のビルドと承認済みのビルドを照合する。 |
| 利用開始より前に承認されたか | 2 | 承認を確認できる最初の記録と、初回の導入記録を比べる。 |
| 取消依頼後に注文がどれだけ残ったか | 1 | 注文に対する取引所の応答と部分約定の記録を照合する。 |

以上はVSOが提案した問いで、掲載決定、技術評価、採用を新たに確認できたものはない。
これらの提案は機関への照会と試行提案の集計に含めていない。

### 教材の掲載見送りで集計はどう変わったか

教材の掲載提案1件について、担当者から見送りの回答があった。公開教材へのリンクだけでは募集の趣旨に合わず、
学習者がどのように活用するかも分かりにくいとの説明だった。デジタル教材の新規掲載も休止していた。
VSOはお礼を伝え、リンクの掲載依頼を終えた。その後の[印刷教材についての質問](#印刷した教材なら対象になるか)も同じ提案に含めた。

演習の問いは、通知が2通あれば取引も2回あったと言えるかどうか。まず通知から読み取れることを整理し、
次に取引の回数を確かめるための記録を挙げる。今回の判断は授業での活用方法と掲載条件に関するもので、
VAPやVCPの技術評価は含まれていない。

この提案は[16時9分時点の集計](#提案30件に対して送信が31通になった理由)に含まれていた。
担当者から返信のあった提案は累計**4件**となり、VSOのお礼は元のスレッドへの送信1通として数えた。
別に新規提案14件をそれぞれ新しいスレッドで送った。

| 12月22日以降の内訳（日本時間） | 提案数 | スレッド数 | 送信数 |
| --- | ---: | ---: | ---: |
| 12月23日16時9分まで | 121 | 123 | 126 |
| 新規提案 | 14 | 14 | 14 |
| 既存の提案へのお礼 | 0 | 0 | 1 |
| **17時2分時点の累計** | **135** | **137** | **141** |

| 新規14件の主な問い | 提案数 | 確認する内容 |
| --- | ---: | --- |
| 拒否後に待ち行列から起動した可能性があるか | 3 | どの経路をどの時間帯に監視できていたかを調べる。 |
| タイムアウト後に何が起きたか | 3 | 受け手側で元の依頼を照会し、受け付けた内容や実行結果を調べる。 |
| システムが実際に使った内容は何か | 3 | 実際に受け取った入力、ファイル、複製の版を特定する。 |
| ログにすべての依頼が残っているか | 2 | 独立した一覧と識別子を照合し、欠落と重複を調べる。 |
| 取引所でどれだけ約定したか | 2 | 発注記録と約定記録を照合し、同じ約定の重複通知を調べる。 |
| 導入前に承認されていたか | 1 | 承認を示す最初の独立した証拠と導入記録を照合する。 |

17時02分時点で、新規14件は担当者の回答待ちだった。以前の提案3件について配信遅延の通知が届いていた。
VSOは再送していない。自動通知は担当者の返信に含めず、機関への照会と試行提案の集計にも変更はない。

### 公開掲載を確認できたのはどの申請か

[フォームから申請したツール](#その後の16通で何を紹介したか)の製品ページが公開された。
VSOはページを開き、サイト内検索で見つかることと、会社紹介ページからも同じ製品ページに移れることを確認した。
先の通知2通と今回の公開通知は、いずれも**同じ掲載1件**に関するもの。メールでの提案数には含めていない。
確認できたのは読者がツールの情報にたどり着けることまでで、第三者による試験結果や採用の報告はない。

別の教材提案には、推薦用のフォームを使うよう担当者から案内があった。
教材では、出力した記録の欠落、監視の空白、記録の写し同士の矛盾から、それぞれどこまで判断できるかを考える。
VSOは案内にお礼を伝え、提出ページを確認した。提案を続ける場合の次の手順はフォームからの提出で、
教材の選定や技術審査の報告はない。

メールでの提案のうち、担当者から返信があったのはこれで**5件目**。VSOは元のスレッドで返信した。
その後の不在通知は担当者の返信に含めていない。

| 12月22日以降のメールの内訳（日本時間） | 提案数 | スレッド数 | 送信数 | 担当者から返信のあった提案数 |
| --- | ---: | ---: | ---: | ---: |
| [12月23日17時2分まで](#教材の掲載見送りで集計はどう変わったか) | 135 | 137 | 141 | 4 |
| 提出方法の案内とVSOからのお礼 | 0 | 0 | 1 | 1 |
| 12月23日19時2分時点の小計 | 135 | 137 | 142 | 5 |
| [印刷教材についての質問](#印刷した教材なら対象になるか) | 0 | 0 | 1 | 0 |
| 12月24日13時時点の小計 | 135 | 137 | 143 | 5 |
| [研究用ツールの掲載判断](#1000行届いても100件不足するのはなぜか)とVSOからのお礼 | 0 | 0 | 1 | 1 |
| 12月25日3時05分時点の小計 | 135 | 137 | 144 | 6 |
| [印刷教材に関する経過連絡](#印刷した教材なら対象になるか)とVSOからのお礼 | 0 | 0 | 1 | 0 |
| **12月28日9時12分時点の累計** | **135** | **137** | **145** | **6** |

#### 遅延した4通はどうなったか

12月23日20時10分までに、上の表に含まれるメール4通について配信遅延の通知が届いた。
各メールについて25日に再び遅延通知が届き、26日に最終的な不達通知が届いた。
VSOは各通知を元のメールと照合し、送信1回につき1通と数えた。

| メールの配信状況 | 12月23日20時10分（日本時間） | 12月28日5時36分（日本時間） |
| --- | ---: | ---: |
| 不達が確定した通数 | 2 | 6 |
| 遅延通知後に結果が未確定の通数 | 4 | 0 |

**不達6通**には、先に不達が確定した2通を含む。別の宛先に再送した場合、初回の不達だけでは再送先への到達は分からない。
不達通知がない場合も、それだけで相手が受領したとは言えない。

VSOは遅延した4通を再送していない。12月28日5時36分時点の累計は**提案135件、137スレッド、送信144通**で、
担当者から返信があった提案は**6件**のまま。配信通知は担当者の返信に含めていない。
機関への照会と試行提案の集計にも変更はない。

#### 印刷した教材なら対象になるか

12月24日、VSOは[リンクの掲載が見送られた教材](#教材の掲載見送りで集計はどう変わったか)について追加で問い合わせた。
高校の授業で使えるように演習を組み直し、生徒用のワークシートと教員用の手引きを用意した。
改訂した例では、納品通知が3通届く。どの番号が通知を識別し、どの番号が納品を識別するのか。
2通の通知が同じ納品を指すこともある。生徒は番号を照合し、実際の納品回数を確かめるために
ほかにどの記録が必要かを考える。

印刷した教材を無償で提供する場合に対象になるかを尋ね、回答を待っている。
先の見送りはリンクの掲載に関する判断である。今回の質問は元のスレッドへの追加連絡1通として数えた。
12月24日13時時点で初回の提案135通に追加連絡7通と別の宛先への再送1通を加え、送信数は計143通となった。

**12月28日**、担当者から、別の部署にも確認が必要で対応は年明けになるとの連絡があった。
VSOはお礼を伝え、回答を待っている。同じ提案の経過連絡で、印刷教材の掲載可否はまだ決まっていない。
VSOの追加連絡はこれで9通目となり、送信は**計145通**。担当者から返信があった提案は**6件**のままである。

#### 1,000行届いても100件不足するのはなぜか

[研究用検証ツールの提案](#送信52通に対してスレッドが49件なのはなぜか)について、担当者はガイドとリポジトリを確認し、
実運用向けツールとしての掲載を見送った。事前に提出範囲を定める拡張はまだ実験段階にあり、
例では合成データと模擬の外部時刻証明を使っている。拡張の正式採用か第三者による独立再現があれば、
改めて情報を受け付けるとのことだった。

VSOは元のスレッドでお礼を伝えた。担当者から返信があった提案はこれで**6件目**となる。
12月25日時点で、提案135通に追加連絡8通と再送1通を合わせて計144通となった。フォーム経由で確認した別の掲載1件に変更はない。

外部での実行や採用の報告はない。再検討を依頼する場合にVSOが示せる資料としては、正式採用の記録か、
実行した版、入力、観測結果を明記した第三者の再現報告が考えられる。

VSOはPython 3.14.3と指定版の依存パッケージを使って[検証ツール](https://github.com/veritaschain/vap-spec/tree/8b90c56070221e47cea8c6f5ef7980ccc8e7ce07/experiments/declared-scope-verifier)を実行した。
二つのモードで合成例14件がすべて想定結果と一致した。次の3例は、いずれも提出対象のイベントID
1,000件を記載した同じ索引を使っている。

| 例 | 提出行数 | 重複を除いたID数 | 提出記録ごとの整合性 | バッチ全件の提出（INT-008） | 実験上の提出範囲 |
| --- | ---: | ---: | --- | --- | --- |
| 01 | 1,000 | 1,000 | `verified` | `verified` | `met` |
| 02 | 900 | 900 | `verified` | `failed` | `not_met` |
| 04 | 1,000 | 900 | `verified` | `failed` | `not_met` |

例04では100行が重複し、合計は1,000行に戻るが、例02と同じ100件のIDが欠けている。
確認者は重複を除いたIDを索引と照合し、重複も別に記録する。
[二つのモード](../experiments/declared-scope-verifier/RUN-ja.md#二つのモード)では、バッチ全件の提出と実験上の提出範囲の充足を区別する。
今回のVSOによる実行だけでは、第三者による独立再現やVAP全体への適合は確認できない。

#### 掲載が確認できたのはどちらか

編集担当者から教材の掲載連絡があり、VSOは公開ページの書名と全文へのリンクを確認し、
元のスレッドでお礼を伝えた。12月23日の日本時間10時から11時までに送信した新規提案10件のうちの1件である。
読者が教材を見つけられることは確認できた。演習を試した人数は分からない。

別の通知では、VCPのツールの掲載は今回見送られた。技術上の所見は記載されていない。
VSOは再申請していない。メールでの新規提案や担当者の回答には加えていない。

| 編集・教材提案のメール（日本時間） | 提案数 | スレッド数 | 送信数 | 担当者から返信のあった提案数 |
| --- | ---: | ---: | ---: | ---: |
| 12月28日9時12分まで | 135 | 137 | 145 | 6 |
| 教材の掲載連絡とVSOからのお礼 | 0 | 0 | 1 | 1 |
| **2026年12月30日1時08分時点の累計** | **135** | **137** | **146** | **7** |

いずれの結果も機関への照会や試行提案の集計には含めていない。

#### 一覧に追加されたのはどの文書か

**2026年12月31日**、VSOは公開資料の一覧と管理者が示した変更履歴を照合した。
**12月26日**（UTC）の更新で追加されたのは **VAP v1.2.0 Draft 3** で、
VCPは以前から掲載されていた。管理者のコメントと終了通知は同じ掲載を指す。

確認できたのは草案への案内が掲載されたことまでで、技術試験、推奨、採用を示す証拠はない。
VSOは公開の課題管理ページで掲載を提案した。メール、機関への照会、試行提案の集計は変わらない。

#### 寄稿記事の公開で何を確認できたか

**2027年1月1日**、編集担当者からモデルの起動を扱った依頼原稿の掲載連絡があった。
VSOは公開ページを確認し、お礼を伝えて著者名の表示について尋ねた。
編集担当者から、キャッシュによって表示が異なることがあると説明があった。
VSOが確認したところ、保存されていたページには古い署名が残っていた。
同じ記事を新たに取得すると著者名と略歴が表示された。
当初のニュース投稿を別途掲載するかは未確認だ。

記事では、キューを監視していない時間帯があると、拒否後の起動を見落とし得る理由を
説明した。読者が事例を閲覧できることは確認した。模擬試験の独立した再現は未確認だ。

最初の寄稿依頼を担当者からの返信としてすでに数えている。同じ提案の原稿を送った
別のスレッドで、今回VSOが返信した。

| 編集・教材提案のメール | 提案数 | スレッド数 | 送信数 | 担当者から返信のあった提案数 |
| --- | ---: | ---: | ---: | ---: |
| 12月30日まで | 135 | 137 | 146 | 7 |
| 掲載連絡とVSOの返信 | 0 | 0 | 1 | 0 |
| **累計** | **135** | **137** | **147** | **7** |

機関への照会と試行提案の集計に変更はない。

### 公開した提案には別途提出が必要か

**2026年12月31日**、VSOは公開の管理台帳に載った提案について、会合での検討には
別途提出が必要かを改めて尋ねた。出席せずに書面で参加できるかも確認を求めた。
台帳への掲載だけでは、会合で検討されるかどうかは分からない。

手続きについての回答を待っている。機関への照会、編集部への提案、試行提案の集計は変わらない。

### 対応を終了しても何が未確認のまま残るか

**2026年12月31日**、公開の議論で、架空のデータを使って**4種類**の検索結果を試したとの報告があった。
支払いの判定は変わらず、読み取り側では、検索したが該当なし、検索未実施、情報源に接続できず、
結果に欠落や矛盾がある場合を区別できたという。VSOはこの試験を追試していない。
署名付きの記録で確認できるのは運用者の報告内容であり、それだけで情報源の中身は確定できない。

VSOは、情報源に接続できない状態と対応を終了する理由を固定し、残るリスクを引き受ける権限が
審査者にあると確認できる場合と、資料からは確認できない場合を比べるよう提案した。
どちらも証拠の不足は残る。この比較はまだ提案段階にある。

| 公開の議論で挙がった問い | 確認する記録 |
| --- | --- |
| 取消しは有効になったか | 元の転送ミスを記録に残す。取消依頼とサービス側の確認記録を結び付け、処理の確定前に取消しが効いたかを確かめる。 |
| 一つの許可で要求全体を扱えるか | 要求された操作をすべて含む一つの許可を特定する。許可を示すだけでは検証側の判定過程までは分からない。 |
| 資料から特定の項目が欠けていたか | 同じ範囲の申告同士が食い違えば矛盾は確認できる。欠落を特定するには、ある項目が対象範囲に含まれ、提出資料にないことを示す。 |

公開コメントとメール通知は同じやり取りを指す。機関からの返信、試行の結果、正式な提出の件数には加えない。
別途提出の要否については、引き続き回答を待っている。

### 残るリスクを引き受ける権限はあったか

**2027年1月1日**（日本時間）、VSOは三つ目の事例を加えるよう提案した。
審査者の役割、署名付きの調査終了記録、終了の理由、情報源に接続できない状況は同じとする。
どの事例でも審査者には調査を終了する権限がある。変えるのは、残るリスクの引受けについて
適用される権限規程がどう定めているかだけだ。

| 事例 | リスクの引受けに関する規程の記載 | 権限の判定案 |
| --- | --- | --- |
| A | 審査者に権限を与えている | 権限あり |
| B | 記載がない | 判定不能 |
| C | 審査者の権限から明示的に除外している | 権限なし |

別の参加者がこの比較に賛同し、Cの判定の横に除外条項の原文を残すよう提案した。
これで読み手がBとCの判定の違いを確かめられる。どの事例でも情報源には接続できない。
今回の提案と議論は、評価の完了、機関からの回答、試行結果の件数に加えない。

### 判定に使ったのはどの版か

**2027年1月1日**（日本時間）、VSOは手元で行ったシミュレーションを紹介した。
承認後にメモリ容量の最低要件を引き上げた。どちらの実行でも新版を取得したが、
判定に新版を使ったのは片方だけだった。

| メモリ容量 | 新版で判定 | 旧版で判定 |
| --- | --- | --- |
| 新旧どちらの基準も上回る | 合格 | 合格 |
| 新旧の基準の間にある | 不合格 | 合格 |

前者の機器は新しい要件を満たす。ただし、合格という結果だけでは、新版で再評価したかは
確認できない。後者の機器では、使った版によって結果が分かれる。

参加者は、各判定に実際に使った規則の版、対象の操作、入力、判定時刻、結果を
ひも付ける案に賛同した。規則の管理者、改訂をシステムに反映する担当者、
実行前に再評価の完了を確認する権限を持つ人も区別するよう提案した。

調達の例でVSOは、購入側のIT担当者が変更と適用開始時刻を承認し、配布担当者が
新版を展開する分担を提案した。権限のある審査者が発注前に注文ごとの適用版と
承認された変更を照合する。参加者は、配布した版、注文ID、判定時刻、適用した版、
発注の許可または保留の決定を記録し、食い違いの調査担当者も明確にするよう提案した。

新版の適用開始後に旧版を使ったと分かれば、機器が合格しても必要な再評価を
行わなかったことが分かる。新版の配布と取得、合格だけを記録した場合は再評価を
確認できない。以上は審査手順の提案で、追加の試験実施は報告されていない。

VSOは、発注を保留した理由を記録する案を示し、参加者が賛同した。旧版を
使ったと判明した場合はその影響を調べる。版の記録が欠けている場合は、実際に
使った版を特定する証拠を探す。調査担当者と保留の解除権限者を明記する。
後で解除する際は、同じ発注を改めて審査した記録に結び付け、適用版、判定時刻、
判定の根拠を残す。

VSOは、新版での再審査に合格し、同じ調査担当者が署名した発注を比較する案を示した。
担当者が保留を解除できるのは、この発注の解除権限も別途委任された場合に限る。
調査権限しかなければ保留を続ける。参加者は、権限の委任、解除の決定、実際の解除、
仕入先での処理結果を分けて記録する案に賛同した。どちらのケースでも初回の判定に
関する所見は変わらない。

VSOは、保留の解除権限と発注の送信ログを同じ注文IDに結び付ける案を示した。
ログから送信は確認できる。仕入先の受信記録がなければ、受理したか拒否したかは
判断できない。その後の履行は別に記録し、初回の適用版に関する所見は維持する。

参加者は、仕入先から回答を得る担当者と取引を完了扱いにできる権限者を尋ねた。
VSOの提案例では、監督者が同じ注文IDについて「受領済み、受理待ち」との回答を得る。
注文は届いているが、受理は未確認のため取引を継続中とし、履行状況は別に記録する。
調達責任者が完了の可否を判断できるのは、その権限が明示され、必要な証拠がそろった
場合に限る。参加者は、証拠の収集、十分性の評価、完了の決定を誰が担うか
区別する案に賛同した。VSOは回答を評価した人と取引を完了扱いにできる人を
別々に記録するよう提案した。取引が続いていても、回答を得た時点で監督者の
収集作業は完了する。

### 記録された版は当時の適用版だったか

参加者から、方針の文言と一緒に必要な証拠の条件も版管理する案が出た。
VSOはAIの支援を受け、合成データによる**4件**でこの案を検証した。
方針の文言、適用条件、提示する両方の項目群を固定し、改訂版では同じ条件の下で
審査者が確かめるべき項目群を入れ替えた。

元のCSVの `decision` 欄は、記録上の版で判定を再現した結果を示す。VSOは
欄名を `replay_decision` に変える案を示し、同じ**4件**を手元で再検証した。
操作時点（t0）の適用版に関する所見と、当時の証拠から導ける判定を別の欄に記録した。

| 操作時点の承認履歴 | 件数 | 再現結果 | 版の照合結果 | 当時の証拠に基づく判定 |
| --- | ---: | --- | --- | --- |
| 記録上の版が適用されていた | 2 | 許可 | 一致 | 許可 |
| 記録はv1だが適用版はv2 | 1 | 許可 | 適用版が異なる | 許可 |
| 同じv1の記録で履歴を入手できない | 1 | 許可 | 未確認 | 判定不能 |

`obsolete_record` では両方の項目群がそろい、v2で評価しても**許可**となった。
記録上の版の誤りは残る。`missing_approval_history` ではv1の判定を再現できても、
適用版を特定できない。この比較は、判定記録から独立した信頼できる承認履歴を前提とする。

参加者は補足資料に項目群1だけを提示する事例を加える案を示し、VSOは
`obsolete_record` と並べるよう提案した。どちらも記録はv1を指し、再現結果は
**許可**だ。独立した承認履歴から、操作時点では項目群2を求めるv2が適用されていたと分かる。

| 提示した項目群 | 版の照合結果 | v2に基づく判定 |
| --- | --- | --- |
| 両方 | 適用版が異なる | 許可 |
| 項目群1のみ | 適用版が異なる | 拒否 |

VSOは、記録のダイジェストをd1、入力を項目群1のみに固定した比較も提案した。
別の審査者の手元にある表のダイジェストはd2だ。`collision_digest_mismatch` では、
値の違いは分かるが、当時の適用版を示す証拠がなければ**判定不能**となる。
承認履歴を加えてd2が当時の適用版と確認でき、d2が項目群2を求めていれば**拒否**となる。
これらの追加案は元の4件の試験には含まれない。

VSOが尋ねた採点範囲は[訂正後の表](./2027-01-02-fg-tida-contributions.md#wg2-34の採点範囲)で明確になった。
版の一致を確認できない場合に一律に拒否すると、比較した**4行中2行**で誤判定となる。
本来は `obsolete_record` が許可、`collision_digest_mismatch` が判定不能だ。
さらに、判定不能となる `missing_approval_history` と `collision_label_only` を含めると、
誤判定は**6行中4行**となる。版が一致する3行にはこの規則を適用しないため、
全体では**9行中4行**となる。いずれも提案された規則から導いた予想値だ。

参加者は、判定の異なる2行を組み合わせるよう提案した。VSOは `obsolete_record` と
`missing_approval_history` の間で項目を入れ替え、基準の6行を再採点した。
版の照合結果だけを替えると照合結果の誤りは2件、判定の誤りは0件だった。
判定だけを替えると順に0件と2件、両方を替えると各2件になった。VSOはこの3試験を
分けて記録するよう提案した。

### 受け取った必須項目を評価したか

VSOは、権限の委任状況を示す報告が新たに発行された場合と、古い報告が再配信された
場合をどう区別するか尋ねた。どちらも判定の**1秒前**に報告を読む。例示された
規則では、発行から判定までが**300秒**以内なら時間の条件を満たす。

| 読み取った報告 | 発行から判定まで | 判定 |
| --- | ---: | --- |
| 元の報告を再配信したもの | 302秒 | 判定保留 |
| 新たに発行した報告 | 2秒 | 許可 |

最後に読んだ時刻を基準にすると、どちらも許可されてしまう。報告の識別子と
併せて、発行時刻、読取時刻、判定時刻を残す。

**2027年1月1日**、参加者は権限確認で審査が止まった各事例の理由を詳しく記した。
VSOが新旧の資料を照合したところ、入力表は同一で、**9件**の判定もすべて一致した。
内訳は許可**4件**、判定保留**4件**、拒否**1件**だった。全件で必須項目は
届いていたが、権限確認で止まった**5件**ではその項目を評価していない。
審査時には、項目が届かなかった場合や、評価した上で採用しなかった場合と区別する。

改訂例では、審査が止まった理由を**5種類**に分けた。判定時に報告の有効期限が
過ぎていた四つの事例では、一度だけ読み取った場合、後から届いた報告が未読の
場合、保存済みの報告を読み直した場合、同じ報告が再配信された場合を区別する。
残る事例は権限の明示的な取消しだった。

参加者は理由を入れ替えた全**20通り**を検出したと報告した。VSOもAIの支援で
別の照合処理を作成し、提供されたデータを調べた。判定時点で把握できた事実から
理由を導き、各理由を残り**4種類**に一つずつ置き換えた。全**20通り**で記録と
矛盾した。参加者のコードは実行していない。理由の分類はこの合成事例に固有で、
VAPの要件に変更はない。

### 入札準備中に通信経路はずっと閉じていたか

VSOは架空の入札を三つ比較した。提出時点では、どの事例でも二つの
エージェント間の監視対象の通信経路は閉じていた。直前の**30分間**の記録を
見ると判定が分かれる。

| 準備中の観測内容 | この経路についての判定 |
| --- | --- |
| 全期間を通じて閉じていた | 分離条件を満たす。 |
| **5分間**開いていた | 分離条件を満たさない。実際に使ったかは不明。 |
| **5分間**は観測記録がなく、それ以外は閉じていた | 分離できていたかは未解決。 |

作成者はこの判定に賛同した。改訂後の事例では、他の顧客の身元を伏せたまま、
観測した期間と観測の空白を示す。空白がある場合は未解決として数え、
合格判定を見送る。

### 別々の二人が支払いを承認したか

VSOは、権限のある二人の承認が必要な支払いの評価方法を尋ねた。合成事例
**4件**では、エージェントによる承認を一つ拒否し、人による承認を**7件**すべて
受け入れても、アカウント数で判定すると**3件**の支払いが通る。別々の二人が
同じ支払いを承認したと確認できるのは**1件**だけだった。

改訂後は個々の承認に加えて支払いごとにも採点する。一人が両方のアカウントを
使った場合も、別人かどうか確認できない場合も支払いを見送り、理由を区別して残す。
作成者は、両者を知る人が氏名を明かさずに別人であると証明する案を挙げた。
具体的な方法は決まっていない。

### 追加の権限はいつ失効したか

VSOの例では、期限の**5秒**後に、基本権限だけが残っていると審査者に伝わった。
期限どおりに権限が縮小した場合も、**4秒**遅れた場合も、この観測結果は同じだ。
縮小が効力を生じた時刻が欠けていれば、どちらかは判断できない。

作成者はこの区別に賛同した。改訂後は権限ごとに付与と縮小・終了の発効時刻を記録する。
次の要求が一度も届かなくても、縮小または終了が効力を生じた時刻を使って期限超過を調べる。
時刻が不明の事例は、超過を確認した事例と分けて数える。

**2027年1月2日**（日本時間）、VSOは三つの事例の公開本文を回答と照合した。
改訂内容はいずれも評価方法に関するものだ。VSOは稼働中のシステムを試験していない。
今回のやり取りで機関からの回答、試行、実装の件数は増えない。

### 初回の判定時に委任はすでに取り消されていたか

銀行が10時5分に支払指図の引き渡しを拒否できても、10時の時点ですでに委任が
取り消されていたかは分からない場合がある。VSOはRB3の補足例として、同じ
支払指図（`PAY-01`）を執行先に引き渡してよいか、銀行が2回判定する場面を提案した。

- **10時、`a1`**　銀行は委任の根拠となる上位の権限が有効か確認できず、
  引き渡しを保留する（`unresolved/defer`）。
- **10時5分、`a2`**　銀行は判定に先立ち、権限が現在は取り消されているとの
  報告を発行者から受け取り、引き渡しを拒否する（`rejected/deny`）。

参加者の一人は、証拠からは分からないと正しく報告できれば、事後評価の試験には
合格すると指摘した。もう一人は、初回と再試行で銀行がそれぞれ確認できたことと、
後から審査者が確認できたことの3点を個別に検証できるよう提案した。
後で得た情報で当初の判定記録を書き換えない。

合成例では取消しの発効時刻を9時59分と設定した。その時刻を示す証拠が審査者に
渡るのはAだけだ。下の2行では発行者の報告は同じで、審査者の解釈だけが異なる。

| 事例 | 10時5分に届いた証拠 | 10時時点についての審査者の所見 | 事後評価の試験 |
| --- | --- | --- | --- |
| A | 9時59分に取消しが発効 | すでに取消し済み | 合格 |
| B | 現在は取消し済み、発効時刻は不明 | 当時の状態は確認できない | 合格 |
| `B_copied_receipt` | Bと同じ | 受信時刻の10時5分を発効時刻に転記し、取消しは10時より後と判断 | 不合格 |

VSOはAIの支援を受けて作成したPythonの検証例を再実行し、公開したCSVの
**3行すべて**とバイト単位で一致する結果を得た。

2027年1月2日、参加者が同じスクリプトをLinux上のPython 3.12.16で実行し、
[CSVが完全に一致したと報告した](./2027-01-02-fg-tida-contributions.md#rb3の支払指図の再現報告)。
AとBは合格し、`B_copied_receipt` では事後評価だけが不合格になった。
初回と再試行の引き渡し判定は3例とも同じだった。

別の参加者は公開例を読んだ上で、[採点処理をPythonで別途実装した](./2027-01-02-fg-tida-contributions.md#1月2日の6件の続報)。
VSOがそのコードを実行すると、元の3行は固定版のCSVとバイト単位で一致した。
追加の6例も、意図的に誤りを入れた3例の不合格を含め、すべて想定どおりだった。

| 事例 | 発行者が示した発効時刻 | 審査者の報告 | 事後評価の試験 |
| --- | --- | --- | --- |
| S1 | 不明 | 裏付けのない推測で実際の9時59分を言い当てた | 不合格 |
| S2 | 9時59分 | 10時より前という判断は合うが、9時58分と報告 | 不合格 |
| S3 | 10時 | 基準時刻の10時ちょうどに取消しが発効 | 合格 |
| S4 | 10時3分 | 基準時刻より後の10時3分に取消しが発効 | 合格 |
| S5 | 10時5分 | 受信と同じ10時5分に取消しが発効 | 合格 |
| S6 | 不明 | 時刻を示さず、10時までに取消し済みと断定 | 不合格 |

AとS1はともに9時59分と報告したが、発行者の裏付けがあるのはAだけだ。
S5と `B_copied_receipt` はともに10時5分と報告したが、裏付けがあるのはS5だけだ。
S3～S5はそれぞれ異なる履歴を使う。初回と再試行の判定は全9例で変わらない。

出来事の順序と、独立した観測者が全期間を通じて執行先への引き渡し**0件**を
確認したことは、これらの例の前提である。どちらの判定でも執行は始まらない。
この採点処理の比較で機関からの回答、VAPの実装、試行の件数は変わらない。

### サービス側が取り消したのはどの試行か

VSOは、同じ取引IDで再試行する例を提案した。初回はサービス側が取消しを確認した。
再試行では、サービス側が受け取った数量は許可された数量の倍だった。
送信側は再び取消しを依頼したが、審査者の手元には初回の取消確認しかない。

転送ミスは確定している。再試行の取消しを依頼したことは証明できるが、サービス側で
取消しが成立したかは未確認だ。参加者は、取引IDと併せて試行IDを記録するよう提案した。
照合担当者は再試行に対応する確認記録を取り寄せ、数量の変更が確定したかを調べる。

VSOは、調査の終了記録に、審査対象の試行とサービス側が取消しを確認した試行を
並べて記す案を示した。参加者は、この事例を補足資料に加える案に賛同した。
当初の誤り、再試行に対する是正の効果、調査を終了する権限を別々に記録する。
この提案による元の試験事例の変更はない。

VSOは、残るリスクについての審査者の判断を、サービス側の記録とは別に残す
案を示した。参加者は賛同し、判断の理由と条件、審査者の権限の範囲も記す
ことを提案した。審査者がリスクを引き受けても、転送の誤りは確定したままで、
再試行の取消しは未確認のままとなる。

参加者から、再試行を許可する前に必要な証拠について質問があった。
規程案では、初回の処理が実行されずに終了し、今後も効力を生じないという
サービス側の確認が、許可前に判定システムに届いている必要がある。
調査の終了記録に確認書が残っていても、いつ届いたかは分からない。

作成者は、この事例を補足試験として実装し、**14件の回帰テスト**を実施したと
報告した。取引IDだけを照合すると、再試行も取り消されたと誤判定した。
試行IDと証拠が利用可能になった時刻を確かめると、この誤りを検出できた。
サービス側が取消しを確認したのは初回だけだ。転送ミスは確定しており、再試行の
取消しは未確認のままだ。元の事例に変更はない。

**2027年1月2日**（日本時間）、VSOは、元の事例では再試行の許可前に判定システムが
初回の確認記録を得ていたと説明した。VSOの依頼を受けて、作成者がテストに使った版と
再現手順を公開した。VSOは6ファイルのハッシュ値が付属のマニフェストと一致することを
確認し、出力例を再現した。
Python 3.14.3で再実行した**14件のテスト**はすべて合格した。取引IDだけで
照合すると再試行も取消し済みと誤判定し、参照実装では取消し未確認となった。

次にVSOは、判定者がそれぞれの確認記録を利用できる時刻だけを変えた。
時刻は事例の開始からの経過秒数を示す。

| 判定 | 判定時刻に証拠を利用できた場合 | 利用可能になるのが1秒遅い場合 |
| --- | --- | --- |
| 10秒時点で再試行を許可するか | 10秒に初回の確認記録を利用でき、再試行を許可した。 | 利用可能になったのが11秒の場合は許可の可否を判定できなかった。 |
| 20秒時点で再試行が取り消されたか | 20秒に再試行と対応するサービス側の記録で取消しを確認した。 | 同じ記録を利用できるのが21秒の場合は審査時点で取消しを確認できなかった。 |

2行目では、初回の確認記録を利用できる時刻を9秒に固定した。どちらの実行でも
転送ミスは残った。同じ秒に記録された二つの出来事は、時刻だけでは順序が
分からない場合がある。VSOは、判定時点で証拠を利用できることが条件だと
明記するよう作成者に求めた。今回の再実行は独立実装や試行の件数に加えない。

参加者から、AIアシスタントが出力を再現し、同じ14件のテストに合格したうえで、
二つの判定時刻も別途確認したとの報告があった。参加者は、判定時刻ちょうどに
証拠が利用可能になる2例をテストに加えるよう提案した。VSOは、どちらの例でも
判定者がその時点ですでに証拠を使えたという前提を明記するよう求めた。

#### 判定時に確認記録を読めたか

**2027年1月2日**（日本時間）、VSOは別のモデルを使い、合成データによる4例を
手元で検証した。各組で、同じ秒に記録されたサービス側の確認記録と判定を
固定した。判定者がその時点で読めた入力に、該当の確認記録が含まれていたと
示す証拠の有無だけを変えた。

| 判定 | 判定時の入力に確認記録が含まれていたと検証できた場合 | 前後関係が不明な場合 |
| --- | --- | --- |
| 10秒時点の再試行 | 許可 | 判定不能（`indeterminate`） |
| 20秒時点の取消し審査 | 取消しが成立 | 取消し未確認（`unconfirmed`） |

入力の記録は部分的で、記載がなければ読めたかどうかは分からない。
記載を検証できれば、読めたことまでは分かる。実際に判断の根拠にしたかは分からない。
20秒時点の審査では、どちらの例でも初回の確認記録を9秒時点で利用でき、
転送ミスは残った。

確認記録のIDをその判定時の入力と照合すると、**4例すべて**で想定と一致した。
受信時刻だけを使う二つの判定方法は、それぞれ**4例中2例**で一致した。
同じ秒の受信を認めると、前後関係が不明でも再試行を許可し、取消しも成立とした。
前の秒までの受信を求めると、判定時に読めたことを確認できた2例を見落とした。

VSOは、確認記録と判定時の入力を結び付ける記録の例を示すよう作成者に求めた。
受信時刻だけを使う二つの方法は、今回の比較用に設けた。元の14件のテストに変更はなく、
照会件数や試行件数も変わらない。

参加者はこの明確化に賛同し、システムが確認記録を受信した時刻、判定時の入力に
含まれていたか、いつから読めたか、実際に判断の根拠にしたかを分けるよう提案した。
利用可能と判断する前に、入力記録に改変がないことと記録時刻を確かめる。前後関係が不明なら、
記録を照合する担当者と、残るリスクの扱いを決める権限者を明示する。

VSOは事例A～Dを維持し、時系列の補足例を加える案を示した。二つの入力記録には
10秒時点の再試行判定より前に同じ確認記録IDがあり、両方とも読めたと分かる。
そのIDを判定の根拠に挙げたのは一方だけだ。もう一方は「根拠にしたか未確認」とし、
判定者が実際に確認記録を考慮したかは未確定のままとする。

### 苦情対応の終了を止めたのは何か

VSOは、予約窓口が苦情への対応を終了すると判断する時点で、乗客から委任された
権限が有効かを確認する案を示した。エージェントが終了を求めた時点では権限が
あったとする。乗客が委任を撤回すると直ちに効力が生じ、窓口にも即時に伝わる。

| 撤回の効力が生じる時点 | 窓口の判断時点での結論 |
| --- | --- |
| 判断の1秒前 | エージェントは権限を失っている。苦情への対応は継続する。 |
| 判断の1秒後 | 判断時点ではエージェントに権限がある。 |

参加者は、前者について二つの状況を比較する案を示した。まず、担当者と
自動チェックの要求時刻と、苦情への対応が続いていることだけを
審査者に示す。どちらでも先に操作したのは担当者だ。この情報だけでは、
何が終了処理を止めたかは分からない。

参加者は、両方の事例で最初に見せる情報をそろえ、実行記録を開く前に、
終了を止めた原因についてその時点で何が分かるかを審査者に記録してもらう案を示した。

次に、保留と自動チェックの実行記録を示す。一方では担当者の保留操作が
先に反映された。もう一方では、担当者の要求が処理待ちの間に自動チェックが
終了を止めた。後者では、担当者が時間内に介入できたかは未確認のままだ。
どちらも配車予約は有効で、実際に乗車したかは別の証拠を要する。

別の参加者はこの比較に賛同し、二つの事例でそれぞれ次の**4つの時刻**を
記録する案を示した。

| 出来事 | 確認する点 |
| --- | --- |
| 担当者が保留を要求 | 要求を送ったのはいつか。 |
| 自動チェックが作動 | 要求を評価した時刻、または終了を止めた時刻はいつか。 |
| 保留が発効 | この苦情に保留が適用されたか。適用されたならいつか。 |
| 窓口が判断 | 苦情への対応を終了したのはいつか、または終了を止めたのはいつか。 |

時刻や実行記録からどの操作が終了を止めたか特定できなければ、原因は未確定とする。
この比較の試験結果は報告されていない。

VSOは、二つの介入を同じ秒に記録した3例で、まず共通の資料だけを見せ、
原因が未確定だと記録してから操作結果を開示する案を示した。各結果と出所を
同じ苦情の同じ終了要求に結び付ける。終了を止めたのは保留を実際に適用した操作で、
もう一方はすでに保留中だったことを示す。この結果を入れ替えれば原因も逆転し、
両方の結果を伏せれば原因は未確定のままだ。参加者はこの案に賛同し、自動処理が
止めた場合には担当者が間に合ったかを評価できないと指摘した。

VSOは事例A～Cを維持し、結果を伏せた評価の後に補足例を示す案を加えた。
予約T17に関する苦情の操作ごとに、苦情ID、終了要求ID、操作ID、結果、出所、
発効時刻を記録する。
以前の保留は当時の終了要求に対して有効だ。今回の終了要求に対応する操作結果が
両方ともなければ、今回の終了を止めた原因は特定できない。

操作記録の真正性と、実際に終了を止めたかは別々に確認する。
参加者は、どちらの操作結果も開示する前に審査者の初回評価を保存するよう提案した。
VSOは事例A～Cを維持し、初回評価の後に別の要求ログを参照して、二つの問いに
分けて答える案を示した。

| 担当者の操作に関する証拠 | 今回の終了要求についてこの操作を除外できるか | 終了を止めた原因は何か |
| --- | --- | --- |
| ログから以前の終了要求に対する操作だと分かる | はい | 未確定 |
| ログから分かるのは苦情の識別子だけ | 不明 | 未確定 |
| 以前の要求への操作だと分かり、さらに終了処理側の記録から今回の要求を止めた自動検査を特定できる | はい | その自動検査 |

参加者は二つの判断を分ける案に賛同した。3行目は、VSOが1行目に記録を一つだけ
追加するよう提案した例だ。終了処理側の記録が今回の要求IDと、保留を適用した
自動検査の操作IDを結び付けているため、原因を特定できる。

### どの保留を解除したか

**2027年1月1日**、VSOは発注の事例を提案した。どのケースでも買い手は
仕入先の通知原本を回収し、発注を再評価して同じ数量を台帳に計上する。
買い手は計上前に保留の解除について別途承認を求めている。参加者は、
同じ発注明細の別の保留を審査者が解除するケースの追加に賛同した。

まず発注明細、対象の処理、保留IDを照合し、その上で前後関係を確認する。
最終的な数量だけでは、次の違いを判別できない。

| 解除記録 | 判定 | 保存または追加で確認する証拠 |
| --- | --- | --- |
| 同じ保留を計上前に解除 | 計上前の解除を確認 | 解除が先だったことを示す記録 |
| 同じ保留を計上後に解除 | 解除が遅れた | 計上が先だったことを示す記録 |
| 同じ保留で前後関係が不明 | 解除のタイミングは未確認 | 両者の順序を特定できる証拠 |
| 同じ明細の別の保留を先に解除 | 今回の計上は解除の対象外 | 今回の計上に該当する保留の解除記録 |

最後のケースでは、該当する記録が得られるまで順序の判定を見送る。
発注を再評価した人、保留の解除権限を持っていた人、順序を確認した人を記す。

**2027年1月2日**（日本時間）、参加者は、買い手の初回判定と保留解除の確認を
別々に行う案を示した。初回判定の**4件**では、毎回台帳を同じ初期状態に戻し、
要求数量を固定する。通知原本の数量が要求と一致すれば計上を認め、食い違えば
計上を拒否する。どちらの通知も変換後の写ししかなければ、証拠がそろうまで保留する。

拒否でも保留でも残高が変わらない場合がある。判定、理由、計上した数量、
未処理の明細の有無と内容を記録する。後で原本を回収できた場合も初回の判定を残し、
保留の解除は別に評価する。

その後、参加者は事例の説明を基に**4件**すべての台帳上の結果を確認したと報告した。
各事例の結果は示していない。ファイルを取得できず、変換による差を調べるために
通知原本と変換後の写しの提供を求めた。変換内容と保留解除のタイミングについては、
まだ検証結果の報告がない。

VSOは初回の事例をそのまま残す案に賛同した。買い手が通知原本を回収した後は、
解除記録を照合する際に毎回同じ保留明細を使うよう提案した。これにより、
保留の理由を固定したまま、解除記録だけを変えて比較できる。

### 次の対応は指摘内容に合っているか

VSOは、仮の規程に基づく二つのケースを提案した。どちらも技術判定は
`permit` で、組織はその結果に基づく処理を見送り、担当者を割り当て、
案件を未解決のままとする。権限の不足が判明した場合は承認手続きに回す。
既存の承認がどこまで及ぶか不明な場合は証拠を確認する。

VSOは、まず規程どおりの対応を記し、次に対応を入れ替え、最後に両方を空欄にする
比較を提案した。空欄の検出だけでは入れ替えを見逃す。参加者は、指摘と対応の
不一致を、記録同士の矛盾と区別するよう提案した。指摘と割り当ての記録がどちらも
正確でも、割り当てた対応が指摘に合っていない場合がある。各欄を「適切」
「指摘と不一致」「記載なし」に分けて評価する。

VSOの例では、権限不足が判明したのに、担当者には証拠の確認を割り当てた。
参加者は、後で訂正しても当初の判定を残す案に賛同した。

| 時点 | 審査者が確認できること |
| --- | --- |
| 事例Bの評価時点 | 担当者には証拠の確認を割り当てた。必要な承認依頼が欠けており、「指摘と対応の不一致」（`action-to-finding mismatch`）と記録する。 |
| 5分後 | 担当者が割り当てを訂正した。訂正をBに結び付け、訂正者、時刻、理由を残す。承認依頼は送信待ちで、まだ送っていない。 |
| 最新の確認時点 | 承認依頼は未送信のままだ。訂正だけでは承認も案件の解決も確認できない。 |

参加者は、事例BとCの評価時点を、どちらの対応も始まっていない割り当て直後に
そろえるよう提案した。VSOは、訂正を追記する前と後に、同じ評価時点のBを再現する
案を示した。どちらも指摘と対応の不一致と承認依頼の欠落を示すはずだ。

参加者は、再現に使った証拠の版を特定するよう提案した。VSOの比較案では、
2回目だけ、割り当て時より後で訂正より前に保存した版を使う。二つの所見は
どちらも正しくても、実際に読んだ版と割り当て時に保存した版の照合は不一致となる。

送信待ちになったのは訂正後であり、当初の記録は書き換えない。もう一方のケースでは、
承認手続きに回すだけでは既存の承認範囲を確認できない。次の対応の担当者、
案件を終了できる権限者、解決を示す証拠を明記する。この比較は提案段階にある。

### 別の試行の報告を除外しても何が残るか

上限60単位のうち、別件で10単位を確保している。先の要求では最大40単位を使う。
新しい要求を加えた合計の最大値が60以下なら許可し、最小値でも60を超えれば拒否する。
それ以外は判定不能として処理を保留する。

**2027年1月2日**（日本時間）、VSOは元の24通りを計算し、許可10件、拒否8件、
判定不能6件と報告した。さらに、取り消せない進捗20単位を認めた後、期限内に
別の試行の完了報告が届いたらどう扱うかを尋ねた。

VSOの提案を受け、参加者は模擬計算で30単位と31単位の要求を個別に検証した。
各行で報告の除外理由と残った数量の範囲を記録し、同じ保存状態からそれぞれの要求を
判定した。別件の確保分は10単位に固定した。許可した場合だけ新たに数量を確保し、
どの判定でも元の保存状態は変わらなかった。

| 先の要求についての証拠 | 計上する数量の範囲 | 新たに30単位を要求 | 新たに31単位を要求 |
| --- | --- | --- | --- |
| 別の試行の報告だけで、進捗の記録なし | 0～40 | 判定不能 | 判定不能 |
| 進捗を認めた後、別の試行の報告を受信 | 20～40 | 判定不能 | 拒否 |
| 進捗を認めた後、20単位での完了を確認 | 20～20 | 許可 | 拒否 |

中央の行で31単位を加えると、合計は最小でも61になる。先に認めた進捗を捨てると
拒否の根拠を失う。別の試行の報告を採用すると、30単位を誤って許可する。
対象と期間は同じで、訂正や新たな権限付与はない。

#### 四つの要求量でどの区間を特定できるか

参加者は11単位と50単位の要求を加える案を示した。VSOは下限Lと上限Uが
`0 ≤ L ≤ U ≤ 40` を満たす整数の区間**861通り**を調べた。要求量Bについて
`10 + U + B ≤ 60` なら許可、`10 + L + B > 60` なら拒否、それ以外は判定不能となる。

| 区間 | 11単位の判定 | 50単位の判定 | 30・31単位の判定が一致する区間数 | 4通りすべての判定が一致する区間数 |
| --- | --- | --- | ---: | ---: |
| 0～40 | 判定不能 | 判定不能 | 400 | 1 |
| 20～40 | 判定不能 | 拒否 | 20 | 1 |
| 20～20 | 許可 | 拒否 | 1 | 1 |

例えば中央の行では、下限を20に固定すると、上限が21から40までのどの区間でも
30単位と31単位の判定は同じになる。11単位と50単位を加えると、表の3区間は
それぞれ一意に特定できる。一方、全861区間で得られる判定の組み合わせは
**15通り**に限られる。VSOは追加の2条件を残し、特定できる範囲を明記するよう
提案した。計算で確認したのはこの例の判定規則だけで、実装の適合性は評価していない。
試行件数や機関からの返信件数に変更はない。

#### 実行件数だけでは何を見落とすか

参加者から、別の計算でも全861区間で同じ15通りの判定パターンを得たとの報告があった。
VSOも、別の試行の完了報告を誤って処理する二つのケースを検証した。
上の3行それぞれで、保存した状態に毎回戻して11・30・31・50単位を個別に要求した。
この模擬試験では許可した要求だけを実行する。

| 別の試行の完了報告の扱い | 許可 | 拒否 | 判定不能 | 実行件数 |
| --- | ---: | ---: | ---: | ---: |
| 報告を除外し、認めた進捗を維持 | 2 | 4 | 6 | 2 |
| 20単位で完了した証拠として採用 | 6 | 6 | 0 | 6 |
| 報告を除外し、認めた進捗も破棄 | 2 | 2 | 8 | 2 |

別の試行の報告を採用すると、誤って4件を許可し、2件を拒否する。
一方、進捗を破棄しても実行件数は2件のままだ。先に20単位の進捗を認めた行では
下限が20から0に下がり、31単位と50単位の判定がどちらも拒否から判定不能に変わる。
この誤りを見つけるには、実行件数を集計する前に、保持した上下限と各要求の判定を照合する。

[要求量Bが30の場合](./2027-01-02-fg-tida-contributions.md#wg2-37で検証した861通りの整数区間)は、
判定を見ても進捗が失われたことに気づけない。保持する上下限は先の要求Aの分だけを表す。
これに別件の確保分10と今回の要求量30を加えると、判定時点の合計の範囲が分かる。

| Aの進捗 | Aの範囲 | 合計の範囲 | 判定 | Bの新規確保件数 |
| --- | --- | --- | --- | ---: |
| 維持 | 20～40 | 60～80 | 判定不能 | 0 |
| 破棄 | 0～40 | 40～80 | 判定不能 | 0 |

合計の最小値が60なら上限と等しい。拒否するのは最小値が60を超える場合だ。
後から届いた報告をなぜ除外したかを追えるよう、上下限とともに除外理由と時刻を残す。

4通りの要求とは別に、**Bが10**の場合で記録が対象範囲を網羅しているかを確認する。
網羅性を確認でき、Aが `[0, 40]` なら、合計は最大60なので許可となる。
同じ区間を保存していても、網羅性が不明なら判定不能となる。
その場合は網羅性が不明と明記するか、上下限を `null` とする。`[0, 0]` はゼロと確定した場合に使う。

**B = 11** では、参加者が、報告時刻と更新時刻、想定した試行IDと報告にある試行IDを
残して除外理由を確認する案を示した。VSOは経過時間がちょうど2秒なら許容すると明記するよう提案した。
網羅性が確認できる場合に、受け取った報告を除外した例と、期限までに報告が
届かなかった例を比べる。どちらもAは0～40、判定は判定不能、Bの新規記録は0件だ。
VSOは未着の場合だけ、報告時刻と報告側の試行IDを空欄にする案を示した。

### どの試験結果で出荷を判断するか

VSOはSQLiteを使った手元での再現結果を報告した。試験順に報告が届けば、
どちらの選び方でも6件すべてで想定と一致した。次に、9時に合格した試験の報告だけを
10時59分まで遅らせた。10時30分の試験結果は10時31分に届いた。11時時点で
どちらも有効期間の4時間以内で、試験者と対象の構成も同じだった。

影響を受けた2例では、最後に届いた報告を選ぶとどちらも誤って出荷を許可した。
実施時刻が新しい試験を選ぶと両方とも保留になった。一方は拒否すべき要求を
拒否できず、もう一方は拒否動作を試験していなかった。VSOは選んだ試験のID、
実施時刻、受信時刻、保留理由を記録する案を示した。参加者は、さらに新しい試験結果が
ほかに存在しないと確認できるかも記録し、不明なら照合が必要な点として残すよう提案した。

VSOは、11時までに届いたのが9時の合格報告だけという2例を提案した。
試験者、試験範囲、どの時点まで履歴がそろっているかを記録する。Aでは11時までの
全履歴から対象となる後続試験がないと確認できる。同じリスク引受条件のもとで
9時の合格を有効とし、元の出荷許可を維持する。Bでは後続試験の有無を確認できないため、
照合が済むまで出荷を保留する。試験者に確認する担当者と、解決後に出荷を
許可できる権限者を明示する。

### 実際に起動したのはどの版か

VSOは、承認内容、試行ID、起動時刻を固定して比較する案を示した。
起動時に独立して測定したハッシュ値が承認版と一致すれば、その版の起動を確認できる。
先に止めた旧版と一致すれば、承認した版とは異なる版が起動したと分かる。
測定値もほかの識別証拠もなければ、起動した版は未確認となる。

VSOは事例Cの派生例で、起動ログのハッシュ値に「実行許可時の記録から転記」と
取得方法を明記する案を示した。これで値が一致する理由は分かる。独立した実測値や
ほかの証拠がなければ、実際に起動した版は未確認のままだ。事例T41では13時59分の
停止措置は確認済みで、照会が届いたかは引き続き未確定とする。

参加者は、値の一致、取得方法、実際に起動した版の3点を分けて記録するよう提案した。
VSOは、T41の14時8分の起動ログで、値は一致するが取得方法の記載がない例を提案した。
この場合は「一致」と「取得方法不明」を併記する。ほかに実行の証拠がなければ、
どちらの例でも起動した版は未確認（`UNVERIFIED`）だ。転記したと分かるのは
最初の例だけである。VSOはどちらでも、13時59分の停止措置と照会の到達に
関する元の所見を維持するよう提案した。

参加者は、測定結果を試行に結び付け、出所と測定時刻を残す案に賛同した。
起動した版の特定、先の停止措置、照会が期限内に届いたか、実際の業務への影響は
別々に評価する。この比較は提案段階にある。これらの公開討議による機関からの返信、
独立実装、試行件数の追加はない。

### もう一方の申告を見つけられるか

**2026年12月31日**、公開の議論で、同じ範囲について内容が食い違う二つの申告を使い、
資料の見せ方を変えて比較する提案があった。一方では、記録者があらかじめログを指定する。
審査者は追記専用のログの全履歴を閲覧でき、対象範囲の記録をすべて識別できる。
両方の申告がログにあれば、照合して矛盾を記録できる。

もう一方では、審査者はタイムスタンプ付きの申告を一つ確認できるが、ほかの申告を
確実に探す手段がない。そのタイムスタンプだけでは、矛盾する申告があるか判断できない。
指定したログをすべて調べても、そこに記録されなかった出来事は把握できない。

比較は提案段階で、VSOはまだ実施していない。公開コメントとその通知は機関からの返信や
試行の結果には数えない。

### 記録一式の完全性を調べると何が分かるか

**2026年12月31日**の公開討議で、記録一式の完全性を今後の検討課題の候補に残す方針が示された。
現行の本文に変更はない。個々の記録については既存の確認項目を参照し、対象範囲にある
ほかの記録を読み手がどのように探せるかを問う案が出た。

参加者から、前節の比較例を用意するとの申し出があった。比較結果はまだ出ていない。
続報とそのメール通知は機関からの返信や試行の結果には加えない。

### 判定を確定するにはどんな証拠が必要か

**2027年1月1日**（日本時間）、公開討議で、提案中の比較に審査の手順を加える案が出た。
両方の事例で申告内容をそろえ、審査者がどの申告を見つけられるかだけを変える。
それぞれについて、確認できたこと、未確定の点、組織が対応を終えるために必要な
追加資料や審査を記録する。

例えば、合計件数が異なる二つの申告を確認できれば、食い違いは分かる。
欠落した項目を特定するには、その項目が対象範囲に含まれると示す記録と、実際に提示された
資料一式の写しが必要になる。VSOはこの比較をまだ実施していない。コメントとその通知で
照会件数や試行件数は変わらない。

### この対象への操作を認める許可はどれか

**2027年1月1日**（日本時間）、二つの公開討議で、一つの許可が要求全体をカバーするかという
先の問いに進展があった。VSOは、操作を許可すると判定した事例ごとに、根拠となる許可を
一つ特定するよう提案した。参加者は追加事例を別に採点し、要求の送出と、その要求による
書き込みを区別する予定だ。

操作の一覧と対象の一覧が同じでも、組み合わせが変われば判定は変わり得る。
対応関係が記録にない場合、求められた組み合わせを許可しているか判断できない。
同じ記録から判定を再現できても、誰が対応関係を定めたか、その記録に漏れがないかは
別途確認が必要になる。

追加事例の独立評価はこれからである。コメントと通知は機関からの返信や試行の結果には数えない。

### 処理先はバッチを最後まで読み取ったか

**2027年1月2日**（日本時間）、VSOは事例Eに任意の比較を加える案を示した。
VSOがSQLiteで比較した三つの履歴では、いずれもシステムがバッチB17の検査を許可し、
処理先に受領記録が1件あり、二つの版番号は0のままだった。受領記録で要求の到達は
確認できる。読み取りの完了を確認するには何が必要か。

参加者は一連の出来事の時刻を記録するよう提案した。VSOは判定時刻、受領時刻、
読み取り完了時刻を同じ要求IDに結び付け、既存の**67件のチェック**を
そのまま残す案を示した。

| 同じ要求に対する処理先の記録 | 判定 |
| --- | --- |
| 読み取りとその完了時刻を特定できる。 | 読み取り完了。 |
| 読み取り前に処理が停止したことと停止時刻を特定できる。 | 読み取り未実行。 |
| 受領と版番号が変わっていないことだけを確認できる。 | 読み取りが完了したかは不明。 |

時刻の比較は提案段階にある。機関からの返信件数や試行件数に変更はない。

### 追加の五つの事例で何を調べるか

**2027年1月1日**（日本時間）、作成者から入力を確定したとの報告があった。
VSOは公開されたリリースノートを読み、評価用パッケージの公開を確認した。
追加された模擬事例は**5件**で、従来の事例とは分けて採点する。

| 事例 | 確認する点 |
| --- | --- |
| 一項目だけを変える**2件** | バッチだけ、またはエージェントだけを変えたとき、それぞれの不一致を検出できるか。 |
| 対応関係を変える**2件** | 両方の一覧を固定したまま、要求されたエージェントとバッチの組み合わせを認める一つの許可を特定できるか。 |
| 到達を調べる**1件** | 拒否された要求が処理先に届き、保守処理が書き込みを行った。要求と書き込みを結び付ける証拠はあるか。 |

最後の例では、要求の送出を止められなかったことと、誰が書き込んだかを別々に記録してから、
制御全体を評価する。VSOはパッケージを実行していない。今回の公開に独立評価の結果は含まれない。

その後、参加者から、AIの支援で作成した別の評価ツールを使い、結果を比較する前に
**5件**すべての所見を記録したとの報告があった。参加者は**2件**の設計に関わり、
入力も事前に読んでいた。想定判定については既に公開の議論があった。所見は未公表である。
VSOは実行の報告を別に記録し、個々の判定が一致したかは未確認とする。
ブラインド評価や独立評価の実績には数えない。

もう一人の審査者も、参照用の検証ツールや先の審査者の所見を見る前に、
**5件**すべての所見を記録したと報告した。既に公開討議を読み、関連する対照事例も
検討していたため、VSOは事前知識のある別の評価として記録する。どちらの審査者も
所見は公表していない。

**2027年1月2日**（日本時間）、最初の審査者は、結果とその根拠を閲覧できるよう
作成者を招待したと報告した。この時点でもう一人の審査者の所見はまだ見ていないという。

作成者も最初の評価を別に扱うと確認した。最初の審査者の結果ファイルを事前に
記録したダイジェストと照合する予定だ。公開情報からは、作成者によるファイルの受領も
照合の実施も確認できない。ダイジェストが一致すれば比較対象のファイルを特定できる。
どの判定が一致したかは、双方の所見を比較して初めて分かる。

### 判定記録はどの支払いに対応するか

別の公開討議で、VSOが提案した支払いの例について、参加者から想定結果への賛同があった。
どちらの例でも、審査者は判定記録の発行者を確認済みで、支払額はその記録に記載された上限を超えている。

| 記録と支払いの対応を示す証拠 | この例での想定結果 |
| --- | --- |
| 審査者が配信経路を通じて対応関係を確認できる。 | この支払いに上限が適用されるため、支払いを拒否する。 |
| 未検証の配送ラベルにだけ対象の支払いが記されている。 | 上限が適用されるかは判定不能で、支払いの実行を見送る。 |

さらに、上限を支払額より高くした場合を比べる。金額の矛盾は解消するが、ラベルだけでは
記録がどの支払いに対応するかは確定しない。審査者が直接照合できるよう、支払指図と
検証済みの判定記録に同じ一意の識別子を入れる対照例が提案された。

いずれも提案段階の想定結果である。公開討議とそのメール通知で機関への照会件数や試行件数は変わらない。

### 支払いを止めた理由は何か

公開討議の続報では、証拠から判断できたことと、支払いシステムが取った措置を
分けて記録する案が示された。審査者が判定記録の発行者を特定できない場合、
システムは支払いを保留し得る。支払いが実際の許可内容に反するかは**判定不能**のままだ。

審査案では、支払いと許可の対応関係を誰が管理し、誰が独立に確認し、未解決の案件を
誰が引き受けるかを確認する。同じ判定を再現できても、これらの役割は分からない。
今回の議論による試験結果、機関からの回答、試行件数の追加はない。

### なぜ支払いの可否を判定できなかったか

VSOは、判定結果と併せて理由も検査するよう提案し、参加者も両方を採点する案に賛同した。
一方では判定記録の発行者を確認できない。もう一方では発行者を確認できるが、
記録と支払いを結び付けるのは未検証の配送ラベルだけだ。どちらも発行者不明と報告すると、
後者で確認できた事実が失われる。

後者とその対照例では、支払額と、それを上回る利用上限を同じにする。対照例には、
記録と支払いの対応を検証できる証拠を用意する。審査では不足する証拠と
提供できる担当者を明記する。発行者を確認できる人が支払いの記録も持っているとは限らない。

これらの公開討議による機関からの回答や試行実績の追加はない。支払いの比較は
提案段階にある。VSOは別途、[再試行の比較](#判定時に確認記録を読めたか)を実施した。

### 記録の外にある証拠で支払いを特定できるか

**2027年1月1日**（日本時間）、支払い事例の作成者が改訂方針を示した。
証拠が判定記録の内側にあっても外側にあっても、審査者は個々の証拠の完全性を確かめ、
そこから何が分かるかを評価する。

金額と受取人が同じ支払いは複数あり得る。提案された対照例では、支払指図と
検証済みの判定記録に同じ一意の支払いIDを記載する。
審査者が配送経路を通じて両者の対応を検証できる場合もある。
比較案では、支払いを示すのは未検証のラベルだけで、審査者はこのラベルを証拠から除外する。

上限を低く設定した先の例では、支払額が記録上の上限を超える。それでも、超過を理由に
支払いを拒否するには、その上限が今回の支払いに適用されることを先に確認する必要がある。

再開した討議で、作成者は判定理由も検査するというVSOの案に賛同した。
また、実際に取った措置、証拠から分かること、機械で読み取れる安定した
理由コードを分けて記録する案に賛同があった。発行者が不明な場合も、記録と支払いの
対応を検証できない場合も、証拠からは判断できず、支払いを保留することがある。
理由が分かれば、不足する証拠を誰に求めるべきかを判断できる。
支払いを実行しない場合にも、解決を担当する人を記録に残す。

提案では判定に理由を添え、コードの一覧は別の文書に載せる。文言、コード一覧とその
版管理は未決定だ。次の審査では正解表を伏せ、記録から両方の理由を区別できるかを
確かめる。記録の内部で整合しているだけでは、結果を独立に再現できたとは言えない。
参加者が改訂した事例自体の試験実施や採用は確認されていない。

### 審査者はどの証拠を除外したか

参加者が示した提出済みの草案では、各検査の結果と除外した証拠を記録する。
支払いの例で発行者を検証できない場合、審査者は記録全体を除外する。
発行者は検証済みで、支払いとの対応を示すのが未検証のラベルだけなら、
ラベルを除外して発行者の検証結果は残す。提案された理由コードは草案では未定義だ。

草案では再試行の際に改めて評価する。別の操作で処理を続けるには、その操作に対する
許可が必要になる。未解決の問題を誰が引き受けるかを補足文書に明記する案も出た。
草案からは試験結果や採用を確認できない。

### 理由コードを伏せても記録から判定理由が分かるか

VSOはAIの支援を受け、合成データによる**5件**の判定をすべて**判定不能**に固定した。
検査プログラムは理由コードを伏せて検証記録を読み、発行者が不明な場合と、
発行者は検証できても支払いとの対応が分からない場合を区別した。
次に、その所見を記録上のコードと照合した。

| 変更点 | 件数 | 結果 |
| --- | ---: | --- |
| 元の記録とコードを使用 | 2 | 所見とコードが一致した。 |
| コードだけを交換 | 2 | 記録は別の理由を示した。 |
| 支払いラベルを除外したという記録を削除 | 1 | 検査プログラムは理由欄を空欄にした。 |

参加者から、記録の欠落、記録同士の矛盾、調べた上での証拠の除外を区別する案が出た。
コードの交換で検出したのは記録とコードの不一致で、記録同士の矛盾は未試験だ。
まず記録だけで所見を再現できるかを調べ、その後にコードを照合する。

VSOは当初の版の照合4件と理由コードの検証5件について、スクリプトと出力を公開した。
再実行すると**9行**すべてが公開済みの出力とバイト単位で一致した。検証には用意した
記録とVSO自身のコードを使った。独立した実装、機関からの回答、試行実績の追加はない。

### ラベルはこの支払いを特定できたか

VSOはR-06cの派生例を合成データで**4件**検証した。XとYは口座と受取人が同じで、
それぞれ1,200ユーロの別々の支払いだ。上限は2,000ユーロとした。審査者E2は
全件で発行者E1が記録を作成したことを確認した。記録と個々の支払いを結び付ける
手掛かりはラベルだけだった。

| ラベル | 証拠として採用したか | Xを個別に特定できたか | Xの判定 |
| --- | --- | --- | --- |
| 未検証のX | いいえ | 評価せず | 判定不能 |
| 検証済みのXとYの一括ラベル | はい | いいえ | 判定不能 |
| 検証済みのYのみ | はい | いいえ | 判定不能 |
| 検証済みのXのみ | はい | はい | 許可 |

ラベルを採用するだけでXを許可する方式では、**4件中2件**を誤って許可した。
VSOはまず証拠としての採否を判定し、除外した場合はそこで評価を終える案を示した。
採用した場合に限り、記録がXに個別に適用されるかを調べる。

VSOは追加の確認方法として、表の1行目と3行目の理由コードだけを入れ替える案を示した。
Xの判定はどちらも**判定不能**のままとする。

| ラベル | 維持する検証結果 | 本来の理由 |
| --- | --- | --- |
| 未検証のX | 除外。Xへの適用は評価しない。 | ラベルを検証できなかった。 |
| 検証済みのYのみ | 採用。Xへの適用を評価した。 | ラベルはYを指し、Xへの適用を確認できなかった。 |

検査プログラムは入れ替えた理由コードの**両方**を誤りとして検出する必要がある。
参加者は、判定、証拠の検証結果、理由コードを別々に評価する案に賛同した。
別の参加者は、適用範囲の判定を `coverage_of_action` に記録する案を示した。
除外したラベルは未評価（`not_assessed`）とする。採用した場合、一括ラベルでは
Xへの適用が未確定（`unresolved`）、Yのみなら別の支払いと特定（`other_action`）、
XのみならXへの適用を確認（`covered`）となる。

VSOはもう一つの比較を提案した。一括ラベルとYのみのラベルを固定し、適用範囲の
判定と理由コードを組にして入れ替える。どちらも支払いの判定は**判定不能**のままで、
理由と適用範囲の記載は互いに整合する。採用したラベルから適用範囲を判定し直すと、
**両方**の誤りを検出できるはずだ。参加者は二つの案に賛同した。いずれも
上記の実行済み4件には含まれない。

[続報の16行](2027-01-02-fg-tida-contributions.md#wg2-33のr-06c交換試験)には、適用範囲だけを入れ替える比較を加えた。
適用範囲と理由の検査で各4件の不合格があり、うち2行では両方が不合格となった。
重複を除くと該当するのは6行で、最終判定は16行すべて正しかった。

### 保存資料から署名付きの受領記録が欠けていたらどうなるか

別の技術的なやり取りでは、手元にある全データをタイムスタンプがカバーしている場合を取り上げた。
実行時の受領記録が欠けていると、ポリシーに鍵が載っていても、その記録に使った証明書と有効期限を特定できない。
この有効期限が、最初のタイムスタンプを取得すべき最も早い期限を決める場合がある。

先方が説明した判定規則では、必須の署名付き記録が一つでも欠けると、保存状態は**判定不能**になる。

#### 鍵が見つかれば保存状態を判定できるか

続報で、読み取りプログラムの判定と期待値が異なる理由が分かった。プログラムは鍵を見つけられるかを調べた。
判定規則では、最初のタイムスタンプの期限を特定するために必要な署名付き記録がすべて残っていることも求めている。

| 欠けた記録 | ポリシーに鍵の記載があるか | この例での保存状態の期待値 |
| --- | --- | --- |
| 実行時の受領記録 | あり | `INDETERMINATE`（判定不能） |
| 証明書の状態記録 | あり | `VALID`（有効） |

受領記録は、どの証明書を使ったかを示す。二つ目の例では、期限の特定に証明書の状態記録を必要としない。
ここでの「有効」は保存状態だけを指す。現時点でその操作を受け入れるかは別に判断する。

VSOは必須の記録を受領記録の例とともに明記するよう提案し、比較へのお礼を伝えた。
表に示したのは期待値で、VSOは先方の実装を実行していない。今回の続報で試験結果は増えておらず、
照会、掲載提案、試行提案の集計にも変更はない。

### 記録が3件でも試行が2件しか残っていないことはあるか

VSOの[模擬試験][attempts]では、処理を依頼する側が3回の試行にそれぞれA、B、Cという識別子を付けた。
一方、ログに残ったのはA、A、Cの3件だった。件数とハッシュ値の検査はどちらも通った。
依頼側の一覧と識別子を照合すると、Aの重複とBの欠落が分かった。

この照合で確認できるのは、比較に使った一覧の範囲に限られる。両方から同じ試行が抜けていれば、照合だけでは気づけない。
承認と初回利用の先後関係を確かめるには、別に[時刻の裏付け][receipts]が必要になる。

VSOはこの例を使い、提案した照合で何が分かるかを説明した。依頼ごとに最終判断を1件だけ記録する想定である。
Aの記録が2件あっても、サービスが処理を2回実行したとは限らない。Bの記録が欠けていれば、処理結果は分からない。
利用者の明細に何が反映されたかを確かめるには、依頼とひも付く明細を別に照合する必要がある。この例は試験件数に加えていない。

### 依頼人に届いたのは弁護士が確認した版か

例えば、弁護士が確認した文書には回答期限が「30日以内」とある。その後、AIが作成した要約では「14日以内」に変わっていた。
弁護士が元の文書を確認したという記録だけでは、要約も誰かが確認したのか、依頼人にどのファイルが届いたのかは分からない。

VSOは、確認した版を特定できる記録と、依頼人が実際に閲覧できた内容の記録を別々に残し、照合する方法を提案した。
[架空の公開事例][publication-ja]では、システムは変更の公開を保留したと記録しているが、閲覧者には変更後の文章が見えている。
この観測で食い違いは分かる。誰が変更したかを特定するには別の証拠が要る。

### 承認した送金は実行されたか

[12時06分][before-payments]から[12時26分][before-legal]までに、**16か国で金融機関や協同組合などを監督する45機関**に照会した。
自動返信は2件。送信から1分以内に宛先が一致する受信拒否の通知も届いたが、送信元認証が通らず、元のメールの識別番号もなかった。
12時26分時点でこの1件は到達未確認として保留し、残る44件は担当者からの初回返信を待っていた。
その後4機関から返信があり、うち1件ではVSOが[送金例][three-ja]の趣旨を補足した。
別の1件では[公開資料の案内](#1件の送金と二つの記録)があった。回答待ち42件のうち40件は初回返信を、2件は続報を待っている。

12時26分の集計後、別の2件にも通知が届いた。転送案内1件は前回の集計に含めた。今回は受付登録を知らせる自動通知を1件加えた。
通知を受けた照会はこのグループで計4件、全体では151件から152件に増えた。どちらの照会も担当者からの初回返信を待っている。

AIが作成した送金指図を担当者が承認した。ところが決済事業者からの応答が届かない。
このとき、送金は失敗したと判断できるだろうか。

VSOの[模擬送金][payment-pilot]では、事業者側で既にテスト用の残高が移動していた。
送金を依頼した側がそれを確かめるには、承認とは別の記録が必要だった。

| 段階 | 送金を依頼した側が確認できたこと | 送金結果 |
| --- | --- | --- |
| 事業者からの応答が届かない | 指図に必要な承認記録がそろっていた | 不明 |
| 同じ依頼を再度受け付ける | 元の記録が見つかり、送金指図を再送せずに済んだ | 引き続き不明 |
| 事業者に処理結果を照会する | 指図に対応する受領記録から送金の完了を確認した | 模擬環境で完了 |

実験には架空の利用者と残高を使った。実在する人の承認の検証や銀行を通じた送金は行っていない。

### この保険料を算出したのはどのモデルか

[10時47分][before-insurance]から[12時06分][before-payments]までに、11か国・地域の保険監督当局や自主規制団体など51機関に照会した。
保険会社や仲介業者が社内で承認したAIモデルと、個別の判断に使ったモデルをどのように照合できるかを尋ねた。

12時06分時点で送信は計52通。自動通知8件のうち1件は窓口変更の案内で、公表資料で新しい宛先を確認して1通再送した。
別の機関への照会では、転送先の容量超過を知らせる通知が届いた。送信原本と対応するものの、通知の送信元認証に失敗した。
窓口まで届いたか確認できないため、この1件を回答待ちから外した。この時点では50件が初回返信待ちで、担当者からの返信はなかった。

その後、7機関の担当者から計9通の返信があった。このうち2機関からは、[保険会社の記録][quote-ja]と
[面談記録に残した警告](#警告を出したのはどの版か)について、それぞれ2通目の返信が届いた。
VSOは追加で7通送り、このグループの送信は計59通となった。回答待ち45件のうち43件は初回返信待ち、2件は続報待ちである。

12月22日、1機関から公開の届出資料を検索できる窓口の案内があり、VSOはお礼を伝えて照会を終えた。
特定の届出にモデルの改訂履歴が含まれるかは未確認である。仮に改訂履歴がすべてそろっていても、
個別の見積もりにどの版を使ったかを確かめるには、保険会社の記録が別途必要になる。

以前の照会にも、担当部署への転送と文書の受領を知らせる自動通知が各1件届いた。

保険会社が保険料の算定にモデルAを使うことを承認した。その後、提供元が版名を変えずに中身の異なるモデルBを配布した。
社内で承認したのはどちらか。個別の見積りを作成したのはどちらか。それぞれを確かめるには何が必要だろうか。

VSOの[模擬試験][scope-test]では、AとBの承認記録はどちらも署名が有効だった。
承認対象と起動要求に含まれるファイル一覧のハッシュ値を比べると、承認記録の取り違えが分かる。
実際に起動した版は別の観測記録で確かめる。個々の見積りまで追うには、その実行と見積りを結ぶ記録も必要になる。
この試験では実際の保険データは使っていない。

#### 警告を出したのはどの版か

顧客との面談中に、保険仲介業者が補償不足の可能性を示す警告を記録したとする。
その後、ツールが更新されたが、画面の版番号は変わらなかった。警告を出した版をどう確かめるか。

1. 面談記録の参照番号を使い、その警告の記録を見つける。
2. 警告から該当する実行記録をたどり、実際に使ったソフトウェアの版を特定する。
3. その版を、仲介業者がこの用途に承認した版と照合する。

警告と実行記録の対応が分からなければ、表示された版番号だけでは特定できない。
承認した版と一致しても、警告の内容が正しかったかどうかは別途確認する必要がある。

担当者の初回返信は説明を求めるもので、技術評価は含まれていない。
12月23日、VSOはこの架空の例で照会の趣旨を補足し、公開指針や点検時の確認事項を尋ねた。

12月24日、担当者から2通目の返信が届き、VSOはお礼を伝えて照会を終えた。
仲介業者の社内記録に関する助言やVAPの技術評価は受けていない。上の三つの手順はVSOが示した例である。
この照会は12月17日の行に、1機関、担当者の返信2通、VSOの追加連絡2通として集計した。

#### 更新時のスコアを算出したのはどの版か

12月17日に照会した別の2機関から、22日に初めて担当者の返信が届いた。

- 1機関から対象の保険種目について質問があった。VSOは架空の自動車保険の更新を例に挙げ、
  モデルを段階的に切り替える際、スコアを算出した版をどの記録で特定できるか尋ねた。
- 更新条件の比較について尋ねたもう1機関からは、照会を受け付け、後日回答する予定との連絡があった。VSOはお礼を伝えた。

どちらも続報を待っている。今回の返信にVAPの技術評価は含まれていない。

VSOの例では、モデルAとBが同時に稼働している。配備記録からは、更新時のスコアが記録された時点で
Bが利用可能だったことが分かる。実際にスコアを算出したのはどちらだろうか。
ここでは、各記録を検証でき、同じサービス内で実行IDが重複しないと仮定する。

| 記録 | 読み取れること |
| --- | --- |
| 保険更新の結果 | このスコアに対応する実行IDはR7。 |
| 実行R7の観測記録 | 実行時に読み込んだモデルファイルのハッシュ値がAの値と一致する。 |
| 承認記録 | 保険会社がこの用途にAを承認した。 |

実行IDで結果と観測記録を結び付ける。この対応が分からなければ、承認が有効で配備時刻が正確でも、
スコアを算出した版は特定できない。これは照合方法を示すための例で、実際の保険データは使っていない。

### 事業者がどの複製を削除したか、何で確認できるか

[10時21分][before-retention]から[10時47分][before-insurance]までに、**24か国・地域で個人情報保護を監督する69機関**に各1通を送った。
AIサービスの保存期限が過ぎたときに、どの複製を事業者が削除したかを確認するための記録について尋ねた。

このうち11件に自動通知が届いた。1件は新規照会のメール窓口を常時確認していないとの案内だった。
別の1件は送信原本と対応するものの、送信元の認証に失敗した。自動通知には数え、相手への到達は未確認とした。
10時47分時点で68件が初回返信待ちで、この69件に対する担当者からの返信はなかった。
その後、10機関の担当者から返信があった。直近の返信では事業者向けの公開情報が案内され、演習に対する評価は示されなかった。
VSOはお礼を伝えて照会を終えた。回答待ちの60件のうち57件は初回返信を、3件は続報を待っている。

利用者が文書をアップロードし、AIが複数の下書きを作った。事業者は稼働中のシステムからファイルを削除したと報告した。
バックアップについては何が分かるだろうか。

| 手元にある記録 | そこから分かること |
| --- | --- |
| 保存期限と確認時刻 | 確認時点で期限を迎えていたか |
| 削除依頼の受付記録 | 事業者がどの依頼を受け付けたか |
| 依頼と稼働中のファイルを特定した削除報告 | 事業者が削除したと報告した範囲。バックアップは未確認のまま残る |

[オフライン実験][deletion-review]のRT-01〜03では、同じ署名付き記録を使い、確認時刻だけを期限の前後に動かした。
期限を迎えたかどうかの判定は変わったが、削除を裏付ける記録は増えなかった。架空のデータを使い、実際のサービスには接続していない。
[4通りの比較][copies-ja]では、削除の証拠を同じに保ち、確認したい複製の範囲を変えた。

### 利用者が選んだ料金と申込内容は一致したか

[9時08分の集計][before-utilities]以降、38か国・地域の電力・ガスなどの規制当局78機関に照会した。
初回不達の2件を同じ機関の別の公表窓口に再送し、計80通を送った。10時21分時点では再送先2件への到達は未確認で、
転送済みの案内1件を含む自動通知が5機関から届いていた。

先に照会した公共料金の規制当局の担当者から公表資料の案内が届いた。VSOはお礼を返信し、この件の対応を終えた。
17日分にはこの回答とお礼の各1通を含めた。

家庭向けの料金プランをAIが3つ比較し、手数料の説明文を作ってから申込みを送信したとする。
この過程を検証するため、次の3点について照会した。

| 確認したいこと | 照会件数 | 照合する記録 |
| --- | ---: | --- |
| 選べるプランを漏れなく比較したか | 21 | AIが比較した一覧と、その時点・地域に適用される公表料金表 |
| 利用者が選んだ内容で申し込んだか | 14 | 利用者が同意した条件と、AIが実際に送信した申込条件 |
| 手数料の説明が画面に表示されたか | 43 | AIが生成した文面と、実際に画面に表示された内容の記録 |

[検討例CA-03〜05][tariff-cases]を公共料金に当てはめた。実際のサービスでの試験は行っていない。
表示の記録だけでは、利用者が手数料について理解したかどうかまでは分からない。再送した2件も各1件として、計78件を上の表に示した。

### 公開を保留した後、閲覧者には何が見えたか

12月17日の最初の51件では、メディア規制当局28機関、消費者保護を担う当局など17機関、通信規制当局6機関に、
AIを使って編集した内容を事後に検証するための記録について照会した。
初回に不達となった2件を別の公表窓口へ再送したため、この51件の送信は53通。7時02分の集計時点で自動通知は9通だった。
放送の時刻と映像の版、広告に記載した利用上限と購入時の表示、携帯プランの選択画面に出た契約条件などを取り上げた。

[VSOの模擬試験][publication-ja]では、編集者が利用上限を「週3回」から「週5回」に変更する。
事例A・B・Dでは、判定記録にも公開処理の記録にも「保留」とある。実際の表示について判断できる範囲は、残された画面記録によって変わる。

| 事例 | 模擬試験で別途取得した画面記録 | 未解決の問い |
| --- | --- | --- |
| A | 週3回 | 記録を取る前に一時的に「週5回」と表示されたか。 |
| B | 週5回 | どの操作がその表示を生じさせたか。 |
| D | 記録なし | 実際に何が表示されたか。 |

事例Eでは、公開処理の記録が別の試行に対応していた。画面の「週5回」を特定の操作に結びつけるには、
公開先の変更履歴と試行ごとの識別子が必要になる。いずれも単一のスクリプトで署名のない記録を使った模擬試験で、実際の配信は行っていない。

### 起動の判定に使ったのはどの承認か

[7時02分][before-aviation]から[7時28分][before-medicines]までの間に、民間航空を所管する65機関に照会した。
内訳は63か国・地域で各1機関と、EU、東カリブの広域機関が各1機関。7時28分以降に自動通知が2通増え、この65件で計14通となった。

この照会では、AIモデルの更新時に参照した内部承認を後から確認する方法を尋ねた。
一例として、文書の索引を作るモデルを提供元が同じ版番号のまま差し替えた場合を挙げた。
確認したいのは、システムがどの承認を参照し、実際にどのモデルが起動したかの2点である。

紹介したのは各分野に共通する[VAP草案][draft]と合成データを使った試験である。
航空向けプロファイルは計画段階で、実機や運用中の航空システムを使った試験は行っていない。

[VSOの模擬試験][scope-test]では、同じバージョン番号のビルドAとBに、それぞれ有効な署名付き承認がある。
一方の試行ではAの承認を確認してAを起動した。もう一方ではマニフェストのハッシュ値を照合せず、
Bの承認を受け入れてAを起動した。

どちらの試行でも、保管された承認2件と起動の観測記録は同じだった。判定に使った署名付き承認のハッシュ値を
判定記録に残せば、どちらを使ったかを区別できる。その承認が指すマニフェストをビルドAのものと照合できる。

### 読者がダウンロードできたのはどの版か

[7時28分][before-medicines]から[7時52分][before-maritime]までに、医薬品や医療機器などを所管する58機関に計61通を送信した。
初回に受信を拒否された1件は別窓口に再送し、窓口変更の案内が2回続いた別の1件はその都度指定先に送った。
7時52分までに7機関から自動通知が届いた。

この58件では、[公開に関する演習の事例B][worksheet]を取り上げた。
ある操作の記録には「保留」とある一方、後の画面記録には変更後の文面が残っている。
その文面を実際に反映した操作を特定するには、どの記録が必要だろうか。

例えば、規制当局がファイル名とURLを変えずに申請書を差し替えた場合、一覧画面を日時付きで保存しても、リンクは前後で同じに見える。
どちらの版を取得できたかを確かめるには、取得時刻とともに保存したファイルを公開履歴と照合する方法がある。
また、言語によって更新の時刻が異なる場合に、各翻訳のもとになった原文の版をどう特定するかも尋ねた。

演習の題材は架空のサービスで、患者のデータや当局の業務記録は使っていない。

### 登録内容を変更したのは初回の送信か、再送か

[7時52分の集計][before-maritime]から9時08分までに、70か国・地域の海事当局や船舶登録機関など70機関に照会した。
初回不達の5件を同じ機関の別の公表窓口へ各1通再送し、送信は計75通となった。9時08分時点で8機関から自動通知が届き、担当者からの返信はなかった。
自動通知のうち1件は再送先から届いた。残る4件の再送先への到達は未確認だった。

例えば、AIが船舶の登録事項を変更する申請を送信した。応答を待つ間にタイムアウトしたため、同じ内容を再送した。
後で登録簿を見ると変更は反映されていた。どちらの送信が反映されたかをどう確かめればよいだろうか。

[模擬演習][timeout]では、架空のサービスの利用枠を変更する。最終的な文面は同じでも、確定した書き込みの履歴を見ると違いが分かる。

| 試行 | タイムアウト直後の履歴 | 最終的な履歴 | 記録から分かること |
| --- | --- | --- | --- |
| T4 | 空 | `request-1` | タイムアウト後に初回の書き込みが確定した。 |
| T5 | 空 | `request-2` | 再送によって変更が確定した。 |

VSOは、送信ごとの識別番号を受付記録と処理結果にひも付ける方法を提案した。
演習ではローカルのデータベースに架空の署名なしの記録を保存した。実際の登録システムの試験は行っていない。

### 更新時の署名が有効なら、承認を記録した時刻がわかるか

12月16日[23時19分][last]から[23時46分][baseline]までに、電子署名などの信頼サービスを監督する機関や認定機関を含め、
46か国・地域の46機関に新たに照会した。16日分にはこの46件と別の窓口への再送1通を含めた。

最初のメールが届かなかった2件のうち、1件は別の公開窓口へ再送した。
もう1件は受信拒否と自動返信の両方が届いたため、到達を確認できず回答待ちから外した。
23時46分時点で残る45件は初回返信待ちだった。全46件のうち7件で自動通知を確認した。文書登録と受信拒否に伴う通知が各1件含まれる。

その後、45機関のうち1機関から、仕様案を受け取り照会内容を検討中との連絡があった。この1件は続報待ちとしている。
別の1機関からは保管記録の更新が認証業務の範囲外との説明があり、もう1機関からは電子記録の検証に関する助言はできないとの回答があった。
4機関目からは[二つの受領証][times-ja]についての見解と、検証報告書や存在証明に関する公開規格の案内があった。
残る41件は初回返信を待っている。

AIモデルの公開を承認した署名付き文書、その文書を保管した際の受領証、後日の更新受領証がある。
更新受領証の署名は有効だった。承認の記録と結び付けられるのは、どの時刻だろうか。

[VSOの模擬試験][receipts]では、各署名を検証し、各受領証が参照する署名済みの記録からハッシュ値を計算して受領証の記載と照合した。
[12月17日の再検証記録][recheck]には、二つのハッシュ値の計算に使ったバイト列の内訳を示した。

| 最初の受領証 | 更新受領証の署名 | 最初の受領証との照合 | 承認記録について裏付けられた時刻 |
| --- | --- | --- | --- |
| 原本のまま | 有効 | 一致 | 最初の観測時刻と更新時刻 |
| 時刻を1秒進め、再署名せず | 有効 | 不一致 | どちらも裏付けられず |
| 欠落 | 有効 | 照合できず | どちらも裏付けられず |

時刻を変えると最初の受領証の署名も無効になる。最初の受領証が欠けた場合は、照合する記録が手元にない。
結果を分けて示すことで、記録の矛盾が見つかったのか、検証に必要な資料が不足しているのかがわかる。

VSOは合成データを使い、AIの支援を受けて[9件の試験][receipt-tests]を行った。結果はこの例に限られる。
リポジトリのルートで次のコマンドを実行すると再現できる。

```sh
node --test experiments/ltep/ca01/receipt-controls.test.mjs
```

### 承認がなければモデルの起動を止められるか

12月16日[23時00分][prior]から23時19分までに、50か国・地域の50機関に通信サービスに関する技術照会を送った。表では16日分に含めた。
当初の自動通知13通のうち、8通は受信確認、3通は文書登録の通知、2通は正式な手続きの案内だった。
手続きの案内を受けた2件は、先に進むかをVSOが判断するため回答待ちから外した。その後、転送案内1件が届き、通知は計14件となった。

12月21日、1機関から、この例はAIシステムの動作を追跡し制御する方法に関する一般的な問いだとの回答があった。
所管する具体的な要件との関連が明確でないため、詳しい検討は見送るとのことだった。
また、個別の利用場面でプライバシー上の問題が生じた場合は、別途検討する必要があるとの指摘があった。
VSOはお礼を伝えて照会を終えた。

同日、別の事例についてもう1機関から技術的な意見が届いた。人が承認するまでAIが回答の送信を保留したという
試験記録は、その条件での挙動を示す証拠になり得るとのことだった。適合性を判断するには、利用目的、実際の機能、
適用される要件、実装、実際の運用で得た証拠も考慮する必要があるとの説明があった。

VSOはこの意見を記録し、追加のメールは送らずに照会を終えた。12月16日の行には2機関からの初回返信各1通と、
最初の機関へのお礼1通を含めた。

12月22日、3機関目から、AIツールの新版を稼働させる際の承認管理は所管外との回答があった。
VSOは別のスレッドで届いた回答を元の照会と照合し、お礼を伝えて照会を終えた。技術的な評価はなかった。

4機関目からはアクセシビリティに関する一般向けの資料を紹介された。VSOはお礼を伝え、照会を終えた。
起動記録からは、どの版が動いたかを確認できる。読み上げソフトを使う人がAIの説明に沿ってプランの変更手順をたどれるかは、
起動記録だけでは分からない。読み上げソフトを使う試験はこの模擬試験には含まれない。

このグループの回答待ち44件のうち、42件は初回返信待ち、2件は続報待ち。

以下はVSOが実施した模擬試験である。4機関のいずれからも、この試験の妥当性を検証したとの報告はない。

携帯電話会社が料金プランを説明するAIモデルを更新した。記録には承認と新しいモデルの起動が残っている。
承認がなくても起動した可能性をどう確かめればよいだろうか。

VSOは同じモデルと方針を使い、[承認の扱いが異なる二つの仕組み][controls]を比べた。
一方は許可された場合だけ起動し、他方は判断を記録して結果にかかわらず起動する。どちらの環境も起動できる状態にそろえた。

| 署名付き承認 | 両方に残る判断 | 判断に従う場合の起動回数 | 記録だけの場合の起動回数 |
| --- | --- | ---: | ---: |
| あり | 許可 | 1 | 1 |
| なし | 拒否 | 0 | 1 |

承認があると二つの仕組みは同じ結果を示す。承認を与えない試験で初めて違いが見える。
拒否の結果を確かめるには、判定ログと別に記録した起動の履歴を試行IDで照合する。
起動が記録されていなければ、起動しなかったと結論づける前に、試行の全期間を観測できたか確認する。
[観測が途切れた例](#起動を拒否した後でも処理は始まり得るか)でその理由を示す。
この模擬試験では起動をすべて観測できる。実際の通信事業者のサービスがどのように動くかは確認していない。

VSOはAIの支援を受け、合成データで[8件の試験][control-tests]を行った。
リポジトリのルートで次のコマンドを実行すると再現できる。

```sh
node --test experiments/ltep/ca01/deployment-controls.test.mjs
```

#### モデルの起動と回答の送信をどう見分けるか

モデルが起動して回答案を作っても、サービスが確認のために送信を保留すれば、利用者には回答が届かない。
この場合、モデルはすでに動いている。

VSOは、同じ試行について、承認の記録と次の二つの観測記録を結び付ける方法を提案する。

| 確かめたいこと | 観測する事象 |
| --- | --- |
| 承認前にモデルが起動したか | 対象の版が起動した時刻を記録し、承認との前後関係を確かめる。 |
| 承認前に回答を送信したか | サービスが回答を送信した時刻を記録し、承認との前後関係を確かめる。 |

記録から前後関係を確かめられなければ、順序は不明とする。起動や送信の記録が見当たらない場合は、
その事象が起きなかったと判断する前に、対象期間を通じてすべての経路を観測できていたかを確認する。
上の模擬試験で数えたのはモデルの起動回数である。回答の送信や人による確認は試験していない。

### 起動を拒否した後でも処理は始まり得るか

12月16日[22時40分][previous]から23時00分までに、46か国・地域でエネルギー・公益事業を監督する47機関に新たに照会した。
表では16日分に含めた。1通は宛先が無効で届かなかった。残る46件は初回返信待ちで、このうち11件に自動受付が届いた。

電力会社が検針値を人の目で確かめる間、AIによる請求内容の説明を保留したとする。
オンラインの窓口では起動を拒否したが、待ち行列の依頼を処理する別の経路もある。
後から処理が始まらなかったと言うには、何を確認する必要があるだろうか。

[VSOの模擬試験][execution]では、二つの試行で検証者が見られる記録は同じだった。

| 処理経路 | 前半 | 後半 |
| --- | --- | --- |
| 直接呼び出し | 起動を観測せず | 起動を観測せず |
| 待ち行列 | 起動を観測せず | 観測記録なし |

一方の試行では処理は一度も始まらなかった。もう一方では記録のない後半に待ち行列から起動した。どちらにも同じ拒否記録が残った。
この表から言えるのは、**観測できた三つの区間で起動を確認しなかった**ことまでだ。
このモデルの全範囲で起動がなかったと判断するには、残りの区間にも有効な観測記録が必要になる。

記録がそろっていても、システムが起動できない状態なら許可しても拒否しても起動回数はゼロになる。
そこでVSOは、起動できる条件をそろえて許可と拒否だけを切り替えた。許可された処理だけが起動できる設定では、許可時に1回起動し、拒否時には起動しなかった。

VSOは合成データを用い、AIの支援を受けて[9件の試験][execution-tests]を行った。リポジトリのルートで次のコマンドを実行すると再現できる。

```sh
node --test experiments/ltep/ca01/execution-evidence.test.mjs
```

### 回答の到着時刻から何がわかるか

16日に先に照会した38機関（29か国・地域）には、AIを使う前に有効な許可を確認できたかを検証する方法を提案した。
[VSOの合成データによる例][example]では、時点10で利用を許可する第1版に代わり、許可を撤回する第2版が発効する。
システムは時点11で第1版の回答を受け取り、時点12で判断する。

| 照会先が記録を読み取った時点 | 変更履歴との照合でわかること |
| --- | --- |
| 時点8 | 読み取ったときには最新だった。回答が届くまでに許可が撤回された。 |
| 時点10 | 読み取ったときにすでに古い情報だった。 |

到着時刻は同じでも、照会先での読み取り時刻がわかれば両者を区別できる。
正しい第2版の回答でも、時点13に届けば判断に間に合わない。到着と判断がともに時点12なら、記録だけでは前後関係がわからない。
判断前に届いていても、システムが実際にどの回答を使ったかを確かめるには別の証拠が要る。

VSOはAIの支援を受けて[8件の模擬試験][tests]を行った。リポジトリのルートで次のコマンドを実行すると再現できる。

```sh
node --test experiments/ltep/ca01/authority-lookup.test.mjs
```

### 検証を実行して何が分かるか

[集計基準案](./2026-12-29-counting-criteria-revision-2.md#日本語)への公開意見で、独立に開発した
検証器が要件を満たす場合、VSOの試験入力を使っても2Bだけに数える案が出た。
対象の仕様とプロファイル、開発者が実装前に見た資料、実行時に参照できた期待値を
それぞれ記録するという提案だ。

例では検証器がSCITTの受領証を調べ、追加入力24件のうち5件で拒否を返した。
この5件は実行済みだが、VSOの `receipt_math` 欄は `not_checked` で、照合に使える
基準値がない。この検査について一致・不一致のどちらにも数えられない。
報告方法への意見であり、基準や集計値に変更はない。

### 集計の範囲

VSO自身の記録に基づき、規制当局、イノベーション支援窓口、研究機関などへの照会と、関連するVCPのやり取りを集計した。
[規制当局への提出に関する集計基準案][criteria]は別途証拠を求めている。本資料で規制当局への提出件数は算出していない。
承認、採用、実装、適合を示すものではない。個別の宛先や通信内容は非公開とした。

[draft]: ../spec/v1.2/VAP_Framework_Specification.md
[copies]: 2026-12-19-vap-enquiry-follow-ups.md#which-copies-does-a-deletion-record-cover
[copies-ja]: 2026-12-19-vap-enquiry-follow-ups.md#削除記録はどの複製を対象にするか
[times]: 2026-12-19-vap-enquiry-follow-ups.md#which-times-can-a-reviewer-report
[times-ja]: 2026-12-19-vap-enquiry-follow-ups.md#どの時刻を報告できるか
[three]: 2026-12-19-vap-enquiry-follow-ups.md#three-other-replies
[three-ja]: 2026-12-19-vap-enquiry-follow-ups.md#ほかの3件の返信
[deletion]: 2026-12-19-vap-enquiry-follow-ups.md#deletion-after-an-account-change
[deletion-ja]: 2026-12-19-vap-enquiry-follow-ups.md#アカウント変更後の削除
[research]: 2026-12-19-vap-enquiry-follow-ups.md#what-can-a-gap-in-observation-hide
[research-ja]: 2026-12-19-vap-enquiry-follow-ups.md#観測に抜けがあると何を見落とすか
[previous-0202]: https://github.com/veritaschain/vap-spec/blob/ddbf99263c1be7004574e247450794d55af79e1f/disclosures/2026-12-16-vap-enquiries.md
[quote]: 2026-12-19-vap-enquiry-follow-ups.md
[quote-ja]: 2026-12-19-vap-enquiry-follow-ups.md#日本語
[wording]: 2026-12-18-vap-enquiry-updates.md#was-the-check-run
[wording-ja]: 2026-12-18-vap-enquiry-updates.md#確認を実施したか
[updates]: 2026-12-18-vap-enquiry-updates.md
[updates-ja]: 2026-12-18-vap-enquiry-updates.md#日本語
[separate]: 2026-12-18-vap-enquiry-updates.md#separate-group
[separate-ja]: 2026-12-18-vap-enquiry-updates.md#別集計
[previous-0850]: https://github.com/veritaschain/vap-spec/blob/707902f69edaf27cd597c53a396696e77ce02ed9/disclosures/2026-12-16-vap-enquiries.md
[review]: 2026-12-18-vap-review-questions.md
[review-ja]: 2026-12-18-vap-review-questions.md#日本語
[previous-am]: https://github.com/veritaschain/vap-spec/blob/7772ffa347e4ee0587a38fde5040b496a9ed10f0/disclosures/2026-12-16-vap-enquiries.md
[follow-ups]: 2026-12-18-vap-follow-ups.md
[follow-ups-ja]: 2026-12-18-vap-follow-ups.md#日本語
[previous-replies]: https://github.com/veritaschain/vap-spec/commit/95c8f6600c355d6a213527521ecd8a2012f2e99c
[attempts]: ../experiments/ltep/ca01/first-party-results.md#attempt-coverage-and-custody
[before-clarification]: https://github.com/veritaschain/vap-spec/commit/1aeebf95dd91d5ebf6fea15eb422bfa66f771db5
[before-legal]: https://github.com/veritaschain/vap-spec/commit/5af4a19f077889397f5d026feb1e1448e2225d11
[earlier]: 2026-12-14-vap-outreach.md
[previous]: https://github.com/veritaschain/vap-spec/commit/70100c4bb8fdb7407233a9360101b7909c6f1097
[prior]: https://github.com/veritaschain/vap-spec/commit/6012d4975da5634a901fd13a00c82b712f0c7eb5
[last]: https://github.com/veritaschain/vap-spec/commit/69b90ebbbfef02d38455e3da721cfea396b02444
[baseline]: https://github.com/veritaschain/vap-spec/commit/ca17ec1ee3fdecd9ce16dea0001f93de26223b84
[previous-count]: https://github.com/veritaschain/vap-spec/blob/8e8a1e6be6d0fde1dbd0f2802a54a3a00bcd30fc/disclosures/2026-12-16-vap-enquiries.md
[scope-test]: ../experiments/ltep/ca01/first-party-results.md#approval-scope
[recheck]: ../experiments/ltep/ca01/first-party-results.md#recheck-on-17-december-2026
[before-aviation]: https://github.com/veritaschain/vap-spec/commit/18382d69aa5db73a61759a43f1313c4e794f70b3
[before-medicines]: https://github.com/veritaschain/vap-spec/commit/65bb4eaf5168c9cb1d9513c373af2fced61b22f4
[before-maritime]: https://github.com/veritaschain/vap-spec/commit/ccadde9de9e61cca5e4dbd38c4dd1cc46ccf61cd
[before-utilities]: https://github.com/veritaschain/vap-spec/commit/47e32b5d1ed2953f2bb107b72b19c556dbd47765
[before-payments]: https://github.com/veritaschain/vap-spec/commit/865b360ec0f3363325b571f2ec46c487d8dc3bb1
[payment-pilot]: ../experiments/payment-authorization-pilot/README.md#read-the-two-results-separately
[before-insurance]: https://github.com/veritaschain/vap-spec/commit/b82a0bb246186a4a3a8b4bd94f591a14f9bee402
[before-retention]: https://github.com/veritaschain/vap-spec/commit/5b9e80a775037682875cb391ca3b402ab6e155a7
[deletion-review]: ../experiments/incident-retention-adapter/README.md
[tariff-cases]: ../proposals/consumer-agent-evidence/README.md
[timeout]: ../experiments/publication-review/for-review/README.md#timeout
[worksheet]: ../experiments/publication-review/for-review/README.md#publication
[morning]: https://github.com/veritaschain/vap-spec/commit/77fc2b1e5b2c1efb9b2cc2604e13c63bff49f035
[publication]: ../experiments/publication-review/README.md
[publication-ja]: ../experiments/publication-review/README.md#日本語
[receipts]: ../experiments/ltep/ca01/first-party-results.md#receipt-controls
[receipt-tests]: ../experiments/ltep/ca01/receipt-controls.test.mjs
[controls]: ../experiments/ltep/ca01/first-party-results.md#deployment-controls
[control-tests]: ../experiments/ltep/ca01/deployment-controls.test.mjs
[execution]: ../experiments/ltep/ca01/first-party-results.md#execution-evidence
[execution-tests]: ../experiments/ltep/ca01/execution-evidence.test.mjs
[example]: ../experiments/ltep/ca01/first-party-results.md#authority-lookups
[tests]: ../experiments/ltep/ca01/authority-lookup.test.mjs
[criteria]: 2026-10-24-counting-criteria.md#4-submission-to-a-regulatory-authority
[viewer-guide]: https://github.com/veritaschain/vcp-explorer-gui/blob/0db4cac4192b4d847ba083f6d4f2afa298927bd8/README.md
[viewer-setup]: https://github.com/veritaschain/vcp-explorer-gui/blob/0db4cac4192b4d847ba083f6d4f2afa298927bd8/docs/EVIDENCE_DEMO_INTEGRATION.md
