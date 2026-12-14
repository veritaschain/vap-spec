// Synthetic review of a decision log. Only the release scope comes from CA01.
import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { readFileSync } from 'node:fs';
import test from 'node:test';

const sha256 = bytes => createHash('sha256').update(bytes).digest('hex');
const input = readFileSync(new URL('LTEP-CA01-inputs.txt', import.meta.url));
assert.equal(sha256(input), 'e5bf5018d58be8800b1564e7c509ff5e79598ef9c4b42e0ca6e85c7d9d12de5d');
const fixture = JSON.parse(input.toString('utf8'));
const signed = id => fixture.records.find(r => r.id === id).signed_text;
const scope = {
  manifest: sha256(signed('release-manifest')),
  policy: sha256(signed('approval-policy')),
  environment: JSON.parse(signed('release-manifest')).environment,
};

// The dispatcher issues unique IDs before a decision. It cannot predict the outcome.
const issued = [
  { ...scope, id: 'A', path: 'enforcing' },
  { ...scope, id: 'B', path: 'enforcing' },
  { ...scope, id: 'C', path: 'advisory' },
];
const decisions = [
  { ...scope, id: 'A', path: 'enforcing', decision: 'allow' },
  { ...scope, id: 'B', path: 'enforcing', decision: 'refuse' },
  { ...scope, id: 'C', path: 'advisory', decision: 'refuse' },
];
const [a, b, c] = decisions;
const checkpoint = rows => sha256(JSON.stringify(rows));

// Fixed trial schema. A null source means the reviewer has no separate list.
function reconcile(attempts, rows) {
  if (attempts === null) return null;
  const expected = new Map(attempts.map(r => [r.id, r]));
  assert.equal(expected.size, attempts.length, 'ambiguous dispatcher IDs');
  const captured = Map.groupBy(rows, row => row.id);
  const missing = [...expected.keys()].filter(id => !captured.has(id));
  const duplicates = [];
  const unexpected = [];
  const mismatched = [];
  for (const [id, entries] of captured) {
    if (entries.length > 1) duplicates.push(id);
    const attempt = expected.get(id);
    if (!attempt) {
      unexpected.push(id);
    } else if (entries.some(row => Object.keys(attempt).some(key => row[key] !== attempt[key]))) {
      mismatched.push(id);
    }
  }
  return { missing, duplicates, unexpected, mismatched };
}

const match = { missing: [], duplicates: [], unexpected: [], mismatched: [] };

test('all attempts can be present even when a refused path starts', () => {
  assert.deepEqual(reconcile(issued, decisions), match);
  // Separate synthetic observations of starts, keyed by the same unique IDs.
  const starts = new Set(['A', 'C']);
  const conflicts = decisions.filter(r => r.decision === 'refuse' && starts.has(r.id));
  assert.deepEqual(conflicts.map(r => r.id), ['C']);
});

test('a repeated allow can conceal a missing refusal when only counts and hashes are checked', () => {
  const captured = [a, { ...a }, c];
  const retained = checkpoint(captured);
  const reviewed = structuredClone(captured);
  assert.equal(reviewed.length, issued.length);
  assert.equal(checkpoint(reviewed), retained);
  assert.deepEqual(reconcile(issued, reviewed), { ...match, missing: ['B'], duplicates: ['A'] });
});

test('omitting the same attempt from both sources hides the gap until the original list is used', () => {
  const captured = [a, c];
  const reducedList = issued.filter(row => row.id !== 'B');
  assert.deepEqual(reconcile(reducedList, captured), match);
  assert.deepEqual(reconcile(issued, captured), { ...match, missing: ['B'] });
});

test('an unlisted attempt cannot fill the gap left by a missing one', () => {
  const captured = [a, { ...b, id: 'D' }, c];
  assert.deepEqual(reconcile(issued, captured), { ...match, missing: ['B'], unexpected: ['D'] });
});

test('matching IDs alone cannot bind the decision to the right path and release scope', () => {
  for (const edit of [
    { path: 'advisory' }, { manifest: sha256('other release') },
    { policy: sha256('other policy') }, { environment: 'other-sim' },
  ]) {
    const captured = [a, { ...b, ...edit }, c];
    assert.deepEqual(reconcile(issued, captured), { ...match, mismatched: ['B'] });
  }
});

test('reconciliation ignores order and decisions while a prior byte checkpoint detects changes', () => {
  const prior = checkpoint(decisions);
  for (const changed of [[c, b, a], [a, { ...b, decision: 'allow' }, c]]) {
    assert.deepEqual(reconcile(issued, changed), match);
    assert.notEqual(checkpoint(changed), prior);
  }
});

test('an unavailable, empty or ambiguous dispatcher list gives three different results', () => {
  assert.equal(reconcile(null, decisions), null);
  assert.deepEqual(reconcile([], decisions), { ...match, unexpected: ['A', 'B', 'C'] });
  assert.throws(() => reconcile([...issued, issued[0]], decisions), /ambiguous dispatcher IDs/);
});

// Each list names principals with effective replacement power, including through recovery.
// A null recovery list leaves that part of the inventory unknown.
function commonControllers(left, right) {
  const controllers = side => new Set([...side.writers, ...(side.recovery ?? [])]);
  const shared = controllers(left).intersection(controllers(right));
  if (shared.size) return [...shared];
  if (left.recovery === null || right.recovery === null) return null;
  return [];
}

test('different writers can share an account recovery authority', () => {
  const log = { writers: ['operator'], recovery: ['owner'] };
  const copy = { writers: ['reviewer'], recovery: ['owner'] };
  assert.deepEqual(commonControllers(log, copy), ['owner']);
  assert.deepEqual(commonControllers(log, { ...copy, recovery: ['operator'] }), ['operator']);
  assert.deepEqual(commonControllers(log, { ...copy, recovery: ['trustee'] }), []);
});

test('unknown recovery leaves separation open even when the earlier copy detects the edit', () => {
  const log = { writers: ['operator'], recovery: [] };
  const copy = { writers: ['reviewer'], recovery: null };
  const prior = checkpoint(decisions);
  assert.notEqual(checkpoint([a, c]), prior);
  assert.equal(commonControllers(log, copy), null);
  assert.equal(commonControllers(copy, log), null);
  assert.deepEqual(commonControllers(log, { ...copy, writers: ['operator'] }), ['operator']);
});
