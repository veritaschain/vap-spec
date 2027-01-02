#!/usr/bin/env python3
"""First-party lab fixture generator; deterministic public test keys, never production keys."""
import copy
import json
from pathlib import Path
import argparse
import hashlib
import platform
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
import renewal_graph as g

V,I,U=g.V,g.I,g.U
KEYS={r:Ed25519PrivateKey.from_private_bytes(bytes([n])*32) for n,r in enumerate(('producer','early','late','other','observer'),1)}
ORIGINALS={'one':b'exact event bytes', 'two':bytes(range(16)), 'three':b'original ciphertext surrogate'}
RULES={'v1':{'initial':['sha256','sha512'],'proof':['sha256','sha512'],'hash-tree':['sha512']},
       'v2':{'initial':['sha512'],'proof':['sha512'],'hash-tree':['sha512']}}


def fixture():
    return {'nodes':{},'observations':{},'originals':{k:v.hex() for k,v in ORIGINALS.items()}},{}


def append(p, labels, name, parent=None, kind='proof', alg='sha512', key='late', version='v2',
           lo=100, hi=100, change=None, omit=(), obs_change=None):
    prev=labels.get(parent); chain=[]; ptr=prev
    while ptr is not None:
        chain.append(ptr);ptr=g.decode(bytes.fromhex(p['nodes'][ptr]))['body']['parent']
    if kind=='initial': ids=['original/'+x for x in ORIGINALS]
    elif kind=='proof': ids=['node/'+prev,'observation/'+prev]
    else: ids=['original/'+x for x in ORIGINALS]+[typ+'/'+x for x in chain for typ in ('node','observation')]
    vals={'original':p['originals'],'node':p['nodes'],'observation':p['observations']}
    m=[g.row(alg,n,bytes.fromhex(vals[n.split('/')[0]][n.split('/')[1]])) for n in sorted(ids) if n not in omit]
    b={'contract':g.CONTRACT,'claim':'test-batch','kind':kind,'serial':name,'generation':str(len(chain)),'parent':prev,
       'hash':alg,'key':key,'version':version,'policy_digest':g.digest('sha512',g.canonical(RULES[version])),'manifest':m,'root':g.merkle(alg,m)}
    if change: change(b)
    raw=g.signed(KEYS[key],'statement',b);n=g.identity(raw);labels[name]=n;p['nodes'][n]=raw.hex()
    ob={'contract':g.CONTRACT,'claim':'test-batch','node':n,'lo':None if lo is None else str(lo),'hi':None if hi is None else str(hi)}
    if obs_change:obs_change(ob)
    p['observations'][n]=g.signed(KEYS['observer'],'observation',ob).hex()
    return n


def make():
    p,l=fixture()
    append(p,l,'root',kind='initial',alg='sha256',key='producer',version='v1',lo=None,hi=10)
    append(p,l,'a','root',kind='proof',alg='sha256',key='early',version='v1',lo=20,hi=20)
    append(p,l,'b','a',kind='hash-tree',key='late',version='v1',lo=30,hi=30)
    append(p,l,'c','b',version='v1',lo=70,hi=70)
    for i in range(4,10):append(p,l,'g'+str(i),'c' if i==4 else 'g'+str(i-1),lo=100+i,hi=100+i)
    append(p,l,'alt','root',kind='hash-tree',key='other',version='v1',lo=22,hi=22)
    append(p,l,'alt-end','alt',key='other',lo=105,hi=105)
    append(p,l,'late-hash','a',kind='hash-tree',key='late',version='v1',lo=70,hi=70)
    append(p,l,'too-late','late-hash',lo=110,hi=110)
    append(p,l,'partial','a',kind='hash-tree',key='late',version='v1',lo=35,hi=35,omit=['original/two'])
    append(p,l,'partial-end','partial',lo=110,hi=110)
    append(p,l,'wrong-gen','b',lo=101,hi=101,change=lambda b:b.update(generation='5'))
    append(p,l,'cutover','b',lo=None,hi=101)
    append(p,l,'cutover-wrong','b',version='v1',lo=101,hi=101)
    append(p,l,'wrong-scope','b',lo=102,hi=102,change=lambda b:(b['manifest'].append(g.row('sha512','original/one',ORIGINALS['one'])),b['manifest'].sort(),b.update(root=g.merkle('sha512',b['manifest']))))
    append(p,l,'wrong-ob','b',lo=103,hi=103,obs_change=lambda b:b.update(node='00'*64))
    append(p,l,'wrong-order','b',version='v1',key='late',lo=25,hi=25)
    append(p,l,'at-loss','a',kind='hash-tree',key='late',version='v1',lo=60,hi=60)
    append(p,l,'at-loss-end','at-loss',lo=110,hi=110)
    append(p,l,'wrong-hash','b',kind='proof',alg='sha256',key='late',version='v1',lo=32,hi=32)
    append(p,l,'wrong-role','b',key='producer',lo=104,hi=104)
    append(p,l,'wrong-policy-digest','b',lo=104,hi=104,change=lambda b:b.update(policy_digest='00'*64))
    append(p,l,'wrong-predecessor-row','b',lo=104,hi=104,change=lambda b:(b['manifest'].__setitem__(0,[b['manifest'][0][0],'00'*64]),b.update(root=g.merkle('sha512',b['manifest']))))
    append(p,l,'missing-hi','b',lo=104,hi=None)
    append(p,l,'future-ob','b',lo=1001,hi=1001)
    append(p,l,'reversed-ob','b',lo=110,hi=109)
    append(p,l,'direct','root',kind='proof',alg='sha256',key='early',version='v1',lo=25,hi=25)
    append(p,l,'other-root',kind='initial',alg='sha512',key='producer',version='v1',lo=11,hi=11)
    append(p,l,'other-root-end','other-root',key='other',lo=105,hi=105)
    return p,l


def context(l, names):
    return {'contract':g.CONTRACT,'claim':'test-batch','root':l['root'],'terminals':[l[n] for n in names],
        'original_ids':sorted(ORIGINALS),'asof':'400','cutover':'100','policies':copy.deepcopy(RULES),
        'keys':{r:{'public':KEYS[r].public_key().public_bytes_raw().hex(),'role':'producer' if r=='producer' else 'holder',
                   'loss':{'producer':'45','early':'75','late':'none','other':'none'}[r]} for r in ('producer','early','late','other')},
        'observer':{'public':KEYS['observer'].public_key().public_bytes_raw().hex(),'loss':'none'},'hashes':{'sha256':'60','sha512':'none'}}


def run():
    p,l=make(); reports={}
    def check(name, terminals, pm=None, cm=None, raw=None, pin=True):
        q=copy.deepcopy(p); c=context(l,terminals)
        if pm:pm(q)
        if cm:cm(c)
        cr=g.canonical(c); pp=g.canonical(q) if raw is None else raw
        r=g.evaluate(pp,cr,g.digest('sha512',cr) if pin is True else pin)
        reports[name]={'historical':r['historical_claim'],'closed':r['closed_candidate_set'],'context':r['context'],'pack':r['pack'],
                       'root':r['root'],'routes':[x['result'] for x in r['routes'].values()]}
        return r
    drop=lambda tab,key:lambda q:q[tab].pop(l[key])
    def flip(q,tab,key):
        raw=bytearray.fromhex(q[tab][l[key]]);raw[-2]^=1;q[tab][l[key]]=raw.hex()
    good=check('B01-ten-generations',['g9'])
    g.need(len(good['routes'][l['g9']]['path'])==10)
    check('B02-two-valid-alternatives',['g9','alt-end'])
    check('B03-invalid-branch-valid-alternative',['wrong-gen','alt-end'])
    check('B04-unresolved-branch-valid-alternative',['too-late','alt-end'])
    check('B05-all-selected-invalid',['wrong-gen','wrong-scope'])
    check('B06-no-valid-unresolved',['wrong-gen','partial-end'])
    check('B07-missing-terminal',['g9'],drop('nodes','g9'))
    check('B08-missing-middle',['g9'],drop('nodes','b'))
    check('B09-missing-observation',['g9'],drop('observations','a'))
    check('B10-root-missing',['g9'],drop('nodes','root'))
    check('B11-root-byte-mismatch',['g9'],lambda q:flip(q,'nodes','root'))
    check('B12-original-altered',['g9','alt-end'],lambda q:q['originals'].update(two='00'))
    check('B13-original-missing',['g9','alt-end'],lambda q:q['originals'].pop('two'))
    check('B14-optional-invalid-node',['alt-end'],lambda q:flip(q,'nodes','g9'))
    check('B15-hash-renewal-too-late',['too-late'])
    check('B16-partial-scope',['partial-end'])
    check('B17-cutover-upper-only',['cutover'])
    check('B18-cutover-mismatch',['cutover-wrong'])
    check('B19-unknown-key-loss',['g9'],cm=lambda c:c['keys']['producer'].update(loss=None))
    check('B20-terminal-revoked',['g9'],cm=lambda c:c['keys']['late'].update(loss='200'))
    check('B21-wrong-observer-binding',['wrong-ob'])
    check('B22-contradictory-observation-order',['wrong-order'])
    check('B23-exact-hash-loss-boundary',['at-loss-end'])
    check('B24-missing-observer-key',['g9'],cm=lambda c:c['observer'].update(public=None))
    check('B25-observer-loss',['g9'],cm=lambda c:c['observer'].update(loss='399'))
    check('B26-missing-context-pin',['g9'],pin=None)
    check('B27-wrong-context-pin',['g9'],pin='00'*64)
    check('B28-prohibited-hash-change',['wrong-hash'])
    check('B29-wrong-holder-role',['wrong-role'])
    check('B30-policy-digest-mismatch',['wrong-policy-digest'])
    check('B31-predecessor-bytes-mismatch',['wrong-predecessor-row'])
    check('B32-no-upper-bound',['missing-hi'])
    check('B33-observation-after-assessment',['future-ob'])
    check('B34-reversed-observation',['reversed-ob'])
    check('B35-proof-only-terminal-retired-hash',['direct'])
    check('B36-other-genesis',['other-root-end'])
    check('B37-root-only-historical-direct',['root'],cm=lambda c:(c['keys']['producer'].update(loss='none'),c['hashes'].update(sha256='none')))
    check('B38-missing-and-mismatch',['g9'],lambda q:(q['observations'].pop(l['g9']),q['originals'].update(one='00')))
    check('B39-duplicate-pack-member',['g9'],raw=b'{"nodes":{},"nodes":{},"observations":{},"originals":{}}')
    check('B40-bounded-inventory',['g9'],lambda q:q['nodes'].update({('%0128x'%i):'00' for i in range(65)}))
    check('B41-missing-terminal-key',['g9'],cm=lambda c:c['keys']['late'].update(public=None))
    check('B42-terminal-signature-tamper',['g9'],lambda q:flip(q,'nodes','g9'))
    check('B43-observer-signature-tamper',['g9'],lambda q:flip(q,'observations','g9'))
    check('B44-unknown-hash-loss',['g9'],cm=lambda c:c['hashes'].update(sha256=None))
    check('B45-both-route-terminals-missing',['g9','alt-end'],lambda q:(q['nodes'].pop(l['g9']),q['nodes'].pop(l['alt-end'])))
    # A content-addressed cycle is not constructible with secure IDs. Inject malformed
    # lookup aliases under wrong IDs to exercise cycle protection on a selected path.
    def cycle(q):
        n=l['c'];b=g.decode(bytes.fromhex(q['nodes'][n]))['body'];b['parent']=n;q['nodes'][n]=g.signed(KEYS['late'],'statement',b).hex()
    rr=check('B46-cycle-alias',['c'],cycle);g.need('cycle' in rr['routes'][l['c']]['reasons'])
    # Exercise depth limits with a separate validly generated chain, not a cycle.
    for i in range(10,26):append(p,l,'g'+str(i),'g'+str(i-1),lo=100+i,hi=100+i)
    check('B47-depth-limit',['g25'])
    check('B48-unaccepted-sha512-context',['root'],cm=lambda c:c['hashes'].update(sha512='300'))
    check('B49-depth-boundary-valid',['g23'])
    check('B50-missing-and-invalid-alternatives',['g9','wrong-gen'],drop('nodes','g9'))
    # Export only a bounded positive branching sample, with no private material.
    return reports,p,l


def main():
    a=argparse.ArgumentParser();a.add_argument('out',type=Path);args=a.parse_args();args.out.mkdir(parents=True,exist_ok=False)
    reports,p,l=run();expected=json.loads(Path(__file__).with_name('graph_expected.json').read_text())
    if reports!=expected:
        print(json.dumps({k:{'actual':v,'expected':expected.get(k)} for k,v in reports.items() if v!=expected.get(k)},indent=2))
        raise RuntimeError('oracle mismatch')
    keep={l[x] for x in ['root','a','b','c',*[f'g{i}' for i in range(4,10)],'alt','alt-end']}
    p['nodes']={k:v for k,v in p['nodes'].items() if k in keep};p['observations']={k:v for k,v in p['observations'].items() if k in keep}
    raw=g.canonical(p);ctx=g.canonical(context(l,['g9','alt-end']));pin=g.digest('sha512',ctx)
    result=g.evaluate(raw,ctx,pin);g.need(result['historical_claim']==V and len(result['routes'])==2 and all(r['result']==V for r in result['routes'].values()))
    for n,b in {'pack.json':raw,'context.json':ctx,'context-pin.txt':(pin+'\n').encode(),'offline.json':(json.dumps(result,indent=2)+'\n').encode()}.items():(args.out/n).write_bytes(b)
    report={'contract':g.CONTRACT,'matched':len(reports),'results':reports,'offline':result,'python':platform.python_version(),'context_pin_sha512':pin,
            'files_sha256':{f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted(args.out.iterdir())}}
    (args.out/'report.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({'matched':len(reports),'historical':result['historical_claim'],'routes':{k:len(v['path']) for k,v in result['routes'].items()}},indent=2))

if __name__=='__main__':main()
