# Integration and regression record / 統合・回帰記録
30 December 2026 JST · synthetic exercise, not VAP conformance

## Comparison at the pinned heads
- Main: `5895aa81a73948a308cadefefed4335045d5749a`.
- Existing open PR #263 head: `315ac4f93dd7790799832562c652176dacb62e67`.
- The complete recursive trees (969 and 962 entries, respectively) were inspected. No overlapping experiment or workflow path was found. The 68 main disclosure files, 27 changed/new disclosure files on the open PR, related review suites and 176 additional candidate case/fixture/test files were inspected (text retrieval from pinned refs). No existing `VAP-NZ-LBP-` case ID or RoW-specific executable checker was identified in those files. This is not an assertion of complete semantic novelty across all possible materials or external repositories.
- The [existing trade-register exercise](../../disclosures/2026-12-27-vap-trade-registers.md) already distinguishes planned supervision, completed work, identity of the unit, role and later records. [The elevator disclosure](../../disclosures/2026-12-30-vap-elevator-records.md) refers to the same public guidance. The new fixtures use independent fictional consented-project identifiers, exact RoW fields, two independently assessed claims and cutoff-specific evidence. Cases 01, 02, 04, 08, 10/11 and 23/24 are related **regression anchors**, not claimed as new abstract principles. Other cases test distinct RoW constraints such as consent, scope, attribution, partial time coverage, licence-history boundaries, conflicting records and digest errors.
- The original 53-contact-point count and the separate MBIE guidance are already proposed in PR #263. This PR only cross-references those pending updates and adds a separate bilingual technical supplement. It neither replaces those files nor adds counts. There is no shared changed path. No private correspondence or real project records are included. The earlier worksheet remains unchanged; the new worksheet follows its independent initial/reassessment structure.

## Actual local checks
Python 3.12.16, Node v24.24.0, OpenSSL 3.5.10. Relevant repository files were reconstructed from pinned GitHub text blobs and byte-verified against the Git blob SHA-1 (full clone unavailable); therefore tests are scoped to the reconstructed suites, not a full-repository CI run.

| Check | Result |
| --- | --- |
| New RoW fixtures | 24/24 expected outcomes (includes deliberate duplicate-input rejection) |
| New independent unittest controls | 11/11 normal and 11/11 optimized mode |
| Fixture regeneration | Byte-identical to checked-in cases.json |
| Existing publication-review | 110/110; evidence JSON and CLI pass |
| Existing recovery-evidence | 13/13; CLI pass |
| Existing invoice-review | 36/36; OpenSSL four Ed25519 signatures and path comparisons pass |
| Existing secret-value-screening | 17/17 normal, 17/17 optimized; run-suite pass |

No network dependency in the new checker. The dedicated path-filtered workflow repeats the new checks on GitHub. Hosted status is not represented by this local record.
