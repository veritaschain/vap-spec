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

VSO reviewed the [initial response][first] and the [worked example][example].
VSO has not run SAG-CTR or replayed a registration from its records. The
questions above describe evidence to examine. They imply no finding about
what the implementation retains and introduce no new VAP or SCITT requirement.

## 日本語

[12月5日の質問][question]では、サービスが鍵とポリシーを更新した後、オフラインの監査人が
特定の署名済みステートメントの登録時に使われたポリシーと認証資料をどう復元できるかを尋ねた。
[12月16日に公開されたSAG-CTRの例][example]では、提出承認時のポリシーを示す識別子が
署名対象の `Metadata.RegPolicy` に入る。

この識別子を手掛かりに、**登録時点**で適用されたポリシーを確かめる必要がある。
たとえば、提出の承認から登録までの間にポリシーが更新された場合、識別子だけでは
更新と登録の前後関係を判定できない。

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

VSOが確認した範囲は、公開された[最初の回答][first]と[具体例][example]まで。
SAG-CTRの実行や登録時の検査の再現は行っていない。実装が何を保存しているかについての判断は保留し、
VAPやSCITTの要件は変更しない。

[question]: https://mailarchive.ietf.org/arch/msg/scitt/Wj6yWQ-WgKpHr_gVZgtlTYF9XRc/
[first]: https://mailarchive.ietf.org/arch/msg/scitt/ppL4AQtSI1P-9LT2WbC1EaOVWvs/
[example]: https://mailarchive.ietf.org/arch/msg/scitt/ly0aFnruK70kzBKhhZP7kAoJNPE/
[policy]: https://www.rfc-editor.org/rfc/rfc9943.html#section-5.1.1.1
[audit]: https://www.rfc-editor.org/rfc/rfc9943.html#section-5.1.1.2
[vap]: https://datatracker.ietf.org/doc/html/draft-kamimura-vap-framework-04#section-4.3.2
