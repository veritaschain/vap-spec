# Can an auditor replay registration after a key rollover?

**16 December 2026 · VSO research note** · [日本語](#日本語)

The [5 December question][question] asked how an offline auditor could recover
the policy and authentication evidence for one Signed Statement after the
service had changed its keys and policy. The [16 December reply][example]
shows where to start in SAG-CTR. The signed payload contains a
`Metadata.RegPolicy` identifier for the policy in effect at submission approval.

That identifier gives an auditor a reference to follow. To replay the checks,
the auditor also needs to establish which policy applied **at registration**.
For example, a service might commit a policy change between approval and
registration. The identifier alone cannot resolve that ordering question.

## What the updated public example establishes

A [later reply on 16 December][update] points to a new policy declaration.
VSO fetched the [JSON label][label], followed its `DownloadLocation` to a
[PDF][pdf] and downloaded the [COSE statement][cose] separately. VSO hashed
each response body below without re-encoding it.

| Public file | Bytes | SHA-256 |
| --- | ---: | --- |
| PDF | 3,694,278 | `2a7064c066f0b0fc9ce6c12ea5657ca1c50e74103840773d82f8c8d2bd7a4491` |
| COSE statement | 1,194 | `187cb01b106ee9c9cadf089257d97bd2b85d6e1ccbfcf13766deae650f6702e2` |

The statement hash matches the entry ID in its URL. VSO decoded the embedded
JSON payload with Python and `cbor2` 6.3.0. The PDF hash matches the label’s
`ProductID`, the identifier in `Metadata.RegPolicy` and `Metadata.subject`
(after removing `ztdnaid:`), and `Statement.ObjectDNAID`, ignoring hex case.
The earlier example used a different policy identifier. This comparison covers
the updated declaration only.

The PDF is US Patent 11,374,961 B2. The declaration also names a separate
text file in `Statement.EvidenceFileName` and supplies an `EvidenceFileHash`.
The reply describes auditor access through an Evidence Locker. VSO did not
access that file. Which document records the rules the Gatekeeper applied,
and what evidence would establish that those rules were in force at registration?

These are two byte comparisons. VSO did not verify the COSE signature,
validate a Receipt, authenticate the issuer or reproduce the registration
checks.

## Evidence to request for one registration

| Question | What would let an auditor answer it? |
| --- | --- |
| Which policy applied? | The policy record and evidence of its position relative to the registration and any intervening updates. |
| Can the auditor recover that version offline? | The exact policy bytes, an authenticated binding from the reference to that version, and a check against any recorded digest. A digest alone cannot supply missing bytes. |
| Can the auditor repeat issuer authentication after rollover? | The original Signed Statement and the issuer keys, trust anchors and other authentication material required by the policy at registration. |
| What did the Receipt establish? | Check inclusion separately with the relevant service key and entry rule. A successful inclusion check leaves the preceding questions open. |

[RFC 9943 §5.1.1.1][policy] covers policy and trust-anchor registration and
which policy to apply. [§5.1.1.2][audit] covers the information an auditor
needs to reproduce the checks. [VAP Framework -04 §4.3.2][vap] distinguishes
batch inclusion from issuer attribution. The [list question][question] asks
how to make that assessment offline. The metadata field comes from the
SAG-CTR example.

The [initial response][first] describes the implementation's capabilities.
The public examples leave the offline replay questions open. This note
introduces no new VAP or SCITT requirement.

The [17 December follow-up][report] explains how the policy owner’s document is
identified and which checks VSO could report from the public files.

## 日本語

[12月5日の質問][question]では、サービスが鍵とポリシーを更新した後、オフラインの監査人が
特定の署名済みステートメントの登録時に使われたポリシーと認証資料をどう復元できるかを尋ねた。
[12月16日に公開されたSAG-CTRの例][example]では、提出承認時のポリシーを示す識別子が
署名対象の `Metadata.RegPolicy` に入る。

この識別子を手掛かりに、**登録時点**で適用されたポリシーを確かめる必要がある。
たとえば、提出の承認から登録までの間にポリシーが更新された場合、識別子だけでは
更新と登録の前後関係を判定できない。

### 更新後の公開例で確認できたこと

[12月16日の続報][update]で示された新しい登録記録について、VSOは[ラベルのJSON][label]の
`DownloadLocation` から[PDF][pdf]を取得し、[COSE形式のステートメント][cose]も別に取得した。
上の表は、両ファイルを再符号化せずに計算したSHA-256とバイト数を示す。

ステートメントのハッシュ値はURLのエントリーIDと一致した。Pythonと `cbor2` 6.3.0で
ペイロードのJSONを取り出したところ、PDFのハッシュ値はラベルの `ProductID`、
`Metadata.RegPolicy` と `Metadata.subject` の識別子、`Statement.ObjectDNAID` と一致した。
比較時には `ztdnaid:` の接頭辞を除き、16進表記の大文字と小文字を同一視した。
最初の例のポリシー識別子は異なるため、照合結果は更新後の記録に限る。

PDFは米国特許第11,374,961号（B2）だった。ステートメントには別のテキストファイルの名前と
ハッシュ値もある。公開回答では監査人がEvidence Lockerから資料を入手できると説明している。
実際に適用した規則をどの文書が記録し、登録時点で有効だったことを何で確認できるかは未解決。

今回の照合は公開ファイル2点のバイト列に限る。VSOは保管されたテキストファイルを取得していない。
COSE署名や受領証の検証、発行者の認証、登録時の検査の再現も行っていない。

### 登録1件の検査を再現するための資料

| 確かめたいこと | 監査で確認する資料 |
| --- | --- |
| 登録時に適用されたポリシー | ポリシーの記録と、途中の更新を含む登録順序を確かめられる証拠。 |
| 当時の版をオフラインで復元できるか | 当時の原文と、識別子がその版を指すと確認できる証拠。記録済みのハッシュ値があれば照合する。ハッシュ値だけでは原文を復元できない。 |
| 鍵の更新後も発行者の認証を再現できるか | 元の署名済みステートメントと、登録時のポリシーが要求した発行者の鍵、トラストアンカーなどの認証資料。 |
| 受領証で何を確認できるか | 該当するサービスの鍵と登録エントリーの規則を使い、ログへの包含を別に検証する。包含を確認しても、上の3点は未確認のまま残る。 |

[RFC 9943の5.1.1.1節][policy]はポリシーとトラストアンカーの登録および適用するポリシーの選択を、
[5.1.1.2節][audit]は登録時の検査を再現するための情報を扱う。
[VAP Framework -04の4.3.2節][vap]はバッチへの包含と発行者への帰属を区別している。
[メーリングリストへの質問][question]はオフラインでの監査を想定した。上記のフィールド名はSAG-CTRの公開例による。

[最初の回答][first]は実装側の説明として記録した。VAPやSCITTの要件に変更はない。

[12月17日の続報][report-ja]では、ポリシー文書の識別方法と、
公開ファイルだけでVSOが確認できた範囲を整理した。

[report]: ../2026-12-17/registration-check-reporting.md
[report-ja]: ../2026-12-17/registration-check-reporting.md#日本語
[question]: https://mailarchive.ietf.org/arch/msg/scitt/Wj6yWQ-WgKpHr_gVZgtlTYF9XRc/
[first]: https://mailarchive.ietf.org/arch/msg/scitt/ppL4AQtSI1P-9LT2WbC1EaOVWvs/
[example]: https://mailarchive.ietf.org/arch/msg/scitt/ly0aFnruK70kzBKhhZP7kAoJNPE/
[policy]: https://www.rfc-editor.org/rfc/rfc9943.html#section-5.1.1.1
[audit]: https://www.rfc-editor.org/rfc/rfc9943.html#section-5.1.1.2
[vap]: https://datatracker.ietf.org/doc/html/draft-kamimura-vap-framework-04#section-4.3.2
[update]: https://mailarchive.ietf.org/arch/msg/scitt/x2-0eqTotpBdEoMSgMyWAq1g6Ao/
[label]: https://softwareassuranceguardian.com/labellink/getTrustedProductLabel?ProductID=2A7064C066F0B0FC9CE6C12EA5657CA1C50E74103840773D82F8C8D2BD7A4491
[pdf]: https://patentimages.storage.googleapis.com/45/30/cf/29cc01c07c21b1/US11374961.pdf
[cose]: https://sebbi.pro/entries/187cb01b106ee9c9cadf089257d97bd2b85d6e1ccbfcf13766deae650f6702e2/statement
