# Paper API -01: reporting-semantics contribution record

**Recorded:** 29 November 2026 (JST). **Status:** informative contribution record.

## Public acknowledgment

Appendix B of Vince Jones's [Paper API -01][paper-api] credits Tokachi Kamimura
with comments on reporting semantics: distinguishing evidence that is
unavailable, checks not performed, and checks that failed.

The cited revision is `draft-jones-outerprise-paper-api-01`, titled
*Paper API: Detached Binding of Printed Evidence to a Digital Source*.
This record uses the fixed revision published in the IETF archive.

## Related reporting distinctions

Section 5 of that revision separates:

- Signature verification, matching the source PDF digest, and issuer authority.
- Missing physical-copy evidence (`UNAVAILABLE`) from unresolved copy
  authenticity (`UNRESOLVED`).
- A skipped live-status check (`NOT_ASSESSED`) from unavailable evidence
  after an attempt (`UNAVAILABLE`) or failed response validation (`FAIL`);
  each leaves current status `UNKNOWN`.
- Acceptance-policy decisions from individual cryptographic findings;
  acceptance can be `WITHHELD` while successful checks remain recorded.

## Scope of this record

The acknowledged contribution concerns reporting semantics. This record does
not claim authorship of the draft, independent implementation testing,
execution of its test vectors, or an assessment of overall profile conformance.
It records public text; private correspondence is not reproduced.

Paper API is an individual Internet-Draft and work in progress. The
acknowledgment does not establish IETF adoption or endorsement of VAP.
This informative record introduces no VAP specification requirement.

[paper-api]: https://www.ietf.org/archive/id/draft-jones-outerprise-paper-api-01.txt
