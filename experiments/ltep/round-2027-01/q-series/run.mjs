import {readFileSync} from 'node:fs';
import {isDeepStrictEqual} from 'node:util';
import {evaluate} from './verify.mjs';
import {CONTRACT} from './contract.mjs';
const read=name=>JSON.parse(readFileSync(new URL(name,import.meta.url),'utf8'));
const claims=['historicalAuthorization','currentAdmissibility','preservation'];
try{
 const input=read('fixtures/vectors.json'),ctx=read('fixtures/context.json'),oracle=read('expected.json'),pending=read('pending.json');
 if(oracle.contract!==CONTRACT||input.length!==2||Object.keys(oracle.cases).length!==2||new Set(input.map(x=>x.id)).size!==2||pending.cases.length!==4||pending.cases.some(p=>p.scoring!=='HOLD'||p.preservation!==null||input.some(v=>v.id===p.id)||Object.hasOwn(oracle.cases,p.id))) throw Error('scope mismatch');
 const observations=input.map(v=>{
   const actual=evaluate(v,ctx); const expected=oracle.cases[v.id];
   if(!expected)throw Error('missing expected row');
   const mismatches=Object.keys(expected).filter(k=>!isDeepStrictEqual(actual[k],expected[k]));
   if(Object.keys(actual).length!==Object.keys(expected).length)throw Error('unexpected output shape');
   return {id:v.id,actual,mismatches,claimMatches:claims.filter(k=>!mismatches.includes(k)).length,assertionMatches:Object.keys(expected).length-mismatches.length,assertionTotal:Object.keys(expected).length};
 });
 const report={contract:CONTRACT,execution:'EXECUTED',cases:observations.length,claimMatches:observations.reduce((n,x)=>n+x.claimMatches,0),claimTotal:observations.length*3,assertionMatches:observations.reduce((n,x)=>n+x.assertionMatches,0),assertionTotal:observations.reduce((n,x)=>n+x.assertionTotal,0),pendingNotRun:pending.cases.map(p=>p.id),observations};
 console.log(JSON.stringify(report,null,2)); if(observations.some(x=>x.mismatches.length))process.exitCode=1;
}catch(error){console.log(JSON.stringify({contract:CONTRACT,execution:'ERROR',verdicts:null,error:error.message}));process.exitCode=2;}
