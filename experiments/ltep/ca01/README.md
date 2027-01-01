# LTEP-CA01 synthetic change approval

An auditor reviewing the deployment of model M-27 has a signed approval, a release manifest,
deployment and runtime observations, and two preservation receipts. What can the auditor establish
about who approved this release and when? VeritasChain Standards Organization (VSO) prepared this
single, synthetic case for written review of Long-Term Evidence Preservation (LTEP).

## Identify the input

The [original case file](LTEP-CA01-inputs.txt) is UTF-8 JSON. The 2026-12-06 edition is 6,201 bytes.
Its SHA-256 over the complete file is
`e5bf5018d58be8800b1564e7c509ff5e79598ef9c4b42e0ca6e85c7d9d12de5d`.
Download the raw file to preserve whitespace and its final newline.

## Reproduce the byte checks

From the repository root, run the checker with Node.js 24. It uses built-in modules and runs offline.

```sh
node --version
node experiments/ltep/ca01/verify.mjs
```

To check a copy you received separately, give its path as the last argument.
The checker prints the file digest, checks it against the edition above, and then reports each
signature and digest reference. A mismatch exits with a nonzero status.

The same byte boundaries apply when implementing the checks in another tool.

1. Parse the outer JSON. For each record, encode the parsed `signed_text` string directly as UTF-8.
   Preserve its exact bytes. Reformatting the inner JSON or appending a newline changes the signed message.
2. Use the record's `key` to select the Base64-encoded DER SubjectPublicKeyInfo from
   `public_keys_spki_der_base64`. Decode the key and `signature_base64`, then verify the Ed25519
   signature over the bytes from step 1.
3. For `artifact_sha256` and `loaded_artifact_sha256`, hash the decoded `synthetic_artifact_base64`.
   For `policy_sha256` and `manifest_sha256`, hash the exact `signed_text` bytes of
   `approval-policy` and `release-manifest`, respectively.
4. Each receipt's `object_sha256` covers the referenced record's `signed_text` bytes immediately
   followed by its decoded 64-byte signature. The original receipt references `change-approval`.
   The renewal receipt references `original-preservation-receipt`.

## Record your assessment

Use the [blank worksheet](LTEP-CA01-worksheet.txt) to record the supporting field, check, trust assumption,
conclusion and missing evidence for each claim. Identify what establishes the approver's authority
and the order of events. To assess enforcement, trace the gate decision for the release, including
any override, to the observed deployment. If that link is missing, record enforcement as unresolved.
The case stipulates six test keys with different functions and a one-second UTC accuracy bound for the
observation clocks. Record order in the file conveys no timing information.

[Try the five observation-time comparisons / 観測時刻の5例を解く](observation-order.md)
before reading the results. How far apart must two reported times be to establish strict order?
Check separately whether the deployment gate used the approval.

[Review approval status and retry records / 承認の有効性と再試行の記録を調べる](release-history.md)
on paper. Can two active observations establish continuous permission? How many starts can
an auditor count if a retry was rejected? Write down your findings before opening the tests.

[Review two runs with the setup withheld / 条件を伏せた2回の試行を評価する](paired-runs.md)
with fresh synthetic records. Separate what the gate saw from what started at the destination.
Save the first answers before revealing which run supplied the approval.

### Record the verifier run

Hash the complete input and verifier files as received, including whitespace and line endings.
Compare the verifier's digest with the one supplied by its author or computed from a pinned source.
If the original file is missing or its digest cannot be matched, record that its identity is unconfirmed.
If you edit a copy, preserve the received file and give the edited copy its own SHA-256 and run record.

If a document contains the verifier text, hash the document and the extracted file separately.
Request the original source file with a SHA-256 computed before transfer, or a pinned source revision.
Compare the bytes before changing indentation, Unicode spaces or line endings. A run of reconstructed
text establishes how that copy behaved. Matching check totals alone cannot establish source identity.

Copy this block into your notes for each run. An error before the checks start leaves all checks
untested. For a partial run, list the record IDs or fields that the verifier reached.

```text
Run date and source of result (ran it myself / reported by someone else) |
Input edition, filename, byte count and SHA-256                          |
Containing document SHA-256, if applicable                              |
Verifier filename, implementation/version and source revision if known   |
Expected verifier SHA-256 and its source                                 |
SHA-256 of the verifier as received, and result of the digest comparison |
SHA-256 of the file executed, and any changes to the received file       |
OS, runtime and relevant dependency versions                             |
Command and arguments                                                    |
Exit status, standard output and standard error                          |
Ed25519 signatures (verified / failed / untested)                        |
SHA-256 reference fields (matched / mismatched / untested)               |
```

After recording your assessment, you can compare it with the [VSO reference results](first-party-results.md)
and its [run of the public checker](first-party-results.md#public-checker-rerun-on-10-december-2026).

### Compare the first receipt with its renewal

Can a renewal verify under its own key even when the record it refers to has changed?
After the full-file check, run the [nine offline controls](receipt-controls.test.mjs) from the repository root.

```sh
node --test experiments/ltep/ca01/receipt-controls.test.mjs
```

The tests pin the same public edition by SHA-256 and create the variations in memory. They take
no submitted files. The original checker still rejects any change to the file before checking signatures.
For a comparison with another implementation, record each signature and each digest link separately.
Report the first supported observation, its clock tolerance and the renewal time in separate fields.
If a target is missing, say which comparison you could not perform.

See [VSO's results and the limits of the evidence](first-party-results.md#receipt-controls).

### Would the release start without approval?

Two paths can record the same approval, decision and workload start. Withhold the approval
and repeat the trial with the same release and policy. Does a refusal change what starts?

Run the [deployment controls](deployment-controls.test.mjs) from the repository root with Node.js 24.

```sh
node --test experiments/ltep/ca01/deployment-controls.test.mjs
```

The eight tests use the pinned case and in-memory models. The original records contain no gate
decision. The extra attempts, decisions and checkpoints exist only in this experiment.
The [nine receipt controls](#compare-the-first-receipt-with-its-renewal) remain a separate suite.

Copy this block for each attempt on each path, including overrides. Distinguish an absent
approval in a controlled trial from an approval you could not locate during review.

```text
Attempt ID, deployment path, release manifest digest and environment |
Signed approval digest, withheld in the trial, or unknown            |
Policy in force and evidence of authority at the required time       |
Gate decision and evidence the deployer consumed it for this attempt |
Separate observation of what started, time window and coverage gaps  |
Source of the expected attempt list, including refusals              |
Prior checkpoint, holder, replacement rights and recovery access     |
Supported claim, remaining uncertainty and reviewer                  |
```

If the observer missed part of the window, leave the outcome open unless other evidence
resolves it. A recorded refusal alone cannot establish that nothing started. Identify who
could replace both the log and its checkpoint, including through account recovery.

Keep mechanical results separate from the reviewer's conclusion. A tool can check signatures and
digests. If AI helps interpret the output, retain the underlying results and let a human reviewer
decide which claims the evidence supports and which need more evidence.

Compare your findings with [VSO's deployment controls](first-party-results.md#deployment-controls).

### Did every attempt reach the decision log?

Suppose a dispatcher issued attempts A, B and C. The log contains A, A and C. A reviewer can
count three entries and reproduce the first checkpoint exactly. Which evidence reveals the
missing refusal for B? What happens if the dispatcher's list also omits B?

Run the [nine attempt and custody tests](attempt-coverage.test.mjs) with Node.js 24 from the repository root.

```sh
node --test experiments/ltep/ca01/attempt-coverage.test.mjs
```

The tests reuse the public release scope. They model the dispatcher, gate, observed starts and
access rights in memory. For a separate review, record four findings.

1. **Coverage.** Identify who recorded each attempt before the decision, which paths and time
   window the list covers, and who could change it. Compare IDs, multiplicity, path, manifest,
   policy and environment. An ID alone cannot tell you the missing decision.
2. **Execution.** Compare refusals with separately observed starts for those attempts. If the
   observer missed part of the window, a silent observer leaves the outcome open.
3. **Change since capture.** Identify the exact bytes covered by the earlier checkpoint and when
   the reviewer obtained it. Compare the same log against both the current and the earlier copy.
4. **Control of the copies.** List who can replace the log, the expected list and each checkpoint.
   Include owners and recovery access. Record any shared controller and any gaps in that inventory.

See [the expected outcomes and limits of these tests](first-party-results.md#attempt-coverage-and-custody).

### What can a silent observer establish?

A reviewer sees a refusal and three empty observations. The fourth observation is missing.
Could the workload have started there? If all four observations were empty, would that tell
the reviewer why nothing started?

Run the [nine execution evidence tests](execution-evidence.test.mjs) with Node.js 24 from the repository root.

```sh
node --test experiments/ltep/ca01/execution-evidence.test.mjs
```

For a separate review, answer these questions independently.

1. **Observation.** Which routes and intervals did the observer actually cover? Link each
   start to an attempt ID, manifest, policy and environment. Identify missing observations
   separately from observations of an empty interval.
2. **Cause.** Hold the release and startup conditions fixed and vary the decision.
   Repeat with startup unavailable. When does a change in the decision change the outcome?
3. **Authority and use.** Which change was in force, and which version could the gate see?
   At what point does a grant count as spent? Give a retry a fresh attempt ID so that it
   can refer to the same grant without duplicating the first attempt.

The experiment adds hypothetical observations and a single-use rule. The original records
do not supply them. Compare your assessment with the [VSO results](first-party-results.md#execution-evidence).

### What did the gate learn from a status lookup?

Suppose an authority withdraws permission while a lookup is in flight. The gate receives
an answer saying the grant is active. Was the answer already stale when the source read
the status? Did it reach the gate before the decision? Would a different answer have
changed the decision?

Run the [lookup and continuity tests](authority-lookup.test.mjs) from the repository root with Node.js 24.

```sh
node --test experiments/ltep/ca01/authority-lookup.test.mjs
```

The signed approval digest identifies the subject. The trial adds a status service and
an observer. For each attempt, record the following separately.

| Question | Evidence to look for |
| --- | --- |
| Was a check required? | The rule in force, its scope and any applicable exception. |
| Was a request made? | The attempt ID and approval digest, plus the paths and interval covered by the observer. A gap leaves the question open. |
| Was the answer current? | The returned version, source read time and authority history. Compare the version at both the read and the decision. |
| Was the answer available in time? | Evidence of receipt at the gate and its order relative to the decision. |
| Did it affect the decision? | A controlled replay that varies the returned status while holding the attempt and timing fixed. |

Preserve the original decision. Record any later comparison against the authority history
as a separate assessment. See the [VSO results](first-party-results.md#authority-lookups).
The [continuity comparison](first-party-results.md#release-history) adds a temporary suspension and reinstatement.

### Which approval did the gate evaluate?

Two builds carry the same release label. Each has an approval signed by the same test key.
A reviewer has both approvals, an allow decision for the requested build and an observation
that the build started. Can they tell which approval the gate used?

Run the [seven approval scope tests](approval-scope.test.mjs) with Node.js 24 from the repository root.

```sh
node --test experiments/ltep/ca01/approval-scope.test.mjs
```

Keep one build fixed and change only the approval presented. Then repeat for the other build.
For each run, record the attempt ID, requested manifest digest, digest of the signed approval
the gate evaluated, decision and separately observed start. Compare these three questions.

1. Does the signature verify under the expected test key?
2. Does the signed approval cover the exact manifest in the request?
3. If the gate refuses, what does the observer record on that path?

The lab creates both approvals in memory. The original case contains no second build or
gate trace. Compare your answers with [VSO’s results](first-party-results.md#approval-scope).

### How many times did the workload start after a retry?

Attempt A times out. Attempt B retries the same operation and returns success. The final
artifact digest matches the approved release. Could A have started the workload? Could
both attempts have started it?

Run the [retry tests](retry-evidence.test.mjs) with Node.js 24 from the repository root.

```sh
node --test experiments/ltep/ca01/retry-evidence.test.mjs
```

For each trial, compare the caller’s replies and the final state with the destination’s
start records. Group the two attempts by operation. Count distinct start IDs, then identify
the attempt behind each start. Record the observation window and any gaps before reporting
an exact total. Try removing the attempt ID, omitting the last record and delivering
the same record twice. Which conclusions survive each change?

The public case provides the release and artifact. The retry and start IDs exist only
in the simulation. See [VSO’s results and assumptions](first-party-results.md#retry-evidence).
The [rejected retry comparison](first-party-results.md#release-history) keeps the gate log fixed
and varies delivery of the first dispatch.

## Reproduction of the standalone Python verifier

Bruno Baumgartner (DigiEmu) provided ca01-reference/0.1.0, a standalone Python verifier for the synthetic LTEP-CA01 case. VeritasChain Standards Organization (VSO) ran the unchanged verifier twice on the 6 December 2026 input in a read-only, network-blocked macOS arm64 environment using Python 3.13.5 and cryptography 46.0.4. Both runs matched all seven output lines Bruno reported. All eight Ed25519 signatures and all nine SHA-256 fields verified, and the preservation receipts linked back to the signed approval. In two separate controls, changing one bit in the approval signature or in the synthetic artifact caused the corresponding check to fail. Under the case’s stated key and clock assumptions, the signed approval existed by 10:03:01 UTC on 15 April 2030. The actual signing time, who used the key, and whether the deployment gate enforced prior approval remain unresolved. DigiEmu Core itself was not tested.

## External reviews of the synthetic case

Fabio Baruch reported that all eight Ed25519 signatures verified and all nine SHA-256 references matched in synthetic LTEP-CA01. VSO reproduced those checks. Baruch identified a gap between linking records and establishing enforcement. The deployment names CH-17, and the workload start record shares the artifact digest. These links do not establish that approval preceded deployment or that the release gate required it. VSO did not test the proposed controls.

Ruslan Savko — Founder, Creator and Owner of RS AI Factory.

Savko reported that all eight Ed25519 signatures verified and all nine SHA-256 references matched in synthetic LTEP-CA01. His tests detected all nine alterations. In N07, changing the artifact left all eight signatures valid, while the three artifact digest checks failed. VSO reproduced these outcomes by reconstructing the tests independently. VSO did not run Ruslan’s software or his original test files. Whether approval preceded deployment remains unresolved. This finding is limited to synthetic CA01 and implies no endorsement or platform certification.

William Holidi Hartono, in personal capacity

William Holidi Hartono reviewed synthetic LTEP-CA01 and found insufficient evidence to establish whether approval preceded deployment. VSO matched the four SHA-256 digests he reported for the input file, release manifest, artifact and signed approval. For R-042, the manifest, deployment record and workload start observation identify the same artifact by digest. The role assignment links the verified signing key to the assigned synthetic approver. The records leave open whether that person used the key, when signing occurred, and whether the deployment gate enforced prior approval. The gap in the timing evidence leaves open whether approval preceded deployment.

### How these contributions are counted

None of the four contributions above changes VSO's published implementation counts, and VSO reports no
count of independent verifications or reproductions for them. The
[dated note](../../../disclosures/2026-12-15-ca01-external-reviews.md) gives the reasons and records a
limit on VSO's re-run of the standalone verifier.

## Related work

The [historical-policy experiment](../historical-policy.md) records VSO's 40 developer-run checks on
a different set of inputs. [PR #100](https://github.com/veritaschain/vap-spec/pull/100) brought that
work into `main` on 5 December 2026. Independent reproduction of those 40 checks was unconfirmed
as of 7 December 2026. The [published interoperability demo](https://github.com/veritaschain/vap-spec/releases/tag/vap-interop-demo-v0.2.0)
predates that merge. The separate B-series renewal-graph work is tracked in
[PR #102](https://github.com/veritaschain/vap-spec/pull/102).
