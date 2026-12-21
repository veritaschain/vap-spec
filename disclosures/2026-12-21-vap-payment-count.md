# Two rows say settled. How many transfers took place?

**21 December 2026** · [日本語](#日本語) · [Run the comparison](#reproduce-the-count)

**One transfer changed the test balances.** In a local run by VeritasChain Standards Organization (VSO),
eight rows referred to the same payment request. Four referred to the original approval decision.
Two showed the same settlement receipt. The second of those two rows read a saved result.

The question came from a [technical enquiry about double counting][enquiry]. An office
pointed to public reporting material. VSO designed and ran the comparison below.
The office did not evaluate this method. The example uses a local provider, fictional identities
and test balances. It makes no finding about bank settlement or reporting obligations.

## Follow the request through three records

Start with the nine steps in the [payment demo][demo]. Preserve their order.
One step changes the amount and therefore has a different request digest.
Keep it in the file as a control, but exclude it from the count for the original request.

| Select rows in the original run | Rows left | Why several rows can match |
| --- | ---: | --- |
| Same request digest as the admission decision | 8 | Four refusals concern the same requested payment. |
| Also point to the saved admission record | 4 | The original decision appears again during recovery. |
| Also point to the saved provider receipt | 2 | The app reads the result once during reconciliation and once from storage. |

Of the eight rows, four have state `REJECTED`, two have `UNKNOWN` and two have `SETTLED`.
Counting eight transfers would include rejected requests. Counting two would treat a read of
the saved result as another transfer.

The provider counters are cumulative. Read them in order and compare successive values.

| Last four steps | App state | Payment requests | Receipt lookups | Balance changes |
| --- | --- | ---: | ---: | ---: |
| Provider commits, response is lost | `UNKNOWN` | 1 | 0 | 1 |
| App sees the instruction again | `UNKNOWN` | 1 | 0 | 1 |
| App retrieves the receipt | `SETTLED` | 1 | 1 | 1 |
| App reads the saved result | `SETTLED` | 1 | 1 | 1 |

The lookup changes what the app knows. The provider has already moved 12,500 test units.
The source balance falls from 1,000,000 to 987,500 and the beneficiary balance rises from
0 to 12,500. Adding the four values in the last column would count one effect four times.

In [this provider implementation][runtime], a settled receipt uses the request digest as its
`effect_id`. Matching those fields adds no independent observation. The provider’s counters
and balance history let the test operator distinguish the cases. A reviewer who has only the
app’s export would need separate evidence of provider activity and of the period it covers.

## One receipt, two reviewers

Give two reviewers the same receipt. Before looking at it, each selects the request to review.
The first takes the original instruction for 12,500 units. The second takes the 13,000-unit
instruction from the rejected control. Only the amount differs. Neither reviewer selects
the expected request from the receipt itself.

| Comparison | Original instruction | Changed amount |
| --- | --- | --- |
| Do the receipt bytes match the file digest in the summary? | Yes | Yes |
| Does the embedded request reproduce the digest in that receipt? | Yes | Yes |
| Does that digest match the reviewer’s selected request? | `MATCH` | `MISMATCH` |
| What does the receipt support in this run? | Settlement of the original instruction | No settlement finding for this request |

The second reviewer can still confirm the first two comparisons. To establish what happened
to the changed instruction, inspect the separate refusal in the demo. The mismatch by itself
does not explain why the request was rejected or rule out a different receipt.

Try the reverse comparison in [invoice cases V1 and V2](../experiments/invoice-review/README.md).
Both show USD 500. Only V1 posts against the approved order revision. Checking the amount
alone would miss the switch from revision 3 to revision 4 in V2.

## Can an unknown result mean zero transfers?

Yes. In one [authorization test][auth-tests], the process stops after recording a claim and
before sending a payment request. The app reports `UNKNOWN` and the provider records zero effects.
In another, the provider commits and the response is lost. The app also reports `UNKNOWN`,
this time with one effect. The saved claim survives in both tests.

A reviewer can ask for a read-only lookup tied to the original instruction. If the lookup
returns no evidence and coverage is uncertain, leave the outcome open. A missing response
alone establishes neither a failed payment nor permission to send another request.

## When did a site first use a release?

A [separate enquiry][sites] distinguished a supplier’s release date from use at each site.
The office explained the limits of its remit. The following two-site example is VSO’s own.

A supplier publishes build B. Site East records a start of B. Site West continues using a
cached copy of A. An export contains two copies of East’s receipt. What can they establish?

- **East.** Match the build digest, site and start identifier. Two copies with the same
  identity and contents support one observed start. A gap before it leaves first use open.
- **West.** A release notice and East’s receipts cannot identify West’s running build.
  Ask for West’s runtime observation and a link from the decision under review to that run.
- **Approval.** Check which signed approval the gate evaluated. To put it before the first
  use, compare independently supported times, account for clock uncertainty and check
  for earlier unobserved runs.

The [retry tests][retry] exercise duplicate receipts. The [timing exercise][timing] shows
why two observations can have different displayed times yet overlap within their error bounds.
These tests use synthetic records. The two-site story is a reasoning exercise.

## Reproduce the count

From the repository root, follow the [setup and demo commands][demo]. Then run the
Python block below from the same directory. It uses all three files from **one** run.
Generate a fresh set together each time. The demo creates new keys, so digest values vary.

The block checks the two file digests against the summary and counts references. It reconstructs
the two test requests from the demo inputs using the [runtime’s encoding for these fields][runtime].
It then compares each request with the same receipt.
It does not authenticate the summary, verify signatures or check that an export is complete.

---

## 日本語

### 送金完了が2行なら、残高は何回動いたか

**2026年12月21日** · [照合用コード](#code)

**テスト残高が動いたのは1回だった。** VeritasChain Standards Organization（VSO）が手元で実行した
模擬送金では、同じ指図を参照する行が8行あった。そのうち4行は保存済みの承認判定を参照し、
さらにそのうち2行が同一の受領記録を参照していた。最後の1行は保存した結果を読み出したものだった。

[送金の二重計上に関する照会][enquiry-ja]に対し、窓口からは報告に関する公開資料の案内があった。
以下の比較はVSOが設計・実行したもので、窓口から手法についての評価は受けていない。
手元の模擬事業者、架空の利用者、テスト残高を使った。銀行での決済や報告義務については判断していない。

### 三つの記録から同じ指図をたどる

[模擬送金][demo-ja]の9段階を順に見る。1行だけ金額を変えたため、指図のダイジェストが異なる。
この行は対照例としてファイルに残し、元の指図を数えるときは除外する。

| 同じ実行結果の中で条件を順に加える | 残る行数 | 複数行が一致する理由 |
| --- | ---: | --- |
| 承認判定にある指図のダイジェストと一致 | 8 | 同じ指図を却下した4行も該当する。 |
| さらに、保存した承認判定の記録を参照 | 4 | 結果の復旧中も元の判定を参照する。 |
| さらに、保存した事業者の受領記録を参照 | 2 | 結果の照会時と保存済みの結果を読み出した時に同じ記録を使う。 |

8行の内訳は却下（`REJECTED`）4行、結果不明（`UNKNOWN`）2行、完了（`SETTLED`）2行。
8件と数えると却下した指図も含む。2件と数えると保存済みの結果を読み出しただけで送金が1件増えてしまう。

事業者側の値は累計なので、順番に前の行と比較する。

| 最後の4段階 | アプリの表示 | 送金要求 | 結果の照会 | 残高の移動 |
| --- | --- | ---: | ---: | ---: |
| 事業者の処理後に応答が失われる | 結果不明 | 1 | 0 | 1 |
| アプリが再び同じ指図を受け付ける | 結果不明 | 1 | 0 | 1 |
| 受領記録を照会する | 完了 | 1 | 1 | 1 |
| 保存済みの結果を読み出す | 完了 | 1 | 1 | 1 |

照会で変わるのは、アプリが確認できる範囲だ。事業者側では既にテスト用の12,500単位が移動し、
送金元の残高は1,000,000から987,500へ、受取側は0から12,500へ変わっていた。
右端の列を合計すると、同じ1回の移動を4回と数えてしまう。

[模擬事業者の実装][runtime]では、完了時の `effect_id` に指図のダイジェストをそのまま使う。
二つの値の一致だけでは、別の観測による裏付けは増えない。試験の実施者は事業者の処理件数と
残高の推移を確認できる。アプリの出力しか持たない検証者には、事業者側の処理と記録の対象期間を
裏付ける別の資料が必要になる。

### 同じ受領記録を二人で照合する

二人の検証者に同じ受領記録を渡す。記録を開く前に、それぞれが照合する指図を決める。
一人目は12,500単位の元の指図、二人目は対照例で却下された13,000単位の指図を選ぶ。
違いは金額だけだ。どちらも、受領記録の中から照合相手を選ぶことはしない。

| 照合する内容 | 元の指図 | 金額を変えた指図 |
| --- | --- | --- |
| 受領記録のファイルは集計ファイルにあるダイジェストと一致するか | 一致 | 一致 |
| 受領記録内の指図から同じ記録内のダイジェストを再現できるか | 一致 | 一致 |
| そのダイジェストは先に選んだ指図と一致するか | `MATCH` | `MISMATCH` |
| この試験で受領記録が裏付けることは何か | 元の指図の送金完了 | この指図の送金結果は判断できない |

二人目も最初の2項目は確認できる。金額を変えた指図の扱いを確かめるには、デモの却下記録を別途見る。
照合結果が不一致というだけでは、却下の理由も、別の受領記録の有無も分からない。

[請求書の例V1とV2](../experiments/invoice-review/README.md#日本語)では逆に金額を500米ドルに固定した。
承認された注文書の第3版を使って計上したのはV1のみだ。金額だけを見ると、V2で計上時に
注文書が第4版に切り替わったことを見落とす。

### 結果不明で、実際の送金は0件ということもあるか

[承認処理のテスト][auth-tests]では、送信処理の開始を記録した後、要求を出す前にプロセスを停止すると、
アプリでは結果不明となり、残高の移動は0回だった。一方、事業者が処理を終えた後に応答が失われた場合も
アプリでは結果不明となるが、残高は1回動いている。どちらも送信処理の開始記録は残る。

元の指図を指定し、結果の読み出しだけを求めることができる。照会で記録が得られず、観測範囲も不明なら、
結果は未確定のままにする。応答がないことだけから、送金の失敗や再送の許可は判断できない。

### 各拠点が初めてその版を使ったのはいつか

[別枠の照会][sites-ja]では、供給者がソフトウェアを公開した日と各拠点で使用を始めた日の違いを取り上げた。
窓口からは担当範囲について説明があった。以下はVSOが作成した仮想例である。

供給者がビルドBを公開した。東拠点ではBが起動し、西拠点ではキャッシュにあるAを使い続けていた。
手元には東拠点の起動記録の複製が2通ある。何が確かめられるだろうか。

- **東拠点**　ビルドのダイジェスト、拠点、起動識別子を照合する。同じ起動を示し内容も一致する2通で
  裏付けられるのは、観測した1回の起動だ。それ以前に観測の空白があれば、初回かどうかは分からない。
- **西拠点**　公開通知と東拠点の記録だけでは、西拠点で稼働した版は特定できない。
  西拠点の実行記録と、対象の判定をその実行に結び付ける記録を確認する。
- **承認**　起動の判定に使った署名済みの承認書を特定する。初回利用より前の承認と判断するには、
  独立した時刻の裏付け、時計の誤差、それより早い実行を見落とした可能性も確認する。

[再試行のテスト][retry]では記録の重複を扱い、[時刻の演習][timing]では時計の表示が違っても
誤差を含めると観測時刻が重なり得る例を扱う。これらは模擬記録を使った試験で、2拠点の例は思考実験である。

### 件数を再現する

リポジトリのルートで[環境の準備とデモの実行][demo-ja]を済ませ、同じ場所で下のPythonコードを実行する。
デモは毎回新しい鍵を作るため、ダイジェストは実行ごとに変わる。必ず同じ回に生成した3ファイルを使う。

このコードでは2ファイルのダイジェストを集計ファイルと照合し、参照している行を数える。
さらに[デモと同じ符号化方法][runtime]で二つの指図を再構成し、同じ受領記録と照合する。
集計ファイル自体の真正性、署名、記録の網羅性は検証しない。

## Code

Run with Python 3 in the repository root after the demo. The first line counts matching rows at each step.
デモ実行後、リポジトリのルートでPython 3を使う。出力の1行目は条件を順に加えたときの行数を示す。

```python
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path

folder = Path("experiments/payment-authorization-pilot/generated")
s = json.loads((folder / "summary.json").read_bytes())

def load_record(name, field):
    raw = (folder / name).read_bytes()
    if "sha256:" + sha256(raw).hexdigest() != s[field]:
        raise ValueError(f"Unexpected file digest for {name}")
    return json.loads(raw)

def request_digest(request):
    raw = json.dumps(request, sort_keys=True, separators=(",", ":"),
                     ensure_ascii=False, allow_nan=False).encode("utf-8")
    return "sha256:" + sha256(raw).hexdigest()

decision = load_record("admission-record.json", "admission_record_digest")["decision"]
original = s["request"]
changed = dict(original, amount_minor="13000")
expected = [request_digest(x) for x in (original, changed)]
receipt = load_record("provider-receipt.json", "provider_receipt_digest")["payload"]
key = decision["request_digest"]
control = next(x for x in s["steps"] if x["stage"] == "changed_amount_with_original_approvals")
if expected != [key, control["result"]["request_digest"]] or expected[0] == expected[1]:
    raise ValueError("Expected two different requests from this demo")
if request_digest(receipt["request"]) != receipt["request_digest"] or receipt["status"] != "settled":
    raise ValueError("Unexpected receipt contents")
if receipt["request_digest"] != key:
    raise ValueError("Expected the matching settlement receipt for this demo")

steps = [x for x in s["steps"] if x["result"]["request_digest"] == key]
admitted = [x for x in steps if x["result"]["mock_admission"]["proof_digest"]
            == s["admission_record_digest"]]
confirmed = [x for x in admitted if x["result"]["receipt_digest"] == s["provider_receipt_digest"]]
print(len(steps), len(admitted), len(confirmed))
print(dict(Counter(x["result"]["state"] for x in steps)))
for x in confirmed:
    p = x["provider"]
    print(x["stage"], p["post_attempts"], p["lookup_attempts"], p["effects"])
for request, target in zip((original, changed), expected):
    print(request["amount_minor"], "MATCH" if target == receipt["request_digest"] else "MISMATCH")
```

**Expected output / 出力例**

```text
8 4 2
{'REJECTED': 4, 'UNKNOWN': 2, 'SETTLED': 2}
read_only_reconciliation 1 1 1
stored_historical_result_no_provider_call 1 1 1
12500 MATCH
13000 MISMATCH
```

The two stage rows show cumulative payment requests, lookups and balance changes.
The final two lines compare the receipt with each selected request.
The [review note][review] explains how to record what remains open.
VSO prepared this exercise with AI assistance. It changes no VAP or VCP requirement.

3〜4行目は送金要求、結果照会、残高移動の累計を示す。最後の2行が指図ごとの照合結果である。
[検証記録の例][review-ja]では未確認の点の残し方を扱う。
VSOはAIの支援を受けて本稿を作成した。VAP・VCPの要件に変更はない。

[enquiry]: 2026-12-16-vap-enquiries.md#one-transfer-two-records
[enquiry-ja]: 2026-12-16-vap-enquiries.md#1件の送金と二つの記録
[sites]: 2026-12-18-vap-enquiry-updates.md#separate-group
[sites-ja]: 2026-12-18-vap-enquiry-updates.md#別集計
[demo]: ../experiments/payment-authorization-pilot/README.md#run-and-inspect
[demo-ja]: ../experiments/payment-authorization-pilot/README-ja.md#実行方法
[runtime]: ../experiments/payment-runtime-pilot/payment_runtime.py
[auth-tests]: ../experiments/payment-authorization-pilot/tests/test_authorization_gate.py
[retry]: ../experiments/ltep/ca01/retry-evidence.test.mjs
[timing]: ../experiments/ltep/ca01/observation-order.md
[review]: 2026-12-21-vap-review-findings.md
[review-ja]: 2026-12-21-vap-review-findings.md#日本語
