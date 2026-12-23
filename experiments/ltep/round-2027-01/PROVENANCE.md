# Source and derivation record

Prepared 2026-12-17 as a private, AI-assisted VSO draft. Subsequently staged for publication in a VSO public draft branch; no external round submission or approval is claimed. Upstream public repository: https://github.com/veritaschain/vap-spec/tree/865b360ec0f3363325b571f2ec46c487d8dc3bb1. All copied sources are unmodified. Git blob SHA-1 and complete-file SHA-256 were checked against authenticated connector retrieval and, where published, expected SHA-256. Generated lab-sample.json is the deterministic Node stdout (not a copied Git blob). Root upstream license notice retained; new draft content uses the same attribution model subject to VSO approval. Credit: VeritasChain Standards Organization, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changes: separate simplified Ed25519 lab and R-series, not changes to upstream sources.

- LTEP design (R7 Rev 0.1, unadopted): https://github.com/veritaschain/vap-spec/blob/865b360ec0f3363325b571f2ec46c487d8dc3bb1/proposals/ltep/README.md
- CA01 baseline and scope: https://github.com/veritaschain/vap-spec/blob/865b360ec0f3363325b571f2ec46c487d8dc3bb1/experiments/ltep/ca01/README.md
- LAB-v0, framing and expected outcomes: https://github.com/veritaschain/vap-spec/blob/865b360ec0f3363325b571f2ec46c487d8dc3bb1/experiments/ltep/README.md
- PQ-SCITT laboratory receipt shape (P04/P16/P17/P18/P19), actual PQ suite not reused/run: https://github.com/veritaschain/vap-spec/blob/865b360ec0f3363325b571f2ec46c487d8dc3bb1/experiments/ltep/pq-scitt.md
- Historical model (especially H04–H06, H12, H24, H27): https://github.com/veritaschain/vap-spec/blob/865b360ec0f3363325b571f2ec46c487d8dc3bb1/experiments/ltep/historical-policy.md
- External review counting disclosure: https://github.com/veritaschain/vap-spec/blob/865b360ec0f3363325b571f2ec46c487d8dc3bb1/disclosures/2026-12-15-ca01-external-reviews.md — no independent verification count reported; external reviews do not establish adoption or implementation counts.
- Round rules (pinned): https://github.com/Composable-Evidence-Criteria/action-ref-conformance/blob/02d67fe216441f15074dc9376f28517290d982ee/rounds/2027-01/README.md
- Proposed operating mechanics and point 8 (open on preparation date): https://github.com/Composable-Evidence-Criteria/action-ref-conformance/issues/15
- AAC pinned classification: https://github.com/Agent-Authority-Conformance/aps-conformance-suite/blob/d9ede5728314b026f1aa0449fd2c84a8fcbe2aae/CONTRIBUTING.md
- AAC mode definitions: https://github.com/Agent-Authority-Conformance/aps-conformance-suite/blob/d9ede5728314b026f1aa0449fd2c84a8fcbe2aae/docs/RUN-REPORT.md

Historical sources are contextual, not claims that the new pack has been reviewed. No off-list email or personal information is included in these submission files.

## Local preparation run

2026-12-17, AI-assisted private preparation environment. Treat as author-side draft validation, not a VSO human attestation or independent run, not a January round report.
- Node v24.24.0; openssl 3.5.10 (system); Python 3.12.16, cryptography 50.0.0 for optional LAB sample only (upstream documents 50.0.2; not the documented version; not an admission claim).
- `node run.mjs` twice: byte-identical output; 26/26 expected outcomes and targeted reason checks, exit 0. `local-results/full.json` digest 4e2f39c26ef2780e00812cd45199a47e4c00b38506fdbceaef1bfedd35087822.
- `node run.mjs inclusion` and `node run.mjs registration`: each 13/13 executed matches, 13 top-level unconfirmed checks, exit 2. See local-results.
- Generation repeated in a new directory and all 47 fixture files (including context) compared by content (see actual manifest; count is informational only).
- CA01 command succeeded on original bytes: 8 signatures, 9 fields. LAB command reproduced sample SHA-256 and 22 outcomes. Python selected positive sample checker passed, not all mutations. No H/X, P-series, G-series, J-series or CA01 extensions rerun for this pack.
- Local reports are examples of recorded execution only; external runner should create their own output and publication URL.

## January draft extension · 2026-12-23 JST

VSO author-side preparation with AI assistance, building on
[the original R-series draft](https://github.com/veritaschain/vap-spec/tree/895ae3abff8c15e377575e0b4cd85ccb1997ab38/experiments/ltep/round-2027-01).
The new [M-series](m-series/README.md) uses synthetic public test data and the original published
R01 bytes. Its three claims are separate from the two original R-series claims.
No third-party attachment, private correspondence, operational key or personal identity is included.
The fixed R inputs, R expectations, original R runner and its example outputs remain unchanged.

Local preparation on Node.js v24.24.0 using built-ins, with OpenSSL 3.5.10 for a second
signature check. The author prepared the vectors, claim inputs and recomputation code.
This is an author-side check (Mode A, author-produced), with no external run or submission implied.

| Command | Observed result | SHA-256 of stdout including final LF |
|---|---|---|
| `node run.mjs` | R 26/26 | `4e2f39c26ef2780e00812cd45199a47e4c00b38506fdbceaef1bfedd35087822` |
| `node run-round.mjs m` | M 12/12 | `24ed1be7e86ceb627e3f46e941e4455f12ee50be4e0c17aaa56473d75c3a224b` |
| `node run-round.mjs` | Combined 38/38 | `59e20364cd788ec0e2636731d893ab494878dc7dbeb06e3b9b0f10f171e1b248` |

All three commands exited 0. The separate OpenSSL check verified the 15 supplied signature
occurrences across four M inputs, including repeated signatures. Each input used the appropriate
pinned DER public key, decoded signature and exact UTF-8 signedText with
`openssl pkeyutl -verify -rawin -pubin -keyform DER -inkey key.der -in signed -sigfile sig`.
The M02 variant has three signatures. The other three inputs have four each.
