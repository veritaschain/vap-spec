import assert from 'node:assert/strict';
import { createHash, createPublicKey, verify } from 'node:crypto';
import { readFileSync } from 'node:fs';

// This checker accepts the single 2026-12-06 edition of LTEP-CA01.
const editionHash = 'e5bf5018d58be8800b1564e7c509ff5e79598ef9c4b42e0ca6e85c7d9d12de5d';
const inputPath = process.argv[2] ?? new URL('LTEP-CA01-inputs.txt', import.meta.url);
const input = readFileSync(inputPath);

function sha256(bytes) {
  return createHash('sha256').update(bytes).digest('hex');
}

const fileHash = sha256(input);
console.log(`Input: ${input.length} bytes, SHA-256 ${fileHash}`);
assert.equal(fileHash, editionHash, 'Input differs from the 2026-12-06 edition');

const fixture = JSON.parse(input.toString('utf8'));
const records = new Map();
for (const { id, key, signed_text, signature_base64 } of fixture.records) {
  const bytes = Buffer.from(signed_text, 'utf8');
  const signature = Buffer.from(signature_base64, 'base64');
  const publicKey = createPublicKey({
    key: Buffer.from(fixture.public_keys_spki_der_base64[key], 'base64'),
    format: 'der',
    type: 'spki',
  });
  assert.equal(publicKey.asymmetricKeyType, 'ed25519', key);
  assert.ok(verify(null, bytes, publicKey, signature), `Signature mismatch for ${id}`);
  records.set(id, { bytes, signature, fields: JSON.parse(signed_text) });
  console.log(`Signature OK: ${id} (${key})`);
}

function signedObject(id) {
  const { bytes, signature } = records.get(id);
  return Buffer.concat([bytes, signature]);
}

const artifact = Buffer.from(fixture.synthetic_artifact_base64, 'base64');
const manifest = records.get('release-manifest').bytes;
const policy = records.get('approval-policy').bytes;
const references = [
  ['release-manifest', 'artifact_sha256', artifact],
  ['role-assignment', 'policy_sha256', policy],
  ['change-approval', 'manifest_sha256', manifest],
  ['change-approval', 'policy_sha256', policy],
  ['deployment-event', 'manifest_sha256', manifest],
  ['deployment-event', 'loaded_artifact_sha256', artifact],
  ['runtime-event', 'loaded_artifact_sha256', artifact],
  ['original-preservation-receipt', 'object_sha256', signedObject('change-approval')],
  ['renewal-receipt', 'object_sha256', signedObject('original-preservation-receipt')],
];
const distinctDigests = new Set();
for (const [id, field, target] of references) {
  const digest = sha256(target);
  assert.equal(records.get(id).fields[field], digest, `Digest mismatch for ${id}.${field}`);
  distinctDigests.add(digest);
  console.log(`Digest OK: ${id}.${field} = ${digest}`);
}
console.log(
  `Verified ${records.size} Ed25519 signatures and ${references.length} SHA-256 fields ` +
  `(${distinctDigests.size} distinct digest values).`
);
