# Round 2027-01 — run report (template, not an executed report)

- Runner name/handle:
- Date (UTC), environment, runtime/version:
- Spec / revision: VAP LTEP (unadopted research), LTEP-ROUND-2027-01-v0 (R) and LTEP-ROUND-2027-01-M-v0 (M), specify subset
- Vectors repository and complete commit:
- Implementation repo/commit/version (and exact adapter source/digest):
- Input shape (before result): frozen bare COSE Signed Statement, detached-root Receipt, separate caller-pinned service/authority keys and synthetic context; historical policy and issuer auth presence/replacements per R01–R13; for M01/M02, R01 plus two pairs of signed status, transfer and renewal records with a separately supplied context. State subset and any file-identity failures.
- M-specific assumptions: synthetic time bounds, pinned roots, completeness of signer inventory and a shared dependency on the successor. State whether R01, the pack digest, each signature, event timing and all three M claims were recomputed. Keep both sides of each pair in the output.
- Relationship to vectors' author: [author | independent with the author's tooling | independent implementation]
- AAC mode: [Mode A | Mode B]
- AAC authorship: [author-produced | independent]
- If author-produced: identify which vectors, claim inputs and/or recomputation implementation the runner authored:
- Tie to author (financial, contractual, business or development; none only if true):
- Facts taken as given (per verification layer; "none" only if nothing was taken as given; blank = unstated). Baseline: fixture-selected public trust pins, identity, expected historical policy/key IDs, assumed epochs and tree size/index; no external trust/history/log verification. Root, inclusion signature, policy/issuer-auth signatures, historical applicability, issuer signature and type rule recomputed by documented runner. If alternate runner imports a Boolean result, root or time rather than recomputing/validating it, explicitly name it and delimit scope.
- Exact commands, exit statuses, stdout/stderr:
- Result: report observed matches, divergences and unconfirmed checks separately for R (26 possible) and M (12 possible). Include per-axis counts, both controls and variants, IDs, skipped checks, errors and disputed outcomes. State any input identity failure even when judgments agree.
- Case-by-case output publication URL:
- SHA-256 of actual output bytes:
- Disputed cases and explanation:
- Who controlled the environment? Any producer explanation/adjustment? Who can approve/change this report? Any other relevant conflict?

## Classification examples (not assertions about future runners)

| Actual runner and computation | Round relation | AAC mode | AAC authorship |
|---|---|---|---|
| VSO with documented new VSO runner | author | Mode A | author-produced (vectors, claim inputs, implementation) |
| Third party uninvolved in those three authorships, runs same unmodified VSO tooling | independent with the author's tooling | Mode A | independent |
| Third party writes own substantive verifier for VSO inputs | independent implementation | Mode B | author-produced (runner authored recomputation code) |
| Third party uses separately written verifier, authored neither input, vectors nor verifier | independent implementation | Mode B | independent |
| VSO recomputes with independently written alternate verifier | author | Mode B | author-produced (vectors/claim inputs) |

A thin transport/comparison-only adapter does not alone alter AAC authorship; an adapter that constructs or interprets a semantic result does. For example, computing a root from the proof or deciding policy applicability is substantive recomputation. A third party who only runs the VSO runner is not using an independently implemented verifier. Classify per layer/run, not per organization name. Self-declaration of links or code independence is not certification. No external round run has happened yet. A successful compiler hash check verifies report-file identity, not independent correctness. The #15 proposed statuses verified/unverified/did not run/disputed are table publication statuses, distinct from claim results.

## One-row summary (proposed #15)

spec | revision | vectors commit | runner | implementation/version | relation | AAC mode/authorship and relationship | input shape | result | output SHA-256 and location | taken as given | status (compiler assigns)
