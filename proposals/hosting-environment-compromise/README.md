# Compromise of the hosting or execution environment — informative discussion

**Status:** Informative discussion only; not adopted. **Updated:** 2026-12-19 JST (source of the G3 row
corrected; see the note under section 2).
**Formal proposal number:** Unassigned. **Target release:** Undecided.
**Baseline:** [draft-kamimura-vap-framework-04](https://www.ietf.org/archive/id/draft-kamimura-vap-framework-04.txt)
(updated 2026-12-05) and VAP repository commit
[5b9e80a](https://github.com/veritaschain/vap-spec/tree/5b9e80a775037682875cb391ca3b402ab6e155a7).
**Discussion:** [vap-spec #140](https://github.com/veritaschain/vap-spec/issues/140).
**License:** CC BY 4.0 International.

Section 8.1 of the -04 draft treats the operator as the adversary: it may falsify, omit, misattribute or
re-time records. It does not discuss a third party who gains control of the environment where records are
produced, signed or stored, such as a compromised hosting or VPS provider. Two public incidents at one
Japanese hosting provider in 2026 point to four gaps, G1–G4 below.

This document introduces no normative requirement, event, field, profile or conformance level. It records
the gaps and sources so that candidate text can be written later.

## 1. Motivating incidents

Facts below are taken from the provider's own notices, checked on 2026-12-17 JST. They are not liability
findings or technical attribution. The provider's internal logging is not public and nothing is claimed
about it.

### 1.1 FX automated-trading VPS, October 2026 (algorithmic trading; within VAP's stated scope)

| ID | Fact | Source |
| --- | --- | --- |
| HEC-001 | On 2026-10-20 the provider found an unauthorized program in some customer server environments and stopped new orders and the control panel. On 10-21 at 04:00 JST it began stopping all plans. | [S2] |
| HEC-002 | 26,739 servers were possibly affected. Information stored on the servers, including trading-account login information saved in trading tools (MT4/MT5), may have been obtained and misused. | [S2] |
| HEC-003 | Customers reported unauthorized operations on their trading accounts. | [S2] |
| HEC-004 | On 10-24 the provider stated that customer information had been taken out of the service environment. | [S4] |
| HEC-005 | The provider will compensate realized losses from trades that it determines were caused by the intrusion. It makes that determination from trading records, access records and other materials. | [S4] |

### 1.2 Shared web hosting, December 2026 (not an automated decision system; outside VAP's scope)

This case is recorded only for what it shows about an environment-level outage and restore. It is not
proposed as a VAP use case.

| ID | Fact | Source |
| --- | --- | --- |
| HEC-101 | While the service was stopped, website display, SSH/FTP, webmail, phpMyAdmin and the control panel were unavailable. | [R0] |
| HEC-102 | The 2026-12-16 14:30 report listed access to information stored on customer servers as still under investigation. | [R1] |
| HEC-103 | The intrusion was detected 2026-12-12 at about 19:50 JST and all web servers were stopped 12-13 at about 13:20. Staged reopening began 12-17 at about 08:00. | [R2] |
| HEC-104 | Data is restored to a newly built environment from the latest backup taken before 12-12 19:50. | [R2] |
| HEC-105 | The 12-17 08:00 notice no longer lists access to information on customer servers as under investigation, and does not say why. | [R2] |

## 2. Gaps in the -04 draft

| Gap | Relevant -04 text | What is missing |
| --- | --- | --- |
| G1. Signing keys on the compromised host | 8.1.3 relies on signatures binding actions to actors; 2.1 notes that keys may not be adequately protected or attested | Where signing keys sit relative to the execution environment. If a trading algorithm's signing key is on the same VPS as the algorithm, orders injected by an intruder could carry valid signatures, and misattribution would not be detectable. This is an inference about a design pattern; it is not shown for the incident in 1.1. |
| G2. Attribution decided by the compromised party | 3.3 says verification should not require the audited entity's cooperation | In 1.1 the provider whose environment was compromised decides which trades were unauthorized, from its own access records (HEC-005). A decision log produced by the trading system, anchored externally with keys held outside the host, and the broker's execution records would give a third party two independent sources to compare. A profile could bind each broker order ID to a decision record so that orders with no matching decision can be listed. |
| G3. Record availability while the provider is stopped | 5.1.4 describes the anchor continuity plan and states no requirement of its own. The requirement is INT-007 in §4.1.2 of [VAP v1.2.0 Draft 3][vap-spec]: a fallback anchor target, a failover procedure and local copies of AnchorRecords | The records themselves when the hosting environment is unreachable for days. Neither text says where they must remain available. In 1.2 the time from the stop to the start of staged reopening was about three days and nineteen hours. |
| G4. Restore from backup after a compromise | 4.3.2 covers long-term preservation across algorithm and key changes | Restoration. Previously anchored roots could be used to check that restored records match pre-incident commitments, and to state the window between the last anchor and the detection time (compare HEC-104). |

**Correction, 2026-12-19 JST.** The G3 row first said that section 5.1.4 of -04 *requires* an anchor
continuity plan with fallback targets and local retention of anchor records. The Internet-Draft is
informative, and section 5.1.4 reports what the VAP specification requires. The row now cites INT-007.
The gap itself is unchanged.

## 3. Not claimed

- VAP would not have prevented either intrusion. Section 8.2 of -04 lists real-time detection and prevention
  as non-goals.
- Nothing is claimed about the provider's internal logging, key handling or investigation.
- Shared web hosting is not proposed as a VAP use case.
- Draft text written from this record should describe the incidents in general terms, without the provider's
  name. The name appears here only so that the sources can be checked.

## 4. Possible next steps

1. Candidate text for a subsection of 8.1, for example "Compromise of the Execution or Hosting Environment",
   covering G1–G4.
2. A question to vcp-spec on whether the finance profile should require signing keys outside the execution
   host and bind broker order IDs to decision records (G1, G2).
3. A decision on whether these incidents also go into the
   [incident ledger](../incident-evidence-bindings/INCIDENTS.md) with verdicts.

## 5. 日本語の要約

-04 の脅威モデル（8.1節）は、運営者自身を攻撃者として想定している。一方で、記録を作る・署名する・保管する環境
（ホスティング事業者や VPS）が第三者に乗っ取られた場合は扱っていない。2026年10月の FX 自動売買用 VPS の事案では、
不正取引かどうかの判定を、侵害された事業者自身が自社のアクセス記録で行っている。12月の共用レンタルサーバーの事案では、
約3日19時間の停止のあと、12月12日19時50分より前のバックアップから復元された。この2件を手がかりに、署名鍵の置き場所（G1）、
帰属を判定する者（G2）、事業者が止まっている間の記録の可用性（G3）、復元後の照合（G4）の4点を、今後の文案の候補として
記録する。VAP が侵入を防げたとは主張しない。共用レンタルサーバーは VAP の対象として提案しない。

2026年12月19日の訂正：G3 の出典を改めた。-04 の5.1.4節はアンカー継続計画を説明しているだけで、要件を定めているのは
VAP v1.2.0 Draft 3 の4.1.2節 INT-007 である。指摘した不足は変わらない。

## Sources

Checked 2026-12-17 JST.

- [S2] GMO Internet, 「お名前.com デスクトップクラウド」への不正アクセスに関するお詫びとお知らせ（第2報）, 2026-10-22:
  https://www.onamae.com/news/article/11593
- [S4] GMO Internet, お名前.com デスクトップクラウドサービスに対するサイバー攻撃について（第4報）, 2026-10-24:
  https://www.onamae.com/news/article/11598
- [R0] GMO Internet, [お名前.com レンタルサーバー] サービスの停止に関するお知らせとお詫び, 2026-12-14:
  https://www.onamae.com/news/article/11706
- [R1] GMO Internet, [お名前.com レンタルサーバー] 不正アクセスとサービスの再開状況について（14:30 version of 2026-12-16 and
  later updates): https://www.onamae.com/news/article/11716
- [R2] GMO Internet, [お名前.com レンタルサーバー] 不正アクセスとサービスの再開のお知らせ（2026-12-17 08:00）:
  https://www.onamae.com/news/article/11718
- draft-kamimura-vap-framework-04, sections 2.1, 3.3, 4.3.2, 5.1.4, 8.1 and 8.2:
  https://www.ietf.org/archive/id/draft-kamimura-vap-framework-04.txt
- VAP v1.2.0 Draft 3, §4.1.2, requirement INT-007 (checked 2026-12-19 JST):
  [VAP_Framework_Specification.md][vap-spec]

[vap-spec]: ../../spec/v1.2/VAP_Framework_Specification.md#412-requirements
