# Did the trade mark change when the office changed its name?

**30 December 2026** · [日本語](#日本語)

A search assistant compares two exports and counts the same trade mark twice because the publisher’s name differs. What should a reviewer compare before merging the entries?

Latvia’s Patent Office [announced a name change effective 1 January 2027][rename]. The office describes continuity of its functions and services. That announcement addresses the identity of the office. A separate comparison is needed for any particular trade mark.

## Follow the record across editions

In response to an earlier VSO enquiry, the office pointed to public sources for researching national marks. Its [database guide][guide] covers national and cross-office searches, including TMview. The [Latvian open data catalogue][xml] lists an XML export of the trade mark register. The response did not establish an identifier guaranteed to survive every change of system.

Use this fictional test. The labels and numbers are examples, and the second export is hypothetical.

| Field | Edition A | Edition B |
| --- | --- | --- |
| Publisher as displayed | Patent Office | Latvian Intellectual Property Office |
| Source and record type | LV national register, registration | LV national register, registration |
| Registration reference | R17 | R17 |
| Source edition | 28 December 2026 | 5 January 2027 |
| Retrieved | 29 December 2026 | 6 January 2027 |

**Review decision.** Treat the pair as a candidate match. Compare the underlying registration entries, including the original registration date, before linking them. Preserve both source labels and both editions. The later retrieval date provides no evidence of a second registration.

**Change one field.** Suppose R17 in edition B is an application reference. The two references now have different meanings. Leave the link unresolved until an official record connects the application to the registration. A matching name or image alone cannot settle it.

Record the source URL, edition, retrieval time, reference type, identifier and reason for the decision in the [VAP review worksheet][sheet]. This is VSO’s exercise. The office provided source guidance and did not evaluate or endorse VAP. This earlier enquiry is outside the [alcohol licensing figures][batch].

## 日本語

### 発行機関の名称が変わると、商標登録も別件になるか

AIが二つのデータを比較し、発行機関名の違いから同じ商標を二重に数えた。記録を統合する前に何を確かめればよいか。

ラトビア特許庁は、[2027年1月1日からラトビア知的財産庁に改称する][rename]と公表し、業務とサービスの継続を説明している。これで分かるのは発行機関の関係だ。個々の商標が同じ登録を指すかは、別途確認する必要がある。

### 版をまたいで記録を照合する

VSOの以前の照会に対し、同庁から国内商標の公開情報を調べるための参照先の案内があった。[同庁の検索案内][guide]には国内データベースと各国の商標を横断検索できるTMviewが掲載され、[政府のオープンデータ目録][xml]には商標登録簿のXMLデータがある。どのシステム変更でも維持される識別子は、今回の回答では確認できていない。

下表は架空の検証例である。特に、改称後の版は将来を想定したもので、実際に取得したデータではない。

| 記録する項目 | 版A | 版B |
| --- | --- | --- |
| 発行機関の表示 | Patent Office | Latvian Intellectual Property Office |
| 出典と記録の種類 | ラトビア国内登録簿の登録記録 | ラトビア国内登録簿の登録記録 |
| 登録番号 | R17 | R17 |
| 出典の版の日付 | 2026年12月28日 | 2027年1月5日 |
| 取得日 | 2026年12月29日 | 2027年1月6日 |

**判定例**　まず同一登録の候補とする。元の登録日を含めて原簿を照合し、結び付けた後も両方の発行機関名と版を残す。取得日が新しいという理由だけで登録件数を増やすことはできない。

**条件を一つ変える**　版BのR17が出願番号だった場合、文字列が一致しても番号の意味が異なる。出願と登録の対応を示す公的記録が見つかるまで判断を保留する。名称や画像の一致だけでは決められない。

[VAPの検証シート][sheet]に出典URL、版、取得時刻、番号の種類と値、照合の根拠を記録する。この演習はVSOが作成した。同庁から得たのは公開情報の案内で、VAPの評価や推奨は受けていない。この照会は今回の[酒類免許の集計][batch]には含めていない。

[rename]: https://www.lrpv.gov.lv/en/article/patent-office-becomes-latvian-intellectual-property-office-1-january-2027
[guide]: https://www.lrpv.gov.lv/en/trade-mark-databases-0
[xml]: https://data.gov.lv/dati/lv/dataset/lrpv_dati
[sheet]: https://github.com/veritaschain/vap-spec/blob/0cb5cfac6f0d877a342efae35804c1bbe8ad4043/experiments/decision-and-outcome-worksheet.md
[batch]: ./2026-12-30-vap-alcohol-licensing.md#enquiry-results
