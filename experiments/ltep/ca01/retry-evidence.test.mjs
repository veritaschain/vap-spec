// Offline VSO trial. The operation, attempts and start receipts exist only in this model.
import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { readFileSync } from 'node:fs';
import test from 'node:test';

const sha256 = bytes => createHash('sha256').update(bytes).digest('hex');
const input = readFileSync(new URL('LTEP-CA01-inputs.txt', import.meta.url));
assert.equal(sha256(input), 'e5bf5018d58be8800b1564e7c509ff5e79598ef9c4b42e0ca6e85c7d9d12de5d');
const fixture = JSON.parse(input);
const signed = id => fixture.records.find(r => r.id === id).signed_text;
const approval = JSON.parse(signed('change-approval'));
const manifest = JSON.parse(signed('release-manifest'));
const deployment = JSON.parse(signed('deployment-event'));
const runtime = JSON.parse(signed('runtime-event'));
const bytes = Buffer.from(fixture.synthetic_artifact_base64, 'base64');
const target = {
  operation: 'launch-1', environment: approval.environment,
  manifest: approval.manifest_sha256, artifact: manifest.artifact_sha256,
};

test('the published digests agree but the runtime row has no attempt identifier', () => {
  assert.equal(target.manifest, sha256(signed('release-manifest')));
  assert.equal(target.manifest, deployment.manifest_sha256);
  assert.equal(target.artifact, sha256(bytes));
  assert.equal(target.artifact, deployment.loaded_artifact_sha256);
  assert.equal(target.artifact, runtime.loaded_artifact_sha256);
  assert.equal(runtime.event, 'workload_started');
  assert.deepEqual(Object.keys(runtime).sort(),
    ['environment', 'event', 'loaded_artifact_sha256', 'model', 'observed_at', 'release', 'version']);
});

// One logical operation, two sequential calls. The first reply never reaches the caller.
// The destination can return an earlier success without starting another workload.
function trial(firstArrives, reuseResult) {
  const receipts = [];
  let current;
  function deliver(attempt) {
    if (!current || !reuseResult) {
      current = { environment: manifest.environment, artifact: sha256(bytes) };
      receipts.push({
        ...current, operation: target.operation, manifest: sha256(signed('release-manifest')),
        attempt, start: 'S' + (receipts.length + 1),
      });
    }
    return 'ok';
  }
  if (firstArrives) deliver('A');
  const replies = ['timeout', deliver('B')];
  return { visible: { replies, current }, receipts };
}

const retryOnly = trial(false, true);
const firstOnly = trial(true, true);
const both = trial(true, false);

// Review only the supplied destination rows for this operation. Each simulated start in the
// model gets a unique ID. Redelivery preserves that ID and its original attempt.
// A missing attempt leaves attribution open. Reject conflicting evidence for the same ID.
function assess(rows, complete = false) {
  const byStart = new Map();
  for (const row of rows) {
    if (typeof row.start !== 'string' || !row.start.trim() ||
        Object.keys(target).some(k => row[k] !== target[k])) return null;

    const previous = byStart.get(row.start);
    if (row.attempt !== undefined && !['A', 'B'].includes(row.attempt)) return null;
    if (previous && row.attempt && previous !== row.attempt) return null;
    byStart.set(row.start, previous ?? row.attempt ?? null);
  }
  return {
    observed: byStart.size,
    total: complete === true ? byStart.size : null,
    byStart: Object.fromEntries(byStart),
  };
}

const once = { observed: 1, total: 1, byStart: { S1: 'A' } };
const twice = { observed: 2, total: 2, byStart: { S1: 'A', S2: 'B' } };

test('a timeout, retry success and the final loaded bytes fit three different histories', () => {
  assert.deepEqual(retryOnly.visible, firstOnly.visible);
  assert.deepEqual(retryOnly.visible, both.visible);
  assert.deepEqual(retryOnly.visible.replies, ['timeout', 'ok']);
  assert.equal(both.visible.current.artifact, runtime.loaded_artifact_sha256);
  assert.deepEqual(assess(firstOnly.receipts, true), once);
  assert.deepEqual(assess(retryOnly.receipts, true), { ...once, byStart: { S1: 'B' } });
  assert.deepEqual(assess(both.receipts, true), twice);
});

test('dropping the attempt preserves the count while losing attribution', () => {
  const omitAttempt = ({ attempt, ...rest }) => rest;
  const reduced = firstOnly.receipts.map(omitAttempt);
  assert.deepEqual(reduced, retryOnly.receipts.map(omitAttempt));
  assert.deepEqual(assess(reduced, true), { ...once, byStart: { S1: null } });
  for (const rows of [[...reduced, ...firstOnly.receipts], [...firstOnly.receipts, ...reduced]]) {
    assert.deepEqual(assess(rows, true), once);
  }
});

test('the same partial evidence fits one start or two', () => {
  const prefix = both.receipts.slice(0, 1);
  assert.deepEqual(prefix, firstOnly.receipts);
  assert.deepEqual(assess(prefix), { ...once, total: null });
  assert.deepEqual(assess(both.receipts.slice(1)), { observed: 1, total: null, byStart: { S2: 'B' } });
  assert.deepEqual(assess([]), { observed: 0, total: null, byStart: {} });
  assert.deepEqual(assess([], true), { observed: 0, total: 0, byStart: {} });
  assert.deepEqual(assess(both.receipts), { ...twice, total: null });
});

test('replaying a receipt preserves the count even when the export is reordered', () => {
  const [a, b] = both.receipts;
  assert.deepEqual(assess([a, { ...a }], true), once);
  assert.deepEqual(assess([a, { ...a }]), { ...once, total: null });
  assert.deepEqual(assess([b, a, { ...b }], true), twice);
});

test('one attempt can produce two distinct starts', () => {
  const [a] = firstOnly.receipts;
  assert.deepEqual(assess([a, { ...a, start: 'S2' }], true), { ...twice, byStart: { S1: 'A', S2: 'A' } });
});

test('a reused start ID with conflicting attempts invalidates the comparison in either order', () => {
  const [a, b] = both.receipts;
  const conflict = { ...b, start: a.start };
  for (const rows of [[a, conflict], [conflict, a], [a, b, conflict]]) {
    assert.equal(assess(rows, true), null);
  }
});

test('unknown attempts, missing start IDs and conflicting release evidence block the count', () => {
  const [a] = firstOnly.receipts;
  for (const key of [...Object.keys(target), 'start']) {
    const missing = { ...a };
    delete missing[key];
    assert.equal(assess([missing], true), null, key);
    const changed = { ...a, [key]: key === 'start' ? ' ' : 'other' };
    assert.equal(assess([a, changed], true), null, key);
  }
  for (const attempt of ['other', '', null]) assert.equal(assess([{ ...a, attempt }], true), null);
});
