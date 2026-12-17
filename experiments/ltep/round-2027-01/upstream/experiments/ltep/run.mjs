// LTEP-LAB-v0: synthetic fixture model, not a general-purpose verifier.
import { createHash, createPrivateKey, createPublicKey, sign, verify } from 'node:crypto';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

const B = x => Buffer.from(x, 'utf8');
const hex = x => x.toString('hex');
const H = (alg, x) => createHash(alg).update(x).digest();
const U = n => { const b = Buffer.alloc(4); b.writeUInt32BE(n); return b; };
function frame(label, ...parts) {
  assert.match(label, /^[a-z-]+$/);
  return Buffer.concat([B('LTEP-LAB-v0\0' + label + '\0'), U(parts.length),
    ...parts.flatMap(p => [U(p.length), p])]);
}
// Constructed ASCII-only objects, strings, arrays, null; no general JSON parser.
function canon(x) {
  if (x === null) return 'null';
  if (typeof x === 'string') { assert.match(x, /^[\x20-\x7e]*$/); return JSON.stringify(x); }
  if (Array.isArray(x)) return '[' + x.map(canon).join(',') + ']';
  assert(x && Object.getPrototypeOf(x) === Object.prototype);
  return '{' + Object.keys(x).sort().map(k => canon(k) + ':' + canon(x[k])).join(',') + '}';
}
const J = x => B(canon(x));
const clone = x => JSON.parse(JSON.stringify(x));
const key = n => createPrivateKey({format:'der', type:'pkcs8',
  key:Buffer.concat([Buffer.from('302e020100300506032b657004220420','hex'), Buffer.alloc(32,n)])});
// Public deterministic TEST keys only; never use them for real evidence.
const keys = { producer:key(1), witness:key(2), holder:key(3), anchor:key(4) };
const pub = Object.fromEntries(Object.entries(keys).map(([r,k]) => [r,createPublicKey(k)]));
const raw = r => pub[r].export({format:'der',type:'spki'}).subarray(-32);
const slot = r => ({id:r,role:r,algorithm:'ed25519',construction:'lab-direct-v0',
  key_digest:hex(H('sha256',raw(r))),key_digest_rule:'sha256-raw-ed25519'});
const sigInput = (s,r) => frame('sign',J(s),J(slot(r)));
function envelope(s, roles) {
  s = {...s,slots:[...roles].sort().map(slot)};
  return {statement:s,signatures:s.slots.map(q=>({id:q.id,signature:hex(sign(null,sigInput(s,q.id),keys[q.id]))}))};
}
function combine(...x) { return x.includes('INVALID')?'INVALID':x.includes('INDETERMINATE')?'INDETERMINATE':'VALID'; }
// Caller-selected TEST role sets/keys only; never take trust from an envelope.
function signatures(e,required) {
  const ids=e.statement.slots.map(s=>s.id), supplied=e.signatures.map(s=>s.id);
  if (new Set(ids).size!==ids.length || new Set(supplied).size!==supplied.length ||
      canon(ids)!==canon([...ids].sort()) || supplied.some(r=>!ids.includes(r))) return 'INVALID';
  const checks=[];
  for(const r of required) if(!ids.includes(r)) checks.push('INVALID');
  for(const s of e.statement.slots) {
    const z=e.signatures.find(x=>x.id===s.id);
    if(!Object.hasOwn(pub,s.id)) { checks.push('INDETERMINATE'); continue; }
    if(canon(s)!==canon(slot(s.id))) { checks.push('INVALID'); continue; }
    if(!z) { checks.push('INDETERMINATE'); continue; }
    checks.push(/^[0-9a-f]{128}$/.test(z.signature) && verify(null,sigInput(e.statement,s.id),pub[s.id],Buffer.from(z.signature,'hex'))?'VALID':'INVALID');
  }
  return combine(...checks);
}
function commitment(e) {
  const s=e.statement, ids=s.slots.map(q=>q.id);
  assert.deepEqual(e.signatures.map(q=>q.id),ids);
  return H(s.commit_algo,frame('commit',J(s),...e.signatures.map(J)));
}
function receipt(e,time,target='lab-anchor') {
  return envelope({type:'mock-receipt',version:'0',commit_algo:'sha512',target,
    subject_algo:e.statement.commit_algo,subject:hex(commitment(e)),upper_bound:String(time)},['anchor']);
}
function receiptCheck(e,r) {
  if(!r) return 'INDETERMINATE';
  const a=signatures(r,['anchor']);
  if(a!=='VALID') return a;
  const s=r.statement;
  if(s.type!=='mock-receipt'||s.subject_algo!==e.statement.commit_algo||s.subject!==hex(commitment(e))||s.target!=='lab-anchor')return 'INVALID';
  return 'VALID';
}
// RFC 9162-style largest power-of-two split, with selectable experimental hash.
function root(alg, leaves) {
  if(!leaves.length)return H(alg,Buffer.alloc(0));
  if(leaves.length===1)return H(alg,Buffer.concat([Buffer.from([0]),leaves[0]]));
  let k=1;while(k*2<leaves.length)k*=2;
  return H(alg,Buffer.concat([Buffer.from([1]),root(alg,leaves.slice(0,k)),root(alg,leaves.slice(k))]));
}
const policy=J({id:'lab-policy',version:'1',required:['producer','witness'],target:'lab-anchor'});
const policyDigest=hex(H('sha512',policy));
const originals=[B('event-1 original bytes'),Buffer.from('00112233445566778899aabbccddeeff','hex'),B('event-3 original bytes')];
const events=originals.map((bytes,i)=>envelope({type:'event',version:'0',id:String(i+1),
  event_hash:hex(H('sha256',bytes)),event_hash_algo:'sha256',commit_algo:'sha256',policy_digest:policyDigest},['producer']));
const leaves=events.map(e=>frame('event-leaf',J(e.statement),...e.signatures.map(J)));
const batch=envelope({type:'batch',version:'0',commit_algo:'sha256',merkle_algo:'sha256',leaf_rule:'lab-direct-v0',
  root:hex(root('sha256',leaves)),count:'3',first:'1',last:'3',stream:'lab-stream',position:'0',previous:null,
  policy_digest:policyDigest,targets:['lab-anchor'],claimed_time:'10'},['producer','witness']);
const oldProof=receipt(batch,20);
// A separately fixed fixture inventory, not inferred from the received manifest.
const expectedObjects=new Map([
  ...originals.map((x,i)=>['original/'+(i+1),x]),
  ...events.map((x,i)=>['event/'+(i+1),J(x)]),
  ['batch',J(batch)],['prior-proof',J(oldProof)],['policy',policy],
]);
const all=[...expectedObjects.keys()].sort();
const partial=all.filter(x=>x!=='original/2');
function manifest(objects) {
  return [...objects].sort(([a],[b])=>a<b?-1:a>b?1:0).map(([id,bytes])=>({id,
    digest:hex(H('sha512',frame('object',B(id),bytes))),algorithm:'sha512'}));
}
function renew(objects,time=30,roles=['holder']) {
  const m=manifest(objects), s=envelope({type:'renewal',version:'0',kind:'hash-tree',commit_algo:'sha512',
    tree_algo:'sha512',scope:m.map(x=>x.id),root:hex(root('sha512',m.map(J))),
    manifest:m,renews_algo:'sha256',renews:hex(commitment(batch)),policy_digest:policyDigest,
    targets:['lab-anchor'],claimed_time:String(time)},roles);
  return {env:s,proof:receipt(s,time)};
}
const full=renew(expectedObjects);
const subset=renew(new Map(partial.map(id=>[id,expectedObjects.get(id)])));
// Fixture cutoff 50: a simulated policy retirement, NOT a SHA-256 break or real timestamp.
function assess(pack, objects, expectedScope=all) {
  if(!pack) return 'INDETERMINATE';
  const e=pack.env,s=e.statement, checks=[signatures(e,['holder']),receiptCheck(e,pack.proof)];
  if(s.renews!==hex(commitment(batch))||s.renews_algo!=='sha256'||s.policy_digest!==policyDigest)checks.push('INVALID');
  const ids=s.manifest.map(x=>x.id);
  if(new Set(ids).size!==ids.length||canon(ids)!==canon(s.scope)||canon(ids)!==canon([...ids].sort())||ids.some(id=>!expectedObjects.has(id)))checks.push('INVALID');
  if(s.root!==hex(root('sha512',s.manifest.map(J))))checks.push('INVALID');
  if(canon(ids)!==canon(expectedScope))checks.push('INDETERMINATE');
  for(const row of s.manifest) {
    if(!objects.has(row.id)) {checks.push('INDETERMINATE');continue;}
    // Independent fixture baseline, not a general claim of historical trust.
    if(!expectedObjects.has(row.id)||!objects.get(row.id).equals(expectedObjects.get(row.id))||
      canon(manifest(new Map([[row.id,objects.get(row.id)]]))[0])!==canon(row))checks.push('INVALID');
  }
  if(!pack.proof||receiptCheck(e,pack.proof)!=='VALID'||Number(pack.proof.statement.upper_bound)>=50)checks.push('INDETERMINATE');
  return combine(...checks);
}
const results={}; const check=(id,actual)=>{results[id]=actual;};
check('E01-original-signature-set',signatures(batch,['producer','witness']));
check('E02-original-anchor-binding',receiptCheck(batch,oldProof));
const stripped=clone(batch);stripped.signatures.pop();check('E03-missing-slot',signatures(stripped,['producer','witness']));
const single=envelope({...batch.statement},['producer']);check('E04-policy-required-slot',signatures(single,['producer','witness']));
const changed=clone(batch);changed.statement.count='4';check('E05-altered-count',signatures(changed,['producer','witness']));
const swapped=clone(batch);swapped.signatures[0].signature=swapped.signatures[1].signature;check('E06-swapped-signature',signatures(swapped,['producer','witness']));
check('E07-old-anchor-new-statement',receiptCheck(single,oldProof));
check('E08-timely-full-renewal',assess(full,expectedObjects));
check('E09-missing-original',assess(full,new Map(partial.map(id=>[id,expectedObjects.get(id)]))));
check('E10-partial-as-full',assess(subset,expectedObjects));
check('E11-explicit-subset',assess(subset,expectedObjects,partial));
check('E12-late-renewal',assess(renew(expectedObjects,60),expectedObjects));
const altered=new Map(expectedObjects);altered.set('original/2',B('different opaque bytes'));check('E13-altered-ciphertext',assess(full,altered));
check('E14-retained-ciphertext',assess(full,expectedObjects));
check('E15-missing-proof',assess({...full,proof:null},expectedObjects));
check('E16-missing-proof-and-mismatch',assess({...full,proof:null},altered));
// Digest-only candidate: the manifest can cover event envelopes but not original bytes.
const digestsOnly=new Map([...expectedObjects].filter(([id])=>!id.startsWith('original/')));
check('E17-digest-only-renewal',assess(renew(digestsOnly),digestsOnly));
const duplicated=clone(batch);duplicated.signatures.push(duplicated.signatures[0]);
check('E18-duplicate-slot',signatures(duplicated,['producer','witness']));
const wrongRef=envelope({...full.env.statement,renews:'00'.repeat(32)},['holder']);
check('E19-wrong-renewal-reference',assess({env:wrongRef,proof:receipt(wrongRef,30)},expectedObjects));
check('E20-substituted-renewal-proof',assess({...full,proof:subset.proof},expectedObjects));
const wrongRoot=envelope({...full.env.statement,root:'00'.repeat(64)},['holder']);
check('E21-signed-wrong-root',assess({env:wrongRoot,proof:receipt(wrongRoot,30)},expectedObjects));
const changedProof=new Map(expectedObjects);changedProof.set('prior-proof',B('different proof bytes'));
check('E22-altered-prior-proof',assess(full,changedProof));
const expected=JSON.parse(readFileSync(new URL('expected.json',import.meta.url),'utf8'));
assert.deepEqual(results,expected);
const sample={policy_hex:hex(policy),batch_statement_hex:hex(J(batch.statement)),
  batch_signature_entries_hex:batch.signatures.map(x=>hex(J(x))),batch_commitment:hex(commitment(batch)),
  leaf_inputs_hex:leaves.map(hex),original_root:batch.statement.root,
  manifest_entries_hex:full.env.statement.manifest.map(x=>hex(J(x))),renewal_root:full.env.statement.root,
  renewal_statement_hex:hex(J(full.env.statement)),renewal_signature_entries_hex:full.env.signatures.map(x=>hex(J(x))),
  renewal_commitment:hex(commitment(full.env)),results};
console.log(JSON.stringify(sample,null,2));
