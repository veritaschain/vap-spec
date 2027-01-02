// Training data only. Count compatible register entries, never physical conditions.
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

const { scope, records, cases } = JSON.parse(
  readFileSync(new URL('./cases.json', import.meta.url), 'utf8')
);
const index = new Map(records.map(row => [row.id, row]));
assert.equal(index.size, records.length);
const roster = new Set(scope.roster);
assert.equal(roster.size, scope.roster.length);
assert.equal(roster.size, 3, 'This exercise enumerates three tanks');
const keys = ['register', 'site', 'snapshot'];

function applies(row) {
  if (!keys.every(k => row[k] === scope[k])) return false;
  if (row.kind === 'entry') {
    assert.equal(typeof row.closed, 'boolean');
    return roster.has(row.tank);
  }
  if (row.kind === 'total') {
    const listed = new Set(row.roster);
    assert.equal(listed.size, row.roster.length);
    assert.ok(Number.isInteger(row.closed) && row.closed >= 0 && row.closed <= listed.size);
    return listed.size === roster.size && [...listed].every(t => roster.has(t));
  }
  assert.ok(['fee-receipt', 'operator-change', 'notice-of-intent'].includes(row.kind));
  return false;
}

// Each set is one possible list of tank IDs marked closed at the same snapshot.
// Absence from the set says nothing about operation, safety or permission.
let possibilities = [new Set()];
for (const tank of roster) {
  possibilities = possibilities.concat(possibilities.map(set => new Set([...set, tank])));
}

function review(ids, target = 'B') {
  assert.ok(roster.has(target));
  const used = [...new Set(ids)].sort().map(id => {
    assert.ok(index.has(id), 'Unknown evidence ID ' + id);
    return index.get(id);
  }).filter(applies);
  const matches = possibilities.filter(set => used.every(row =>
    row.kind === 'entry' ? set.has(row.tank) === row.closed : set.size === row.closed
  ));
  const values = new Set(matches.map(set => set.has(target)));
  let finding = 'unknown';
  if (matches.length === 0) finding = 'conflict';
  if (values.size === 1) {
    const direct = used.some(row => row.kind === 'entry' && row.tank === target);
    finding = (direct ? 'recorded-' : 'inferred-') + (values.has(true) ? 'yes' : 'no');
  }
  return [finding, matches.length, used.map(row => row.id)];
}

assert.equal(cases.length, 20);
for (const [i, { ids, target = 'B', expect }] of cases.entries()) {
  const result = review(ids, target);
  assert.deepEqual(result, expect, 'Case ' + (i + 1));
  assert.deepEqual(review([...ids].reverse(), target), result);
  assert.deepEqual(review(ids.concat(ids), target), result);
  assert.deepEqual(review([...ids, 'P', 'D', 'O', 'S', 'T', 'J', 'X'], target), result);
  for (const id of ids) {
    // Withdrawing a constraint cannot shrink the set of possible assignments.
    const less = review(ids.filter(x => x !== id), target);
    assert.ok(less[1] >= result[1]);
  }
  console.log(i + 1, target, JSON.stringify(result));
}
console.log(cases.length, 'cases passed, including reordering, duplicates, scope and removal.');
