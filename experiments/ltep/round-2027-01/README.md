# LTEP-ROUND-2027-01-v0 — key and policy rollover (candidate)

**Status:** public draft for VSO review; experimental, unadopted LTEP research, not VAP v1.2 or SCITT conformance. Proposed producer: VeritasChain Standards Organization (VSO), with AI-assisted preparation; human review and formal round submission are pending. All objects, dates, roles and keys are synthetic. Nothing here certifies a system, proves actual registration, authenticates historical time or establishes operational independence.

The full draft comprises **13 R cases and two M pairs**. Run all 38 claim checks with Node.js 24
from `experiments/ltep/round-2027-01` in a clean checkout of the pinned commit.

```sh
node --version
sha256sum -c SHA256SUMS
node run-round.mjs > round-output.json
sha256sum round-output.json
```

| Series | Input shape | Claims | Frozen expectations |
|---|---|---:|---|
| [R01–R13](BYTE-CONTRACT.md) | Bare COSE Statement, detached Receipt, policy and issuer evidence | 13 × 2 = 26 | [expected.json](expected.json) |
| [M01–M02](m-series/README.md) | R01 plus signed grant, root transfer and renewal records. One control and one variant per pair | 4 × 3 = 12 | [m-series/expected.json](m-series/expected.json) |

**M01** moves a later-discovered compromise one millisecond beyond the first proof bound.
**M02** retains the successor's approval and removes only the outgoing root's approval.
The M claims distinguish historical authorization, current admissibility and preservation.
The two timelines and claim sets remain distinct. The R-only report is unchanged.

The combined runner compares outcomes and required reasons. Exit 0 means all requested checks
matched on the frozen input, 1 means divergence, and 2 means unconfirmed execution or an input
identity failure without divergence. Report any identity failure before interpreting results.
Use `node run-round.mjs m` for the 12 M checks only. This still recomputes R01 as a prerequisite.
The archived [M report](local-results/m-series.json) records author-side preparation.
Use `node test.mjs` to run the regression and regeneration tests for both series.

## R-series scope

The R series investigates two separate claims about one fixed bare COSE Signed Statement and detached-root Receipt: (1) inclusion under a caller-selected service key; (2) offline reconstruction of the *specified fixture registration checks* at the stipulated historical epoch. A successful receipt does not establish that the issuer was authenticated or that a registration policy was applied. The registration result is not a claim that a service actually executed or enforced the rules. We do not infer inclusion from registration eligibility.

## Run the R series alone

Requires Node.js 24 (built-in modules; no npm install or network access). The public inputs are committed files, not generated during the verifier run. From this experiment directory (`experiments/ltep/round-2027-01` in vap-spec):

```sh
node --version
node run.mjs > r-output.json
sha256sum r-output.json
```

The return code is 0 only when all 26 expected claim-level outcomes and targeted reason checks match; 1 if any observed result diverges; 2 if any check is unconfirmed and none diverges. Preserve the output, including divergence. Do not edit it to make an expected value match. For an independent implementation, read `BYTE-CONTRACT.md` and `fixtures/context.json`, the case directory and `expected.json`; do not use the author verifier as an oracle for computation.

Individual case and intentionally partial controls:

```sh
node verify.mjs fixtures/R02-policy-withheld fixtures/context.json all
node run.mjs inclusion > inclusion-only.json  # expected exit 2
node run.mjs registration > registration-only.json  # expected exit 2
```

A partial output reports 13 matched and 13 unconfirmed results, not 26 matches. A check omitted by the runner has execution NOT_RUN, outcome null. A checker error with no recorded result has execution ERROR, outcome null; do not translate it into evidence missing. The separate registration check can execute and report INDETERMINATE when required material is absent, with specific subcheck reasons. An executed negative/missing-evidence result can match an expectation. The round-level term "did not run" is not a cryptographic outcome.

Maintainer checks and deterministic regeneration (new directory only):

```sh
node test.mjs
node generate.mjs /tmp/ltep-round-regenerated
```

## R-series expected results

All primary controls R01–R07 and R11–R13 preserve the exact Statement, Receipt, service key and context. R02 and R03 each remove exactly one file, without replacing it with a sentinel; R04 removes both. R05 and R06 introduce genuine authority-signed *current* policy/key material, not altered signatures. R07 changes only the authenticated historical key. R08–R10 are separate proof/statement negative controls.

| Case | Input change compared with R01 | Inclusion | Registration replay |
|---|---|---|---|
| R01 | Complete historical pack | VALID | VALID |
| R02 | Historical policy omitted | VALID | INDETERMINATE |
| R03 | Historical issuer authentication omitted | VALID | INDETERMINATE |
| R04 | Both omitted | VALID | INDETERMINATE |
| R05 | Substitute signed p2 effective at 100 | VALID | INVALID |
| R06 | Substitute signed k2 effective at 100 | VALID | INVALID |
| R07 | Signed historical wrong issuer public key (k1 label) | VALID | INVALID |
| R08 | Flip one bit in Merkle sibling path | INVALID | VALID |
| R09 | Receipt omitted | INDETERMINATE | VALID |
| R10 | Flip one bit in Statement signature | INVALID | INVALID |
| R11 | Flip one bit in historical policy signature | VALID | INVALID |
| R12 | Policy absent and auth signature altered | VALID | INVALID |
| R13 | Authentic historical policy denies statement type | VALID | INVALID |

`expected.json` is the machine-readable expectation, written separately from verifier logic. Results include per-case input file presence/size/digest, reconstructed leaf/root, and each registration subcheck. The runner compares the observed outcome and relevant reason codes only after invoking the checker. Expected validity is a bounded result, not a verdict on the specification. The R12 control follows the experimental precedence INVALID > INDETERMINATE > VALID; a proven contradiction is not masked by missing material.

## Upstream assets and limits

All upstream copied sources are unmodified from public `veritaschain/vap-spec` commit [865b360ec0f3363325b571f2ec46c487d8dc3bb1](https://github.com/veritaschain/vap-spec/tree/865b360ec0f3363325b571f2ec46c487d8dc3bb1). See `PROVENANCE.md` and `SHA256SUMS`. The new compact Ed25519/COSE fixture adapts the receipt geometry of the PQ/SCITT experiment, without running or claiming its PQ algorithms. CA01 and LAB are linked via their exact input digest and batch commitment. This does not make them SCITT registration vectors. The historical-policy cases motivate the separate applicability/authority checks. Their 40 H/X outcomes are reference material only, not rerun here.

Optional supporting checks (not included in the 26 outcomes):

```sh
node upstream/experiments/ltep/ca01/verify.mjs
node upstream/experiments/ltep/run.mjs > lab.json
sha256sum lab.json
# Optional selected positive sample checks only, in a separate Python environment:
# python -m pip install cryptography==50.0.2
python upstream/experiments/ltep/crosscheck.py < lab.json
```

CA01: original 6,201 bytes; SHA-256 e5bf5018d58be8800b1564e7c509ff5e79598ef9c4b42e0ca6e85c7d9d12de5d; 8 Ed25519 signatures, 9 SHA-256 reference fields (5 distinct digest values). Under stipulated key/clock conditions only, existence by 2030-04-15 10:03:01 UTC; signer identity, actual signing time, approval before deployment and gate enforcement remain unresolved. This is not an inclusion proof.
LAB-v0: 22 local outcomes (5 VALID, 11 INVALID, 6 INDETERMINATE), generated sample SHA-256 38fa9dbeb6cb1adc49617cf33bcd0e99bb25d5a2457c3dd762f8db4715e3872d. Its Python checker covers two commitments, three signatures, two roots, policy digest and renewal reference, not every mutation or receipt. Its original experiment does not implement inclusion-path verification. The new R-series does, only for a fixed three-leaf geometry.

## Report a run

Use [RUN-REPORT-TEMPLATE.md](RUN-REPORT-TEMPLATE.md). Name the series, subset and command you ran. Report the input shape before the result; include implementation, pinned vector commit, both relationship and AAC mode/authorship classifications, ties, facts taken as given, output location and SHA-256. Declare each independently recomputed claim, omit no divergences. One row can summarize the complete R-series run; output retains case-by-case details. Split reports if recomputation pathways or authorship differ. The #15 operation proposal, including the taken-as-given column, is still a proposal as of 2026-12-17; recheck before submission.
