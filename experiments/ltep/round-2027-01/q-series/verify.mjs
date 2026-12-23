import {readFileSync} from 'node:fs';
import {pathToFileURL} from 'node:url';
import {CONTRACT,REQUIRED,ROLES,binding,ref,envelopeData,requireFact as req,epoch,json} from './contract.mjs';
const V='VALID',U='INDETERMINATE',I='INVALID';
const upper = p=>{req(epoch(p.genTime)&&epoch(p.accuracy)&&epoch(p.genTime+p.accuracy),'invalid clock');return p.genTime+p.accuracy;};
export function evaluate(input,ctx){
  // Only the bounded no-copy contract is implemented. Unsupported inputs fail execution, not evidence.
  req(input?.contract===CONTRACT&&ctx?.contract===CONTRACT,'unsupported contract');
  req(input.externalCopy===null,'external-copy branch not implemented');
  req(input.route===ctx.route&&epoch(ctx.knowledgeTime),'context mismatch');
  req(json(ctx.originalRoles)===json(ROLES)&&json(ctx.deadlineBearingRoles)===json(REQUIRED),'inventory policy mismatch');
  req(Array.isArray(ctx.originalKeys)&&ctx.originalKeys.length===13&&new Set(ctx.originalKeys).size===13,'wrong key inventory');
  const K=ctx.knowledgeTime, keys=ctx.keys, first=input.firstProof, renewal=input.renewal;
  const hist=envelopeData(ctx.history,keys);
  req(ctx.history.keyId==='history-authority'&&hist.kind==='key-history'&&epoch(hist.issuedAt)&&epoch(hist.coverageUntil)&&hist.issuedAt<=K&&K<hist.coverageUntil,'no admitted history');
  const historyKeys=new Map(hist.keys.map(k=>[k.keyId,k]));
  req(historyKeys.size===13&&ctx.originalKeys.every(id=>historyKeys.has(id)&&historyKeys.get(id).spki===keys[id]?.spki&&historyKeys.get(id).deadline===keys[id]?.deadline&&epoch(keys[id].deadline)),'history and policy mismatch');
  const certLimits=[], records=new Map(), storedKeys=new Set();
  for(const env of input.originals){
    const item=envelopeData(env,keys);
    req(item.kind==='original'&&item.route===ctx.route&&ROLES.includes(item.role)&&!records.has(item.role)&&ctx.originalKeys.includes(env.keyId),'wrong original role or duplicate');
    records.set(item.role,item);storedKeys.add(env.keyId);
    if(REQUIRED.includes(item.role)){
      req(item.certificate?.keyId==='certificate-issuer','missing or unknown certificate assertion');
      const c=envelopeData(item.certificate,keys);
      req(c.kind==='signed-certificate-assertion'&&c.serial==='synthetic:'+item.role&&c.subjectKey===env.keyId&&c.subjectSPKI===keys[env.keyId].spki&&epoch(c.notBefore)&&epoch(c.notAfter)&&c.notBefore===0&&c.notAfter>0,'certificate assertion mismatch');
      certLimits.push(c.notAfter);
    }else req(!('certificate' in item),'unexpected deadline-bearing assertion');
  }
  req(json([...records.keys()])===json([...records.keys()].sort()),'original ordering mismatch');
  const missingOriginals=ROLES.filter(r=>!records.has(r));
  const missingDeadlineItems=REQUIRED.filter(r=>!records.has(r));
  req(missingOriginals.length===1&&['ExecutionReceipt','CertificateStatus'].includes(missingOriginals[0]),'outside fixed single-omission contract');
  req(storedKeys.size===12,'matched key-count precondition not met');
  const p=envelopeData(first,keys),r=envelopeData(renewal,keys);
  req(first.keyId==='first-tsa'&&renewal.keyId==='renewal-tsa'&&p.kind==='first-proof'&&r.kind==='renewal'&&p.route===ctx.route&&r.route===ctx.route,'proof signer/route mismatch');
  const packDigest=binding(input.originals),P=upper(p),R=upper(r);
  const storedBytesBinding=p.packDigest===packDigest&&r.packDigest===packDigest&&r.firstProofRef===ref(first)?V:I;
  const baseLimits=[...ctx.originalKeys.map(id=>keys[id].deadline), keys['certificate-issuer'].deadline,keys['history-authority'].deadline,keys['first-tsa'].deadline,ctx.algorithmDeadlines.Ed25519,ctx.hashDeadlines.SHA256];
  const terminalLimits=[keys['renewal-tsa'].deadline,ctx.algorithmDeadlines.Ed25519,ctx.hashDeadlines.SHA256];
  req([...baseLimits,...terminalLimits].every(epoch),'bad protection limits');
  const terminalDeadline=Math.min(...terminalLimits);
  const keyOnlyDeadline=Math.min(...baseLimits);
  const firstTimestampDeadline=missingDeadlineItems.length?null:Math.min(...baseLimits,...certLimits);
  // H/C scope: each needs the complete stipulated historical original inventory.
  // No claim of general authorization evaluation; the missing prerequisite is enough.
  const originalInventoryComplete=missingOriginals.length===0;
  req(!originalInventoryComplete,'complete-pack authorization outside this contract');
  const H=originalInventoryComplete?null:U,C=originalInventoryComplete?null:U;
  let preservation,reason;
  if(storedBytesBinding===I){preservation=I;reason='STORED_BYTES_BINDING_MISMATCH';}
  else if(firstTimestampDeadline===null){preservation=U;reason='ORG_HISTORY_PROOF_UNAVAILABLE';}
  else if(!(P<firstTimestampDeadline&&P<=R&&R<firstTimestampDeadline&&R<=K&&K<terminalDeadline)){preservation=I;reason='DESIGNATED_ROUTE_DEADLINE_VIOLATION';}
  else{preservation=V;reason='DESIGNATED_ROUTE_PROTECTED';}
  return {historicalAuthorization:H,currentAdmissibility:C,preservation,preservationReason:reason,storedBytesBinding,missingOriginals,missingDeadlineItems,keysInStoredPack:storedKeys.size,keysRecoverableFromPolicyAndHistory:historyKeys.size,keyOnlyDeadline,firstTimestampDeadline,terminalDeadline,P,R,K};
}
if(import.meta.url===pathToFileURL(process.argv[1]??'').href){
 try{
  const [vectorFile,ctxFile,id]=process.argv.slice(2);
  const input=JSON.parse(readFileSync(vectorFile,'utf8')).find(x=>x.id===id);
  req(input,'unknown vector');
  console.log(JSON.stringify(evaluate(input,JSON.parse(readFileSync(ctxFile,'utf8'))),null,2));
 }catch(error){console.error('NOT_RUN/ERROR:',error.message);process.exitCode=2;}
}
