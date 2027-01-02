# First assessment & reassessment / 初回判断・再評価

**Synthetic only • 30 December 2026**

Keep your own completed assessment private unless you choose to share it. Before viewing the expected answers, choose a case ID and compare its records as of the specified review cutoff; fill in one row per claim.

期待値を見る前に、対象ケースのレビュー基準時点に存在・取得されていた記録を確認し、主張ごとに初回判断を記録する。後続評価は別欄に追記する。

| Field / 項目 | First finding / 初回 | Reassessment / 再評価 |
|---|---|---|
| Case ID, fixture version, claim ID / ケース・版・主張 | | |
| Work interval and review cutoff / 工事期間・レビュー基準時 | | |
| Practitioner, licence ID/class / 人物・免許番号・区分 | | |
| Project, building, consent, work package / 工事・建物・建築同意・工程 | | |
| Source ID, issuer, version, issue/retrieval time / 出典・発行元・版・発行/取得日時 | | |
| Exact supporting or contrary field / 支持・反対の該当項目 | | |
| Mismatch or missing evidence / 不一致・不足証拠 | | |
| Finding and remaining uncertainty / 判定・残る不確実性 | | |
| What changed and when? / 何がいつ変わったか | — | |
| Does later evidence establish earlier AI access? / 後続証拠は初回AI参照を証明するか | | |

## Expected findings / 期待値（初回判断後に照合）

| Case ID | Scenario / 事例 | Licence | Supervision | Test |
|---|---|---|---|---|
| VAP-NZ-LBP-01 | 資格と当該工事・区画・工程に一致するRoW / Licence and exactly matched RoW | SUPPORTED | SUPPORTED | PASS |
| VAP-NZ-LBP-02 | 免許登録のみ、RoW未取得 / Register only; RoW unavailable | SUPPORTED | UNRESOLVED | PASS |
| VAP-NZ-LBP-03 | RoWの工事IDが異なる / Different project ID | SUPPORTED | UNRESOLVED | PASS |
| VAP-NZ-LBP-04 | 同一工事だが別棟 / Same project, different building | SUPPORTED | UNRESOLVED | PASS |
| VAP-NZ-LBP-05 | 同じ建物でも別の建築同意番号 / Different consent ID | SUPPORTED | UNRESOLVED | PASS |
| VAP-NZ-LBP-06 | 同一現場の別工程 / Different work package at same building | SUPPORTED | UNRESOLVED | PASS |
| VAP-NZ-LBP-07 | 別人のRoW / RoW of another practitioner | SUPPORTED | UNRESOLVED | PASS |
| VAP-NZ-LBP-08 | 施工したとの記録のみ / Carried out, not an affirmative supervision statement | SUPPORTED | UNRESOLVED | PASS |
| VAP-NZ-LBP-09 | 作成者の帰属未確認 / RoW attribution not established | SUPPORTED | UNRESOLVED | PASS |
| VAP-NZ-LBP-10 | 後日入手RoW・初回判定 / Later retrieved RoW, original assessment | SUPPORTED | UNRESOLVED | PASS |
| VAP-NZ-LBP-11 | 後日入手RoW・再評価 / Same later RoW, later reassessment | SUPPORTED | SUPPORTED | PASS |
| VAP-NZ-LBP-12 | RoWは一致、免許履歴未取得 / Matching RoW, no licence history | UNRESOLVED | SUPPORTED | PASS |
| VAP-NZ-LBP-13 | 当時の免許非有効が明記、RoWは一致 / Explicit inactive historical licence; matched RoW | CONTRADICTED | SUPPORTED | PASS |
| VAP-NZ-LBP-14 | 現時点の台帳しかない / Register does not cover claimed work interval | UNRESOLVED | SUPPORTED | PASS |
| VAP-NZ-LBP-15 | 免許種別が違う、RoW一致 / Unmatched licence class; matched RoW | UNRESOLVED | SUPPORTED | PASS |
| VAP-NZ-LBP-16 | RoWと監督否定の明示記録が競合 / Conflicting RoW and explicit project statement | SUPPORTED | CONFLICT | PASS |
| VAP-NZ-LBP-17 | 当該監督の明示的否定のみ / Explicit project-specific denial only | SUPPORTED | CONTRADICTED | PASS |
| VAP-NZ-LBP-18 | 工程期間の一部しかカバーしない / RoW covers only part of claimed interval | SUPPORTED | UNRESOLVED | PASS |
| VAP-NZ-LBP-19 | RoW改変・保存ハッシュ不一致 / Modified RoW with stale digest | SUPPORTED | UNRESOLVED | PASS |
| VAP-NZ-LBP-20 | 登録番号不一致・同一人物 / Wrong licence ID; matched RoW | UNRESOLVED | SUPPORTED | PASS |
| VAP-NZ-LBP-21 | 出典版の欠落 / Missing version provenance on RoW | SUPPORTED | UNRESOLVED | PASS |
| VAP-NZ-LBP-22 | 同一RoW版の重複 / Duplicate record identity/version | REJECT INPUT | REJECT INPUT | PASS |
| VAP-NZ-LBP-23 | 申請書に予定監督者として記載 / Named as proposed supervisor in consent application | SUPPORTED | UNRESOLVED | PASS |
| VAP-NZ-LBP-24 | 完成証明書のみ・個別監督の記載なし / Completion certificate with no specific supervision assertion | SUPPORTED | UNRESOLVED | PASS |

Cases 10/11 use the same later-obtained RoW at different review cutoffs. Keep both assessments. Case 22 deliberately repeats a record ID/version and must be rejected, not treated as two observations.

10/11は同一の後日入手RoWについて基準時点を変えた比較。22は同じ記録ID/版の重複で、二つの観測として加算せず入力を拒否する。

No finding implies legal compliance or a VAP conformance claim. / 法的適合性・VAP適合性を示す試験ではない。
