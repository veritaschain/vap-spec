# LTEP-TSA-LAB-v0: local RFC 3161 three-generation chain

**Status:** unadopted, first-party, AI-assisted experimental contract.
**Baseline:** PR #100 at `28b2f0c10d9c60ca9e3abd1a769a624bb6046e07`. This is not a production verifier,
SCITT adapter, VAP/ERS-conformance claim, independent implementation or
registered profile. No specification bytes or historical fixtures change.

## Implemented experiment

The original Node sample is generated afresh and its signed batch and
commitment checked by the Python crosschecker. The follow-up also checks
the three original event preimages, leaf/signature bytes, producer
signatures, policy binding, tree root and original batch commitment.

OpenSSL creates two separate local RSA-2048 CA/TSA hierarchies, A and B,
with critical time-stamping EKU on signer certificates. Both are operated
in one laboratory and use its local clock. Neither operational independence
nor clock accuracy is established. Requests and responses are actual RFC
3161 ASN.1/DER structures, not JSON receipt surrogates. The test policy OID
uses the RFC 5612 documentation enterprise number.

| Stage | Imprint hash | Local TSA | Protected scope |
| --- | --- | --- | --- |
| G0 initial | SHA-256 | A | Exact original signed batch commitment preimage; imprint equals LAB-v0 commitment |
| G1 proof renewal | SHA-256 | B | Exact G0 preimage, request and response, prior policy, laboratory TSA policy and both root certificate byte strings |
| G2 hash-tree renewal | SHA-512 | B | Exact G0/G1 preimages, requests and responses, original event preimages, event leaf/signature bytes, policies and root certificate bytes |

G1/G2 are signed by the synthetic Ed25519 holder key. Each binds the
sorted byte-object manifest, tree root and typed predecessor imprint.
Frame labels are local domains, not registered identifiers. The new
commitment covers original data, not just old EventHash values.

RFC 4998 §5.2 distinguishes timestamp and hash-tree renewal; its timestamp
renewal keeps the old tree hash, while hash-tree renewal covers original
archived objects and earlier evidence. The lab uses SHA-256 for G1 and
SHA-512 for G2, but does not implement the ERS ASN.1 sequence or its
tree syntax. Retaining the complete TimeStampResp and query is a local
design choice.

For each stage, OpenSSL verifies the response against the actual
committed bytes and separately the retained query, including nonce and
requested policy. The expected algorithm, root, policy and scope come
from the fixed lab rule, not the response. A separate caller-supplied
trust directory establishes the test boundary; recording those public
roots in the new manifest is not proof of independent trust.

The caller supplies the evaluation epoch to OpenSSL via -attime.
The local genTime values are checked against that epoch and for
nondecreasing order. All recorded generations occurred in one second.
The exact prior-proof bytes establish construction order within the
fixture, not independent historical time or an actual multi-year interval.

## Reproduce

Use Python with cryptography 50.0.2 and Node.js. The 5 December recorded run
used cryptography 46.0.4; see the
[dependency update note](dependency-update-2026-12-07.md). From the repository root:

```sh
python -m pip install cryptography==50.0.2
python experiments/ltep/tsa_chain.py generate /tmp/ltep-tsa-new
epoch=$(python -c 'import json; print(json.load(open("/tmp/ltep-tsa-new/report.json"))["evaluation_epoch"])')
python experiments/ltep/tsa_chain.py verify /tmp/ltep-tsa-new/pack.json /tmp/ltep-tsa-new/trust --attime "$epoch"
```

Use a nonexistent output directory and do not use Python -O.
Generation uses fresh random TSA keys, nonces and the current local time,
so a rerun does not produce identical bytes. Temporary issuer directories
are removed before the final recheck. Only public certificates, synthetic
evidence, queries/responses and reports are exported. Removing temporary
files is not a secure media-erasure claim.

The verify command is an offline positive-sample recheck under the same
first-party code and OpenSSL, not a general untrusted-input API or a
second implementation. It checks original signatures and commitment,
three timestamp stages, two renewal bindings and local time order. It
does not rerun the negative mutations.

## Recorded run: 5 December 2026

The [local execution record](tsa-run-2026-12-05.json) records observed
outcomes, source/output digests and the evaluation epoch. All **18/18**
T-series checks matched the explicit expectations: 3 VALID, 11 INVALID,
4 INDETERMINATE. An offline invocation after temporary key-file removal
returned six VALID checks.

| Cases | Boundary |
| --- | --- |
| T01–T03 | Initial DER timestamp, proof renewal, full hash-tree renewal |
| T04–T06 | Wrong imprint, another nonce, wrong configured root |
| T07–T10 | Altered/missing earlier response and altered/missing original |
| T11–T12 | Valid new timestamp on digest-only scope or wrong predecessor does not make the historical/full-scope claim pass |
| T13–T16 | Malformed DER, substituted response, missing response, mismatch despite missing response |
| T17–T18 | Wrong expected hash and changed intermediate proof |

INVALID means rejection under the established local fixture contract,
not a general P1 verdict about arbitrary historical evidence. The previous
22 E-series checks are a separate experiment. The exact local positive
chain and public roots were exported to the maintainer as a ZIP; its digest
is recorded, but that ZIP is not committed. A successful dedicated CI run
will generate and retain its own public sample artifact.

## Limits

No public/independent TSA, external clock validation, SCITT Receipt,
PQC signature, complete historical certificate/revocation policy, actual
algorithm break, secure deletion, arbitrary parser, partial inclusion
proof or untrusted renewal graph traversal is implemented. No conformance
or lifetime assurance is established. The scope is fixed and there are
three stages and two renewals. No original signed object is rewritten.
The external network was unavailable for a public TSA run; no evidence or
digest was sent to an external TSA.

References: [RFC 3161](https://www.rfc-editor.org/rfc/rfc3161),
[RFC 4998 §§1.2, 5.2–5.3](https://www.rfc-editor.org/rfc/rfc4998),
[OpenSSL ts](https://docs.openssl.org/3.5/man1/openssl-ts/),
[P13](../../proposals/anchor-statement-candidates/README.md),
[LTEP](../../proposals/ltep/README.md).
