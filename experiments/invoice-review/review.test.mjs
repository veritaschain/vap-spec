import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';
import { test } from 'node:test';
import { fileURLToPath } from 'node:url';
import { examples } from './cases.mjs';
import { review } from './review.mjs';

const expected = JSON.parse(readFileSync(new URL('expected.json', import.meta.url)));
const { keys, cases } = examples();
const one = (id, input) => review(keys, { [id]: input })[id];
assert.deepEqual(Object.keys(cases).sort(), Object.keys(expected).sort());

for (const [id, answer] of Object.entries(expected)) {
  test(id + ' agrees with the published assessment', () => {
    assert.deepEqual(one(id, cases[id]), answer);
  });
}

test('a changed record fails signature verification even when the source is absent', () => {
  const s = structuredClone(cases.S2);
  s.match.text += ' ';
  assert.throws(() => one('S2', s), /Invalid signature/);
});

test('a key for another role cannot authenticate a valid statement', () => {
  assert.throws(() => review({ ...keys, matcher: keys.approver }, { S1: cases.S1 }), /Invalid signature/);
});

test('a different target result order leaves conflicts visible', () => {
  const input = structuredClone(cases.B4);
  input.results.reverse();
  assert.deepEqual(one('B4', input), expected.B4);
});

test('a grant for another task cannot fill the missing delegation', () => {
  assert.deepEqual(one('D3', { ...cases.D3, preparer: cases.D3.creator }), expected.D3);
});

test('a preparation for another payment leaves the ledger row unlinked', () => {
  const d = structuredClone(cases.D1);
  d.preparation.payment = 'P8';
  assert.deepEqual(one('D1', d), expected.D4);
});

test('the payee control keeps the posted row fixed and changes only the approved vendor', () => {
  assert.deepEqual(cases.A2.posting, cases.A4.posting);
  const a = JSON.parse(cases.A2.approval.text);
  const b = JSON.parse(cases.A4.approval.text);
  assert.notEqual(a.vendor, b.vendor);
  assert.deepEqual({ ...a, vendor: b.vendor }, b);
  assert.deepEqual(one('V1', cases.A4).differences, ['vendor']);
});

test('all four receipt comparisons use the same proof bytes', () => {
  for (const id of ['R2', 'R3', 'R4']) {
    assert.equal(JSON.stringify(cases[id].proof), JSON.stringify(cases.R1.proof));
  }
});

test('an invalid checkpoint signature stops both comparisons', () => {
  const r = structuredClone(cases.R3);
  r.proof.checkpoint.text += ' ';
  assert.throws(() => one('R3', r), /Invalid signature/);
});

test('an altered inclusion path is rejected even with no candidate statement', () => {
  const r = structuredClone(cases.R4);
  r.proof.inclusion.c = '00'.repeat(32);
  assert.throws(() => one('R4', r), /Inclusion path disagrees/);
});

test('a matching prefix cannot mask another path leading to a different current root', () => {
  const r = structuredClone(cases.R3);
  r.proof.consistency.reverse();
  r.proof.consistency[1].b = '00'.repeat(32);
  assert.throws(() => one('R3', r), /Consistency path disagrees/);
});

test('a missing proof is outside the exercise, even if a comparator is also missing', () => {
  const r = structuredClone(cases.R1);
  r.proof.consistency.pop();
  assert.throws(() => one('R1', r), /Outside fixed proof shape/);
});

test('a valid statement from a different run does not establish inclusion', () => {
  const other = examples();
  const input = { ...cases.R3, statement: other.cases.R3.statement };
  const trust = { ...keys, matcher: other.keys.matcher };
  assert.deepEqual(review(trust, { R3: input }).R3, { inclusion: 'mismatch', consistency: 'match' });
});

test('one export preserves common bytes and omits answers, private keys and the withheld source', () => {
  const cli = fileURLToPath(new URL('review.mjs', import.meta.url));
  const ids = ['S2', 'R1', 'R2', 'R3'];
  const text = execFileSync(process.execPath, [cli, '--evidence', ...ids], { encoding: 'utf8' });
  const packet = JSON.parse(text);
  assert.deepEqual(Object.keys(packet).sort(), ['cases', 'keys']);
  assert.deepEqual(Object.keys(packet.cases), ids);
  assert.doesNotMatch(text, /PRIVATE KEY|unitCents|calculation|not assessed/);
  assert.deepEqual(packet.cases.R1.proof, packet.cases.R3.proof);
  assert.deepEqual(review(packet.keys, packet.cases), Object.fromEntries(ids.map(id => [id, expected[id]])));
});

test('the published fixed receipt reproduces R1 through R4 with no new key generation', () => {
  const sample = JSON.parse(readFileSync(new URL('receipt-example.json', import.meta.url)));
  const { proof, statement, earlier, alternate } = sample;
  const supplied = {
    R1: { proof, statement, earlier: null },
    R2: { proof, statement, earlier: alternate },
    R3: { proof, statement, earlier },
    R4: { proof, statement: null, earlier },
  };
  const { R1, R2, R3, R4 } = expected;
  assert.deepEqual(review(sample.keys, supplied), { R1, R2, R3, R4 });
});
