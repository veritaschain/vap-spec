// Run with node check.mjs. All records are fictional and local.
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'

const { records, cases } = JSON.parse(readFileSync(new URL('./cases.json', import.meta.url), 'utf8'))
const index = new Map(records.map(r => [r.id, r]))
assert.equal(index.size, records.length, 'Repeated source identifier')
assert.ok(cases.length > 0)
assert.equal(new Set(cases.map(c => c.id)).size, cases.length)

function day(d) {
  assert.match(d, /^\d{4}-\d\d-\d\d$/)
  assert.equal(new Date(d).toISOString().slice(0, 10), d)
}
function fields(row, names) {
  for (const name of names) {
    assert.ok(typeof row[name] === 'string' && row[name].trim(), name)
  }
}
const schema = {
  permit: ['number'], reissue: ['old', 'next'], disclosure: ['number', 'site', 'on'],
  list: ['number', 'on'], receipt: ['number', 'on']
}
for (const r of records) {
  assert.ok(Object.hasOwn(schema, r.kind))
  fields(r, ['id', 'issuer', 'holder', ...schema[r.kind]])
  day(r.seen)
  if (r.on) {
    day(r.on)
    assert.ok(r.on <= r.seen)
  }
}

// The exercise allows exactly one successor per issuer, holder and old number.
// No source states whether a business was lawfully operating.
function assess(c) {
  day(c.cutoff)
  fields(c, ['issuer', 'holder'])
  const pool = [...new Set(c.records)].map(id => {
    assert.ok(index.has(id), 'Unknown source ' + id)
    return index.get(id)
  }).filter(r => r.seen <= c.cutoff && r.issuer === c.issuer && r.holder === c.holder)
  const outcome = (result, items = []) => ({ result, proof: items.map(r => r.id).sort() })
  const open = () => outcome('open')
  const found = rows => rows.length ? outcome('supported', rows) : open()
  if (c.claim === 'reissued') {
    fields(c, ['old', 'next'])
    const links = pool.filter(r => r.kind === 'reissue' && r.old === c.old)
    if (new Set(links.map(r => r.next)).size > 1) return outcome('conflict', links)
    return found(links.filter(r => r.next === c.next))
  }
  fields(c, ['number'])
  const same = pool.filter(r => r.number === c.number)
  const permits = same.filter(r => r.kind === 'permit')
  if (c.claim === 'listedHolder') return found(permits)
  day(c.on)
  const dated = same.filter(r => r.on === c.on)
  switch (c.claim) {
    case 'disclosed': {
      fields(c, ['site'])
      const offices = dated.filter(r => r.kind === 'disclosure' && r.site === c.site)
      return permits.length && offices.length ? found([...permits, ...offices]) : open()
    }
    case 'received':
      return found(dated.filter(r => r.kind === 'receipt'))
    case 'appeared':
      return found(dated.filter(r => r.kind === 'list'))
    default:
      throw Error('Unknown claim ' + c.claim)
  }
}

for (const c of cases) {
  const actual = assess(c)
  assert.deepEqual(actual, { result: c.expected, proof: c.proof }, c.id)
  assert.deepEqual(assess({ ...c, records: [...c.records, ...c.records].reverse() }), actual)
  for (const id of actual.proof) {
    const smaller = c.records.filter(k => k !== id)
    assert.notEqual(assess({ ...c, records: smaller }).result, actual.result, c.id + ' minus ' + id)
  }
  console.log(c.id, actual.result, actual.proof.join(' + '))
}
console.log(cases.length, 'cases passed')
