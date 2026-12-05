#!/usr/bin/env python3
"""Bounded G3 renewal experiment. Local lab only; not a general verifier."""
import argparse
import copy
import json
from pathlib import Path
import shutil
import tempfile
from datetime import datetime, timezone

import tsa_chain as ts
from pq_scitt import ALGS, SUITE, Lab, V, I, U, enc, dec, H512, combine, need, flip

CONTRACT = 'LTEP-INTEGRATED-LAB-v0'
ROLES = [r for r, _, _ in SUITE]
ROOTS = ('a', 'b', 'c')
FILES = ('inner.cbor', 'statement.cbor', 'receipt.cbor', 'g3.json')
POLICY = enc({'contract': CONTRACT, 'generation': 3, 'roles': ROLES,
              'anchor': 'local-c', 'hash': 'sha512', 'receipt': 'lab-3-2'})
SCOPE = sorted(['prior-pack', 'original-policy', 'batch-statement',
                'policy', *['batch-signature/'+str(i) for i in range(2)],
                *['original/'+str(i) for i in range(1, 4)],
                *['leaf/'+str(i) for i in range(1, 4)],
                *[f'g{i}/{k}' for i in range(3) for k in ('data','query','response')],
                *['tsa-root/'+r for r in ROOTS], *['pq-key/'+r for r in ALGS]])


def objects(raw, trust):
    """Exact raw pack plus decoded original objects; independently expected inventory."""
    o = {'policy': POLICY}
    for r in ROOTS:
        if (trust/(r+'.pem')).is_file(): o['tsa-root/'+r]=(trust/(r+'.pem')).read_bytes()
    for r in ALGS:
        if (trust/(r+'.pub.der')).is_file(): o['pq-key/'+r]=(trust/(r+'.pub.der')).read_bytes()
    if raw is None: return o, None
    need(len(raw) <= 262144)
    p=json.loads(raw); s=p['sample']; need(len(p['stages'])==len(p['originals'])==3)
    o.update({'prior-pack':raw,'original-policy':bytes.fromhex(s['policy_hex']),
              'batch-statement':bytes.fromhex(s['batch_statement_hex'])})
    need(len(s['batch_signature_entries_hex'])==2 and len(s['leaf_inputs_hex'])==3)
    for i,b in enumerate(s['batch_signature_entries_hex']): o[f'batch-signature/{i}']=bytes.fromhex(b)
    for i,b in enumerate(p['originals'],1): o[f'original/{i}']=ts.UN(b)
    for i,b in enumerate(s['leaf_inputs_hex'],1): o[f'leaf/{i}']=bytes.fromhex(b)
    for i,g in enumerate(p['stages']):
        for k in ('data','query','response'):
            if g.get(k) is not None: o[f'g{i}/{k}']=ts.UN(g[k])
    return o,p


def row(k,b): return [k,H512(ts.frame('integrated-object-v0',k.encode('ascii'),b))]
def manifest(o, ids): return [row(k,o[k]) for k in sorted(ids)]
def root(m): return ts.tree('sha512',[enc(x) for x in m])


def make_inner(l,o,ids,prior=None,roles=ROLES,previous=None):
    m=manifest(o,ids); slots=[l.slot(r) for r in roles]
    s=enc({'contract':CONTRACT,'generation':3,'prior':l.prior if prior is None else prior,
           'previous':H512(o['g2/data']) if previous is None else previous,
           'policy':H512(POLICY),'manifest':m,'root':root(m),'slots':slots})
    return enc([s,[[q[0],l.sign(q[0],l.message(s,q))] for q in slots]])


def check_inner(l,b,o):
    result={}
    if b is None: return {'inner':U,'coverage':U,'predecessor':U}
    try:
        s,entries=dec(b); st=dec(s)
        need(set(st)=={'contract','generation','prior','previous','policy','manifest','root','slots'})
        need(st['contract']==CONTRACT and st['generation']==3 and st['policy']==H512(POLICY))
        result['prior']=V if st['prior']==l.prior else I
        result['predecessor']=U if 'g2/data' not in o else V if st['previous']==H512(o['g2/data']) else I
        slots=st['slots']; ids=[q[0] for q in slots]; eids=[q[0] for q in entries]
        need(ids==ROLES and len(eids)==len(set(eids)) and eids==[r for r in ids if r in eids])
        by=dict(entries)
        for q in slots:
            r=q[0]; need(len(q)==3 and q[1]==ALGS[r][0])
            if r not in l.trust: result['signature/'+r]=U
            elif q[2]!=H512(l.trust[r]): result['signature/'+r]=I
            elif r not in by: result['signature/'+r]=U
            else: result['signature/'+r]=l.verify(r,l.message(s,q),by[r],l.trust)
        m=st['manifest']; mids=[x[0] for x in m]
        need(mids==sorted(set(mids)) and set(mids)<=set(SCOPE))
        need(all(len(x)==2 and type(x[1]) is bytes and len(x[1])==64 for x in m))
        need(st['root']==root(m))
        checks=[U if mids!=SCOPE else V]
        for k,h in m:
            checks.append(U if k not in o else V if row(k,o[k])[1]==h else I)
        result['coverage']=ts.combine(*checks)
        return result
    except (ValueError,TypeError,KeyError,IndexError,OverflowError,AttributeError):
        return {**result,'structure':I,'coverage':I}


def anchor_data(b,s,r): return ts.frame('integrated-anchor-v0',b,s,r)


def assess(raw,trust,prior,epoch,parts):
    checks={}; o={}
    try: o,p=objects(raw,trust)
    except (ValueError,TypeError,KeyError,IndexError,AssertionError):
        p=None; checks['original_structure']=I
    if p is None: checks['earlier_chain']=U
    elif not all((trust/(r+'.pem')).is_file() for r in ('a','b')): checks['earlier_chain']=U
    else:
        try:
            checks['earlier_chain']=ts.combine(*ts.verify_pack(p,trust,epoch).values())
            checks['original_reference']=V if bytes.fromhex(p['sample']['batch_commitment'])==prior else I
        except Exception: checks['earlier_chain']=I  # fixed fixture, not general backend semantics
    b,s,r,g=parts
    with tempfile.TemporaryDirectory() as tmp:
        l=Lab.__new__(Lab); l.root=Path(tmp); l.prior=prior
        l.trust={k:o['pq-key/'+k] for k in ALGS if 'pq-key/'+k in o}
        checks.update(check_inner(l,b,o))
        checks['outer']=U if s is None or 'issuer' not in l.trust else l.cose_check('issuer',s,l.trust)
        checks['binding']=U if s is None else l.binding(s,b)
        checks['inclusion']=U if s is None else l.inclusion(s,r,l.trust)
    if any(x is None for x in parts) or 'tsa-root/c' not in o: checks['g3_tsa']=U
    else:
        try:
            g3=json.loads(g); need(set(g3)=={'query','response'})
            data=anchor_data(b,s,r); stage={**g3,'data':ts.B64(data)}
            checks['g3_tsa']=ts.check_tsa(stage,'sha512',trust/'c.pem',epoch)
            if checks['earlier_chain']==checks['g3_tsa']==V:
                checks['local_time_order']=V if ts.response_epoch(p['stages'][2])<=ts.response_epoch(stage) else I
            else: checks['local_time_order']=U
        except Exception: checks['g3_tsa']=I
    return {'checks':checks,'overall':combine(checks),'authenticated_external_time':'NOT_ASSESSED'}


def read_parts(d): return tuple((d/n).read_bytes() if (d/n).is_file() else None for n in FILES)


def generate(source,out):
    out.mkdir(parents=True,exist_ok=False); trust=out/'trust'; trust.mkdir()
    raw=(source/'pack.json').read_bytes(); p=json.loads(raw)
    prior=bytes.fromhex(p['sample']['batch_commitment']); need(len(prior)==32)
    for r in ('a','b'): shutil.copyfile(source/'trust'/(r+'.pem'),trust/(r+'.pem'))
    (out/'prior.json').write_bytes(raw)
    with tempfile.TemporaryDirectory(prefix='ltep-integrated-') as tmp:
        d=Path(tmp); ts.issuer(d/'tsa','C'); shutil.copyfile(d/'tsa'/'ca.pem',trust/'c.pem')
        (d/'pq').mkdir(); l=Lab(d/'pq',prior)
        for k,v in l.trust.items(): (trust/(k+'.pub.der')).write_bytes(v)
        o,_=objects(raw,trust); need(sorted(o)==SCOPE)
        def package(b):
            s=l.outer(b); r=l.receipt(s); g=ts.issue(d/'tsa',anchor_data(b,s,r),'sha512')
            return b,s,r,json.dumps({k:g[k] for k in ('query','response')},sort_keys=True).encode()
        good=package(make_inner(l,o,SCOPE))
        incomplete=package(make_inner(l,o,[k for k in SCOPE if k!='original/2']))
        wrong=package(make_inner(l,o,SCOPE,previous=bytes(64)))
        s,entries=dec(good[0]); stripped=package(enc([s,[z for z in entries if z[0]!='ml']]))
        weak=package(make_inner(l,o,SCOPE,roles=['ed']))
        epoch=int(datetime.now(timezone.utc).timestamp())
        results={}
        def ck(name,want,material=good,old=raw,t=trust,ref=prior):
            got=assess(old,t,ref,epoch,material); results[name]=got
            need(got['overall']==want)
        ck('G01-full-chain',V)
        ck('G02-missing-original-coverage-valid-new-timestamp',U,incomplete)
        need(results['G02-missing-original-coverage-valid-new-timestamp']['checks']['g3_tsa']==V)
        ck('G03-wrong-predecessor-valid-new-timestamp',I,wrong)
        need(results['G03-wrong-predecessor-valid-new-timestamp']['checks']['g3_tsa']==V)
        ck('G04-stripped-ml-valid-outer-and-tsa',U,stripped)
        need(all(results['G04-stripped-ml-valid-outer-and-tsa']['checks'][x]==V for x in ('outer','binding','inclusion','g3_tsa')))
        ck('G05-downgrade-declaration',I,weak)
        bad=copy.deepcopy(p); bad['originals'][1]=ts.B64(b'changed')
        ck('G06-changed-original',I,old=json.dumps(bad).encode())
        bad=copy.deepcopy(p); bad['stages'][1]['response']=p['stages'][0]['response']
        ck('G07-changed-intermediate-response',I,old=json.dumps(bad).encode())
        ck('G08-missing-prior-package',U,old=None)
        ck('G09-missing-receipt',U,(good[0],good[1],None,good[3]))
        ck('G10-missing-new-timestamp',U,(*good[:3],None))
        ck('G11-swapped-receipt',I,(good[0],good[1],wrong[2],good[3]))
        ck('G12-wrong-expected-prior',I,ref=bytes(32))
        ck('G13-mismatch-despite-missing-timestamp',I,(*good[:3],None),json.dumps(bad).encode())
        for name,filename,replacement,want in [('G14-missing-ml-key','ml.pub.der',None,U),
                ('G15-wrong-new-tsa-root','c.pem','a.pem',I)]:
            altered=d/name; shutil.copytree(trust,altered); (altered/filename).unlink()
            if replacement: shutil.copyfile(trust/replacement,altered/filename)
            ck(name,want,t=altered)
        ck('G16-altered-outer',I,(good[0],flip(good[1]),good[2],good[3]))
        for n,b in zip(FILES,good): (out/n).write_bytes(b)
    # Only public evidence and selected roots remain. Same implementation, separate recheck.
    offline=assess(raw,trust,prior,epoch,read_parts(out)); need(offline['overall']==V)
    report={'contract':CONTRACT,'evaluation_epoch':epoch,'expected_prior':prior.hex(),
            'object_count':len(SCOPE),'results':results,'offline':offline,
            'g3_imprint_sha512':H512(anchor_data(*good[:3])).hex()}
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n'); print(json.dumps(report,indent=2))


if __name__=='__main__':
    if not __debug__: raise RuntimeError('lab uses assertions; do not run with -O')
    p=argparse.ArgumentParser(); sub=p.add_subparsers(dest='cmd',required=True)
    g=sub.add_parser('generate'); g.add_argument('source',type=Path); g.add_argument('out',type=Path)
    v=sub.add_parser('verify'); v.add_argument('pack',type=Path); v.add_argument('--trust',type=Path,required=True)
    v.add_argument('--expected-prior',required=True); v.add_argument('--attime',type=int,required=True)
    a=p.parse_args()
    if a.cmd=='generate': generate(a.source,a.out)
    else:
        raw=(a.pack/'prior.json').read_bytes() if (a.pack/'prior.json').is_file() else None
        ref=bytes.fromhex(a.expected_prior); need(len(ref)==32)
        result=assess(raw,a.trust,ref,a.attime,read_parts(a.pack)); print(json.dumps(result,indent=2))
        raise SystemExit(0 if result['overall']==V else 1)
