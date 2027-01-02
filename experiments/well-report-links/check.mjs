// Fictional review decisions only. Do two reports refer to the same physical well?
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

const { reports, links, cases } = JSON.parse(
  readFileSync(new URL('./cases.json', import.meta.url), 'utf8')
);
const reportIds = new Set(reports.map(r => r.id));
assert.equal(reportIds.size, reports.length);
assert.equal(new Set(links.map(e => e.id)).size, links.length);
function checkPair(pair) {
  assert.equal(pair.length, 2);
  assert.notEqual(pair[0], pair[1]);
  for (const id of pair) assert.ok(reportIds.has(id), 'Unknown report ' + id);
}
for (const edge of links) {
  checkPair(edge.pair);
  assert.ok(['same', 'distinct'].includes(edge.relation));
  assert.ok(Number.isSafeInteger(edge.seen) && edge.seen > 0);
  assert.match(edge.basis, /\S/);
}

// Traverse only explicit same-well links. Keep a path to each reachable report.
// Sorting the evidence first makes path selection independent of input order.
function explore(start, edges) {
  const paths = new Map([[start, []]]);
  for (const [node, path] of paths) {
    for (const { id, pair: [a, b] } of edges) {
      const next = node === a ? b : node === b ? a : null;
      if (next && !paths.has(next)) paths.set(next, [...path, id]);
    }
  }
  return paths;
}

function review(pair, at, evidence) {
  checkPair(pair);
  assert.ok(Number.isSafeInteger(at) && at > 0);
  const [left, right] = [...pair].sort();
  const available = evidence.filter(e => e.seen <= at).sort((a, b) => a.id.localeCompare(b.id));
  const same = available.filter(e => e.relation === 'same');
  const distinct = available.filter(e => e.relation === 'distinct');
  const a = explore(left, same);
  const b = explore(right, same);

  // Quarantine a disputed group. A contradiction in an unrelated group stays local.
  const disputed = new Set();
  for (const group of [a, b]) {
    const internal = distinct.filter(e => e.pair.every(x => group.has(x)));
    if (internal.length) {
      for (const e of [...same, ...internal]) {
        if (e.pair.every(x => group.has(x))) disputed.add(e.id);
      }
    }
  }
  if (disputed.size) return ['conflict', [...disputed].sort()];
  if (a.has(right)) return ['same', a.get(right).slice().sort()];

  // A proof of difference needs one explicit distinction between the two groups.
  // Two inequalities in a chain tell us nothing about its endpoints.
  for (const { id, pair: [x, y] } of distinct) {
    for (const [u, v] of [[x, y], [y, x]]) {
      if (a.has(u) && b.has(v)) return ['distinct', [...a.get(u), id, ...b.get(v)].sort()];
    }
  }
  return ['unknown', []];
}

for (const [i, { pair, at, expect }] of cases.entries()) {
  const actual = review(pair, at, links);
  assert.deepEqual(actual, expect, 'Case ' + (i + 1));
  assert.deepEqual(review(pair, at, [...links].reverse()), actual);
  assert.deepEqual(review([...pair].reverse(), at, links), actual);
  assert.deepEqual(review(pair, at, links.filter(e => e.seen <= at)), actual);
  assert.deepEqual(review(pair, at, []), ['unknown', []]);
  console.log(i + 1, pair.join('/'), 'at', at, JSON.stringify(actual));
}
assert.equal(cases.length, 18);
console.log(cases.length, 'cases passed, including order, cutoff and evidence removal.');
