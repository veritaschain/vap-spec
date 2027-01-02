# LTEP-BRANCH-LAB-v0: bounded branching renewal evaluation

**Status:** non-normative, first-party experiment. Separate from the E/T/P/G/H/X/J-series in the parent directory. Not a selected VAP or ERS wire format, production verifier, or independent reproduction.

## Scope and claim

This lab tests a variable-length **single-predecessor** renewal graph with branches (not multi-parent merge nodes). A caller-pinned context selects one original claim/root, its expected original object IDs and candidate terminal IDs. All selected paths are evaluated separately; a missing or invalid alternative cannot veto a complete valid alternative. A demonstrated mismatch in the required root evidence is distinct from failure of one optional path.

The historical claim is scoped to the explicitly pinned original and the supplied lab trust/policy assumptions. It does not establish truth of an original event, global graph completeness or absence of other routes.

| Condition | Historical claim | Closed candidate set |
|---|---|---|
| Valid root, at least one fully valid route | VALID | VALID |
| Valid root, all selected routes invalid | INDETERMINATE | INVALID |
| Valid root, unresolved route and no valid route | INDETERMINATE | INDETERMINATE |
| Demonstrated mismatch in required root evidence | INVALID | Evaluated separately |
| Context unavailable or unusable | INDETERMINATE | INDETERMINATE |

A valid closed candidate set is existential, not unanimity. Per-route checks use INVALID > INDETERMINATE > VALID. The selected route is the first valid terminal in caller order, not a ranked claim about security. Unassessed nodes are reported. A malformed pack or a mismatched context pin is reported as such, not promoted to proof of original corruption.

## Experimental byte and trust contract

- All records use restricted, sorted, compact JSON; strings and null only at leaves, no duplicate object keys. Noncanonical records are rejected. The framing is ASCII contract + zero + label + zero + 32-bit big-endian part count, followed by each part's 32-bit big-endian length and exact bytes. The statement and observation signatures have separate labels.
- Each node ID is SHA-512 over the framed exact signed record. Each signed statement binds its claim, kind, generation, predecessor ID, serial, hash, signer key ID, policy version and policy digest, sorted manifest and Merkle root. Object digests cover framed object ID and exact bytes; the Merkle tree separates leaves from internal nodes and splits at the largest smaller power of two.
- Initial manifests cover the expected original objects. Proof renewal preserves the same hash and requires the exact predecessor signed record and its exact signed observation. A hash-tree transition from SHA-256 to SHA-512 requires all exact original bytes and the prior signed statements and observations along that route. A digest-only substitute or omitted object is not sufficient. Previous records are not rewritten.
- The caller supplies a canonical context and its externally obtained SHA-512 pin; the context defines the root, terminals, policies, authorized producer/holder keys, distinct observer key, observation cutover and modeled key/hash loss boundaries. The pin is not discovered from the pack. A separate Ed25519 observer attestation binds the signed-record ID and interval. Policy selection is by the stipulated observation interval, **not inferred original signing time**. A finite upper bound strictly before each relevant loss boundary is required; unknown cutoff or ambiguous bounds are unresolved. The terminal key/hash and observer, including the SHA-512 context/ID dependency, must be currently accepted by the supplied snapshot. Current new-hash-tree eligibility is a separate diagnostic.
- Content-addressed predecessor links, adjacent generation, exact predecessor evidence and scope are checked. A contradictory interval ordering, wrong role, wrong policy digest, wrong genesis or prohibited hash transition is a mismatch. Missing evidence and resource exhaustion are unresolved. Cycle aliases and excess depth cannot cause unbounded traversal.

The local safety bounds are 64 nodes, 24 nodes per selected path (including genesis), 8 candidate terminals, 16 originals, 8 MiB per input file, 32 KiB per decoded object, and JSON nesting depth 12. These are experimental limits, not normative values.

## Reproduce

Use Python 3.13 and cryptography 50.0.2. The 5 December local run recorded in
`local-run-2026-12-05.json` used cryptography 46.0.4; see the
[dependency update note](../dependency-update-2026-12-07.md). Run from this directory:

```sh
python -m pip install cryptography==50.0.2
python graph_cases.py /tmp/ltep-branch-public
python renewal_graph.py /tmp/ltep-branch-public/pack.json \
  --context /tmp/ltep-branch-public/context.json \
  --context-pin "$(cat /tmp/ltep-branch-public/context-pin.txt)" > /tmp/recheck.json
cmp /tmp/ltep-branch-public/offline.json /tmp/recheck.json
```

The second command is the verifier-only invocation: it loads public evidence and public keys, and does not call the fixture generator. The local pin file is only a reproduction convenience; independent acquisition of the pin is required in real use.

The separate hand-authored first-party regression oracle contains 50 B-series cases. The local run matched 50/50, including a ten-generation route, an alternate three-generation route, a 24-node boundary route, invalid or missing alternatives, late hash renewal, unknown key/hash loss, missing context, wrong policy, missing original bytes, corrupted signatures, cycle alias and resource bounds. Historical outcomes: 7 VALID, 3 INVALID, 40 INDETERMINATE. Closed candidate-set outcomes: 7 VALID, 17 INVALID, 26 INDETERMINATE. The two exported selected routes both passed; the fresh verifier-only JSON matched the generator's assessment byte for byte. See [local execution record](local-run-2026-12-05.json).

## Limits

The fixture signing keys are deterministic and **public test keys**, not secure real-world keys. Signed observations and caller-pinned policies are synthetic; external time is NOT_ASSESSED. No actual retirement, signature forgery after compromise, independent observer, trusted time, historical PKIX/CRL validation, TSA or SCITT transport, PQ signing or migration of a real compromised hash is tested here. The SHA-256-to-SHA-512 transition and loss ticks are simulated choices, not proposed normative algorithm dates. The lab assumes an independently trustworthy context and observer, with the SHA-512 identifiers and context pin accepted throughout; it does not model migrations of those identifiers or observer compromise recovery. It has one pinned root and one predecessor per node. It does not support arbitrary DAG joins, cross-claim composition, graph discovery, production-grade key validation or comprehensive adversarial parser assurance. Earlier actual TSA/PQ/COSE and integrated historical evidence experiments remain separate and unchanged. No new requirement, registry identifier, conformance claim, standards adoption or review opening follows from these results.
