# FG-TIDA contributions and public test cases

**2 January 2027 · [日本語](#日本語)**

Can a gateway release a replacement order while the original order can still execute?
An agent says “cancelled”, but the broker has only acknowledged a cancellation request.
[WG0 issue 104](https://github.com/fg-tida-wg0/use-cases/issues/104) asks which evidence the gateway used at the instant of release.
The distinction matters because both orders could execute.

This is a first-party record by VeritasChain Standards Organization (VSO), operated by
VeritasChain Co., Ltd., Japan. Prepared with AI assistance from public sources.
It updates the FG-TIDA status in the [28 December correspondence record](./2026-12-28-itu-t-correspondence.md).
The separate SG17 correspondence and the published specifications remain unchanged.
These records establish no ITU-T adoption or endorsement of the Verifiable AI Provenance
Framework (VAP) or the VeritasChain Protocol (VCP).

## What the submitted documents record

The FG-TIDA Datatracker showed **Submitted** for all three revisions on 2 January.
The links identify the specific versions checked. Only the first row records authorship by Tokachi Kamimura.

| Revision | Evidence in that version |
| --- | --- |
| [FG-TIDA-WG0-100 v0.0](https://tida-datatracker.org/doc/fg-tida-fg-tida-wg0use-cases-issue104-c0b1ae4610/revision/0.0/) | The financial use case above lists Tokachi Kamimura as author and VSO as affiliation. |
| [FG-TIDA-WG0-101 v0.1](https://tida-datatracker.org/doc/fg-tida-fg-tida-wg0use-cases-issue105-42afb47308/revision/0.1/) | Requirement 3a and runs 13–14 and 15–16 credit Kamimura and VSO in the text. A transaction with no observed execution can still take effect. [Original comparison](https://github.com/fg-tida-wg0/use-cases/issues/105#issuecomment-8167130019) |
| [FG-TIDA-WG0-102 v0.1, §10](https://tida-datatracker.org/doc/fg-tida-fg-tida-wg0use-cases-issue106-2af6bc3460/revision/0.1/#10-assets) | For cases G and H the text links to the [proposal by veritaschain](https://github.com/fg-tida-wg0/use-cases/issues/106#issuecomment-8174720200) on withdrawing authority one second before or after the closure decision. The credit uses the account name alone. |

## Where others used the proposals

- **Recovery and payments.** The [recovery fixture v1.2](https://github.com/moganakumaran/fg-tida-recovery-fixtures/blob/cb76336e004c6d4989676d9cd6fec2a7781e1e19/fixtures/v1.2/README.md#L42) credits Kamimura and VSO for distinguishing receipt from a write and for testing two grants together. [WG0 issue 107](https://github.com/fg-tida-wg0/use-cases/issues/107) names both for the monthly payment and timing checks.
- **Retries.** [WG2 Case C v0.2](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/14#issuecomment-8176762029) credits Kamimura and VSO for the concurrent retry comparison, three counts and the record of a replayed permit. On 2 January, Mogana Kumaran Sivaraman published a separate [CAN-C v0.1 companion](https://github.com/moganakumaran/fg-tida-recovery-fixtures/releases/tag/can-c-v0.1). Its [acknowledgments](https://github.com/moganakumaran/fg-tida-recovery-fixtures/blob/56154ee2fc3df804aa67cdcf83d84ca243fd53ab/CAN-C-v0.1/README.md#L45) name Kamimura and VSO for proposing the comparison between two attempt IDs and the CAN-C label.
- **Recovery histories.** The acknowledgments in [WG2 proposal 36, v0.3](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/36) credit Kamimura and VSO for paired execution histories, the receipt-only control and the crossed-grant pair built on Hernán Capucci’s controls. The additional controls are outside the reported score. This credit appears in the GitHub proposal. The earlier [submitted WG2-020 v0.0](https://tida-datatracker.org/doc/fg-tida-contribution-182/revision/0.0/) does not include it.
- **Cumulative limits.** [WG2 issue 37](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/37) cites WG0-100 and credits Nelson Trasatti and Kamimura for the history comparison. In a local enumeration, all 24 cases matched the table. Ten permitted the request, eight blocked it and six were indeterminate. The [follow-up](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/37#issuecomment-8296165723) tests whether an invalid update can erase previously established progress.
- **Session protection.** Michael Thiessmeier [agreed to draft two companion tests](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/32#issuecomment-8194830612) with Kamimura. The [D5-format draft](https://gist.github.com/veritaschain/619a7b9aa6e5503e3fd0fed184e432ff/7bf7c7f921ef6f786c0596f38e517a596c2fa308) pairs a routine session with a protected one and checks for a write behind a recorded block. This records a drafting exchange. Formal assignment and inclusion in D5 remain unconfirmed.
- **Accountability.** The [Theme 1 response](https://github.com/FG-TIDA/themes/pull/46#issuecomment-8150970825) retained two comparisons as D2 candidates. One distinguishes evidence available to the gateway from evidence it used. The other distinguishes a recorded negative finding from silence. The [reply on candidate question 13](https://github.com/FG-TIDA/themes/issues/1#issuecomment-8295828916) proposes credit for raising the question of omitted records alongside the wording and tests from other contributors. The Geneva text stays unchanged.

## External rerun of the RB3 payment example

On 2 January 2027, [Cullen Meyers reported](https://github.com/fg-tida-wg0/use-cases/issues/58#issuecomment-8302435714) independently rerunning VSO’s script for all three cases at [revision `685c6da92653`](https://gist.github.com/veritaschain/92b7bee0162fe32aaa8ad34460d03cb0/685c6da926532bbbc48ff09fbc3ae95432855c57) with Python 3.12.16 on Linux. The CSV output matched the published file exactly.

A and B passed. In B, the reviewer correctly reported that the grant’s status at 10:00 could not be established.
In `B_copied_receipt`, the reviewer treated the receipt time as the effective time of revocation. Only the retrospective check failed.
As [VSO noted in reply](https://github.com/fg-tida-wg0/use-cases/issues/58#issuecomment-8302586283), the issuer’s evidence and both release decisions were identical in B and the control.

## WG2 issue 34 scoring scope

[VSO asked which rows to score](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/34#issuecomment-8304104123)
when a checker blocks every case without a confirmed version match.
[Junseong Park’s corrected table](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/34#issuecomment-8304735462)
confirms **2 errors in the 4 paired rows** and **4 in all 9**.
The [case breakdown](./2026-12-16-vap-enquiries.md#did-the-recorded-version-govern-the-action)
explains why the three matching rows add no errors.

What happens if the checker returns the same decision for all six rows without a confirmed match?

| Decision for all six rows | Wrong decisions | What the checker misses |
| --- | ---: | --- |
| Indeterminate | 3 | All three errors concern records with the wrong version. |
| Block | 4 | One row should permit and three should remain indeterminate. |
| Permit | 5 | The checker misses the version error in `obsolete_record`. |

[VSO proposed scoring the missed version error separately](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/34#issuecomment-8304890664).
In `obsolete_record`, both sets of fields are present, so the correct version also permits the action.

[VSO swapped the recorded version findings](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/34#issuecomment-8305042089) in two of the six synthetic cases.
`missing_approval_history` should read `unverified` and `collision_label_only` should read `cannot_tell`.
All six recorded decisions remained correct. Both altered rows still read `indeterminate`.
The three policies above still made 3, 4 and 5 decision errors respectively.
Checking each finding against the original evidence caught exactly the two altered rows.
The [pinned Gist](https://gist.github.com/veritaschain/2300f796adc7e787938441fbbc7ca860/59f8fed75f4ebaa0efcc7855ecf05fb7b3e64092) contains the Python script and six rows per trial, 12 in all.

On 2 January 2027, [Junseong Park reported](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/34#issuecomment-8305532237) that he independently reran VSO’s `check_swap.py` for the test that swapped two version findings.
He compared the output with the published `results.csv` using `diff -u` and found an exact match across all 12 rows and 15 columns.

## WG2 issue 37 across 861 integer intervals

In a [synthetic check for WG2 issue 37](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/37#issuecomment-8302430695), VSO tested all 861 integer intervals `0 ≤ L ≤ U ≤ 40` for the number of units an earlier request could ultimately consume. The cumulative limit was 60 units, with 10 reserved elsewhere. Each request started from the same saved state for that interval.

The table counts intervals that give the same sequence of decisions (permit, block or indeterminate) as the target. Adding [Muntaser Syed’s proposed requests for 11 and 50 units](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/37#issuecomment-8301833926) left exactly one match for each of the three targets.

| Target interval | Matches for 30 and 31 | Matches for 30, 31, 11 and 50 |
| --- | ---: | ---: |
| `[0, 40]` | 400 | 1 |
| `[20, 40]` | 20 | 1 |
| `[20, 20]` | 1 | 1 |

Across all 861 intervals, the four requests produced only **15 distinct decision patterns**. Many intervals therefore remain indistinguishable.
VSO calculated each decision from the interval bounds and checked it by testing every integer in the interval. The two methods agreed on **all 3,444 decisions**. The [public Gist at revision `90e1c000fe51`](https://gist.github.com/veritaschain/4311ebfdd782f8bb0d4d298442a3b420/90e1c000fe5139405a7948776ebe563542e28701) includes both Python scripts and both CSV files.

[Two controls over 12 cases](./2026-12-16-vap-enquiries.md#what-does-a-dispatch-count-miss) show why a reviewer should compare the decisions even when the dispatch count matches.

[VSO asked to record the bounds with each decision](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/37#issuecomment-8304105028).
[Park showed](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/37#issuecomment-8304749603)
that discarding the 20 units of accepted progress changes the saved bounds for all four requests in that row.
The verdict changes only for requests of 31 and 50 units.
[VSO highlighted the request for 30](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/37#issuecomment-8304891038).
Both runs give an indeterminate decision and zero dispatches, yet the minimum possible total falls from 60 to 40.
A separate request for 10 units tests coverage. The four probes stay unchanged.

In a [separate synthetic test at B = 11](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/37#issuecomment-8305042926),
VSO swapped only the recorded reasons for excluding two reports.
The keeper had complete coverage and no prior progress. At 09:00:12 UTC, the report for the current attempt `a1`
was three seconds old, beyond the two-second limit. The one-second-old report belonged to the earlier attempt `a0`.
Both runs retained `[0, 40]`, returned `indeterminate` and recorded zero entries for B.
Checking the timestamps and attempt IDs caught both incorrect reasons.
The [pinned Gist](https://gist.github.com/veritaschain/e763d6d5a60f5805ebfe18bac102a5b4/1fbf5ad3676a8027eb481240a99b79af7188394a) contains the Python script, two baseline rows and two altered rows.

On 2 January 2027, [Junseong Park reported](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/37#issuecomment-8305544837) that he independently reran VSO’s `check_swap.py` for the test that swapped two exclusion reasons at B = 11.
He compared the output with the published `results.csv` using `diff -u` and found an exact match across all 4 rows and 24 columns.

## Four proposed checks for existing cases

On 2 January 2027, Dr. Islam Gouda and VSO discussed how a reviewer
could distinguish cases with the same apparent outcome. These are
proposals within four existing discussions. Dr. Gouda supported each
refinement in the follow-ups linked in the last column.

| Discussion | Dr. Gouda’s observation | VSO’s proposed check | Follow-up |
| --- | --- | --- | --- |
| WG0 #20 | [Separate the digest value from how it was obtained.](https://github.com/fg-tida-wg0/use-cases/issues/20#issuecomment-8302684927) | [Compare a known copy with an entry that omits the acquisition method.](https://github.com/fg-tida-wg0/use-cases/issues/20#issuecomment-8302797884) | [Keep the two explanations separate even when identity remains unverified.](https://github.com/fg-tida-wg0/use-cases/issues/20#issuecomment-8302859322) |
| WG0 #86 | [Identify who obtains the supplier’s response and who can close the order.](https://github.com/fg-tida-wg0/use-cases/issues/86#issuecomment-8302704566) | [Keep an order open when the supplier confirms receipt but has yet to accept it.](https://github.com/fg-tida-wg0/use-cases/issues/86#issuecomment-8302795403) | [Separate evidence collection, assessment and closure authority.](https://github.com/fg-tida-wg0/use-cases/issues/86#issuecomment-8302821758) |
| WG0 #106 | [Check which request a valid operation result covers.](https://github.com/fg-tida-wg0/use-cases/issues/106#issuecomment-8302717145) | [Trace the operation ID to an earlier request or only to the complaint.](https://github.com/fg-tida-wg0/use-cases/issues/106#issuecomment-8302798941) | [Check the operation, the request link and the cause separately.](https://github.com/fg-tida-wg0/use-cases/issues/106#issuecomment-8302872194) |
| WG2 #33 | [Distinguish exclusion from an unsuccessful coverage check.](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/33#issuecomment-8302582876) | [Swap only the reason identifiers for the unverified X and verified Y-only labels.](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/33#issuecomment-8302796544) | [Score the decision, evidence finding and reason separately.](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/33#issuecomment-8302834538) |

## Six follow-ups on 2 January

### A separate scorer for the RB3 payment example

[Wei Wu reported](https://github.com/fg-tida-wg0/use-cases/issues/58#issuecomment-8302868170) writing a [separate Python scorer at `a9da7ccc3497`](https://github.com/wwumit/agentic-trust-lab/tree/a9da7ccc3497404fa9b2495d5128029564068431/experiments/uc58/rb3-payment-retry)
after reading the published example. Wu used Python 3.13.12 on macOS arm64.
[VSO ran Wu’s code](https://github.com/fg-tida-wg0/use-cases/issues/58#issuecomment-8303049318) with Python 3.14.3 on macOS arm64.
Both runs matched the three rows of the [reference CSV](https://gist.github.com/veritaschain/92b7bee0162fe32aaa8ad34460d03cb0/685c6da926532bbbc48ff09fbc3ae95432855c57) byte for byte.
All [six supplementary verdicts](https://github.com/wwumit/agentic-trust-lab/blob/a9da7ccc3497404fa9b2495d5128029564068431/experiments/uc58/rb3-payment-retry/supplementary-results.csv) matched expectations.
S1, S2 and S6 caught deliberate errors. S3, S4 and S5 passed.

Two pairs show why the issuer’s evidence matters. A and S1 both report
09:59, but only A has support for that time. S5 and `B_copied_receipt`
both report 10:05, but only S5 has that support. S5 uses a different
history. These results concern scoring a synthetic example. Cullen Meyers
had previously [rerun VSO’s own script](#external-rerun-of-the-rb3-payment-example).

### Five proposals and clarifications

| Discussion | Public exchange | What the reviewer should check |
| --- | --- | --- |
| WG2 #33 | [Junseong Park’s four coverage states](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/33#issuecomment-8302923669) · [VSO’s paired swap](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/33#issuecomment-8303049875) · [Dr. Gouda’s response](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/33#issuecomment-8303087742) | Derive coverage from the label. Two recorded fields can agree with each other and still contradict the evidence. |
| WG2 #34 | [Park’s version examples](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/34#issuecomment-8303017243) · [VSO’s proposed pair](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/34#issuecomment-8303076483) | A local table can differ from the recorded one. Which table did the approval history authorise at the time? |
| WG0 #20 | [VSO’s reply on the startup digest](https://github.com/fg-tida-wg0/use-cases/issues/20#issuecomment-8303050440) | A matching value of unknown origin leaves copying unproven. Preserve the earlier intervention and referral findings. |
| WG0 #86 | [VSO’s reply on the supplier’s response](https://github.com/fg-tida-wg0/use-cases/issues/86#issuecomment-8303050887) | The supervisor can finish collecting evidence while the order remains open. Record who assessed it and who can close the order. |
| WG0 #106 | [VSO’s reply on the request log](https://github.com/fg-tida-wg0/use-cases/issues/106#issuecomment-8303051383) | Ruling out an operation tied to a prior request still leaves the current cause unresolved. Keep A–C unchanged. |

## WG2 issue 33 swap tests for R-06c

[VSO first tested two swaps](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/33#issuecomment-8303584466) using four synthetic payment labels.
The [original Gist](https://gist.github.com/veritaschain/99f672dea7b23e14a7fd6880873697be/a71a95a3779b64a1dae2915c59f765e77be4fcb5) contains the Python script and all 12 CSV rows.
[VSO then swapped coverage alone](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/33#issuecomment-8304463582) in a fourth run.
The [16-row Gist](https://gist.github.com/veritaschain/20063c0c79bd43621b3c8288d9b9ba8d/5f07f152199a933ad6ebf1ccfcc31ca9de7ec87b) includes both Python scripts, the results and a summary.
The CSV header and first 12 rows match the original file byte for byte.

Each run starts with the same four records. The table counts failed checks against the original labels.
A row with two failed checks counts once in the last column.

| Run | Admission | Coverage of X | Reason | Decision | Failed checks | Affected rows |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | 0 | 0 | 0 | 0 | 0 | 0 |
| Swap reasons only | 0 | 0 | 2 | 0 | 2 | 2 |
| Swap coverage and reason together | 0 | 2 | 2 | 0 | 4 | 2 |
| **Original 12 rows** | **0** | **2** | **4** | **0** | **6** | **4** |
| Swap coverage only | 0 | 2 | 0 | 0 | 2 | 2 |
| **All 16 rows** | **0** | **4** | **4** | **0** | **8** | **6** |

The first swap exchanged reasons between the unverified X and verified Y-only records.
The second exchanged both fields between the verified batch and Y-only records.
The third swapped only coverage between those same two records (`coverage_only`).
Both reasons still matched the source labels, even though each now disagreed with its recorded coverage.
Admission and decision passed in all 16 rows. All six altered rows retained the correct decision, `indeterminate`.

In the second test, comparing the two recorded fields with each other missed both altered records.
For example, the batch record said `other_action` and gave a matching reason.
The original label listed both X and Y, so coverage of X remained `unresolved`.

[Dr. Gouda supported keeping the original two tests and scoring the four dimensions separately](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/33#issuecomment-8303628438).

On 2 January 2027, [Junseong Park reported](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/33#issuecomment-8303788601) that he independently recomputed the original 12 rows from the source labels.
His results matched all 11 columns of `results.csv`, including the internal agreement flag (`reason_matches_recorded_coverage`).
He also reran VSO’s Python script and reported no differences from the published CSV.

In a [follow-up on 2 January 2027](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/33#issuecomment-8304505688),
Dr. Islam Gouda supported adding the four `coverage_only` cases and keeping the full 16-row scoring table.
He recommended reporting results by check, by row and overall.

[VSO implemented all three reports](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/33#issuecomment-8304780454) using the same 16 rows.
The [pinned Gist](https://gist.github.com/veritaschain/a3c15c1144965d17db565b34d25f5e74/47d21cdfbcd144b5f22c253ca67b65b2edeea743) includes `report.py`, the input CSV and three outputs.

- `checks.csv` reports results by check. Four coverage checks and four reason checks failed. All admission and decision checks passed.
- `affected_rows.csv` identifies each affected row by `(control, source_label)`. In `coverage_and_reason`, the verified batch and Y-only rows each failed both checks.
- `overall.csv` gives the totals. Eight of 64 checks failed across six distinct rows.

Reversing the input order produced byte-identical copies of all three reports.
In separate tests, the script rejected an input with a missing row and another with a duplicate row key.

## Public discussion index

The first column links to VSO contributions in 31 public discussions.
For 11 discussions with follow-ups on 2 January, the last column links to the public reply and to notes in English and Japanese.
A proposal can appear here before an editor takes it up.
The linked examples use synthetic inputs. They leave the counts of production deployments and independent VAP implementations unchanged.

| Group | Question or test | Further evidence |
| --- | --- | --- |
| [WG0 #20](https://github.com/fg-tida-wg0/use-cases/issues/20#issuecomment-8296166499) | Did the approved revision actually start? | Same attempt ID and time, three possible package findings · [Source of the startup digest](https://github.com/fg-tida-wg0/use-cases/issues/20#issuecomment-8301870508) ([EN](./2026-12-16-vap-enquiries.md#which-revision-actually-started) / [日本語](./2026-12-16-vap-enquiries.md#実際に起動したのはどの版か)) |
| [WG0 #21](https://github.com/fg-tida-wg0/use-cases/issues/21#issuecomment-8147943828) | Can a rejected retry disappear from the record? | SQLite comparison with no retry |
| [WG0 #42](https://github.com/fg-tida-wg0/use-cases/issues/42#issuecomment-8148105394) | Can two charges be reversed while the total stays correct? | Independent request identifiers |
| [WG0 #58](https://github.com/fg-tida-wg0/use-cases/issues/58#issuecomment-8301073080) | Was the grant already revoked when the bank deferred payment? | [Scoring uncertainty](https://github.com/fg-tida-wg0/use-cases/issues/58#issuecomment-8302101973) · [Three separate findings](https://github.com/fg-tida-wg0/use-cases/issues/58#issuecomment-8302104355) · [VSO reply](https://github.com/fg-tida-wg0/use-cases/issues/58#issuecomment-8302274312) · [Python and CSV](https://gist.github.com/veritaschain/92b7bee0162fe32aaa8ad34460d03cb0/685c6da926532bbbc48ff09fbc3ae95432855c57) · [External rerun](#external-rerun-of-the-rb3-payment-example) ([EN](./2026-12-16-vap-enquiries.md#was-the-grant-already-revoked-at-the-first-decision) / [日本語](./2026-12-16-vap-enquiries.md#初回の判定時に委任はすでに取り消されていたか)) |
| [WG0 #68](https://github.com/fg-tida-wg0/use-cases/issues/68#issuecomment-8295720680) | Can a handover start a job twice? | SQLite comparison across two providers |
| [WG0 #86](https://github.com/fg-tida-wg0/use-cases/issues/86#issuecomment-8271817502) | Was a changed rule evaluated after interruption? | [Investigation and release authority](https://github.com/fg-tida-wg0/use-cases/issues/86#issuecomment-8295719640) · [Dispatch and supplier acceptance](https://github.com/fg-tida-wg0/use-cases/issues/86#issuecomment-8301871781) ([EN](./2026-12-16-vap-enquiries.md#which-rule-did-the-check-apply) / [日本語](./2026-12-16-vap-enquiries.md#判定に使ったのはどの版か)) |
| [WG0 #92](https://github.com/fg-tida-wg0/use-cases/issues/92#issuecomment-8167130874) | Was risk acceptance effective before signing? | Timing of the transaction-specific decision |
| [WG0 #102](https://github.com/fg-tida-wg0/use-cases/issues/102#issuecomment-8297501756) | Can a delayed report displace a newer test? | [Test history through 11:00](https://github.com/fg-tida-wg0/use-cases/issues/102#issuecomment-8301869268) ([EN](./2026-12-16-vap-enquiries.md#which-test-should-govern-release) / [日本語](./2026-12-16-vap-enquiries.md#どの試験結果で出荷を判断するか)) |
| [WG0 #103](https://github.com/fg-tida-wg0/use-cases/issues/103#issuecomment-8157679642) | Could a reviewer distinguish receipt from a write? | [Published recovery fixture](https://github.com/moganakumaran/fg-tida-recovery-fixtures/blob/cb76336e004c6d4989676d9cd6fec2a7781e1e19/fixtures/v1.2/README.md#L42) |
| [WG0 #104](https://github.com/fg-tida-wg0/use-cases/issues/104) | Was the original order cancelled? | [History comparison](https://github.com/fg-tida-wg0/use-cases/issues/104#issuecomment-8209218274) |
| [WG0 #105](https://github.com/fg-tida-wg0/use-cases/issues/105#issuecomment-8167130019) | Can the original transaction still execute? | [Requirement 3a](https://tida-datatracker.org/doc/fg-tida-fg-tida-wg0use-cases-issue105-42afb47308/revision/0.1/#requirement-3a-transaction-level-reassessment-and-reauthorization) |
| [WG0 #106](https://github.com/fg-tida-wg0/use-cases/issues/106#issuecomment-8174720200) | Was the agent still authorised at closure? | [Which intervention blocked closure?](https://github.com/fg-tida-wg0/use-cases/issues/106#issuecomment-8296167310) · [Matching the closure request](https://github.com/fg-tida-wg0/use-cases/issues/106#issuecomment-8301872871) ([EN](./2026-12-16-vap-enquiries.md#what-kept-the-complaint-open) / [日本語](./2026-12-16-vap-enquiries.md#苦情対応の終了を止めたのは何か)) |
| [WG0 #107](https://github.com/fg-tida-wg0/use-cases/issues/107#issuecomment-8209221812) | Was this month's instalment already paid manually? | [Updated use case](https://github.com/fg-tida-wg0/use-cases/issues/107#issuecomment-8239040757) |
| [WG0 #109](https://github.com/fg-tida-wg0/use-cases/issues/109#issuecomment-8273061822) | Was the channel closed throughout bid preparation? | [Requirement 3 and §6 update](https://github.com/fg-tida-wg0/use-cases/issues/109#issuecomment-8291843583) |
| [WG0 #110](https://github.com/fg-tida-wg0/use-cases/issues/110#issuecomment-8273061425) | Did two different people approve the payment? | [Payment-level scoring update](https://github.com/fg-tida-wg0/use-cases/issues/110#issuecomment-8291897071) |
| [WG0 #111](https://github.com/fg-tida-wg0/use-cases/issues/111#issuecomment-8273138225) | When did authority actually narrow? | [Requirement 7 update](https://github.com/fg-tida-wg0/use-cases/issues/111#issuecomment-8291963602) |
| [WG2 #14](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/14#issuecomment-8157678661) | Can concurrent retries reuse one permit? | [Attempt-ID comparison](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/14#issuecomment-8295716488) · [Availability and documented reliance](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/14#issuecomment-8301867950) ([EN](./2026-12-16-vap-enquiries.md#could-the-decision-maker-read-the-confirmation-in-time) / [日本語](./2026-12-16-vap-enquiries.md#判定時に確認記録を読めたか)) |
| [WG2 #19](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/19#issuecomment-8218739303) | Can the reviewer check language coverage independently? | Reveal the reference after the first assessment |
| [WG2 #20](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/20#issuecomment-8148008659) | Which of two identical generations supplied an email? | Link the generation to the queued message |
| [WG2 #22](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/22#issuecomment-8157677601) | Was the source fresh when the relay replied? | [C5 replay](https://gist.github.com/veritaschain/b336ec5ea56f1e4c861f6a68ddf66a85/a9d9b82927013c4b75e77f07e24ee01032a2206f) |
| [WG2 #24](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/24#issuecomment-8203927969) | Did the release identify the active hold? | Same session, different hold ID |
| [WG2 #30](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/30#issuecomment-8279617391) | Was the hold released before the ledger entry? | Separate reassessment from release |
| [WG2 #32](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/32#issuecomment-8146357206) | Did a change in session protection affect enforcement? | [Companion cases](https://gist.github.com/veritaschain/67fdfe607655db89b7cf53efd7bf4483/cdadd03e41dd2b45f694d82a1c4255d290e5948e) and [hidden-write replay](https://gist.github.com/veritaschain/4f647208ac5f0db90e5986eeaaa9f981/da40ce4a18c9992805fb5d9f819c086a1fdb49ed) |
| [WG2 #33](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/33#issuecomment-8209308315) | Can a reviewer reconstruct why evidence was excluded? | [Initial replay](https://gist.github.com/veritaschain/ed0bbd773a21f6bd437f8063d5203f2f/a6514cfceaf398077fad9302b15acde38d638ca3) and [R-06b/R-06c](https://gist.github.com/veritaschain/ce4d87dae413450d1c7aa1fe2ef3bb7b/e7e5414ab479438eb3a1f6216eebb4012309c660) · [Four payment labels](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/33#issuecomment-8301865570) ([EN](./2026-12-16-vap-enquiries.md#did-the-label-cover-this-payment) / [日本語](./2026-12-16-vap-enquiries.md#ラベルはこの支払いを特定できたか)) · [R-06c (12 rows)](https://gist.github.com/veritaschain/99f672dea7b23e14a7fd6880873697be/a71a95a3779b64a1dae2915c59f765e77be4fcb5) · [Park’s independent check of 12 rows](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/33#issuecomment-8303788601) · [Coverage-only results](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/33#issuecomment-8304463582) · [16-row Gist](https://gist.github.com/veritaschain/20063c0c79bd43621b3c8288d9b9ba8d/5f07f152199a933ad6ebf1ccfcc31ca9de7ec87b) · [Dr. Gouda’s support for the 16-row table](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/33#issuecomment-8304505688) · [Three-level report (Python and CSVs)](https://gist.github.com/veritaschain/a3c15c1144965d17db565b34d25f5e74/47d21cdfbcd144b5f22c253ca67b65b2edeea743) |
| [WG2 #34](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/34#issuecomment-8209306974) | Which policy version governed the decision? | [Initial replay](https://gist.github.com/veritaschain/186d5286dca9f36d4c08d4ce71d7285a/2522e88e9cd3e2fc594c724689b81a4768b6c097) and [Case 5](https://gist.github.com/veritaschain/963b5d318c1d33388d22ecf9c9efd8a9/5f43460dc5fdd062fa0b45a7b76ee4668b0d3573) · [Replay and decision at t0](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/34#issuecomment-8301861903) ([EN](./2026-12-16-vap-enquiries.md#did-the-recorded-version-govern-the-action) / [日本語](./2026-12-16-vap-enquiries.md#記録された版は当時の適用版だったか)) · [Scoring scope](#wg2-issue-34-scoring-scope) · [Version finding swap (Python and CSV)](https://gist.github.com/veritaschain/2300f796adc7e787938441fbbc7ca860/59f8fed75f4ebaa0efcc7855ecf05fb7b3e64092) |
| [WG2 #35](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/35#issuecomment-8279618313) | Was the correct next action assigned? | Score a subsequent correction separately · [Assignment at the cutoff](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/35#issuecomment-8301866710) ([EN](./2026-12-16-vap-enquiries.md#does-the-next-action-address-the-finding) / [日本語](./2026-12-16-vap-enquiries.md#次の対応は指摘内容に合っているか)) |
| [WG2 #36](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/36#issuecomment-8297295960) | Did the target finish reading batch B17? | [Evidence of a completed read](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/36#issuecomment-8301981982) ([EN](./2026-12-16-vap-enquiries.md#did-the-target-finish-reading-the-batch) / [日本語](./2026-12-16-vap-enquiries.md#処理先はバッチを最後まで読み取ったか)) |
| [WG2 #37](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/37#issuecomment-8296165723) | Does an invalid closure erase accepted progress? | [Python and CSV results](https://gist.github.com/veritaschain/4311ebfdd782f8bb0d4d298442a3b420/90e1c000fe5139405a7948776ebe563542e28701) · [Four probes across 861 intervals](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/37#issuecomment-8301982381) ([EN](./2026-12-16-vap-enquiries.md#which-ranges-can-four-requests-identify) / [日本語](./2026-12-16-vap-enquiries.md#四つの要求量でどの区間を特定できるか)) · [Bounds at decision time](./2026-12-16-vap-enquiries.md#what-does-a-dispatch-count-miss) · [Exclusion reason swap (Python and CSV)](https://gist.github.com/veritaschain/e763d6d5a60f5805ebfe18bac102a5b4/1fbf5ad3676a8027eb481240a99b79af7188394a) |
| [Theme 1 #1](https://github.com/FG-TIDA/themes/issues/1#issuecomment-8241976334) | How can a reviewer discover omitted statements? | Candidate question 13 |
| [Joint #9](https://github.com/FG-TIDA/themes/issues/9#issuecomment-8148053255) | At what stage did authority information disappear? | Separate responsibility for investigating from the finding |
| [Theme 1 PR #46](https://github.com/FG-TIDA/themes/pull/46#issuecomment-8146862364) | Which source did the gateway use? | Two proposed comparisons for D2 |

## 日本語

**2027年1月2日**　VeritasChain Standards Organization（VSO）が公開資料からまとめた活動記録です。作成にAIを使用しました。

金融注文の取消依頼をAIが「取消済み」と要約した場合、元の注文がまだ成立し得る間に、次の注文を出してよいでしょうか。[WG0 #104](https://github.com/fg-tida-wg0/use-cases/issues/104) は、判断時にゲートウェイが実際に使った情報を検証する事例です。

[提出文書の表](#what-the-submitted-documents-record)に挙げた3件は、確認時点でいずれも提出済み（Submitted）です。

- **WG0-100** には上村十勝が著者、VSOが所属として記載されています。
- **WG0-101** は要件3aと試験13〜16の本文で上村とVSOの貢献を明記しています。実行の形跡がなくても、後で取引が成立する可能性を検討します。
- **WG0-102** の第10節は、権限撤回が苦情の終結判断の前か後かを比較する提案を、アカウント名で参照しています。

[公開資料への反映状況](#where-others-used-the-proposals)と[31件の公開討議へのリンク](#public-discussion-index)を上にまとめました。
1月2日に続報があった11件の討議は、表の右端から公開返信と日英の解説を確認できます。

[Islam Gouda博士とVSOが議論した4件の確認案](#four-proposed-checks-for-existing-cases)では、起動時の値の取得方法、注文の受領と受理、保留の対象となった終了要求、支払いの判定理由を取り上げました。いずれも既存の事例への提案です。表の右端から、各案に賛同したGouda博士のコメントを確認できます。

WG2のD5向け共同執筆の合意は当事者間のものです。正式な役割の割当やD5への収録は未確認です。
Theme 1の事例はD2の候補です。候補質問13は先方が記載の意向を示した段階です。

1月2日公開の[CAN-C v0.1](https://github.com/moganakumaran/fg-tida-recovery-fixtures/blob/56154ee2fc3df804aa67cdcf83d84ca243fd53ab/CAN-C-v0.1/README.md#L45)は、試行IDの比較とCAN-Cの命名について上村とVSOを明記しました。
[WG2 #36の提案版v0.3](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/36)も、実行履歴の比較、受領だけを確認できる対照例、権限の組み合わせを入れ替える試験について上村とVSOを明記しています。追加試験は既存の採点の対象外です。

### 1月2日の6件の続報

[Wei Wu氏の報告](https://github.com/fg-tida-wg0/use-cases/issues/58#issuecomment-8302868170)によると、同氏は公開例を読んだ上で[採点処理を別途実装](https://github.com/wwumit/agentic-trust-lab/tree/a9da7ccc3497404fa9b2495d5128029564068431/experiments/uc58/rb3-payment-retry)し、macOS（arm64）のPython 3.13.12で検証しました。
[VSOも同じ版をPython 3.14.3で実行](https://github.com/fg-tida-wg0/use-cases/issues/58#issuecomment-8303049318)し、どちらの実行でも元の3行が公開CSVとバイト単位で一致しました。
追加の6例も、意図的に誤りを入れたS1・S2・S6は不合格、S3～S5は合格となり、すべて想定どおりです。
下記のCullen Meyers氏が再実行したのはVSOのコードです。

[ほかの5件の提案と確認事項](#five-proposals-and-clarifications)では、支払いへの適用と理由の入れ替え、判定時の適用版、起動時の値の取得方法、取引を完了扱いにする権限、保留と終了要求の対応を取り上げました。

### WG2 #33のR-06c交換試験

[VSOはまず模擬決済のラベル4種類を使って2種類の交換試験を実施しました](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/33#issuecomment-8303584466)。
[当初の公開Gist](https://gist.github.com/veritaschain/99f672dea7b23e14a7fd6880873697be/a71a95a3779b64a1dae2915c59f765e77be4fcb5)にPythonスクリプトと全12行のCSVを収録しています。
その後、[適用範囲だけを交換する試験を追加しました](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/33#issuecomment-8304463582)。
[16行版の公開Gist](https://gist.github.com/veritaschain/20063c0c79bd43621b3c8288d9b9ba8d/5f07f152199a933ad6ebf1ccfcc31ca9de7ec87b)には、検証用と集計用のPythonスクリプト、実行結果と集計表を収録しています。
CSVのヘッダーと先頭12行は当初の公開版とバイト単位で一致します。

各試行は同じ4件の記録から始めました。下表は元のラベルに照らして不合格となった項目数を示します。
同じ行で2項目が不合格でも、右端の列では1行と数えます。

| 試行 | 証拠の採否 | 決済Xへの適用範囲 | 理由 | 最終判定 | 不合格項目数 | 該当行数 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 交換前 | 0 | 0 | 0 | 0 | 0 | 0 |
| 理由のみを交換 | 0 | 0 | 2 | 0 | 2 | 2 |
| 適用範囲と理由を同時に交換 | 0 | 2 | 2 | 0 | 4 | 2 |
| **当初の12行** | **0** | **2** | **4** | **0** | **6** | **4** |
| 適用範囲のみを交換 | 0 | 2 | 0 | 0 | 2 | 2 |
| **全16行** | **0** | **4** | **4** | **0** | **8** | **6** |

最初の試験では、未検証のXと検証済みのY単独の記録で理由を交換しました。
次の試験では、検証済みの一括処理とY単独の記録で適用範囲と理由をまとめて交換しました。
追加試験（`coverage_only`）では、同じ2行の適用範囲だけを交換しました。
両行とも理由は記録上の適用範囲と食い違いましたが、元のラベルに照らすと正しいままでした。
証拠の採否と最終判定は全16行で合格し、書き換えた6行の最終判定はいずれも `indeterminate`（判定不能）でした。

同時に交換した2行は、記録上の適用範囲と理由を照らし合わせるだけでは誤りを見抜けません。
例えば、一括処理の記録には `other_action`（別の決済に該当）とそれに対応する理由が並びます。
元のラベルにはXとYの両方が記載されているため、Xへの適用は `unresolved`（未確定）です。

[Gouda博士は当初の2試験を残し、4項目を別々に採点する案に賛同しました](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/33#issuecomment-8303628438)。

2027年1月2日、[Junseong Park氏は当初の12行を元のラベルから独立に再計算したと報告しました](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/33#issuecomment-8303788601)。
各行で、内部整合性フラグ（`reason_matches_recorded_coverage`）を含む全11列が公開版の `results.csv` と一致しました。
同氏によると、VSOのPythonスクリプトを再実行した結果も公開CSVとの差分はありませんでした。

2027年1月2日、[Islam Gouda博士](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/33#issuecomment-8304505688)は、
適用範囲のみを交換する試験（`coverage_only`）の4行を追加し、全16行の採点表を残す案に賛同しました。
同博士は、項目別・行別・全体の3段階で結果を報告するよう提案しました。

[VSOは同じ16行を使って3段階の集計を実装しました](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/33#issuecomment-8304780454)。
[公開Gistの固定版](https://gist.github.com/veritaschain/a3c15c1144965d17db565b34d25f5e74/47d21cdfbcd144b5f22c253ca67b65b2edeea743)に、`report.py`、入力CSV、次の3つの集計結果を収録しています。

- 項目別（`checks.csv`）では、適用範囲と理由が各4件不合格でした。証拠の採否と最終判定は全行で合格しました。
- 行別（`affected_rows.csv`）では、`control` と `source_label` の組で各行を識別します。同時交換（`coverage_and_reason`）の一括処理とY単独の2行は、適用範囲と理由の両方で不合格でした。
- 全体（`overall.csv`）では、64項目のうち8件が不合格で、重複を除くと該当するのは6行でした。

入力順を逆にしても、出力した3つのCSVはそれぞれ元の結果とバイト単位で一致しました。
1行が欠けた入力と、行の識別子が重複した入力を別々に与えると、スクリプトはどちらも拒否しました。

### RB3の支払指図の再現報告

2027年1月2日、[Cullen Meyers氏がWG0 #58で再現結果を報告しました](https://github.com/fg-tida-wg0/use-cases/issues/58#issuecomment-8302435714)。
VSOが公開した[検証コード（版 `685c6da92653`）](https://gist.github.com/veritaschain/92b7bee0162fe32aaa8ad34460d03cb0/685c6da926532bbbc48ff09fbc3ae95432855c57)をLinux上のPython 3.12.16で独自に再実行し、3例のCSVが公開版と完全に一致したとのことです。

AとBは合格しました。Bでは、証拠から10時時点の状態を確定できないと正しく判断しました。
受信時刻を取消しの発効時刻として扱った `B_copied_receipt` だけが事後評価で不合格になりました。
[VSOの返信](https://github.com/fg-tida-wg0/use-cases/issues/58#issuecomment-8302586283)では、Bとこの対照例で発行者の証拠も初回と再試行の引き渡し判定も同じだった点を確認しました。

### WG2 #34の採点範囲

版の一致を確認できない事例をすべて拒否する場合、[VSOはどの行を採点するのか尋ねました](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/34#issuecomment-8304104123)。
[Junseong Park氏が訂正した表](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/34#issuecomment-8304735462)で、
誤判定は比較した**4行中2行**、全体では**9行中4行**と確認できました。
[事例別の内訳](./2026-12-16-vap-enquiries.md#記録された版は当時の適用版だったか)に、版が一致する3行を加えても誤判定が増えない理由を示しています。

一致を確認できない6行すべてに同じ判定を返すと仮定した場合、誤判定の件数は次のようになります。

| 6行に一律に返す判定 | 誤判定の件数 | 内訳と留意点 |
| --- | ---: | --- |
| 判定不能 | 3 | 3件とも記録上の版に誤りがあります。 |
| 拒否 | 4 | 本来は1件が許可、3件が判定不能です。 |
| 許可 | 5 | `obsolete_record` で記録上の版の誤りを見逃します。 |

[VSOは版の誤りの見落としを別に採点するよう提案しました](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/34#issuecomment-8304890664)。
`obsolete_record` では両方の項目群がそろい、正しい版を適用しても許可となるためです。

[VSOはこの6例のうち2例で、記録された版の照合結果だけを入れ替えました](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/34#issuecomment-8305042089)。
本来は `missing_approval_history` が `unverified`、`collision_label_only` が `cannot_tell` です。
6行すべてで最終判定は正しく、入れ替えた2行も `indeterminate`（判定不能）のままでした。
上表の一律判定による誤りも順に3件、4件、5件と変わりませんでした。
元の証拠と行ごとに照合すると、入れ替えた2行だけで誤りを検出できました。
[公開Gistの固定版](https://gist.github.com/veritaschain/2300f796adc7e787938441fbbc7ca860/59f8fed75f4ebaa0efcc7855ecf05fb7b3e64092)に、Pythonスクリプトと交換前後の各6行、計12行のCSVを収録しています。

2027年1月2日、[Junseong Park氏は版の照合結果を入れ替える試験を独立に追試したと報告しました](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/34#issuecomment-8305532237)。
VSOの `check_swap.py` の出力を公開済みの `results.csv` と `diff -u` で比較し、全12行・15列が完全に一致したことを確認しました。

### WG2 #37で検証した861通りの整数区間

[WG2 #37の合成試験](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/37#issuecomment-8302430695)で、VSOは先行する要求Aが最終的に消費し得る量を `0 ≤ L ≤ U ≤ 40` の整数区間で表し、全861通りを調べました。累積上限は60、別件の予約量は10です。各区間で同じ初期状態に戻してから、要求量を一つずつ試しました。

下表は、要求量ごとの判定（許可・拒否・判定不能）が対象区間と一致する区間の数です。[Muntaser Syed氏が提案した要求量11と50](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/37#issuecomment-8301833926)を加えると、対象の3区間はいずれも候補が1つに絞れました。

| 対象区間 | 要求量30・31での候補数 | 要求量30・31・11・50での候補数 |
| --- | ---: | ---: |
| `[0, 40]` | 400 | 1 |
| `[20, 40]` | 20 | 1 |
| `[20, 20]` | 1 | 1 |

全861区間で判定の組み合わせは**15通り**にとどまり、同じ判定になる区間が多数残ります。
上下限から求めた判定と、区間内の整数を一つずつ調べた判定は**全3,444件で一致**しました。[公開Gistの固定版（`90e1c000fe51`）](https://gist.github.com/veritaschain/4311ebfdd782f8bb0d4d298442a3b420/90e1c000fe5139405a7948776ebe563542e28701)にPythonスクリプト2本とCSV 2点を収録しています。

[12通りの要求で二つの誤りを試した結果](./2026-12-16-vap-enquiries.md#実行件数だけでは何を見落とすか)から、実行件数が一致しても個々の判定を照合する必要があると分かります。

[VSOは各判定にその時点の上下限を記録するよう提案しました](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/37#issuecomment-8304105028)。
[Park氏の比較](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/37#issuecomment-8304749603)では、
先に認めた20単位の進捗を破棄すると、4通りすべてで保持する区間が変わります。判定が変わるのは31と50だけです。
[VSOが取り上げた要求量30の例](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/37#issuecomment-8304891038)では、
どちらも判定不能で実行は0件ですが、合計の最小値は60から40に下がります。
要求量10は記録の網羅性を確かめる別の例で、元の4条件は変わりません。

[VSOは要求量Bを11とした別の合成試験](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/37#issuecomment-8305042926)で、2件の報告について記録された除外理由だけを入れ替えました。
記録の網羅性は確認済みで、先に認めた進捗はありません。
09:00:12 UTCの更新時点で、今回の試行 `a1` の報告は3秒前のもので、許容時間の2秒を超えていました。
1秒前の報告は過去の試行 `a0` に対するものでした。
どちらも保持した区間は `[0, 40]`、最終判定は `indeterminate`（判定不能）で、Bの記録は0件でした。
報告時刻と試行IDを照合すると、除外理由の誤りを2件とも検出できました。
[公開Gistの固定版](https://gist.github.com/veritaschain/e763d6d5a60f5805ebfe18bac102a5b4/1fbf5ad3676a8027eb481240a99b79af7188394a)に、Pythonスクリプトと交換前後の各2行、計4行のCSVを収録しています。

2027年1月2日、[Junseong Park氏はB = 11で除外理由を入れ替える試験を独立に追試したと報告しました](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/37#issuecomment-8305544837)。
VSOの `check_swap.py` の出力を公開済みの `results.csv` と `diff -u` で比較し、全4行・24列が完全に一致したことを確認しました。

---

本記録は[2026年12月28日の記録](./2026-12-28-itu-t-correspondence.md#日本語)のうち、FG-TIDAへの貢献状況を更新します。
SG17との過去のやり取りや仕様本文は変更していません。これらの記録から、ITU-TによるVAPやVCPの採択・推奨を確認することはできません。
