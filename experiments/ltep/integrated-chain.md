# LTEP-INTEGRATED-LAB-v0 — four-generation local archival renewal

**Status:** first-party, AI-assisted experiment; unadopted.
**Baseline:** PR #100 at `f555f5b16e530a404610291d7a7cac6b54172dae`. This is a fixed local research
contract. No normative VAP/ERS/SCITT format, production verifier or
algorithm registration is adopted.

## 1. Composition

This experiment uses the earlier G0–G2 local RFC 3161 package without
rewriting its bytes. The G3 manifest protects 29 byte objects, including
the exact prior JSON pack, original policy, batch statement and signatures,
three original event preimages, three original leaf encodings, all three
generations' data, queries and DER responses, the three laboratory TSA
root certificates, five newly generated public signature keys and the
integrated fixture policy. Deliberate overlap permits both exact package
binding and explicit original-byte coverage. The scope is fixed by the
verifier; it is not inferred from the received manifest.

| Stage | Protection | Scope |
| --- | --- | --- |
| G0 | Local RFC 3161 / SHA-256, TSA A | Original signed batch |
| G1 | Local RFC 3161 / SHA-256, TSA B | G0 proof and context |
| G2 | Local RFC 3161 / SHA-512, TSA B | Original objects and prior proofs |
| G3 | SHA-512 manifest, Ed25519 + ML-DSA-65 + SLH-DSA-SHA2-192s; nested ML-DSA COSE_Sign1 and local inclusion receipt; local RFC 3161 / SHA-512, TSA C | Exact G0–G2 package, original bytes, previous proofs, policy, root and role-key inventory |

The G3 statement binds the expected G0 commitment and a SHA-512 digest
of the exact G2 timestamp input. Each object row binds the object ID
and byte contents via SHA-512 over a domain-separated length frame.
Rows are sorted by ID and form a SHA-512 tree using the earlier lab's
largest-power-of-two split. The restricted CBOR encoder and direct
signature inputs are reused from the PQ lab. The inner statement
declares the required three signature slots and manifest. The outer
ML-DSA COSE_Sign1 binds the exact inner envelope. The receipt uses the
existing fixed local entry and inclusion rule. Finally a new RFC 3161
request/response commits to the length-framed exact inner envelope,
outer statement and receipt. Its query and response are retained
separately so the verifier reconstructs the committed data. No proof
includes itself in the bytes it proves.

A caller-selected fixture policy pins the expected original commitment,
role public keys, TSA roots and evaluation epoch. A supplied root or key
is not independently trustworthy merely because the new manifest binds
it. The lab checks the earlier chain using the previous TSA verifier,
then separately checks G3 signatures, byte coverage, predecessor,
outer binding, inclusion, new timestamp and local time order.
Missing material cannot hide an established contradiction.

All three TSA hierarchies are local RSA-2048 test hierarchies; the new
timestamp signature is classical. PQ signatures authenticate the G3
statement and local COSE objects, not an independently trusted PQ
clock. No actual algorithm compromise or expiry/revocation transition
is exercised.

## 2. Reproduce

Use Node, Python 3.13, cryptography 50.0.2, and OpenSSL with actual
ML-DSA/SLH-DSA support. The 5 December recorded run used cryptography 46.0.4
and local OpenSSL 3.5.5; see the
[dependency update note](dependency-update-2026-12-07.md). Run in a separate
environment, without Python -O and with nonexistent output directories.

```sh
python -m pip install cryptography==50.0.2
python experiments/ltep/tsa_chain.py generate /tmp/ltep-prior
python experiments/ltep/integrated_chain.py generate /tmp/ltep-prior /tmp/ltep-integrated
epoch=$(python -c 'import json; print(json.load(open("/tmp/ltep-integrated/report.json"))["evaluation_epoch"])')
prior=$(python -c 'import json; print(json.load(open("/tmp/ltep-prior/pack.json"))["sample"]["batch_commitment"])')
python experiments/ltep/integrated_chain.py verify /tmp/ltep-integrated --trust /tmp/ltep-integrated/trust --expected-prior "$prior" --attime "$epoch"
```

The generation command makes fresh local keys, nonces and timestamps.
For the recorded run the input was the earlier exported TSA sample
whose SHA-256 manifest was checked. The verification command reuses
the same first-party implementation and only public material, after
temporary issuer/signature key files are removed. The expected prior
and trust directory are explicit inputs. This does not establish
independent-party trust. A result named VALID is scoped to the fixed
lab contract, not a general historical assurance claim.

## 3. Recorded local execution, 5 December 2026

[Execution record](integrated-run-2026-12-05.json) contains the actual
outcomes and public artifact hashes. All 16 asserted outcomes matched:
1 VALID, 9 INVALID, 6 INDETERMINATE. A separate public-only invocation
returned 13 VALID checks and overall VALID. The earlier G0–G2 tokens
were generated at 08:18:49 UTC and the G3 token at 08:47:41 UTC. These
are local clock readings, not independent time or a long-term trial.

| Case | Overall fixture outcome |
| --- | --- |
| G01 full chain | VALID |
| G02 omitted original-object row, freshly valid G3 timestamp | INDETERMINATE |
| G03 wrong predecessor, freshly valid G3 timestamp | INVALID |
| G04 stripped required ML-DSA signature, valid outer/receipt/timestamp | INDETERMINATE |
| G05 downgraded declared suite | INVALID |
| G06 changed original | INVALID |
| G07 changed intermediate DER response | INVALID |
| G08 missing prior package | INDETERMINATE |
| G09 missing receipt | INDETERMINATE |
| G10 missing new timestamp | INDETERMINATE |
| G11 substituted receipt | INVALID |
| G12 wrong independently expected prior | INVALID |
| G13 old proof mismatch despite missing new timestamp | INVALID |
| G14 missing trusted ML-DSA key | INDETERMINATE |
| G15 wrong new TSA root | INVALID |
| G16 altered outer statement | INVALID |

G02/G03 assert that the new TSA response itself verifies; G04 asserts
that outer signature, binding, inclusion and the new TSA all verify.
The full claim still does not pass. The omitted original in G02 remains
in the raw pack; the independently required explicit object row is
absent. This is a scope-policy failure, not a demonstration of the
inability of a hash to bind bytes that are present inside another object.

The local public ZIP is delivered separately, not committed. Its
file manifest was checked; the exact prior pack hash is unchanged.
CI creates fresh, nondeterministic artifacts. The separate E/T/P/G
case families are not a standardized or independent conformance suite.

## 4. Limits and next review

The experiment deliberately fixes scope, key roles, entry rule, trust
configuration and a single evaluation epoch. It does not implement
general hostile-input parsing, arbitrary renewal graphs, historically
effective certificate/revocation decisions, key admission and cutover
policy, a network TSA/SCITT service, SCRAPI, consistency proofs, ERS
serialization, independently authenticated time, actual erasure,
or a real cryptographic break. Its inherited fixture verifier evaluates
all TSA certificates at the caller-selected epoch; it does not reconstruct
a full historical PKI state. Local deletion of key files is not secure
erasure. Neither separate implementations nor an independent party have
reproduced this result. Production use or a guarantee of lifetime
verifiability would be unjustified.

Next: externally sourced proof interoperability under independently
selected trust, explicit historical-policy evaluation, and independently
reviewed byte contracts and vectors. No normative change or adoption
is requested.

References: [RFC 4998](https://www.rfc-editor.org/rfc/rfc4998),
[RFC 3161](https://www.rfc-editor.org/rfc/rfc3161),
[FIPS 204](https://csrc.nist.gov/pubs/fips/204/final),
[FIPS 205](https://csrc.nist.gov/pubs/fips/205/final),
[RFC 9052](https://www.rfc-editor.org/rfc/rfc9052),
[RFC 9942](https://www.rfc-editor.org/rfc/rfc9942),
[RFC 9943](https://www.rfc-editor.org/rfc/rfc9943),
[RFC 9964](https://www.rfc-editor.org/rfc/rfc9964),
[P13](../../proposals/anchor-statement-candidates/README.md),
[LTEP design](../../proposals/ltep/README.md).
