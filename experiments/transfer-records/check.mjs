// Run with node check.mjs. No dependencies, network access or personal data.
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'

const { records, cases } = JSON.parse(readFileSync(new URL('./cases.json', import.meta.url)))
const byId = new Map(records.map(r => [r.id, r]))
assert.equal(byId.size, records.length, 'Duplicate record ID')
assert.equal(new Set(cases.map(c => c.id)).size, cases.length, 'Duplicate case ID')

function date(s) {
  assert.match(s, /^\d{4}-\d\d-\d\d$/)
  assert.equal(new Date(s).toISOString().slice(0, 10), s)
}
function requireFields(obj, fields) {
  for (const field of fields) assert.ok(typeof obj[field] === 'string' && obj[field].trim(), field)
}

const recordFields = {
  licenceEntry: ['holder'],
  delegationNotice: ['principal', 'operator', 'site'],
  applicantList: ['provider'],
  registry: ['provider'],
  webSearch: ['query', 'result'],
  inspection: ['entry']
}
for (const r of records) {
  date(r.asOf)
  date(r.available)
  assert.ok(r.asOf <= r.available)
  assert.ok(Object.hasOwn(recordFields, r.kind), 'Unknown record type')
  requireFields(r, ['id', 'issuer', ...recordFields[r.kind]])
}

// In these fixtures each source covers a single day. No observation carries forward.
function evidence(c) {
  date(c.on)
  date(c.cutoff)
  const visible = c.records.map(id => {
    assert.ok(byId.has(id), 'Unknown record ' + id)
    return byId.get(id)
  }).filter(r => r.available <= c.cutoff && r.asOf === c.on)
  const find = (kind, issuer, match) =>
    visible.find(r => r.kind === kind && r.issuer === issuer && match(r))?.id
  const licence = holder => find('licenceEntry', 'supervisor', r => r.holder === holder)
  const single = id => id ? [id] : []
  switch (c.claim) {
    case 'listedLicensee':
      requireFields(c, ['holder'])
      return single(licence(c.holder))
    case 'documentedDelegate': {
      requireFields(c, ['principal', 'operator', 'site'])
      const l = licence(c.principal)
      const d = find('delegationNotice', c.principal, r =>
        r.principal === c.principal && r.operator === c.operator && r.site === c.site)
      return l && d ? [l, d] : []
    }
    case 'appearsOnRegistry':
      requireFields(c, ['provider'])
      return single(find('registry', 'supervisor', r => r.provider === c.provider))
    case 'webSearchMiss':
      requireFields(c, ['query'])
      return single(find('webSearch', 'searchService', r => r.query === c.query && r.result === 'noMatch'))
    case 'entrySeenAtInspection':
      requireFields(c, ['entry'])
      return single(find('inspection', 'reviewer', r => r.entry === c.entry))
    default:
      throw Error('Unknown claim ' + c.claim)
  }
}

assert.ok(cases.length > 0)
for (const c of cases) {
  const support = evidence(c)
  assert.deepEqual(support, c.expected, c.id)
  // Reordering or copying the same evidence in these exercises adds no support.
  const repeated = [...c.records, ...c.records].reverse()
  assert.deepEqual(evidence({ ...c, records: repeated }), support, c.id + ' replay')
  for (const id of support) {
    const remaining = c.records.filter(key => key !== id)
    assert.deepEqual(evidence({ ...c, records: remaining }), [], c.id + ' without ' + id)
  }
  console.log(c.id, c.claim, support.length ? 'supported by ' + support.join(' + ') : 'unresolved')
}
// A matching location alone cannot fix a mismatched issuer, operator or date.
const north = cases.find(c => c.id === 'C3')
assert.deepEqual(evidence({ ...north, operator: 'T' }), [])
assert.deepEqual(evidence({ ...north, on: '2026-10-07', cutoff: '2026-10-07' }), [])
const notice = byId.get('A')
byId.set('A', { ...notice, issuer: 'another firm' })
assert.deepEqual(evidence(north), [])
byId.set('A', notice)
console.log(cases.length, 'cases passed')
