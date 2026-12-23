import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync,writeFileSync,mkdtempSync,rmSync,cpSync} from 'node:fs';
import {execFileSync,spawnSync} from 'node:child_process';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
import {evaluate} from './verify.mjs';
const root=new URL('.',import.meta.url);
const path=name=>new URL(name,root);
const read=name=>JSON.parse(readFileSync(path(name),'utf8'));
const vectors=read('fixtures/vectors.json'),ctx=read('fixtures/context.json'),expected=read('expected.json'),pending=read('pending.json');
for(const v of vectors)test(v.id+' full assertion match',()=>assert.deepEqual(evaluate(v,ctx),expected.cases[v.id]));
test('both have the same 12 stored and 13 recoverable keys; only certificate availability differs',()=>{
 const a=evaluate(vectors[0],ctx),b=evaluate(vectors[1],ctx);
 assert.equal(a.keysInStoredPack,b.keysInStoredPack);assert.equal(a.keysRecoverableFromPolicyAndHistory,b.keysRecoverableFromPolicyAndHistory);
 assert.equal(a.firstTimestampDeadline,null);assert.equal(b.firstTimestampDeadline,68000);assert.equal(b.keyOnlyDeadline,110000);
 assert.equal(a.storedBytesBinding,'VALID');assert.equal(b.storedBytesBinding,'VALID');
});
test('all common original envelopes are byte-identical',()=>{
 const index=v=>new Map(v.originals.map(e=>[JSON.parse(e.signedText).role,e]));
 const a=index(vectors[0]),b=index(vectors[1]); const common=[...a.keys()].filter(k=>b.has(k));
 assert.equal(common.length,12);for(const k of common)assert.deepEqual(a.get(k),b.get(k));
});
test('tampered exact signed bytes rejected, no evidence verdict fabricated',()=>{
 const v=structuredClone(vectors[1]);v.originals[0].signedText+=' ';
 assert.throws(()=>evaluate(v,ctx),/signature mismatch/);
});
test('validly signed proof from the other stored pack does not bind this pack',()=>{
 const v=structuredClone(vectors[1]);v.firstProof=vectors[0].firstProof;
 assert.equal(evaluate(v,ctx).preservation,'INVALID');
});
test('missing history key cannot masquerade as eligible context',()=>{
 const c=structuredClone(ctx); delete c.keys[c.originalKeys[0]];
 assert.throws(()=>evaluate(vectors[0],c),/history and policy mismatch/);
});
test('external-copy inputs are unsupported and the 4 HOLD rows are not scored',()=>{
 assert.equal(pending.cases.length,4);
 for(const p of pending.cases){assert.equal(p.preservation,null);assert.equal(p.scoring,'HOLD');assert.ok(!Object.hasOwn(expected.cases,p.id));assert.ok(!vectors.some(v=>v.id===p.id));}
 const v=structuredClone(vectors[0]);v.externalCopy={present:true};
 assert.throws(()=>evaluate(v,ctx),/external-copy branch not implemented/);
});
test('regenerated vector and caller context match exactly',()=>{
 const tmp=mkdtempSync(join(tmpdir(),'q-regen-'));
 try{execFileSync(process.execPath,[path('generate.mjs').pathname,join(tmp,'fixtures')]); for(const f of ['context.json','vectors.json'])assert.deepEqual(readFileSync(join(tmp,'fixtures',f)),readFileSync(path('fixtures/'+f)));}
 finally{rmSync(tmp,{recursive:true,force:true});}
});
const mutants=[
 ['KEY_ONLY_SUBSTITUTION','missingDeadlineItems.length?null:Math.min(...baseLimits,...certLimits)','Math.min(...baseLimits,...certLimits)','Q01-absent','preservation'],
 ['ALL_ORIGINALS_REQUIRED_FOR_S','missingDeadlineItems.length?null:Math.min(...baseLimits,...certLimits)','missingOriginals.length?null:Math.min(...baseLimits,...certLimits)','Q02-absent','preservation']
];
for(const [name,from,to,id,field] of mutants)test('mutation killed: '+name,()=>{
 const tmp=mkdtempSync(join(tmpdir(),'q-mut-'));
 try{
  for(const f of ['contract.mjs','verify.mjs','run.mjs','expected.json','pending.json','fixtures'])cpSync(path(f),join(tmp,f),{recursive:true});
  const script=join(tmp,'verify.mjs'),before=readFileSync(script,'utf8');assert.equal(before.split(from).length,2);writeFileSync(script,before.replace(from,to));
  const res=spawnSync(process.execPath,[join(tmp,'run.mjs')],{encoding:'utf8'});
  assert.equal(res.status,1,'mutant must execute and diverge, not crash');const report=JSON.parse(res.stdout);
  assert.equal(report.execution,'EXECUTED'); assert.ok(report.observations.find(r=>r.id===id).mismatches.includes(field));
 }finally{rmSync(tmp,{recursive:true,force:true});}
});
test('batch reports 6 claims, 30 assertions and four unexecuted holds',()=>{
 const result=JSON.parse(execFileSync(process.execPath,[path('run.mjs').pathname],{encoding:'utf8'}));
 assert.equal(result.claimMatches,6);assert.equal(result.claimTotal,6);assert.equal(result.assertionMatches,30);assert.equal(result.assertionTotal,30);assert.equal(result.pendingNotRun.length,4);
});
