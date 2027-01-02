// Fictional records only. This exercise makes no licensing or legal determination.
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

const { query, actors, records, cases } = JSON.parse(
  readFileSync(new URL('./cases.json', import.meta.url), 'utf8')
);
const index = new Map(records.map(r => [r.id, r]));
assert.equal(index.size, records.length, 'Duplicate record ID');

const licenseKeys = ['issuer', 'number', 'role'];
const lotKeys = ['sale', 'lot'];
const roles = {
  license: { auctioneer: 'person', 'auction-firm': 'firm' },
  schedule: { 'bid-caller': 'person' },
  log: { 'bid-caller': 'person', clerk: 'person', organizer: 'firm' }
};
for (const r of records) {
  assert.ok(Object.hasOwn(roles, r.kind) && Object.hasOwn(roles[r.kind], r.role));
  const keys = r.kind === 'license' ? licenseKeys : lotKeys;
  for (const key of ['id', ...keys]) assert.match(r[key], /\S/);
  if (r.actor === null) assert.equal(r.kind, 'log');
  else {
    assert.ok(Object.hasOwn(actors, r.actor), r.id);
    assert.equal(actors[r.actor], roles[r.kind][r.role], r.id);
  }
}

// Each question has one slot in this exercise. Keep every matching source ID.
// An unnamed entry supplies no identity. Repeated names never outvote a conflict.
function summarize(rows) {
  const names = new Set(rows.map(r => r.actor).filter(name => name !== null));
  const ids = rows.map(r => r.id).sort();
  if (!rows.length) return ['missing', null];
  if (!names.size) return ['unnamed', null, ...ids];
  if (names.size > 1) return ['conflict', null, ...ids];
  return ['recorded', ...names, ...ids];
}

function assess(q, ids) {
  const rows = [...new Set(ids)].map(id => {
    assert.ok(index.has(id), 'Unknown record ' + id);
    return index.get(id);
  });
  const matches = (r, keys) => keys.every(k => r[k] === q[k]);
  const caller = kind => summarize(rows.filter(r =>
    r.kind === kind && r.role === 'bid-caller' && matches(r, lotKeys)
  ));
  return {
    holder: summarize(rows.filter(r => r.kind === 'license' && matches(r, licenseKeys))),
    scheduled: caller('schedule'),
    called: caller('log')
  };
}

assert.equal(cases.length, 16);
assert.equal(new Set(cases.map(c => c.name)).size, cases.length);
for (const { name, ids, expected, change } of cases) {
  const q = { ...query, ...change };
  for (const key of [...licenseKeys, ...lotKeys]) assert.match(q[key], /\S/);
  assert.ok(Object.hasOwn(roles.license, q.role), name);
  const actual = assess(q, ids);
  assert.deepEqual(actual, expected, name);
  assert.deepEqual(assess(q, [...ids].reverse()), actual, name);
  assert.deepEqual(assess(q, ids.concat(ids)), actual, name);

  // Withholding a whole source type clears only its own answer.
  for (const [kind, field] of [['license', 'holder'], ['schedule', 'scheduled'], ['log', 'called']]) {
    const rest = ids.filter(id => index.get(id).kind !== kind);
    assert.deepEqual(assess(q, rest), { ...actual, [field]: ['missing', null] }, name);
  }
  console.log(name, JSON.stringify(actual));
}
console.log(cases.length, 'cases passed, including order, duplicate IDs and source removal.');
