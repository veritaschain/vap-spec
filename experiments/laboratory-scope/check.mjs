// Offline teaching example. Each input row represents one resolved scope entry.
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

const fields = ['site', 'sample', 'parameter', 'method'];
const present = v => typeof v === 'string' && v.trim().length > 0;

function assess(claim, rows) {
  if (![claim.edition, ...fields.map(k => claim[k])].every(present)) return ['incomplete'];

  const evidence = new Map();
  const conflicts = new Set();
  for (const r of rows) {
    if (r.edition !== claim.edition || !present(r.id)) continue;
    const old = evidence.get(r.id);
    if (old && fields.some(k => old[k] !== r[k])) conflicts.add(r.id);
    evidence.set(r.id, r);
  }
  if (conflicts.size) return ['conflict', [...conflicts].sort()];

  // A near match is useful for explaining an error, never for proving the claim.
  const exact = [];
  const witnesses = new Map();
  for (const [id, row] of evidence) {
    if (!fields.every(k => present(row[k]))) continue;
    const differences = fields.filter(k => row[k] !== claim[k]);
    if (!differences.length) exact.push(id);
    if (differences.length === 1) {
      const [missing] = differences;
      if (!witnesses.has(missing) || id < witnesses.get(missing)) witnesses.set(missing, id);
    }
  }
  if (exact.length) return ['listed', exact.sort()];
  if (witnesses.size === fields.length) return ['split', fields.map(k => witnesses.get(k))];
  return ['unverified'];
}

const read = path => JSON.parse(readFileSync(path, 'utf8'));
if (process.argv[2]) {
  const { claim, rows } = read(process.argv[2]);
  console.log(JSON.stringify(assess(claim, rows)));
} else {
  const { claim, rows, cases } = read(new URL('./cases.json', import.meta.url));
  assert.equal(cases.length, 20);
  assert.equal(new Set(cases.map(c => c.name)).size, cases.length);
  for (const [i, c] of cases.entries()) {
    const target = { ...claim, ...c.change };
    const source = rows.filter(r => (!c.select || c.select.includes(r.id)) && !c.omit?.includes(r.id));
    source.push(...(c.append || []));
    const result = assess(target, source);
    assert.deepEqual(result, c.expect, c.name);
    assert.deepEqual(assess(target, [...source].reverse()), result);
    console.log(i + 1, JSON.stringify(result), c.name);
  }

  // Independent check: enumerate the 16 possible rows for four binary fields.
  // Row 0 is the target. Rows 1, 2, 4 and 8 each disagree in exactly one field.
  const all = Array.from({ length: 16 }, (_, bits) => {
    const row = { ...claim, id: String(bits) };
    fields.forEach((field, i) => { if (bits & (1 << i)) row[field] = 'other'; });
    return row;
  });
  let split = 0;
  for (let set = 0; set < 65536; set++) {
    const records = all.filter((_, i) => set & (1 << i));
    const [result] = assess(claim, records);
    const triples = [1, 2, 4, 8].every(i => set & (1 << i));
    assert.equal(result, (set & 1) ? 'listed' : triples ? 'split' : 'unverified');
    if (result === 'split') split++;
  }
  assert.equal(split, 2048);
  console.log('Checked 65,536 tables. In 2,048, every triple matches but the full entry is absent.');
}
