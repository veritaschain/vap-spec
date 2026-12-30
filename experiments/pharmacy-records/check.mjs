// Run with node check.mjs. All records and decision rules are synthetic.
import { readFileSync } from 'node:fs'
import assert from 'node:assert/strict'

const input = JSON.parse(readFileSync(new URL('./cases.json', import.meta.url), 'utf8'))
const { subject, records, cases } = input
assert.equal(input.synthetic, true)
assert.equal(new Set(cases.map(c => c.id)).size, cases.length)

function verdict(values, positive, negative) {
  const seen = new Set(values)
  for (const value of seen) assert.ok(value === positive || value === negative)
  if (seen.size === 0) return 'unknown'
  if (seen.size > 1) return 'conflict'
  return seen.has(positive) ? 'yes' : 'no'
}

function evaluate(ids) {
  const rows = ids.map(id => {
    assert.ok(Object.hasOwn(records, id), 'Unknown evidence ID ' + id)
    return records[id]
  }).filter(r => r.registration === subject.registration && r.date === subject.date)
  return [
    verdict(rows.filter(r => r.kind === 'register').map(r => r.status), 'inactive', 'active'),
    verdict(rows.filter(r => r.kind === 'reason').map(r => r.reason), 'ownership_transfer', 'business_closure')
  ]
}

for (const { id, evidence, expected } of cases) {
  const actual = evaluate(evidence)
  assert.deepEqual(actual, expected, id)
  assert.deepEqual(evaluate([...evidence].reverse()), actual, id + ' order')
  assert.deepEqual(evaluate([...evidence, ...evidence]), actual, id + ' duplicates')
  console.log(id, ...actual)
}
