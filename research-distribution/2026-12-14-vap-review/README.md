# Reviewing AI decision records offline

VeritasChain Standards Organization (VSO) · 14 December 2026 · [日本語](#日本語)

Download the English PDFs once to read them offline. For a group discussion, start with
the one-page exercise and compare answers before opening the reviewer notes below.

| Question | PDF | Where to start |
| --- | --- | --- |
| What can an auditor infer from a gap? | [Three synthetic cases](VSO-Three-AI-Decision-Cases.pdf) | One page with the evidence and a four-byte check |
| Was a model approved before use? | [LTEP-CA01](VSO-LTEP-CA01-Model-Approval.pdf) | Scenario on p. 1, external reviews on p. 5 |
| Which claims does the framework cover? | [VAP v1.2.0 Draft 3](VAP-Framework-v1.2.0-Draft-3.pdf) | Executive summary on p. 2, scope limits in §1.6 |

## Three independent runs

The dispatcher lists incoming requests. A monitor captures outputs. An archive signs an index
of the outputs it received. For each run, identify one conclusion you can defend, one alternative
that remains possible and the next record you would request.

<details>
<summary>Reviewer notes and the R37 digest check</summary>

| Run | Evidence and conclusion | Useful next record |
| --- | --- | --- |
| A · R17 | The signed index lists R17. Its absence from the export shows a gap in that export. The cause is open. | A separately retained copy of R17 and the export manifest |
| B · R27 | The dispatcher recorded a request during a monitoring outage. Whether the system produced an output remains unknown. | An independent execution log or a downstream acknowledgement tied to R27 |
| C · R37 | The exported bytes differ from the value committed to by the signed digest. The mismatch alone cannot identify who changed what or when. | The original captured bytes and an independently held archive copy |

Run this in Python 3. The input is exactly four ASCII bytes with no newline.

```python
from hashlib import sha256

indexed = "2f9acb02faa121bb2a3621951f57b4c690655337edee2e5ac350be2b3be88ea8"
observed = sha256(b"HOLD").hexdigest()
print(observed)
print(observed == indexed)
```

The digest is `aacf94b7be62f4948e03aa845eeab5649eed97292900c2b9d9c934fc852d23e4`.
The comparison prints `False`. The exercise assumes the index and monitoring records
are authentic. This calculation checks only the exported payload against the supplied digest.

</details>

## Approval timing in LTEP-CA01

In this separate synthetic case, the archive observed the signed approval three minutes after
the deployment observation. With one second of clock uncertainty, the approval existed by
10:03:01 UTC. The signature could have been made before or after deployment. To test whether
the approval controlled the release, look for a gate decision tied to the same deployment attempt
and evidence that the deployer acted on it.

## Source and file checks

The [framework][spec], [case note][ca01] and [recorded checks][results] are pinned to
`a4de378d9ef9a56eb4aa71f7bd99c5af565072c6`. The Markdown specification governs the draft.
The PDFs reformat the source for reading. The CA01 cover adds a RegTech example and a general
question for reviewers. The three-run exercise is a separate teaching example.
[Known issues][issues] and the [repository licence](../../LICENSE) apply.

The [SHA-256 manifest](SHA256SUMS) covers these three public PDFs. From this directory,
run `shasum -a 256 -c SHA256SUMS` on macOS or `sha256sum -c SHA256SUMS` on Linux.
A match checks file identity against the manifest. The [CA01 instructions][ca01]
describe how to check the underlying records separately.

## 日本語

3点とも英語のPDFです。ダウンロード後はオフラインで読めます。

- [AIの判断記録を調べる3事例](VSO-Three-AI-Decision-Cases.pdf)（1ページ）では、
  エクスポートされた記録の欠落、監視停止中の観測不能、保存済みハッシュ値との不一致を扱います。
  上の「Reviewer notes」を開くと、各事例の判断根拠と、R37の4バイトを照合する手順を確認できます。
- [モデル変更の承認事例 LTEP-CA01](VSO-LTEP-CA01-Model-Approval.pdf)（5ページ）では、
  1ページ目に概要、5ページ目に外部レビューを収録しました。保管機関が署名済み承認の存在を
  確認できたのはデプロイの観測後です。実際に署名された時刻は特定できません。
- [VAP v1.2.0 Draft 3](VAP-Framework-v1.2.0-Draft-3.pdf)（42ページ）では、
  2ページ目の概要と第1.6節の適用範囲から読み始められます。仕様の参照元は[原文][spec]です。

[照合用のSHA-256一覧](SHA256SUMS)は公開版PDFの同一性を確認するために使います。
CA01の署名や参照先の検証には、[事例の手順][ca01]と元データを使用してください。

[spec]: https://github.com/veritaschain/vap-spec/blob/a4de378d9ef9a56eb4aa71f7bd99c5af565072c6/spec/v1.2/VAP_Framework_Specification.md
[ca01]: https://github.com/veritaschain/vap-spec/blob/a4de378d9ef9a56eb4aa71f7bd99c5af565072c6/experiments/ltep/ca01/README.md
[results]: https://github.com/veritaschain/vap-spec/blob/a4de378d9ef9a56eb4aa71f7bd99c5af565072c6/experiments/ltep/ca01/first-party-results.md
[issues]: https://github.com/veritaschain/vap-spec/blob/a4de378d9ef9a56eb4aa71f7bd99c5af565072c6/spec/v1.2/README.md#known-issues-in-v12-informative
