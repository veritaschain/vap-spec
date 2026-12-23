import {createHash, createPublicKey, verify as verifySignature} from 'node:crypto';
export const CONTRACT = 'LTEP-ROUND-2027-01-Q-v0';
export const REQUIRED = Object.freeze(['Certificate','OrganizationAuthorization','OperationPermit','ExecutionReceipt','ExecutionBindingEvidence','OrganizationDelegationPath','OrganizationApprovalSet','OrganizationDelegationStatus']);
export const OTHER = Object.freeze(['Document','RegistrationAuthorization','SIM','SignaturePolicy','CertificateStatus','CMS']);
export const ROLES = Object.freeze([...REQUIRED,...OTHER].sort());
export const hash = bytes => createHash('sha256').update(bytes).digest('hex');
export const json = value => JSON.stringify(value);
export const binding = envelopes => hash(json(envelopes.map(e=>[e.keyId,e.signedText,e.signature])));
export const ref = envelope => binding([envelope]);
export function requireFact(condition, message) { if (!condition) throw Error(message); }
export function envelopeData(env, keys) {
  requireFact(env && typeof env.signedText==='string' && typeof env.keyId==='string' && typeof env.signature==='string','malformed envelope');
  const key = keys[env.keyId];
  requireFact(typeof key?.spki==='string' && /^[0-9a-f]+$/.test(key.spki),'untrusted key');
  const signature=Buffer.from(env.signature,'base64');
  requireFact(signature.length===64 && signature.toString('base64')===env.signature,'noncanonical signature');
  requireFact(verifySignature(null,Buffer.from(env.signedText,'utf8'),createPublicKey({key:Buffer.from(key.spki,'hex'),format:'der',type:'spki'}),signature),'signature mismatch');
  return JSON.parse(env.signedText);
}
export const epoch = v=>Number.isSafeInteger(v)&&v>=0;
