import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

const { query, records, cases } = JSON.parse(readFileSync(new URL('cases.json', import.meta.url)));
const scope = ['issuer', 'utility', 'schedule', 'sheet'];

function checkDate(day) {
  assert.match(day, /^\d{4}-\d{2}-\d{2}$/);
  assert.equal(new Date(day).toISOString().slice(0, 10), day);
}

for (const r of Object.values(records)) {
  assert.ok(['file', 'approve', 'cancel'].includes(r.action));
  for (const key of [...scope, 'revision']) assert.match(r[key], /\S/);
  const date = r.action === 'file' ? r.requested : r.effective;
  [date, r.dated, r.seen].forEach(checkDate);
  assert.ok(r.dated <= r.seen && r.dated <= date);
  if (r.replaces) assert.ok(r.action === 'approve' && r.replaces !== r.revision);
}

// Fictional closed set. A revision ID is never reused within a sheet.
function review(q, ids) {
  const rows = [...new Set(ids)].sort().map(id => [id, records[id]])
    .filter(([, r]) => r.seen <= q.cutoff && scope.every(k => q[k] === r[k]));
  const ended = new Set();
  for (const [, r] of rows) {
    if (r.action === 'file' || r.effective > q.service) continue;
    if (r.action === 'cancel') ended.add(r.revision);
    if (r.replaces) ended.add(r.replaces);
  }

  const active = new Set();
  const trace = rows.map(([id, r]) => {
    if (r.action === 'file') return id + ' filed';
    if (r.effective > q.service) return id + ' future';
    if (r.action === 'cancel') return id + ' cancellation';
    if (ended.has(r.revision)) return id + ' ended';
    active.add(r.revision);
    return id + ' active';
  });
  const status = ['unknown', 'supported'][active.size] ?? 'conflict';
  return [[status, ...[...active].sort()].join(' '), ...trace];
}

assert.equal(cases.length, 16);
for (const [i, c] of cases.entries()) {
  const q = { ...query, ...c.query };
  [q.service, q.cutoff].forEach(checkDate);
  assert.ok(q.service <= q.cutoff);
  for (const id of c.ids) assert.ok(Object.hasOwn(records, id), id);
  const actual = review(q, c.ids);
  assert.deepEqual(actual, c.expect, c.name);
  assert.deepEqual(review(q, c.ids.toReversed()), actual);
  assert.deepEqual(review(q, c.ids.concat(c.ids)), actual);
  const visible = c.ids.filter(id => records[id].seen <= q.cutoff);
  assert.deepEqual(review(q, visible), actual);
  console.log((i + 1) + '. ' + c.name + ' | ' + actual.join(' | '));
}
console.log(cases.length + ' cases passed, including trace IDs, reordering, duplicates and hidden evidence.');
