# VSO reference results for LTEP-CA01

VeritasChain Standards Organization (VSO) performed this AI-assisted check on 7 December 2026.
It covers one synthetic change approval, edition 2026-12-06.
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
Both a pre-deployment signature and a later signature before that observation fit the records.

**Did the deployment gate enforce approval?** The deployment observer recorded the release and
loaded artifact. The fixture supplies no gate decision showing that it checked this approval and
used it to permit deployment.

**What does the 2033 renewal preserve?** Its signed receipt binds the original receipt, including
the original signature. The earliest supported upper bound on the approval's existence remains
the 2030 observation.

The [byte-level procedure](README.md#reproduce-the-byte-checks) gives the steps for repeating the mechanical checks.
