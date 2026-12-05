# LTEP-PQ-SCITT-LAB-v0 — nested PQ signature / local COSE receipt experiment

**Status:** first-party, AI-assisted, unadopted experimental contract.
**Baseline:** Draft PR #100 at `8510aeb25bb826a575106ac1444e8965c5314348`. No production verifier, registered
profile, VAP/SCITT conformance, independent implementation, or algorithm
adoption is claimed. Previous experiments and normative bytes are unchanged.

## 1. Tested construction

| Layer | Algorithm / encoding | Meaning |
| --- | --- | --- |
| Inner slot ed | Ed25519, 64-byte signature | Classical fixture signature |
| Inner slot ml | ML-DSA-65, 3309-byte signature | FIPS 204 signature |
| Inner slot slh | SLH-DSA-SHA2-192s, 16224-byte signature | FIPS 205 hash-based signature |
| Outer issuer | ML-DSA-65, COSE alg -49 | Single issuer binds the exact inner envelope digest |
| Local receipt service | Separate ML-DSA-65 key, COSE alg -49 | Signs the reconstructed SHA-256 tree root |

The actual signatures use OpenSSL 3.5.5, not classical stand-ins. Each
generated key is local to this experiment. The inner signatures total
19,597 bytes before encoding overhead. ML-DSA uses the pure-message
operation with the default empty context (not HashML-DSA); SLH-DSA is an
inner direct signature with a local algorithm name, not a COSE algorithm
registration. The three required inner roles are a fixed test policy,
not a recommended or adopted VAP suite.

The inner CBOR statement binds the earlier Node lab's synthetic batch
commitment, a purpose/version and ordered slots (role, algorithm, SHA-512
of exact DER SubjectPublicKeyInfo). Each signature authenticates
the same statement bytes and its slot via a domain-separated CBOR array.
The complete inner envelope consists of statement bytes and signature
entries. A separately configured expected prior commitment is compared;
this is not validation of the entire earlier TSA chain.

The outer tag-18 COSE_Sign1 uses the RFC 9052 Sig_structure, empty
external AAD, protected alg/content type/kid and CWT issuer/subject
claims, and an attached payload that explicitly identifies SHA-512 and
the exact inner-envelope digest. RFC 9943 §§6–6.2 permit a single-issuer
Signed Statement about a payload hash. The inner envelope is not itself
a SCITT Signed Statement. The local DER key pin is not an RFC 9964
AKP/COSE_Key thumbprint implementation.

For the local receipt, the entry rule is SHA-256(0x00 || exact bare outer
COSE_Sign1 bytes). The fixed fixture tree has three leaves, with the
outer statement at index 2. The receipt has a detached root payload,
protected VDS label 395 = 1, and unprotected label 396 containing
proof type -1 and a CBOR [tree size, leaf index, sibling path] proof,
following the structure in RFC 9942 §5.2.1. The verifier reconstructs the
root before checking the service signature. This experiment selects
size/index 3/2 from independent fixture context; it does NOT establish
that receipt signatures authenticate size or index. The entry rule is
a lab choice, not a universal SCITT rule or registration policy.
No consistency proof, non-equivocation or authenticated timestamp is
claimed.

The inner required signatures, outer issuer signature, exact inner-to-
outer binding, and inclusion are separately checked. A fresh locally
valid outer signature and receipt over a stripped inner envelope do
not satisfy the required inner signature set.

## 2. Reproduce and offline recheck

Use Python 3.13, OpenSSL with actual ML-DSA/SLH-DSA support (local
3.5.5), and Node.js for the existing sample. No new Python packages
are needed for this experiment. The existing E/T-series remain separate.

```sh
node experiments/ltep/run.mjs > /tmp/ltep-node-sample.json
python experiments/ltep/pq_scitt.py --sample /tmp/ltep-node-sample.json --out /tmp/ltep-pq-pack
mkdir /tmp/ltep-pq-trust
cp /tmp/ltep-pq-pack/*.pub.der /tmp/ltep-pq-trust/
prior=$(python -c 'import json; print(json.load(open("/tmp/ltep-node-sample.json"))["batch_commitment"])')
python experiments/ltep/pq_scitt_recheck.py /tmp/ltep-pq-pack --trust /tmp/ltep-pq-trust --expected-prior "$prior"
```

Choose nonexistent output and trust directories. Keys and signatures
are generated afresh and the sample is nondeterministic. The second
command line selects a known lab key inventory; copying the keys does
not establish independent trust in a real system. The separate recheck
invocation imports the same verification code, uses only public objects,
does not generate private keys, and requires the caller to select the
trust directory and prior digest. The files are bounded, narrow
deterministic CBOR fixtures, not a general-purpose hostile-input CBOR,
PKI or COSE verifier. Backend failure is treated as mismatch only in
this controlled fixture context. No side-channel, denial-of-service,
algorithm certification or production key-admission claim is made.
Temporary private-key files are removed, not securely media-erased.

## 3. Recorded execution — 5 December 2026 JST

See [dated local run record](pq-run-2026-12-05.json) for case results,
source hashes, public sample hashes and environment. All 32 assertions
matched: 12 VALID, 13 INVALID and 7 INDETERMINATE. These count different
bounded claims, not 32 full conformance tests. P07's three VALID
outcomes refer ONLY to the outer/binding/inclusion checks on stripped
inner envelopes; P06 correctly reports the missing required inner slot
as INDETERMINATE.

| Cases | Observation |
| --- | --- |
| P01–P04 | Three actual inner signatures, outer PQ signature, binding, detached inclusion |
| P05–P07 | Three signature mutations, three missing slots, three separate valid outer/receipt results |
| P08–P13 | Downgrade, substituted/missing inner, missing/swapped key, duplicate slot |
| P14–P21 | Outer tamper, wrong entry/path, missing receipt/trust, independently pinned size, issuer context, prior reference |
| P22–P24 | Recheck public bytes after removing temporary private-key files |

Three separate public-only invocations additionally produced VALID (six
checks), INDETERMINATE (missing ML key), and INVALID (wrong independently
expected prior). They reuse the same implementation and are not counted
again in the 32 assertions. Authenticated time is NOT_ASSESSED. The local
public ZIP was exported to the maintainer; its exact digest is recorded
but the ZIP is not committed. CI produces fresh public results.

## 4. Open boundaries

- No real network Transparency Service, SCRAPI, externally issued
  Receipt, independently established service identity or trusted time.
- No full SCITT registration/replay or consistency semantics, general
  VDS verifier, RFC 9964 AKP serialization, external COSE library
  interoperability or independent-party verification.
- No SLH-DSA COSE code point is assigned: draft-ietf-cose-sphincs-plus-11
  remains work in progress (checked 5 December 2026), and its proposed
  128s variants are not the inner 192s algorithm used here.
- No actual quantum/classical compromise, archival policy transition,
  PQ-protected full TSA/SCITT renewal graph, long-term security guarantee,
  normative layout, conformance, or certification. The prior reference
  alone does not preserve original data. Full LTEP renewal still needs
  exact original objects and earlier proofs as defined in R7/P13.
- The P-series uses a local oracle embedded in the runner, not
  independently specified standard vectors. Keep the lab separate.

References: [FIPS 204](https://csrc.nist.gov/pubs/fips/204/final),
[FIPS 205](https://csrc.nist.gov/pubs/fips/205/final),
[RFC 9964 §§5, 8.1](https://www.rfc-editor.org/rfc/rfc9964),
[RFC 9052 §4.4](https://www.rfc-editor.org/rfc/rfc9052),
[RFC 9943 §§6–6.2](https://www.rfc-editor.org/rfc/rfc9943),
[RFC 9942 §5.2.1](https://www.rfc-editor.org/rfc/rfc9942),
[SLH-DSA JOSE/COSE -11](https://datatracker.ietf.org/doc/draft-ietf-cose-sphincs-plus/11/),
[P13](../../proposals/anchor-statement-candidates/README.md),
[LTEP](../../proposals/ltep/README.md).
