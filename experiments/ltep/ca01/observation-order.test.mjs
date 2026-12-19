// VSO offline comparison. Extra observations are assumptions, never signed CA01 records.
import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { readFileSync } from 'node:fs';
import test from 'node:test';

const sha256 = bytes => createHash('sha256').update(bytes).digest('hex');
const input = readFileSync(new URL('LTEP-CA01-inputs.txt', import.meta.url));
assert.equal(sha256(input), 'e5bf5018d58be8800b1564e7c509ff5e79598ef9c4b42e0ca6e85c7d9d12de5d');
const records = new Map(JSON.parse(input).records.map(r => [r.id, r]));
const fields = id => JSON.parse(records.get(id).signed_text);
function signedDigest(id) {
  const record = records.get(id);
  return sha256(Buffer.concat([
    Buffer.from(record.signed_text, 'utf8'), Buffer.from(record.signature_base64, 'base64'),
  ]));
}

const approval = signedDigest('change-approval');
const archive = fields('original-preservation-receipt');
const deployment = fields('deployment-event');
assert.equal(archive.object_sha256, approval);
assert.equal(deployment.observed_at, '2030-04-15T10:00:00Z');
const tolerance = 1000; // Each UTC clock can be off by up to one second, endpoints included.

// Every trial retains the original archive receipt. A later sighting cannot date creation.
function compare(extra = []) {
  const observations = [archive, ...extra].filter(row => row.object_sha256 === approval);
  const upperBound = Math.min(...observations.map(row => Date.parse(row.observed_at) + tolerance));
  const earliestDeployment = Date.parse(deployment.observed_at) - tolerance;
  assert.ok(Number.isFinite(upperBound));
  return {
    existsBy: new Date(upperBound).toISOString(),
    strictlyEarlier: upperBound < earliestDeployment ? 'established' : 'unresolved',
  };
}

function sighting(time, object = approval) {
  return { observed_at: '2030-04-15T' + time + 'Z', object_sha256: object };
}

test('Original receipt bounds existence without ordering it before the deployment observation', () => {
  assert.deepEqual(compare(), { existsBy: '2030-04-15T10:03:01.000Z', strictlyEarlier: 'unresolved' });
});

test('Three seconds of separation leave a one-second gap between the intervals', () => {
  assert.deepEqual(compare([sighting('09:59:57')]),
    { existsBy: '2030-04-15T09:59:58.000Z', strictlyEarlier: 'established' });
});

test('Two seconds of separation allow equal times at the shared endpoint', () => {
  assert.deepEqual(compare([sighting('09:59:58')]),
    { existsBy: '2030-04-15T09:59:59.000Z', strictlyEarlier: 'unresolved' });
});

test('One second of separation allows overlapping observations', () => {
  assert.deepEqual(compare([sighting('09:59:59')]),
    { existsBy: '2030-04-15T10:00:00.000Z', strictlyEarlier: 'unresolved' });
});

test('An earlier sighting of the signed manifest leaves the approval bound unchanged', () => {
  const manifest = signedDigest('release-manifest');
  assert.notEqual(approval, manifest);
  assert.deepEqual(compare([sighting('09:59:57', manifest)]), compare());
});
