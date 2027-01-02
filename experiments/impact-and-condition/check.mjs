// Fictional records. Dates are days of record, inclusive at the cutoff.
// C1 and C2 are opaque labels. No current physical state is inferred.
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

const present = x => typeof x === 'string' && x.trim().length > 0;
const day = x => present(x) && /^\d{4}-\d\d-\d\d$/.test(x) &&
  Number.isFinite(Date.parse(x)) && new Date(x).toISOString().slice(0, 10) === x;
const codes = ['C1', 'C2'];

function assess({ asset, cutoff, condition }, rows) {
  const incomplete = { status: 'incomplete' };
  if (!present(asset) || !day(cutoff) || !codes.includes(condition)) return incomplete;
  const inspections = rows.filter(r => r.type === 'inspection' && r.asset === asset);
  if (inspections.some(r => !day(r.date))) return incomplete;

  const visible = inspections.filter(r => r.date <= cutoff);
  if (!visible.length) return { status: 'unverified' };
  const date = visible.map(r => r.date).sort().at(-1);
  const latest = visible.filter(r => r.date === date);
  const ids = latest.map(r => r.id).sort();
  if (!ids.every(present) || new Set(visible.map(r => r.id)).size !== visible.length)
    return incomplete;

  // A newer incomplete finding must not silently revive an older one.
  if (!latest.every(r => codes.includes(r.condition))) return { ...incomplete, date, ids };
  const recorded = latest[0].condition;
  if (latest.some(r => r.condition !== recorded)) return { status: 'conflict', date, ids };
  return { status: recorded === condition ? 'supported' : 'different', date, ids, condition: recorded };
}

const read = path => JSON.parse(readFileSync(path, 'utf8'));
if (process.argv[2]) {
  const { claim, rows } = read(process.argv[2]);
  console.log(JSON.stringify(assess(claim, rows)));
} else {
  const { claim, rows, cases } = read(new URL('./cases.json', import.meta.url));
  assert.equal(cases.length, 18);
  assert.equal(new Set(cases.map(c => c.name)).size, cases.length);
  for (const c of cases) {
    const target = { ...claim, ...c.change };
    const input = c.add ? [...rows, c.add] : rows;
    const result = assess(target, input);
    assert.deepEqual(result, c.expect, c.name);
    assert.deepEqual(assess(target, [...input].reverse()), c.expect, c.name);
    console.log(c.name, JSON.stringify(result));
  }

  // Each of two dates can have no record or one of two labels.
  function histories(type, field, labels) {
    const variants = rows.filter(r => r.type === type).map(r =>
      [null, ...labels.map(label => ({ ...r, [field]: label }))]);
    const [first, second] = variants;
    return first.flatMap(a => second.map(b => [a, b].filter(Boolean)));
  }
  const impacts = histories('impact', 'impact', ['low', 'high']);
  const inspections = histories('inspection', 'condition', codes);
  let comparisons = 0;
  for (const history of inspections) {
    for (const { date: cutoff } of rows) {
      for (const condition of codes) {
        const target = { ...claim, cutoff, condition };
        const baseline = assess(target, history);
        for (const impact of impacts) {
          assert.deepEqual(assess(target, [...history, ...impact]), baseline);
          comparisons++;
        }
      }
    }
  }
  assert.equal(comparisons, 648);
  console.log(`Impact independence: ${comparisons} comparisons, 0 changes to findings or citations.`);
}
