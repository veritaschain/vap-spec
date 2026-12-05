# VAP Internet-Draft -04 publication record

**Recorded:** 5 December 2026 (JST). **Status:** informative publication record.
It changes no VSO specification text, adopts nothing and assigns no decision
authority. It was prepared by the same first party that maintains the draft
and is not an independent review.

## What was published

The IETF Datatracker records [draft-kamimura-vap-framework-04][vap04] with a
record time of **2026-12-05T12:03:25Z** (21:03 JST), expiring 8 June 2027,
44 pages. It remains an individual Internet-Draft intended for discussion.
Publication does not constitute IETF Working Group adoption or endorsement.

Official archive copies, retrieved on 5 December 2026 between 12:11 and 12:18 UTC:

| File | SHA-256 |
| --- | --- |
| [`draft-kamimura-vap-framework-04.txt`][vap04txt] | `d09980727ccfd9d840261defce0992ae9cb540c580a89194678e2272c4fd6188` |
| [`draft-kamimura-vap-framework-04.xml`][vap04xml] | `8eac9663444ad257fcb7347e2999be58856c4f1ebf19e8df91e26b6ff54e4627` |

The source XML and build inputs of -04 are not stored in this repository.
This record was written from the archived text after publication, by a
different assistant session from the one that helped prepare the revision
(the draft's Acknowledgements name the drafting assistance).

## Changes from -03, as read from the archived text

- **New Section 4.3.2, "Long-Term Evidence Preservation".** Informative. It
  asks what a verifier can still establish about an older Signed Statement
  when an issuer key, hash function or trust service changes, and uses the
  distinction in [RFC 4998][rfc4998] between timestamp renewal and hash-tree
  renewal without specifying an Evidence Record format. It states that the
  proposal is unadopted and that the section "specifies no encoding,
  algorithm suite, registration, or new requirement for VAP or SCITT".
- **Section 5.1.** A paragraph separates the scope of a Receipt from that of
  the issuer's signature and repeats item 2 of the Open Issues in
  [draft-kamimura-scitt-vcp-07][vcp07]: the VCP v1.2 AnchorRecord signature
  covers the root bytes and not the event count, endpoints or PolicyID, and
  renewing a proof of that root does not authenticate those fields
  retroactively.
- **References.** The companion VCP citation moves from -05 to -07;
  `draft-ietf-rats-ear` resolves to -07; RFC 4998 and a `[VSO-LTEP]` entry are
  added.
- **Sections 1.2 and 1.3.2.** The two mentions of MiFID II RTS 25 are replaced
  by descriptions without a regulation number.
- **Acknowledgements.** A sentence records AI drafting assistance for the new
  discussion.
- The change history states that no VAP or SCITT requirement was changed.

## The `[VSO-LTEP]` reference

The reference pins
`proposals/ltep/README.md` at commit
`7c860bcb1e3b4fd5ad66b4a0c02c24e1f9a5cf57`. When -04 was posted that commit
was on the branch of pull request #100. The pull request was merged with a
merge commit seven minutes later (`2253c9fec67f3763262ac6981b6e6faa69bcf047`,
12:10:01 UTC), so the pinned commit is in the history of `main` and the
pinned file is identical to the file on `main` at that merge (git blob
`de502ad9088df141eea59e3cdbf2da8e70bec3d1`). The link depends on that commit
staying reachable: the branch and the merge history must not be rewritten.

"LTEP" is a working name. It now appears in a posted Internet-Draft, which
cannot be changed; a later revision can only supersede it. The name is not a
registered VAP capability, profile or component, and the
[CHANGE-002 preparation register](../../proposals/CHANGE-002-CANDIDATES.md)
(R7) still records the underlying question as unadopted.

## Review inputs of 21 November and 5 December

The [inputs note](../2026-11-21/ietf-vap-framework-next-revision-inputs.md)
listed points for a later revision. Read against the archived -04 text:

| Input | In -04 |
| --- | --- |
| §1 RTS 25 cited as a current rule (Sections 1.2, 1.3.2) | Taken up: both passages reworded without a regulation number |
| §2 Companion VCP reference pointed to -05; AnchorRecord coverage | Taken up: citation is -07; Section 5.1 notes the coverage limit |
| §3 Prospective crypto-agility versus continuing historical verification; RFC 4998 | Taken up in Section 4.3.2 |
| §3 Different anchor classes supply different properties and trust inputs (Section 5.1.4), including the proof-of-work and proof-of-stake distinction | Not taken up. Section 5.1 says the properties depend on the verifier's independent basis for trusting the anchor; anchor classes are not distinguished |
| §3 Deterioration from any cause in the threat discussion (Section 8.1) | Not taken up: Section 8.1 is unchanged from -03 |
| §3 Renewal of retained ciphertext versus key-destruction proof (Section 8.3.1) | Partly: one sentence in Section 4.3.2. Section 8.3.1 is unchanged from -03 |
| §3 NIST IR 8547 and the NCSC statement of 1 December 2026 as context | Not cited |
| §3 Long-term verification as future work (Section 11.2) | Not taken up: Section 11.2 is unchanged from -03 |

"Not taken up" records a difference between the note and the published text.
It is not a finding that the published text is wrong: the note listed inputs
for author review, not required changes.

One statement in Section 4.3.2 was checked against its source. The section
says that Section 5.1.1.2 of [RFC 9943][rfc9943] requires a Transparency
Service to make the Signed Statement, authentication collateral and the
Registration Policy applicable at the time available to Auditors. The RFC
text says that Transparency Services "MUST ensure" enough information is
available to Auditors to reproduce the Registration checks, and names those
three items as the minimum. The description matches.

## Related message to the SCITT mailing list

One message was sent to `scitt@ietf.org` one minute after publication:
[RFC 9943 Section 5.1.1.2: replaying registration checks after key
rollover][msg] (2026-12-05 12:04:22 UTC, a new thread). It asks how
implementations let an offline auditor identify the policy version and
authentication material used for a particular Signed Statement after a
service has changed both its keys and its Registration Policy, and asks for a
pointer to an implementation or test vector. It links Section 4.3.2 of -04 and
says that the long-term preservation design is an unadopted research proposal
whose experiments have only been checked by VSO. No reply was in the archive
when it was read between 12:11 and 12:18 UTC.

It is a question to the list, not an announcement of the revision, and no
second message was sent. The public
[record of list activity](https://veritaschain.org/standardization/ietf-activity/)
did not yet include this message when this record was written; its data file
listed 40 messages, the latest dated 24 November 2026.

## Not covered

- The rest of -04 was not re-read line by line; the comparison above is from
  a text diff against -03.
- No statement in -04 other than the RFC 9943 description was checked against
  its source for this record.
- The experiments referred to in Section 4.3.2 have not been reproduced
  independently, as the section itself states.
- Version strings in the VSO capability Working Drafts
  (`capabilities/dap/`, `capabilities/smp/`) still cite -03. Those documents
  are fixed by digest and are not edited here; -03 remains a valid reference
  to a fixed document.
- No external implementation of VAP has been reported, and no Evidence Pack
  produced under VAP has been accepted in a regulatory, audit or legal
  proceeding.

## Sources checked on 5 December 2026

- [Datatracker document record][dt-api] (`rev` 04, `time`
  2026-12-05T12:03:25Z, `expires` 2027-06-08T12:03:25Z, `pages` 44)
- [draft-kamimura-vap-framework-04, archived text][vap04txt] and
  [XML][vap04xml]
- [draft-kamimura-vap-framework-03, archived text][vap03txt] (SHA-256
  `4b9327d5cf9b50bb7998defc45e8c8faae811700dd308b03c63d884923f95b5f`)
- [RFC 9943][rfc9943], Section 5.1.1.2
- [SCITT list message][msg]
- Datatracker records of the four other VSO individual drafts: unchanged
  (`draft-kamimura-scitt-vcp` -07, `draft-kamimura-rats-behavioral-evidence`
  -03, `draft-kamimura-scitt-refusal-events` -04, `draft-vso-cpp-core` -04)

[vap04]: https://datatracker.ietf.org/doc/html/draft-kamimura-vap-framework-04
[vap04txt]: https://www.ietf.org/archive/id/draft-kamimura-vap-framework-04.txt
[vap04xml]: https://www.ietf.org/archive/id/draft-kamimura-vap-framework-04.xml
[vap03txt]: https://www.ietf.org/archive/id/draft-kamimura-vap-framework-03.txt
[vcp07]: https://datatracker.ietf.org/doc/html/draft-kamimura-scitt-vcp-07
[rfc4998]: https://www.rfc-editor.org/rfc/rfc4998
[rfc9943]: https://www.rfc-editor.org/rfc/rfc9943
[dt-api]: https://datatracker.ietf.org/api/v1/doc/document/draft-kamimura-vap-framework/?format=json
[msg]: https://mailarchive.ietf.org/arch/msg/scitt/Wj6yWQ-WgKpHr_gVZgtlTYF9XRc/
