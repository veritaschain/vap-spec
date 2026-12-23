// Author-only regeneration. The runner never imports this file.
// These repeated-byte seeds are PUBLIC TEST DATA. Never use these keys outside this lab.
import { createPrivateKey, createPublicKey, sign } from 'node:crypto';
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { B, H, enc, hex } from '../codec.mjs';

const output = process.argv[2];
if (process.argv.length !== 3) throw Error('Usage: node m-series/generate.mjs NEW_DIRECTORY');
const r01 = new URL('../fixtures/R01-complete/', import.meta.url);
const files = ['statement.cbor', 'receipt.cbor', 'historical-policy.cbor', 'issuer-auth.cbor'];
const digest = hex(H(enc(files.map(name => readFileSync(new URL(name, r01))))));
const testKey = n => createPrivateKey({
  format: 'der', type: 'pkcs8',
  key: Buffer.concat([Buffer.from('302e020100300506032b657004220420', 'hex'), Buffer.alloc(32, n)])
});
const old = testKey(21), next = testKey(22);
const spki = k => hex(createPublicKey(k).export({ format: 'der', type: 'spki' }));
const signature = (k, text) => sign(null, B(text), k).toString('base64');
const domain = 'urn:ltep:round:2027-01:m';
const context = {
  contract: 'LTEP-ROUND-2027-01-M-v0', domain, grant: 'grant-1',
  executedAt: 10000, firstProof: { genTime: 19999, accuracy: 1, packSha256: digest },
  authorizationExpiresAt: 30000, knowledgeTime: 90000,
  previous: { serial: 1, spki: spki(old) }, successorSpki: spki(next),
  inventoryComplete: true
};
const manifest = JSON.stringify({
  domain, kind: 'successor', serial: 2, issuedAt: 45000,
  previousSha256: hex(H(B(JSON.stringify(context.previous)))), successorSpki: spki(next)
});
const transfer = { signedText: manifest, signatures: { old: signature(old, manifest), next: signature(next, manifest) } };
function signed(record) {
  const signedText = JSON.stringify({ domain, ...record });
  return { signedText, signature: signature(next, signedText) };
}
const archive = signed({
  kind: 'renewal', packSha256: digest, renewedAt: 60000,
  firstProtectionUntil: 70000, terminalProtectionUntil: 100000
});
const status = { kind: 'grant-status', grant: context.grant, packSha256: digest,
  publishedAt: 80000, nextUpdate: 110000 };
const compromised = start => signed({ ...status, state: 'COMPROMISED',
  compromiseStart: start, discoveredAt: 75000 });
const good = signed({ ...status, state: 'GOOD' });
const successorOnly = structuredClone(transfer);
delete successorOnly.signatures.old;
mkdirSync(output);
function emit(name, data) {
  writeFileSync(join(output, name + '.json'), JSON.stringify(data, null, 2) + '\n', { flag: 'wx' });
}
emit('context', context);
emit('M01-control', { transfer, status: compromised(20000), archive });
emit('M01-variant', { transfer, status: compromised(20001), archive });
emit('M02-control', { transfer, status: good, archive });
emit('M02-variant', { transfer: successorOnly, status: good, archive });
