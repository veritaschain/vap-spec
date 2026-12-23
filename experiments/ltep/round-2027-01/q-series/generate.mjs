// Deterministic public test keys. Never use them for production.
import { createHash, createPrivateKey, createPublicKey, sign } from 'node:crypto';
import { mkdirSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';

const out = process.argv[2];
if (!out || process.argv.length !== 3) throw Error('Usage: node generate.mjs NEW_DIRECTORY');
const domain = 'LTEP-Q-ITEMS-v0';
const hash = text => createHash('sha256').update(text).digest('hex');
const roles = [
  'Certificate', 'OrganizationAuthorization', 'OperationPermit', 'ExecutionReceipt',
  'ExecutionBindingEvidence', 'OrganizationDelegationPath', 'OrganizationApprovalSet',
  'OrganizationDelegationStatus', 'RegistrationAuthorization', 'SIM',
  'SignaturePolicy', 'CertificateStatus', 'CMS'
];
function testKey(role) {
  const seed = createHash('sha256').update(domain + '/' + role).digest();
  const privateKey = createPrivateKey({ format: 'der', type: 'pkcs8',
    key: Buffer.concat([Buffer.from('302e020100300506032b657004220420', 'hex'), seed]) });
  const spki = createPublicKey(privateKey).export({ type: 'spki', format: 'der' }).toString('base64');
  return { privateKey, spki };
}
const keys = Object.fromEntries([...roles, 'Clock'].map(role => [role, testKey(role)]));
function seal(role, body) {
  const signedText = JSON.stringify({ domain, role, ...body });
  const signature = sign(null, Buffer.from(signedText), keys[role].privateKey).toString('base64');
  return { signedText, signature };
}
const policy = {}, history = {};
const originals = [{ role: 'Document', text: 'Synthetic approval Q / revision 1' }];
for (const [i, role] of roles.entries()) {
  const spki = keys[role].spki;
  policy[role] = { spki, keyUntil: 130000 + i * 100 };
  history[role] = spki;
  // Role-bound certificate observations are inside the original only.
  const observation = i < 8 ? { certificate: { serial: 'lab-' + i, expires: 70000 + i * 1000 } } : {};
  originals.push(seal(role, { spki, ...observation }));
}
const context = { domain, knowledgeTime: 90000, policy, history,
  clock: keys.Clock.spki, algorithmUntil: 120000, hashUntil: 110000 };
function fixture(missing) {
  const items = originals.filter(x => !x.signedText || JSON.parse(x.signedText).role !== missing);
  const storedText = JSON.stringify(items);
  const first = seal('Clock', { kind: 'first', digest: hash(storedText), upper: 20000 });
  const renewal = seal('Clock', { kind: 'renewal', digest: hash(JSON.stringify([first.signedText, first.signature])),
    upper: 60000, protectedUntil: 100000 });
  return { storedText, first, renewal };
}
mkdirSync(out);
function save(name, data) {
  writeFileSync(join(out, name + '.json'), JSON.stringify(data, null, 2) + '\n', { flag: 'wx' });
}
save('context', context);
save('Q01-absent', fixture('ExecutionReceipt'));
save('Q02-absent', fixture('CertificateStatus'));
