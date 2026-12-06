# LTEP-DAG-LAB-v0: bounded multi-parent renewal graphs

**Status:** first-party, AI-assisted, non-normative experimental contract.
**Baseline:** PR #102 at `25cf2d3af2b86e8db3b79edee556ffb50f39ed08`. The separate B-series
single-predecessor experiment remains unchanged. This is not a production
historical verifier, VAP/ERS wire format or independently reproduced result.

## 1. AND joins and OR alternatives

One caller-pinned original claim/root and object inventory remain fixed.
A node now has a sorted, unique list of 0 to 4 immediate predecessor IDs.
An initial node has zero parents; any other node has one or more.
Generation is 1 + the maximum generation of its immediate predecessors.
All predecessors of a selected join are **required** (AND). In contrast,
the independently selected candidate terminal list represents alternative
complete preservation routes (OR).

A candidate is VALID only if its entire required ancestry, object scope,
signatures, observation bounds, policy, edge timing and terminal status
are established. A missing required branch makes that candidate unresolved;
a demonstrated mismatch in a required branch makes that candidate invalid.
A valid separate candidate may still support the original claim.

| Root check | Candidate terminal results | Historical claim | Selected candidate set |
| --- | --- | --- | --- |
| VALID | At least one VALID | VALID | VALID |
| VALID | All INVALID | INDETERMINATE | INVALID |
| VALID | No VALID, at least one unresolved | INDETERMINATE | INDETERMINATE |
| INVALID | Any | INVALID | Report separately |
| Unresolved | Any | INDETERMINATE | Report separately |

An invalid closed candidate set does not establish that there are no
unseen preservation routes. Unassessed nodes are reported. The selected
terminal is the first valid terminal in caller order, not a ranking of
cryptographic security. Cross-claim and multiple-genesis composition are
out of scope; every required ancestry must lead to the same pinned root.

## 2. Byte and coverage contract

The new domain is LTEP-DAG-LAB-v0. The restricted canonical JSON, exact
framing, Ed25519 fixture signatures, SHA-512 node IDs, caller-pinned
context, observer attestation, manifest row encoding and Merkle construction
follow the B-series lab with this new domain and plural signed parents
field. No B-series bytes or identifiers are reinterpreted as DAG records.
Original event bytes are never rewritten.

- Initial: exact independently expected original object IDs and bytes.
- Proof renewal/join: same hash as **every** immediate parent; exact signed
  node and exact signed observation of each immediate parent are required.
- Hash-tree renewal/join: SHA-512 target with at least one immediate
  SHA-256 parent. Mixed SHA-256/SHA-512 parent sets are permitted; exact
  original object bytes and the deduplicated transitive union of all
  earlier signed node/observation bytes are required. A shared ancestor
  is counted once. Redundant explicit ancestor parents are allowed.
  Rehashing old digests or supplying only one parent is insufficient.

A parent list and a manifest must both be sorted and duplicate-free.
A proof manifest with an extra object violates this fixed contract.
Missing expected rows are unresolved; an independently demonstrated
wrong digest is a mismatch. When ancestry is incomplete, the full
hash-tree scope cannot be established. Exact data present in the
manifest is still evaluated.

Each parent edge checks the later observation's independently supplied
upper bound against the earlier key/hash loss boundaries. The laboratory
observation and policy choices retain the B-series strict-before
semantics; an overlap of possible observation intervals does not by
itself prove an impossible order. A later upper bound before an earlier
lower bound contradicts the route. All time/trust inputs are synthetic,
external time is NOT_ASSESSED, and current eligibility is separate from
historical continuity. This is not a general preservation calculus
with dependency migration of node identifiers, context pins or observers.

## 3. Bounded traversal

The verifier visits a required ancestry closure using DFS visiting/done
state, caches the shared node checks, and accumulates unique ancestor
sets and longest-path depth. It does not enumerate root-to-terminal
paths. A selected cycle alias is rejected; the content-addressed IDs
also prevent ordinary cycles under the assumed hash. The lab limits are
64 supplied nodes and observations, 24 nodes on a longest selected path,
4 parents per node, 8 terminals, 16 original objects, 8 MiB per input
file, 64 KiB per decoded object and JSON nesting depth 12. Limits are
experimental, not normative. Malformed input and context-pin failures
are distinguished from evidence of original corruption.

## 4. Reproduce and regression oracle

Use Python 3.13 and cryptography 50.0.2; see the
[dependency update note](../dependency-update-2026-12-07.md). From this directory:

```sh
python -m pip install cryptography==50.0.2
python dag_cases.py /tmp/ltep-dag-public
python renewal_dag.py /tmp/ltep-dag-public/pack.json \
  --context /tmp/ltep-dag-public/context.json \
  --context-pin "$(cat /tmp/ltep-dag-public/context-pin.txt)" > /tmp/ltep-dag-recheck.json
cmp /tmp/ltep-dag-public/offline.json /tmp/ltep-dag-recheck.json
```

Use a new output directory. The pin file is a reproduction convenience,
not an independent acquisition method. The generator compares 50
D-series cases against an explicit [first-party oracle](dag_expected.json).
The three values in each expected row are historical claim, closed
candidate set and the ordered individual candidate results. Expected
historical distribution is 13 VALID, 1 INVALID, 36 INDETERMINATE;
expected closed-set distribution is 13 VALID, 16 INVALID, 21
INDETERMINATE. These are proposed fixture expectations until executed.

| Cases | Boundary |
| --- | --- |
| D01–D08 | Diamond join, mixed-hash renewal, join of joins, old proof join followed by upgrade, AND/OR separation |
| D09–D20 | Missing parent or observation, missing/extra/mismatched manifest rows, generation and hash transition |
| D21–D30 | Duplicate/unsorted/too many parents, foreign genesis, timing, policy and signer role |
| D31–D39 | Required original alteration/absence, mismatch despite missing sibling, optional fork isolation, pin/pack/limit/cycle |
| D40–D50 | Redundant ancestry, four-parent limit, key/hash retirement, 24-node depth, layered diamond, direct validation |

D46 is a layered diamond with 12 two-node layers. The selected terminal
has 2^11 root-to-terminal paths but a closure of 24 unique nodes and
depth 13. The generator asserts closure uniqueness and depth, not a
performance benchmark. The public sample exports a valid 8-node
join-of-joins and a separate valid 4-node alternative. A dedicated CI
job compares the full oracle, re-runs the public-only CLI, checks file
digests and exports the report. CI status and artifact links must be
reported separately rather than inferred from this document.

## 5. Remaining boundaries

Only deterministic public Ed25519 test keys and laboratory observations
are used; no TSA/SCITT/PQC or historical PKIX adapters are incorporated
in this DAG verifier yet. The earlier cryptographic and historical
integration experiments remain separate. No actual key/hash compromise,
externally established time/trust, general graph discovery, independent
implementation, adversarial parser assurance or production claim.
No normative text, algorithm registry entry, profile assignment,
formal adoption or standards submission is implied.

References: [RFC 4998](https://www.rfc-editor.org/rfc/rfc4998)
(renewal distinction); [B-series lab](../branch-graph/README.md);
[LTEP candidate design](../../../proposals/ltep/README.md);
[P13](../../../proposals/anchor-statement-candidates/README.md).
