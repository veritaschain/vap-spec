# Review of regulatory and standards references

**Recorded:** 25 December 2026 (JST). **State:** first-party, AI-assisted
review notes. No specification text, tag, requirement, registry entry or
mapping is changed. The review has not been independently reviewed.

**Reviewed:** `main` at `f122c0f33d11a262c6ee9f00ceb909d614947f1c`, and the
public repositories of the `veritaschain` organization as cloned on
25 December 2026 (JST). Dated records (blog posts,
incident records, announcements, earlier maintenance notes) were treated as
records of their date and were not reviewed for rewriting. Archived
repositories and the three private repositories were not reviewed.

This note records what was read and what follows for this repository. The
same review produced matching notes in `vcp-spec`, `cap-spec`, `cpp-spec`,
`cap-srp`, `vcp-site`, `vcp-supervision-node-poc` and `vcp-gdpr-poc`; each is
a separate pull request in its own repository.

## 1. Sources read

"Read" means the text itself was retrieved on 25 December 2026 (JST), or on
the stored-copy date shown. A source listed under "Not read" was not
retrieved; statements about it rest on secondary sources and are marked as
such where used.

| Source | What was read |
| --- | --- |
| [Regulation (EU) 2026/1744][r1744] (OJ L, 24.7.2026) | The list of the 43 points of Article 1, and the text of points (7), (20), (30), (39) and (40) |
| [Delegated Regulation (EU) 2025/1155][r1155] (OJ L, 3.11.2025) | Articles 11–16, 25 and 26; Annex IV, Tables 1 and 2; Annex V |
| [Implementing Decision (EU) 2026/2274][d2274] (OJ L, 14.10.2026) | Whole text |
| [SEC, File No. S7-2026-40][sec] | The SEC's page for the proposed rule: release and file numbers, issue date, comment deadline, summary |
| [NIST IR 8547][ir8547] (final, 27 October 2026) | §2.1.1, §3.2.2, §4.1.1 (Table 2) |
| [NIST, Post-Quantum Cryptography project page][nistpqc] | Whole page |
| [ISO, ISO/IEC 24970][iso24970] | Life-cycle stages (stored copy of 24 December 2026) |
| [ESMA, Supervisory Briefing on Algorithmic Trading in the EU][esma] (ESMA74-1505669079-10311, 26 February 2026) | Paragraphs 3, 7, 29, 31 and 43–50 (stored copy of 12 December 2026) |

Not read: the SEC release itself (Release No. 34-106950) and its Federal
Register notice; the Commission guidelines on Article 50 (OJ C,
C/2026/6005) beyond their publication data; the ISO/IEC 24970 text; any
corrigendum to Delegated Regulation (EU) 2025/1155.

## 2. Findings for this repository

### 2.1 CAT Rule 613 is the subject of a proposed rescission

On 20 November 2026 the SEC proposed to rescind Rule 613 of Regulation NMS
and to add a new Rule 17a-26, under which substantially the same information
would be recorded and reported to the Commission or its designee
(Release No. 34-106950, File No. S7-2026-40; comments due 25 January 2027).
It is a proposal. Rule 613 remains in force.

The specification names "CAT Rule 613" in §1.6 (normative), §2.2.1 and
§12.2. Nothing in those passages is wrong today. If a final rule is adopted
as proposed, they would name a rescinded rule. Recorded in the
[v1.2 known issues](../../spec/v1.2/README.md#known-issues-in-v12-informative);
the comment deadline is the next date to check.

### 2.2 EU business-clock synchronisation: the replacement text

The 21 November 2026 known-issues entry for §5.1.4 says the row "has not been
re-checked against the replacement text". The OJ text was read for this note:

- Article 25 repeals Delegated Regulation (EU) 2017/574 (RTS 25) with effect
  from 2 March 2026. Article 26 applies Articles 11–16 from the same date.
- Article 11 covers operators of trading venues and their members,
  participants or users, systematic internalisers, designated publishing
  entities (DPEs), approved publication arrangements (APAs) and consolidated
  tape providers (CTPs). RTS 25 covered trading venues and their members or
  participants.
- Annex IV, Table 1 (trading venues and systematic internalisers):
  gateway-to-gateway latency above 1 millisecond — maximum divergence from
  UTC 1 millisecond, granularity 1 millisecond or better; 1 millisecond or
  less — 100 microseconds, granularity 0.1 microseconds or better.
- Annex IV, Table 2 (members, participants or users): high-frequency
  algorithmic trading technique — 100 microseconds, granularity
  0.1 microseconds or better; voice trading, request-for-quote systems where
  the response requires human intervention or that do not allow algorithmic
  trading, and negotiated transactions — 1 second. The OJ HTML text has no
  row for any other trading activity. RTS 25, Table 2, had such a row
  (1 millisecond).
- Articles 14 and 15: DPEs, APAs and CTPs — 1 millisecond.
- Article 16: a system of traceability to UTC, documented, with the point at
  which the timestamp is applied identified, reviewed at least once a year.

[Delegated Regulation (EU) 2026/1763][r1763] (OJ L, 23.10.2026) amends
Delegated Regulation (EU) 2025/1155 as regards the input and output data of
the OTC derivatives consolidated tape. Whether it touches Articles 11–16 was
not checked; its title does not suggest so.

For this specification the consequence is small: §5.1.4 maps a regulation
name to `ClockSyncStatus` and states no accuracy figure. The row names a
repealed regulation, as already recorded. The figures matter more for VCP,
whose §8.1.2 example states them; see the matching note in `vcp-spec`.

### 2.3 "FN-DSA (FIPS 206, draft)"

§4.1.5, §6.1.2 and §12.1 cite "FIPS 206, draft". NIST has published FIPS 203,
204 and 205 (August 2024). Its project page says the Falcon signature
algorithm was selected for standardization and that the process is under way,
and NIST IR 8547 §2.1.1 (27 October 2026) says NIST is developing a FIPS for
a signature algorithm derived from FALCON. Neither source records a published
draft of FIPS 206. Secondary trackers dated December 2026 say that no initial
public draft has been released; the CSRC publication list was not searched
for this note.

"Draft" therefore reads as if a draft document can be consulted. The
identifier `FALCON512` and the EXPERIMENTAL status are unaffected. This also
answers the point left open in the
[working draft notes](../../proposals/next-revision-working-draft/README.md)
("Whether FIPS 206 has been published as a final standard was not checked").

### 2.4 ISO/IEC 24970 has passed the FDIS stage

§11.4 refers to "the relevant FDIS texts". The ISO page for ISO/IEC 24970
(AI system logging) shows stage 60.00, "International Standard under
publication", dated 24 October 2026, and no date for stage 60.60. The
standard is not yet published and its text has not been obtained. Once it is
published, "FDIS" will no longer describe it. No assessment under
VSO-GAP-SC42-001 has been made.

### 2.5 EU AI Act: three developments since the §12.2 row was last checked

The §12.2 row and its dated note were written against Regulation (EU)
2026/1744. Read against the OJ text, they are accurate. Three later or
adjacent facts are not recorded:

1. Article 1(7) of Regulation (EU) 2026/1744 inserts points (ba) and (bb)
   into Article 5(1) of Regulation (EU) 2024/1689, with new paragraphs 1a and
   1b. Under Article 113, third paragraph, point (a), as amended, they apply
   from 2 December 2026. They concern AI systems that generate or manipulate
   non-consensual intimate material of an identifiable person, or child
   sexual abuse material. They bear on CAP and its Safe Refusal Provenance
   extension; see the matching note in `cap-spec`.
2. Articles 12, 19, 26 and 73 of Regulation (EU) 2024/1689 are not among the
   43 points of Article 1. Article 72(3) is replaced: the Commission is to
   adopt guidance, including a template, on the post-market monitoring plan
   by 2 September 2027.
3. Implementing Decision (EU) 2026/2274 of 12 October 2026 publishes the
   reference of the first harmonised standard under the Act, EN 18286:2026
   (quality management system). No harmonised standard on record-keeping
   (Article 12) has been cited in the Official Journal. VAP is not a
   harmonised standard and carries no presumption of conformity.

### 2.6 ESMA supervisory briefing on algorithmic trading

The briefing is a convergence tool under Article 29(2) of the ESMA
Regulation. It is non-binding and is not subject to "comply or explain"
(paragraph 3). Points relevant to VAP-AT:

- Paragraph 43: the governance arrangements under Article 1 of RTS 6 will
  need to integrate AI Act requirements.
- Paragraph 46: AI-based algorithmic trading is currently outside the AI
  Act's high-risk use cases; the list is reviewed annually. Such a system may
  still fall under Article 50 where it is intended to interact directly with
  natural persons.
- Paragraphs 31 and 47: retraining or modifying a machine-learning component
  should trigger retesting; small recalibrations can add up to an untested
  material change.
- Paragraph 50: firms should be able to explain how AI affects their
  algorithms' decisions.

The briefing discusses no AI Act logging requirement. Added to the VAP-AT
programme page as context. It is not a source of VAP-AT criteria.

## 3. Checked, no change needed

- The dates in §12.2 and in the repository README for Regulation (EU)
  2026/1744 (2 December 2027; 2 August 2028) match Article 113, third
  paragraph, point (c), as amended.
- RFC 9943 and RFC 9942 exist as cited.
- `draft-kamimura-vap-framework-04` and `draft-kamimura-scitt-vcp-07` are the
  current revisions on the Datatracker. The other three drafts were not
  checked for this note.

## 4. Not verified

- The content of the SEC release beyond the SEC's summary page.
- Whether a draft of FIPS 206 exists on the CSRC publication list.
- Whether the Commission has adopted final guidelines on the classification
  of high-risk AI systems (Article 6(5)). A draft was published on
  19 May 2026; secondary sources dated 9 December 2026 describe it as not yet
  adopted.

[r1744]: https://eur-lex.europa.eu/eli/reg/2026/1744/oj
[r1155]: https://eur-lex.europa.eu/eli/reg_del/2025/1155/oj
[r1763]: https://eur-lex.europa.eu/eli/reg/2026/1763/oj
[d2274]: https://eur-lex.europa.eu/eli/dec_impl/2026/2274/oj
[sec]: https://www.sec.gov/rules-regulations/2026/11/s7-2026-40
[ir8547]: https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf
[nistpqc]: https://csrc.nist.gov/projects/post-quantum-cryptography
[iso24970]: https://www.iso.org/standard/88723.html
[esma]: https://www.esma.europa.eu/sites/default/files/2026-02/ESMA74-1505669079-10311_Supervisory_Briefing_on_Algorithmic_Trading_in_the_EU.pdf
