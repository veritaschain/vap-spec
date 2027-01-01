import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

const { query, reports, events, cases } = JSON.parse(
  readFileSync(new URL('./cases.json', import.meta.url), 'utf8')
);

// One fictional transfer. Report uploads establish amounts, never receipts.
const obsolete = new Set();
for (const [id, r] of Object.entries(reports)) {
  if (!r.supersedes) continue;
  const old = reports[r.supersedes];
  assert.ok(old && id !== r.supersedes);
  for (const field of ['holder', 'office', 'currency', 'series']) {
    assert.equal(old[field], r[field]);
  }
  obsolete.add(r.supersedes);
}
for (const row of [...Object.values(reports), ...Object.values(events)]) {
  assert.ok(Number.isSafeInteger(row.cents) && row.cents > 0);
  for (const key of ['office', 'holder', 'currency']) assert.match(row[key], /\S/);
}
for (const e of Object.values(events)) {
  assert.ok(['instruction', 'receipt', 'allocation'].includes(e.kind));
  assert.match(e.transfer, /\S/);
  if (e.kind === 'allocation') assert.match(e.report, /\S/);
}

const matches = row => row.office === query.office && row.holder === query.holder;
const current = Object.keys(reports).filter(id =>
  matches(reports[id]) && reports[id].currency === query.currency && !obsolete.has(id)
).sort();
assert.deepEqual(current, ['A2', 'B1']);

function review(ids, policy) {
  assert.ok(['split-allowed', 'single-report'].includes(policy));
  const used = [], ignored = [], receipts = [], proposed = new Map(), issues = new Set();
  for (const id of [...new Set(ids)].sort()) {
    assert.ok(Object.hasOwn(events, id), id);
    const e = events[id];
    if (!matches(e) || e.transfer !== query.transfer) {
      ignored.push(id);
      continue;
    }
    used.push(id);
    if (e.currency !== query.currency) {
      issues.add('currency');
      continue;
    }
    if (e.kind === 'instruction') continue;
    if (e.kind === 'receipt') {
      receipts.push(e.cents);
      continue;
    }
    // This fixture admits one allocation per transfer and report revision.
    const target = e.report;
    if (!Object.hasOwn(reports, target)) issues.add('unknown-report');
    else if (obsolete.has(target)) issues.add('superseded');
    else if (!current.includes(target)) issues.add('report-scope');
    else if (e.cents > reports[target].cents) issues.add('over-report');
    else if (proposed.has(target)) issues.add('repeat-target');
    else proposed.set(target, e.cents);
  }

  if (policy === 'single-report' && proposed.size > 1) issues.add('multiple-targets');
  const received = receipts.length === 1 ? receipts[0] : null;
  const total = [...proposed.values()].reduce((sum, n) => sum + BigInt(n), 0n);
  if (receipts.length > 1) issues.add('multiple-receipts');
  if (received !== null && total > BigInt(received)) issues.add('over-transfer');

  // A disputed batch is held in full. Unknown or disputed balances stay null.
  const safe = !issues.size && received !== null;
  const unallocated = safe ? received - Number(total) : null;
  const credits = safe ? Object.fromEntries(proposed) : {};
  let state = 'review';
  if (!issues.size) {
    if (received === null) state = 'unconfirmed';
    else if (!total) state = 'unallocated';
    else state = unallocated ? 'partial' : 'allocated';
  }
  return { state, received, credits, unallocated, issues: [...issues].sort(), used, ignored };
}

assert.equal(cases.length, 22);
assert.deepEqual(cases[3].ids, cases[20].ids);
for (const [i, { name, ids, expected, policy = query.policy }] of cases.entries()) {
  const result = review(ids, policy);
  assert.deepEqual(result, expected, name);
  assert.deepEqual(review([...ids].reverse(), policy), result, name);
  assert.deepEqual(review(ids.concat(ids), policy), result, name);
  const { credits, unallocated, received } = result;
  if (unallocated === null) assert.deepEqual(credits, {});
  else {
    assert.ok(unallocated >= 0);
    assert.equal(Object.values(credits).reduce((s, n) => s + n, unallocated), received);
    for (const [id, n] of Object.entries(credits)) {
      assert.ok(current.includes(id) && n > 0 && n <= reports[id].cents);
    }
  }
  console.log(i + 1, name, policy, JSON.stringify(result));
}
console.log(cases.length, 'cases passed, including reversal, duplicate IDs and balance checks.');
