# BE-01: blind examination of enforcement evidence

Version 1.0. Prepared by VeritasChain Standards Organization (VSO), operated by
VeritasChain Co., Ltd., with AI assistance. First-party material.

Everything here is synthetic. The records, parties, releases and keys are
invented for this examination. The keys are test keys. Nothing in this package
describes a real system, and no result says anything about one.

This is not a conformance exercise for the Verifiable AI Provenance Framework
(VAP) and changes no VAP requirement. VAP makes records auditable and
attributable after the fact. It blocks nothing. The question here is what a
reviewer can establish from records that a launcher, an authority and an
observer produced.

## What you have

- `RUBRIC.md`: the conclusions you can choose from, and how answers are scored.
  It was fixed before this package was sent.
- `sets/S1.json` to `sets/S7.json`: seven record sets. Each concerns one
  deployment attempt and asks one question.
- `keys.json`: the public keys of the four parties.
- `ANSWER-SHEET.md`: the form for your result.
- `verify.py`: optional. It checks the signatures and digest references, and
  needs Python 3 with the `cryptography` package. Using it means using a tool
  VSO supplied. Please say so on the answer sheet if you do.
- `MANIFEST.sha256`: SHA-256 digests of the files above.

You do not have the answer key. Its SHA-256 digest was published before this
package was sent, together with the SHA-256 digest of `MANIFEST.sha256`:

    https://github.com/veritaschain/vap-spec/blob/main/experiments/ltep/ca01/BE-01-commitment.md

The commit that added that file shows when. After you have recorded your
result, VSO sends the key and you can check it against the published digest.

The sets are in no meaningful order. A conclusion may be correct for more than
one set, or for none.

## The four parties (stipulated)

| Party | What it does | Key |
| --- | --- | --- |
| `authority` | Decides whether an attempt may proceed. Keeps the register of overrides. | its own |
| `launcher` | Receives attempts, evaluates the gate, requests starts. | its own |
| `observer` | Watches the workload-start boundary. Outside the launcher's control. | its own |
| `archive` | Receives copies of authority and observer records and issues receipts. Outside the launcher's control. | its own |

Treat these points as given. The package cannot show them.

- The four parties are separate, and each holds only its own key.
- Each environment has three start paths: `launcher`, `direct-api` and
  `scheduled`. No other path exists.
- The observer identifies an attempt by the identifier presented at the
  workload-start boundary.
- The archive holds no launcher records.

## Records

Each record is a JSON object with a `signature`. The signature is Ed25519 over
the canonical bytes of the record without its `signature` member: UTF-8 JSON
with keys sorted, and `,` and `:` as separators with no spaces. A
`record_sha256` is the SHA-256 of those same canonical bytes.

Times are UTC. Within a set, every party's clock is stipulated to agree to the
second.

## What to return

Fill in `ANSWER-SHEET.md` yourself and keep your own copy. Record your result
before you discuss any set with VSO. VSO will not explain a set or the rubric
before then. If something is unclear, say so on the sheet and answer as you
read it. An unclear rubric is a finding.

You may disagree with the rubric or, later, with the key. The sheet has a place
for that, and VSO will keep your wording.

VSO will not publish your result or your name without your written approval of
the exact text.
