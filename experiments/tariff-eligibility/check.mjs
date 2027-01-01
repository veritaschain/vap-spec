import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

const { query, records, cases } = JSON.parse(
  readFileSync(new URL('cases.json', import.meta.url), 'utf8')
);

// The scope of a registration differs from that of a meter or a plan.
const scope = {
  registration: ['operator', 'premises'],
  use: ['premises', 'meter'],
  assignment: ['utility', 'operator', 'premises', 'meter', 'plan']
};

function checkDay(date) {
  assert.match(date, /^\d{4}-\d{2}-\d{2}$/);
  assert.equal(new Date(date).toISOString().slice(0, 10), date);
}

checkDay(query.day);
for (const r of Object.values(records)) {
  assert.ok(Object.hasOwn(scope, r.kind) || ['listing', 'application'].includes(r.kind));
  assert.equal(typeof r.value, 'boolean');
  checkDay(r.from);
  checkDay(r.until);
  assert.ok(r.from < r.until);
  for (const key of scope[r.kind] ?? []) assert.match(r[key], /\S/);
}

function review(q, ids) {
  const used = [];
  function evidence(kind) {
    const values = new Set();
    for (const id of new Set(ids)) {
      const r = records[id];
      if (r.kind !== kind || q.day < r.from || q.day >= r.until) continue;
      if (!scope[kind].every(key => r[key] === q[key])) continue;
      used.push(id);
      values.add(r.value);
    }
    if (!values.size) return 'unknown';
    if (values.size > 1) return 'conflict';
    return values.has(true) ? 'yes' : 'no';
  }

  const conditions = [evidence('registration'), evidence('use')];
  const assigned = evidence('assignment');
  let eligible = 'yes';
  for (const state of ['conflict', 'no', 'unknown']) {
    if (conditions.includes(state)) {
      eligible = state;
      break;
    }
  }

  // Only assess the combined claim that the point both qualifies and is assigned.
  let action = 'hold';
  if ([eligible, assigned].includes('conflict') || (eligible === 'no' && assigned === 'yes')) {
    action = 'review';
  } else if (eligible === 'yes' && assigned === 'yes') {
    action = 'support';
  }
  return { expect: [eligible, assigned, action].join(' '), used: used.sort() };
}

assert.equal(cases.length, 24);
const totals = {};
for (const [i, { name, ids, expect, used }] of cases.entries()) {
  for (const id of ids) assert.ok(Object.hasOwn(records, id), id);
  const result = review(query, ids);
  assert.deepEqual(result, { expect, used }, name);
  assert.deepEqual(review(query, [...ids].reverse()), result);
  assert.deepEqual(review(query, ids.concat(ids)), result);
  assert.deepEqual(review(query, ids.concat('L', 'P')), result);
  const action = result.expect.split(' ')[2];
  totals[action] = (totals[action] ?? 0) + 1;
  console.log(i + 1, name, '|', result.expect, '|', result.used.join(' '));
}
console.log(cases.length, 'cases passed', totals);
