import { createHash, createPublicKey, verify } from 'node:crypto';

export const hash = bytes => createHash('sha256').update(bytes).digest('hex');

export function signedDigest({ text, signature }) {
  return hash(Buffer.concat([Buffer.from(text), Buffer.from(signature, 'base64')]));
}

// The caller picks the role. No record can choose its own verification key.
export function readSigned(key, record) {
  if (!key || !record || typeof record.text !== 'string' || typeof record.signature !== 'string') {
    throw new Error('Missing signed record or key');
  }
  const publicKey = createPublicKey(key);
  const sig = Buffer.from(record.signature, 'base64');
  if (publicKey.asymmetricKeyType !== 'ed25519' || sig.length !== 64 ||
      sig.toString('base64') !== record.signature || !verify(null, Buffer.from(record.text), publicKey, sig)) {
    throw new Error('Invalid signature');
  }
  return JSON.parse(record.text);
}
