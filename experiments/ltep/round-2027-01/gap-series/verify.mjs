import {readFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {resolve} from 'node:path';
import {CONTRACT, DOMAIN, digest, isTime, decodeRecord, checkSignature} from './wire.mjs';
const V='VALID', X='INVALID', U='INDETERMINATE';
const result=(outcome,reason)=>({outcome,reason});
const okay=(reason)=>result(V,reason);
const bad=(reason)=>result(X,reason);
const unknown=(reason)=>result(U,reason);
const fail=(r)=>result(r.outcome,r.reason);
const timestamps=(...a)=>a.every(isTime);

function signed(store,id,kind,key,trust) {
  const rec=decodeRecord(store,id,kind);
  if(rec.outcome!==V) return rec;
  const outcome=checkSignature(rec,key,trust);
  return outcome===V ? rec : result(outcome,outcome===X?'SIGNATURE_INVALID':'SIGNATURE_OR_KEY_MISSING');
}
function actionAndProof(store,c,t,mutant) {
  const r=signed(store,c.receipt,'receipt',t.receiptKey,t);
  const p=signed(store,c.firstProof,'first-proof','archive',t);
  if(r.outcome!==V) return r;
  if(p.outcome!==V) return p;
  let a;
  try {a=JSON.parse(c.actionText);} catch {return bad('ACTION_FORMAT_INVALID');}
  const h=digest(Buffer.from(c.actionText,'utf8'));
  const rr=r.payload, pp=p.payload;
  if(a.domain!==DOMAIN || a.grant!==t.grant || rr.grant!==t.grant || rr.issuer!==t.receiptKey ||
    !timestamps(a.executedAt,rr.executedAt,pp.genTime,pp.accuracy) ||
    a.executedAt!==rr.executedAt || rr.actionDigest!==h || pp.actionDigest!==h || pp.receipt!==c.receipt)
    return bad('ACTION_OR_PROOF_BINDING_MISMATCH');
  const P=pp.genTime+(mutant==='M07-ignore-accuracy'?0:pp.accuracy);
  if(!isTime(P) || a.executedAt>P) return bad('PROOF_TIME_CONTRADICTION');
  return {outcome:V,A:a.executedAt,P,actionDigest:h};
}
function historical(store,c,t,ap,mutant) {
  if(ap.outcome!==V) return fail(ap);
  const grant=signed(store,c.grant,'grant','policy',t);
  const auth=signed(store,c.authority,'receipt-authority','policy',t);
  const status=signed(store,c.historicalStatus,'historical-status','status',t);
  const hist=signed(store,c.historicalHistory,'history','history',t);
  for(const rec of [grant,auth,status,hist]) if(rec.outcome!==V) return fail(rec);
  const g=grant.payload, a=auth.payload, s=status.payload, h=hist.payload;
  if(g.grant!==t.grant || a.issuer!==t.receiptKey || a.role!=='RECEIPT_AUTHORITY' || s.target!==t.grant ||
    !timestamps(g.validFrom,g.expiresAt,a.validFrom,a.validUntil,s.knownAt,h.issuedAt,h.coverageUntil))
    return bad('HISTORICAL_SCOPE_OR_FORMAT_MISMATCH');
  if(ap.A<g.validFrom || ap.P>=g.expiresAt) return bad('PROOF_UPPER_NOT_BEFORE_GRANT_EXPIRY');
  if(ap.A<a.validFrom || (mutant!=='M08-ignore-authority-expiry' && ap.A>=a.validUntil)) return bad('RECEIPT_ISSUER_NOT_AUTHORIZED_AT_A');
  if(!(h.issuedAt<=ap.A && ap.A<h.coverageUntil) || s.knownAt>ap.A) return unknown('HISTORICAL_EVIDENCE_UNAVAILABLE_AT_A');
  if(s.status!=='GOOD') return bad('HISTORICAL_STATUS_NOT_GOOD');
  return okay('AUTHORIZATION_REPLAYED');
}
function currentHistory(store,c,t,mutant) {
  const records=[];
  if(!Array.isArray(c.histories)) return unknown('NO_CURRENT_HISTORY_AS_OF_K');
  for(const id of c.histories) {
    const r=signed(store,id,'history','history',t);
    if(r.outcome!==V) return fail(r);
    const h=r.payload;
    if(!timestamps(h.issuedAt,h.coverageUntil,h.serial) || h.coverageUntil<=h.issuedAt) return bad('HISTORY_INTERVAL_MISMATCH');
    if((h.issuedAt<=c.K || mutant==='M05-ignore-history-issue') && c.K<h.coverageUntil) records.push(h);
  }
  return records.length ? okay('CURRENT_HISTORY_AVAILABLE') : unknown('NO_CURRENT_HISTORY_AS_OF_K');
}
function rootTransfers(store,c,t,mutant) {
  if(!Array.isArray(c.transfers)) return unknown('TRANSFER_INVENTORY_MISSING');
  const eligible=[];
  for(const id of c.transfers) {
    const r=decodeRecord(store,id,'transfer');
    if(r.outcome!==V) return fail(r);
    const p=r.payload;
    if(!timestamps(p.serial,p.predecessor,p.issuedAt) || typeof p.oldRoot!=='string' || typeof p.newRoot!=='string') return bad('TRANSFER_FORMAT_MISMATCH');
    // Authenticate the time/scope with the pinned incoming test key even if old approval is absent.
    const incoming=checkSignature(r,p.newRoot,t);
    if(incoming!==V) return result(incoming,'NEW_ROOT_SIGNATURE_NOT_ESTABLISHED');
    if(p.issuedAt<=c.K || mutant==='F02-apply-future-transfer') eligible.push(r);
  }
  eligible.sort((a,b)=>a.payload.serial-b.payload.serial);
  let serial=1, current=t.initialRoot, last=-1;
  for(const r of eligible) {
    const p=r.payload;
    if(p.serial!==serial+1 || p.predecessor!==serial || p.oldRoot!==current || p.oldRoot===p.newRoot || p.issuedAt<last)
      return bad('TRANSFER_CHAIN_MISMATCH');
    const old=checkSignature(r,p.oldRoot,t);
    if(old!==V) {
      if(old===U && !r.envelope.signatures.some(s=>s[0]===p.oldRoot) && t.completeTransferSignerInventory===true)
        return bad('OLD_ROOT_APPROVAL_ABSENT');
      return result(old,'OLD_ROOT_APPROVAL_NOT_ESTABLISHED');
    }
    last=p.issuedAt;serial=p.serial;current=p.newRoot;
  }
  return okay('IN_SCOPE_TRANSFERS_VERIFIED');
}
function currentStatus(store,c,t,ap,mutant) {
  if(!Array.isArray(c.statuses)) return unknown('NO_CURRENT_STATUS_AS_OF_K');
  const eligible=[];
  for(const id of c.statuses){
    const r=signed(store,id,'status','status',t);
    if(r.outcome!==V) return fail(r);
    const s=r.payload;
    if(s.target!==t.grant || !timestamps(s.publishedAt,s.nextUpdate,s.epoch) || s.nextUpdate<=s.publishedAt) return bad('STATUS_SCOPE_OR_INTERVAL_MISMATCH');
    if((s.publishedAt<=c.K || mutant==='M04-ignore-status-publication' ||
        (mutant==='F01-apply-future-adverse' && s.status==='REVOKED')) && c.K<s.nextUpdate) eligible.push(s);
  }
  if(!eligible.length) return unknown('NO_CURRENT_STATUS_AS_OF_K');
  eligible.sort((a,b)=>b.epoch-a.epoch);
  if(eligible.length>1 && eligible[0].epoch===eligible[1].epoch) return unknown('STATUS_EPOCH_CONFLICT');
  const s=eligible[0];
  if(s.status==='GOOD') return okay('CURRENT_GRANT_ADMISSIBLE');
  if(s.status!=='REVOKED') return unknown('STATUS_UNKNOWN');
  if(s.revocationKind==='ORDINARY' && isTime(s.effectiveTime)) {
    const reached=mutant==='M03-strict-revocation-boundary'?s.effectiveTime<ap.P:s.effectiveTime<=ap.P;
    return reached?bad('ORDINARY_REVOCATION_AT_OR_BEFORE_P'):okay('CURRENT_GRANT_ADMISSIBLE');
  }
  if(s.revocationKind==='COMPROMISE' && isTime(s.compromiseStart)) return s.compromiseStart<=ap.P?bad('COMPROMISE_AT_OR_BEFORE_P'):okay('CURRENT_GRANT_ADMISSIBLE');
  return unknown('REVOCATION_TIME_UNESTABLISHED');
}
function preservation(store,c,t,ap,history,transfer,mutant) {
  if(ap.outcome!==V) return fail(ap);
  const r=signed(store,c.renewal,'renewal','archive',t);
  if(r.outcome!==V) return fail(r);
  const p=r.payload;
  if(p.route!==t.route || p.firstProof!==c.firstProof || p.receipt!==c.receipt || p.actionDigest!==ap.actionDigest ||
    !timestamps(p.renewalUpper,p.firstDeadline,p.terminalProtectionUntil)) return bad('RENEWAL_BINDING_MISMATCH');
  if(p.renewalUpper<ap.P || p.renewalUpper>=p.firstDeadline || p.renewalUpper>c.K) return bad('RENEWAL_TIME_CONTRADICTION');
  if(mutant!=='M06-ignore-terminal-expiry' && c.K>=p.terminalProtectionUntil) return bad('TERMINAL_PROTECTION_EXPIRED');
  if(transfer.outcome!==V) return transfer;
  if(history.outcome!==V) return history;
  return okay('DESIGNATED_ROUTE_PROTECTED');
}
export const MUTANTS=['M03-strict-revocation-boundary','M04-ignore-status-publication','M05-ignore-history-issue','M06-ignore-terminal-expiry','M07-ignore-accuracy','M08-ignore-authority-expiry','F01-apply-future-adverse','F02-apply-future-transfer'];
export function evaluate(pack,c,t,{mutant=null}={}) {
  if(mutant!==null && !MUTANTS.includes(mutant)) throw Error('Unknown laboratory mutation');
  if(pack.contract!==CONTRACT || t.contract!==CONTRACT || t.domain!==DOMAIN || !isTime(c.K)) throw Error('Unusable test context');
  const store=pack.records;
  const ap=actionAndProof(store,c,t,mutant);
  const H=historical(store,c,t,ap,mutant);
  const hist=currentHistory(store,c,t,mutant);
  const transfers=rootTransfers(store,c,t,mutant);
  const C=H.outcome!==V?H:transfers.outcome!==V?transfers:hist.outcome!==V?hist:currentStatus(store,c,t,ap,mutant);
  const S=preservation(store,c,t,ap,hist,transfers,mutant);
  return {historicalAuthorization:H,currentAdmissibility:C,preservation:S};
}

if(process.argv[1] && resolve(process.argv[1])===fileURLToPath(import.meta.url)){
  const [packPath,contextPath,caseId]=process.argv.slice(2);
  try{
    if(!packPath||!contextPath||!caseId) throw Error('Usage: node verify.mjs <vectors.json> <context.json> <case-id>');
    const pack=JSON.parse(readFileSync(packPath)),trust=JSON.parse(readFileSync(contextPath));
    if(!Object.hasOwn(pack.cases,caseId)) throw Error('Unknown case');
    console.log(JSON.stringify(evaluate(pack,pack.cases[caseId],trust),null,2));
  }catch(e){console.error(e.message);process.exitCode=2;}
}
