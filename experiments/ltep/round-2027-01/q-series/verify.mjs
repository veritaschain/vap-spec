// Fixed-fixture interpreter. No generator, filenames, case IDs or expected values as inputs.
import { createHash, createPublicKey, verify } from 'node:crypto';
import { readFileSync } from 'node:fs';
import { pathToFileURL } from 'node:url';
import assert from 'node:assert/strict';

const domain = 'LTEP-Q-ITEMS-v0';
const required = ['Certificate', 'OrganizationAuthorization', 'OperationPermit',
  'ExecutionReceipt', 'ExecutionBindingEvidence', 'OrganizationDelegationPath',
  'OrganizationApprovalSet', 'OrganizationDelegationStatus'];
const roles = [...required, 'RegistrationAuthorization', 'SIM', 'SignaturePolicy',
  'CertificateStatus', 'CMS'];
const hash = text => createHash('sha256').update(text, 'utf8').digest('hex');
function fields(obj, names) {
  assert.ok(obj && typeof obj === 'object' && !Array.isArray(obj));
  assert.deepEqual(Object.keys(obj).sort(), names.split(' ').sort(), 'unexpected or missing fields');
}
function time(n) {
  assert.ok(Number.isSafeInteger(n) && n >= 0, 'bad time');
  return n;
}
function open(record, key, role) {
  fields(record, 'signedText signature');
  const bytes = Buffer.from(record.signature, 'base64');
  assert.equal(bytes.toString('base64'), record.signature);
  const publicKey = createPublicKey({ type: 'spki', format: 'der', key: Buffer.from(key, 'base64') });
  assert.equal(publicKey.asymmetricKeyType, 'ed25519');
  assert.ok(verify(null, Buffer.from(record.signedText, 'utf8'), publicKey, bytes), 'bad signature');
  const body = JSON.parse(record.signedText);
  assert.equal(body.domain, domain);
  assert.equal(body.role, role);
  return body;
}
export function evaluate(input, ctx) {
  fields(input, 'storedText first renewal');
  fields(ctx, 'domain policy history clock knowledgeTime algorithmUntil hashUntil');
  assert.equal(ctx.domain, domain);
  fields(ctx.policy, roles.join(' '));
  fields(ctx.history, roles.join(' '));
  const limits = [time(ctx.algorithmUntil), time(ctx.hashUntil)];
  const known = new Set();
  for (const role of roles) {
    const entry = ctx.policy[role];
    fields(entry, 'spki keyUntil');
    assert.equal(entry.spki, ctx.history[role], 'policy and history disagree');
    known.add(entry.spki);
    limits.push(time(entry.keyUntil));
  }
  assert.equal(known.size, roles.length);
  assert.ok(!known.has(ctx.clock));
  const first = open(input.first, ctx.clock, 'Clock');
  const renewal = open(input.renewal, ctx.clock, 'Clock');
  fields(first, 'domain role kind digest upper');
  fields(renewal, 'domain role kind digest upper protectedUntil');
  assert.equal(first.kind, 'first');
  assert.equal(renewal.kind, 'renewal');
  assert.equal(first.digest, hash(input.storedText), 'stored bytes changed');
  assert.equal(renewal.digest, hash(JSON.stringify([input.first.signedText, input.first.signature])),
    'renewal link mismatch');

  const items = JSON.parse(input.storedText);
  assert.ok(Array.isArray(items));
  assert.deepEqual(items[0], {role:'Document', text:'Synthetic approval Q / revision 1'});
  const present = new Set(), storedKeys = new Set();
  for (const item of items.slice(1)) {
    const { role } = JSON.parse(item.signedText);
    assert.ok(roles.includes(role) && !present.has(role), 'unexpected or duplicate role');
    const body = open(item, ctx.policy[role].spki, role);
    assert.equal(body.spki, ctx.policy[role].spki);
    if (required.includes(role)) {
      fields(body, 'domain role spki certificate');
      fields(body.certificate, 'serial expires');
      assert.ok(typeof body.certificate.serial === 'string' && body.certificate.serial.length);
      limits.push(time(body.certificate.expires));
    } else fields(body, 'domain role spki');
    present.add(role);
    storedKeys.add(body.spki);
  }
  const missing = roles.filter(role => !present.has(role));
  assert.ok(missing.length === 1 && ['ExecutionReceipt','CertificateStatus'].includes(missing[0]),
    'outside the two no-copy inputs');
  const K = time(ctx.knowledgeTime);
  assert.ok(time(first.upper) < time(renewal.upper) && renewal.upper < K &&
    K < time(renewal.protectedUntil), 'outside the stipulated protection interval');

  // Missing evidence for the original action blocks both authorization replays.
  // Only the preservation calculation has the narrower eight-role prerequisite.
  const incomplete = required.some(role => !present.has(role));
  const deadline = incomplete ? null : Math.min(...limits);
  if (deadline !== null) assert.ok(renewal.upper < deadline, 'outside the timely renewal fixture');
  return {
    missing: missing[0], storedKeys: storedKeys.size, availableKeys: known.size,
    storedBytesBinding: 'VALID', firstTimestampDeadline: deadline,
    historicalAuthorization: 'INDETERMINATE', currentAdmissibility: 'INDETERMINATE',
    preservation: incomplete ? 'INDETERMINATE' : 'VALID',
    preservationReason: incomplete ? 'ORG_HISTORY_PROOF_UNAVAILABLE' : null
  };
}
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  try {
    if (process.argv.length !== 4) throw Error('Usage: node verify.mjs INPUT.json CONTEXT.json');
    const read = p => JSON.parse(readFileSync(p, 'utf8'));
    console.log(JSON.stringify(evaluate(read(process.argv[2]), read(process.argv[3])), null, 2));
  } catch (err) {
    console.error('UNCONFIRMED:', err.message);
    process.exitCode = 2;
  }
}
