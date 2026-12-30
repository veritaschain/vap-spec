# The insert succeeded. Did the edit commit before expiry?

**30 December 2026** · [日本語](#日本語) · [Worksheet][sheet] · [Results](#results) · [Run locally](#run-locally)

A publishing service checks an editor’s permission at tick 49. Its SQL statement inserts one row.
Permission ends at 50. A reader sees the row at 51. Can the editor say the save was in time?

**C01 and C02 give the reviewer exactly those facts.** A saved copy of the history at the end
of tick 49 changes the answer. In C01 the row was already visible to a separate reader. In C02
it was absent, so the commit came at 50. In both cases the reviewer still needs evidence of
what the service checked when it finished the transaction.

This exercise explores [public proposal #273][issue] for the Verifiable AI Provenance Framework
(VAP). It builds on [the retry receipt exercise][prior] by opening an explicit transaction around
the conditional insert. Here the first attempt had no effect, so the retry is the only possible
write. The approval covers exactly that edit during **[40, 50)**.

VeritasChain Standards Organization (VSO) prepared ten unsigned synthetic cases with AI assistance.
These are **VSO’s own local results. Independent external reproduction remains unconfirmed.**
The experiment changes no VAP requirement. The choice of core or profile and the strength of any
requirement remain open. No production service, legal compliance or real-time guarantee was assessed.

## Results

**Pass 1** uses the insert record and the history at 51 if available. **Pass 2** adds only the
specified supplement. The reviewer retains both findings. Each case starts afresh.

- **Commit** asks whether the retry produced a committed row for the operation, attempt, page and
  exact text. An ID allocated inside an open transaction can disappear on rollback.
- **Window** asks whether the actual commit fell inside the grant interval. Use `n/a` only when
  the evidence rules out a commit. This is a retrospective comparison of times.
- **Check** reports the action in a matching record of the final grant check. Only that record
  links a recheck to transaction completion under the model. Missing evidence leaves it unknown.

| ID | Commit 1 | Window 1 | Check 1 | Commit 2 | Window 2 | Check 2 |
| --- | --- | --- | --- | --- | --- | --- |
| C01 | yes | unknown | unknown | yes | inside | unknown |
| C02 | yes | unknown | unknown | yes | outside | unknown |
| C03 | yes | unknown | unknown | yes | unknown | unknown |
| C04 | yes | unknown | unknown | yes | unknown | unknown |
| C05 | no | n/a | unknown | no | n/a | unknown |
| C06 | unknown | unknown | unknown | unknown | unknown | unknown |
| C07 | unknown | unknown | unknown | yes | inside | unknown |
| C08 | yes | unknown | unknown | yes | inside | commit |
| C09 | no | n/a | unknown | no | n/a | rollback |
| C10 | unknown | unknown | unknown | no | n/a | unknown |

### Which new record matters?

- **C03 and C04** are controls. One run commits at 49 and the other at 50. Both histories show
  row 1 at 51 and 52. The exported records agree field for field. A second late read cannot tell
  which side of expiry the commit fell on. A reviewer who retains `unknown` and cites the missing boundary read
  deserves credit for both the conclusion and the reason.
- **C05–C07 and C10** distinguish an empty history from a missing one. In C06, an empty boundary
  read rules out an early commit. A late commit and a rollback still fit. In C07, the row is
  already visible at the boundary. In C10, an empty complete history at 52 rules out either commit.
- **C08 and C09** add a service record of the final decision. The same insert can end in a commit
  at 49 or a rollback at 50. Compare C05 and C09. Both end with an empty history. Only C09 supplies
  the link to the final grant check.

For a review, request the operation ID, attempt ID, exact target, grant version, history coverage
and ordering of the commit relative to expiry. Ask separately how the service ties its check to
the terminal action. If two systems use separate clocks, establish an ordering or bound their
uncertainty before drawing the same inference.

## 日本語

**挿入が成功しても、編集の確定は期限に間に合ったか。**

公開サービスが時刻49に承認を確認し、トランザクション内で1行を挿入しました。承認は時刻50に失効し、
時刻51に別の接続からその行を読み取れました。初回の試行では保存されず、再試行だけが保存できる条件です。

**C01とC02の初回資料は同じです。** 時刻49の処理がすべて終わった時点の履歴を加えると、
C01には対象の行があり、C02にはありません。確定は49か50のどちらかなので、C01は期限内、
C02は期限外と分かります。どちらも、サービスが確定時に再確認したかは不明です。

[結果表](#results)では、初回と追加資料を読んだ後の判断を併記しました。Commitは確定の有無、
Windowは確定時点が承認期間内か、Checkは最終確認と結び付いた処理の記録です。
確定がなかったと判断できる場合だけWindowを `n/a` とします。

- **C03・C04** は実際の確定時刻が異なりますが、時刻51と52の履歴は完全に一致します。
  後から同じ行をもう一度確認しても、期限との前後関係は不明のままです。
- **C06** は49の末尾で履歴が空です。50に確定した可能性と、取り消した可能性が残ります。
  **C07** は49の末尾に行があります。**C10** は52に全履歴が空で、確定がなかったと分かります。
- **C05・C09** はどちらも時刻51の履歴が空です。最終確認に基づく取り消しの記録があるのはC09だけです。
  **C08** では最終確認と期限内の確定が結び付いています。

実務では、操作ID、試行ID、対象、承認の版、履歴の収録範囲を照合します。確定と失効の前後関係を示す記録と、
サービスが確認結果を確定処理に反映した証拠を分けて求めます。時計が異なる場合は順序の根拠や誤差を確認します。

[公開提案 #273][issue] を検討するため、VSOがAIの支援を受けて作成した署名なしの合成10例です。
**VSO側のローカル検証結果であり、外部の独立検証は未確認です。** VAPの仕様変更はありません。
共通仕様と個別プロファイルのどちらに置くか、要件の強さをどうするかは未決定です。

## Run locally

Use Python 3.10+ with SQLite and the standard library from the repository root.
リポジトリ直下で実行します。SQLiteを含むPython 3.10以上の標準ライブラリを使います。

```sh
python3 experiments/publication-review/commit_review.py --first --evidence
python3 experiments/publication-review/commit_review.py --evidence
python3 experiments/publication-review/commit_review.py --first
python3 experiments/publication-review/commit_review.py --case C01 --case C02 --case C03
python3 experiments/publication-review/commit_review.py
python3 -W error -m unittest discover -s experiments/publication-review -v
```

The [program][code] runs five SQLite schedules in fresh temporary databases, then selects the
records shown in each of ten packets. A new read-only connection observes each snapshot.
The [tests][tests] compare the two passes with the worksheet and this table.

SQLite executes the inserts, commits and rollbacks. The ticks are simulated. In the two guarded
runs the model holds the grant and clock fixed from the last SELECT through completion. These
are separate SQL statements. This assumption supplies the link in the exercise. It gives no
evidence of an atomic expiry check against a moving clock in a deployed system.

[プログラム][code]は一時データベースを初期化して5通りの処理を実行し、そこから資料の組み合わせを
変えて10例を作ります。読み取りは毎回別の接続です。挿入・確定・取り消しはSQLiteで実行し、時刻は模擬します。
最終確認を行う2通りでは、最後のSELECTから処理終了まで時計と承認を固定しています。SQL文は別々です。
実環境で進む時計に対して期限確認と確定が不可分だったことは、この実験からは示せません。

[sheet]: ../experiments/publication-review/for-review/commits.md
[issue]: https://github.com/veritaschain/vap-spec/issues/273
[prior]: 2026-12-29-vap-retry-replies.md
[code]: ../experiments/publication-review/commit_review.py
[tests]: ../experiments/publication-review/test_commit_review.py
