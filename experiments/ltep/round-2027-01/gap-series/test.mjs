import assert from 'node:assert/strict';
import {test} from 'node:test';
import {execFileSync} from 'node:child_process';
import {readFileSync,mkdtempSync,rmSync} from 'node:fs';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
import {fileURLToPath} from 'node:url';
import {evaluate,MUTANTS} from './verify.mjs';
import {decodeRecord,checkSignature,recordId} from './wire.mjs';
const path=p=>fileURLToPath(new URL(p,import.meta.url));
const read=p=>JSON.parse(readFileSync(path(p),'utf8'));
const pack=read('./fixtures/vectors.json'),trust=read('./fixtures/context.json'),oracle=read('./expected.json');
const axes=oracle.axes;
const outcome=r=>axes.map(a=>r[a].outcome);
const fields=(a,b)=>Object.keys(a).filter(k=>JSON.stringify(a[k])!==JSON.stringify(b[k])).sort();
const payload=id=>JSON.parse(pack.records[id].signedText);
const changes={
 M03:[['statuses'], 'statuses','effectiveTime'],
 M04:[['statuses'], 'statuses','publishedAt'],
 M05:[['histories'], 'histories','issuedAt'],
 M06:[['renewal'], 'renewal','terminalProtectionUntil'],
 M07:[['firstProof','renewal'], 'firstProof','accuracy'],
 M08:[['authority'], 'authority','validUntil'],
 F01:[['K'], null,null],
 F02:[['K'], null,null]
};
for(const [id,[changed,key,leaf]] of Object.entries(changes)){
  test(id+' single semantic change and correct derived bindings',()=>{
    const a=pack.cases[id+'-control'],b=pack.cases[id+'-variant'];
    assert.deepEqual(fields(a,b),changed);
    if(key){
      const unpack=c=>payload(Array.isArray(c[key])?c[key][0]:c[key]);
      assert.deepEqual(fields(unpack(a),unpack(b)),[leaf]);
    }
    if(id==='M07'){
      assert.deepEqual(fields(payload(a.renewal),payload(b.renewal)),['firstProof']);
      assert.equal(payload(b.renewal).firstProof,b.firstProof);
    }
  });
}
test('frozen vector regeneration is byte-identical',()=>{
  const temp=mkdtempSync(join(tmpdir(),'ltep-gap-'));
  try{
    const generated=join(temp,'generated');
    execFileSync(process.execPath,[path('./generate.mjs'),generated]);
    for(const f of ['context.json','vectors.json']) assert.deepEqual(readFileSync(join(generated,f)),readFileSync(path('./fixtures/'+f)));
  }finally{rmSync(temp,{recursive:true,force:true});}
});
test('all exact signed bytes verify with pinned Ed25519 keys',()=>{
  let count=0;
  for(const [id,e] of Object.entries(pack.records)){
    const kind=JSON.parse(e.signedText).kind;
    const decoded=decodeRecord(pack.records,id,kind);
    assert.equal(decoded.outcome,'VALID');
    for(const [keyId] of e.signatures){
      assert.equal(checkSignature(decoded,keyId,trust),'VALID');
      count++;
    }
  }
  assert.equal(count,27);
});
test('every frozen outcome and required reason matches',()=>{
  for(const [id,expected] of Object.entries(oracle.cases)){
    const actual=evaluate(pack,pack.cases[id],trust);
    assert.deepEqual(outcome(actual),expected);
    for(const [axis,reason] of Object.entries(oracle.requiredReasons[id]??{})) assert.equal(actual[axis].reason,reason);
  }
});
test('all eight targeted mutants killed; no exception counted as a kill',()=>{
  const report=JSON.parse(execFileSync(process.execPath,[path('./run.mjs')],{encoding:'utf8'}));
  assert.equal(report.mutations.total,MUTANTS.length);
  assert.equal(report.mutations.killed,MUTANTS.length);
  assert(report.mutations.details.every(m=>m.killed && m.altered && !m.error));
});
test('changing authenticated grant bytes without re-signing fails H and C; S stays valid',()=>{
  const x=structuredClone(pack),c=x.cases['M03-control'];
  const e=structuredClone(x.records[c.grant]),p=JSON.parse(e.signedText);
  p.expiresAt+=1;e.signedText=JSON.stringify(p);const id=recordId(e);
  x.records[id]=e;c.grant=id;
  const r=evaluate(x,c,trust);
  assert.deepEqual(outcome(r),['INVALID','INVALID','VALID']);
  assert.equal(r.historicalAuthorization.reason,'SIGNATURE_INVALID');
});
test('corrupting first proof signature and recomputing its envelope ID fails every dependent claim',()=>{
  const x=structuredClone(pack),c=x.cases['M03-control'];
  const e=structuredClone(x.records[c.firstProof]);
  const sig=Buffer.from(e.signatures[0][1],'base64');sig[0]^=1;e.signatures[0][1]=sig.toString('base64');
  c.firstProof=recordId(e);x.records[c.firstProof]=e;
  const r=evaluate(x,c,trust);
  assert.deepEqual(outcome(r),['INVALID','INVALID','INVALID']);
  assert.equal(r.historicalAuthorization.reason,'SIGNATURE_INVALID');
});
test('missing first proof means unresolved evidence across dependent axes',()=>{
  const x=structuredClone(pack),c=x.cases['M03-control'];delete x.records[c.firstProof];
  assert.deepEqual(outcome(evaluate(x,c,trust)),['INDETERMINATE','INDETERMINATE','INDETERMINATE']);
});
test('changed raw action with unchanged receipt is rejected on all axes',()=>{
  const c=structuredClone(pack.cases['M03-control']);c.actionText+=' ';
  assert.deepEqual(outcome(evaluate(pack,c,trust)),['INVALID','INVALID','INVALID']);
});
test('incomplete signer inventory must not equate missing old approval with proven rejection',()=>{
  const t={...trust,completeTransferSignerInventory:false};
  assert.deepEqual(outcome(evaluate(pack,pack.cases['F02-variant'],t)),['VALID','INDETERMINATE','INDETERMINATE']);
});
test('missing current history is unresolved, not false valid',()=>{
  const c=structuredClone(pack.cases['M05-control']);c.histories=[];
  assert.deepEqual(outcome(evaluate(pack,c,trust)),['VALID','INDETERMINATE','INDETERMINATE']);
});
