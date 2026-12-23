import { createHash, createPublicKey, verify } from 'node:crypto';

export const CONTRACT = 'LTEP-ROUND-2027-01-GAP-v0';
export const DOMAIN = 'urn:ltep:round:2027-01:gap';
export const digest = bytes => createHash('sha256').update(bytes).digest('hex');
export const recordId = envelope => digest(Buffer.from(JSON.stringify([envelope.signedText, envelope.signatures]), 'utf8'));
export const isTime = x => Number.isSafeInteger(x) && x >= 0;

export function decodeRecord(store, id, kind) {
  if (typeof id !== 'string' || !Object.hasOwn(store, id)) return { outcome: 'INDETERMINATE', reason: 'RECORD_MISSING' };
  const e = store[id];
  try {
    if (typeof e.signedText !== 'string' || !Array.isArray(e.signatures) ||
      recordId(e) !== id ||
      !e.signatures.every(s => Array.isArray(s) && s.length === 2 && typeof s[0] === 'string' && typeof s[1] === 'string') ||
      new Set(e.signatures.map(s => s[0])).size !== e.signatures.length) throw Error();
    const p = JSON.parse(e.signedText);
    if (p.contract !== CONTRACT || p.domain !== DOMAIN || p.kind !== kind) throw Error();
    return { outcome: 'VALID', payload: p, envelope: e };
  } catch {
    return { outcome: 'INVALID', reason: 'RECORD_ID_OR_FORMAT_MISMATCH' };
  }
}

export function checkSignature(record, keyId, trust) {
  if (record.outcome !== 'VALID') return record.outcome;
  const key = Object.hasOwn(trust.keys, keyId) ? trust.keys[keyId] : null;
  if (!key) return 'INDETERMINATE';
  const entry = record.envelope.signatures.find(s => s[0] === keyId);
  if (!entry) return 'INDETERMINATE';
  try {
    const b = Buffer.from(entry[1], 'base64');
    if (b.length !== 64 || b.toString('base64') !== entry[1]) return 'INVALID';
    return verify(null, Buffer.from(record.envelope.signedText, 'utf8'),
      createPublicKey({key: Buffer.from(key, 'base64'), format: 'der', type: 'spki'}), b) ? 'VALID' : 'INVALID';
  } catch { return 'INVALID'; }
}
