// Offline VSO trial. Both approvals use a fresh lab key, never a CA01 signing key.
import assert from 'node:assert/strict';
import { createHash, generateKeyPairSync, sign, verify } from 'node:crypto';
import { readFileSync } from 'node:fs';
import test from 'node:test';

const sha256 = bytes => createHash('sha256').update(bytes).digest('hex');
const input = readFileSync(new URL('LTEP-CA01-inputs.txt', import.meta.url));
assert.equal(sha256(input), 'e5bf5018d58be8800b1564e7c509ff5e79598ef9c4b42e0ca6e85c7d9d12de5d');
const fixture = JSON.parse(input);
const signedText = id => fixture.records.find(r => r.id === id).signed_text;
const { change, environment } = JSON.parse(signedText('change-approval'));
const policy = sha256(signedText('approval-policy'));
const issuer = generateKeyPairSync('ed25519');

// The second build keeps every label. Only the artifact digest in the manifest changes.
const bytesA = Buffer.from(fixture.synthetic_artifact_base64, 'base64');
const bytesB = Buffer.from(bytesA);
bytesB[0] ^= 1;
const manifestA = signedText('release-manifest');
const manifestB = manifestA.replace(sha256(bytesA), sha256(bytesB));
const buildA = { manifest: sha256(manifestA), bytes: bytesA };
const buildB = { manifest: sha256(manifestB), bytes: bytesB };

function approve(build, key = issuer.privateKey) {
  const text = Buffer.from(JSON.stringify({ change, environment, policy, manifest: build.manifest }));
  return { text, signature: sign(null, text, key) };
}

const approvalA = approve(buildA);
const approvalB = approve(buildB);
const objectId = approval => sha256(Buffer.concat([approval.text, approval.signature]));

// Reset the attempt between trials. The decision records which signed object it evaluated.
function request(build, approval) {
  return {
    attempt: 'trial-1', change, environment, policy,
    manifest: build.manifest, approval: objectId(approval),
  };
}

function decide(req, approval, checkManifest) {
  const decision = { ...req, approval: objectId(approval) };
  if (!verify(null, approval.text, issuer.publicKey, approval.signature)) {
    return { ...decision, verdict: 'untrusted' };
  }
  const scope = JSON.parse(approval.text);
  const matches = scope.change === req.change && scope.environment === req.environment &&
    scope.policy === req.policy && (!checkManifest || scope.manifest === req.manifest);
  return { ...decision, verdict: matches ? 'allow' : 'refuse' };
}

// An in-memory callback observes the selected bytes separately from the decision.
function observe(req, decision, bytes, enforce = true) {
  const starts = [];
  const bound = ['attempt', 'change', 'environment', 'policy', 'manifest', 'approval'].every(
    k => typeof req[k] === 'string' && req[k].length > 0 && req[k] === decision[k]
  );
  if (!enforce || (bound && decision.verdict === 'allow')) starts.push(sha256(bytes));
  return starts;
}

function trial(build, approval, { checkManifest = true, enforce = true } = {}) {
  const req = request(build, approval);
  const decision = decide(req, approval, checkManifest);
  return { decision, starts: observe(req, decision, build.bytes, enforce) };
}

test('two authentic lab approvals share the change label but bind different builds', () => {
  assert.equal(buildA.manifest, JSON.parse(signedText('change-approval')).manifest_sha256);
  assert.notEqual(buildA.manifest, buildB.manifest);
  assert.deepEqual(JSON.parse(manifestB), { ...JSON.parse(manifestA), artifact_sha256: sha256(bytesB) });
  assert.deepEqual(JSON.parse(approvalB.text), { ...JSON.parse(approvalA.text), manifest: buildB.manifest });
  assert.notEqual(objectId(approvalA), objectId(approvalB));
  for (const a of [approvalA, approvalB]) assert.ok(verify(null, a.text, issuer.publicKey, a.signature));
});

test('a matching approval gives the same observations on three different paths', () => {
  for (const [build, approval] of [[buildA, approvalA], [buildB, approvalB]]) {
    const exact = trial(build, approval);
    assert.equal(exact.decision.verdict, 'allow');
    assert.deepEqual(exact.starts, [sha256(build.bytes)]);
    assert.deepEqual(trial(build, approval, { checkManifest: false }), exact);
    assert.deepEqual(trial(build, approval, { enforce: false }), exact);
  }
});

test('crossing the approvals in either direction separates scope checking from label checking', () => {
  for (const [build, other] of [[buildA, approvalB], [buildB, approvalA]]) {
    const exact = trial(build, other);
    const label = trial(build, other, { checkManifest: false });
    assert.equal(exact.decision.approval, objectId(other));
    assert.equal(exact.decision.manifest, build.manifest);
    assert.equal(exact.decision.verdict, 'refuse');
    assert.deepEqual(exact.starts, []);
    assert.deepEqual(label.decision, { ...exact.decision, verdict: 'allow' });
    assert.deepEqual(label.starts, [sha256(build.bytes)]);
  }
});

test('the identical scope refusal can accompany a start on an advisory path', () => {
  const exact = trial(buildA, approvalB);
  const advisory = trial(buildA, approvalB, { enforce: false });
  assert.deepEqual(advisory.decision, exact.decision);
  assert.equal(advisory.decision.verdict, 'refuse');
  assert.deepEqual(exact.starts, []);
  assert.deepEqual(advisory.starts, [sha256(bytesA)]);
});

test('a start and the two archived approvals alone cannot identify the gate input', () => {
  const correct = trial(buildA, approvalA);
  const wrong = trial(buildA, approvalB, { checkManifest: false });
  const archive = [objectId(approvalA), objectId(approvalB)];
  const retained = ({ decision, starts }) => {
    const { attempt, change, environment, policy, manifest, verdict } = decision;
    return { archive, attempt, change, environment, policy, manifest, verdict, starts };
  };
  assert.deepEqual(retained(correct), retained(wrong));
  assert.notEqual(correct.decision.approval, wrong.decision.approval);
});

test('an edited statement and another signer fail authentication even on the label path', () => {
  const edited = { ...approvalB, text: approvalA.text };
  const foreign = approve(buildA, generateKeyPairSync('ed25519').privateKey);
  for (const approval of [edited, foreign]) {
    for (const checkManifest of [true, false]) {
      const run = trial(buildA, approval, { checkManifest });
      assert.equal(run.decision.verdict, 'untrusted');
      assert.deepEqual(run.starts, []);
    }
  }
});

test('an allow for one attempt cannot be reused with a different signed object or request', () => {
  const req = request(buildA, approvalA);
  const permit = decide(req, approvalA, true);
  assert.deepEqual(observe(req, permit, bytesA), [sha256(bytesA)]);
  const replacements = {
    approval: objectId(approvalB), manifest: buildB.manifest, attempt: 'trial-2',
    change: 'trial-change', policy: sha256('trial-policy'), environment: 'other-sim',
  };
  for (const [key, value] of Object.entries(replacements)) {
    const changed = { ...req, [key]: value };
    assert.deepEqual(observe(changed, permit, bytesA), [], key);
    const incomplete = { ...req };
    delete incomplete[key];
    assert.deepEqual(observe(incomplete, permit, bytesA), [], key);
    if (['change', 'policy', 'environment', 'manifest'].includes(key)) {
      assert.equal(decide(changed, approvalA, true).verdict, 'refuse', key);
    }
  }
});
