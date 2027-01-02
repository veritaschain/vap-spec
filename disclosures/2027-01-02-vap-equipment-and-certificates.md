# Six documents. How many equipment records can we identify?

**2 January 2027 · [日本語](#日本語) · [Enquiry results](#enquiry-results)**

An AI assistant counts six documents and reports six boilers. A reviewer spots a reissued certificate and two issuers that both use the number `07`. **Which entries can the reviewer actually identify?**

## Count three things separately

In this fictional exercise, N and S are independent issuing authorities. Each uses its own numbering system. Register N lists units 07 and 08 under design D and group G. Register S also lists a unit 07 under design D, in group H.

| Document | Reference on the document | How to count it |
| --- | --- | --- |
| N/P1 | Unit 07 | First document for N/07 |
| N/P2 | Unit 07, replaces P1 | A second document in the same series |
| N/P3 | Unit 07, no replacement link | A separate series for N/07 |
| N/P4 | Unit 08 | First document for N/08 |
| S/P1 | Unit 07 | First document for S/07 |
| N/P5 | Group G only | Could refer to either member or the group. Leave open. |

There are **six distinct documents**, **three identifiable register entries** and **four document series** that can be traced to those entries. A series starts with an original document and includes its explicit reissues. N/P1 and N/P2 form one series. N/P3, N/P4 and S/P1 each start another.

> **Suggested review note**
>
> I can trace five documents to N/07, N/08 and S/07. N/P5 identifies group G only. Please provide a unit reference or confirm that the document applies to the group before assigning it to an individual entry.

The number of physical boilers remains open. Different registers might describe the same equipment, and some registrations cover groups. The exercise counts the entries represented in these documents. It cannot establish the number installed, their condition, the validity of any certificate or permission to operate.

## Which evidence changes the result?

Suppose the issuer supplies an explicit link from N/P5 to unit 08. Keep the original observation and record the new evidence in a second review. The document count stays at six, the register entry count stays at three and the number of attributable series rises to five. There are no longer any unresolved documents.

A copy of N/P2 with exactly the same fields changes none of the counts. A distinct record claiming that N/P2 replaces N/P1 **on a different unit** would require the reviewer to resolve a conflict.

For each assertion, preserve the issuer, identifier type, printed value and source. Keep leading zeros. Capture what a number identifies, including any restriction to a group or design. Only link a reissue to a predecessor when a source supports the link. The [review worksheet][sheet] can hold the earlier and revised conclusions side by side.

### Examples from public guidance

- [Alberta’s owner FAQ][ab] distinguishes the number for an individual unit from the Canadian Registration Number associated with a design.
- [Iowa’s owner portal instructions][ia] explain how to print a duplicate operating certificate. [New Jersey’s rules][nj] describe the boiler registration number on the certificate and the replacement of a lost certificate.
- [New Hampshire, Lab 1203.01][nh] describes when a qualifying group receives a single registration number. [Queensland’s guidance][qld] distinguishes design registration from the registration of particular items.

VSO reviewed these materials independently. The example draws on separate local practices without assuming a common numbering system. It is an optional teaching exercise for the [Verifiable AI Provenance Framework][vap] and makes no changes to the specification.

## Run the check offline

Run the [checker][check] from the repository root with Node.js 20 or later. No additional packages are required.

```sh
node experiments/equipment-and-certificates/check.mjs
node experiments/equipment-and-certificates/check.mjs experiments/equipment-and-certificates/cases.json
```

The first command tests 20 cases and all 720 orders of the six documents, repeating each ordering with an exact duplicate added. The second command checks just the input in the [example file][cases].

```json
{"documents":6,"units":3,"lineages":4,"unresolved":["N/P5"]}
```

Here `units` counts issuer-specific register entries supported by a complete document history. `lineages` counts the distinct original documents of those histories. In a copy of the file, add `"unit":"08"` to the N/P5 object and pass that file as the second command’s input. Expect `lineages` to rise to 5 and `unresolved` to become empty.

In this exercise, replacement links stay within one issuer and form a single sequence. Missing predecessors leave attribution open. Conflicting identifiers, changes of unit across a direct reissue, forks and cycles stop the count. The rules are intentionally narrow so a reviewer can reproduce the result.

## Enquiry results

On 2 January 2027, the VeritasChain Standards Organization (VSO) asked **53 public programme offices in six countries and territories** for public examples of how to match documents to equipment. The questions concerned design registration, group references, reissued documents, changes of ownership and replacement equipment. We requested no records for individual installations.

| Country or territory | Offices | Programmes contacted |
| --- | ---: | --- |
| United States | 38 | 35 state programmes, the District of Columbia, New York City and Seattle |
| Canada | 6 | Alberta, Manitoba, Ontario, Québec, Saskatchewan and Yukon |
| Australia | 4 | Comcare, New South Wales, Queensland and Western Australia |
| India | 3 | Goa, Tamil Nadu and Telangana |
| Hong Kong and Singapore | 2 | One division in each jurisdiction |

Each programme counts once. These include inspection authorities, registration teams and public enquiry services. Some parent agencies have received questions on other subjects.

As of **19:58 JST**, nine offices had sent automated acknowledgements, one with a reference number. Four others had sent automated guidance or closure notices. Delivery to the remaining 40 was unconfirmed. Two messages were rejected and sent to alternative contacts at the same agencies, for 55 sends in total. No staff assessment, formal acceptance or endorsement was confirmed.

## 日本語

### 証明書などの文書が6件あるとき、機器の登録記録を何件まで特定できるか

AIが文書を6件数え、「ボイラーは6台」と要約しました。確認者が調べると、再発行された証明書が含まれ、別々の機関が同じ番号を使っていました。

架空の発行機関NとSがそれぞれ管理する台帳を使います。Nの07と08は設計D、グループGに属します。Sにも設計Dの07がありますが、所属はグループHです。

| 文書 | 記載された情報 | 照合結果 |
| --- | --- | --- |
| N/P1 | 機器07 | Nの07に対応 |
| N/P2 | 機器07、P1を再発行 | N/P1と同じ発行履歴 |
| N/P3 | 機器07、再発行の記載なし | Nの07に関する別の発行履歴 |
| N/P4 | 機器08 | Nの08に対応 |
| S/P1 | 機器07 | Sの07に対応 |
| N/P5 | グループGのみ | 個別の機器との対応は保留 |

**文書は6件、特定できる機器の登録記録は3件、機器と対応付けられた発行履歴は4件です。** この例では、原本と明示的な再発行分をまとめて一つの発行履歴と数えます。N/P5はグループ全体の記録かもしれず、07と08のどちらかに割り当てる根拠がありません。

後で発行機関がN/P5に機器08の番号を明記した場合、発行履歴は5件になり、保留は解消します。文書数と登録記録の件数は変わりません。異なる台帳に同じ現物が登録される可能性や、複数台をまとめて登録する場合があるため、設置台数の確定には別の証拠が必要です。

### どの番号を残すか

[カナダ・アルバータ州の案内][ab]は設計の登録番号と機器ごとの番号を区別しています。[米国アイオワ州][ia]は証明書の再印刷、[ニューハンプシャー州の規則][nh]は一定の条件を満たすグループに一つの登録番号を付ける場合を説明しています。

番号を転記するときは、発行機関、番号の種類、先頭のゼロを含む元の表記、出典を一緒に残します。設計、グループ、個別機器、文書のどれに付いた番号かを確かめ、照合できない場合はその理由を記録します。

[検証プログラム][check]は20例に加え、文書6件の全720通りの並べ方で、同じ行を重複して入力した場合も含めて集計結果が一致することを確認します。[検証データ][cases]のコピーでN/P5に `"unit":"08"` を追加すると、上記の変化を再現できます。これは[VAP][vap]の教材です。機器の安全性や証明書の効力を判定するものではありません。

### 照会状況

2027年1月2日、ボイラー・圧力容器などの登録や検査を担当する当局と公的な相談窓口に、公開資料や記載例を照会しました。米国38、カナダ6、オーストラリア4、インド3、香港とシンガポール各1の計53窓口です。同じ機関でも別の分野で以前連絡した部署があるため、今回は担当窓口単位で集計しています。

同日19:58（日本時間）時点で自動受信確認が9窓口あり、うち1件に照会番号が付きました。別の4窓口からは自動案内や休業のお知らせが届きました。残る40件は到達未確認です。宛先拒否の2件は同じ機関の別の連絡先に送り直したため、送信は計55通です。担当者の技術評価、正式受理、支持はいずれも確認していません。

[vap]: ../spec/v1.2/VAP_Framework_Specification.md
[sheet]: ../experiments/decision-and-outcome-worksheet.md
[cases]: ../experiments/equipment-and-certificates/cases.json
[check]: ../experiments/equipment-and-certificates/check.mjs
[ab]: https://www.absa.ca/inspections/owner/faqs/
[ia]: https://dial.iowa.gov/licenses/building/boilers
[nj]: https://nj.gov/labor/safetyandhealth/resources-support/laws-regulations/boileract.shtml
[nh]: https://www.gc.nh.gov/rules/state_agencies/lab1200.html
[qld]: https://www.worksafe.qld.gov.au/licensing-and-registrations/plant-design-registration/apply-for-plant-design-registration
