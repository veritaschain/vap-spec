// Deterministic PUBLIC TEST keys only. Never use for real evidence.
import {mkdirSync,readFileSync,writeFileSync,rmSync} from 'node:fs';
import {join} from 'node:path';
import {execFileSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
import {createPrivateKey,createPublicKey,sign} from 'node:crypto';
import {B,H,hex,enc,dec,M,eq,need,header,sigInput,untag,tagged,flip} from './codec.mjs';
const testPrivate=n=>createPrivateKey({format:'der',type:'pkcs8',key:Buffer.concat([Buffer.from('302e020100300506032b657004220420','hex'),Buffer.alloc(32,n)])});
const pub=k=>createPublicKey(k).export({format:'der',type:'spki'});
function cose(role,k,payload,u=M(),detached=false){const h=enc(header(role,pub(k),detached));return tagged([h,u,detached?null:payload,sign(null,sigInput(h,payload),k)]);}
const root=fileURLToPath(new URL('.',import.meta.url)), output=process.argv[2]??join(root,'fixtures');
const read=p=>readFileSync(join(root,p));
const ca=read('upstream/experiments/ltep/ca01/LTEP-CA01-inputs.txt');
need(hex(H(ca))==='e5bf5018d58be8800b1564e7c509ff5e79598ef9c4b42e0ca6e85c7d9d12de5d');
const sample=execFileSync(process.execPath,[join(root,'upstream/experiments/ltep/run.mjs')]);
need(eq(sample,read('upstream/experiments/ltep/lab-sample.json')));
const lab=JSON.parse(sample);
const issuerOld=testPrivate(11),issuerNew=testPrivate(12),service=testPrivate(13),policyAuthority=testPrivate(14),authAuthority=testPrivate(15);
const statementPayload=enc(M(['type','synthetic-change-approval'],['subject','urn:ltep:round:issuer'],['ca01_sha256',H(ca)],['lab_batch_commitment',Buffer.from(lab.batch_commitment,'hex')]));
const oldStatement=cose('issuer',issuerOld,statementPayload);
const policy=(id,from,to,allow)=>cose('policy',policyAuthority,enc(M(['id',id],['from',from],['to',to],['allowed_type',allow],['issuer','urn:ltep:round:issuer'])));
const oldPolicy=policy('p1',0,100,'synthetic-change-approval');
const newPolicy=policy('p2',100,200,'other-type');
const deniedPolicy=policy('p1',0,100,'other-type');
const keyAuth=(key,id,from,to)=>cose('issuer-auth',authAuthority,enc(M(['issuer','urn:ltep:round:issuer'],['key_id',id],['from',from],['to',to],['spki',pub(key)])));
const oldAuth=keyAuth(issuerOld,'k1',0,100),newAuth=keyAuth(issuerNew,'k2',100,200);
const wrongAuth=keyAuth(issuerNew,'k1',0,100);
const sibling=H(Buffer.concat([Buffer.from([1]),H(Buffer.concat([Buffer.from([0]),B('lab-left-0')])),H(Buffer.concat([Buffer.from([0]),B('lab-left-1')]))]));
const leaf=H(Buffer.concat([Buffer.from([0]),oldStatement]));
const treeRoot=H(Buffer.concat([Buffer.from([1]),sibling,leaf]));
const receipt=cose('service',service,treeRoot,M([396,M([-1,[enc([3,2,[sibling]])]])]),true);
const [rh,ru,rp,rs]=untag(receipt);
const badPath=tagged([rh,M([396,M([-1,[enc([3,2,[flip(sibling)]])]])]),rp,rs]);
const [sh,su,sp,ss]=untag(oldStatement);
const badStatement=tagged([sh,su,sp,flip(ss)]);
const context={contract:'LTEP-ROUND-2027-01-v0',registration_epoch:50,review_epoch:150,tree_size:3,leaf_index:2,expected_policy_id:'p1',issuer:'urn:ltep:round:issuer',expected_key_id:'k1',service_spki:hex(pub(service)),policy_authority_spki:hex(pub(policyAuthority)),issuer_auth_authority_spki:hex(pub(authAuthority))};
mkdirSync(output,{recursive:false});
writeFileSync(join(output,'context.json'),JSON.stringify(context,null,2)+'\n');
const baseline={'statement.cbor':oldStatement,'receipt.cbor':receipt,'historical-policy.cbor':oldPolicy,'issuer-auth.cbor':oldAuth};
const cases=[
 ['R01-complete',{}],
 ['R02-policy-withheld',{'historical-policy.cbor':null}],
 ['R03-issuer-auth-withheld',{'issuer-auth.cbor':null}],
 ['R04-both-withheld',{'historical-policy.cbor':null,'issuer-auth.cbor':null}],
 ['R05-current-policy-substituted',{'historical-policy.cbor':newPolicy}],
 ['R06-current-key-substituted',{'issuer-auth.cbor':newAuth}],
 ['R07-wrong-historical-key',{'issuer-auth.cbor':wrongAuth}],
 ['R08-receipt-path-altered',{'receipt.cbor':badPath}],
 ['R09-receipt-withheld',{'receipt.cbor':null}],
 ['R10-statement-signature-altered',{'statement.cbor':badStatement}],
 ['R11-policy-signature-altered',{'historical-policy.cbor':flip(oldPolicy)}],
 ['R12-policy-missing-auth-invalid',{'historical-policy.cbor':null,'issuer-auth.cbor':flip(oldAuth)}],
 ['R13-policy-rule-denies',{'historical-policy.cbor':deniedPolicy}],
];
for(const [id,changes] of cases){const dir=join(output,id);mkdirSync(dir);for(const [n,b] of Object.entries({...baseline,...changes})){if(b!==null)writeFileSync(join(dir,n),b);}}
console.log('generated '+cases.length+' deterministic cases');
