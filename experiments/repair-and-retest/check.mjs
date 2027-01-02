// Fictional records. A date is both the event day and the first day visible.
// A pass is a historical observation. It says nothing about present condition.
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { isDeepStrictEqual } from 'node:util';

const text = value => typeof value === 'string' && value.trim() !== '';
const day = value => text(value) && /^\d{4}-\d\d-\d\d$/.test(value) &&
  Number.isFinite(Date.parse(value)) && new Date(value).toISOString().slice(0, 10) === value;
const fields = (record, keys) => keys.every(k => text(record?.[k]));

function assess(claim, rows) {
  const incomplete = { status: 'incomplete' };
  if (!day(claim?.cutoff) || !fields(claim, ['site', 'device', 'repair', 'inspector']) ||
      !Array.isArray(rows)) return incomplete;

  const visible = new Map();
  let conflict = false;
  for (const row of rows) {
    if (!day(row?.date)) return incomplete;
    if (row.date > claim.cutoff) continue;
    if (!fields(row, ['id', 'site', 'device', 'actor']) ||
        !['inspector', 'repairer'].includes(row.role) ||
        !['repair', 'test'].includes(row.kind) ||
        (row.kind === 'test' && !['pass', 'fail'].includes(row.result)) ||
        ('repair' in row && !text(row.repair))) return incomplete;
    if (visible.has(row.id) && !isDeepStrictEqual(visible.get(row.id), row)) conflict = true;
    visible.set(row.id, row);
  }
  if (conflict) return { status: 'conflict' };

  const sameDevice = row => row.site === claim.site && row.device === claim.device;
  const repair = visible.get(claim.repair);
  if (repair?.kind !== 'repair' || repair.role !== 'repairer' || !sameDevice(repair))
    return { status: 'unverified', ids: [] };

  // At day resolution a same-day test cannot establish the required order.
  const pass = [], fail = [];
  for (const row of visible.values()) {
    if (row.kind !== 'test' || row.repair !== repair.id || !sameDevice(row) ||
        row.role !== 'inspector' || row.actor !== claim.inspector || row.date <= repair.date) continue;
    (row.result === 'pass' ? pass : fail).push(row.id);
  }
  const status = pass.length ? 'pass-recorded' : fail.length ? 'fail-only' : 'unverified';
  return { status, ids: [repair.id, ...(pass.length ? pass : fail).sort()] };
}

function* orders(input) {
  if (!input.length) yield [];
  for (const [index, first] of input.entries()) {
    const rest = input.filter((_, i) => i !== index);
    for (const tail of orders(rest)) yield [first, ...tail];
  }
}

const arg = process.argv[2];
const { claim, rows, cases } = JSON.parse(readFileSync(arg || new URL('./cases.json', import.meta.url), 'utf8'));
if (arg) {
  console.log(JSON.stringify(assess(claim, rows)));
} else {
  assert.equal(cases.length, 24);
  assert.equal(new Set(cases.map(c => c.name)).size, cases.length);
  for (const c of cases) {
    const target = { ...claim, ...c.claim };
    const input = rows.map(row => c.edit?.id === row.id ? { ...row, ...c.edit } : row);
    if (c.add) input.push(c.add);
    assert.deepEqual(assess(target, input), c.expect, c.name);
    assert.deepEqual(assess(target, input.reverse()), c.expect, c.name);
    console.log(c.name, JSON.stringify(c.expect));
  }
  let count = 0;
  for (const order of orders(rows)) {
    const withCopy = [...order, { ...order[0] }];
    for (const c of cases.slice(0, 3)) {
      const target = { ...claim, ...c.claim };
      assert.deepEqual(assess(target, order), c.expect);
      assert.deepEqual(assess(target, withCopy), c.expect);
    }
    count++;
  }
  assert.equal(count, 720);
  console.log('24 cases passed. Three cutoffs agree across all 720 orders, with and without a duplicate.');
}
