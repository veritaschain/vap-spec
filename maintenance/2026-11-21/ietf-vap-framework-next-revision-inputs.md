# Inputs for the next revision of the VAP Internet-Draft

**Recorded:** 21 November 2026 (JST). **State:** review notes only; no text
has been edited, rebuilt or submitted.
This note assigns no revision number, submission date or decision authority.
The published document remains
[draft-kamimura-vap-framework-03][vap03] (posted 15 November 2026). A posted
Internet-Draft cannot be changed, so these points can only be addressed in a
later revision.

## 1. MiFID II RTS 25 is cited as a current rule

Two passages of -03 name RTS 25 as an applicable regulation:

| Section | Text in -03 |
| --- | --- |
| 1.2 Cross-Sector Applicability | "Algorithmic trading systems subject to regulations such as MiFID II RTS 25 and SEC Rule 17a-4." |
| 1.3.2 Other Regulatory Drivers | "MiFID II RTS 25 (clock synchronisation for trading records)" |

RTS 25 is Commission Delegated Regulation (EU) 2017/574.
[Commission Delegated Regulation (EU) 2025/1155][reg1155] (OJ L, 2025/1155,
3 November 2025) repeals it with effect from 2 March 2026 (Article 25) and
sets the business-clock synchronisation requirements in Articles 11 to 16,
which apply from the same date. The new regulation supplements Regulation
(EU) No 600/2014 (MiFIR), not Directive 2014/65/EU (MiFID II).

A later revision would need to name the replacement regulation, or describe
the requirement without a regulation number. Whether the two passages should
keep a historical mention of RTS 25 is an author decision. The appendix of -03
already records an earlier correction to the description of RTS 25; that
entry is history and does not need to change.

The same point is recorded for the VSO specification text in the
[v1.2 known issues](../../spec/v1.2/README.md) (§5.1.4). The specification
text is unchanged.

## 2. The companion VCP reference points to -05

The reference `[I-D.kamimura-scitt-vcp]` in -03 cites
`draft-kamimura-scitt-vcp-05` (24 October 2026).
[draft-kamimura-scitt-vcp-06][vcp06] was posted on 20 November 2026. It adds
an open issue on Receipt verification context and changes no requirement. The
-05 citation remains a valid reference to a fixed document; a later revision
can cite whichever revision is current when it is prepared.

**Added 24 November 2026 (JST).** [draft-kamimura-scitt-vcp-07][vcp07] was
posted on 24 November 2026 (Datatracker record time 02:34:46 UTC). It corrects
the SCRAPI description and the illustrative examples, states that the profile
relies on Receipts for inclusion only, and changes no VCP requirement. The
point above is unchanged: -05 stays a valid citation, and -07 is the current
revision. Item 2 of its Open Issues records that the VCP AnchorRecord signature
does not cover the event count, endpoints and PolicyID. Whether any passage of
the VAP draft that describes anchoring needs a matching note has not been
reviewed.

## 3. Long-lived evidence and algorithm deterioration (added 5 December 2026 JST)

The published -03 text, §§4.3, 4.3.1, 5.1.4, 5.4, 8.1 and 11.2, was
reviewed from an Internet-Draft mirror. A follow-up check on 5 December
2026 retrieved the [official archive text][vap03txt] and found it
byte-identical to the mirror copy (SHA-256
`4b9327d5cf9b50bb7998defc45e8c8faae811700dd308b03c63d884923f95b5f`); the
Datatracker listed -03 as the current revision, and no -04 was in the
archive. Its architecture supports
changing algorithms for future records and independent anchoring, but
does not describe renewal of evidence already retained. In §4.3.1 SLH-DSA
is already named alongside ML-DSA and ML-KEM; no new algorithm or COSE
code point is proposed by this note.

Inputs for a later author review (not replacement draft text):

| Section | Review input |
| --- | --- |
| 4.3 / 4.3.1 | Distinguish prospective crypto-agility from continuing historical verification. Consider RFC 4998 as an informative reference for timestamp and hash-tree renewal, triggered before relevant security assumptions cease to hold. |
| 3.2 / 5.1.4 | State which bytes and scope the external commitment actually protects. Cross-reference the unresolved AnchorRecord coverage in SCITT/VCP -07 §9 item 2; a root-only commitment does not itself bind the original signer or all batch metadata. Different anchor classes supply different properties and trust inputs. |
| 5.3 / 5.4 | Defer suite, hash width, signature input and transition-policy choices to reviewed VSO framework/profile work; distinguish hash-function security properties and signature-family diversity. Check COSE identifiers and current specifications before use. |
| 8.1 | Consider deterioration from any cause, including compromised signer or anchor keys, weakened algorithms and trust-context changes. A historical hash can remain binding without establishing historical time or attribution. A later anchor does not automatically repair a prior verification gap. |
| 11.2 / references | Consider long-term evidence verification/renewal as future work and RFC 4998 as an informative reference. Preserve the architecture-only scope; no new protocol or normative format is specified in this Internet-Draft. |

The corresponding VSO questions are in the
[CHANGE-002 preparation register](../../proposals/CHANGE-002-CANDIDATES.md)
(R7/R8, with R1–R5/P1/P12 dependencies). Resolve exact coverage, trust and
historical-policy questions before claiming renewal assurance. Neither
the posted Internet-Drafts nor VSO normative documents are changed.
Sources: [VAP -03, official archive][vap03txt],
[SCITT/VCP -07, official archive](https://www.ietf.org/archive/id/draft-kamimura-scitt-vcp-07.txt)
(SHA-256 `9c96f008cfef43173947ade282277642fee974c8492e6a70e37cb600a7c600df`,
identical to the mirror copy and to the copy stored in `vcp-spec`),
[RFC 4998](https://www.rfc-editor.org/rfc/rfc4998),
[RFC 3161](https://www.rfc-editor.org/rfc/rfc3161),
[RFC 9942](https://www.rfc-editor.org/rfc/rfc9942).

Further inputs, 5 December 2026: LTEP is the working name for the
unadopted R7 Shared Assurance Core candidate, not a new wire protocol.
For §§4.3/4.3.1 consider [NIST IR 8547 Final, Tables 2–3](https://doi.org/10.6028/NIST.IR.8547)
as informative transition context and the [NCSC statement](https://www.ncsc.gov.uk/news/ncsc-statement-on-recent-post-quantum-cryptography-research)
of 1 December 2026 as a limit on claims of current lattice insecurity.
[SLH-DSA JOSE/COSE -11](https://datatracker.ietf.org/doc/draft-ietf-cose-sphincs-plus/11/)
is work in progress for two category-1 variants; do not imply final COSE
registrations. For §§5.1.4/8.1 distinguish PoW and PoS
([Ethereum Merge](https://ethereum.org/roadmap/merge/),
[consensus specifications](https://ethereum.github.io/consensus-specs/specs/phase0/beacon-chain/)).
For §8.3.1 distinguish renewal of retained ciphertext from recovery of
plaintext, key-destruction proof and deletion of the committed object.
The proposed coordinated byte-contract design and precise verdict rules
remain in VSO review, not this Internet-Draft.

## Not covered

Except for the sections explicitly listed above, this note does not review
the rest of -03, propose replacement wording, or record a VSO adoption decision. It was prepared by the same first party that
maintains the draft and is not an independent review.

## Sources checked on 21 November 2026

- [draft-kamimura-vap-framework-03 (archived text)][vap03txt]
- [Commission Delegated Regulation (EU) 2025/1155][reg1155], Articles 11 to
  16, 25 and 26
- [IETF Datatracker record for draft-kamimura-scitt-vcp][vcp-dt] (checked
  again on 24 November 2026 for the addition in section 2)

[vap03]: https://datatracker.ietf.org/doc/html/draft-kamimura-vap-framework-03
[vap03txt]: https://www.ietf.org/archive/id/draft-kamimura-vap-framework-03.txt
[vcp06]: https://datatracker.ietf.org/doc/html/draft-kamimura-scitt-vcp-06
[vcp07]: https://datatracker.ietf.org/doc/html/draft-kamimura-scitt-vcp-07
[vcp-dt]: https://datatracker.ietf.org/doc/draft-kamimura-scitt-vcp/
[reg1155]: https://eur-lex.europa.eu/eli/reg_del/2025/1155/oj
