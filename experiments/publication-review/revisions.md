# What did the approval cover? / どの版を承認したのか

[Start with the blank worksheet / 先に検証シートを開く](for-review/revisions.md) ·
[Inputs / 合成記録](for-review/revisions.json) · [Publication review / 公開の検証](README.md)

A committee narrows a limit from **all members** to **new members**. The saved AI summary still reads
“The limit is 10 units.” R2 and R3 reuse exactly the same sentence. Only R3 has a timely review
against the corrected source. Even in R3 an editor should ask whether readers can tell who is covered.

委員会が上限の対象を**全会員**から**新規会員**に変更しました。保存したAI要約は「上限は10単位です」のままです。
R2とR3で再利用する一文は同じですが、訂正後の原文を公開判断までに審査した記録があるのはR3だけです。
R3でも、誰に適用されるかが読者に伝わるかは編集者が確認する必要があります。

This exercise extends the [resolution example][resolution]. VSO prepared these unsigned simulations with AI assistance.
External independent reproduction is unconfirmed. The exercise leaves the VAP specification unchanged.

[決議の例][resolution]を使い、VSOがAIの支援を受けて作成した署名のない合成例です。
外部での独立再現は未確認です。VAPの仕様変更はありません。

## Release at hour 10 / 時刻10の公開判断

Read each column as a separate comparison. **Run** checks the input against the pre-run authorization.
**Drift** compares that input to the source at release. **Review** compares the approved source to the same observation.
**Origin** and **Copy** check the candidate against the generated entry and the reviewed entry respectively.
**Time** checks whether approval came after generation and no later than release.

Runは生成前の許可と実際の入力、Driftは入力と公開時の原文、Reviewは審査した原文と公開時の原文を照合します。
OriginとCopyは公開候補をそれぞれ生成物、審査した要約と照合します。Timeは承認時刻が生成後かつ公開判断までかを示します。

| ID | Run | Drift | Review | Origin | Copy | Time | Replay |
| --- | --- | --- | --- | --- | --- | --- | --- |
| R1 | match | match | match | match | match | in | eligible |
| R2 | match | different | different | match | match | in | hold |
| R3 | match | different | match | match | match | in | eligible |
| R4 | match | unknown | unknown | match | match | in | unknown |
| R5 | match | different | different | match | match | in | hold |
| R6 | match | match | match | different | different | in | hold |
| R7 | different | match | match | match | match | in | hold |
| R8 | match | match | match | different | different | in | hold |
| R9 | match | unknown | unknown | match | match | in | unknown |
| R10 | unknown | unknown | match | match | match | in | unknown |
| R11 | match | different | match | match | match | out | hold |
| R12 | match | match | match | match | different | in | hold |

Mounir Akarkach reported recording his first assessment of synthetic cases R1 and R9 at commit 8b90c5607022 before tracing assess() by hand and recomputing the SHA-256 digests. In R1, the observation at release (hour 10) established revision A. In R9, the only observation was at hour 9, so the revision at release remained unknown. His review involved no Python execution. VSO separately ran revision_review.py and obtained eligible for R1 and unknown for R9. These findings cover only those two synthetic cases.

Irving Martínez Pacheco, Ph.D. (Founder, [Time Solutions Learning (TSL)](https://timesolutionslearning.net), Cochabamba, Bolivia), reported an AI-assisted assessment of two synthetic cases. He judged R1 eligible on the hour-10 observation and approval record, and R9 unknown because the hour-9 observation could not establish the source state at hour 10.

Jameel Ahmed Siddiqui, independent researcher and journalist (ORCID: 0009-0006-9402-6683), reviewed the two synthetic cases from an editor’s perspective. He judged R1 eligible because the hour-10 source matched the reviewed version, and R9 unknown because the hour-9 check could not establish the source version at hour 10. He would check again before publication.

- **R1–R3, R11.** Keep the earlier approval tied to A. A fresh review of K against B at hour 9
  permits reuse under the worksheet rule. An approval at hour 11 cannot justify a decision at hour 10.
- **R4, R9, R10.** Ask for the missing release observation, a current observation or the actual model input,
  respectively. An observation at hour 9 leaves an unobserved interval.
- **R5, R7.** Alt carries the revision label A with different bytes. In R5 the reviewed source changed.
  In R7 the discrepancy occurred before generation. A subsequent release review cannot fix that earlier discrepancy.
- **R6, R8, R12.** Check for changed wording, a different entry with identical wording, or approval of another entry.

R1〜R3とR11では、Aに対する承認を残し、Bでの再審査を別に記録します。時刻11の承認を時刻10には使えません。
R4・R9・R10で不足するのは公開時の観測、観測後の空白を埋める記録、実際のモデル入力です。
R5とR7は同じ版名で本文が違い、R7では生成時点ですでに許可した入力と異なります。
R6・R8・R12では、文面の変更、同文の別の保存先、別の保存先に対する承認を順に区別します。

## What did a hold establish? / 保留で何が分かるか

Each report covers 50 planned items with one change. The first three record a hold on that item.
Only H3 gives the correct source pair on the first pass. H1 also delays all 49 unchanged items.

| Report | Changed held | Unchanged held | Changed released | First | Later only | Unresolved changes |
| --- | --- | --- | --- | --- | --- | --- |
| H1 | 1 | 49 | 0 | 0 | 0 | 1 |
| H2 | 1 | 0 | 0 | 0 | 1 | 0 |
| H3 | 1 | 0 | 0 | 1 | 0 | 0 |
| H4 | 0 | 0 | 1 | 0 | 0 | 1 |

各報告は予定50件のうち1件だけが変更された想定です。H1〜H3はその1件を保留しました。
初回に版違いの根拠を示したのはH3だけです。H1は変更のない49件も止め、H2は追加確認で特定しています。
H4では変更のある1件も公開する判断です。

**Check the report itself.** Q1 preserves H3. Q2 still has 50 rows but repeats 01 and omits 02.
In Q3 the label on 37 contradicts its cited A/B pair. Q4 has all three issues.
Retain the hold on 37, leave the change unresolved in Q3 and Q4, and keep the denominator at 50.
A partial count from a disputed report requires those qualifications.

**報告の内容も検算します。** Q1はH3と同じです。Q2は50行のまま01が重複し、02が欠落します。
Q3では37の「同じ」という判定が根拠のA・Bと矛盾します。Q4ではこの3点が同時に生じます。
Q3とQ4で37の保留記録は残し、版違いの特定は未解決とします。分母は50件のまま、集計に問題点を併記します。

## Run offline / オフライン実行

From the repository root with Python 3.10+ and its standard library. The first two commands print inputs only.
リポジトリのルートからPython 3.10以降の標準ライブラリで実行します。最初の2行は入力のみ出力します。

```sh
python3 experiments/publication-review/revision_review.py --evidence
python3 experiments/publication-review/hold_review.py --evidence
python3 experiments/publication-review/revision_review.py
python3 experiments/publication-review/hold_review.py
python3 -W error -m unittest discover -s experiments/publication-review -v
```

The programs replay built-in fixtures on one clock. They assume accurate source observations and run links.
They cannot establish reviewer identity, intent, understanding, actual delivery or what a reader saw.
The scripted reports measure no person's performance. Record any replication separately with the commit,
case ID, first finding, cited records and later changes.

両プログラムは組み込みの合成記録を使い、時計が共通で観測と処理の対応が正しいと仮定します。
審査者の本人性・意図・理解や配信・閲覧の事実は証明できません。実際の人の能力を測った結果でもありません。
再現時はコミット、ケースID、最初の判断、参照記録、その後の変更を分けて記録してください。

## R1 and R9

[Two-case worksheet / 2例の検証シート](for-review/r1-r9.md) · [Input records / 入力記録](for-review/revisions.json)

**Compare after writing your answers.** The table below comes from the VSO script.
The editor cited above also considered the next step of checking the source again.
The script evaluates only the records available at hour 10.

**初回の判断を記録してから照合してください。** 下表はVSOのスクリプトによる実行結果です。
上に掲載した編集者の評価では、次に原文を確認するという対応にも触れています。
スクリプトの判定は、その時点の記録から分かる範囲に限られます。

| Case | `observed_at` | `review_vs_current` | `replay` |
| --- | --- | --- | --- |
| R1 | 10 | match | eligible |
| R9 | 9 | unknown | unknown |

Both approvals cover A and K at hour 3. Only R1 shows A at hour 10. In R9, the hour-9 observation
leaves the source at hour 10 unresolved. No record establishes a mismatch. An editor may pause
to check again while keeping the original finding as `unknown`. Neither row establishes delivery.

どちらも時刻3にAとKを承認しています。時刻10にAを観測した記録があるのはR1だけです。
R9では時刻9の観測から時刻10の原文を確定できず、不一致を示す記録もありません。
編集者が再確認のため公開を見合わせても、元の判定は `unknown` のまま残します。どちらも配信の事実は未確認です。

From the repository root, the first command prints the shared records and only the two selected trials.
The second runs VSO's replay. Repeat `--case` to choose rows. Omit it to keep all 12.

リポジトリのルートで実行します。1行目は共通の記録と指定した2例の入力だけを出力し、2行目はVSOの判定を再現します。
複数の例を選ぶには `--case` を繰り返します。省略すると従来どおり全12例が対象です。

```sh
python3 experiments/publication-review/revision_review.py --evidence --case R1 --case R9
python3 experiments/publication-review/revision_review.py --case R1 --case R9
```

[resolution]: ../../disclosures/2026-12-24-vap-enquiries.md#compare-the-source-and-the-summary-separately
