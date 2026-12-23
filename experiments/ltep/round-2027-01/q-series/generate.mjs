import {createPrivateKey,createPublicKey,sign} from 'node:crypto';
import {mkdirSync,writeFileSync} from 'node:fs';
import {CONTRACT,REQUIRED,ROLES,json,binding,ref} from './contract.mjs';
const target=process.argv[2];
if(!target) throw Error('supply a new output directory');
mkdirSync(target,{recursive:false});
const keys={}, privateKeys={};
const ids=Array.from({length:13},(_,i)=>'item-'+String(i+1).padStart(2,'0'));
for(const [i,id] of [...ids,'certificate-issuer','history-authority','first-tsa','renewal-tsa'].entries()){
  const seed=Buffer.alloc(32, i+101);
  const pk=createPrivateKey({key:Buffer.concat([Buffer.from('302e020100300506032b657004220420','hex'),seed]),format:'der',type:'pkcs8'});
  privateKeys[id]=pk;
  keys[id]={spki:createPublicKey(pk).export({format:'der',type:'spki'}).toString('hex'),deadline:id==='renewal-tsa'?100000:110000};
}
function seal(keyId,body){
  const signedText=json(body);
  return {keyId,signedText,signature:sign(null,Buffer.from(signedText,'utf8'),privateKeys[keyId]).toString('base64')};
}
// 14 stipulated original roles, 13 distinct item keys. Document and CMS share a key.
const freeIds=[...ids];const byRole={};
for(const role of ROLES){if(role==='Document') byRole[role]=byRole.CMS;else byRole[role]=freeIds.shift();}
if(freeIds.length!==0) throw Error('key inventory mismatch');
const context={contract:CONTRACT,route:'urn:ltep:q:synthetic-route',knowledgeTime:90000,originalRoles:ROLES,deadlineBearingRoles:REQUIRED,keys,originalKeys:ids,algorithmDeadlines:{Ed25519:120000},hashDeadlines:{SHA256:115000},history:seal('history-authority',{kind:'key-history',issuedAt:1000,coverageUntil:105000,keys:ids.map(id=>({keyId:id,spki:keys[id].spki,deadline:keys[id].deadline}))})};
const complete=ROLES.map(role=>{
  const keyId=byRole[role];
  const body={kind:'original',role,route:context.route,opaquePayload:'synthetic:'+role};
  if(REQUIRED.includes(role)) body.certificate=seal('certificate-issuer',{kind:'signed-certificate-assertion',serial:'synthetic:'+role,subjectKey:keyId,subjectSPKI:keys[keyId].spki,notBefore:0,notAfter:role==='ExecutionReceipt'?68000:70000});
  return seal(keyId,body);
});
function fixture(id,omit){
 const originals=complete.filter((_,i)=>ROLES[i]!==omit);
 const firstProof=seal('first-tsa',{kind:'first-proof',route:context.route,packDigest:binding(originals),genTime:19999,accuracy:1});
 const renewal=seal('renewal-tsa',{kind:'renewal',route:context.route,packDigest:binding(originals),firstProofRef:ref(firstProof),genTime:59999,accuracy:1});
 return {id,contract:CONTRACT,route:context.route,externalCopy:null,originals,firstProof,renewal};
}
const output=(name,value)=>writeFileSync(target+'/'+name,JSON.stringify(value,null,2)+'\n',{flag:'wx'});
output('context.json',context);
output('vectors.json',[fixture('Q01-absent','ExecutionReceipt'),fixture('Q02-absent','CertificateStatus')]);
