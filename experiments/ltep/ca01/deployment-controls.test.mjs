// Counterfactuals for a single public case. No deployments, external inputs or signing keys.
import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { readFileSync } from 'node:fs';
import test from 'node:test';

const sha256 = bytes => createHash('sha256').update(bytes).digest('hex');
const input = readFileSync(new URL('LTEP-CA01-inputs.txt', import.meta.url));
assert.equal(sha256(input), 'e5bf5018d58be8800b1564e7c509ff5e79598ef9c4b42e0ca6e85c7d9d12de5d');
const fixture = JSON.parse(input.toString('utf8'));
const records = new Map(fixture.records.map(r => [r.id, r]));
const fields = id => JSON.parse(records.get(id).signed_text);
const approval = records.get('change-approval');
const approved = fields('change-approval');
const manifest = fields('release-manifest');
const receipt = fields('original-preservation-receipt');
const deployment = fields('deployment-event');
const runtime = fields('runtime-event');
const artifact = Buffer.from(fixture.synthetic_artifact_base64, 'base64');

test('the first observation admits different signing orders and assignment states', () => {
  const role = fields('role-assignment');
  const deploy = Date.parse(deployment.observed_at);
  const archive = Date.parse(receipt.observed_at);
  // Choose witnesses outside both clocks' uncertainty intervals. None is an observed signing time.
  const witnesses = ['07:59', '09:59', '10:02'].map(time => {
    const at = Date.parse(`2030-04-15T${time}:00Z`);
    assert.ok(at < archive - 1000);
    assert.ok(Math.abs(at - deploy) > 1000);
    return {
      withinAssignment: Date.parse(role.valid_from) <= at && at < Date.parse(role.valid_until),
      beforeDeployment: at < deploy,
    };
  });
  assert.deepEqual(witnesses, [
    { withinAssignment: false, beforeDeployment: true },
    { withinAssignment: true, beforeDeployment: true },
    { withinAssignment: true, beforeDeployment: false },
  ]);
});

// verify.mjs checks the full file. Stipulate a single acceptable signed object in this model.
// The decision does not read the later deployment, runtime or archive observations.
const signedDigest = r => sha256(Buffer.concat([
  Buffer.from(r.signed_text, 'utf8'), Buffer.from(r.signature_base64, 'base64'),
]));
const expectedApproval = signedDigest(approval);
const request = Object.freeze({
  attempt: 'trial-1',
  environment: manifest.environment,
  manifest: sha256(records.get('release-manifest').signed_text),
  policy: sha256(records.get('approval-policy').signed_text),
});

function decide(req, presented) {
  const digest = presented ? signedDigest(presented) : null;
  const allowed = digest === expectedApproval && approved.decision === 'approve' &&
    req.environment === approved.environment && req.manifest === approved.manifest_sha256 &&
    req.policy === approved.policy_sha256;
  return Object.freeze({ ...req, digest, allowed });
}

// Two local paths see the same decision. Observe calls to start separately from the decision log.
function enforcing(req, decision, start) {
  if (!decision.allowed || decision.attempt !== req.attempt) return;
  if (decision.environment !== req.environment || decision.manifest !== req.manifest) return;
  if (decision.policy !== req.policy) return;
  start();
}

function advisory(_req, _decision, start) {
  start();
}

function observe(path, req, decision, loaded = artifact) {
  const starts = [];
  path(req, decision, () => starts.push(sha256(loaded)));
  return starts;
}

const permit = decide(request, approval);
const withheld = decide(request, null);

test('a successful start alone cannot distinguish the two paths', () => {
  assert.equal(permit.allowed, true);
  assert.equal(permit.digest, receipt.object_sha256);
  assert.equal(deployment.change, approved.change);
  assert.equal(deployment.manifest_sha256, request.manifest);
  assert.equal(deployment.release, manifest.release);
  assert.equal(runtime.release, manifest.release);
  assert.equal(deployment.loaded_artifact_sha256, runtime.loaded_artifact_sha256);
  for (const path of [enforcing, advisory]) {
    assert.deepEqual(observe(path, request, permit), [runtime.loaded_artifact_sha256]);
  }
});

test('withholding approval separates a refusal from its effect on each path', () => {
  assert.equal(withheld.allowed, false);
  assert.equal(withheld.digest, null);
  assert.deepEqual(observe(enforcing, request, withheld), []);
  assert.deepEqual(observe(advisory, request, withheld), [runtime.loaded_artifact_sha256]);
});

test('the change name survives an edit to the signature but the approval binding fails', () => {
  const signature = Buffer.from(approval.signature_base64, 'base64');
  signature[0] ^= 1;
  const edited = { ...approval, signature_base64: signature.toString('base64') };
  const decision = decide(request, edited);
  assert.notEqual(decision.digest, permit.digest);
  assert.equal(decision.allowed, false);
  assert.deepEqual(observe(enforcing, request, decision), []);
});

test('the enforcing path rejects a permit reused for a different attempt or scope', () => {
  for (const change of [
    { attempt: 'trial-2' }, { environment: 'other-sim' },
    { manifest: sha256('other manifest') }, { policy: sha256('other policy') },
  ]) {
    const changed = { ...request, ...change };
    const field = Object.keys(change)[0];
    assert.deepEqual(observe(enforcing, changed, permit), [], field);
    // A new attempt may receive its own decision. The approval covers only the original scope.
    const fresh = decide(changed, approval);
    assert.equal(fresh.allowed, field === 'attempt', field);
    assert.deepEqual(observe(enforcing, changed, fresh), field === 'attempt' ? [manifest.artifact_sha256] : [], field);
  }
});

test('a copied manifest digest and a measurement agree until the loaded bytes change', () => {
  const copied = manifest.artifact_sha256;
  assert.equal(copied, runtime.loaded_artifact_sha256);
  assert.deepEqual(observe(enforcing, request, permit), [copied]);
  const substituted = Buffer.from(artifact);
  substituted[0] ^= 1;
  const measured = observe(enforcing, request, permit, substituted);
  assert.deepEqual(measured, [sha256(substituted)]);
  assert.notEqual(measured[0], copied);
});

// Fixed local JSON snapshots only. The caller supplies the previously retained comparison value.
const second = { ...request, attempt: 'trial-2' };
const log = [permit, decide(second, null)];
const checkpoint = rows => sha256(JSON.stringify(rows));
const compare = (rows, prior) => prior == null ? null : checkpoint(rows) === prior;

test('replacing a refusal and its local checkpoint still conflicts with the retained checkpoint', () => {
  const retained = checkpoint(log);
  const rewritten = [log[0], decide(second, approval)];
  assert.equal(log[1].allowed, false);
  assert.equal(rewritten[1].allowed, true);
  assert.equal(compare(log, retained), true);
  assert.equal(compare(rewritten, checkpoint(rewritten)), true);
  assert.equal(compare(rewritten, retained), false);
  assert.equal(compare(rewritten, null), null);
});

test('a checkpoint can match even when a refusal was omitted before capture', () => {
  const expectedAttempts = [request.attempt, second.attempt];
  const captured = log.filter(row => row.allowed);
  const retained = checkpoint(captured);
  assert.equal(compare(captured, retained), true);
  assert.deepEqual(expectedAttempts.filter(id => !captured.some(row => row.attempt === id)), ['trial-2']);
});
