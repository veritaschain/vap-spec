# VSO reference results for LTEP-CA01

VeritasChain Standards Organization (VSO) began these AI-assisted checks on 7 December 2026
and repeated them on 21 December 2026. Each section states its own date.
They cover one synthetic change approval, edition 2026-12-06.
The [worksheet](LTEP-CA01-worksheet.txt) is available for reviewers to record their own findings.

## Byte checks

The original file was 6,201 bytes. Its SHA-256 was
`e5bf5018d58be8800b1564e7c509ff5e79598ef9c4b42e0ca6e85c7d9d12de5d`.
VSO ran the [offline checker](verify.mjs) with Node.js v24.14.0 and also checked the signatures with
the OpenSSL 4.0.3 command-line tool. Both verified all eight Ed25519 signatures under the six
case-supplied public keys. All nine SHA-256 fields matched their referenced bytes. Those fields
refer to five distinct digest values.

### Public checker rerun on 10 December 2026

VSO ran the public checker twice from the repository root with `node experiments/ltep/ca01/verify.mjs`
using Node.js v24.14.0 on macOS arm64. The input and checker matched the Git blobs at
[commit `ee5f3d7`](https://github.com/veritaschain/vap-spec/tree/ee5f3d73ec5f83116ccd85ee5f6fc3cffa10f66e/experiments/ltep/ca01).

| File or stream | Bytes | SHA-256 |
| --- | ---: | --- |
| `LTEP-CA01-inputs.txt` | 6,201 | `e5bf5018d58be8800b1564e7c509ff5e79598ef9c4b42e0ca6e85c7d9d12de5d` |
| `verify.mjs` | 2,729 | `e266f26add45a31698219312791574f505c2ae2b8c33727aad36ece8ef739567` |
| Standard output, including the final newline | 1,586 | `33ff312082c9654920577a2b41419663a6307ac23a4c408fdf32b688817a195f` |

Both runs exited with status 0 and empty standard error. Each verified all eight Ed25519 signatures
and matched all nine SHA-256 reference fields. The two runs produced identical standard output.

### Recheck on 17 December 2026

VSO repeated the command above twice with Node.js v24.14.0 at
[commit `8e8a1e6`](https://github.com/veritaschain/vap-spec/tree/8e8a1e6be6d0fde1dbd0f2802a54a3a00bcd30fc/experiments/ltep/ca01).
The input, checker and both outputs matched the byte counts and SHA-256 values in the
10 December table. All eight signatures verified with the supplied test keys and all nine
digest fields matched. All 58 tests passed with `node --test experiments/ltep/ca01/*.test.mjs`.

VSO also recomputed the two receipt links with Python. For each row, take the UTF-8 bytes
of the parsed `signed_text` value, append the decoded signature without a separator and
hash the result. Compare it with `object_sha256` in the receipt on the right.

| Signed record | Text + signature (bytes) | SHA-256 | Receipt containing the matching value |
| --- | ---: | --- | --- |
| `change-approval` | 314 + 64 | `45878d51ee6a32957dc8849ec8b87dc2d37b02259860ed6949004bbfcb74e7c7` | `original-preservation-receipt` |
| `original-preservation-receipt` | 200 + 64 | `4e91fb5903f9c08cea9efe901238b6fa862bb6a23fcede92e8f8a2373931b9a7` | `renewal-receipt` |

The 2033 renewal points to the signed 2030 receipt. A reviewer who retains only the renewal
can verify its signature but cannot recompute either link. To repeat both checks, retain the
signed approval, both signed receipts and the key and trust material used to validate them.

### Recheck on 21 December 2026

VSO ran the following commands with Node.js 24.14.0 on macOS arm64 at
[commit `2296520`](https://github.com/veritaschain/vap-spec/tree/2296520e4c70031d7b7a2ec37465d2705339aa2c/experiments/ltep/ca01).
The input, checker and standard output matched all three byte counts and SHA-256 values above.
The eight signatures verified and all nine references matched. The original timing and enforcement
questions remain open.

```sh
node experiments/ltep/ca01/verify.mjs
node --test experiments/ltep/ca01/*.test.mjs
```

| Test file | 17 December | 21 December |
|---|---:|---:|
| [Receipt controls](receipt-controls.test.mjs) | 9 | 9 |
| [Deployment controls](deployment-controls.test.mjs) | 8 | 8 |
| [Attempt coverage](attempt-coverage.test.mjs) | 9 | 9 |
| [Execution evidence](execution-evidence.test.mjs) | 9 | 9 |
| [Authority lookup](authority-lookup.test.mjs) | 8 | 12 |
| [Approval scope](approval-scope.test.mjs) | 7 | 7 |
| [Retry evidence](retry-evidence.test.mjs) | 8 | 12 |
| [Observation order](observation-order.test.mjs) | — | 5 |
| **Total passed** | **58** | **71** |

The increase comes from five [observation comparisons](#observation-order) on 19 December
and eight [authority and retry tests](#release-history) on 20 December. No tests were skipped.
The separate [invoice exercise](../../invoice-review/README.md) contributes zero to this table.
These counts describe VSO's local run. External independent reproduction remains unconfirmed.

**日本語**　12月17日の58件に、19日の観測順序5件、20日の権限履歴4件と再試行4件が加わりました。
21日にVSOが再実行し、8ファイルの全71件が通りました。原本の署名8件とハッシュ参照9件も再確認しました。
承認がデプロイに先行したか、承認を実行条件としていたかは引き続き未確定です。外部の独立検証は未確認です。

## What the records support

All dates and actors in the case are simulated. These conclusions rely on the function assigned
to each test key and the stated accuracy of the observation clocks.

**Which release does the approval cover?** The assigned key signed approval of change CH-17
for the manifest digest of release R-042, model M-27 version 7.2.4, in `prod-sim`. The deployment
and runtime observations reference the same artifact digest.

**Who could approve it?** The policy office assigned the release-approver key to simulated identity
H-017 for M-27 in `prod-sim` from 08:00 to 12:00 UTC on 15 April 2030. The key's signature
verifies. Personal use by H-017 and signing within that window remain unresolved.

**Did approval precede deployment?** The approval states 09:58:00 UTC. The deployment observer
recorded 10:00:00 UTC. The archive observed the signed approval at 10:03:00 UTC. With its
stipulated ±1 second accuracy, the archive establishes existence by **10:03:01 UTC**.
For example, the signer could have signed the same displayed time at 09:59 or at 10:01 UTC.
Both fit the archive observation. Only the first would precede deployment.

**Did the deployment gate enforce approval?** The deployment observer recorded the release and
loaded artifact. The fixture supplies no gate decision showing that it checked this approval and
used it to permit deployment.

**What does the 2033 renewal preserve?** Its signed receipt binds the original receipt, including
the original signature. The earliest supported upper bound on the approval's existence remains
the 2030 observation.

The [byte-level procedure](README.md#reproduce-the-byte-checks) gives the steps for repeating the mechanical checks.

## Receipt controls

On 14 December 2026 (JST), VSO ran [nine controls](receipt-controls.test.mjs) on the public
6 December edition with Node.js v24.14.0 on macOS arm64. All nine produced the expected results.
VSO repeated the comparisons locally with Python 3.14.3 and the OpenSSL 4.0.3 command line.
The results agreed. Both runs were AI-assisted, first-party checks of a single synthetic case.
Independent external reproduction of these nine controls remained unconfirmed on 14 December 2026.

**A renewal can have a valid signature and still point to different bytes.** To check the link,
hash the target's exact signed message followed by its raw signature. Compare that digest with the
one in the receipt. Then follow the chain back to the signed approval before reporting a time for it.

The [full checker](verify.mjs) covers all eight signatures and nine digest fields. These controls
examine only the approval and its two receipts. Each row starts from the pinned file. The first
two rows omit the renewal in memory. No record is re-signed. A test passes when
the observed outcome matches the row, including when a signature fails.

| Variation | What the reviewer can verify | Times supported for this approval |
| --- | --- | --- |
| 1. Omit renewal | Both signatures and the approval digest match. | First observation only |
| 2. Advance first observation by 1 s | Approval digest matches. First receipt signature fails. | Neither |
| 3. Include renewal | All three signatures and both links match. | First observation and renewal |
| 4. Repeat row 2 with renewal | Renewal signature verifies. Its link to the first receipt fails. | Neither |
| 5. Advance renewal by 1 s | Both links match. Renewal signature fails. | First observation only |
| 6. Omit first receipt | Renewal signature verifies. Its target is unavailable for comparison. | Neither |
| 7. Flip one bit in the approval signature | Approval signature and first link fail. Renewal link matches. | Neither |
| 8. Flip one bit in the first receipt signature | First receipt signature and renewal link fail. | Neither |
| 9. Reverse the record array | The same checks pass as in row 3. | First observation and renewal |

The archive observed the signed approval at **2030-04-15 10:03:00 UTC**. Its one-second tolerance
gives an existence bound of **10:03:01 UTC**. That tolerance describes the clock. Editing the signed
time to 10:03:01 changes the bytes and invalidates the signature. The renewal at
**2033-04-15 12:00:00 UTC** preserves the first observation. Where the table says “neither”, the available path
supports no observation time for the signed approval. This leaves the actual signing time open.

### Questions beyond the receipt chain

These are questions for a reviewer. The nine controls do not exercise a deployment system.

* **Authority at the time of the action.** Which policy and role assignment were in force when
  the key was used? The receipt places no lower bound on the signing time. The signature could
  predate the 08:00 start of the assignment. Current permissions cannot establish earlier permissions.
* **Measurement at startup.** What ties the reported digest to bytes measured for this workload
  start? A signed statement can repeat a manifest digest without measuring the loaded artifact.
* **Gate coverage.** Which paths could start the workload, including overrides? For each path,
  look for the decision on this exact signed approval and a separate observation of the outcome.
  A refusal on one path leaves the others unresolved.
* **Custody.** Who can replace both the record and the checkpoint a reviewer uses for comparison?
  Include recovery permissions when assessing whether those parties are independent.

## Deployment controls

On 14 December 2026 (JST), VSO ran [eight additional offline tests](deployment-controls.test.mjs)
with Node.js v24.14.0 on macOS arm64. All eight produced the expected outcomes. These are
AI-assisted, first-party results for one synthetic case. Independent external reproduction
of these eight tests remains unconfirmed. They are separate from the nine receipt controls.

**The two paths look alike when approval is present.** One path requires an allow decision
for this attempt. The other records the decision and starts regardless. In both paths, a local
callback records each simulated start and hashes the bytes it receives.

| Approval presented to the model | Decision | Starts on the enforcing path | Starts on the advisory path |
| --- | --- | ---: | ---: |
| Exact signed approval for CH-17 | Allow | 1 | 1 |
| Withheld | Refuse | 0 | 1 |

The model uses the pinned approval's exact signed text and raw signature as its reference.
It checks the manifest digest, policy digest and environment. The later archive receipt plays
no part in the decision. The model trusts its own in-memory decisions and observes every
callback. The original case supplies neither that decision record nor this coverage guarantee.

| Test | Observation |
| --- | --- |
| 1. Vary the possible signing time | 07:59, 09:59 and 10:02 UTC all fit the archive bound. |
| 2. Supply the approval | Both paths start with the artifact digest recorded in the case. |
| 3. Withhold the approval | Both paths record a refusal. Only the advisory path starts. |
| 4. Flip one signature bit | The change name stays the same. The signed object differs and the enforcing path stops. |
| 5. Reuse an allow decision | A new attempt, environment, manifest or policy breaks the match. |
| 6. Change the loaded bytes | A fresh measurement differs from the digest copied from the manifest. |
| 7. Replace a refusal | A recomputed local checkpoint matches the rewrite. A retained earlier checkpoint detects it. |
| 8. Omit a refusal before capture | The checkpoint matches. A separate list of attempts reveals the missing entry. |

The three signing times in test 1 are hypothetical on 15 April 2030. The first predates the role
assignment. The second falls within the assignment and precedes deployment. The third follows
deployment but precedes the archive observation. The approval's displayed time cannot select one.

Test 5 allows a fresh decision for another attempt with the same approved scope. It does not test
replay of the same attempt. Test 6 measures a buffer in the callback. The original observer's
digest alone cannot establish how that observer obtained it.

Tests 7 and 8 compare SHA-256 over the UTF-8 JSON of a fixed, ordered list of local decisions.
A missing prior checkpoint leaves the comparison untested. A retained value in the same process
models a comparison only. Independent custody would require evidence that the operator could
neither replace nor recover control of the reviewer's copy. Detecting omissions also requires a
separate basis for knowing which attempts should have been recorded.

These tests leave the actual signing time, the human operator, enforcement for R-042 and the
coverage of any other deployment paths unresolved. No workload or production gate was run.

## Attempt coverage and custody

On 14 December 2026 (JST), VSO ran [nine further tests](attempt-coverage.test.mjs) with
Node.js v24.14.0 on macOS arm64. All nine produced the expected results. These are AI-assisted,
first-party simulations. Independent external reproduction of this suite remains unconfirmed.
The [receipt](#receipt-controls) and [deployment](#deployment-controls) suites ran separately.

The dispatcher lists A and B on the enforcing path and C on the advisory path. All three
use the manifest, policy and environment from the pinned CA01 edition. The synthetic gate
allows A and refuses B and C. A separate observer reports starts for A and C. The dispatcher
records no decisions. We know B was refused because we constructed the trial.

| Test | Observation |
| --- | --- |
| 1. Compare all three decisions with the starts | Every attempt has one matching row. C starts despite a refusal. |
| 2. Capture A, A, C | Count and digest match. Reconciliation flags duplicate A and missing B. |
| 3. Remove B from both sources | The reduced lists agree. The original dispatcher list reveals the gap. |
| 4. Replace B with D | The comparison reports both missing B and unexpected D. |
| 5. Preserve B's ID but change its scope | Changing the path, manifest, policy or environment raises a mismatch. |
| 6. Reorder the rows or change B to allow | Both changes preserve coverage. Both change the ordered log digest. |
| 7. Vary the list | No list leaves coverage open. An empty list flags all IDs. Duplicate IDs invalidate the list. |
| 8. Vary recovery access | Two writers can share an owner. A writer can also recover the other copy. |
| 9. Remove B with recovery rights unknown | The earlier digest detects the edit. Separation remains open. |

The comparison expects one decision per issued ID within this trial. A system that allows
retries or multiple decisions needs a rule for distinguishing them. Agreement covers only
the supplied list. It cannot identify a path omitted from both sources or recover a missing
decision's value. A changed digest alone cannot distinguish reordering from an edited decision.

The checkpoint covers the UTF-8 JSON of an ordered array of fixed local objects. The custody
test compares the supplied sets of principals with effective write or recovery access. A known
overlap is enough to identify shared control. An empty intersection applies only to the listed
rights. The tests run in one process and establish no independent storage or real access rights.
Whether the original deployment of R-042 required approval remains open.

See the [review procedure](README.md#did-every-attempt-reach-the-decision-log).

## Execution evidence

On 15 December 2026 (JST), VSO ran [nine offline tests](execution-evidence.test.mjs) with
Node.js v24.14.0 on macOS arm64. All nine passed. These are AI-assisted, first-party
simulations. Independent external reproduction of this suite remains unconfirmed.

**Three empty observations can describe two different outcomes.** The model divides each of
two routes (direct and queued) into early and late intervals. One trial stops at a refusal.
Another records the same refusal and starts on the queued route in the late interval.
Remove just that interval and the reviewer sees exactly the same three empty rows in both trials.

Tests 1 to 4 give the reviewer only the target attempt and the available observation rows.
The tests cover all 16 subsets of the four slots, with no start and with a single start in
each possible slot. One matching observation establishes a start even if other slots are missing.
An empty result requires coverage of all four slots to establish no start within this model.
Repeated or unknown slots, misplaced events, missing event lists and conflicting scope under
the same ID make the comparison ambiguous. Another attempt's start belongs to that attempt alone.

**Why did nothing start?** Test 5 resets the same attempt and changes only the gate decision
within each pair. The numbers count simulated starts.

| Gate behavior | Startup available | Refuse | Allow |
| --- | --- | ---: | ---: |
| Enforcing | Yes | 0 | 1 |
| Advisory | Yes | 1 | 1 |
| Enforcing | No | 0 | 0 |
| Advisory | No | 0 | 0 |

Only the first pair shows the decision changing the outcome. When startup is unavailable,
zero starts cannot distinguish the two gate behaviors, even with complete observations.

**Can the same grant be used again?** Tests 6 to 9 borrow the role interval from CA01 and
add a hypothetical grant for this release. The trial requires an active role at admission
and spends the grant at admission, even if startup fails. These are extra assumptions
outside the signed policy RP-7.3.

| Test | Finding in the model |
| --- | --- |
| 6. Role boundary | The interval includes its first instant and excludes its last boundary. |
| 7. Delayed notice | For five seconds the gate's local history lacks an effective withdrawal. |
| 8. Retry after failed startup | The second attempt finds the grant spent despite zero starts. |
| 9. Multiple reasons | The same grant can be both spent and withdrawn. Both findings survive reordering. |

The model uses exact simulated times, sequential attempts and a fixed list of possible slots.
It assumes truthful rows and known history where supplied. It cannot establish continuous
monitoring, independent custody, behavior under concurrent retries or enforcement for R-042.
The original approval timing remains unresolved. No workload or external system ran.

See the [review questions](README.md#what-can-a-silent-observer-establish).

## Authority lookups

On 15 December 2026 (JST), VSO ran [eight offline tests](authority-lookup.test.mjs) with
Node.js v24.14.0 on macOS arm64. All eight passed in this AI-assisted, first-party simulation.
Independent external reproduction of these eight tests remains unconfirmed.

The trial uses exact ticks, unrelated to the UTC timestamps in CA01. The gate can send
one request per attempt before its decision at tick 12. When present, the request goes
out at tick 6. Version 1 permits use. In the main comparison, version 2 withdraws permission
from tick 10. The observer can compare the response with a separate history of that change.

| Response | Read | Received | Matches at read | Matches at decision | Arrival relative to decision |
| --- | ---: | ---: | --- | --- | --- |
| Version 1 | 8 | 11 | Yes | No | Before |
| Version 1 | 10 | 11 | No | No | Before |
| Version 2 | 10 | 11 | Yes | Yes | Before |
| Version 2 | 10 | 12 | Yes | Yes | Order unknown |
| Version 2 | 10 | 13 | Yes | Yes | After |

The first two answers reach the gate at the same time. Only the source read time
distinguishes an answer that aged in transit from one that was stale at the source.
The last row matches the authority at decision time but arrives too late to inform the decision.
Moving the withdrawal to tick 12 still changes the status at the decision. Moving it to tick 13
leaves version 1 in force at tick 12.

An empty capture supports a finding of no request only within a fully observed window
for that attempt. A captured request with no recorded response leaves arrival unknown.
Without a history of the change, the reviewer can still report delivery while leaving
both version comparisons open. The model flags missing attempt IDs, duplicate exchanges,
conflicting approval digests, unknown versions and invalid timing as ambiguous.

**Did the gate use the answer?** In the second row, both simulated gates record the same
exchange and allow the attempt. Replacing only version 1 with version 2 produces the third
row. The gate that checks the answer refuses. The advisory path still allows. This comparison
tests the decision alone. It says nothing about which workload started.

The trial assumes truthful observations and stipulated coverage. The status service,
withdrawal and lookup rule are hypothetical. CA01 supplies no such history or gate trace.
The timing of the original approval and enforcement for R-042 remain unresolved.

See the [review questions](README.md#what-did-the-gate-learn-from-a-status-lookup).

## Approval scope

On 15 December 2026 (JST), VSO ran [seven offline tests](approval-scope.test.mjs) with
Node.js v24.14.0 on macOS arm64. All seven passed in this AI-assisted, first-party simulation.
Independent external reproduction of these tests remains unconfirmed.

**Two approvals can verify under the same key and cover different builds.** Build A uses the
manifest and synthetic bytes from the public case. Build B changes one bit of the artifact
and updates its digest in a copy of the manifest. Both builds retain the same release, model,
version and environment. Both lab approvals name the same change and policy. Only the manifest
digest differs in the two approval statements.

The trial generates a new Ed25519 key pair in memory on each run and signs both statements.
It identifies each approval by SHA-256 over its exact statement bytes followed by the raw
signature. The identifiers change across runs. The comparisons below hold within a single run.
The lab assumes both approvals are available before the decision.

| Requested build | Approval presented | Gate rule | Decision | Observed start |
| --- | --- | --- | --- | --- |
| A | A | All three paths | Allow | A |
| A | B | Compare the manifest and enforce the decision | Refuse | None |
| A | B | Omit the manifest comparison and enforce the decision | Allow | A |
| A | B | Compare the manifest and ignore the decision | Refuse | A |

Each row resets the attempt. All paths check the signature, change, policy and environment.
The observer records a digest of the selected bytes on every simulated start. The two enforcing
paths also give the corresponding results when the roles of A and B are reversed.

Remove the evaluated approval ID from the first and third rows’ decision records. The remaining
records, the observed start and the pair of archived approvals are identical. Keeping that ID
distinguishes the inputs. To distinguish the second and fourth rows, the reviewer also needs
an observation of the start. A refusal alone leaves the outcome open.

An edited statement or a signature from another key fails authentication on both enforcing
paths. Reusing an allow decision with a changed or missing request field produces no start.

This trial trusts its in-memory decisions and assumes complete observation of a single callback.
It establishes neither the timing of the original approval nor which checks governed R-042.
No real deployment ran. See the [review questions](README.md#which-approval-did-the-gate-evaluate).

## Retry evidence

On 16 December 2026 (JST), VSO ran [eight offline tests](retry-evidence.test.mjs) with
Node.js v24.14.0 on macOS arm64. All eight passed. These are AI-assisted, first-party
checks. Independent external reproduction of this suite remains unconfirmed.

In the public case, the approval and deployment refer to the same manifest. The manifest,
deployment and runtime records agree on the artifact digest. The runtime record contains
no attempt ID. A digest identifies the bytes and can recur across starts.

**The caller sees the same timeout, success and final artifact in all three trials.**
The model gives one operation two sequential attempts, A and B. Each trial resets the
destination. The table assumes complete observation from the first request through the retry.

| What happened on A | What B did | Starts observed at the destination |
| --- | --- | --- |
| The request never arrived | Started the workload | S1 on B |
| The workload started and the reply was lost | Returned the stored success | S1 on A |
| The workload started and the reply was lost | Started the workload again | S1 on A and S2 on B |

Removing the attempt ID makes the single start in the first two rows indistinguishable.
The count survives. Losing the last observation in the third row leaves the same record
as the second row. With a gap in coverage, the reviewer can establish **at least one start**.
Two distinct starts already rule out a single start even if the total remains unknown.

The model assumes each start gets one unique ID and copies retain it. Delivering S1 twice
counts once. Two different start IDs can belong to the same attempt. If the same ID names
conflicting attempts, or a record conflicts with the expected operation, manifest, environment
or artifact, the reviewer cannot rely on the count.

These in-memory trials stipulate coverage and trust the destination records. They add no
observations to R-042. Whether a retry occurred, whether approval preceded deployment and
whether the gate enforced it all remain open. No live system ran.
See the [review questions](README.md#how-many-times-did-the-workload-start-after-a-retry).

## Observation order

On 19 December 2026, VSO ran [five offline comparisons](observation-order.test.mjs) with
Node.js v24.14.0. [Try the bilingual worksheet first](observation-order.md).
The public approval, archive receipt and deployment observation are unchanged.
Each variation adds a single assumed observation in memory. No one collected new observations.

With ±1 second per clock, the deployment observer could have seen the event as early as
**09:59:59 UTC**. For each observation of the exact signed approval, add one second.
Take the earliest of these upper bounds. It must fall strictly before 09:59:59 to settle the order.

| Additional observation on 15 April 2030 (UTC) | Approval known to exist by | Before the deployment observation? |
| --- | --- | --- |
| None | 10:03:01 | Unresolved |
| Approval at 09:59:57 | 09:59:58 | Yes, under the assumed observation |
| Approval at 09:59:58 | 09:59:59 | Unresolved. The intervals touch. |
| Approval at 09:59:59 | 10:00:00 | Unresolved. The intervals overlap. |
| Release manifest at 09:59:57 | 10:03:01 | Unresolved. It identifies a different object. |

Only the original receipt is in CA01. Its time allows the signature to have been made on either
side of the deployment observation. Even the earlier hypothetical sighting leaves the signing
instant, the delay between deployment and its observation, and the gate's use of this approval open.
See the [separate enforcement comparison](#deployment-controls).

**日本語**　各時計の誤差が最大で前後1秒なら、配備の観測時刻の下限は09:59:59です。
原本で署名済み承認書の存在を示せる上限は10:03:01です。仮に同じ承認書を09:59:57に観測していれば、
上限は09:59:58となり、配備の観測より先と判断できます。09:59:58の観測では両端が一致します。
マニフェストを早く観測しても、承認書の存在時刻の上限は変わりません。
配備そのものと観測の時間差、署名した瞬間、承認に基づく実行の有無は引き続き不明です。

From the repository root, run the original verifier and then the comparison.

```sh
node experiments/ltep/ca01/verify.mjs
node --test experiments/ltep/ca01/observation-order.test.mjs
```

All five comparisons passed. These are AI-assisted, first-party checks of one synthetic case.
Independent external verification of these comparisons remains unconfirmed.
5例ともVSOによるAI補助付きの合成試験で、外部による独立検証は未確認です。

## Release history

On 20 December 2026, VSO added four tests to each of the
[authority](authority-lookup.test.mjs) and [retry](retry-evidence.test.mjs) suites.
All eight additions passed with Node.js v24.14.0. The [worksheet](release-history.md)
has nine rows. Some tests compare several rows, and others check conflicting or incomplete inputs.

### Permission over time

The first rule checks the status of the exact signed approval at tick 12. The second requires
continuous permission from tick 8 through tick 12. Changes occur only at tick boundaries.

| Case | Active at 12 | Active throughout | Evidence |
|---|---|---|---|
| A1 | Yes | Yes | All five ticks show active status. |
| A2 | Yes | No | Suspension took effect at 9 and permission resumed at 11. |
| A3 | Yes | Unknown | Observations at 8 and 12 fit both A1 and A2. |
| A4 | Unknown | No | The suspension at 10 disproves continuity. The status at 12 is missing. |

The status history must refer to the same signed approval. Two conflicting reports at one
tick invalidate this comparison. Copies of one report cannot fill a missing tick.

**日本語**　A1とA2は時点8と12の記録が一致します。A2では9から11の直前まで承認が停止し、
判定時に有効でも、全区間で有効という条件を満たしません。両端だけのA3では途中の状態が不明です。
A4では時点10の停止だけで継続性を否定できますが、判定時の状態は分かりません。

### A rejected retry

The gate consumes one permit for A, sends one instruction, receives no acknowledgement
and rejects B. The destination starts a workload on each delivery. All five rows have
the same gate log. Only the destination evidence and its coverage vary.

| Case | Minimum starts | Exact total in the window | Evidence |
|---|---:|---|---|
| R1 | 0 | 0 | The complete export is empty. |
| R2 | 1 | 1 | S1 belongs to A. |
| R3 | 2 | 2 | S1 and S2 both belong to A. The first dispatch arrived twice. |
| R4 | 1 | Unknown | A partial export containing S1 fits both R2 and R3. |
| R5 | 1 | 1 | Two copies of S1 identify one start. |

The comparison checks the operation, environment, manifest, artifact, signed approval and permit
before counting starts. A conflicting identifier invalidates the comparison. All counts assume
truthful records and the stated coverage. A later start outside the window remains possible.

**日本語**　再試行Bを拒否した記録は同じでも、試行Aの指示が届かない場合、1回届く場合、
2回届く場合で起動回数が変わります。R4は少なくとも1回で総数は不明です。
R5では同じ起動IDの記録を2回受け取っても、起動は1回です。

Run both suites from the repository root with Node.js 24.

```sh
node --test experiments/ltep/ca01/authority-lookup.test.mjs experiments/ltep/ca01/retry-evidence.test.mjs
```

These are AI-assisted, first-party simulations. The original CA01 file contains no such status
history or retry log. Enforcement in the original case remains unresolved. Independent external
verification of these additions remains unconfirmed.

追加分はVSOがAIの補助を受けて実施した合成試験です。原本にはこの状態履歴や再試行ログはなく、
実際に承認を強制したかは未確定です。追加試験の外部による独立検証は未確認です。
