import {readFileSync} from 'node:fs';
import {evaluate,MUTANTS} from './verify.mjs';
const read=p=>JSON.parse(readFileSync(new URL(p,import.meta.url),'utf8'));
const pack=read('./fixtures/vectors.json'),trust=read('./fixtures/context.json'),oracle=read('./expected.json');
const axes=oracle.axes;
const cases=[];
let matched=0,divergent=0,unconfirmed=0,reasonChecked=0,reasonMatched=0;
if(pack.contract!==oracle.contract || trust.contract!==oracle.contract) throw Error('contract mismatch');
for(const [id,expected] of Object.entries(oracle.cases)){
  let actual=null,error=null;
  try{if(!Object.hasOwn(pack.cases,id))throw Error('missing case');actual=evaluate(pack,pack.cases[id],trust);}
  catch(e){error=e.message;}
  const checks=axes.map((axis,i)=>{
    const a=actual?.[axis]??null,reason=oracle.requiredReasons[id]?.[axis]??null;
    if(reason!==null)reasonChecked++;
    if(reason!==null && a?.reason===reason)reasonMatched++;
    const status=!a?'UNCONFIRMED':a.outcome===expected[i] && (!reason||a.reason===reason)?'MATCH':'DIVERGE';
    if(status==='MATCH')matched++;else if(status==='DIVERGE')divergent++;else unconfirmed++;
    return {axis,expected:expected[i],requiredReason:reason,actual:a,status};
  });
  cases.push({id,checks,...(error?{error}:{})});
}
const unexpectedCases=Object.keys(pack.cases).filter(id=>!Object.hasOwn(oracle.cases,id));
if(unexpectedCases.length)unconfirmed+=unexpectedCases.length;
const targets={
  'M03-strict-revocation-boundary':['M03-variant','currentAdmissibility'],
  'M04-ignore-status-publication':['M04-variant','currentAdmissibility'],
  'M05-ignore-history-issue':['M05-variant','currentAdmissibility'],
  'M06-ignore-terminal-expiry':['M06-variant','preservation'],
  'M07-ignore-accuracy':['M07-variant','historicalAuthorization'],
  'M08-ignore-authority-expiry':['M08-variant','historicalAuthorization'],
  'F01-apply-future-adverse':['F01-control','currentAdmissibility'],
  'F02-apply-future-transfer':['F02-control','currentAdmissibility']
};
const mutations=MUTANTS.map(mutant=>{
  const [id,axis]=targets[mutant];
  let altered=null,error=null;
  try{altered=evaluate(pack,pack.cases[id],trust,{mutant})[axis];}catch(e){error=e.message;}
  const expected=oracle.cases[id][axes.indexOf(axis)];
  const killed=altered!==null&&altered.outcome!==expected;
  return {mutant,id,axis,expected,altered,killed,...(error?{error}:{})};
});
const killed=mutations.filter(m=>m.killed).length;
const report={contract:pack.contract,scope:'author-side synthetic laboratory; no external implementation, RFC3161/CMS/ERS or conformance claim',claims:{matched,divergent,unconfirmed,reasonChecked,reasonMatched},cases,mutations:{killed,total:mutations.length,details:mutations},unexpectedCases};
console.log(JSON.stringify(report,null,2));
process.exitCode=divergent||killed!==MUTANTS.length?1:unconfirmed?2:0;
