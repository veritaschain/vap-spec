import {createPrivateKey, createPublicKey, sign, createHash} from 'node:crypto';
import {writeFileSync, mkdirSync, existsSync} from 'node:fs';
import {join} from 'node:path';
import {CONTRACT, DOMAIN, digest, recordId} from './wire.mjs';

const out = process.argv[2];
if (!out || existsSync(out)) throw Error('Specify a new output directory');
mkdirSync(out, {recursive:true});
const names = ['policy','receipt-1','status','archive','history','root-1','root-2','root-3'];
// These fixed keys are intentionally PUBLIC synthetic keys. Never use for real systems.
const keys = Object.fromEntries(names.map(id => {
  const seed = createHash('sha256').update(CONTRACT+' test-only '+id).digest();
  return [id, createPrivateKey({key:Buffer.concat([Buffer.from('302e020100300506032b657004220420','hex'),seed]),format:'der',type:'pkcs8'})];
}));
const trust = {contract:CONTRACT, domain:DOMAIN, keys:Object.fromEntries(names.map(id=>[id,createPublicKey(keys[id]).export({format:'der',type:'spki'}).toString('base64')])),
  initialRoot:'root-1', receiptKey:'receipt-1', grant:'grant-1', route:'route-1', completeTransferSignerInventory:true,
  assumptions:'Caller pins this separate synthetic context and selects K; no external time, real key status, independent custody or real authority asserted.'};
const store = {};
function record(kind, fields, signers) {
  const signedText = JSON.stringify({contract:CONTRACT,domain:DOMAIN,kind,...fields});
  const signatures = [...signers].sort().map(k => [k,sign(null,Buffer.from(signedText,'utf8'),keys[k]).toString('base64')]);
  const envelope = {signedText,signatures};
  const id = recordId(envelope);
  store[id] = envelope;
  return id;
}
function base() {
  return {A:10000,K:90000,genTime:19999,accuracy:1,expiresAt:30000,authorityEnd:110000,
    currentHistoryIssued:45000,terminalDeadline:100000,statuses:[{epoch:1,status:'GOOD',publishedAt:80000,nextUpdate:110000}],
    transfers:[{serial:2,predecessor:1,oldRoot:'root-1',newRoot:'root-2',issuedAt:45000,signers:['root-1','root-2']}]};
}
function scenario(id, variant) {
  const s=base();
  switch(id) {
    case 'M03': s.statuses=[{epoch:2,status:'REVOKED',revocationKind:'ORDINARY',effectiveTime:variant?20000:20001,publishedAt:80000,nextUpdate:110000}]; break;
    case 'M04': s.statuses[0].publishedAt=variant?90001:90000;break;
    case 'M05': s.currentHistoryIssued=variant?90001:90000;break;
    case 'M06': s.terminalDeadline=variant?89999:90001;break;
    case 'M07': s.genTime=29998;s.accuracy=variant?3:1;break;
    case 'M08': s.authorityEnd=variant?9999:10001;break;
    case 'F01': s.K=variant?90001:90000;s.statuses.push({epoch:2,status:'REVOKED',revocationKind:'COMPROMISE',compromiseStart:19999,publishedAt:90001,nextUpdate:110000});break;
    case 'F02': s.K=variant?90001:90000;s.transfers.push({serial:3,predecessor:2,oldRoot:'root-2',newRoot:'root-3',issuedAt:90001,signers:['root-3']});break;
    default:throw Error(id);
  }
  return s;
}
function materialize(s) {
  const actionText=JSON.stringify({operation:'synthetic-op-1',grant:'grant-1',executedAt:s.A,domain:DOMAIN});
  const actionDigest=digest(Buffer.from(actionText,'utf8'));
  const grant=record('grant',{grant:'grant-1',validFrom:0,expiresAt:s.expiresAt},['policy']);
  const authority=record('receipt-authority',{issuer:'receipt-1',role:'RECEIPT_AUTHORITY',validFrom:0,validUntil:s.authorityEnd},['policy']);
  const receipt=record('receipt',{issuer:'receipt-1',grant:'grant-1',actionDigest,executedAt:s.A},['receipt-1']);
  const firstProof=record('first-proof',{receipt,actionDigest,genTime:s.genTime,accuracy:s.accuracy},['archive']);
  const renewal=record('renewal',{route:'route-1',firstProof,receipt,actionDigest,renewalUpper:60000,firstDeadline:70000,terminalProtectionUntil:s.terminalDeadline},['archive']);
  const historicalStatus=record('historical-status',{target:'grant-1',knownAt:0,status:'GOOD'},['status']);
  const historicalHistory=record('history',{serial:1,issuedAt:0,coverageUntil:90000},['history']);
  const history=record('history',{serial:2,issuedAt:s.currentHistoryIssued,coverageUntil:110000},['history']);
  const statuses=s.statuses.map(p=>record('status',{target:'grant-1',...p},['status']));
  const transfers=s.transfers.map(({signers,...p})=>record('transfer',p,signers));
  return {K:s.K,actionText,grant,authority,receipt,firstProof,renewal,historicalStatus,historicalHistory,histories:[history],statuses,transfers};
}
const cases={};
for (const id of ['M03','M04','M05','M06','M07','M08','F01','F02']) for (const variant of [false,true]) {
  cases[id+'-'+(variant?'variant':'control')]=materialize(scenario(id,variant));
}
writeFileSync(join(out,'context.json'),JSON.stringify(trust,null,2)+'\n');
writeFileSync(join(out,'vectors.json'),JSON.stringify({contract:CONTRACT,records:store,cases},null,2)+'\n');
console.log(JSON.stringify({cases:Object.keys(cases).length,distinctRecords:Object.keys(store).length}));
