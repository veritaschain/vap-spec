// Regression controls are deliberately outside the 12 scored claims.
import assert from 'node:assert/strict';
import { execFileSync, spawnSync } from 'node:child_process';
import { cpSync, mkdtempSync, readFileSync, readdirSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { evaluate, replay } from './verify.mjs';

const base = fileURLToPath(new URL('..', import.meta.url));
const node = (...argv) => execFileSync(process.execPath, argv, { cwd: base });
const read = name => readFileSync(join(base, name));
const get = name => JSON.parse(read('m-series/fixtures/' + name + '.json'));
const ctx = get('context'), r = replay();
const m1 = get('M01-control'), later = get('M01-variant');
const m2 = get('M02-control'), unilateral = get('M02-variant');
const axes = ['historicalAuthorization', 'currentAdmissibility', 'preservation'];
const verdicts = (x, c = ctx) => {
  const v = evaluate(x, c, r);
  return axes.map(k => v[k].outcome);
};
const V = 'VALID', X = 'INVALID', U = 'INDETERMINATE';
const P = ctx.firstProof.genTime + ctx.firstProof.accuracy;
assert.equal(P, 20000);
assert.equal(ctx.knowledgeTime, 90000);
assert.deepEqual([r.registration, r.inclusion], [V,V]);

const first = JSON.parse(m1.status.signedText);
assert.deepEqual([first.compromiseStart, first.discoveredAt, first.publishedAt], [P,75000,80000]);
assert.deepEqual(JSON.parse(later.status.signedText), { ...first, compromiseStart: P + 1 });
assert.deepEqual({ ...m1, status: later.status }, later);
assert.notEqual(m1.status.signature, later.status.signature);
assert.deepEqual(verdicts(m1), [V,X,V]);
assert.deepEqual(verdicts(later), [V,V,V]);

const copy = structuredClone(m2);
delete copy.transfer.signatures.old;
assert.deepEqual(copy, unilateral);
assert.deepEqual(verdicts(m2), [V,V,V]);
assert.deepEqual(verdicts(unilateral), [V,X,X]);
assert.deepEqual(verdicts(unilateral, { ...ctx, inventoryComplete: false }), [V,U,U]);
for (const x of [m1, later, m2, unilateral]) {
  const report = evaluate(x, ctx, r);
  assert.equal(report.statusSignature, 'MATCH');
  assert.equal(report.archiveSignature, 'MATCH');
  assert.equal(report.transfer.next, 'MATCH');
  assert.equal(report.transfer.old, x === unilateral ? 'ABSENT' : 'MATCH');
}

// A supplied but wrong signature, missing approval and incomplete evidence differ.
const wrong = structuredClone(m2);
wrong.transfer.signatures.old = wrong.transfer.signatures.next;
assert.equal(evaluate(wrong, ctx, r).transfer.reason, 'TRANSFER_SIGNATURE_MISMATCH');
const outgoingOnly = structuredClone(m2);
delete outgoingOnly.transfer.signatures.next;
assert.equal(evaluate(outgoingOnly, ctx, r).transfer.reason, 'NEW_ROOT_APPROVAL_ABSENT');
const wrongStatus = structuredClone(later);
wrongStatus.status.signature = m1.status.signature;
assert.deepEqual(verdicts(wrongStatus), [V,X,V]);
const wrongArchive = structuredClone(m2);
wrongArchive.archive.signature = m2.status.signature;
assert.deepEqual(verdicts(wrongArchive), [V,V,X]);

const expected = JSON.parse(read('m-series/expected.json'));
const one = node('run-round.mjs', 'm');
assert.deepEqual(node('run-round.mjs', 'm'), one);
assert.deepEqual(one, read('local-results/m-series.json'));
const full = JSON.parse(node('run-round.mjs'));
assert.deepEqual(full.input_identity_failures, []);
assert.deepEqual(full.checks, { MATCH: 38, DIVERGE: 0, UNCONFIRMED: 0 });
assert.deepEqual(full.series.R, JSON.parse(read('local-results/full.json')));
assert.deepEqual(full.series.M, JSON.parse(one).series.M);
assert.deepEqual(full.series.M.checks, { MATCH: 12, DIVERGE: 0, UNCONFIRMED: 0 });
assert.deepEqual(full.series.M.observations.map(o => o.case_id), Object.keys(expected.cases));
const temp = mkdtempSync(join(tmpdir(), 'ltep-m-'));
try {
  const regen = join(temp, 'regen');
  node('m-series/generate.mjs', regen);
  assert.deepEqual(readdirSync(regen).sort(), readdirSync(join(base, 'm-series/fixtures')).sort());
  for (const name of readdirSync(regen)) {
    assert.deepEqual(readFileSync(join(regen, name)), read('m-series/fixtures/' + name));
  }
  // Test the reporter on a disposable copy, leaving the published bytes untouched.
  for (const file of ['SHA256SUMS', 'verify.mjs', 'codec.mjs', 'run-round.mjs', 'm-series',
                      'fixtures/context.json', 'fixtures/R01-complete']) {
    cpSync(join(base, file), join(temp, file), { recursive: true });
  }
  const run = () => spawnSync(process.execPath, ['run-round.mjs', 'm'], { cwd: temp });
  const exp = join(temp, 'm-series/expected.json');
  expected.cases['M01-variant'].currentAdmissibility[1] = 'WRONG_REASON';
  writeFileSync(exp, JSON.stringify(expected));
  const mismatch = run();
  assert.equal(mismatch.status, 1);
  assert.equal(JSON.parse(mismatch.stdout).checks.DIVERGE, 1);
  writeFileSync(exp, read('m-series/expected.json'));
  rmSync(join(temp, 'm-series/fixtures/M02-variant.json'));
  const incomplete = run();
  assert.equal(incomplete.status, 2);
  assert.equal(JSON.parse(incomplete.stdout).series.M.execution, 'ERROR');
  assert.equal(JSON.parse(incomplete.stdout).checks.UNCONFIRMED, 12);
} finally {
  rmSync(temp, { recursive: true, force: true });
}
console.log('PASS: M01/M02 controls, exact deltas, signatures, three axes, regeneration, reporting and R+M 38/38');
