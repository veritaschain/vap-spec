# CHANGE-002 R1–R6: synthetic counterexamples

**Unadopted, first-party, AI-assisted research.** These tests address
[the preparation register](../../proposals/CHANGE-002-CANDIDATES.md).
Only R1's paired-pack case exercises the actual existing demo in Python and
Node. The remaining cases are bounded illustrative models, not claims about
a deployed verifier. No normative clause, adoption, change identifier,
historical result, fixed fixture, or signed artifact changes.

| Question | Experiment | Boundary |
| --- | --- | --- |
| R1 | Two different roots under one scope pass both demo verifiers if all three roles sign both views. A toy linked sequence detects a missing middle batch, but an independently established latest checkpoint is needed to detect a missing tail. | Not a real TSA, CT/SCITT log or global non-equivocation guarantee. |
| R2 | A self-issued signed time assertion verifies mathematically; embedded-only or unknown trust/unknown operator is indeterminate. A configured distinct operator is not authenticated time. | No RFC 3161, PKI, real operator independence or trusted clock. |
| R3 | A narrow hash projection omits accountability and policy; an explicit illustrative projection binds them and excludes batch-close fields. | Toy restricted ASCII canonical bytes, not adopted EventHash or full JCS. |
| R4 | A signed self-declaration omits PREV_HASH while Merkle remains correct. Separately selected requirements detect the omission or broken chain. | Illustrative policy; extra mechanisms are not assessed by the required-subset check. |
| R5 | Removing an optional secondary signature preserves classical signature validity; external presence requirement or authenticated role set makes removal observable. | Uses a second Ed25519 key as a stand-in, NOT a PQC implementation/test. A forged classical signature cannot establish a new trustworthy role set. |
| R6 | Correct signatures/root bindings coexist with late, future-claimed, or long-interval timestamps. | Toy times; 3600s is a fixture choice, not a framework ceiling. Late events require context. |

Install the demo's pinned requirements and constraints with Python 3.12 and
Node 24. From the repository root:
```sh
python experiments/change-002-integrity-questions/run.py --output /tmp/vap-r1-r6-results
```
Use a new directory outside the checkout. The separately stated expected.json
is the oracle; CI compares measured outputs, retains the exact synthetic
inputs, both R1 packs and trust, actual report, oracle, environment and
SHA-256 manifest. This provides no independent reproduction or conformance
claim. Real timestamp/log adapters, PQ algorithms and normative wording
remain separate open review work.
