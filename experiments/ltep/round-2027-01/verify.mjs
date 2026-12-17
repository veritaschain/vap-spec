// Recompute from a single case's public bytes and separately supplied fixture context.
// No generation, private keys, or expected-results import. Bounded synthetic research only.
import {readFileSync,readdirSync,statSync} from 'node:fs';
import {join,basename} from 'node:path';
import {H,hex,enc,dec,untag,checkSig,need,eq} from './codec.mjs';
const V='VALID',I='INVALID',U='INDETERMINATE';
const done=(outcome,reason,details={})=>({execution:'EXECUTED',outcome,reason,...details});
const skip=reason=>({execution:'NOT_RUN',outcome:null,reason});
const good=(reason,details)=>done(V,reason,details);
const bad=reason=>done(I,reason);
const missing=reason=>done(U,reason);
const aggregate=checks=>Object.values(checks).some(x=>x.outcome===I)?I:Object.values(checks).every(x=>x.outcome===V)?V:U;
function controlled(fn){try{return fn();}catch(e){if(e instanceof RangeError)return bad(e.message);throw e;}}
function opt(p){try{if(statSync(p).size>131072)throw new Error('out-of-bound input');return readFileSync(p);}catch(e){if(e.code==='ENOENT')return null;throw e;}}
function exactMap(obj,keys){need(obj instanceof Map&&obj.size===keys.length&&keys.every(k=>obj.has(k)));}
function key(x){need(typeof x==='string'&&/^[0-9a-f]{88}$/.test(x),'malformed fixture trust key');return Buffer.from(x,'hex');}
function inclusion(f,c){
 if(!f['statement.cbor'])return missing('SIGNED_STATEMENT_MISSING');
 if(!f['receipt.cbor'])return missing('RECEIPT_MISSING');
 return controlled(()=>{
  const [h,u,p,s]=untag(f['receipt.cbor']);exactMap(u,[396]);exactMap(u.get(396),[-1]);
  const proofs=u.get(396).get(-1);need(Array.isArray(proofs)&&proofs.length===1);
  const proof=dec(proofs[0]);need(Array.isArray(proof)&&proof.length===3);
  const [n,j,path]=proof;need(n===c.tree_size&&j===c.leaf_index&&n===3&&j===2,'tree shape mismatch against supplied context');
  need(Array.isArray(path)&&path.length===1&&Buffer.isBuffer(path[0])&&path[0].length===32);
  const leaf=H(Buffer.concat([Buffer.from([0]),f['statement.cbor']]));
  const root=H(Buffer.concat([Buffer.from([1]),path[0],leaf]));
  const ok=checkSig('service',key(c.service_spki),f['receipt.cbor'],root);
  return done(ok?V:I,ok?'DETACHED_ROOT_SIGNATURE_MATCH':'DETACHED_ROOT_SIGNATURE_MISMATCH',{leaf_sha256:hex(leaf),recomputed_root_sha256:hex(root),tree_size:n,leaf_index:j});
 });
}
function registration(f,c){
 const checks={};let p,a,s;
 checks.historical_policy=!f['historical-policy.cbor']?missing('HISTORICAL_POLICY_MISSING'):controlled(()=>{
  const b=f['historical-policy.cbor'];if(!checkSig('policy',key(c.policy_authority_spki),b))return bad('POLICY_SIGNATURE_MISMATCH');
  const x=dec(untag(b)[2]);exactMap(x,['id','from','to','allowed_type','issuer']);
  need(Number.isInteger(x.get('from'))&&Number.isInteger(x.get('to'))&&x.get('from')<x.get('to'));
  if(x.get('id')!==c.expected_policy_id||x.get('issuer')!==c.issuer||!(x.get('from')<=c.registration_epoch&&c.registration_epoch<x.get('to')))return bad('POLICY_NOT_APPLICABLE_AT_REGISTRATION');
  p=x;return good('HISTORICAL_POLICY_AUTHENTICATED_AND_APPLICABLE',{policy_id:x.get('id'),from:x.get('from'),to:x.get('to')});
 });
 checks.issuer_auth=!f['issuer-auth.cbor']?missing('ISSUER_AUTH_MISSING'):controlled(()=>{
  const b=f['issuer-auth.cbor'];if(!checkSig('issuer-auth',key(c.issuer_auth_authority_spki),b))return bad('ISSUER_AUTH_SIGNATURE_MISMATCH');
  const x=dec(untag(b)[2]);exactMap(x,['issuer','key_id','from','to','spki']);
  need(Number.isInteger(x.get('from'))&&Number.isInteger(x.get('to'))&&x.get('from')<x.get('to')&&Buffer.isBuffer(x.get('spki'))&&x.get('spki').length===44);
  if(x.get('issuer')!==c.issuer||x.get('key_id')!==c.expected_key_id||!(x.get('from')<=c.registration_epoch&&c.registration_epoch<x.get('to')))return bad('ISSUER_AUTH_NOT_APPLICABLE_AT_REGISTRATION');
  a=x;return good('HISTORICAL_ISSUER_AUTH_AUTHENTICATED_AND_APPLICABLE',{key_id:x.get('key_id'),key_sha256:hex(H(x.get('spki'))),from:x.get('from'),to:x.get('to')});
 });
 checks.statement_shape=!f['statement.cbor']?missing('SIGNED_STATEMENT_MISSING'):controlled(()=>{
  const [h,u,payload,signature]=untag(f['statement.cbor']);need(u instanceof Map&&u.size===0&&Buffer.isBuffer(payload)&&Buffer.isBuffer(signature)&&signature.length===64);dec(h);
  const x=dec(payload);exactMap(x,['type','subject','ca01_sha256','lab_batch_commitment']);
  need(typeof x.get('type')==='string'&&typeof x.get('subject')==='string'&&Buffer.isBuffer(x.get('ca01_sha256'))&&x.get('ca01_sha256').length===32&&Buffer.isBuffer(x.get('lab_batch_commitment'))&&x.get('lab_batch_commitment').length===32);
  s=x;return good('STATEMENT_PAYLOAD_PARSED',{type:x.get('type'),subject:x.get('subject'),ca01_sha256:hex(x.get('ca01_sha256')),lab_batch_commitment:hex(x.get('lab_batch_commitment'))});
 });
 checks.issuer_signature=!a||!s?skip('PREREQUISITE_UNAVAILABLE_OR_REJECTED'):controlled(()=>{
  // Verify issuer signature over exact protected header and payload, not reserialized payload.
  return checkSig('issuer',a.get('spki'),f['statement.cbor'])?good('ISSUER_SIGNATURE_MATCH'):bad('ISSUER_SIGNATURE_MISMATCH');
 });
 checks.policy_rule=!p||!s?skip('PREREQUISITE_UNAVAILABLE_OR_REJECTED'):s.get('type')===p.get('allowed_type')&&s.get('subject')===p.get('issuer')?good('POLICY_RULE_ACCEPTS_STATEMENT'):bad('POLICY_RULE_REJECTS_STATEMENT');
 const outcome=aggregate(checks);
 return done(outcome,outcome===V?'FIXTURE_REGISTRATION_RULES_REPLAYED':outcome===I?'DEMONSTRATED_REGISTRATION_MISMATCH':'REGISTRATION_EVIDENCE_INSUFFICIENT',{checks});
}
const args=process.argv.slice(2);
if(args.length<2||args.length>3||!['all','inclusion','registration'].includes(args[2]??'all')){console.error('Usage: node verify.mjs CASE_DIR CONTEXT_JSON [all|inclusion|registration]');process.exit(2);}
const [dir,ctxPath,which='all']=args;
const c=JSON.parse(readFileSync(ctxPath));
need(c.contract==='LTEP-ROUND-2027-01-v0'&&Number.isInteger(c.registration_epoch)&&Number.isInteger(c.review_epoch)&&c.registration_epoch<c.review_epoch&&c.tree_size===3&&c.leaf_index===2&&typeof c.expected_policy_id==='string'&&typeof c.expected_key_id==='string'&&typeof c.issuer==='string');
for(const k of ['service_spki','policy_authority_spki','issuer_auth_authority_spki'])key(c[k]);
const names=['statement.cbor','receipt.cbor','historical-policy.cbor','issuer-auth.cbor'];
const f=Object.fromEntries(names.map(n=>[n,opt(join(dir,n))]));
const input_shape=Object.fromEntries(names.map(n=>[n,f[n]===null?{present:false}:{present:true,bytes:f[n].length,sha256:hex(H(f[n]))}]));
let a,b;
if(which==='registration')a=skip('CHECK_NOT_REQUESTED');else a=inclusion(f,c);
if(which==='inclusion')b=skip('CHECK_NOT_REQUESTED');else b=registration(f,c);
console.log(JSON.stringify({case_id:basename(dir),input_shape,context_sha256:hex(H(readFileSync(ctxPath))),facts_taken_as_given:['Fixture-selected service, policy and issuer-auth authority public keys (not externally authenticated)','Synthetic registration epoch 50 and review epoch 150; expected historical policy p1, key k1 and issuer identity','Expected 3-leaf tree geometry, index 2; no independent log or consistency validation','Statement payload declares CA01 digest and LAB commitment; separate upstream reruns check their source bytes, not live claims'],inclusion:a,registration_replay:b,authenticated_time:'NOT_ASSESSED',actual_registration_event:'NOT_ASSESSED'},null,2));
