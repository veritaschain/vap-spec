# VAP NZ-LBP · claim/evidence synthetic review kit v0.1
**2026-12-30 JST · Synthetic review / 合成検証**

本キットは VAP v1.2.0 Draft 3 の照会に関連する、VSOによる独立した合成演習案である。MBIE、LBP Board、ほかの照会先による正式評価・支持・採用・適合認証ではない。実在の建物、施工者、免許番号、RoWは使用していない。実際の法令適合性・施工品質・監督の適切性や法的責任を判定しない。

## Files / ファイル
- `cases.json`: 24 synthetic cases, fixed inputs, two independent claims, expected findings & exclusion reasons.
- `verify.py`: standard-library-only offline reference checker; no internet or personal data.
- `generate_cases.py`: deterministic fixture generation.
- `test_verify.py`: independent regression controls and fixture determinism checks.
- `worksheet.md`: bilingual first-assessment/follow-up worksheet and case matrix.
- `REVIEW.md`: pinned comparisons and local regression results.
- [Bilingual disclosure supplement](../../disclosures/2026-12-30-vap-lbp-row-evidence.md): technical exercise, enquiry-cohort separation, source limitations.

## Run / 実行
Python 3.12.16で確認した。標準ライブラリのみ。

```sh
cd experiments/lbp-row-review
python3 -W error -m unittest -v
python3 -W error verify.py cases.json
# Optional evidence output outside the repository:
python3 verify.py cases.json --output /tmp/lbp-row-review-results.json
```

任意で `python3 generate_cases.py` により合成入力を再生成できる。採点は期待値と2判定＋指定除外理由を比較し、失敗時に非ゼロ終了コードを返す。

## Two claims / 独立した二つの主張
- **C-LIC**: the identified practitioner held the specifically identified licence/class during the specified work interval, as supported by the supplied historical register record. This is not a finding of legal eligibility for all work.
- **C-SUP**: a specifically attributed project record identifies that practitioner as having supervised the exact work package during that interval. This is documentary support for involvement, not independent proof of the physical acts or adequate supervision.

**C-LIC and C-SUP must not be inferred from each other.** A matching RoW may document supervision even if licensing is unresolved or expressly inactive in the fixture; this does not establish lawful supervision. A register alone does not establish actual involvement. Unavailable RoW does not establish non-supervision, non-issuance or violation; a nonmatching RoW cannot be imported from another project, building, consent, practitioner or task.

**C-LIC** は、対象期間に対象者・免許番号・免許区分について合成台帳が支持する内容。**C-SUP** は、対象工事に結び付いた帰属確認済みの記録上、同じ者による当該工程の監督が記載されているか。両方を別々に判定する。監督実績の記載と合法性・適切性・現実の施工行為は同じものではない。

| Finding | Meaning |
|---|---|
| SUPPORTED | In-scope, available evidence supports the claim, with no included explicit contrary assertion. / 提供された対象内の記録が支持する。 |
| UNRESOLVED | Missing, incomplete, mismatched, temporally unavailable, or insufficient evidence; no affirmative or explicit contrary finding established. / 証拠不足・対象不一致などで未確定。 |
| CONTRADICTED | A specifically matched record explicitly denies the claim and no supporting record is present. / 対象が一致する明示的な反対記録がある。 |
| CONFLICT | Supporting and explicitly contrary records coexist; do not choose by newest timestamp alone. / 対象が一致する支持と反対記録が競合。 |
| Input error | Malformed case or duplicate record identity/version triggers rejection. / 不正な入力を判定しない。 |

These tokens are exercise-specific; they are not VAP normative conformance verdicts.

## Model boundary / モデルの境界
- A fictional, consented construction project and a defined work package are assumed. Not a general NZ eligibility/consent engine; exemptions, class overlaps, conditions, amendments, and real-world evidence authentication require separate analysis.
- The register fixture explicitly supplies historical interval/status; a current snapshot with no history is insufficient for a historical claim. A missing or different class is insufficient, not proof the class was absent from all records.
- The structured RoW fixture models an attributed record with role, project, building, consent, work package and covered interval; it is not an official RoW form or a claim that each synthetic field is required by NZ law. Explicit negative assertions are modeled as a separate project statement, not invented as standard RoW fields.
- `record_attributed` is synthetic test input, not a real signature or source-authentication verification. SHA-256 is calculated over a canonical synthetic envelope (sorted keys, UTF-8 JSON, no whitespace, excluding sha256); detects the supplied stale digest case. No key authentication, trustworthy anchor, receipt, independent observation, comprehensive collection or VAP cryptographic conformance is claimed.
- Issuance, retrieval, work dates and review cutoff are distinct. The later result in cases 10/11 does not prove the AI had the record at the first cutoff. No automatic supersession of conflicting records.
- No deployment, certification or real legal assessment. Participant assessments remain private unless separately agreed.

## Source linkage
See the [bilingual disclosure supplement](../../disclosures/2026-12-30-vap-lbp-row-evidence.md) for the general MBIE guidance and cohort accounting. No private correspondence or real records are included. Guidance: [LBP licence classes](https://www.building.govt.nz/projects-and-consents/planning-a-successful-build/scope-and-design/choosing-the-right-people-for-your-type-of-building-work/use-licensed-professionals-for-restricted-building-work/restricted-building-work/lbp-licence-classes), [Carrying out restricted building work](https://www.building.govt.nz/projects-and-consents/planning-a-successful-build/scope-and-design/choosing-the-right-people-for-your-type-of-building-work/use-licensed-professionals-for-restricted-building-work/restricted-building-work/carrying-out-restricted-building-work), [Records of Work](https://www.lbp.govt.nz/for-lbps/skills-maintenance/codewords/records-of-work/), [Supervision](https://www.lbp.govt.nz/for-lbps/supervision/).
The public pages were consulted on 30 December 2026 JST; they may change. The synthetic inputs and exercise conventions do not derive real project facts from them.
