# Cross-cutting capabilities — Working Draft texts

This directory holds the texts of the two cross-cutting capabilities registered
in VAP v1.2 §4.6.2: **DAP** (Delegated Access Provenance, VAP-AGENT) and **SMP**
(Self-Modification Provenance, VAP-SLEEP).

> **Status.** Both documents are **Working Drafts**. VAP v1.2 §4.5.2 defines a
> Working Draft as "Published for technical discussion"; it is not for
> production conformance claims. Neither capability has an implementation or a
> conformance test suite. VAP has no external implementation and no Evidence
> Pack accepted in any proceeding. Publication here changes no requirement,
> field, conformance level, registry entry or compatibility status of VAP
> v1.2.0 Draft 3, whose text and digest are unchanged.

## Documents

| Capability | Document ID | Version | File | Bytes | SHA-256 |
|------------|-------------|---------|------|-------|---------|
| DAP (VAP-AGENT) | VSO-VAP-DAP-001 | 0.1.0, Draft 4 | [`dap/VSO-VAP-DAP-001_DAP_Specification_v0_1_Draft4.md`](dap/VSO-VAP-DAP-001_DAP_Specification_v0_1_Draft4.md) | 118,931 | `15e507161c40f9be977cf0de389ef3ab0ab54f579c0ac24d71bd2f649d0dac45` |
| SMP (VAP-SLEEP) | VSO-VAP-SMP-SPEC-001 | 0.2.0, Draft 2 | [`smp/VSO-VAP-SMP-SPEC-001_SMP_Specification_v0_2_Draft2.md`](smp/VSO-VAP-SMP-SPEC-001_SMP_Specification_v0_2_Draft2.md) | 99,913 | `12035658ff4859d17e8e6fa7a7b6ea146414c6109a7127e2858a3f5c4e54e248` |

Version numbers identify the documents; the SHA-256 digests fix their exact
content. To check the files against the digests:

```
cd capabilities && sha256sum -c SHA256SUMS
```

The two documents are meant to be read together. DAP adopts §7.0 (event
envelope), §7.1 (commitment schemes) and §8.1 (manifest canonical form) of SMP
by reference and cannot be read alone.

## What was revised before publication

Earlier texts of both documents (DAP v0.1.0 Draft 2 and SMP v0.2.0, both dated
10 June 2026) were written against a VAP v1.2 that was then a change proposal.
They were never published. Before publication each was checked against VAP
v1.2.0 Draft 3 as published
(`a35d5e082fd4b2f9921a78b1a71df263018320375e09fa18cf81533a18a19998`) and
revised. Under VSO practice for pre-release texts, the findings were folded
into the drafts with a disposition record and no version increment.

| Document | Findings | Disposition record | Approved |
|----------|----------|--------------------|----------|
| DAP Draft 2 → Draft 3 | 28 differences from VAP v1.2.0 Draft 3 | VSO-VAP-DAP-RD-002 | 29 November 2026 |
| DAP Draft 3 → Draft 4 | 3 (an example timestamp that did not match its ISO form; two references to SMP) | VSO-VAP-DAP-RD-003 | 30 November 2026 |
| SMP v0.2.0 → Draft 2 | 38 differences from VAP v1.2.0 Draft 3 and from the cited VCP and CAP texts | VSO-VAP-SMP-RD-001 | 30 November 2026 |

The disposition records are VSO working records and are not published in this
repository. The approvals are those of the VSO maintainer. No membership or
decision record of a VAP Technical Committee has been published, and the change
path of VAP v1.2 §10.3 is not yet operational
([governance/PROPOSED-CHANGE-PROCESS.md](../governance/PROPOSED-CHANGE-PROCESS.md)).
The review and revision were first-party work, done with AI assistance, and
have not been independently reviewed.

The revisions did not change either event model, the invariants, the
conformance levels, the cadences or the section numbering. They changed:

- the framework target, status and references (VAP v1.2.0 Draft 3; RFC 9943
  and RFC 9942; current Internet-Draft revisions);
- the description of where a capability sits (VAP v1.2 §4.5.3 and §4.6: invoked
  alongside exactly one domain profile and declared in
  `profile_extension.capabilities`);
- the layer tables (the five named layers of VAP v1.2 §3.1);
- the mapping of each envelope to the VAP v1.2 §7.1 common structure, now
  stated in the text, including the members the envelope does not carry;
- `Timestamp`, now a decimal string (VAP v1.2 §7.2);
- statements about INT-008, narrowed to omission from an anchored batch after
  anchoring, at anchor granularity;
- threat-table and residual-limit statements that claimed more than the
  mechanisms reach;
- capability language ("proves", "guarantees", "immutable", first-of-kind
  claims).

Each document lists what remains open in its §19, "Known issues against VAP
v1.2.0 Draft 3".

### How the published texts were produced

The earlier texts existed only as working documents. The published texts were
produced by applying scripted edits, each checked against the text it expected
to find, to transcriptions of those documents. The transcriptions have not been
compared byte for byte with the original files. The digests above fix the
published texts, which are the texts that were approved.

## Questions these drafts raise for the framework

The drafts cannot settle the following; they are questions about VAP v1.2
itself. The first is entry F10 and the second is proposal P12 of the preparation
register
([proposals/CHANGE-002-CANDIDATES.md](../proposals/CHANGE-002-CANDIDATES.md)).
The third is stated by VAP v1.2 §9.3 itself. At initial publication, the last three had no entry in the register. The dated 4 December 2026 supplement now records them as open questions. Nothing here is adopted.

1. VAP v1.2 composes a capability with exactly one domain profile (§4.6.3 rule
   1) and defines no route for a deployment that no registered domain profile
   covers.
2. VAP v1.2 does not fix one input for the event hash across its two mechanisms
   (§4.1.3), does not define which bytes an AnchorRecord signature covers
   (INT-008, §7.5), and requires numeric values to be strings (§7.2). The hash
   and signature computations in SMP §7.0.3 are provisional until those
   questions are decided.
3. The Evidence Pack format is left to profiles (§9.3).
4. §4.6.1 says a capability defines no conformance tiers of its own that could
   compete with a profile's; §4.6.3 rule 4 permits capability levels under
   distinct names. In addition, an entry of `profile_extension.capabilities`
   (§4.5.3) has no member for a capability's level, so where the invoking
   profile's tier occupies `conformance_level` the capability's level does not
   appear in the event.
5. §4.6.1 describes capabilities as defined at the Shared Assurance Core;
   §4.6.3 rule 2 has them inherit it. Both drafts follow rule 2.
6. The chain validation algorithm of §4.1.3 uses `GENESIS_HASH` without
   defining its value. SMP defines its own sentinel.

## Known issues in the published drafts (informative)

Recorded 4 December 2026 (JST) in a first-party, AI-assisted review of `main` at
`9de5e2b9d49c325ea03573be21e26637403ece96`. The published texts and their
digests are unchanged. Each correction waits for the next draft of the document
and its disposition record.

| Document and location | Issue |
|-----------------------|-------|
| DAP Draft 4: §1.3 ("DAP IS", second and third items); §5.5 items 3 and 5 | Four passages keep the verb "prove" for what DAP records do: "a mechanism for proving the lifecycle of an authority"; the mediator can "prove its denials were policy-consistent" and the agent operator can "prove its agent stayed in scope"; "DAP proves properties of what crossed the logging point"; and "Invariant DAP-5 proves *what rendering* consent was given against". The revision before publication replaced this capability language elsewhere (see above) and did not reach these. The statement about staying in scope is also wider than the draft's own limits: §1.3 says DAP is not a defence against side channels that bypass the logging point, and §5.5 item 3 says an agent that bypasses both parties' logging points produces no DAP events. The records can show what crossed a logging point. They cannot show that an agent did nothing outside it. |
| DAP Draft 4 and SMP Draft 2: maturity notice and §19 | The drafts state that VAP has no external implementation and no Evidence Pack accepted in any proceeding "as of 28 November 2026" (DAP) and "as of 29 November 2026" (SMP). The repository disclosure in the [README](../README.md) keeps 25 October 2026 as the date of the latest published count and asserts no newer measurement. The repository disclosure governs: the drafts restate it on the date each was prepared and do not report a newly measured count. |

## Not published here

The Working Draft texts of OAP (VSO-VAP-OAP-001), MAP (VSO-VAP-MAP-001) and PAP
Track B (VSO-VAP-PAP-001) have not been published in any VSO repository. MAP
v0.1.2 refers to SMP by section number and to a layer-reference rule that SMP
Draft 2 changed; it will need the same revision before publication.

## 日本語要約

VAP v1.2 §4.6.2 に登録されている 2 つの横断能力、DAP（委任アクセスの来歴）と
SMP（自己変更の来歴）の作業草案の本文を置く。どちらも Working Draft で、VAP
v1.2 §4.5.2 のとおり「技術的な議論のために公開されたもの」であり、製品での
適合主張には使えない。実装も適合試験もない。VAP には外部実装がなく、手続で
受理された Evidence Pack もない。

6 月時点の本文は未公開だった。公開の前に VAP v1.2.0 Draft 3 と照合し、DAP は
28 件と 3 件、SMP は 38 件の食い違いを処置記録（RD-002、RD-003、SMP RD-001）
に基づいて草案に折り込んだ。イベント、不変量、適合レベル、期限、節番号は
変えていない。承認は VSO のメンテナによるもので、技術委員会の構成や決定の
記録は公表されていない。作業は第一者による AI 支援のもので、独立したレビュー
は受けていない。残っている問題は各文書の §19 に列挙してある。

2026-12-04 の確認で、公開した草案に 2 点の既知の問題を記録した。DAP Draft 4 の
§1.3 と §5.5 に「prove」を使った記述が 4 か所残っており、うち「エージェントが
スコープ内に留まったことを証明できる」は同じ草案の §5.5 (3) の限界より広い。
また両草案は外部実装ゼロを 11 月 28 日・29 日時点と書いているが、公表済みの
集計の日付は 10 月 25 日のままで、新しい計測ではない。本文とダイジェストは
変えておらず、訂正は次の草案と処置記録で行う。

公開した本文は、旧本文の書き起こしに照合つきの置換を当てて作った。書き起こし
と原本のバイト単位の照合はしていない。承認の対象は上の表の SHA-256 である。
