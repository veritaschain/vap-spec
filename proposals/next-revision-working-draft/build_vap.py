#!/usr/bin/env python3
"""Build the VAP next-revision Working Draft 2 (version unassigned) from VAP v1.2.0 Draft 3.

The baseline text is kept. Candidate text is copied verbatim from the pinned
proposal files and inserted at the clause it targets, inside marked blocks.
Usage: build_vap.py <vap-spec repo> <out dir>
"""
import hashlib
import json
import sys
from pathlib import Path

REPO = Path(sys.argv[1])
OUT = Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)

SRC = REPO / "spec/v1.2/VAP_Framework_Specification.md"
BASE_SHA = "a35d5e082fd4b2f9921a78b1a71df263018320375e09fa18cf81533a18a19998"
assert hashlib.sha256(SRC.read_bytes()).hexdigest() == BASE_SHA
t = SRC.read_text(encoding="utf-8")

PINS = {
    "P1": ("proposals/three-valued-verification/README.md", "261f1675ef6eead346f33d5e64c7fc03eb4a480fb0a8927296c61ae6dba65c32"),
    "P2": ("proposals/declared-scope-precommit/README.md", "442b042ddcf3a1cb6693986484eabdeacf1d7dd8cd7432fcf5a164330d09ac49"),
    "P11": ("proposals/core-text-candidates/README.md", "a28db3f31db5e92b9faa09d380bef439473a7a2fbc78acfe3050016075a4a488"),
    "P12": ("proposals/integrity-text-candidates/README.md", "7988702aa42572d2118b6dab0c1ea51c759fd31c39faca9a90562bbbe88c6ea6"),
    "P13": ("proposals/anchor-statement-candidates/README.md", "dfcd87f141473edaf889231e3fc9c8163ccf8d9a5dea6989d61fa38936b23ce2"),
}
SRCS = {}
for k, (p, h) in PINS.items():
    b = (REPO / p).read_bytes()
    assert hashlib.sha256(b).hexdigest() == h, k
    SRCS[k] = b.decode("utf-8").split("\n")

applied = []
chunks = {}          # name -> verbatim text, written out for the checker


def ins_after(tag, anchor, new, n=1):
    """Insert `new` directly after the exact text `anchor` (which is kept)."""
    global t
    c = t.count(anchor)
    assert c == n, f"{tag}: expected {n} match(es), found {c}: {anchor[:70]!r}"
    t = t.replace(anchor, anchor + new)
    applied.append(tag)


def ins_before(tag, anchor, new):
    global t
    assert t.count(anchor) == 1, f"{tag}: {t.count(anchor)} matches: {anchor[:70]!r}"
    t = t.replace(anchor, new + anchor)
    applied.append(tag)


def rep(tag, old, new):
    global t
    assert t.count(old) == 1, f"{tag}: {t.count(old)} matches: {old[:70]!r}"
    t = t.replace(old, new)
    applied.append(tag)


def strip_blank(ls):
    ls = list(ls)
    while ls and ls[0].strip() == "":
        ls.pop(0)
    while ls and ls[-1].strip() == "":
        ls.pop()
    return ls


def section(key, start, end):
    """Lines of a source file from the heading `start` (exclusive) to the heading `end` (exclusive)."""
    ls = SRCS[key]
    a, b = ls.index(start), ls.index(end)
    assert a < b
    return ls[a + 1:b]


def from_to(ls, start_prefix, end_prefixes=(), include_start=True):
    """Slice from the first line starting with start_prefix to the first later line starting with an end prefix."""
    a = next(i for i, l in enumerate(ls) if l.startswith(start_prefix))
    b = len(ls)
    for i in range(a + 1, len(ls)):
        if any(ls[i].startswith(e) for e in end_prefixes):
            b = i
            break
    return strip_blank(ls[a if include_start else a + 1:b])


def chunk(name, ls):
    txt = "\n".join(strip_blank(ls))
    chunks[name] = txt
    return txt


def block(wid, label, body):
    return (f"\n\n**▼ Candidate text {wid} — {label} (not adopted)**\n\n" + body +
            f"\n\n**▲ End of candidate text {wid}**\n")


# ------------------------------------------------------------ candidate text
# P1 §§2-3, headings demoted
p1 = SRCS["P1"]
a = p1.index("## 2 Proposed result values")
b = p1.index("## 4 What this does not change")
p1_body = []
for l in strip_blank(p1[a:b]):
    if l.startswith("## "):
        p1_body.append("##### P1 §" + l[3:])
    elif l.startswith("### ") or l.startswith("#### "):
        p1_body.append("###### " + l.split(" ", 1)[1])
    else:
        p1_body.append(l)
C_P1 = "\n".join(p1_body)
chunks["P1"] = "\n".join(l for l in strip_blank(p1[a:b]) if not l.startswith("#"))

# P12
p12_2 = section("P12", "## 2 `bind` and the AnchorRecord signature", "## 3 Ed25519 key and signature input policy")
i = next(k for k, l in enumerate(p12_2) if l.startswith("> **Checking the binding.**"))
j = i
while j < len(p12_2) and p12_2[j].startswith(">"):
    j += 1
C_P12_CHECK = chunk("P12-2-check", p12_2[i:j])
p12_3 = section("P12", "## 3 Ed25519 key and signature input policy", "## 4 Numeric representation and invalid input")
C_P12_3 = chunk("P12-3", from_to(p12_3, "**Candidate text.**", ("**Existing material.**",)))
p12_4 = section("P12", "## 4 Numeric representation and invalid input", "## 5 What this draft does not change")
C_P12_4 = chunk("P12-4", from_to(p12_4, "**Candidate text.**", ("**Order of work",)))

# P11
P11H = ["### 2.1 F11 — \"attributable\"", "### 2.2 F13 — secret values in records",
        "### 2.3 F12, first part — where record-signing keys are held",
        "### 2.4 F9 — what a verification result does not answer", "### 2.5 F7 — origin of a record",
        "## 3 Basis in the incident registry"]
C_P11 = {}
for n in range(5):
    sec = section("P11", P11H[n], P11H[n + 1])
    C_P11[n + 1] = chunk(f"P11-2.{n + 1}", from_to(sec, "**Candidate"))

# P2 term
p2 = SRCS["P2"]
i = next(k for k, l in enumerate(p2) if l.startswith("**Scope declaration:**"))
j = i
while p2[j].strip() != "":
    j += 1
C_P2_TERM = chunk("P2-term", p2[i:j])

# P13
P13H = ["## 3 The signed statement", "## 4 The signature set", "## 5 The external commitment",
        "## 6 Linkage between batches", "## 7 What the Merkle leaf covers",
        "## 8 Renewal statements (LTEP outline)", "## 9 Reporting", "## 10 Open points",
        "## 11 Proposed review evidence (not executed)"]
s3 = section("P13", P13H[0], P13H[1])
s4 = section("P13", P13H[1], P13H[2])
s5 = section("P13", P13H[2], P13H[3])
s6 = section("P13", P13H[3], P13H[4])
s7 = section("P13", P13H[4], P13H[5])
s8 = section("P13", P13H[5], P13H[6])
s9 = section("P13", P13H[6], P13H[7])
s10 = section("P13", P13H[7], P13H[8])
C13 = {
    3: chunk("P13-3", from_to(s3, "**Candidate text.**")),
    4: chunk("P13-4", from_to(s4, "**Candidate text.**", ("**SCITT candidate",))),
    5: chunk("P13-5", from_to(s5, "**Candidate text.**")),
    6: chunk("P13-6", from_to(s6, "**Candidate text.**")),
    7: chunk("P13-7", from_to(s7, "**Candidate text.**", ("**Source note",))),
    9: chunk("P13-9", from_to(s9, "**Candidate text.**", ("**Source note",))),
    8: chunk("P13-8", from_to(s8, "RFC 4998", ("**Source note",))),
    10: chunk("P13-10", s10),
}
assert "This would replace the authoritative-classical-signature rule of §6.2.2 only if adopted." in s4

HEAD = "d1a263b6600f135de03c147e82e1e5247cfd8747"

# ------------------------------------------------------------ header
old_head = t[:t.index("> **Implementation status (mandatory disclosure).**")]
assert old_head.startswith("# Verifiable AI Provenance Framework (VAP)") and "**Change Control:**" in old_head
rep("header", old_head, """# Verifiable AI Provenance Framework (VAP)

## Framework Specification — Working Draft 2 for the next revision (version unassigned)

**Document ID:** VSO-VAP-SPEC-001
**Status:** Working Draft 2 (WD2) for the next revision of this specification. **Unadopted.** No version number is assigned to that revision. No change proposal for a revision after v1.2 has been submitted, no public review has opened, and no decision has been taken under §10.3. Every change shown in this draft is a candidate. VAP v1.2.0 (Draft Specification, Draft 3) remains the current specification and its requirements remain controlling.
**Version:** Unassigned. Every source proposal records its target release as undecided. This document was first published on 21 December 2026 as "v1.3 Working Draft 1" (working label 1.3.0-WD1, SHA-256 `d1e39f727c1c67e65d84362a56847cdcfa7c1b72a301dd0c770e90d7b5694248`, vap-spec commit `6a65478c66ab65eca507e070d15a798737cf29d6`). The version number in that label was a working label only and is removed here. WD2 differs from that document only in its title, its labels and the notes that mention a version. No baseline text and no candidate text is changed.
**Date:** 2026-12-21
**Baseline:** VAP v1.2.0 Draft 3, `spec/v1.2/VAP_Framework_Specification.md`, SHA-256 `""" + BASE_SHA + """`, at vap-spec commit `""" + HEAD + """`. The baseline text is reproduced unchanged. Everything this draft adds is inside a marked block. Folds and errata to v1.2.0 Draft 3 continue under existing practice (Appendix D, ERRATA) and are not replaced by this draft.
**Maintainer:** VeritasChain Standards Organization (VSO)
**License:** CC BY 4.0 International
**Website:** <https://veritaschain.org>
**Change Control:** VSO-VAP-CHANGE-001 governs v1.1 → v1.2 (§1.7). No change-control document exists for a revision after v1.2. The identifier VSO-VAP-CHANGE-002 appears in CHANGE-001 Annex C for deferred work and is not assigned to this draft.
**Preparation:** drafted with AI assistance (Claude, Anthropic) on the maintainer's instruction. First-party; no independent review has been recorded.

""")

STATUS = """## Status of This Working Draft

### How to read it

- Text outside the marked blocks is VAP v1.2.0 Draft 3, unchanged. It stays controlling until a decision is recorded under §10.3.
- A candidate is shown at the clause it targets, between a line that begins **▼ Candidate text** and a line that begins **▲ End of candidate text**. The text between those lines is copied word for word from the pinned proposal file named in the block. Uppercase requirement words inside a block express proposed requirements only.
- A short note that begins **[WD-nn]** is written for this draft. It adds no requirement.
- A reference inside a copied block to \"section 3\", \"2.5\" and the like is to a section of its source file, not of this document.
- The labels WD-01 to WD-12 are local to this draft. P1 to P14, F7 to F14, R1 to R8, D1 and D2 are the navigation labels of the CHANGE-002 preparation register. None of them is a formal proposal number.

### Candidate register (status on 2026-12-21: all unadopted, all unnumbered)

| ID | Subject | Source | Kind of text | Clauses | Order suggested in register §6 |
|---|---|---|---|---|---|
| WD-01 | Three-valued verification results | P1 rev 0.2, §§2–3 | Proposed requirements and a revised Mechanism B | §4.1.3 | 1 |
| WD-02 | Meaning of "bound"; one coordinated AnchorRecord statement: signed statement, signature set, external commitment, linkage between batches, leaf coverage, checking and reporting | P13 rev 0.2, §§3–7 and §9; P12 rev 0.1, §2 (checking the binding) | Candidate requirements | INT-008, §4.1.3, §6.2.2, §7.5 | 1 |
| WD-03 | Ed25519 key and signature input policy | P12 rev 0.1, §3 | Proposed requirement | §6.1.2 | 1 |
| WD-04 | Numeric representation and input a verifier does not repair | P12 rev 0.1, §4 | Proposed requirement | §7.2, §7.3 | 1 |
| WD-05 | Definition of "attributable" | P11 rev 0.1, §2.1 (F11) | Definition | §1.5, Appendix A | 2 |
| WD-06 | Secret values in records | P11 rev 0.1, §2.2 (F13) | Proposed requirement | §7.6 (new) | 2 |
| WD-07 | Where record-signing keys are held | P11 rev 0.1, §2.3 (F12, first part) | Proposed recommendation and declaration | §6.1.2, §8.2 | 2 |
| WD-08 | What a verification result does not answer | P11 rev 0.1, §2.4 (F9) | Informative note | §9.3 | 2 |
| WD-09 | Origin of a record | P11 rev 0.1, §2.5 (F7) | Reservation of an OPTIONAL indication | §4.2.2 | 2 |
| WD-10 | Declared scope: the term, and a digest of the governing policy text in the signed statement | P2 rev 0.1, §3 (one term); P13 rev 0.2, §3 item 9 | Definition; candidate requirement | §1.5, INT-008 | 3 |
| WD-11 | Renewal statements (LTEP, working name) | P13 rev 0.2, §8 | Outline only; not ready to be a requirement | Appendix E | with WD-02 |
| WD-12 | Status and reference notes | Repository records | Editorial. Each could equally be folded into v1.2.0 Draft 3 | §4.6.2, §5.1.4, §10.4, §11.4 | — |

**Sources, as read at vap-spec commit `""" + HEAD + """`.**

| Label | File | SHA-256 |
|---|---|---|
""" + "".join(f"| {k} | `{p}` | `{h}` |\n" for k, (p, h) in PINS.items()) + """| Register | `proposals/CHANGE-002-CANDIDATES.md` | `af1f778d727bea45a2661c0d80b5f863ac39c52abedb15e31dfa55e119e9a2b0` |
| Change-path preparation | `governance/PROPOSED-CHANGE-PROCESS.md` | `6bbda897132fdaee0c45584dbdf4428cab1ad1da6f1fe99c9748266b86f4f0c8` |

Relative links inside a copied block are those of its source file.

### Subjects with no text in this draft

| Label | Subject | Why there is no text |
|---|---|---|
| F8 | Resolution invariant: a request, alert or proposal is closed by a terminal record; request, receipt and observed effect are separate records | Needs design work. It overlaps a third-party Internet-Draft; the IPR disclosures were read on 28 November 2026, the covenant they mention was not |
| F10 | Deployments without a domain profile (§4.6.3 rule 1) | No candidate text exists. The register ties it to publishing the DAP Working Draft and reconciling it with v1.2 Draft 3; the Working Draft text has since been published (§4.6.2 note) |
| F12, second part | Dated declarations of key compromise | Needs a design for the declarer, distribution and freshness |
| F14 | Replacement of a decision | Needs design work |
| P2, remainder | Advance commitment of an expected set | P2 §9 lists six open decisions |
| — | P-256 / ES256; the algorithm registry (R8) | The register requires a separately reviewed algorithm-registry proposal. No algorithm is added here |
| R2, R3 (first half), R4, R6 | Who operates an anchor target; the bytes EventHash covers; verification depth declared by the event itself; event time against anchor time | Questions only |
| D1, D2 | Subjects deferred in CHANGE-001 Annex C: generalizing later VCP constructs; INT-005 from SHOULD to MUST | Deferred; preparation not done |
| — | Common Evidence Pack container (§9.3 names it as a candidate for v1.3) | No text exists |
| P14 | Compromise of the hosting or execution environment (gaps G1–G4) | Informative record; no candidate text |
| — | The value of `vap_version` in an event of the next revision, and what a v1.2 verifier does with it (§7.1, §10.4) | Not assigned |
| P3–P10 | Domain evidence proposals (incident bindings, cloud credentials, payment APIs, wallets, school AI, consumer agents, LAP, AI-assisted changes) | Kept as review material for the core subjects. No domain-specific normative text is proposed |

### Not proposed for any release

Detection, blocking or runtime intervention; obligations on systems operated by an attacker; new domain-specific normative text for wallets, payment APIs or cloud credentials; a wider scope for VCP (register §6).

### What has to exist before any candidate can be adopted

1. The decision inputs listed in the change-path preparation, §1: the Technical Committee and its authority, the voting rule, a reconciled formal register, an opened public review of at least 30 days against a pinned revision, a disposition log, and a recorded decision and release. None exists. The preparation document is itself a discussion draft that is not adopted and not effective.
2. A decision on WD-01 first. WD-02, WD-03 and WD-04 use its third value and have no accurate expression without it.
3. Vectors written by more than one party, after the text is fixed. None is supplied.
4. For WD-08 and WD-09, a reading of the non-assertion covenant and of sections 6 onward of `draft-mih-scitt-agent-action-capsule`, which were not read.

### Effect on profiles (not assessed)

WD-02 and WD-04 change the bytes that a profile signs or hashes. No existing signed record is rewritten, and each profile needs its own inventory and migration statement. In the VCP change procedure a change of that kind is Class X and requires a MAJOR release; VCP-CP-2026-009, which proposes it, is under public review and is not adopted. The recommendation recorded in P13 §13 is to fix bytes in a profile first, to make agreement of independently written implementations on shared vectors a condition of accepting them, and to turn the framework text into requirements after that. Whether a framework revision with this effect is numbered 1.3 has not been decided.

---

"""
ins_before("status", "## Executive Summary\n", STATUS)

ins_after("toc-note", "11. Relation to International Standards\n12. References\n",
          "\n> **[WD]** Added by this working draft: \"Status of This Working Draft\" (before the Executive Summary), §7.5.1, §7.6, Appendix E and Appendix F. All are candidate material.\n")

# ------------------------------------------------------------ §1.5 / §1.7
ins_before("s1.5", "### 1.6 Legal Scope and Non-Guarantee Statement (Normative)\n",
           "> **[WD-05, WD-02, WD-10] Candidate terms.** v1.2 uses \"attributable\" (§1.6), \"bind\" (INT-008) and \"declared scope\" (INT-008) without defining them. Appendix D, H-5 leaves the definition and advance commitment of declared scope to a future proposal. The three candidate definitions below would be added to this table and to Appendix A."
           + block("WD-05", "P11 rev 0.1 §2.1 (F11)", C_P11[1])
           + block("WD-02 (term)", "P13 rev 0.2 §3, last paragraph", "\n".join(l for l in C13[3].split("\n") if l.startswith("> **Bound.**") or (l.startswith("> the record carries"))))
           + block("WD-10 (term)", "P2 rev 0.1 §3, first term", C_P2_TERM)
           + "\n> **[WD-10]** Only this one term is taken from P2. Its other terms (expected set, observed set, delivery set, closure evidence, advance commitment) and its section 4 requirements are not part of this draft (register §6: later). The candidate that would bind a digest of the governing policy text is item 9 of the signed statement in §7.5.1.\n\n")
chunks["P13-bound"] = "\n".join(l for l in C13[3].split("\n") if l.startswith("> **Bound.**") or l.startswith("> the record carries"))
assert chunks["P13-bound"].count("\n") == 1

ins_after("s1.7", "Where this specification and CHANGE-001 differ in detail, this specification prevails.\n",
          "\n> **[WD] Change control for the next revision.** No change proposal for a revision after v1.2 exists. §10.3 requires a submitted change proposal, 30 days of public review, Technical Committee deliberation, approval by a two-thirds majority, and release of the proposal as a normative annex. The v1.2 known issues record that no membership, appointment or decision record of a VAP Technical Committee has been published. Until those inputs exist, this draft and every candidate in it remain discussion material.\n")

# ------------------------------------------------------------ §4.1
ins_after("s4.1.2", "and MUST require disclosure of this limitation when evidence is presented to authorities.\n",
          "\n> **[WD-02, WD-10] INT-008 as written.** INT-008 says each AnchorRecord MUST \"bind\" the count, the first and last event identifiers and the policy identifier, and refers to the batch's \"declared scope\". v1.2 defines neither term, and §7.5 does not say which bytes the AnchorRecord signature covers. An implementation that signs the Merkle root alone meets the letter of §7.5, and its count, range and policy members can then be changed without invalidating the signature. Candidate text is in §1.5 (terms) and §7.5.1. INT-008 itself is not reworded by this draft.\n")

ins_after("s4.1.3", "When PrevHash is present, verifiers SHOULD execute both mechanisms; a failure in either is a verification failure.\n",
          "\n> **[WD-01] Candidate: three result values.** Both algorithms above return only `VALID` or `INVALID`. A check that could not be performed (a missing audit path, a pending anchor, a key that is not established) then has to be reported either as a mismatch or as a pass. The candidate below would add a third value and replace the Mechanism B algorithm. It does not change any event, field, wire format or conformance level, and it is a change to what verifiers report, not to what producers write."
          + block("WD-01", "P1 rev 0.2 §§2–3, headings renumbered", C_P1)
          + "\n> **[WD-01] Open questions recorded in P1 §5:** whether VCP and the other profiles adopt the same values, and in which version; whether certification suites need an `INDETERMINATE` fixture per reason code; how long a pending anchor may stay `INDETERMINATE` before a profile treats it as a failure of the producer's anchoring obligation; and whether VSO's editorial verdicts for incident verification are renamed. The reference to ETSI EN 319 102-1 in P1 §2 was checked against a 2021 draft and is to be confirmed against the current published version before adoption.\n")

ins_after("s4.1.7", "which together make post-anchor omission and split-view presentations detectable by any verifier holding the anchor.\n",
          "\n> **[WD-02] Known issue (recorded 4 December 2026, register R1).** §7.5 carries no reference to an earlier AnchorRecord and no position in a sequence, so the statement above about split-view presentation depends on properties of the anchor target that v1.2 does not require. The linkage candidate in §7.5.1 addresses consecutive records of one stream. It does not reveal a second record at a position the verifier is never shown, or a withheld last record. The wording of this section is not changed by this draft.\n")

# ------------------------------------------------------------ §4.2.2
ins_before("s4.2.2", "#### 4.2.3 Domain Profile Mapping\n",
           "> **[WD-09] Candidate: origin of a record.** `actor` and `input.sources` do not say how the recorded content came to the producer. The candidate reserves an OPTIONAL indication. It proposes no field name or encoding and adds no producer obligation."
           + block("WD-09", "P11 rev 0.1 §2.5 (F7)", C_P11[5]) + "\n")

# ------------------------------------------------------------ §4.6.2 / §5.1.4
ins_after("s4.6.2", "The status vocabulary of §4.5.2 applies unchanged.\n",
          "\n> **[WD-12] Status note.** The Working Draft texts of both capabilities are published in `capabilities/`: DAP 0.1.0 Draft 4 (SHA-256 `15e507161c40f9be977cf0de389ef3ab0ab54f579c0ac24d71bd2f649d0dac45`) and SMP 0.2.0 Draft 2 (SHA-256 `12035658ff4859d17e8e6fa7a7b6ea146414c6109a7127e2858a3f5c4e54e248`). Both remain Working Drafts. Neither has an implementation or a conformance test suite, and publication changed no registry entry.\n")

ins_after("s5.1.4", "Per §1.6, this mapping identifies which mechanisms produce evidence relevant to each provision; it is not a compliance determination.\n",
          "\n> **[WD-12] Known issue (recorded 21 November 2026).** MiFID II RTS 25 (Delegated Regulation (EU) 2017/574) was repealed with effect from 2 March 2026. Business-clock synchronisation is now set by Articles 11–16 of Delegated Regulation (EU) 2025/1155 (<https://eur-lex.europa.eu/eli/reg_del/2025/1155/oj>). The row above has not been re-checked against the replacement text.\n")

# ------------------------------------------------------------ §6
ins_before("s6.1.2", "### 6.2 Quantum Resistance\n",
           "> **[WD-03] Candidate: Ed25519 key and signature input policy.** v1.2 names Ed25519 as the default and does not say which public keys or signature encodings a verifier accepts. RFC 8032 §5.1.7 does not require a verifier to reject small-order public keys."
           + block("WD-03", "P12 rev 0.1 §3", C_P12_3)
           + "\n> **[WD-07] Candidate: where record-signing keys are held.** v1.2 does not say where record-signing keys or anchor-submission credentials are held relative to the system being recorded. The declaration item would also be listed in §8.2."
           + block("WD-07", "P11 rev 0.1 §2.3 (F12, first part)", C_P11[3]) + "\n")

ins_after("s6.2.2", "the PQC signature provides forward evidence against future signature forgery.\n",
          "\n> **[WD-02] Known issue (recorded 5 December 2026, register R5).** Under the rule above the classical signature is authoritative and the PQC members are optional, so removal or substitution of the PQC signature may not be detectable. The signature-set candidate in §7.5.1 would replace this rule only if adopted. No algorithm is added, removed or given a date by this draft.\n")

# ------------------------------------------------------------ §7
ins_after("s7.1", "each event self-declares which sequencing mechanisms a verifier should apply.\n",
          "\n> **[WD] Open.** The abstract schema above keeps `\"vap_version\": \"1.2\"`. The value for an event produced under a later revision, and the behaviour of a v1.2 verifier that meets it, are not assigned (§10.4).\n")

ins_before("s7.2", "### 7.3 Canonicalization\n",
           "> **[WD-04] Candidate: numeric representation.** The rule above says all numeric values are strings, while §7.1 and §7.5 type several members as `int64`, `int32` or `uint8`. RFC 8785 serializes JSON numbers as IEEE 754 double precision, so an `int64` nanosecond timestamp written as a JSON number cannot be canonicalized exactly. The candidate would also apply to §7.3."
           + block("WD-04", "P12 rev 0.1 §4", C_P12_4) + "\n")

S751 = ("\n#### 7.5.1 One Coordinated AnchorRecord Statement (candidate — not in v1.2)\n\n"
        "> **[WD-02] Candidate.** This subsection holds the candidate text of P13 rev 0.2, sections 3 to 7 and 9, and the checking rule of P12 rev 0.1 §2. P13 puts the questions together so that the bytes an AnchorRecord signs and commits change once. The source notes and the informative SCITT discussion of P13 are not copied; see the pinned file. P13 calls its terms working terms, not specification vocabulary. Its fifteen open points are in Appendix F. No byte layout, algorithm, identifier or date is selected. Inside the copied text, \"section 3\" to \"section 7\" correspond to (a) to (e) below, \"section 8\" to Appendix E and \"section 9\" to (g).\n>\n"
        "> **Recorded recommendation on order (P13 §13 item 5; not a decision).** Review this abstract text and the VCP byte contract in the same cycle; fix bytes in the profile first; make agreement of independently written implementations on shared vectors a condition of accepting those bytes; and turn the framework text into requirements after that.\n"
        + "\n**(a) The signed statement and the meaning of \"bound\"**" + block("WD-02(a)", "P13 rev 0.2 §3", C13[3])
        + "\n**(b) The signature set**" + block("WD-02(b)", "P13 rev 0.2 §4", C13[4])
        + "\n**(c) The external commitment**" + block("WD-02(c)", "P13 rev 0.2 §5", C13[5])
        + "\n**(d) Linkage between batches**" + block("WD-02(d)", "P13 rev 0.2 §6", C13[6])
        + "\n**(e) What the Merkle leaf covers**" + block("WD-02(e)", "P13 rev 0.2 §7", C13[7])
        + "\n**(f) Checking the binding**" + block("WD-02(f)", "P12 rev 0.1 §2, last paragraph of the candidate text", C_P12_CHECK)
        + "\n**(g) Reporting**" + block("WD-02(g)", "P13 rev 0.2 §9", C13[9])
        + "\n> **[WD-02] What these candidates would not show.** A valid signature set and a verified anchor proof show that the committed bytes existed by a certain time and were signed with certain keys. They do not show who controlled the keys, that the statement is true, or that the batch contains every event that occurred (§1.6; Appendix A, *Pre-measurement drop*). Existing AnchorRecords signed over the root alone are not rewritten; how a verifier reports them needs a migration statement per profile (P12 §2, open point 6; P13 §10, open point 9).\n"
        "\n### 7.6 Secret Values in Records (candidate — not in v1.2)\n\n"
        "> **[WD-06] Candidate.** §6.3 and §7.4 cover crypto-shredding of fields that were encrypted before they were committed. Nothing in v1.2 keeps a reusable secret out of a signed or anchored record."
        + block("WD-06", "P11 rev 0.1 §2.2 (F13)", C_P11[2]) + "\n")
ins_after("s7.5", "Implementations MUST retain local copies of all AnchorRecords (INT-007).\n", S751)

# ------------------------------------------------------------ §8.2 / §9.3
ins_after("s8.2", "Events self-declare the applicable matrix via `policy.verification_depth` (§7.1).\n",
          "\n> **[WD-07] Candidate.** The key-custody candidate in §6.1.2 would add one declaration item here: whether record-signing keys and anchor-submission credentials are held outside the reach of the recorded actor. The declaration is a statement by the implementer and would be reported as one.\n>\n"
          "> **Known issue (recorded 13 November 2026).** No profile publishes a document identified as the sequence-mechanism matrix this section requires.\n")

ins_after("s9.3", "a common container format is a candidate for VAP v1.3 (see VSO-VAP-CHANGE-001 Annex C).\n",
          "\n> **[WD-08] Candidate informative note.** No common container format is proposed in this working draft, and no text for one exists. The note below would be added here. Making it more than a note depends on that container (P11 §2.4, open point 3)."
          + block("WD-08", "P11 rev 0.1 §2.4 (F9)", C_P11[4]) + "\n")

# ------------------------------------------------------------ §10
ins_after("s10.3", "5. **Release** (the change proposal becomes a normative annex of the revised specification)\n",
          "\n> **[WD] Status of this process for the next revision.** None of the five steps has been taken for any candidate in this draft. The repository holds a preparation document for the change path (`governance/PROPOSED-CHANGE-PROCESS.md`), which is a discussion draft, not adopted and not effective, and which cannot shorten the 30-day review. VCP and VAP are separately governed: a VCP review window or decision does not open, close or approve a VAP proposal.\n")

ins_after("s10.4", "| DVP / AAP / EIP / IAP | — | MUST target VAP v1.2 at first release |\n",
          "\n> **[WD-12] Working draft.** No column is added for a later version. The compatibility of any profile or capability with the candidates in this draft has not been assessed, and WD-02 and WD-04 would require each profile to change the bytes it signs or hashes (see \"Effect on profiles\" in the status section).\n>\n"
          "> **Editorial note on CAP.** The cap-spec README (commit `cd2522e`) records that CAP's draft mapping identifies unresolved divergences including external anchoring at the Bronze tier. The paragraph below names the lowest-tier anchoring divergence for CPP only; the same point applies to CAP Bronze.\n")

ins_after("s11.4", "Submission of a document to a standards body does not imply endorsement,\nadoption, or approval by that body.\n",
          "\n> **[WD-12] Status note.** The first row above lists the revisions current on 2026-10-25. Revisions current on 2026-12-19, by the repository's Datatracker check of that date: `draft-kamimura-vap-framework-04`, `draft-kamimura-scitt-vcp-07`, `draft-kamimura-rats-behavioral-evidence-03`, `draft-kamimura-scitt-refusal-events-04`, `draft-vso-cpp-core-04`. The first two were looked up again for this draft. All five remain individual submissions that no working group has adopted.\n")

# ------------------------------------------------------------ appendices
ins_after("appA", "| **CAB**          | Conformity Assessment Body — independent certifier                                   |\n",
          "\n> **[WD-05, WD-02, WD-10]** Candidate entries for *Attributable*, *Bound* and *Scope declaration* are shown in §1.5.\n")

rep("appB", "| 1.2.0 (Draft 2) | 2026-06-10 |",
    "| Unassigned — Working Draft 2 (unadopted) | 2026-12-21 | Working draft for the next revision; no version number is assigned. First published the same day under the working label 1.3.0-WD1. The v1.2.0 Draft 3 text is reproduced unchanged; candidate text from the unadopted proposals P1, P2 (one term), P11, P12 and P13 is shown in marked blocks at the clauses it targets. No requirement, field, wire format, conformance level, registry entry or compatibility status is changed. No change proposal, review or decision exists | VSO maintainer (first-party, AI-assisted) |\n"
    "| 1.2.0 (Draft 2) | 2026-06-10 |")

APP = ("## Appendix E: Renewal Statements — Candidate Outline (WD-11)\n\n"
       "> **[WD-11] Candidate outline.** LTEP (Long-Term Evidence Preservation) is a working name for a proposed cross-cutting mechanism. It is not an adopted capability or a domain profile. The text below is P13 rev 0.2 §8 without its source note. P13 states that triggers, deadlines, the exact manifest, byte layout, graph rules, authority and algorithms remain for review, so this outline is not ready to be a requirement. It is informed by RFC 4998 and claims no conformance to it. INT-007 (fallback, failover, local retention) addresses the availability of an anchor target and does not specify renewal (known issue recorded 5 December 2026, register R7)."
       + block("WD-11", "P13 rev 0.2 §8", C13[8])
       + "\n---\n\n## Appendix F: Open Points of the Coordinated AnchorRecord Statement (WD-02, WD-11)\n\n"
       "> **[WD-02]** P13 rev 0.2 §10, copied in full. \"§4\" and similar references inside the list are to sections of P13."
       + block("WD-02 (open points)", "P13 rev 0.2 §10", C13[10])
       + "\n---\n\n")
ins_before("appEF", "## ERRATA\n", APP)

rep("footer", "*End of Verifiable AI Provenance Framework (VAP) Specification v1.2*",
    "*End of Verifiable AI Provenance Framework (VAP) Specification — Working Draft 2 for the next revision (version unassigned, unadopted)*")

out = OUT / "VAP_Framework_Specification_next-revision_WD2.md"
out.write_text(t, encoding="utf-8")
(OUT / "chunks.json").write_text(json.dumps(chunks, ensure_ascii=False, indent=1), encoding="utf-8")
print("applied", len(applied), "edits;", len(chunks), "verbatim chunks")
print("bytes", len(t.encode()), "sha256", hashlib.sha256(t.encode()).hexdigest())
