#!/usr/bin/env python3
"""Checks on the VAP next-revision working draft (WD2, version unassigned).

Usage: check_vap.py <vap-spec repo> <out dir>
The comparison with the earlier labelled document needs commit 6a65478 in the clone's history.
"""
import difflib
import hashlib
import json
import re
import sys
from pathlib import Path

REPO, OUT = Path(sys.argv[1]), Path(sys.argv[2])
d = (OUT / "VAP_Framework_Specification_next-revision_WD2.md").read_text(encoding="utf-8")
chunks = json.loads((OUT / "chunks.json").read_text(encoding="utf-8"))
base = (REPO / "spec/v1.2/VAP_Framework_Specification.md").read_text(encoding="utf-8")
ok = True


def check(name, cond, detail=""):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name + (" — " + detail if detail else ""))


PINS = {
    "P1": ("proposals/three-valued-verification/README.md", "261f1675ef6eead346f33d5e64c7fc03eb4a480fb0a8927296c61ae6dba65c32"),
    "P2": ("proposals/declared-scope-precommit/README.md", "442b042ddcf3a1cb6693986484eabdeacf1d7dd8cd7432fcf5a164330d09ac49"),
    "P11": ("proposals/core-text-candidates/README.md", "a28db3f31db5e92b9faa09d380bef439473a7a2fbc78acfe3050016075a4a488"),
    "P12": ("proposals/integrity-text-candidates/README.md", "7988702aa42572d2118b6dab0c1ea51c759fd31c39faca9a90562bbbe88c6ea6"),
    "P13": ("proposals/anchor-statement-candidates/README.md", "dfcd87f141473edaf889231e3fc9c8163ccf8d9a5dea6989d61fa38936b23ce2"),
}
check("baseline digest", hashlib.sha256(base.encode()).hexdigest() ==
      "a35d5e082fd4b2f9921a78b1a71df263018320375e09fa18cf81533a18a19998")
src = {}
for k, (p, h) in PINS.items():
    b = (REPO / p).read_bytes()
    check(f"source digest {k}", hashlib.sha256(b).hexdigest() == h)
    src[k] = b.decode("utf-8")
    check(f"digest of {k} is printed in the draft", h in d)

# 1. baseline text kept
bl, dl = base.split("\n"), d.split("\n")
removed = [l[2:] for l in difflib.ndiff(bl, dl) if l.startswith("- ")]
added = [l[2:] for l in difflib.ndiff(bl, dl) if l.startswith("+ ")]
head_end = bl.index("> **Implementation status (mandatory disclosure).** The published September 2026")
allowed = set(bl[:head_end]) | {"*End of Verifiable AI Provenance Framework (VAP) Specification v1.2*"}
extra = [l for l in removed if l not in allowed]
check("baseline lines removed are only the header block and the closing line", not extra,
      f"{len(removed)} removed, {len(extra)} outside header/footer: {extra[:3]}")
# stronger: every baseline line after the header, in order, is in the draft
it = iter(dl)
missing = [l for l in bl[head_end:] if l != "*End of Verifiable AI Provenance Framework (VAP) Specification v1.2*"
           and not any(x == l for x in it)]
check("every baseline line after the header appears in the draft, in order", not missing, str(missing[:2]))
print(f"INFO diff vs v1.2.0 Draft 3: +{len(added)} / -{len(removed)} lines; draft {len(d.splitlines())} lines, baseline {len(base.splitlines())} lines")

# 2. verbatim chunks
owner = {"P1": "P1", "P2-term": "P2"}
for name, txt in chunks.items():
    key = owner.get(name) or name.split("-")[0]
    if name == "P1":
        # headings were demoted; all other lines must appear in the source in order, and in the draft in order
        s_it, d_it = iter(src["P1"].split("\n")), iter(dl)
        lines = txt.split("\n")
        in_src = all(any(x == l for x in s_it) for l in lines)
        in_draft = all(any(x == l for x in d_it) for l in lines)
        check("chunk P1: lines in source order and in the draft", in_src and in_draft, f"{len(lines)} lines")
    else:
        check(f"chunk {name}: contiguous in source and verbatim in draft", txt in src[key] and txt in d,
              f"{txt.count(chr(10)) + 1} lines")

# 3. every candidate block is opened and closed, in pairs, and holds only chunk text
opens = [i for i, l in enumerate(dl) if l.startswith("**▼ Candidate text ")]
closes = [i for i, l in enumerate(dl) if l.startswith("**▲ End of candidate text ")]
paired = len(opens) == len(closes) and all(o < c for o, c in zip(opens, closes)) and \
    all(c < o2 for c, o2 in zip(closes, opens[1:]))
check("candidate blocks are opened and closed in pairs", paired, f"{len(opens)} blocks")
all_chunk_lines = set()
for txt in chunks.values():
    all_chunk_lines |= set(txt.split("\n"))
p1_heads = {l for l in dl if l.startswith("##### P1 §") or l.startswith("###### ")}
stray = []
for o, c in zip(opens, closes):
    for l in dl[o + 1:c]:
        if l.strip() and l not in all_chunk_lines and l not in p1_heads:
            stray.append(l[:80])
check("no text inside a candidate block other than copied source text", not stray, str(stray[:3]))
inside = set()
for o, c in zip(opens, closes):
    inside |= set(range(o, c + 1))

# 4. P1 regression table: overall = INVALID > INDETERMINATE > VALID
rank = {"VALID": 0, "INDETERMINATE": 1, "INVALID": 2}
rows = [l for l in dl if l.startswith("| ") and l.count("|") == 7 and
        all(c.strip() in rank for c in l.strip().strip("|").split("|")[1:])]
good = True
for r in rows:
    c = [x.strip() for x in r.strip().strip("|").split("|")]
    good &= max(c[1:5], key=lambda v: rank[v]) == c[5]
check("P1 regression examples: overall result follows the stated precedence", good and len(rows) == 5, f"{len(rows)} rows")

# 5. structure
check("code fences balanced", d.count("```") % 2 == 0, str(d.count("```")))
bad, infence, k = [], False, 0
while k < len(dl):
    if dl[k].lstrip("> ").startswith("```"):
        infence = not infence
    if not infence and dl[k].startswith("|") and k + 1 < len(dl) and re.match(r"^\|[\s:|-]+\|$", dl[k + 1]):
        cols = re.sub(r"`[^`]*`", "", dl[k]).count("|")
        j = k
        while j < len(dl) and dl[j].startswith("|"):
            if re.sub(r"`[^`]*`", "", dl[j]).count("|") != cols and dl[j] in added:
                bad.append((j + 1, dl[j][:60]))
            j += 1
        k = j
    else:
        k += 1
check("added table rows have consistent column counts", not bad, str(bad[:4]))
for want in ["## Status of This Working Draft", "#### 7.5.1 One Coordinated AnchorRecord Statement",
             "### 7.6 Secret Values in Records", "## Appendix E: Renewal Statements", "## Appendix F: Open Points"]:
    check("heading present: " + want, any(l.startswith(want) for l in dl))
for wid in [f"WD-{n:02d}" for n in range(1, 13)]:
    check(f"{wid} appears in the register and in the body", d.count(wid) >= 2, str(d.count(wid)))

# 6. wording in notes written for this draft (added lines outside candidate blocks)
own = [(i, l) for i, l in enumerate(dl) if l in set(added) and i not in inside]
terms = r"immutab|tamper-proof|guarantee|prevent|real-time|non-profit|nonprofit|independent standards|world.s first|accredit|ensur|prove[sd]?\b|protocol"
print("INFO watched terms in notes written for this draft:")
for i, l in own:
    for m in re.finditer(terms, l, flags=re.I):
        s = max(0, m.start() - 60)
        print(f"   L{i + 1}: …{l[s:m.end() + 50]}")
kw = r"\b(MUST NOT|MUST|SHALL NOT|SHALL|SHOULD NOT|SHOULD|REQUIRED|RECOMMENDED|MAY|OPTIONAL)\b"
print("INFO RFC 2119 key words in notes written for this draft:")
for i, l in own:
    for m in re.finditer(kw, l):
        s = max(0, m.start() - 70)
        print(f"   L{i + 1}: …{l[s:m.end() + 40]}")
# Relabelling: WD2 must differ from the document first published as "v1.3 Working Draft 1"
# only in lines that carried the version label.
import subprocess
WD1_COMMIT = "6a65478c66ab65eca507e070d15a798737cf29d6"
WD1_SHA = "d1e39f727c1c67e65d84362a56847cdcfa7c1b72a301dd0c770e90d7b5694248"
r = subprocess.run(["git", "-C", str(REPO), "show",
                    WD1_COMMIT + ":proposals/v1.3-working-draft/VAP_Framework_Specification_v1_3_WD1.md"],
                   capture_output=True)
if r.returncode != 0:
    check("earlier labelled document is readable from history (commit 6a65478)", False)
else:
    check("digest of the earlier labelled document", hashlib.sha256(r.stdout).hexdigest() == WD1_SHA)
    w1 = r.stdout.decode("utf-8").splitlines()
    w2 = d.splitlines()
    gone = [l[2:] for l in difflib.ndiff(w1, w2) if l.startswith("- ")]
    new = [l[2:] for l in difflib.ndiff(w1, w2) if l.startswith("+ ")]
    labelled = all(("1.3" in l) or ("Working Draft 1" in l) for l in gone)
    check("lines replaced since the earlier labelled document all carried the version label",
          labelled and len(gone) == len(new) == 10, f"{len(gone)} replaced, {len(new)} new")
    check("no line outside candidate blocks or baseline was touched: same line count",
          len(w1) == len(w2), f"{len(w1)} / {len(w2)}")
print("RESULT", "ALL PASS" if ok else "FAILURES")
