#!/usr/bin/env python3
"""LTEP-PQ-SCITT-LAB-v0: fixed synthetic experiment, not a production verifier."""
import argparse
import hashlib
import json
import pathlib
import subprocess
import tempfile

V, I, U = 'VALID', 'INVALID', 'INDETERMINATE'
SUITE = [('ed', 'ED25519', 64), ('ml', 'ML-DSA-65', 3309), ('slh', 'SLH-DSA-SHA2-192s', 16224)]
ALGS = {r: (a, n) for r, a, n in SUITE + [('issuer', 'ML-DSA-65', 3309), ('service', 'ML-DSA-65', 3309)]}
H = lambda b: hashlib.sha256(b).digest()
H512 = lambda b: hashlib.sha512(b).digest()

def need(ok):
    if not ok:
        raise ValueError('fixture contract mismatch')

def head(m, n):
    need(type(n) is int and 0 <= n < 2**32)
    if n < 24: return bytes([m * 32 + n])
    for a, k in [(24, 1), (25, 2), (26, 4)]:
        if n < 256**k: return bytes([m * 32 + a]) + n.to_bytes(k, 'big')
    raise ValueError('integer bound')

def enc(x):
    if x is None: return b'\xf6'
    if type(x) is int: return head(0, x) if x >= 0 else head(1, -1-x)
    if type(x) is bytes: return head(2, len(x)) + x
    if type(x) is str:
        b = x.encode('ascii'); return head(3, len(b)) + b
    if type(x) is list: return head(4, len(x)) + b''.join(map(enc, x))
    if type(x) is dict:
        rows = sorted((enc(k), enc(v)) for k, v in x.items())
        return head(5, len(rows)) + b''.join(k+v for k,v in rows)
    raise ValueError('unsupported CBOR type')

def dec(data):
    # Narrow definite-length CBOR subset; deterministic bytes only; not general COSE parser.
    need(type(data) is bytes and len(data) <= 131072)
    i = 0
    def take(n):
        nonlocal i
        need(i+n <= len(data)); b=data[i:i+n]; i+=n; return b
    def one(d=0):
        need(d <= 8); b=take(1)[0]; m,a=b>>5,b&31
        if b==246: return None
        need(a <= 26)
        n=a if a<24 else int.from_bytes(take(1 << (a-24)),'big')
        if m==0: return n
        if m==1: return -1-n
        if m==2: return take(n)
        if m==3: return take(n).decode('ascii')
        need(m in (4,5) and n<=64)
        if m==4: return [one(d+1) for _ in range(n)]
        out={}
        for _ in range(n):
            k=one(d+1); need(type(k) in (int,str) and k not in out); out[k]=one(d+1)
        return out
    obj=one(); need(i==len(data) and enc(obj)==data); return obj

def tagged(a): return b'\xd2'+enc(a)
def untag(b):
    need(b[:1]==b'\xd2'); a=dec(b[1:]); need(type(a) is list and len(a)==4); return a

def run(*args, check=True):
    p=subprocess.run(['openssl',*map(str,args)],capture_output=True,timeout=45)
    if check: p.check_returncode()
    return p

class Lab:
    def __init__(self, root, prior):
        self.prior=prior; self.root=root; self.trust={}; self.priv={}
        for role,(alg,_) in ALGS.items():
            p=root/(role+'.pem'); self.priv[role]=p
            run('genpkey','-algorithm',alg,'-out',p)
            self.trust[role]=run('pkey','-in',p,'-pubout','-outform','DER').stdout
    def sign(self, r, msg):
        p=self.root/'msg'; p.write_bytes(msg)
        b=run('pkeyutl','-sign','-rawin','-inkey',self.priv[r],'-in',p).stdout
        need(len(b)==ALGS[r][1]); return b
    def verify(self,r,msg,sig,trust):
        if r not in trust: return U
        if type(sig) is not bytes or len(sig)!=ALGS[r][1]: return I
        p=self.root/'msg'; q=self.root/'sig'; k=self.root/'pub.der'
        p.write_bytes(msg); q.write_bytes(sig); k.write_bytes(trust[r])
        # For these generated well-formed public keys, backend rejection is a lab mismatch.
        return V if run('pkeyutl','-verify','-rawin','-pubin','-keyform','DER','-inkey',k,'-in',p,'-sigfile',q,check=False).returncode==0 else I
    def slot(self,r): return [r,ALGS[r][0],H512(self.trust[r])]
    def message(self,s,slot): return enc(['LTEP-PQ-LAB-v0',s,slot])
    def inner(self,prior,roles=('ed','ml','slh')):
        slots=[self.slot(r) for r in roles]
        s=enc({'version':'0','purpose':'lab-renewal-binding','prior':prior,'slots':slots})
        return enc([s,[[q[0],self.sign(q[0],self.message(s,q))] for q in slots]])
    def inner_checks(self,b,trust):
        try:
            s,entries=dec(b); st=dec(s)
            need(set(st)=={'version','purpose','prior','slots'} and st['version']=='0' and st['purpose']=='lab-renewal-binding')
            need(type(st['prior']) is bytes and st['prior']==self.prior)
            slots=st['slots']; ids=[q[0] for q in slots]; eids=[q[0] for q in entries]
            need(ids==['ed','ml','slh'] and eids==[r for r in ids if r in eids] and len(eids)==len(set(eids)))
            out={}; by=dict(entries)
            for q in slots:
                r=q[0]; need(len(q)==3 and q[1]==ALGS[r][0])
                if r not in trust: out[r]=U
                elif q[2]!=H512(trust[r]): out[r]=I
                elif r not in by: out[r]=U
                else: out[r]=self.verify(r,self.message(s,q),by[r],trust)
            return out
        except (ValueError,TypeError,KeyError,IndexError): return {'structure':I}
    def hdr(self,r):
        h={1:-49,3:'application/cbor',4:H512(self.trust[r]),15:{1:'urn:ltep:lab:'+r,2:'urn:ltep:lab:evidence'}}
        if r=='service': h[395]=1; h[3]='application/octet-stream'
        return h
    def cose(self,r,payload,unprotected=None,detached=False,header=None):
        h=enc(self.hdr(r) if header is None else header)
        sig=self.sign(r,enc(['Signature1',h,b'',payload]))
        return tagged([h,unprotected or {},None if detached else payload,sig])
    def cose_check(self,r,b,trust,payload=None):
        if r not in trust: return U
        try:
            h,u,p,sig=untag(b); expected=self.hdr(r).copy(); expected[4]=H512(trust[r]); need(dec(h)==expected)
            if r=='issuer': need(u=={} and type(p) is bytes and payload is None); payload=p
            else: need(p is None and type(payload) is bytes)
            return self.verify(r,enc(['Signature1',h,b'',payload]),sig,trust)
        except (ValueError,TypeError,KeyError,IndexError): return I
    def outer(self,inner): return self.cose('issuer',enc(['LTEP-PQ-inner-v0','sha512',H512(inner)]))
    def binding(self,outer,inner):
        if inner is None: return U
        try: return V if dec(untag(outer)[2])==['LTEP-PQ-inner-v0','sha512',H512(inner)] else I
        except (ValueError,TypeError,KeyError,IndexError): return I
    def receipt(self,outer):
        sibling=H(b'\x01'+H(b'\x00lab-left-0')+H(b'\x00lab-left-1'))
        root=H(b'\x01'+sibling+H(b'\x00'+outer))
        return self.cose('service',root,{396:{-1:[enc([3,2,[sibling]])]}},detached=True)
    def inclusion(self,outer,receipt,trust):
        if receipt is None or 'service' not in trust: return U
        try:
            h,u,p,sig=untag(receipt); need(set(u)=={396} and set(u[396])=={-1} and len(u[396][-1])==1)
            n,j,path=dec(u[396][-1][0]); need(n==3 and j==2 and len(path)==1 and type(path[0]) is bytes and len(path[0])==32)
            # Size/index 3/2 are independent fixture context, not authenticated by the receipt.
            root=H(b'\x01'+path[0]+H(b'\x00'+outer))
            return self.cose_check('service',receipt,trust,root)
        except (ValueError,TypeError,KeyError,IndexError): return I

def combine(x): return I if I in x.values() else U if U in x.values() else V

def flip(b): return b[:-1]+bytes([b[-1]^1])

def main():
    p=argparse.ArgumentParser(); p.add_argument('--sample',type=pathlib.Path,required=True); p.add_argument('--out',type=pathlib.Path,required=True); a=p.parse_args()
    prior=bytes.fromhex(json.loads(a.sample.read_text())['batch_commitment']); need(len(prior)==32)
    a.out.mkdir(); results={}
    def ck(k,got,want):
        results[k]=got
        if got!=want: raise RuntimeError(f'{k}: {got} != {want}')
    with tempfile.TemporaryDirectory() as d:
        l=Lab(pathlib.Path(d),prior); t=l.trust.copy(); inner=l.inner(prior); outer=l.outer(inner); receipt=l.receipt(outer)
        for r in ['ed','ml','slh']: ck('P01-'+r,l.inner_checks(inner,t)[r],V)
        ck('P02-outer-ml',l.cose_check('issuer',outer,t),V)
        ck('P03-inner-binding',l.binding(outer,inner),V)
        ck('P04-detached-inclusion',l.inclusion(outer,receipt,t),V)
        s,entries=dec(inner)
        for k,r in enumerate(['ed','ml','slh']):
            m=[[i,flip(sig) if i==r else sig] for i,sig in entries]
            ck('P05-altered-'+r,l.inner_checks(enc([s,m]),t)[r],I)
            m=[e for e in entries if e[0]!=r]; stripped=enc([s,m]); o=l.outer(stripped); rec=l.receipt(o)
            ck('P06-missing-'+r,combine(l.inner_checks(stripped,t)),U)
            ck('P07-valid-outer-receipt-missing-'+r,combine({'outer':l.cose_check('issuer',o,t),'binding':l.binding(o,stripped),'inclusion':l.inclusion(o,rec,t)}),V)
        weak=l.inner(prior,('ed',)); ck('P08-downgraded-declaration',combine(l.inner_checks(weak,t)),I)
        ck('P09-substituted-inner',l.binding(outer,enc([s,entries[:-1]])),I)
        ck('P10-missing-inner',l.binding(outer,None),U)
        ck('P11-unknown-ml-key',combine(l.inner_checks(inner,{k:v for k,v in t.items() if k!='ml'})),U)
        ck('P12-swapped-ml-key',combine(l.inner_checks(inner,{**t,'ml':t['issuer']})),I)
        ck('P13-duplicate-slot',combine(l.inner_checks(enc([s,entries+[entries[0]]]),t)),I)
        h,u,pl,sg=untag(outer); ck('P14-outer-tamper',l.cose_check('issuer',tagged([h,u,pl,flip(sg)]),t),I)
        ck('P15-receipt-wrong-entry',l.inclusion(l.outer(weak),receipt,t),I)
        h,u,pl,sg=untag(receipt); path=dec(u[396][-1][0])[2]
        ck('P16-wrong-path',l.inclusion(outer,tagged([h,{396:{-1:[enc([3,2,[flip(path[0])]])]}},pl,sg]),t),I)
        ck('P17-untrusted-service',l.inclusion(outer,receipt,{k:v for k,v in t.items() if k!='service'}),U)
        ck('P18-missing-receipt',l.inclusion(outer,None,t),U)
        ck('P19-unbound-tree-size',l.inclusion(outer,tagged([h,{396:{-1:[enc([4,2,path])]}},pl,sg]),t),I)
        wrong=l.hdr('issuer'); wrong[15]={1:'urn:ltep:lab:other',2:'urn:ltep:lab:evidence'}
        ck('P20-wrong-issuer-context',l.cose_check('issuer',l.cose('issuer',enc(['LTEP-PQ-inner-v0','sha512',H512(inner)]),header=wrong),t),I)
        ck('P21-wrong-prior-binding',combine(l.inner_checks(l.inner(bytes(32)),t)),I)
        for r,b in t.items(): (a.out/(r+'.pub.der')).write_bytes(b)
        for n,b in [('inner.cbor',inner),('statement.cbor',outer),('receipt.cbor',receipt)]: (a.out/n).write_bytes(b)
        # Remove temporary private key files before rechecking public-only bytes.
        for f in l.priv.values(): f.unlink()
        ck('P22-public-only-inner',combine(l.inner_checks((a.out/'inner.cbor').read_bytes(),t)),V)
        ck('P23-public-only-outer',l.cose_check('issuer',(a.out/'statement.cbor').read_bytes(),t),V)
        ck('P24-public-only-inclusion',l.inclusion((a.out/'statement.cbor').read_bytes(),(a.out/'receipt.cbor').read_bytes(),t),V)
    report={'contract':'LTEP-PQ-SCITT-LAB-v0','openssl':run('version').stdout.decode().strip(),'prior_commitment':prior.hex(),'results':results,'signature_sizes':{r:n for r,_,n in SUITE},'authenticated_time':'NOT_ASSESSED','artifact_sha256':{f.name:H(f.read_bytes()).hex() for f in sorted(a.out.iterdir())}}
    (a.out/'report.json').write_text(json.dumps(report,indent=2)+'\n'); print(json.dumps(report,indent=2))

if __name__=='__main__': main()
