# January 2027 · M01 and M02

These two paired synthetic vectors extend the [January round](../README.md). Each control and variant
has three separately scored claims. The construction is experimental. It specifies no VAP requirement
and assigns no general rule for missing originals or alternative evidence.

## Run from the round directory

Use Node.js 24 with built-in modules. The published inputs are fixed. A verifier never needs to
generate a record, contact a service or load the author's expected outcomes.

```sh
node run-round.mjs m > m-result.json
node m-series/verify.mjs m-series/fixtures/M02-variant.json m-series/fixtures/context.json
```

The first command compares all four observations with [expected.json](expected.json).
The second emits one observation without loading an expectation. The full round command is
`node run-round.mjs`. It preserves the existing R-series report as `series.R` and adds `series.M`.
For a separate implementation, read the byte rules below and the [R-series contract](../BYTE-CONTRACT.md).
Only consult the expected outcomes after recording observations.

## Inputs and claims

Each input is a JSON file in [fixtures](fixtures/) with a transfer, signed grant status and
signed archive renewal. All four use the same caller-selected [context](fixtures/context.json),
the R01-complete files and the original [R context](../fixtures/context.json). Run the R01
registration replay and inclusion checks on those bytes. The R epochs 50 and 150 remain abstract.
M uses a separate synthetic timeline in integer milliseconds. There is no conversion between the clocks.

| Input | Only semantic change | Historical authorization | Current admissibility | Preservation |
|---|---|---|---|---|
| M01-control | Compromise starts at 20000 | VALID | INVALID | VALID |
| M01-variant | Start moves to 20001 | VALID | VALID | VALID |
| M02-control | Old and new roots sign the same transfer | VALID | VALID | VALID |
| M02-variant | Only the new root signs | VALID | INVALID | INVALID |

The 12 cells are individual expectations. There is no overall evidence verdict. An expected
INVALID counts as a match only if the required reason also matches.

### Bytes, signatures and trust

1. Read the exact R01 files in this order: `statement.cbor`, `receipt.cbor`,
   `historical-policy.cbor`, `issuer-auth.cbor`. Form a deterministic CBOR array of these four
   byte strings using the R codec. The lowercase SHA-256 hex of that array is
   `eee9b7f14693240b30f8020327db3f8c784d12ce98fc720c88f0280f2b20e0db`.
   Compare it with the caller's first proof, the grant status and the renewal.
2. Keys are caller-pinned Ed25519 DER SubjectPublicKeyInfo in lowercase hex. Verify each
   Base64 signature over the exact UTF-8 bytes of its decoded `signedText` string. Add no
   newline and never reserialize that string for verification. The old and next signatures
   cover identical transfer bytes. The next key signs the status and renewal separately.
   Actual signature results are recorded even if this key's authority is rejected.
3. The old root is serial 1. Its identity is SHA-256 over the exact compact ASCII JSON
   `{"serial":1,"spki":"<lowercase hex>"}` with the old SPKI substituted. Require the next
   serial, the exact previous digest, the caller-selected next SPKI distinct from the old,
   domain `urn:ltep:round:2027-01:m`, kind `successor`, and an issue time after P and by K.
   The transfer takes effect at 45000. Accept only if both pinned keys sign.
4. The caller stipulates a complete signer inventory. Under that explicit assumption,
   absence of old approval violates the transfer rule. With incomplete inventory and a
   missing signature, the transfer is INDETERMINATE. A supplied signature mismatch is
   INVALID. An accidental loss or edit of a published file is an input identity problem,
   never a reason to silently regenerate the file.

### Decisions

- **historicalAuthorization** uses R01 registration replay and the stipulated proof of the
  exact pack. Require execution A = 10000 ≤ P = 19999 + 1 = 20000 < authorization expiry 30000.
  P is an upper bound, not an observed signing time. No later status or transfer changes this check.
- **currentAdmissibility** reassesses that same grant at P using knowledge at K = 90000.
  Require historical authorization, approved transfer and an authenticated successor status
  for the same domain, pack and grant. Require transfer issue ≤ publication 80000 ≤ K <
  next update 110000. GOOD passes. In M01, discovery at 75000 follows P and precedes publication.
  Only a known compromise starting at or before P changes this answer to INVALID.
  M01 changes only the start and the resulting status signature. This is a grant-level event,
  with no change to the archive authority.
- **preservation** requires R01 inclusion, the correct pack, approved transfer and an authentic
  renewal in the same domain for this pack. Require transfer issue ≤ renewal 60000 ≤ K,
  renewal < first deadline 70000 and K < terminal deadline 100000. This claim is limited to
  the specified route. It shares the successor dependency with current admissibility, so
  M02 changes both answers while the historical replay remains valid. Its new signature,
  status and renewal are byte-identical to the control.

The timing facts, root pins, completeness of the signature list and initial existence
bound are synthetic assumptions. This lab checks no external timestamp, real-world
compromise, service enforcement, outside history, independent custody or full ERS chain.

## Maintainer checks

```sh
node m-series/test.mjs
node m-series/generate.mjs /tmp/ltep-m-new-directory
```

Regeneration requires a new destination. Test-only Ed25519 seeds are 32 repetitions of
decimal byte 21 (old) and 22 (next). The author generator reads the published R01 pack.
The tests regenerate all five M files and compare bytes, check that the pair changes are
isolated, and exercise incomplete inventory, wrong signatures and reporting failures.
The incomplete-inventory control expects VALID / INDETERMINATE / INDETERMINATE for M02.
These maintenance controls do not add scored round claims.
