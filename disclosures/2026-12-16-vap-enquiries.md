# VAP technical enquiries opened on 14–16 December 2026

**16 December 2026, 22:40 JST (13:40 UTC)** · [日本語](#日本語)

VeritasChain Standards Organization (VSO), operated by VeritasChain Co., Ltd.,
contacted **340 institutions** about the [VAP draft][draft]. Staff at **22 institutions**
sent **27 replies**. These include acknowledgements, advice about where to direct a question
and comments on the evidence a reviewer could examine. None reported technical validation of VAP.

## How to read the figures

Each enquiry counts once, on the date VSO first contacted that institution in this series.
The same row includes later messages, even if they arrived on another day. The two rightmost
columns count enquiries still awaiting a first reply or a further reply from staff.

| Opened (JST) | Enquiries | Emails sent | Institutions replying | Staff replies | First pending | Further pending |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 14 Dec | 117 | 143 | 18 | 23 | 97 | 6 |
| 15 Dec | 71 | 76 | 2 | 2 | 65 | 1 |
| 16 Dec | 152 | 155 | 2 | 2 | 149 | 2 |
| **Total** | **340** | **374** | **22** | **27** | **311** | **9** |

- **374 emails** comprise 340 initial messages, 13 resends or changes of address and 21 follow-ups.
  One enquiry also used a web form. VSO tracks another 88 emails separately and excludes them here.
- **320 enquiries** await a reply. Nine have already received a staff reply and remain open.
  Of the 20 outside the waiting list, 13 had a staff reply and seven had delivery or mailbox issues.
  The waiting list includes two delivery delays. Sending alone cannot confirm delivery.
- **40 automated notices** are separate from staff replies. VSO also excluded a repeat assignment
  notice, two calendar notices and a survey from both counts.

The [21:58 JST record][earlier] covers only the first row. It is included in the total.
VSO subsequently sent one more question on an existing enquiry. For that row, outgoing emails
rose from 142 to 143 and the number awaiting a reply rose from 102 to 103.

## What can an auditor tell from the arrival time?

The latest 38 enquiries, across 29 countries and territories, are part of the 16 December row.
They explore how to tell whether a system had current permission when it acted. In VSO’s
[synthetic example][example], version 1 permits use. Version 2 withdraws permission at tick 10.
A system receives version 1 at tick 11 and decides at tick 12.

| When the source read the record | What the reviewer can establish from the change history |
| --- | --- |
| Tick 8 | The answer was current at the source. It became outdated in transit. |
| Tick 10 | The answer was already outdated when the source read it. |

Both answers arrive at the same time. The source read time distinguishes them.
A correct version 2 response arriving at tick 13 comes too late. If the recorded arrival
and decision share tick 12, their order remains unknown. Even an earlier arrival leaves
open which answer the system used.

VSO ran the [eight tests][tests] as an AI-assisted simulation. To repeat them from the repository root,
run `node --test experiments/ltep/ca01/authority-lookup.test.mjs`.

## Scope

This first-party record covers enquiries to regulators, innovation teams, research organizations
and other relevant institutions. The [proposed criteria for regulatory submissions][criteria]
require separate evidence. VSO makes no regulatory submission count here and claims no approval,
adoption, implementation or conformance. Recipient details and correspondence remain private.

---

## 日本語

**2026年12月16日 22時40分（日本時間）時点**

VeritasChain株式会社が運営するVeritasChain Standards Organization（VSO）は、
12月14〜16日に[VAPの仕様案][draft]について**340機関**に照会し、**22機関の担当者から計27通**の返信を受け取った。
返信には受領の連絡、担当窓口の案内、検証に必要な証拠についての意見が含まれる。VAPの技術的な妥当性を検証したとの報告はない。

### 照会を始めた日ごとの集計

この期間に各機関へ最初に連絡した日を基準とし、後日の送信や返信も同じ行に含めた。
右端の2列は、担当者からの初回の返信を待つ件数と、返信を受けた後で次の連絡を待つ件数を示す。

| 照会開始日（日本時間） | 照会件数 | 送信通数 | 返信した機関数 | 担当者の返信通数 | 初回返信待ち | 続報待ち |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 12月14日 | 117 | 143 | 18 | 23 | 97 | 6 |
| 12月15日 | 71 | 76 | 2 | 2 | 65 | 1 |
| 12月16日 | 152 | 155 | 2 | 2 | 149 | 2 |
| **合計** | **340** | **374** | **22** | **27** | **311** | **9** |

- **送信374通**の内訳は、初回の連絡340通、再送や窓口変更13通、追加連絡21通。1件ではウェブフォームも利用した。別に追跡している88通は集計から除いた。
- **回答待ち320件**のうち、9件には担当者からすでに返信があった。回答待ちから外れた20件の内訳は、担当者から返信があった13件と配信や窓口に問題があった7件。
  回答待ちには配信遅延の2件を含む。送信記録だけでは相手に届いたかどうかはわからない。
- **自動通知40通**は担当者からの返信と分けて集計した。担当割当の再通知1通、予定の通知2通、アンケート1通はどちらの件数にも含めていない。

[21時58分時点の記録][earlier]は、表の1行目に当たる117件のみを扱っている。その後、既存の照会に質問を1通追加したため、
この行の送信は142通から143通に、回答待ちは102件から103件に増えた。

### 回答の到着時刻から何がわかるか

16日分に含まれる直近の38機関（29か国・地域）には、AIを使う前に有効な許可を確認できたかを検証する方法を提案した。
[VSOの合成データによる例][example]では、時点10で利用を許可する第1版に代わり、許可を撤回する第2版が発効する。
システムは時点11で第1版の回答を受け取り、時点12で判断する。

| 照会先が記録を読み取った時点 | 変更履歴との照合でわかること |
| --- | --- |
| 時点8 | 読み取ったときには最新だった。回答が届くまでに許可が撤回された。 |
| 時点10 | 読み取ったときにすでに古い情報だった。 |

到着時刻は同じでも、照会先での読み取り時刻がわかれば両者を区別できる。
正しい第2版の回答でも、時点13に届けば判断に間に合わない。到着と判断がともに時点12なら、記録だけでは前後関係がわからない。
判断前に届いていても、システムが実際にどの回答を使ったかを確かめるには別の証拠が要る。

VSOはAIの支援を受けて[8件の模擬試験][tests]を行った。リポジトリのルートで次のコマンドを実行すると再現できる。

```sh
node --test experiments/ltep/ca01/authority-lookup.test.mjs
```

### 集計の範囲

VSO自身の記録に基づき、規制当局、イノベーション支援窓口、研究機関などへの照会を集計した。
[規制当局への提出に関する集計基準案][criteria]は別途証拠を求めている。本資料で規制当局への提出件数は算出していない。
承認、採用、実装、適合を示すものではない。個別の宛先や通信内容は非公開とした。

[draft]: ../spec/v1.2/VAP_Framework_Specification.md
[earlier]: 2026-12-14-vap-outreach.md
[example]: ../experiments/ltep/ca01/first-party-results.md#authority-lookups
[tests]: ../experiments/ltep/ca01/authority-lookup.test.mjs
[criteria]: 2026-10-24-counting-criteria.md#4-submission-to-a-regulatory-authority
