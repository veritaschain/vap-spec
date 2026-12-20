// VSO trial. The signed approval identifies the subject of a hypothetical status lookup.
import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { readFileSync } from 'node:fs';
import test from 'node:test';

const sha256 = bytes => createHash('sha256').update(bytes).digest('hex');
const input = readFileSync(new URL('LTEP-CA01-inputs.txt', import.meta.url));
assert.equal(sha256(input), 'e5bf5018d58be8800b1564e7c509ff5e79598ef9c4b42e0ca6e85c7d9d12de5d');
const { records } = JSON.parse(input);
const approval = records.find(r => r.id === 'change-approval');
const subject = sha256(Buffer.concat([
  Buffer.from(approval.signed_text), Buffer.from(approval.signature_base64, 'base64'),
]));
const receipt = records.find(r => r.id === 'original-preservation-receipt');
assert.equal(subject, JSON.parse(receipt.signed_text).object_sha256);

// Exact trial ticks. Version 1 permits use. Version 2 withdraws it from tick 10 inclusive.
const attempt = 'lookup-1';
const decisionAt = 12;
const history = { withdrawnAt: 10 };
const request = { attempt, subject, sentAt: 6 };
const active = { version: 1, readAt: 8, receivedAt: 11 };
const withdrawn = { version: 2, readAt: 10, receivedAt: 11 };

// One lookup at most per attempt. Coverage refers to outbound requests up to the decision.
// A captured exchange may contain a response that arrived after that decision.
function review(rows, coverage, authority) {
  if (rows.some(row => typeof row?.attempt !== 'string' || !row.attempt.trim())) {
    return { lookup: 'ambiguous' };
  }
  const matches = rows.filter(row => row.attempt === attempt);
  if (!matches.length) return { lookup: coverage === 'complete' ? 'none in scope' : 'unknown' };
  const [{ subject: target, sentAt, response }] = matches;
  if (matches.length !== 1 || target !== subject || !Number.isSafeInteger(sentAt) ||
      sentAt < 0 || sentAt >= decisionAt) return { lookup: 'ambiguous' };
  if (response == null) return { lookup: 'observed', arrival: 'unknown' };

  const { version, readAt, receivedAt } = response;
  if (![1, 2].includes(version) ||
      !Number.isSafeInteger(readAt) || !Number.isSafeInteger(receivedAt) ||
      readAt < sentAt || receivedAt < readAt) return { lookup: 'ambiguous' };
  const arrival = receivedAt < decisionAt ? 'before' : receivedAt > decisionAt ? 'after' : 'tied';
  function compare(at) {
    if (!Number.isSafeInteger(authority?.withdrawnAt)) return 'unknown';
    const effective = at < authority.withdrawnAt ? 1 : 2;
    return version === effective ? 'matches' : 'differs';
  }
  return { lookup: 'observed', arrival, atRead: compare(readAt), atDecision: compare(decisionAt) };
}

test('an empty capture establishes no request only with complete coverage', () => {
  const other = { ...request, attempt: 'retry', response: withdrawn };
  for (const rows of [[], [other]]) {
    assert.deepEqual(review(rows, 'partial', history), { lookup: 'unknown' });
    assert.deepEqual(review(rows, 'complete', history), { lookup: 'none in scope' });
  }
});

test('a request alone leaves delivery unknown even with complete request coverage', () => {
  for (const coverage of ['complete', 'partial']) {
    assert.deepEqual(review([request], coverage, history), { lookup: 'observed', arrival: 'unknown' });
  }
});

test('the same old answer can be current at read time or already stale', () => {
  for (const [readAt, atRead] of [[8, 'matches'], [10, 'differs']]) {
    const response = { ...active, readAt };
    assert.deepEqual(review([{ ...request, response }], 'complete', history), {
      lookup: 'observed', arrival: 'before', atRead, atDecision: 'differs',
    });
  }
});

test('a matching answer can arrive before, at or after the decision', () => {
  for (const [receivedAt, arrival] of [[11, 'before'], [12, 'tied'], [13, 'after']]) {
    const response = { ...withdrawn, receivedAt };
    assert.deepEqual(review([{ ...request, response }], 'partial', history), {
      lookup: 'observed', arrival, atRead: 'matches', atDecision: 'matches',
    });
  }
});

test('without the authority history the observer can still establish delivery', () => {
  for (const authority of [null, {}]) {
    assert.deepEqual(review([{ ...request, response: active }], 'complete', authority), {
      lookup: 'observed', arrival: 'before', atRead: 'unknown', atDecision: 'unknown',
    });
  }
});

test('a later withdrawal leaves the earlier comparison intact', () => {
  const rows = [{ ...request, response: active }];
  for (const [withdrawnAt, atDecision] of [[12, 'differs'], [13, 'matches']]) {
    assert.deepEqual(review(rows, 'complete', { withdrawnAt }), {
      lookup: 'observed', arrival: 'before', atRead: 'matches', atDecision,
    });
  }
});

test('duplicate exchanges, conflicting subjects and invalid observations are ambiguous', () => {
  const row = { ...request, response: withdrawn };
  for (const rows of [
    [{ ...row, attempt: undefined }], [row, { ...row, attempt: ' ' }],
    [row, row], [{ ...row, subject: sha256('other approval') }],
    [{ ...row, sentAt: -1 }], [{ ...row, sentAt: decisionAt }],
    [{ ...row, response: { ...withdrawn, readAt: 5 } }],
    [{ ...row, response: { ...withdrawn, receivedAt: 9 } }],
    [{ ...row, response: { ...withdrawn, receivedAt: null } }],
    [{ ...row, response: { ...withdrawn, version: 3 } }],
  ]) {
    assert.deepEqual(review(rows, 'complete', history), { lookup: 'ambiguous' });
  }
});

test('the same lookup and allow decision leave reliance on the answer open', () => {
  // Reset the attempt on each run. Hold the authority, subject and all three lookup ticks fixed.
  const enforce = version => version === 1 ? 'allow' : 'refuse';
  const advisory = () => 'allow';
  function observe(gate, version) {
    const row = { ...request, response: { ...withdrawn, version } };
    return { row, decision: gate(row.response.version) };
  }

  const stale = observe(enforce, 1);
  assert.deepEqual(stale, observe(advisory, 1));
  assert.equal(stale.decision, 'allow');
  assert.equal(review([stale.row], 'complete', history).atDecision, 'differs');

  const current = observe(enforce, 2);
  assert.equal(review([current.row], 'complete', history).atDecision, 'matches');
  assert.equal(current.decision, 'refuse');
  assert.equal(observe(advisory, 2).decision, 'allow');
});

// A separate trial uses the same signed object. One authoritative observation per
// covered tick, after all changes at that tick. Status is constant until the next tick.
const windowTicks = [8, 9, 10, 11, 12];
function standing(rows) {
  const states = new Map();
  for (const row of rows) {
    if (row?.subject !== subject || !windowTicks.includes(row.tick) ||
        !['active', 'suspended'].includes(row.state)) return null;
    if (states.has(row.tick) && states.get(row.tick) !== row.state) return null;
    states.set(row.tick, row.state);
  }
  // Even a partial capture can disprove uninterrupted authority.
  const interrupted = [...states.values()].includes('suspended');
  return {
    atDecision: states.get(decisionAt) ?? 'unknown',
    uninterrupted: interrupted ? 'no' : states.size === windowTicks.length ? 'yes' : 'unknown',
  };
}

const statusAt = (tick, state = 'active') => ({ subject, tick, state });
const continuous = windowTicks.map(tick => statusAt(tick));
const restored = windowTicks.map(tick => statusAt(tick, tick >= 9 && tick < 11 ? 'suspended' : 'active'));
const endpoints = rows => rows.filter(row => row.tick === 8 || row.tick === 12);

test('A1 and A2 have identical endpoint evidence but different authority histories', () => {
  assert.deepEqual(endpoints(continuous), endpoints(restored));
  assert.deepEqual(standing(continuous), { atDecision: 'active', uninterrupted: 'yes' });
  assert.deepEqual(standing(restored), { atDecision: 'active', uninterrupted: 'no' });
});

test('A3 repeated endpoint observations cannot fill a gap in the middle', () => {
  const [first, last] = endpoints(continuous);
  assert.deepEqual(standing([first, last]), { atDecision: 'active', uninterrupted: 'unknown' });
  assert.deepEqual(standing([last, first, last, first, last]), standing([first, last]));
});

test('A4 one witnessed suspension rules out continuity even if decision status is missing', () => {
  assert.deepEqual(standing([statusAt(10, 'suspended')]),
    { atDecision: 'unknown', uninterrupted: 'no' });
  assert.deepEqual(standing([statusAt(12, 'suspended'), ...continuous.slice(0, -1)]),
    { atDecision: 'suspended', uninterrupted: 'no' });
});

test('inconsistent status, wrong approval or out-of-window observations block the comparison', () => {
  for (const invalid of [
    statusAt(10, 'suspended'), statusAt(9, 'unrecognised'), statusAt(7), statusAt(13),
    { ...statusAt(10), subject: sha256('another signed object') },
  ]) {
    assert.equal(standing([...continuous, invalid]), null);
    assert.equal(standing([invalid, ...continuous]), null);
  }
});
