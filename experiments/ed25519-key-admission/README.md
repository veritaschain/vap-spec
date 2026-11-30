# Configured Ed25519 keys in payment and cloud experiments

This is a local implementation restriction for the current experimental code,
added on 15 November 2026. It does not amend VAP v1.2 Draft 3, a VCP profile,
signature domains, evidence schemas or the published interoperability contract.

## Problem and admission rule

The affected entry points previously passed any correctly sized configured
public key to the cryptography backend. With an identity public key deliberately
adopted as caller trust, the backend could accept a constructed signature without
a private-key operation. Local evidence could then receive a supported or valid
signature result. This requires weak caller-selected trust; an evidence envelope
cannot replace an existing ordinary strong trusted key.

Before a configured key can authenticate evidence, the current implementations
now require immutable 32-byte input and reject:

- All eight pure small-order points.
- All 38 encodings whose y coordinate is outside the Ed25519 field.
- The two invalid sign aliases for points with x equal to zero.

All entries in configured trust maps are checked, including unused keys. These
are input/configuration errors, not positive evidence conclusions. The admission
check runs before the relevant store, journal or provider action in constructors.
Direct receipt, acknowledgment, readback and portable-package verification also
checks its explicitly supplied key.

Curve decoding, signature R/S handling and the verification equation remain with
the existing cryptography backend. The rule does not assert prime-subgroup
membership or separately reject all mixed-order points. It does not establish a
signer's identity, authority or independence, truthful provider statements,
trusted time, complete collection or production readiness.

## Current coverage

| Experiment | Current admission boundary | Failure behavior |
| --- | --- | --- |
| Payment API evidence | Every key in the caller role map | `ValueError` before assessment |
| Wallet authorization evidence | Every key in the caller role map | `ValueError` before assessment |
| Payment runtime | Adapter provider pin and direct receipt verification | `ValueError`; no journal is created by rejected construction |
| Payment authorization | Every configured role key; saved-record recheck reconstructs the same configuration | Invalid construction raises `ValueError`; unassessable saved trust produces `UNVERIFIABLE` |
| Payment collector | Client pin, direct acknowledgment and challenge readback verification | `ValueError` |
| Cloud credential evidence | Every key in the caller trust map | `ValueError` before assessment |
| Cloud credential collector | Store construction/initialization and portable snapshot verification | Existing `CollectorError` or `PackError` with `invalid_trusted_public_key` |

The four independently importable base experiments retain the same small local
helper. Runtime-dependent payment modules reuse the runtime helper; cloud
collector and portable snapshots reuse the cloud evidence helper. This preserves
the existing module/dependency boundaries without adding a runtime package.

## Regression checks

From the repository root:

```bash
python -m pip install -r experiments/cloud-credential-evidence/requirements.txt
python -W error::ResourceWarning -m unittest discover -s experiments/ed25519-key-admission/tests -v
python -O -W error::ResourceWarning -m unittest discover -s experiments/ed25519-key-admission/tests -v
```

The 18 methods exercise the public entry points, the eight small-order and 40
noncanonical encodings, unused configured keys, rejection before local I/O,
saved-record handling, strong-key positive controls and unchanged bounded
evidence results. The tests use synthetic keys and temporary local fixtures. A
loopback-only provider test verifies that rejected input causes no provider
attempt or effect, while the existing valid control still produces one synthetic
effect. No external payment service, account, wallet, RPC or cloud endpoint is
contacted.

The dedicated workflow runs this suite on Python 3.12 and 3.14 with the cloud
experiment's pinned cryptography requirement, normally and with `python -O`.
Existing per-experiment workflows continue to test their own requirements and
normal behavior, including the separate in-memory EVM suite.

## Historical source and evidence boundaries

The fixed `research-distribution/2026-11-06-payment-collector/` archive contains
its own copied source. Its historical sources, recorded results, lock files and
SHA-256 inventory are unchanged. Rechecking that distribution executes the
historical implementation; it does not establish that the new admission rule
was present in that historical code. Use the current `experiments/` paths above
to evaluate this repair.

No previously issued signature, fixture, schema, specification, release tag or
historical result is rewritten by this change. The existing incident-assessor
guard and its separately pinned historical consumers are described in
[the incident baseline guide](../INCIDENT_BASELINES.md).

## Coverage outside the payment and cloud experiments — status at 30 November 2026

Other experiments apply the same local admission rule through their own helpers
and tests. This table is an index; each experiment's README states its contract.
The rule is local to each experiment and does not amend VAP v1.2 Draft 3.

| Experiment | Status | Where |
| --- | --- | --- |
| Incident evidence assessor; incident retention adapter | Covered since 15 November 2026 | `incident_assessor.model.configured_public_key`, applied to every key in the caller trust map |
| Incident erasure, publication and upload pilots | Covered from 30 November 2026 | The assessor helper, applied at each pilot's own signature check and at its pin or configuration validation |
| Control-state evidence | Covered from 30 November 2026 | Local helper `control_evidence.admitted_public_key`, applied to the caller-supplied key in `verify` |
| Interoperability demo verifiers | Covered on `main` since 11 November 2026; the tag `vap-interop-demo-v0.2.0` is not | [RELEASE.md](../../interop/vap-evidence-pack-demo/RELEASE.md) |

### Not covered

The checks below pass a correctly sized caller-supplied key to the cryptography
backend without the admission rule. Observed on 30 November 2026 with
`cryptography` 50.0.2 on Python 3.13.18: with the identity point configured as
the key, each accepted a signature whose R is the identity point and whose S is
zero, over an arbitrary body. No private key is involved. As elsewhere in this
document, this requires weak caller-selected trust; an envelope cannot replace
an ordinary configured key. These are first-party observations on synthetic
input.

| Experiment | Check | Why it is unchanged |
| --- | --- | --- |
| Declared scope verifier | `scope_verifier.crypto.authenticate` returned `verified` | Fixed research subject at `c8ccf972196a16d11429a478f4918a08fe27bb73`; listed under `protected_source_prefixes` in [the reproduction kit's source lock](../../reproduction/os-isolation/source-lock.json) |
| Pre-record gate, which the OS-isolated gate imports | `record_gate.common.check` returned the body | Same fixed revision and source lock |
| Incident collector pilot | `collector_pilot.protocol.verify_control` returned the body, staged over its recorded source commit as [the incident baseline guide](../INCIDENT_BASELINES.md) describes | Pinned to `433f019513d991982fc6fb08bd4529808cc9f6a1` with the earlier assessor |
| Incident recheck kit; incident review report | Not run separately. They execute the pilot files of their recorded source commits, which their locks show to be byte-identical to the pilot files observed before the 30 November change | Pinned historical inputs; same guide |

Whether to harden the current copies of the first two rows, and so let `main`
differ from the fixed research revision, is an open maintainer decision. It is
not made here. The framework-level question is the Ed25519 input policy row in
[the CHANGE-002 preparation register](../../proposals/CHANGE-002-CANDIDATES.md),
which remains unadopted.

## Follow-up candidate: current source versus historical source

The 30 November follow-up adds screening to the **current** declared-scope verifier, pre-record gate (including its OS-isolated consumer) and collector pilot's own signature check and configured pins. The historical table above records the earlier revision; it must not be interpreted as a test of the repaired source. The scope verifier rejects a weak key in any trust-map entry, including an unused entry; the gate rejects a weak key through its existing `Rejected` boundary; the collector rejects at control verification, client construction, process configuration and persisted identity. The reproduction kit continues checking out the exact `c8ccf97` subject. The collector continues to stage over its pinned `433f019` dependency tree. Earlier upload/assessor modules used by that staged collector, and other locked historical consumers, retain their old behavior. No fixed source commit, lock file, saved result, signing domain, or normative artifact is replaced. New regression tests and per-experiment CI are required before treating the candidate as verified. The same limits (no full subgroup, authority, or production assurance claim) apply.
