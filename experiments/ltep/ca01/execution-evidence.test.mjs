// Offline counterfactuals. CA01 supplies a release scope and a role interval only.
import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { readFileSync } from 'node:fs';
import test from 'node:test';

const sha256 = data => createHash('sha256').update(data).digest('hex');
const input = readFileSync(new URL('LTEP-CA01-inputs.txt', import.meta.url));
assert.equal(sha256(input), 'e5bf5018d58be8800b1564e7c509ff5e79598ef9c4b42e0ca6e85c7d9d12de5d');
const fixture = JSON.parse(input.toString('utf8'));
const signed = id => fixture.records.find(r => r.id === id).signed_text;
const manifest = signed('release-manifest');
const scope = {
  manifest: sha256(manifest),
  environment: JSON.parse(manifest).environment,
  policy: sha256(signed('approval-policy')),
};

// Each trial resets the same attempt. Only the simulator sees the complete start history.
const attempt = { ...scope, id: 'run-1' };
const slots = ['direct/early', 'direct/late', 'queued/early', 'queued/late'];
function simulate({ decision, enforce, ready, slot = 'queued/late' }) {
  assert.ok(slots.includes(slot));
  const starts = [];
  if ((!enforce || decision === 'allow') && ready) starts.push({ ...attempt, slot });
  return { decision, starts };
}

// Each slot covers a route and a time interval. Only observed slots supply rows.
function sample(run, covered) {
  return covered.map(slot => ({ slot, starts: run.starts.filter(s => s.slot === slot) }));
}

// The reviewer receives neither the decision nor the simulator's internal state.
function assess(target, rows) {
  if (rows === null) return 'incomplete';
  const seen = new Set();
  let started = false;
  for (const { slot, starts } of rows) {
    if (!slots.includes(slot) || seen.has(slot)) return 'ambiguous';
    if (!Array.isArray(starts)) return 'ambiguous';
    seen.add(slot);
    for (const start of starts) {
      if (start.slot !== slot) return 'ambiguous';
      if (start.id !== target.id) continue;
      if (Object.keys(target).some(k => start[k] !== target[k])) return 'ambiguous';
      started = true;
    }
  }
  if (started) return 'start observed';
  return seen.size === slots.length ? 'no start in scope' : 'incomplete';
}

const stopped = simulate({ decision: 'refuse', enforce: true, ready: true });
const bypass = simulate({ decision: 'refuse', enforce: false, ready: true });

test('the same refusal and three empty observations fit both a stop and a start', () => {
  assert.equal(stopped.decision, bypass.decision);
  assert.equal(stopped.starts.length, 0);
  assert.equal(bypass.starts.length, 1);
  const partial = slots.slice(0, 3);
  assert.deepEqual(sample(stopped, partial), sample(bypass, partial));
  assert.equal(assess(attempt, sample(bypass, partial)), 'incomplete');
  assert.equal(assess(attempt, sample(stopped, slots)), 'no start in scope');
  assert.equal(assess(attempt, sample(bypass, slots)), 'start observed');
});

test('every subset preserves visible starts and limits negative findings to full coverage', () => {
  assert.equal(assess(attempt, null), 'incomplete');
  for (let mask = 0; mask < 2 ** slots.length; mask++) {
    const covered = slots.filter((_, i) => mask & (1 << i));
    const empty = covered.length === slots.length ? 'no start in scope' : 'incomplete';
    assert.equal(assess(attempt, sample(stopped, covered)), empty);
    for (const slot of slots) {
      const run = simulate({ decision: 'allow', enforce: true, ready: true, slot });
      const expected = covered.includes(slot) ? 'start observed' : 'incomplete';
      assert.equal(assess(attempt, sample(run, covered)), expected);
    }
  }
});

test('a duplicate, an unknown slot or a misplaced start invalidates the comparison', () => {
  for (const replacement of ['direct/early', 'unlisted']) {
    const rows = sample(stopped, [...slots.slice(0, 3), replacement]);
    assert.equal(rows.length, slots.length);
    assert.equal(assess(attempt, rows), 'ambiguous');
  }
  const misplaced = sample(bypass, slots);
  misplaced[0].starts = misplaced[3].starts.splice(0);
  assert.equal(assess(attempt, misplaced), 'ambiguous');
  const missingList = sample(stopped, slots);
  delete missingList[1].starts;
  assert.equal(assess(attempt, missingList), 'ambiguous');
});

test('a retry has its own ID and conflicting scope under one ID is ambiguous', () => {
  const retry = { ...attempt, id: 'run-2' };
  const rows = sample(bypass, slots);
  assert.equal(assess(retry, rows), 'no start in scope');
  assert.equal(assess(retry, rows.slice(-1)), 'incomplete');
  for (const key of Object.keys(scope)) {
    assert.equal(assess({ ...attempt, [key]: 'different' }, rows), 'ambiguous', key);
  }
});

test('only the ready enforcing path changes outcome when the gate decision changes', () => {
  for (const [enforce, ready, expected] of [
    [true, true, [0, 1]], [false, true, [1, 1]],
    [true, false, [0, 0]], [false, false, [0, 0]],
  ]) {
    const pair = ['refuse', 'allow'].map(decision => simulate({ decision, enforce, ready }));
    assert.deepEqual(pair.map(run => run.starts.length), expected);
    if (!ready) {
      // An unrelated outage yields exactly the same complete observations as a stop.
      assert.deepEqual(sample(pair[1], slots), sample(stopped, slots));
      assert.deepEqual(pair[0], stopped);
    }
  }
});

// A hypothetical single-use grant for this release. These are trial rules outside RP-7.3.
// Times are exact model ticks in milliseconds. A grant is spent on admission, before startup.
const role = JSON.parse(signed('role-assignment'));
const from = Date.parse(role.valid_from);
const until = Date.parse(role.valid_until);
const checkAt = until - 60_000;
const grant = 'trial-grant';

// A view is a stipulated history of one authority. null means it was unavailable.
function reasons(at, view) {
  if (view === null) return null;
  const applies = kind => view.some(e => e.grant === grant && e.kind === kind && e.effective <= at);
  const result = [];
  if (at < from || at >= until) result.push('outside role interval');
  if (applies('withdraw')) result.push('withdrawn');
  if (applies('admit')) result.push('already admitted');
  return result;
}

test('the role interval includes its start and excludes its end', () => {
  assert.deepEqual(reasons(from - 1, []), ['outside role interval']);
  assert.deepEqual(reasons(from, []), []);
  assert.deepEqual(reasons(until - 1, []), []);
  assert.deepEqual(reasons(until, []), ['outside role interval']);
});

test('an effective withdrawal can be missing from the version used at admission', () => {
  const changes = [
    { grant, kind: 'withdraw', effective: checkAt, received: checkAt + 5_000 },
  ];
  const local = at => changes.filter(e => e.received <= at);
  assert.deepEqual(reasons(checkAt - 1, changes), []);
  assert.deepEqual(reasons(checkAt, changes), ['withdrawn']);
  assert.deepEqual(reasons(checkAt, local(checkAt)), []);
  assert.deepEqual(reasons(checkAt + 4_999, local(checkAt + 4_999)), []);
  assert.deepEqual(reasons(checkAt + 5_000, local(checkAt + 5_000)), ['withdrawn']);
  assert.equal(reasons(checkAt, null), null);
});

test('a failed startup can consume a grant even when all observed slots are empty', () => {
  const history = [];
  function admit(request) {
    const findings = reasons(checkAt, history);
    if (findings.length) return { decision: 'refuse', findings };
    history.push({ grant, kind: 'admit', effective: checkAt, id: request.id });
    return { decision: 'allow', findings };
  }
  const first = admit(attempt);
  assert.deepEqual(first, { decision: 'allow', findings: [] });
  const run = simulate({ decision: first.decision, enforce: true, ready: false });
  assert.equal(assess(attempt, sample(run, slots)), 'no start in scope');
  assert.deepEqual(admit({ ...attempt, id: 'run-2' }), {
    decision: 'refuse', findings: ['already admitted'],
  });
  assert.deepEqual(history.map(e => e.id), ['run-1']);
});

test('withdrawal and prior admission can both apply to the same grant', () => {
  const used = { grant, kind: 'admit', effective: checkAt - 1 };
  const withdrawn = { grant, kind: 'withdraw', effective: checkAt };
  assert.deepEqual(reasons(checkAt, [used, { ...withdrawn, grant: 'other' }]), ['already admitted']);
  assert.deepEqual(reasons(checkAt, [withdrawn]), ['withdrawn']);
  assert.deepEqual(reasons(checkAt, [used, withdrawn]), ['withdrawn', 'already admitted']);
  assert.deepEqual(reasons(checkAt, [withdrawn, used]), ['withdrawn', 'already admitted']);
});
