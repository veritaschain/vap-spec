# VAP next revision — Working Draft 2 (version unassigned, unadopted)

**Status:** Working draft for the next revision of the framework specification. Not adopted.
**Formal proposal number:** Unassigned. **Version and target release:** Unassigned and undecided.
**Date:** 2026-12-21 JST.
**Baseline:** VAP v1.2.0 Draft 3, [`spec/v1.2/VAP_Framework_Specification.md`](../../spec/v1.2/VAP_Framework_Specification.md),
SHA-256 `a35d5e082fd4b2f9921a78b1a71df263018320375e09fa18cf81533a18a19998`, at commit
[`d1a263b`](https://github.com/veritaschain/vap-spec/tree/d1a263b6600f135de03c147e82e1e5247cfd8747).
**Register row:** none. **License:** CC BY 4.0 International.

Repository integration of this working draft is not normative adoption. Its unadopted status,
unassigned identifier and undecided target release remain unchanged after merge. VAP v1.2.0
(Draft Specification, Draft 3) remains the current specification and its requirements remain controlling.

**Origin and limits.** Prepared with AI assistance (Claude, Anthropic) on 21 December 2026 on the
maintainer's instruction. First-party; no independent review has been recorded. The published
baseline reports zero external implementations and zero Evidence Packs accepted in any proceeding
for VAP or any VAP profile. The earlier commercial contract figure was withdrawn on 24 October 2026
pending verification; the withdrawal does not establish a count of zero
([dated correction](../../disclosures/2026-10-24-commercial-contracts.md)).

## Why this draft carries no version number

This document was first merged on 21 December 2026 (JST) as "VAP v1.3 — Working Draft 1"
(directory `proposals/v1.3-working-draft/`, file `VAP_Framework_Specification_v1_3_WD1.md`,
SHA-256 `d1e39f727c1c67e65d84362a56847cdcfa7c1b72a301dd0c770e90d7b5694248`, at commit
[`6a65478`](https://github.com/veritaschain/vap-spec/tree/6a65478c66ab65eca507e070d15a798737cf29d6/proposals/v1.3-working-draft)).
The number 1.3 was a working label only. It is removed because:

- v1.2.0 is itself an unreleased draft (Draft 3), so a document named "v1.3" leaves a reader unable
  to tell which text is current;
- no decision assigns a version number to the next revision, and every source proposal records its
  target release as undecided;
- whether the candidates that change signed or hashed bytes (WD-02, WD-04) belong in a MINOR or a
  MAJOR revision is itself undecided, so the number would pre-judge that question.

Working Draft 2 differs from the earlier document in ten lines: the title, the status and version
lines, the change-control line, one row of the open-subjects table, three notes, the revision-history
row and the closing line. No baseline text and no candidate text is changed, and `chunks.json` is
byte-identical. `check_vap.py` verifies this against the earlier document read from the repository
history. The earlier document stays available at the commit linked above. The baseline text itself
names "VAP v1.3" once, in §9.3, as the version for which a common container format is a candidate;
that sentence is baseline text and is reproduced unchanged.

## What this is

[`VAP_Framework_Specification_next-revision_WD2.md`](VAP_Framework_Specification_next-revision_WD2.md) shows the
existing candidate texts in place, at the clauses of v1.2.0 Draft 3 they target, so that they can be
read as one document.

- The baseline text is reproduced unchanged. The only baseline lines replaced are the bibliographic
  header block and the closing line.
- Each candidate sits between a line beginning **▼ Candidate text** and a line beginning
  **▲ End of candidate text**, and is copied word for word from the pinned proposal file it names.
- Short notes marked **[WD-nn]** were written for the draft. They add no requirement.

This directory is a compilation of existing rows of the
[CHANGE-002 preparation register](../CHANGE-002-CANDIDATES.md). It is not a new proposal and not a
change proposal under §10.3 of the specification. It adds no register row, assigns nothing to
CHANGE-002, and does not use the reserved identifier `VSO-VAP-CHANGE-002`. No candidate text is
changed, and the source proposal files stay the place where each candidate is revised.

## What the draft contains

The selection follows the order of work suggested in register §6 (28 November 2026). The labels
WD-01 to WD-12 are local to the draft.

| Order in register §6 | Draft labels | Subjects | Source rows |
|---|---|---|---|
| 1 | WD-01 to WD-04 | Three-valued verification results; the meaning of "bound" and one coordinated AnchorRecord statement (signed statement, signature set, external commitment, linkage between batches, leaf coverage); Ed25519 key and signature input policy; numeric representation | P1 rev 0.2, P12 rev 0.1, P13 rev 0.2 |
| 2 | WD-05 to WD-09 | Definition of "attributable"; secret values in records; where record-signing keys are held; what a verification result does not answer; origin of a record | P11 rev 0.1 |
| 3 | WD-10 | Declared scope: the term, and a digest of the governing policy text | P2 rev 0.1 (one term), P13 rev 0.2 |
| with WD-02 | WD-11 | Renewal statements (LTEP, working name): outline only, in a new Appendix E | P13 rev 0.2 §8 |
| — | WD-12 | Status and reference notes | Repository records |

Subjects with no candidate text are listed in the draft and left open: the resolution invariant (F8),
deployments without a domain profile (F10), dated declarations of key compromise (F12, second part),
replacement of a decision (F14), advance commitment of an expected set (P2, remainder), P-256 and the
algorithm registry (R8), a common Evidence Pack container, and the value of `vap_version` for the next revision.

## Limits

- **No operative change path exists for VAP.** §10.3 requires a change proposal, a 30-day public
  review, Technical Committee deliberation and a two-thirds vote. No membership, appointment record or
  decision record of a VAP Technical Committee has been published ([v1.2 known issues](../../spec/v1.2/README.md)), and [`governance/PROPOSED-CHANGE-PROCESS.md`](../../governance/PROPOSED-CHANGE-PROCESS.md)
  is a discussion draft. Until a procedure is in effect, none of the candidates can be adopted.
- **The baseline is itself unreleased.** v1.2.0 is at Draft 3.
- **WD-02 and WD-04 change the bytes that are signed or hashed** in every profile. In VCP the
  corresponding change is Class X (VCP-CP-2026-009, in public review until no earlier than
  2027-02-11 06:41 UTC). Whether such changes belong in a MINOR version of VAP is undecided. P13 §13
  item 5 records one option, as a recommendation only: review the framework text and the VCP byte
  contract in the same cycle, fix bytes in the profile first, and make agreement of independently
  written implementations on shared vectors a condition of accepting those bytes (see also the
  [register note of 13 December 2026](../CHANGE-002-CANDIDATES.md#vcp-review-status-2026-12-13)).
- **English only.** No Japanese text, no schema, no test vectors, no change-control document for
  a revision after v1.2 and no compatibility matrix are produced.
- **The checks are first-party.** [`check_vap.py`](check_vap.py) was written by the same process that
  assembled the draft. It checks that the copies are verbatim and that the baseline is intact. It does
  not review the candidate requirements themselves.
- **Not re-verified when the draft was assembled:** the ETSI and RFC texts cited inside the candidate
  texts. P1 cites ETSI EN 319 102-1 as a 2021 draft (V1.2.3) and P13 cites V1.4.1; the two would need
  to be aligned before adoption. Whether FIPS 206 has been published as a final standard was not checked.
  **Checked 25 December 2026 (JST):** NIST has not published FIPS 206; see §2.3 of the
  [review record](../../maintenance/2026-12-25/regulatory-reference-review.md). The draft text is
  unchanged.
- **Out of date since the draft was assembled:** §11.1, reproduced from the baseline, lists SCRAPI as
  an Internet-Draft. It was published as [RFC 10103](https://www.rfc-editor.org/info/rfc10103) in
  December 2026; see the [v1.2 known issues](../../spec/v1.2/README.md#known-issues-in-v12-informative).
  Recorded 25 December 2026 (JST). The draft text is unchanged.
- **Wording to correct:** §11.4 and Appendix D (F-1), reproduced from the baseline, say that the
  ITU-T SG17 liaison statement was "returned by the TSB". The emails record that SG17 planned no
  follow-up and that the document was not registered; see the
  [correspondence record](../../disclosures/2026-12-28-itu-t-correspondence.md).
  Recorded 28 December 2026 (JST). The draft text is unchanged.

## Files

| File | SHA-256 | Purpose |
|---|---|---|
| `VAP_Framework_Specification_next-revision_WD2.md` | `07ce0bb9e34de0591d7455d75f092356b64da03f8039a4d0055dfe3bea7d68d6` | The working draft (185,220 bytes, 2,369 lines; +732 / −12 lines against the baseline) |
| `build_vap.py` | `b9355889d36c01bc3ee213644be4d0f71546a964cf40c558f3ee0c534926e2ef` | Assembles the draft from the baseline and the pinned proposal files; stops if a digest or an anchor does not match |
| `chunks.json` | `285a999ad684e35cc11a722a0af6710a8f2d1b4a33c59097872bc6b065d9112f` | The 19 copied passages, written by `build_vap.py` for the checker |
| `check_vap.py` | `e397cfbc43b7649cf3cc7ffa574ad9356a32deeecdead6913ca52caf90683d1f` | Checks the draft against the baseline, the sources and the earlier labelled document |
| `check-report-vap.txt` | `f37d8ef6c264f1714c22698ea46a6bdf04407e14f3aea73d9d2fc87d9420a0ef` | Output of `check_vap.py`: 57 checks passed, 0 failed |

Source files and digests, as read at commit `d1a263b`:

| Row | File | SHA-256 |
|---|---|---|
| P1 | `proposals/three-valued-verification/README.md` | `261f1675ef6eead346f33d5e64c7fc03eb4a480fb0a8927296c61ae6dba65c32` |
| P2 | `proposals/declared-scope-precommit/README.md` | `442b042ddcf3a1cb6693986484eabdeacf1d7dd8cd7432fcf5a164330d09ac49` |
| P11 | `proposals/core-text-candidates/README.md` | `a28db3f31db5e92b9faa09d380bef439473a7a2fbc78acfe3050016075a4a488` |
| P12 | `proposals/integrity-text-candidates/README.md` | `7988702aa42572d2118b6dab0c1ea51c759fd31c39faca9a90562bbbe88c6ea6` |
| P13 | `proposals/anchor-statement-candidates/README.md` | `dfcd87f141473edaf889231e3fc9c8163ccf8d9a5dea6989d61fa38936b23ce2` |

If a source proposal is revised, this draft does not follow it. A later working draft would be built
from the revised file and carry a new digest.

## Reproducing the draft and the checks

Python 3 with the standard library only (run here with Python 3.13).

```sh
git clone https://github.com/veritaschain/vap-spec
git -C vap-spec checkout d1a263b6600f135de03c147e82e1e5247cfd8747 -- \
  spec/v1.2/VAP_Framework_Specification.md \
  proposals/three-valued-verification/README.md \
  proposals/declared-scope-precommit/README.md \
  proposals/core-text-candidates/README.md \
  proposals/integrity-text-candidates/README.md \
  proposals/anchor-statement-candidates/README.md

D=vap-spec/proposals/next-revision-working-draft
python3 $D/build_vap.py vap-spec out
cmp out/VAP_Framework_Specification_next-revision_WD2.md $D/VAP_Framework_Specification_next-revision_WD2.md
cmp out/chunks.json $D/chunks.json
python3 $D/check_vap.py vap-spec $D | diff - $D/check-report-vap.txt
```

The `checkout` line restores the baseline and the five source files as they were at `d1a263b`, in case
any has changed since.
`check_vap.py` also reads the earlier labelled document from commit `6a65478`, so the clone needs
full history (a shallow clone fails that one check).

## Decisions this draft leaves to the maintainer

1. Whether an interim change procedure is put in place for VAP, and which identifier a change document for a revision after v1.2
   change document would carry.
2. Whether v1.2.0 is finalized before work on a later version continues.
3. Whether WD-02 and WD-04 belong in a MINOR or in the next MAJOR version, and in what order relative
   to VCP-CP-2026-009.
