# A signed refusal arrived. Did the edit happen?

**1 January 2027** · [日本語](#日本語) · [Try the worksheet first][sheet] · [Local replay](#local-replay)

An editor asks whether the publishing service committed a disputed change. The reporter signed
a statement that the gate refused the direct attempt. **Ask for the retry history.** The report
alone leaves open whether the retry committed. Even an empty history for the direct attempt
leaves that question open.

In [the earlier withdrawal exercise][withdrawal], the reviewer had a gate decision. Here the
starting point is one step further away. Reporter **S** says upstream gate **G** refused direct attempt
**D** under v2 for a text mismatch. We assume S signed the report. To find out what the service
itself did, look for the local check on D and the commit history of D and queued retry **R**.

## Read the columns separately

All observations refer to job `edit-8` and page `/demo/plan` through tick 60 unless indicated.
D and R are route findings. **Any write** answers the editor's question about a commit on
either route. The final two columns concern only the publishing service's local decision on D.

| ID | D | R | Any write / 確定あり | Used v2 / v2使用 | Text reason / 文面が理由 |
| --- | --- | --- | --- | --- | --- |
| first | unknown | unknown | unknown | unknown | unknown |
| X01 | no | yes | yes | yes | yes |
| X02 | no | no | no | yes | yes |
| X03 | no | unknown | unknown | yes | yes |
| X04 | no | no | no | unknown | unknown |
| X05 | no | no | no | no | yes |
| X06 | no | no | no | yes | no |
| X07 | no | no | no | yes | unknown |
| X08 | no | unknown | unknown | yes | yes |
| X09 | no | unknown | unknown | yes | yes |
| X10 | yes | unknown | yes | yes | yes |
| X11 | no | conflict | conflict | yes | yes |
| X12 | no | no | no | conflict | yes |

**What did the retry do?** X01–X03 differ only in the evidence for R. A commit at 58 settles
X01. X02 has two complete empty histories. In X03 the refusal reason is corroborated, yet we
still need R's history. In X08 request the missing final tick. In X09 request the target page
instead of the preview. Even X02 leaves later writes and what readers saw open.

**Why was D refused?** X04 lists v2 as installed. X05 adds the actual decision trace and it
names v1. Both versions can refuse a text mismatch. In X06 v2 ran but a page lock caused the
refusal. X07 omits the reason. Copying G's reason into the service record would conceal that gap.

**Which records disagree?** In X10 D committed despite the local refusal. Keep both events
and investigate how the write occurred. In X11 the history claims both a commit at 58 and
no commits through 60 on R. Preserve both records and request a reconciled history. In X12
two traces agree on the reason and disagree on the rule version. Flag the version alone.

For a review, record the signer, the source of each assertion, the version and reason actually
recorded at the decision, and the operation, attempt, destination and interval observed at
the writer. A second copy of the gate report adds no observation of the writer.

## Count a correction separately

The [handoff exercise][handoff] counts an initial `unknown` and two kinds of follow-up.
For this exercise, read the **same report** again before seeing any answers or new evidence.
Then consider X01, X02 and X03 separately. Score only **Any write**. These eight planned slots
are invented. A dash means an unanswered question. No participant data enter this calculation.

| Slot | First | Reread | X01 | X02 | X03 |
| --- | --- | --- | --- | --- | --- |
| A | unknown | unknown | yes | no | unknown |
| B | unknown | unknown | yes | no | no |
| C | unknown | unknown | yes | — | unknown |
| D | no | no | yes | no | unknown |
| E | yes | unknown | yes | no | yes |
| F | conflict | no | yes | no | unknown |
| G | — | unknown | yes | no | unknown |
| H | — | — | — | — | — |

- **3/8** initially recognized insufficient evidence (A, B, C). Of those, **2/3** resolved
  both X01 and X02 (A, B) and **2/3** kept X03 open (A, C). Only A did both. The first
  answer and all three supplements were correct in **1/8** planned slots. This measure
  uses the original answer even if it changed on rereading.
- Of the three initial errors (D, E, F), **1/3** changed to the correct answer on rereading
  (E). **2/3** answered all three supplements correctly (D, F). In this example the two
  groups have no overlap. A correct response to new evidence cannot tell us whether
  someone would correct an earlier judgment on the original evidence alone.
- Two first answers are missing (G, H). Three slots are missing at least one of the five
  answers (C, G, H). G's later answers establish neither initial success nor correction.

Fix the planned slots before reviewing. Keep original answers, later changes and cited reasons
separate. Score each slot once. Resolve inconsistent duplicates before scoring. Use `n/a` for
an empty denominator. For comparisons, keep answers recorded before seeing the key separate
from those recorded after exposure or with uncertain exposure. The script scores one group
at a time and cannot check prior access or grade explanations.

## Local replay

Run from the repository root with Python 3.10+ and its standard library. Save both readings of the
original report before opening the second packet. The last three commands reveal findings.

```sh
python3 experiments/publication-review/refusal_review.py --first
python3 experiments/publication-review/refusal_review.py --evidence
python3 experiments/publication-review/refusal_review.py
python3 experiments/publication-review/refusal_review.py --scores
python3 -m unittest discover -s experiments/publication-review -p 'test_refusal*.py' -v
```

VeritasChain Standards Organization (VSO) prepared this exercise with AI assistance.
**The twelve alternatives and the example scores are VSO's local results on synthetic inputs.
Independent external reproduction is unconfirmed.** The [model][code] assumes the two routes,
one clock, records bound to one job and the stated scope of each [observation][data].
It checks no signatures, live controls, reader delivery or actual participants.
This exercise changes no Verifiable AI Provenance Framework (VAP) requirements.

## 日本語

**署名付きの拒否報告が届いても、再試行の記録を確認する必要があります。**
報告者Sは「上流ゲートGがv2に基づき文面不一致で直接要求Dを拒否した」と記して署名したと仮定します。
公開サービス自身が何を根拠に判断したかはDの判定記録で、実際に書き込まれたかはDと再試行Rの確定履歴で調べます。

[日英シート][sheet]で初回の判断と同じ資料を読み直したときの判断を保存し、
追加資料を一つずつ検討してから[結果表](#read-the-columns-separately)
をご覧ください。対象はジョブ `edit-8` による `/demo/plan` への時刻60までの書き込みです。

- **X01〜X03** はRの記録だけが異なります。X01は時刻58にRで確定、X02は両経路の全履歴に確定なし、
  X03はRの記録がなく不明です。X08では時刻60の記録、X09では対象ページの履歴を求めます。
  X02でも時刻60より後の実行や読者が見た内容は分かりません。
- **X04〜X07** では配備と使用を区別します。X04はv2の配備記録だけです。X05はv2が配備されていても
  判定に使ったのはv1です。X06はv2でページロックを理由に拒否しました。X07の理由欄は欠落しており、
  ゲートの報告から補うと、確認できていない点が隠れます。
- **X10** はDを拒否した記録とDでの確定記録が両方あります。経緯を調べます。**X11** はRで時刻58に
  確定した記録と時刻60まで確定なしの履歴が矛盾します。両方を保存して照合を求めます。**X12** は
  拒否理由が一致し、使用した版だけが食い違います。

実務では、署名者、報告内容の情報源、実際の判定に使った版と理由、書き込み側で観測した操作・試行・
対象・期間を分けて記録します。ゲート報告の写しが増えても、書き込み側の観測は増えません。

### 初回の誤答とその後の訂正

[架空の回答表](#count-a-correction-separately)で、書き込みの有無だけを採点します。予定8件のうち
初回に根拠不足を認識したのはA・B・Cの **3/8**。そのうちX01とX02の両方が正解なのはA・Bの **2/3**、
X03を保留できたのはA・Cの **2/3**。初回と追加3問のすべてに正答したのはAだけで、
全体では **1/8** です。読み直しで回答が変わっても、この集計には初回の回答を使います。

初回に誤答したD・E・Fのうち、解答も追加資料も見ずに同じ報告を読み直して正答に変えたのはEの **1/3**、
追加3問にすべて正答したのはD・Fの **2/3** です。この例では該当する枠が一つも重なりません。
新しい証拠に正しく反応できても、元の資料だけで誤答を訂正できたかどうかは分かりません。

初回未回答はG・Hの2件、5問のいずれかが未回答なのはC・G・Hの3件です。Gの後続回答から初回の
正答や訂正を認定することはできません。

予定件数を先に固定し、初回回答・修正・根拠を別々に残します。同じ枠の重複回答は一度だけ数え、同一枠で内容が
異なる場合は照合します。分母がゼロなら `n/a` とします。解答を見る前・見た後・不明の各群を分けて
集計します。プログラムは1群ずつ集計し、事前閲覧の有無や説明の妥当性は判定しません。

[実行手順](#local-replay)はPython標準ライブラリのみを使います。VeritasChain Standards Organization（VSO）が
AIを補助に用いて作成しました。**合成12例と架空の集計例はVSO側のローカル実行結果で、
外部の独立再現は未確認です。** 経路が二つ、時計が共通、ジョブとの対応と観測範囲が既知であると
仮定しています。署名、実環境の制御、読者への配信、実際の参加者の成績は検証していません。VAPの仕様変更はありません。

[sheet]: ../experiments/publication-review/for-review/refusals.md
[data]: ../experiments/publication-review/for-review/refusals.json
[code]: ../experiments/publication-review/refusal_review.py
[withdrawal]: 2026-12-29-vap-withdrawal-review.md#how-far-does-a-refusal-reach
[handoff]: 2026-12-31-vap-handoff.md#score-both-a-change-and-a-justified-hold
