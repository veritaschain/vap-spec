// One fictional register, with one start and one linked end per operator and area.
// Dates indicate when a record is visible, inclusive. No legal status is inferred.
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { isDeepStrictEqual } from 'node:util';

const scope = ['site', 'area', 'operator'];
const present = value => typeof value === 'string' && value.trim().length > 0;
const day = s => present(s) && /^\d{4}-\d\d-\d\d$/.test(s) &&
  Number.isFinite(Date.parse(s)) && new Date(s).toISOString().slice(0, 10) === s;
const matches = (a, b) => scope.every(field => a[field] === b[field]);

function assess(claim, rows) {
  const incomplete = { status: 'incomplete' }, conflict = { status: 'conflict' };
  if (!day(claim?.cutoff) || !scope.every(f => present(claim[f])) || !Array.isArray(rows))
    return incomplete;

  const visible = new Map();
  let inconsistent = false;
  for (const row of rows) {
    if (!day(row?.date)) return incomplete;
    if (row.date > claim.cutoff) continue;
    if (!present(row.id) || !scope.every(f => present(row[f])) ||
        !['application', 'start', 'end'].includes(row.kind)) return incomplete;
    if (visible.has(row.id) && !isDeepStrictEqual(visible.get(row.id), row)) inconsistent = true;
    visible.set(row.id, row);
  }

  if (inconsistent) return conflict;
  const relevant = [...visible.values()].filter(r => matches(r, claim));
  const starts = relevant.filter(r => r.kind === 'start');
  const ends = relevant.filter(r => r.kind === 'end');
  if (starts.length > 1 || ends.length > 1) return conflict;
  const [start] = starts, [end] = ends;
  if (end) {
    if (!visible.has(end.ends)) return incomplete;
    if (start?.id !== end.ends || start.date > end.date) return conflict;
    return { status: 'ended', ids: [start.id, end.id] };
  }
  if (start) return { status: 'listed', ids: [start.id] };
  const ids = relevant.map(r => r.id).sort();
  return { status: ids.length ? 'application-only' : 'unverified', ids };
}

function* orders(rows) {
  if (!rows.length) yield [];
  for (const [i, row] of rows.entries()) {
    for (const tail of orders(rows.filter((_, j) => j !== i))) yield [row, ...tail];
  }
}

const path = process.argv[2];
const { claim, rows, cases } = JSON.parse(readFileSync(path || new URL('./cases.json', import.meta.url), 'utf8'));
if (path) {
  console.log(JSON.stringify(assess(claim, rows)));
} else {
  assert.equal(cases.length, 20);
  assert.equal(new Set(cases.map(c => c.name)).size, cases.length);
  for (const c of cases) {
    const target = { ...claim, ...c.change };
    const input = c.add ? [...rows, c.add] : [...rows];
    assert.deepEqual(assess(target, input), c.expect, c.name);
    assert.deepEqual(assess(target, input.reverse()), c.expect, c.name);
    console.log(c.name, JSON.stringify(c.expect));
  }
  // Check the four 12 January enquiries together for every ordering.
  let permutations = 0;
  for (const order of orders(rows)) {
    const copy = [...order, { ...order[0] }];
    for (const c of cases.slice(0, 4)) {
      const target = { ...claim, ...c.change };
      assert.deepEqual(assess(target, order), c.expect);
      assert.deepEqual(assess(target, copy), c.expect);
    }
    permutations++;
  }
  assert.equal(permutations, 720);
  console.log('20 cases passed. Four queries agree across all 720 orders, with and without a duplicate.');
}
