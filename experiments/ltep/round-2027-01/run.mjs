// Round runner: compare observations only after the per-case checker has returned.
import {readFileSync,writeFileSync,readdirSync} from 'node:fs';
import {join} from 'node:path';
import {spawnSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
import {H,hex} from './codec.mjs';
const base=fileURLToPath(new URL('.',import.meta.url)), args=process.argv.slice(2);
const mode=args[0]??'all';if(!['all','inclusion','registration'].includes(mode)||args.length>1){console.error('Usage: node run.mjs [all|inclusion|registration]');process.exit(2);}
const expected=JSON.parse(readFileSync(join(base,'expected.json'))).cases;
const cases=readdirSync(join(base,'fixtures'),{withFileTypes:true}).filter(x=>x.isDirectory()).map(x=>x.name).sort();
if(JSON.stringify(cases)!==JSON.stringify(Object.keys(expected).sort()))throw new Error('case inventory mismatch');
const observations=[];const tally={MATCH:0,DIVERGE:0,UNCONFIRMED:0};
for(const id of cases){
 const p=spawnSync(process.execPath,[join(base,'verify.mjs'),join(base,'fixtures',id),join(base,'fixtures','context.json'),mode],{encoding:'utf8',timeout:30000});
 let o;
 try{if(p.status!==0||p.error)throw Error();o=JSON.parse(p.stdout);}
 catch{o={case_id:id,input_shape:null,inclusion:{execution:'ERROR',outcome:null,reason:'CHECKER_PROCESS_ERROR_NO_RECORDED_RESULT'},registration_replay:{execution:'ERROR',outcome:null,reason:'CHECKER_PROCESS_ERROR_NO_RECORDED_RESULT'},process_error:{status:p.status,stdout:p.stdout,stderr:p.stderr,error:p.error?.message??null}};}
 for(const axis of ['inclusion','registration_replay']){
  const v=o[axis];v.expected=expected[id][axis];const reasonMatch=axis==='inclusion'?v.reason===expected[id].inclusion_required_reason:Object.entries(expected[id].registration_required_reasons).every(([k,r])=>v.checks?.[k]?.reason===r);v.expected_reason_checks=axis==='inclusion'?expected[id].inclusion_required_reason:expected[id].registration_required_reasons;v.comparison=v.execution!=='EXECUTED'?'UNCONFIRMED':v.outcome===v.expected&&reasonMatch?'MATCH':'DIVERGE';tally[v.comparison]++;
 }
 observations.push(o);
}
console.log(JSON.stringify({contract:'LTEP-ROUND-2027-01-v0',mode_requested:mode,checks:tally,result:tally.DIVERGE?'DIVERGED':tally.UNCONFIRMED?'PARTIAL_UNCONFIRMED':'ALL_EXPECTATIONS_MATCH',observations},null,2));
process.exitCode=tally.DIVERGE?1:tally.UNCONFIRMED?2:0;
