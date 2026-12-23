# Q01 and Q02 • Missing originals

Two synthetic reference vectors for the no-copy case, prepared with AI assistance.
This separate experiment implements an item-based rule from a 52-case test set.
It has no normative standing in VAP, LTEP or SCITT. The reason identifier belongs
to the reference test rule. No external files, correspondence or real keys are included.
The base round and gap-series scores are unchanged.

## Run locally

Use Node.js 24 from this directory. No network or npm packages are needed.

```sh
sha256sum -c SHA256SUMS
node --test test.mjs
node verify.mjs fixtures/Q01-absent.json fixtures/context.json
node verify.mjs fixtures/Q02-absent.json fixtures/context.json
```

The standalone checker reads only the supplied input and pinned context.
The test harness compares actual results with `expected.json`. The checker
returns exit 0 for a completed reference assessment, including INDETERMINATE.
Exit 2 means unsupported or damaged input and carries no evidence verdict.
Run `node generate.mjs NEW_DIRECTORY` to regenerate the three fixture files.
All deterministic signing keys are public test material.

## What the pair distinguishes

| Omitted original | Historical authorization | Current admissibility | Stored bytes | First deadline | Preservation |
|---|---|---|---|---|---|
| Q01 · ExecutionReceipt | INDETERMINATE | INDETERMINATE | VALID | unavailable | INDETERMINATE |
| Q02 · CertificateStatus | INDETERMINATE | INDETERMINATE | VALID | 70000 | VALID |

Each original collection has one document and 13 signed records. One signed record
is omitted before timestamping. The other 12 keys are present and the omitted key
is in both policy and history. The shared original items have identical bytes.
Both omissions block historical and current replay by construction. These axes
are fixture prerequisites, with no general authorization engine behind them.

Preservation asks whether the package stayed protected through K. The initial
deadline depends on Certificate, OrganizationAuthorization, OperationPermit,
ExecutionReceipt, ExecutionBindingEvidence, OrganizationDelegationPath,
OrganizationApprovalSet and OrganizationDelegationStatus. The local model
uses signed certificate observations for all eight roles. Q01 lacks the receipt's
certificate observation. Looking up its key cannot supply its certificate expiry.
The result is `ORG_HISTORY_PROOF_UNAVAILABLE` with a null deadline.
Q02 retains every deadline-bearing role. The earliest applicable bound comes
from a certificate. VALID depends on the remaining evidence and timely protection.

## Local encoding and assumptions

- All times are synthetic relative integer milliseconds. The first proof upper
  bound is 20000 and renewal is at 60000, before the Q02 minimum of all key,
  algorithm, hash and certificate bounds (70000). Protection extends to 100000,
  beyond K = 90000. The selected times imply no general boundary rule.
- Each Ed25519 signature covers the exact UTF-8 bytes of its signedText. Keys
  are Base64 DER SPKI. The clock signs a SHA-256 digest of the UTF-8 storedText
  and then a renewal over the SHA-256 digest of the compact JSON array
  [first.signedText, first.signature] as serialized by JavaScript.
- The caller pins the supplied context. Clock observations, certificate metadata
  and protection intervals are laboratory assumptions. The format does not
  implement X.509 validation, RFC 3161, CMS or ERS.
- An early or late external copy for either omission remains unresolved.
  All four scenarios are excluded from both inputs and expectations.
  M01 and M02 stay in their existing series.

## Local verification

Node.js v24.24.0 matched all six reference outcomes and the associated diagnostics.
All 14 tests passed, including byte-identical regeneration and damage controls.
A separate OpenSSL 3.5.10 CLI check verified 14 signature occurrences per input,
including shared records in both counts. This was an author-side check.
