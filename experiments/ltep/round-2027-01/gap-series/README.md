# LTEP January 2027 candidate gap checks

**Status:** separate author-side experimental supplement, not submitted to the round, not adopted, not VAP/SCITT conformance. Base round revision: [c02578c6a1c601fd6cb6fb7ef1f201f02c4ed69a](https://github.com/veritaschain/vap-spec/tree/c02578c6a1c601fd6cb6fb7ef1f201f02c4ed69a/experiments/ltep/round-2027-01). The base runner, 26 R outcomes and 12 M01/M02 outcomes are unchanged. This supplement uses its own **LTEP-ROUND-2027-01-GAP-v0** synthetic wire contract, not the base R01 COSE/receipt byte contract.

The test cases are original synthetic data, with relative integer millisecond clocks. No external attachment, private correspondence, real keys or personal identity is included. The fixed deterministic keys are intentionally public test keys. Never use them outside this lab.

## Reproduce

From this directory, using Node.js 24. No package installation or network access is needed.

```sh
sha256sum -c SHA256SUMS
node run.mjs > /tmp/ltep-gap-report.json
node --test test.mjs
sha256sum /tmp/ltep-gap-report.json
# Optional: separate verification of the supplied signature bytes:
python3 openssl-check.py
# Optional: generate the fixtures into a new directory:
node generate.mjs /tmp/ltep-gap-reproduced
cmp fixtures/context.json /tmp/ltep-gap-reproduced/context.json
cmp fixtures/vectors.json /tmp/ltep-gap-reproduced/vectors.json
```

An individual checker does not consume the oracle or generator:

```sh
node verify.mjs fixtures/vectors.json fixtures/context.json M07-variant
```

The batch runner checks the frozen expectations separately after evaluation. Exit 0 means all expected outcomes and required reasons match and all eight targeted mutants are killed; 1 means a divergence or unsuccessful targeted mutation check; 2 means an unconfirmed execution without such a divergence. An exception is not a mutation kill or an evidence verdict. The individual checker exits 2 on unusable input/context, not on an ordinary INVALID claim.

## Inputs and claims

- The caller pins the separately distributed context and selects the case's K. Trust, completeness of the supplied signer inventory, signed-source admission, clock accuracy, and the single designated route policy are stipulated experimental facts.
- For each record, verify Ed25519 on exact UTF-8 of `signedText`, without JSON reserialization. Signatures are sorted pairs of key identifier and canonical Base64 bytes. The record ID is SHA-256 of the UTF-8 JSON serialization of the array `[signedText, signatures]`, using the compact JavaScript JSON representation. The receipt binds the SHA-256 of exact UTF-8 `actionText`; the first proof binds the receipt envelope ID and action digest. Renewal binds both envelope IDs, action digest, route and stipulated deadlines.
- The policy signature on the receipt-role assignment is separate from the receipt signature. Authority history and status are signed by caller-admitted laboratory keys. Both root signatures must cover identical transfer bytes; an authenticated future transfer is excluded from the authority decision until its issue time is in scope. With a stipulated complete signer inventory, absence of the old signature for an in-scope transfer is a demonstrated policy violation; with incomplete inventory it remains unresolved.
- Time rules: `A = executedAt`, `P = genTime + accuracy`, `K = knowledgeTime`. An upper bound P must be strictly before grant expiry. Role assignment applies iff `validFrom <= A < validUntil`. Status/history selection uses `publishedAt <= K < nextUpdate` and `issuedAt <= K < coverageUntil`. The latest eligible status epoch is selected. Renewal must be timely and the terminal protection deadline must be strictly after K.
- Historical authorization (H) is a laboratory replay under then-available signed assertions and proof bounds, not proof that any real registration checks ran. Current admissibility (C) reassesses the same historical action under knowledge available at K, not authorization for a new action. Preservation (S) is protection of the one designated route through K under its test policy; it is neither a global proof-validity claim nor an authorization verdict.

## Control/variant pairs

V = VALID, X = INVALID, U = INDETERMINATE; order H/C/S.

| Pair | One semantic intervention | Control | Variant |
|---|---|---|---|
| M03 | Ordinary revocation takes effect at P instead of P+1 | V/V/V | V/X/V |
| M04 | Only GOOD publication moves from K to K+1 | V/V/V | V/U/V |
| M05 | Only current history issue time moves from K to K+1 | V/V/V | V/U/U |
| M06 | Terminal protection deadline moves from K+1 to K-1 after timely renewal | V/V/V | V/V/X |
| M07 | Accuracy grows from 1 to 3 at unchanged genTime=29998, so P crosses grant expiry 30000 | V/V/V | X/X/V |
| M08 | Receipt authority end moves from A+1 to A-1 | V/V/V | X/X/V |
| F01 | K advances by 1; authentic adverse notice previously in the future becomes in scope | V/V/V | V/X/V |
| F02 | K advances by 1; future transfer with only new-root approval becomes in scope | V/V/V | V/X/X |

For M07, INVALID concerns the lab proof-bound requirement, not an assertion that actual signing was late. For M06, INVALID concerns one specified route. M01 and M02 are intentionally not repeated. Generic missing-proof and tamper checks are unscored maintenance controls.

The mandatory-original versus substitute-evidence question and how unknown certificate/algorithm deadlines affect preservation remain unsettled. No missing-original expectation from that question is scored here. No normative text or externally assigned reason code is introduced.

## Recorded author-side run

Node.js v24.24.0, OpenSSL 3.5.10. Input: 16 synthetic cases, 26 distinct signed records, 27 distinct supplied signature occurrences by record (deduplicated across cases). Repeated generation reproduced both fixture files byte for byte.

| Check | Result |
|---|---:|
| Claim outcomes | 48/48 matched |
| Required reason assertions (within 48 claims) | 15/15 matched |
| Deliberately faulty local decision rules | 8/8 killed |
| Node maintenance tests (including the pair assertions and rerun) | 18/18 passed |
| OpenSSL separate-backend exact-byte Ed25519 checks | 27/27 verified |

The [local report](local-results.json) is a deterministic author-side report, not external reproduction, and no result is claimed for a third-party verifier. The eight local mutants are explicit faulty rules in this supplement; this does not mean they were executed against any third-party implementation. The OpenSSL check verifies the supplied signatures, not the semantics of H/C/S. The generator, implementation and oracle were prepared by the author with AI assistance (not independent of one another).

This is a fixed-input experimental interpreter and is **not** a generic security parser, proof of time or authority, full RFC 3161, CMS, ERS, SCITT or PKIX validation, actual certificate/algorithm protection-deadline adjudication, or production validator. It deliberately uses signed assertions in a custom JSON representation. The valid future notices/transfer scenarios do not resolve arbitrary unauthenticated or conflicting histories. Do not combine the 48 checks or maintenance count with the original 38 round outcomes as if the base round had been updated.
