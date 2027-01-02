// Synthetic records only. Each version replaces the entire previous list of periods.
// Observations are available by the end of the indicated day. Periods are [start, end).
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

const present = s => typeof s === 'string' && s.trim().length > 0;
const date = s => present(s) && /^\d{4}-\d\d-\d\d$/.test(s) &&
  Number.isFinite(Date.parse(s)) && new Date(s).toISOString().slice(0, 10) === s;
const period = p => Array.isArray(p) && p.length === 2 && p.every(date) && p[0] < p[1];

function assess({ employer, policy, workday, searched }, rows) {
  if (!present(employer) || !present(policy) || !date(workday) || !date(searched) ||
      workday > searched) return ['incomplete'];

  const relevant = rows.filter(r => r.employer === employer && r.policy === policy);
  if (relevant.some(r => !date(r.observed))) return ['incomplete'];
  const seen = relevant.filter(r => r.observed <= searched).sort((a, b) => a.version - b.version);
  if (!seen.length) return ['unverified'];
  if (seen.some(r => !present(r.id) || !Number.isSafeInteger(r.version) ||
      !Array.isArray(r.periods) || !r.periods.every(period))) return ['incomplete'];
  for (const key of ['version', 'id']) {
    if (new Set(seen.map(r => r[key])).size !== seen.length) return ['conflict'];
  }
  for (const [i, r] of seen.entries()) {
    const prior = seen[i - 1];
    if (r.version !== i + 1 || r.replaces !== (prior?.id ?? null)) return ['incomplete'];
    if (prior && r.observed < prior.observed) return ['conflict'];
  }
  const latest = seen.at(-1);
  const match = latest.periods.some(([start, end]) => start <= workday && workday < end);
  return [match ? 'listed' : 'unverified', latest.id];
}

const read = path => JSON.parse(readFileSync(path, 'utf8'));
if (process.argv[2]) {
  const { claim, rows } = read(process.argv[2]);
  console.log(JSON.stringify(assess(claim, rows)));
} else {
  const { claim, rows, cases } = read(new URL('./cases.json', import.meta.url));
  const history = backdated => rows.filter(r => r.id !== (backdated ? 'A3-gap' : 'A3-back'));
  assert.equal(cases.length, 18);
  assert.equal(new Set(cases.map(c => c.name)).size, cases.length);
  for (const c of cases) {
    const target = { ...claim, ...c.change };
    const source = (c.both ? rows : history(c.backdated)).filter(r => r.id !== c.omit);
    const result = assess(target, source);
    assert.deepEqual(result, c.expect, c.name);
    assert.deepEqual(assess(target, [...source].reverse()), result);
    console.log(c.name, JSON.stringify(result));
  }

  // Compare both histories to an independent day-by-day calendar for January.
  const jan = n => '2026-01-' + String(n).padStart(2, '0');
  let pairs = 0, differences = 0;
  for (let search = 1; search <= 31; search++) {
    for (let work = 1; work <= search; work++) {
      const target = { ...claim, workday: jan(work), searched: jan(search) };
      const results = [false, true].map(backdated => {
        const [status] = assess(target, history(backdated));
        const expected = search < 12 || work < 6 || (search >= 18 && (backdated || work >= 10));
        assert.equal(status, expected ? 'listed' : 'unverified');
        return status;
      });
      pairs++;
      if (results[0] !== results[1]) differences++;
    }
  }
  assert.equal(pairs, 496);
  assert.equal(differences, 56); // Jan 6–9 workdays × Jan 18–31 searches.
  console.log(`Compared ${pairs} workday/search pairs across both histories. ${differences} differ.`);
}
