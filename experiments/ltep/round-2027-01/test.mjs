import assert from 'node:assert/strict';
import {execFileSync,spawnSync} from 'node:child_process';
import {mkdtempSync,readFileSync,readdirSync,rmSync} from 'node:fs';
import {tmpdir} from 'node:os';
import {fileURLToPath} from 'node:url';
import {join} from 'node:path';
import {H,hex} from './codec.mjs';
const base=fileURLToPath(new URL('.',import.meta.url));
const node=(...args)=>execFileSync(process.execPath,args.map(x=>x),{cwd:base});
const read=p=>readFileSync(join(base,p));
const digest=p=>hex(H(read(p)));
const original='R01-complete';
for(const ln of read('SHA256SUMS').toString().trim().split('\n')){
 const [hash,path]=ln.split('  ');assert.equal(digest(path),hash,path);
}
const ca=node('upstream/experiments/ltep/ca01/verify.mjs');
assert.match(ca.toString(),/Verified 8 Ed25519 signatures and 9 SHA-256 fields/);
const lab=node('upstream/experiments/ltep/run.mjs');
assert.deepEqual(lab,read('upstream/experiments/ltep/lab-sample.json'));
assert.deepEqual(JSON.parse(lab).results,JSON.parse(read('upstream/experiments/ltep/expected.json')));
const cases=Object.keys(JSON.parse(read('expected.json')).cases);
for(const id of cases.filter(x=>!['R08-receipt-path-altered','R09-receipt-withheld','R10-statement-signature-altered'].includes(x))){
 for(const n of ['receipt.cbor','statement.cbor'])assert.deepEqual(read('fixtures/'+id+'/'+n),read('fixtures/'+original+'/'+n),id+' '+n);
}
for(const [id,missing] of [['R02-policy-withheld','historical-policy.cbor'],['R03-issuer-auth-withheld','issuer-auth.cbor']]){
 assert.deepEqual(readdirSync(join(base,'fixtures',id)),readdirSync(join(base,'fixtures',original)).filter(x=>x!==missing));
 for(const n of readdirSync(join(base,'fixtures',id)))assert.deepEqual(read('fixtures/'+id+'/'+n),read('fixtures/'+original+'/'+n));
}
const a=node('run.mjs'),b=node('run.mjs');assert.deepEqual(a,b);assert.deepEqual(JSON.parse(a).checks,{MATCH:26,DIVERGE:0,UNCONFIRMED:0});
assert.deepEqual(a,read('local-results/full.json'));
for(const mode of ['inclusion','registration']){
 const p=spawnSync(process.execPath,['run.mjs',mode],{cwd:base});assert.equal(p.status,2);
 const d=JSON.parse(p.stdout);assert.deepEqual(d.checks,{MATCH:13,DIVERGE:0,UNCONFIRMED:13});
 const axis=mode==='inclusion'?'registration_replay':'inclusion';assert(d.observations.every(o=>o[axis].execution==='NOT_RUN'&&o[axis].outcome===null&&o[axis].comparison==='UNCONFIRMED'));
}
const temp=mkdtempSync(join(tmpdir(),'ltep-round-'));
function inventory(dir){let out={};for(const e of readdirSync(dir,{withFileTypes:true})){const p=join(dir,e.name);if(e.isDirectory()){for(const [name,h] of Object.entries(inventory(p)))out[e.name+'/'+name]=h;}else out[e.name]=hex(H(readFileSync(p)));}return out;}
try{node('generate.mjs',join(temp,'fixtures'));assert.deepEqual(inventory(join(temp,'fixtures')),inventory(join(base,'fixtures')));}
finally{rmSync(temp,{recursive:true,force:true});}
console.log('PASS: frozen SHA-256 manifest; CA01 8 signatures / 9 digest fields; LAB-v0 22 outcomes; fixed principal inputs; 26/26 R-series outcomes and reason checks; 2 partial-run controls; repeatability; deterministic regeneration');
process.stdout.write(node('m-series/test.mjs'));
