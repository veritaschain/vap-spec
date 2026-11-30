# First-party integrity review of VAP v1.2.0 Draft 3: review record

**Recorded:** 30 November 2026 (JST). **Status:** informative review record;
unadopted. **Formal proposal number:** none.

This record supports [section 7 of the CHANGE-002 preparation register](../../proposals/CHANGE-002-CANDIDATES.md).
It changes no specification text, CHANGE-001, profile, dataset, signed artifact,
tag or release. VAP has no external implementation and no Evidence Pack accepted
in any proceeding.

**Origin and limits.** The review was first-party work prepared with AI
assistance (Claude, Anthropic) on 30 November 2026. It has not been
independently reviewed. Its executed checks used synthetic input and the
repository's public test keys.

## What was reviewed

| Item | Value |
| --- | --- |
| Repository revision | [`9bc57150432a1698e01c6560d42ff6ebe88391c9`](https://github.com/veritaschain/vap-spec/commit/9bc57150432a1698e01c6560d42ff6ebe88391c9) |
| Specification | `spec/v1.2/VAP_Framework_Specification.md`, SHA-256 `a35d5e082fd4b2f9921a78b1a71df263018320375e09fa18cf81533a18a19998` |
| Read in full | Sections 1, 4, 6 to 9 and 11, Appendices A and D and the errata of the specification; the CHANGE-002 preparation register; the P12 draft; the two interoperability demo verifiers and their generator; the signature checks of the experiments |
| Searched, not read in full | The remaining sections of the specification; VSO-VAP-CHANGE-001; the P1, P2 and P11 drafts; the 25 workflow files (triggers, permissions, action pins, expressions and credential settings) |
| Environment for executed checks | Python 3.13.18; `cryptography` 50.0.2 (its OpenSSL reports 4.0.3); `rfc8785` 0.1.4; Node 22.23.5 |

The recorded toolchain of the interoperability demo is Python 3.12 and Node 24.
The executed checks below were not repeated on it.

## Executed checks

| Check | Precondition | Observed |
| --- | --- | --- |
| The two verifiers at tag `vap-interop-demo-v0.2.0`, given the fixed pair in `interop/vap-evidence-pack-demo/security-vectors/` | The caller accepts the substituted trust file | Python and Node both report PASS with all seven checks. The verifiers on `main` both report FAIL at the trust key. This repeats the 11 November record on a different Node patch release and Python minor version |
| Signature checks in experiments without the key admission rule, at the reviewed revision, given the identity point as the configured key and a signature with R = identity, S = 0 | The caller's trust configuration contains that key | Accepted in the declared scope verifier, the pre-record gate, the erasure, publication and upload pilots, the control-state evidence companion and the collector pilot (staged over its recorded source commit). The retention adapter rejects such a key through the shared assessor |
| Two demo packs for one pinned scope: same `scope_commitment`, different event content and Merkle roots, one outcome `DENIED_AUTOMATION` and the other `APPROVED` | All three role keys sign both packs (done with the public test keys) | Both verifiers on `main` report PASS for both packs under one trust file |
| Differential run of the Python and Node verifiers on `main` over mutated packs re-signed with the public test keys | None | 31,000 cases; 2,416 passed in both; no case with different verdicts; no abnormal exit |
| Demo test suite on `main` | None | 41 tests pass |

The third row follows from the demo contract as written: the trust file pins the
scope commitment, not the Merkle root, and each receipt is a signature that does
not depend on any earlier receipt. A single verifier reading one pack cannot
tell that a second pack exists. The demo's `invalid-split-view.json` covers a
different case, a receipt whose root differs from the pack's.

The differential run is a first-party test with one generator. Agreement
between two verifiers written by the same party is not evidence that the
contract is correct.

## Readings of the specification

Six questions came from reading the clauses and are listed as R1 to R6 in the
register. None of them was demonstrated against an implementation. Subjects the
register already carried (three-valued results, the meaning of `bind`, the
Ed25519 input policy, numeric representation, declared scope, the signature
requirement level, attribution, key compromise and secret values) were found
unchanged in the specification text and are not repeated here.

## Repository checks with no finding

- All 25 workflows declare `contents: read`, pin actions by commit hash, and use
  neither `pull_request_target` nor `workflow_run`. No workflow reads a secret.
- No credential pattern was found in tracked files. The demo's private test
  seeds are public by design.
- Not hardened, and not a finding: 21 workflows do not set
  `persist-credentials: false`; Python dependencies are version-pinned without
  hashes, and three experiments use a version range.

## Not checked

- Repositories other than `veritaschain/vap-spec`.
- Branch protection and other repository settings.
- The Internet-Drafts and the Working Drafts of DAP, SMP, OAP and MAP.
- The release page was not checked through the GitHub API during the original
  review. The subsequent API check on 30 November 2026 confirmed the release
  notes already contain the 13 November known-issue warning. The initial
  automated page retrieval was incomplete. See the correction in
  [RELEASE.md](../../interop/vap-evidence-pack-demo/RELEASE.md).
  No cryptographic tests were rerun by this documentation correction.
