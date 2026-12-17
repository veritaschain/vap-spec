// Narrow deterministic CBOR subset, derived from the byte rules of
// LTEP-PQ-SCITT-LAB-v0 (veritaschain/vap-spec @ 865b360ec0f3363325b571f2ec46c487d8dc3bb1).
// No general CBOR/COSE parser or production verifier.
import {createHash,createPublicKey,verify} from 'node:crypto';
export const H=b=>createHash('sha256').update(b).digest();
export const hex=b=>b.toString('hex');
export const B=s=>Buffer.from(s,'utf8');
export function need(ok,msg='fixture structure mismatch'){if(!ok) throw new RangeError(msg);}
export const eq=(a,b)=>Buffer.isBuffer(a)&&Buffer.isBuffer(b)&&a.equals(b);
export const M=(...entries)=>new Map(entries);
function head(m,n){need(Number.isInteger(n)&&n>=0&&n<2**32); if(n<24)return Buffer.from([m*32+n]);if(n<256)return Buffer.from([m*32+24,n]);if(n<65536){const a=Buffer.alloc(3);a[0]=m*32+25;a.writeUInt16BE(n,1);return a;}const a=Buffer.alloc(5);a[0]=m*32+26;a.writeUInt32BE(n,1);return a;}
export function enc(x){
 if(x===null)return Buffer.from([246]);
 if(Number.isInteger(x))return x>=0?head(0,x):head(1,-1-x);
 if(Buffer.isBuffer(x))return Buffer.concat([head(2,x.length),x]);
 if(typeof x==='string'){need(/^[\x20-\x7e]*$/.test(x));const b=B(x);return Buffer.concat([head(3,b.length),b]);}
 if(Array.isArray(x))return Buffer.concat([head(4,x.length),...x.map(enc)]);
 if(x instanceof Map){const rows=[...x].map(([k,v])=>[enc(k),enc(v)]).sort((a,b)=>Buffer.compare(a[0],b[0]));return Buffer.concat([head(5,rows.length),...rows.flat()]);}
 throw new RangeError('unsupported CBOR type');
}
export function dec(data){
 need(Buffer.isBuffer(data)&&data.length<=131072);let i=0;
 function take(n){need(i+n<=data.length);const b=data.subarray(i,i+n);i+=n;return b;}
 function read(d=0){need(d<=8);const first=take(1)[0];if(first===246)return null;const m=first>>5,a=first&31;need(a<=26);let n=a<24?a:take(1<<(a-24)).readUIntBE(0,1<<(a-24));
 if(m===0)return n;if(m===1)return -1-n;if(m===2)return take(n);if(m===3){const b=take(n);need(b.every(x=>x>=32&&x<=126));return b.toString('ascii');}
 need((m===4||m===5)&&n<=64);if(m===4)return Array.from({length:n},()=>read(d+1));
 const out=new Map();for(let j=0;j<n;j++){const k=read(d+1);need((typeof k==='string'||Number.isInteger(k))&&!out.has(k));out.set(k,read(d+1));}return out;
 }
 const x=read();need(i===data.length&&eq(enc(x),data),'noncanonical CBOR');return x;
}
export const tagged=a=>Buffer.concat([Buffer.from([0xd2]),enc(a)]);
export function untag(b){need(Buffer.isBuffer(b)&&b[0]===0xd2);const a=dec(b.subarray(1));need(Array.isArray(a)&&a.length===4);return a;}
export const sigInput=(h,p)=>enc(['Signature1',h,Buffer.alloc(0),p]);
export function header(role,key,service=false){const h=M([1,-8],[3,service?'application/octet-stream':'application/cbor'],[4,H(key)],[15,M([1,'urn:ltep:round:'+role],[2,'urn:ltep:round:evidence'])]);if(service)h.set(395,1);return h;}
export function checkSig(role,key,blob,detachedPayload){
 const [h,u,p,s]=untag(blob),detached=detachedPayload!==undefined;
 need(eq(h,enc(header(role,key,detached))),'protected-header mismatch');need(u instanceof Map);need(detached?p===null:(Buffer.isBuffer(p)&&u.size===0));need(Buffer.isBuffer(s)&&s.length===64);
 // Treat malformed pinned key as an execution/input error, not false evidence.
 return verify(null,sigInput(h,detached?detachedPayload:p),createPublicKey({key,format:'der',type:'spki'}),s);
}
export function flip(b){const out=Buffer.from(b);out[out.length-1]^=1;return out;}
