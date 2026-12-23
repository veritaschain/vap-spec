// Fixed laboratory inputs. No case labels, generation seeds or expected outcomes in the evaluator.
import { execFileSync } from 'node:child_process';
import { createPublicKey, verify } from 'node:crypto';
import { readFileSync } from 'node:fs';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { B, enc, H, hex, need } from '../codec.mjs';

const V = 'VALID', X = 'INVALID', U = 'INDETERMINATE';
const result = (outcome, reason) => ({ execution: 'EXECUTED', outcome, reason });
const digest = bytes => hex(H(bytes));
const local = name => fileURLToPath(new URL(name, import.meta.url));
const time = value => Number.isSafeInteger(value) && value >= 0;
const signature = (key, text, encoded) => {
  if (encoded === undefined) return 'ABSENT';
  const bytes = Buffer.from(encoded, 'base64');
  return bytes.length === 64 && bytes.toString('base64') === encoded &&
    verify(null, B(text), key, bytes) ? 'MATCH' : 'MISMATCH';
};
function publicKey(spki) {
  need(/^[0-9a-f]{88}$/.test(spki), 'invalid context SPKI');
  const key = createPublicKey({ format: 'der', type: 'spki', key: Buffer.from(spki, 'hex') });
  need(key.asymmetricKeyType === 'ed25519', 'unexpected key type');
  return key;
}

// Use the original R01 verifier on the published R01 bytes, without importing its report.
export function replay() {
  const directory = local('../fixtures/R01-complete/');
  const names = ['statement.cbor', 'receipt.cbor', 'historical-policy.cbor', 'issuer-auth.cbor'];
  const files = names.map(name => readFileSync(directory + name));
  const r = JSON.parse(execFileSync(process.execPath, [
    local('../verify.mjs'), directory, local('../fixtures/context.json'), 'all'
  ], { timeout: 30000 }));
  need([r.inclusion, r.registration_replay].every(v => v.execution === 'EXECUTED' &&
    [V, X, U].includes(v.outcome)), 'R01 did not return two outcomes');
  need(names.every((n, i) => r.input_shape[n].sha256 === digest(files[i])), 'R01 bytes changed');
  return { packSha256: digest(enc(files)), contextSha256: r.context_sha256,
    registration: r.registration_replay.outcome, inclusion: r.inclusion.outcome };
}

function checkTransfer(ctx, entry, old, next, P, K) {
  const { signedText, signatures } = entry;
  const m = JSON.parse(signedText);
  const evidence = {
    manifestSha256: digest(B(signedText)),
    old: signature(old, signedText, signatures.old),
    next: signature(next, signedText, signatures.next)
  };
  const prior = JSON.stringify({ serial: ctx.previous.serial, spki: ctx.previous.spki });
  let check;
  if (m.kind !== 'successor' || m.domain !== ctx.domain || m.serial !== ctx.previous.serial + 1 ||
      m.previousSha256 !== digest(B(prior)) || m.successorSpki !== ctx.successorSpki ||
      !time(m.issuedAt) || m.issuedAt <= P) check = result(X, 'TRANSFER_BINDING_MISMATCH');
  else if (m.issuedAt > K) check = result(U, 'NO_TRANSFER_AT_REVIEW');
  else if (evidence.old === 'MISMATCH' || evidence.next === 'MISMATCH')
    check = result(X, 'TRANSFER_SIGNATURE_MISMATCH');
  else if (evidence.old === 'ABSENT' || evidence.next === 'ABSENT') {
    if (!ctx.inventoryComplete) check = result(U, 'TRANSFER_INVENTORY_INCOMPLETE');
    else check = result(X, evidence.old === 'ABSENT' ? 'OLD_ROOT_APPROVAL_ABSENT' : 'NEW_ROOT_APPROVAL_ABSENT');
  } else check = result(V, 'BOTH_ROOTS_APPROVED');
  return { ...evidence, issuedAt: m.issuedAt, ...check };
}

function current(historical, transfer, status, sig, ctx, pack, P, K) {
  if (historical.outcome !== V) return result(historical.outcome, 'HISTORICAL_PRECONDITION');
  if (transfer.outcome !== V) return result(transfer.outcome, transfer.reason);
  if (sig !== 'MATCH' || status.domain !== ctx.domain || status.grant !== ctx.grant ||
      status.kind !== 'grant-status' || status.packSha256 !== pack || !time(status.publishedAt) ||
      !time(status.nextUpdate) || status.publishedAt < transfer.issuedAt || status.publishedAt >= status.nextUpdate)
    return result(X, 'STATUS_BINDING_MISMATCH');
  if (!(status.publishedAt <= K && K < status.nextUpdate)) return result(U, 'NO_STATUS_AT_REVIEW');
  if (status.state === 'GOOD') return result(V, 'CURRENT_GRANT_GOOD');
  if (status.state !== 'COMPROMISED' || !time(status.compromiseStart) || !time(status.discoveredAt) ||
      status.compromiseStart > status.discoveredAt || status.discoveredAt <= P ||
      status.discoveredAt > status.publishedAt) return result(X, 'BAD_COMPROMISE_RECORD');
  return status.compromiseStart <= P ? result(X, 'COMPROMISE_AT_OR_BEFORE_BOUND')
                                    : result(V, 'COMPROMISE_AFTER_BOUND');
}

function preservation(r, transfer, a, sig, ctx, P, K) {
  if (r.inclusion !== V) return result(r.inclusion, 'INCLUSION_PRECONDITION');
  if (transfer.outcome !== V) return result(transfer.outcome, transfer.reason);
  if (sig !== 'MATCH' || a.domain !== ctx.domain || a.kind !== 'renewal' ||
      a.packSha256 !== r.packSha256 || ctx.firstProof.packSha256 !== r.packSha256)
    return result(X, 'RENEWAL_BINDING_MISMATCH');
  if (![a.renewedAt, a.firstProtectionUntil, a.terminalProtectionUntil].every(time) ||
      !(P <= transfer.issuedAt && transfer.issuedAt <= a.renewedAt && a.renewedAt <= K &&
        a.renewedAt < a.firstProtectionUntil && K < a.terminalProtectionUntil))
    return result(X, 'RENEWAL_WINDOW_MISMATCH');
  return result(V, 'PROTECTED_THROUGH_REVIEW');
}

export function evaluate(input, ctx, r) {
  const { genTime, accuracy, packSha256 } = ctx.firstProof;
  const P = genTime + accuracy, K = ctx.knowledgeTime;
  need(ctx.contract === 'LTEP-ROUND-2027-01-M-v0' && typeof ctx.inventoryComplete === 'boolean' &&
    [genTime, accuracy, P, K, ctx.executedAt, ctx.authorizationExpiresAt].every(time) && P < K &&
    ctx.previous.serial === 1 && ctx.previous.spki !== ctx.successorSpki, 'invalid context');
  const old = publicKey(ctx.previous.spki), next = publicKey(ctx.successorSpki);
  const historicalAuthorization = r.registration !== V ? result(r.registration, 'REGISTRATION_PRECONDITION')
    : packSha256 !== r.packSha256 || !(ctx.executedAt <= P && P < ctx.authorizationExpiresAt)
      ? result(X, 'HISTORICAL_PROOF_MISMATCH') : result(V, 'AUTHORIZATION_REPLAYED');
  const transfer = checkTransfer(ctx, input.transfer, old, next, P, K);
  const status = JSON.parse(input.status.signedText), archive = JSON.parse(input.archive.signedText);
  const statusSignature = signature(next, input.status.signedText, input.status.signature);
  const archiveSignature = signature(next, input.archive.signedText, input.archive.signature);
  const currentAdmissibility = current(historicalAuthorization, transfer, status, statusSignature,
    ctx, r.packSha256, P, K);
  const saved = preservation(r, transfer, archive, archiveSignature, ctx, P, K);
  return { proofUpper: P, knowledgeTime: K, compromiseStart: status.compromiseStart ?? null,
    transfer, statusSignature, archiveSignature, historicalAuthorization, currentAdmissibility,
    preservation: saved };
}

export function verifyFiles(inputPath, contextPath, r) {
  const input = readFileSync(inputPath), context = readFileSync(contextPath);
  return { input_shape: { input_sha256: digest(input), context_sha256: digest(context), r01: r },
    ...evaluate(JSON.parse(input), JSON.parse(context), r) };
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  if (process.argv.length !== 4) throw Error('Usage: node m-series/verify.mjs CASE_JSON CONTEXT_JSON');
  console.log(JSON.stringify(verifyFiles(process.argv[2], process.argv[3], replay()), null, 2));
}
