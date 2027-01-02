# BE-01: commitment for a blind examination of enforcement evidence

**1 January 2027** · First-party record by VeritasChain Standards Organization (VSO),
operated by VeritasChain Co., Ltd. Prepared with AI assistance. Not independently
reviewed. [日本語](#日本語)

VSO has prepared a synthetic examination package, **BE-01 version 1.0**. It follows
the third test in the [first-party results for LTEP-CA01](first-party-results.md#deployment-controls).
That test left one question open: can a reviewer tell a blocked attempt from a gap in
observation, from the records alone?

This note fixes the package before anyone outside VSO sees it. When it was first
published, on 1 January 2027, it gave digests only.

**Update, 2 January 2027.** The [examiner's files](be-01/) are now public, so that an
examiner can download them. They were published after the digests below and match the
first one: run `sha256sum -c MANIFEST.sha256` in that directory, then hash
`MANIFEST.sha256` itself. The answer key and the generator are still not public.

## Digests

| Item | SHA-256 |
| --- | --- |
| `MANIFEST.sha256`, which lists the 12 files given to the examiner | `76e990c857f8b46ae9209a908fdf90b7dcb6037a2f454d272417f65c4c0294a6` |
| Answer key, not given to the examiner | `3e80f7c52cdfd51f2d765f0b535c4a74e996cb699fba67939b721439dae167da` |
| Generator, not given to the examiner | `4d0bbc789f74c7792db8f6e0684bc632eb99be0b769fc271762da45786f5234c` |

The examiner receives a README, the rubric, an answer sheet, an optional checker, four
public test keys and 7 record sets holding 64 signed records. Each set concerns
one deployment attempt. How many sets call for each conclusion is not stated here or in
the package.

The answer key contains 32 random bytes, so its digest cannot be matched by guessing the
key's content. With those bytes, the generator reproduces every file of the package byte
for byte.

## What this establishes

- The rubric, the record sets and the answer key existed in this form when this note was
  committed. The time is the commit time recorded by GitHub. VSO has no separate
  timestamp for it.
- If VSO later publishes the package, anyone can recompute the three digests.

## What this does not establish

- That an examination took place, or what it found. When this note was written, no
  examiner had received the package.
- Anything about the Verifiable AI Provenance Framework (VAP). The package is not a
  conformance exercise and changes no requirement. VAP makes records auditable and
  attributable after the fact. It blocks nothing.
- Anything about a real system. Every record, party and key is synthetic.
- That the rubric is right. VSO wrote it. VSO derived the expected conclusions twice
  from the records, and both derivations are first-party. Nobody outside VSO has
  attempted the sets. An examiner may disagree with the rubric or the key, and VSO will
  record the disagreement in the examiner's words.

## How a result would be described

BE-01 does not test VAP or VCP material. VSO will not count a BE-01 result under either
count in the [proposed counting criteria, revision 2](../../../disclosures/2026-12-29-counting-criteria-revision-2.md),
whatever tools the examiner uses. Those criteria are not adopted. With the examiner's
written approval of the exact text, a result may be listed by name as a review.

## Changes

If the rubric or a record set changes before the package is sent, VSO will publish a new
commitment and keep this one.

## 日本語

VSO は、合成データによる試験一式 **BE-01 第1.0版** を用意しました。LTEP-CA01 の
[第一者による結果](first-party-results.md#deployment-controls)の3番目の試験に続くものです。問いは、
記録だけから、止められた試行と観測の抜けを見分けられるか、です。

この文書は、VSO の外の人が一式を見る前に、その内容を固定するためのものです。2027年1月1日の
公開時点では、上の表の SHA-256 ダイジェスト3つだけを載せました。

**2027年1月2日の追記**：試験者が取得できるように、[受験者用のファイル](be-01/)を公開しました。
ダイジェストより後の公開で、表の1つ目と一致します。解答キーと生成スクリプトは公開していません。

- **示すこと**：採点基準、記録、解答キーが、このコミットの時点でこの形で存在していたこと。
  時刻は GitHub が記録したコミット時刻で、VSO は別の時刻証明を持っていません。
- **示さないこと**：試験が行われたこと、その結果、VAP についての何らかの結論、実在のシステムに
  ついての何らかの結論、採点基準が正しいこと。VAP は記録を後から監査し、帰属を確かめられるように
  するもので、何かを止めるものではありません。
- **結果の扱い**：BE-01 は VAP や VCP の資料を試すものではありません。VSO は、その結果を
  [集計基準の改訂案2](../../../disclosures/2026-12-29-counting-criteria-revision-2.md)（未採択）の
  どちらの件数にも数えません。試験者が文面を書面で承認した場合に限り、レビューとして名前を
  挙げることがあります。
- **変更**：送付前に採点基準か記録を変える場合は、新しいコミットメントを公開し、この文書は
  残します。
