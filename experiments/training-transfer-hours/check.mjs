// Fictional integer school-hours. C accepts B's entire transcript, including
// credit from A. A second award at C can include some of the same hours.
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

const { base, cases } = JSON.parse(readFileSync(new URL('./cases.json', import.meta.url), 'utf8'));

function assess(row) {
  const { sourceHours: n, acceptedViaB: x, acceptedDirect: y, newAtB, totalAtB, newAtC, overlap, unit } = row;
  if (unit !== 'school-hour') return ['unit-review'];
  const required = [n, x, y, newAtB, totalAtB, newAtC];
  if (required.some(h => h == null)) return ['incomplete'];
  const valid = h => Number.isSafeInteger(h) && h >= 0;
  if (!required.every(valid) || !valid(totalAtB + y + newAtC)) return ['conflict'];
  if (x > n || y > n || x + newAtB !== totalAtB) return ['conflict'];

  // Both awards are subsets of the same n source hours.
  const least = Math.max(0, x + y - n);
  const most = Math.min(x, y);
  const gross = totalAtB + y + newAtC;
  if (overlap != null) {
    if (!valid(overlap) || overlap < least || overlap > most) return ['conflict'];
    return ['exact', gross - overlap];
  }
  return least === most ? ['exact', gross - least] : ['range', gross - most, gross - least];
}

assert.equal(cases.length, 20);
assert.equal(new Set(cases.map(c => c.name)).size, cases.length);
for (const [i, { name, set, expect }] of cases.entries()) {
  for (const key of Object.keys(set)) assert.ok(Object.hasOwn(base, key), key);
  const result = assess({ ...base, ...set });
  assert.deepEqual(result, expect, name);
  console.log(i + 1, JSON.stringify(result), name);
}

// Cross-check the formula by enumerating all pairs of actual hour sets for
// small source pools. Check both the known overlap and the attainable range.
let checked = 0;
for (let n = 0; n <= 6; n++) {
  let sets = [[]];
  for (let i = 0; i < n; i++) sets = sets.concat(sets.map(s => s.concat(i)));
  const outcomes = new Map();
  for (const a of sets) for (const b of sets) {
    const expected = new Set([...a, ...b]).size + base.newAtB + base.newAtC;
    const common = a.filter(id => b.includes(id)).length;
    const row = { ...base, sourceHours: n, acceptedViaB: a.length, acceptedDirect: b.length,
      totalAtB: base.newAtB + a.length, overlap: null };
    assert.deepEqual(assess({ ...row, overlap: common }), ['exact', expected]);
    const key = JSON.stringify(row);
    if (!outcomes.has(key)) outcomes.set(key, new Set());
    outcomes.get(key).add(expected);
    checked++;
  }
  for (const [key, totals] of outcomes) {
    const min = Math.min(...totals), max = Math.max(...totals);
    assert.equal(totals.size, max - min + 1);
    assert.deepEqual(assess(JSON.parse(key)), min === max ? ['exact', min] : ['range', min, max]);
  }
}
console.log(cases.length, 'cases passed and', checked, 'pairs of hour sets checked.');
