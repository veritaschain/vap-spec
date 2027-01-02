# LTEP lab: `cryptography` pin moved from 46.0.4 to 50.0.2

**Status:** maintenance note for experimental, unadopted, first-party
AI-assisted work. Dated 7 December 2026 (JST). No specification text, proposal
text, case definition, expected result or recorded run is changed.
**License:** CC BY 4.0.

## What changed

| Item | Before | After |
| --- | --- | --- |
| `.github/workflows/ltep-experiment.yml`, four `pip install` steps | `cryptography==46.0.4` | `cryptography==50.0.2` |
| Install command in `README.md`, `tsa-chain.md`, `integrated-chain.md`, `historical-policy.md`, `history-integration.md` | `cryptography==46.0.4` | `cryptography==50.0.2` |

The five `*-run-2026-12-05.json` records are unchanged. Four of them state
`cryptography` 46.0.4 because that is what those runs used (`pq-run` records
only its OpenSSL version), and they remain the record of those runs. The comment in `historical_integration.py` that
names 46.0.4 describes behaviour observed with that release and is unchanged.

## Why

The Python Package Index lists seven advisories for `cryptography` 46.0.4
(<https://pypi.org/pypi/cryptography/46.0.4/json>, retrieved 6 December 2026,
about 15:10 UTC):

| Advisory | CVE | First fixed release |
| --- | --- | --- |
| GHSA-r6ph-v2qm-q3c2 | CVE-2026-26007 | 46.0.5 |
| GHSA-m959-cc7f-wv43 | CVE-2026-34073 | 46.0.6 |
| GHSA-p423-j2cm-9vmq | CVE-2026-39892 | 46.0.7 |
| GHSA-537c-gmf6-5ccf | none listed (OpenSSL bundled in the wheels) | 48.0.1 |
| GHSA-m2h6-j472-rp4c | CVE-2026-69248 | 49.0.0 |
| GHSA-jwv3-5hgf-82ww | CVE-2026-69249 | 49.0.0 |
| GHSA-g6cj-pr64-35w5 | CVE-2026-69247 | 50.0.0 |

The same source listed no advisory for 50.0.2
(<https://pypi.org/pypi/cryptography/50.0.2/json>), which is the release the
other experiments in this repository already pin. 51.0.1 was the newest
release on that date; it was not evaluated here.

The lab's published instructions asked readers to install the older release.
That is the reason for the change. No analysis was made of whether any of the
seven advisories can be reached through the lab code, and none is claimed
either way. The lab uses fixed public test keys and locally built certificates
and CRLs; it is not a production verifier.

## What was re-run with 50.0.2

Local run on 6 December 2026, about 15:15 UTC, from the working tree of this
change: Python 3.13.18, Node v22.23.5, `cryptography` 50.0.2 (bundled OpenSSL
4.0.3), system `openssl` 3.0.13.

| Part | Commands | Result |
| --- | --- | --- |
| E-series sample and Python cross-check | `node experiments/ltep/run.mjs`, `python experiments/ltep/crosscheck.py` | Sample SHA-256 `38fa9dbeb6cb1adc49617cf33bcd0e99bb25d5a2457c3dd762f8db4715e3872d`, equal to the value recorded in `README.md`; cross-check printed `PASS` |
| T-series TSA chain | `tsa_chain.py generate`, then `tsa_chain.py verify` with the reported epoch | All six reported checks `VALID` |
| Historical policy cases | `historical_policy.py` | `matched` 40 of 40 |

Not run locally: the PQ/SCITT job, the integrated G0–G3 chain and the
historical integration job. They call an `openssl` command with ML-DSA and
SLH-DSA support, which the local system `openssl` 3.0.13 does not have. Their
result with 50.0.2 is whatever the `LTEP bounded experiments` workflow reports
for the commit that carries this note; a failing job there means this change
should not be merged as it stands.

## Addendum: the B-series and D-series labs (PR #102)

Added 7 December 2026 (JST) on the branch of PR #102, which adds the
`branch-graph` and `dag-graph` labs and two workflow jobs. Both jobs and the
install command in both READMEs were written with `cryptography==46.0.4` and
are moved to 50.0.2 here. `branch-graph/local-run-2026-12-05.json` is
unchanged and remains the record of a run with 46.0.4.

Local run with 50.0.2 on 6 December 2026, about 15:40 UTC (Python 3.13.18):
both labs generated their public pack, the public-only recheck equalled the
generator's offline result byte for byte, and each report gave `matched` 50 and
a `VALID` historical claim for the positive path. The comparison with the
stored expected results is left to the workflow's own assertions for the
commit that carries this addendum.

## Hosted CI confirmation (7 December 2026 JST)

[Run 47668161408](https://github.com/veritaschain/vap-spec/actions/runs/47668161408) completed successfully at source `b8d1caea5caa17e03aee262a1a9730d66da6ab6c` on 6 December UTC. Both graph jobs installed `cryptography==50.0.2` and passed their checked-in 50-case oracle and public-only recheck. All six LTEP jobs succeeded. This is first-party CI, not independent reproduction.

| Experiment | Result | Job | GitHub artifact archive SHA-256 (service-reported) |
|---|---|---|---|
| B-series | 50/50 | [146140819069](https://github.com/veritaschain/vap-spec/actions/runs/47668161408/job/146140819069) | `202d6c5e603411280586cbaff3689c323eab7451e01f35d4ab26e5041d21e1b2` ([archive 15995158291](https://github.com/veritaschain/vap-spec/actions/runs/47668161408/artifacts/15995158291)) |
| D-series | 50/50 | [146140819093](https://github.com/veritaschain/vap-spec/actions/runs/47668161408/job/146140819093) | `8c0aa98e3f02c2c21e1248efce6126a35b7a95bf8f6bfc3c35e31f77cea8579a` ([archive 15994992906](https://github.com/veritaschain/vap-spec/actions/runs/47668161408/artifacts/15994992906)) |

The archive digests are GitHub metadata, not independently recomputed; archives expire on 5 January 2027. To reproduce after expiry, use the pinned source and commands in [B-series](branch-graph/README.md) and [D-series](dag-graph/README.md), compare the offline reports with the committed oracles, and retain source, environment, inputs, outputs and new digests. Preserve the 5 December historical record unchanged. No registry assignment, normative selection, release or production claim follows from these results.

## Limits

- First-party and AI-assisted; no independent review or reproduction.
- A local re-run with a newer library is not a new recorded run. No
  `*-run-*.json` record was added.
- The bundled OpenSSL differs between the two releases (3.5.5 in the recorded
  runs, 4.0.3 here). Only the outcomes listed above were compared; the bytes of
  generated certificates, CRLs and timestamp tokens were not.
