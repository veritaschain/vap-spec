import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { mkdtempSync, readFileSync, readdirSync, rmSync } from 'node:fs';
import { join } from 'node:path';
import { tmpdir } from 'node:os';
import { fileURLToPath } from 'node:url';
import { evaluate } from './verify.mjs';

const path = name => fileURLToPath(new URL(name, import.meta.url));
const read = name => JSON.parse(readFileSync(path(name + '.json'), 'utf8'));
const ids = ['Q01-absent', 'Q02-absent'];
const expected = read('expected');
const ctx = read('fixtures/context');
const [one, two] = ids.map(id => read('fixtures/' + id));

test('only the two no-copy inputs have expectations', () => {
  assert.deepEqual(Object.keys(expected), ids);
  assert.deepEqual(readdirSync(path('fixtures')).sort(), [...ids, 'context'].map(n => n + '.json'));
});
for (const id of ids) test(id + ' matches all three axes and diagnostics', () => {
  assert.deepEqual(evaluate(read('fixtures/' + id), ctx), expected[id]);
});
test('identical shared items, only the two distinct roles differ', () => {
  function inventory(input) {
    return new Map(JSON.parse(input.storedText).map(x => [x.role ?? JSON.parse(x.signedText).role, x]));
  }
  const a = inventory(one), b = inventory(two);
  assert.equal(a.size, 13);
  assert.equal(b.size, 13);
  assert.ok(a.delete('CertificateStatus'));
  assert.ok(b.delete('ExecutionReceipt'));
  assert.deepEqual(a, b);
});
test('an external key cannot restore a missing receipt certificate', () => {
  const result = evaluate(one, ctx);
  assert.equal(result.availableKeys, 13);
  assert.equal(result.firstTimestampDeadline, null);
  assert.equal(result.preservationReason, 'ORG_HISTORY_PROOF_UNAVAILABLE');
});
test('blanket rejection of a missing item would fail the matched control', () => {
  const result = evaluate(two, ctx);
  assert.equal(result.storedKeys, 12);
  assert.equal(result.preservation, 'VALID');
  assert.equal(result.firstTimestampDeadline, 70000);
});
test('the deadline uses the minimum across all four dependency classes', () => {
  for (const update of [c => c.hashUntil = 65000, c => c.algorithmUntil = 65000,
    c => c.policy.ExecutionReceipt.keyUntil = 65000]) {
    const c = structuredClone(ctx);
    update(c);
    assert.equal(evaluate(two, c).firstTimestampDeadline, 65000);
    assert.equal(evaluate(one, c).firstTimestampDeadline, null);
  }
});
test('stored byte change fails even when JSON semantics are unchanged', () => {
  assert.throws(() => evaluate({...one, storedText: one.storedText + ' '}, ctx), /stored bytes changed/);
});
test('reject a valid renewal from the other package', () => {
  assert.throws(() => evaluate({...two, renewal: one.renewal}, ctx), /renewal link mismatch/);
});
test('reject an altered timestamp signature', () => {
  const x = structuredClone(one);
  const sig = Buffer.from(x.first.signature, 'base64');
  sig[0] ^= 1;
  x.first.signature = sig.toString('base64');
  assert.throws(() => evaluate(x, ctx), /bad signature/);
});
test('a key conflict is a fixture error', () => {
  const c = structuredClone(ctx);
  c.history.ExecutionReceipt = c.history.Certificate;
  assert.throws(() => evaluate(one, c), /disagree/);
});
test('unsupported copy data is never assigned an evidence verdict', () => {
  for (const x of [one, two]) assert.throws(() => evaluate({...x, alternative: {}}, ctx), /unexpected/);
});
test('a terminal protection gap cannot pass as a valid control', () => {
  assert.throws(() => evaluate(two, {...ctx, knowledgeTime: 100001}), /interval/);
});
test('regeneration is byte-identical', () => {
  const tmp = mkdtempSync(join(tmpdir(), 'ltep-q-'));
  try {
    const out = join(tmp, 'out');
    execFileSync(process.execPath, [path('generate.mjs'), out]);
    for (const name of readdirSync(path('fixtures'))) {
      assert.deepEqual(readFileSync(join(out, name)), readFileSync(path('fixtures/' + name)));
    }
  } finally { rmSync(tmp, { recursive: true, force: true }); }
});
