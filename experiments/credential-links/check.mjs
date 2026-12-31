import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

const { query, evidence, cases } = JSON.parse(readFileSync(new URL('cases.json', import.meta.url), 'utf8'));
const subjects = { individual: ['person'], firm: ['firm'], listing: ['person', 'firm'] };
const claims = Object.keys(subjects);

// Validate the local fixture before comparing dates as strings.
function day(value) {
  assert.match(value, /^\d{4}-\d{2}-\d{2}$/);
  assert.equal(new Date(value).toISOString().slice(0, 10), value);
}
function fields(row, keys) {
  assert.deepEqual(Object.keys(row).sort(), [...keys].sort());
  for (const key of keys) if (key !== 'says') assert.match(row[key], /\S/);
}
for (const row of Object.values(evidence)) {
  assert.ok(claims.includes(row.claim));
  fields(row, ['issuer', 'claim', ...subjects[row.claim], 'category', 'from', 'until', 'seen', 'says']);
  [row.from, row.until, row.seen].forEach(day);
  assert.ok(row.from < row.until);
  assert.equal(typeof row.says, 'boolean');
}

function assess(q, ids) {
  const result = {};
  for (const claim of claims) {
    const keys = ['issuer', 'category', ...subjects[claim]];
    const matches = [...new Set(ids)].filter(id => {
      const r = evidence[id];
      return r.claim === claim && keys.every(k => r[k] === q[k])
        && r.from <= q.on && q.on < r.until && r.seen <= q.cutoff;
    }).sort();

    // Keep both sides of a dispute, even if one arrived later or more often.
    const signs = new Set(matches.map(id => evidence[id].says));
    let status = 'unknown';
    if (signs.size === 2) status = 'conflict';
    else if (signs.size === 1) status = signs.has(true) ? 'supported' : 'refuted';
    result[claim] = [status, ...matches];
  }
  return result;
}

assert.equal(cases.length, 16);
assert.equal(new Set(cases.map(c => c.name)).size, cases.length);
for (const c of cases) {
  const q = { ...query, ...c.query };
  fields(q, ['issuer', 'person', 'firm', 'category', 'on', 'cutoff']);
  [q.on, q.cutoff].forEach(day);
  assert.ok(q.on <= q.cutoff);
  for (const id of c.rows) assert.ok(Object.hasOwn(evidence, id), id);

  const actual = assess(q, c.rows);
  assert.deepEqual(actual, c.expect, c.name);
  assert.deepEqual(assess(q, c.rows.toReversed()), actual);
  assert.deepEqual(assess(q, c.rows.concat(c.rows)), actual);

  // Withhold every source for one claim. The other two must stay unchanged.
  for (const claim of claims) {
    const rest = c.rows.filter(id => evidence[id].claim !== claim);
    assert.deepEqual(assess(q, rest), { ...actual, [claim]: ['unknown'] });
  }
  console.log(c.name + ' | ' + claims.map(k => k + ' ' + actual[k].join(' ')).join(' | '));
}
console.log(cases.length + ' cases passed, including evidence IDs, order, duplicates and source removal.');
