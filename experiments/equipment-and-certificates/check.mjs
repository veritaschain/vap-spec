// Fictional registers. Count explicitly identified entries, never physical assets in the field.
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { isDeepStrictEqual } from 'node:util';

const token = x => typeof x === 'string' && /^[A-Za-z0-9_-]+$/.test(x);
const key = (row, id) => row.issuer + '/' + id;

function count(register, documents) {
  const conflict = { error: 'conflict' }, incomplete = { error: 'incomplete' };
  const entries = new Map(), papers = new Map();
  for (const [rows, index, field] of [[register, entries, 'unit'], [documents, papers, 'id']]) {
    if (!Array.isArray(rows)) return incomplete;
    for (const row of rows) {
      if (!token(row?.issuer) || !token(row[field]) ||
          !Object.values(row).every(token)) return incomplete;
      const id = key(row, row[field]);
      if (index.has(id) && !isDeepStrictEqual(index.get(id), row)) return conflict;
      index.set(id, row);
    }
  }

  // A reissue has one predecessor within its issuer. No forks or unit changes.
  const replaced = new Set();
  for (const row of papers.values()) {
    const entry = row.unit && entries.get(key(row, row.unit));
    if (entry && ['group', 'design'].some(f => row[f] && row[f] !== entry[f])) return conflict;
    if (!row.replaces) continue;
    const parent = key(row, row.replaces);
    const prior = papers.get(parent);
    if (replaced.has(parent) || (prior?.unit && row.unit && prior.unit !== row.unit)) return conflict;
    replaced.add(parent);
  }

  const units = new Set(), roots = new Set(), unresolved = [];
  for (const [id, paper] of papers) {
    let row = paper;
    const seen = new Set();
    while (row) {
      const ref = key(row, row.id);
      if (seen.has(ref)) return conflict;
      seen.add(ref);
      if (!row.replaces) break;
      row = papers.get(key(row, row.replaces));
    }
    // Every document back to the original must identify the same registered unit.
    if (!row || !paper.unit || !entries.has(key(paper, paper.unit)) ||
        [...seen].some(ref => papers.get(ref).unit !== paper.unit)) {
      unresolved.push(id);
      continue;
    }
    units.add(key(paper, paper.unit));
    roots.add(key(row, row.id));
  }
  return { documents: papers.size, units: units.size, lineages: roots.size, unresolved: unresolved.sort() };
}

function* orders(rows) {
  if (rows.length === 0) yield [];
  for (const [i, row] of rows.entries()) {
    for (const rest of orders(rows.filter((_, j) => j !== i))) yield [row, ...rest];
  }
}

const path = process.argv[2];
const { register, documents, cases } = JSON.parse(readFileSync(path || new URL('./cases.json', import.meta.url), 'utf8'));
if (path) {
  console.log(JSON.stringify(count(register, documents)));
} else {
  assert.equal(cases.length, 20);
  assert.equal(new Set(cases.map(c => c.name)).size, cases.length);
  for (const c of cases) {
    const rows = c.keep ? c.keep.map(i => documents[i]) : [...documents];
    if (c.add) rows.push(c.add);
    assert.deepEqual(count(register, rows), c.expect, c.name);
    assert.deepEqual(count([...register].reverse(), rows.reverse()), c.expect, c.name);
    console.log(c.name, JSON.stringify(c.expect));
  }
  let permutations = 0;
  for (const rows of orders(documents)) {
    assert.deepEqual(count(register, rows), cases[0].expect);
    assert.deepEqual(count(register, [...rows, { ...rows[0] }]), cases[0].expect);
    permutations++;
  }
  assert.equal(permutations, 720);
  console.log('20 cases passed. All 720 document orders agree, with and without a duplicate.');
}
