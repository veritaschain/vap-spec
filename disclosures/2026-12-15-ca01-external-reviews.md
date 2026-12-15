# External reviews of LTEP-CA01 and the implementation-status disclosure

**15 December 2026, 18:00 JST (09:00 UTC)** · First-party record by
VeritasChain Standards Organization (VSO), operated by VeritasChain Co., Ltd.
Prepared with AI assistance. [日本語](#日本語)

The [LTEP-CA01 instructions](../experiments/ltep/ca01/README.md) record four
contributions that they describe as external: one standalone verifier and three
case reviews. **None of them changes VSO's published counts**, which remain zero
external implementations and zero Evidence Packs accepted in a proceeding.
VSO reports **no count** of independent verifications or reproductions, because
the disclosures that the [proposed counting criteria](2026-10-24-counting-criteria.md)
attach to such a count are not recorded for these contributions.

## What the repository records

| Contribution | Recorded in | Reported by the contributor | Done by VSO |
| --- | --- | --- | --- |
| Standalone Python verifier `ca01-reference/0.1.0`, Bruno Baumgartner (DigiEmu) | [#106](https://github.com/veritaschain/vap-spec/pull/106), [#107](https://github.com/veritaschain/vap-spec/pull/107) | Seven output lines for the 6 December 2026 input | Ran the unchanged verifier twice in its own environment. Both runs matched the seven lines |
| Case review, Fabio Baruch | [#108](https://github.com/veritaschain/vap-spec/pull/108) | Eight signatures and nine digest references verified. Linked records do not establish enforcement | Reproduced those checks. Did not test the proposed controls |
| Case review, Ruslan Savko (RS AI Factory) | [#114](https://github.com/veritaschain/vap-spec/pull/114) | Eight signatures and nine digest references verified. Nine alterations detected | Reconstructed the tests. Did not run his software or his original test files |
| Case review, William Holidi Hartono (personal capacity) | [#114](https://github.com/veritaschain/vap-spec/pull/114) | Insufficient evidence that approval preceded deployment. Four SHA-256 digests | Matched the four digests |

Every result concerns one synthetic case with test keys and simulated dates.

## How the proposed criteria apply

The criteria were proposed for pre-registration on 24 October 2026 and have not
been adopted. This note applies them as proposed.

### §1 External implementation: not counted

§1 counts an organisation other than VeritasChain Co., Ltd. and VSO that operates
an implementation of VAP or a VAP profile in its own environment, signs events
with keys it controls and anchors them as its conformance level requires.
It excludes synthetic test fixtures.

CA01 is a synthetic fixture that VSO prepared. Its keys are test keys stipulated in the case file.
Long-Term Evidence Preservation (LTEP) is unadopted research. It is not part of
VAP v1.2 and is not a registered profile. A program that checks the signatures
and digests of this one file does not operate VAP with its own keys and anchoring.
**The count of external implementations stays at zero.**

### §3 Evidence Pack accepted in a proceeding: unchanged

No Evidence Pack and no proceeding are involved. **The count stays at zero.**

### §2 Independent verification or reproduction: no count reported

§2 counts a party that checks evidence or reproduces a published result from the
public material, without the producer explaining or adjusting the run, and that
records the result itself. It requires four factors to be disclosed with the result.

| §2 requirement | What this repository records for the four contributions |
| --- | --- |
| Involvement in building or running what is under test | VSO prepared the case, its keys and the Node.js checker. Whether a contributor took part in that preparation is not stated |
| Control of the environment | The contributors' own runs are described from their reports. VSO did not observe them. VSO's re-runs took place in VSO's environment and are first-party |
| Ability to change or approve the conclusion | VSO wrote the published summaries. Whether each contributor reviewed that wording is not recorded |
| Financial or contractual relationships | Not recorded |
| No explanation or adjustment by the producer | Not recorded. The correspondence before each review is not documented here |
| The party records the result itself | The contributors' own records are neither linked nor reproduced here |

Until these points are recorded for a contribution, VSO does not count it under §2.
In VSO's materials, "external review" says who reported a result. It makes no claim
of independence in the sense of §2.

If a contribution is counted later, the count will cover what that contributor
checked: the byte checks and the reading of this one synthetic case. It will not
extend to VAP v1.2, to the [research reproduction kit](../research-distribution/2026-10-24/),
or to VSO's own 43 tests of CA01 in five suites, each of which states that
independent reproduction is unconfirmed
([results](../experiments/ltep/ca01/first-party-results.md)).

## What a §2 count would need

1. A dated decision by VSO to adopt the counting criteria.
2. For each contribution, the four factors above, stated by or confirmed with the contributor.
3. The contributor's own record of the result, linked or reproduced with consent.
4. A statement of what VSO supplied or explained before the review.

## A limit on VSO's re-run of the standalone verifier

VSO's re-run of `ca01-reference/0.1.0` used Python 3.13.5 and `cryptography` 46.0.4.
On 7 December 2026 this repository moved its own LTEP instructions and CI from
46.0.4 to 50.0.2 after recording seven advisories listed for 46.0.4
([maintenance note](../experiments/ltep/dependency-update-2026-12-07.md)).

This repository records no repeat of the re-run with 50.0.2, and no analysis of
whether any of those advisories can be reached through the verifier's checks.
The verifier is not distributed here. The limit concerns VSO's re-run.
It does not concern the result that the contributor reported from his own run.

The [Node.js checker](../experiments/ltep/ca01/verify.mjs) uses built-in modules
only and reports the same totals: eight Ed25519 signatures and nine SHA-256 fields.
[VSO's CI](https://github.com/veritaschain/vap-spec/actions/runs/49501662154)
ran it on `main` at `a83eeaa`.

## What this note leaves unchanged

The specification, the published counts, the counting criteria, the CA01 case,
its tests and the review summaries are unchanged. This note assesses none of the
reviews on their merits and adopts nothing.

---

## 日本語

**2026年12月15日 18時00分（日本時間）時点**。VeritasChain株式会社が運営する
VeritasChain Standards Organization（VSO）による第一者の記録。AIの支援を受けて作成した。

[LTEP-CA01の手順書](../experiments/ltep/ca01/README.md)は、外部からの寄与を4件記録している。
単体で動くPython検証器1件と、事例レビュー3件である。**いずれも公表済みの件数を変えない。**
外部実装は0件、手続で受理されたEvidence Packは0件のままである。
独立した検証・再現の件数は公表していない。[集計基準案](2026-10-24-counting-criteria.md)が
その集計に求める開示が、この4件について記録されていないためである。

### 記録されている内容

| 寄与 | 記録 | 寄与者の報告 | VSOが行ったこと |
| --- | --- | --- | --- |
| 単体で動くPython検証器 `ca01-reference/0.1.0`（Bruno Baumgartner、DigiEmu） | [#106](https://github.com/veritaschain/vap-spec/pull/106)、[#107](https://github.com/veritaschain/vap-spec/pull/107) | 12月6日版の入力に対する出力7行 | 検証器を変更せず自社環境で2回実行し、7行とも一致 |
| 事例レビュー（Fabio Baruch） | [#108](https://github.com/veritaschain/vap-spec/pull/108) | 署名8件とハッシュ参照9件を検証。記録のつながりだけでは強制を確認できない | 同じ検査を再現。提案された統制は試験していない |
| 事例レビュー（Ruslan Savko、RS AI Factory） | [#114](https://github.com/veritaschain/vap-spec/pull/114) | 署名8件とハッシュ参照9件を検証。改変9件を検出 | 試験を再構成して同じ結果を得た。本人のソフトウェアと元の試験ファイルは実行していない |
| 事例レビュー（William Holidi Hartono、個人の立場） | [#114](https://github.com/veritaschain/vap-spec/pull/114) | 承認がデプロイに先行したと確認するには証拠が足りない。SHA-256ハッシュ値4件 | 4件のハッシュ値が一致することを確認 |

結果はすべて、試験用の鍵と架空の日時を使った合成事例1件に関するものである。

### 集計基準案の当てはめ

集計基準は2026年10月24日に事前登録の案として公表したもので、採択していない。
ここでは案のまま当てはめる。

**第1項 外部実装：数えない。** 第1項が数えるのは、VeritasChain株式会社とVSO以外の組織が、
VAPまたはVAPプロファイルの実装を自らの環境で運用し、自ら管理する鍵で署名し、
適合レベルが求めるとおりにアンカーしている場合である。合成の試験データは対象外としている。
CA01はVSOが用意した合成データで、鍵は事例ファイルが定める試験用の鍵である。LTEPは未採択の研究で、
VAP v1.2の一部でも登録済みプロファイルでもない。**外部実装は0件のままである。**

**第3項 手続で受理されたEvidence Pack：変更なし。** Evidence Packも手続も関係しない。**0件のままである。**

**第2項 独立した検証・再現：件数を公表しない。** 第2項は、作成者の説明や調整を受けずに
公開資料だけで証拠を検査または結果を再現し、その結果を自ら記録した場合を数える。
あわせて4つの要素の開示を求めている。

| 第2項の要件 | この4件についてリポジトリが記録していること |
| --- | --- |
| 検査対象の構築・実行への関与 | 事例、鍵、Node.jsの検査プログラムはVSOが用意した。寄与者がその準備に関わったかどうかは書かれていない |
| 環境の管理 | 寄与者自身の実行は本人の報告にもとづく記述で、VSOは立ち会っていない。VSOによる再実行はVSOの環境で行った第一者の確認である |
| 結論を変更・承認する権限 | 公開している要約はVSOが書いた。各寄与者がその文面を確認したかどうかは記録がない |
| 金銭・契約関係 | 記録がない |
| 作成者による説明・調整がないこと | 記録がない。各レビューの前のやり取りはここに残していない |
| 当事者が結果を自ら記録していること | 寄与者自身の記録へのリンクも転載もない |

これらが記録されるまで、VSOはどの寄与も第2項の件数に数えない。VSOの資料にある
「外部レビュー」は、結果を報告したのが誰かを示す言葉で、第2項の意味での独立性を主張するものではない。

今後いずれかを数える場合も、対象はその寄与者が確認した範囲、つまりこの合成事例1件の
バイト単位の検査と読み取りに限る。VAP v1.2、[研究用の再現キット](../research-distribution/2026-10-24/)、
VSO自身によるCA01の試験43件（5スイート。いずれも独立した再現は未確認と明記している。
[結果](../experiments/ltep/ca01/first-party-results.md)）には及ばない。

### 第2項で数えるために要るもの

1. VSOが集計基準を採択したという日付つきの決定。
2. 寄与ごとの上記4要素。本人が述べたもの、または本人に確認したもの。
3. 寄与者自身による結果の記録。同意を得たうえでのリンクまたは転載。
4. レビューの前にVSOが何を渡し、何を説明したかの記述。

### 単体検証器の再実行に関する留保

VSOによる `ca01-reference/0.1.0` の再実行は、Python 3.13.5 と `cryptography` 46.0.4 で行った。
このリポジトリは2026年12月7日に、46.0.4について公表されていた勧告7件を記録したうえで、
LTEPの手順とCIを46.0.4から50.0.2へ移している（[保守メモ](../experiments/ltep/dependency-update-2026-12-07.md)）。

50.0.2での再実行の記録はなく、それらの勧告が検証器の検査に影響するかどうかの分析もない。
検証器そのものはこのリポジトリで配布していない。この留保はVSOの再実行に関するもので、
寄与者が自身の実行から報告した結果に関するものではない。

[Node.jsの検査プログラム](../experiments/ltep/ca01/verify.mjs)は組み込みモジュールだけを使い、
同じ合計（Ed25519署名8件、SHA-256の欄9件）を報告する。
[VSOのCI](https://github.com/veritaschain/vap-spec/actions/runs/49501662154)は
`main` の `a83eeaa` でこれを実行した。

### この記録が変えないもの

仕様、公表済みの件数、集計基準、CA01の事例と試験、レビューの要約は変えていない。
各レビューの内容の当否は評価しておらず、何も採択していない。
