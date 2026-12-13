// Receipt controls for the public LTEP-CA01 fixture. No external inputs or signing keys.
import assert from 'node:assert/strict';
import { createHash, createPublicKey, verify } from 'node:crypto';
import { readFileSync } from 'node:fs';
import test from 'node:test';

const sha256 = bytes => createHash('sha256').update(bytes).digest('hex');
const input = readFileSync(new URL('LTEP-CA01-inputs.txt', import.meta.url));
assert.equal(sha256(input), 'e5bf5018d58be8800b1564e7c509ff5e79598ef9c4b42e0ca6e85c7d9d12de5d');
const fixture = JSON.parse(input.toString('utf8'));
const firstId = 'original-preservation-receipt';
const renewalId = 'renewal-receipt';
const firstTime = '2030-04-15T10:03:00Z';
const renewalTime = '2033-04-15T12:00:00Z';

// Every control starts from the same pinned bytes. Only the three records on the
// preservation path are examined here. verify.mjs checks the entire edition.
const original = fixture.records.filter(record => record.id !== renewalId);
const signedBytes = record => Buffer.from(record.signed_text, 'utf8');
const signature = record => Buffer.from(record.signature_base64, 'base64');

function authentic(record, role) {
  assert.equal(record.key, role);
  const key = createPublicKey({
    key: Buffer.from(fixture.public_keys_spki_der_base64[role], 'base64'),
    format: 'der',
    type: 'spki',
  });
  assert.equal(key.asymmetricKeyType, 'ed25519');
  return verify(null, signedBytes(record), key, signature(record));
}

// A missing target leaves the link untested. Check the signature separately
// so that a valid renewal signature cannot conceal a broken earlier link.
function checkReceipt(receipt, role, field, target) {
  if (!receipt) return null;
  const fields = JSON.parse(receipt.signed_text);
  const linked = target
    ? fields[field] === target.id &&
      fields.object_sha256 === sha256(Buffer.concat([signedBytes(target), signature(target)]))
    : null;
  return { signed: authentic(receipt, role), linked };
}

function assess(records) {
  const byId = new Map(records.map(record => [record.id, record]));
  const approval = byId.get('change-approval');
  const first = byId.get(firstId);
  const renewal = byId.get(renewalId);
  const approvalOK = authentic(approval, 'release-approver-A');
  const initial = checkReceipt(first, 'archive-clock', 'observed_signed_object', approval);
  const extension = checkReceipt(renewal, 'renewal-archive', 'preserves', first);
  const firstOK = approvalOK && initial?.signed && initial.linked;
  const renewalOK = firstOK && extension?.signed && extension.linked;
  const firstAt = firstOK ? JSON.parse(first.signed_text).observed_at : null;
  const renewedAt = renewalOK ? JSON.parse(renewal.signed_text).observed_at : null;
  // CA01 stipulates a one-second clock tolerance.
  const existsBy = firstOK ? new Date(Date.parse(firstAt) + 1000).toISOString() : null;
  return { approvalOK, initial, extension, times: { firstAt, existsBy, renewedAt } };
}

function changeTime(records, id, time) {
  const copy = structuredClone(records);
  const target = copy.find(record => record.id === id);
  assert.equal(JSON.parse(target.signed_text).observed_at, time);
  assert.ok(time.endsWith(':00Z'));
  target.signed_text = target.signed_text.replace(time, time.replace(/:00Z$/, ':01Z'));
  return copy;
}

function flipSignatureBit(id) {
  const copy = structuredClone(fixture.records);
  const target = copy.find(record => record.id === id);
  const changed = signature(target);
  changed[0] ^= 1;
  target.signature_base64 = changed.toString('base64');
  return copy;
}

const good = { signed: true, linked: true };
const originalTimes = { firstAt: firstTime, existsBy: '2030-04-15T10:03:01.000Z', renewedAt: null };
const noTimes = { firstAt: null, existsBy: null, renewedAt: null };

test('the first receipt binds the signed approval before any renewal is considered', () => {
  assert.deepEqual(assess(original), {
    approvalOK: true, initial: good, extension: null, times: originalTimes,
  });
});

test('one changed second breaks the first signature while the approval digest still matches', () => {
  const result = assess(changeTime(original, firstId, firstTime));
  assert.deepEqual(result.initial, { signed: false, linked: true });
  assert.deepEqual(result.times, noTimes);
});

test('renewal preserves the first observation and its existence bound', () => {
  assert.deepEqual(assess(fixture.records), {
    approvalOK: true, initial: good, extension: good, times: { ...originalTimes, renewedAt: renewalTime },
  });
});

test('a signed renewal cannot repair a changed first receipt', () => {
  const result = assess(changeTime(fixture.records, firstId, firstTime));
  assert.deepEqual(result.initial, { signed: false, linked: true });
  assert.deepEqual(result.extension, { signed: true, linked: false });
  assert.deepEqual(result.times, noTimes);
});

test('a changed renewal time leaves only the first observation supported', () => {
  const result = assess(changeTime(fixture.records, renewalId, renewalTime));
  assert.deepEqual(result.extension, { signed: false, linked: true });
  assert.deepEqual(result.times, originalTimes);
});

test('without the first receipt the renewal target is unavailable for comparison', () => {
  const result = assess(fixture.records.filter(record => record.id !== firstId));
  assert.equal(result.initial, null);
  assert.deepEqual(result.extension, { signed: true, linked: null });
  assert.deepEqual(result.times, noTimes);
});

test('the first digest covers the approval signature as well as the message', () => {
  assert.deepEqual(assess(flipSignatureBit('change-approval')), {
    approvalOK: false, initial: { signed: true, linked: false }, extension: good, times: noTimes,
  });
});

test('the renewal digest covers the first signature even when both messages are unchanged', () => {
  assert.deepEqual(assess(flipSignatureBit(firstId)), {
    approvalOK: true, initial: { signed: false, linked: true },
    extension: { signed: true, linked: false }, times: noTimes,
  });
});

test('container order carries no timing information', () => {
  assert.deepEqual(assess(fixture.records.toReversed()), assess(fixture.records));
});
