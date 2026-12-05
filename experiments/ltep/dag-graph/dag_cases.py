#!/usr/bin/env python3
"""Deterministic first-party DAG fixtures. Keys are public test keys."""
import argparse
import copy
import hashlib
import json
from pathlib import Path
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
import renewal_dag as g

V,I,U=g.V,g.I,g.U
KEYS={r:Ed25519PrivateKey.from_private_bytes(bytes([i])*32)
      for i,r in enumerate(('producer','early','late','other','observer'),1)}
ORIGINALS={'one':b'exact event bytes','two':bytes(range(16)),'three':b'opaque ciphertext surrogate'}
RULES={'v1':{'initial':['sha256','sha512'],'proof':['sha256','sha512'],'hash-tree':['sha512']},
       'v2':{'initial':['sha512'],'proof':['sha512'],'hash-tree':['sha512']}}

def empty():
    return {'nodes':{},'observations':{},'originals':{k:v.hex() for k,v in ORIGINALS.items()}},{}

def body(p,n):
    return g.decode(bytes.fromhex(p['nodes'][n]))['body']

def append(p,l,name,parents=(),kind='proof',alg='sha512',key='late',
           version='v1',lo=35,hi=35,omit=(),change=None,obchange=None):
    refs=sorted(l[x] for x in parents)
    ancestry=set()
    stack=list(refs)
    while stack:
        n=stack.pop()
        if n not in ancestry:
            ancestry.add(n)
            stack.extend(body(p,n)['parents'])
    if kind=='initial':
        ids={'original/'+x for x in ORIGINALS}
    elif kind=='proof':
        ids={t+'/'+x for x in refs for t in ('node','observation')}
    else:
        ids={'original/'+x for x in ORIGINALS}|{t+'/'+x for x in ancestry for t in ('node','observation')}
    data={'original':p['originals'],'node':p['nodes'],'observation':p['observations']}
    m=[g.row(alg,n,bytes.fromhex(data[n.split('/')[0]][n.split('/')[1]]))
       for n in sorted(ids-set(omit))]
    b={'contract':g.CONTRACT,'claim':'test-batch','kind':kind,'serial':name,
       'generation':str(1+max(int(body(p,n)['generation']) for n in refs)) if refs else '0',
       'parents':refs,'hash':alg,'key':key,'version':version,
       'policy_digest':g.digest('sha512',g.canonical(RULES[version])),
       'manifest':m,'root':g.merkle(alg,m)}
    if change: change(b)
    raw=g.signed(KEYS[key],'statement',b)
    n=g.identity(raw); l[name]=n; p['nodes'][n]=raw.hex()
    ob={'contract':g.CONTRACT,'claim':'test-batch','node':n,
        'lo':None if lo is None else str(lo),'hi':None if hi is None else str(hi)}
    if obchange: obchange(ob)
    p['observations'][n]=g.signed(KEYS['observer'],'observation',ob).hex()
    return n

def context(l,names):
    return {'contract':g.CONTRACT,'claim':'test-batch','root':l['root'],
       'terminals':[l[n] for n in names],'original_ids':sorted(ORIGINALS),
       'asof':'400','cutover':'100','policies':copy.deepcopy(RULES),
       'keys':{r:{'public':KEYS[r].public_key().public_bytes_raw().hex(),
                  'role':'producer' if r=='producer' else 'holder',
                  'loss':{'producer':'45','early':'75','late':'none','other':'none'}[r]}
               for r in ('producer','early','late','other')},
       'observer':{'public':KEYS['observer'].public_key().public_bytes_raw().hex(),'loss':'none'},
       'hashes':{'sha256':'60','sha512':'none'}}

def make():
    p,l=empty()
    append(p,l,'root',kind='initial',alg='sha256',key='producer',lo=None,hi=10)
    append(p,l,'a',['root'],alg='sha256',key='early',lo=20,hi=20)
    append(p,l,'b',['root'],alg='sha256',key='other',lo=25,hi=25)
    append(p,l,'aa',['a'],alg='sha256',key='early',lo=27,hi=27)
    append(p,l,'old-join',['a','b'],alg='sha256',key='early',lo=28,hi=28)
    append(p,l,'ua',['a'],kind='hash-tree',lo=30,hi=30)
    append(p,l,'ub',['b'],kind='hash-tree',key='other',lo=32,hi=32)
    append(p,l,'mixed',['ua','b'],kind='hash-tree',lo=35,hi=35)
    append(p,l,'join',['ua','ub'],lo=36,hi=36)
    append(p,l,'final',['join','mixed'],version='v2',lo=110,hi=110)
    append(p,l,'old-up',['old-join','aa'],kind='hash-tree',lo=40,hi=40)
    append(p,l,'alt',['ua'],version='v2',lo=105,hi=105)
    append(p,l,'missing-row',['ua','ub'],omit=['node/'+l['ub']],lo=39,hi=39)
    append(p,l,'missing-obs-row',['ua','ub'],omit=['observation/'+l['ub']],lo=39,hi=39)
    def extra(b):
        b['manifest'].append(g.row('sha512','original/one',ORIGINALS['one']))
        b['manifest'].sort(); b['root']=g.merkle('sha512',b['manifest'])
    append(p,l,'extra',['ua','ub'],change=extra,lo=39,hi=39)
    def wrong_row(b):
        b['manifest'][0][1]='00'*64
        b['root']=g.merkle('sha512',b['manifest'])
    append(p,l,'wrong-row',['ua','ub'],change=wrong_row,lo=39,hi=39)
    append(p,l,'wrong-gen',['ua','ub'],change=lambda b:b.update(generation='99'),lo=39,hi=39)
    append(p,l,'mixed-proof',['ua','b'],lo=39,hi=39)
    append(p,l,'no-upgrade',['ua','ub'],kind='hash-tree',lo=39,hi=39)
    append(p,l,'downgrade',['ua','ub'],alg='sha256',lo=39,hi=39)
    append(p,l,'omit-original',['ua','b'],kind='hash-tree',omit=['original/two'],lo=39,hi=39)
    append(p,l,'omit-ancestor',['ua','b'],kind='hash-tree',omit=['observation/'+l['root']],lo=39,hi=39)
    append(p,l,'dup-parent',['ua','ub'],change=lambda b:b.update(parents=sorted(b['parents']+[b['parents'][0]])),lo=39,hi=39)
    append(p,l,'unsorted',['ua','ub'],change=lambda b:b['parents'].reverse(),lo=39,hi=39)
    append(p,l,'too-wide',['ua','ub','mixed','join','old-up'],lo=42,hi=42)
    append(p,l,'other-root',kind='initial',alg='sha512',key='producer',lo=None,hi=12)
    append(p,l,'wrong-root',['ua','other-root'],lo=39,hi=39)
    append(p,l,'wrong-order',['ua','ub'],lo=31,hi=31)
    append(p,l,'late-hash',['ua','b'],kind='hash-tree',lo=60,hi=60)
    append(p,l,'late-key',['ua','b'],kind='hash-tree',lo=61,hi=61)
    append(p,l,'ambiguous',['ua','ub'],version='v2',lo=None,hi=101)
    append(p,l,'wrong-version',['ua','ub'],lo=101,hi=101)
    append(p,l,'wrong-role',['ua','ub'],key='producer',lo=39,hi=39)
    append(p,l,'redundant',['ua','a'],kind='hash-tree',lo=39,hi=39)
    append(p,l,'four-parents',['ua','ub','mixed','join'],lo=42,hi=42)
    return p,l

def run():
    p,l=make(); results={}
    def check(name,names,pm=None,cm=None,raw=None,pin=True,source=None):
        q,labels=source or (p,l)
        q=copy.deepcopy(q); c=context(labels,names)
        if pm:pm(q)
        if cm:cm(c)
        ctx=g.canonical(c)
        r=g.evaluate(g.canonical(q) if raw is None else raw,ctx,g.digest('sha512',ctx) if pin is True else pin)
        results[name]=[r['historical_claim'],r['closed_candidate_set'],[x['result'] for x in r['routes'].values()]]
        return r
    def drop(tab,label):
        return lambda q:q[tab].pop(l[label])
    def flip(q,tab,label):
        b=bytearray.fromhex(q[tab][l[label]]);b[-2]^=1;q[tab][l[label]]=b.hex()
    r=check('D01-diamond-merge',['join'])
    g.need(len(r['routes'][l['join']]['ancestry'])==6 and r['routes'][l['join']]['depth']==4)
    r=check('D02-mixed-hash-join',['mixed'])
    g.need(len(r['routes'][l['mixed']]['ancestry'])==5 and r['routes'][l['mixed']]['depth']==4)
    r=check('D03-join-of-joins',['final'])
    g.need(len(r['routes'][l['final']]['ancestry'])==8 and r['routes'][l['final']]['depth']==5)
    check('D04-old-join-then-upgrade',['old-up'])
    check('D05-valid-alternative-to-bad-join',['wrong-gen','alt'])
    check('D06-valid-alternative-to-unresolved',['missing-row','alt'])
    check('D07-all-invalid-optional-routes',['wrong-gen','downgrade'])
    check('D08-invalid-and-unresolved-routes',['wrong-gen','missing-row'])
    check('D09-missing-one-parent',['join'],drop('nodes','ub'))
    check('D10-missing-one-observation',['join'],drop('observations','ub'))
    check('D11-required-parent-row-omitted',['missing-row'])
    check('D12-required-parent-observation-row-omitted',['missing-obs-row'])
    check('D13-extra-proof-scope-row',['extra'])
    check('D14-signed-wrong-parent-digest',['wrong-row'])
    check('D15-wrong-generation',['wrong-gen'])
    check('D16-proof-cannot-join-mixed-hashes',['mixed-proof'])
    check('D17-hash-tree-no-upgrade',['no-upgrade'])
    check('D18-downgrade',['downgrade'])
    check('D19-hash-tree-missing-original',['omit-original'])
    check('D20-hash-tree-missing-ancestor-observation',['omit-ancestor'])
    check('D21-duplicate-parent',['dup-parent'])
    check('D22-unsorted-parents',['unsorted'])
    check('D23-parent-count-limit',['too-wide'])
    check('D24-foreign-genesis',['wrong-root'])
    check('D25-contradictory-time-order',['wrong-order'])
    check('D26-hash-loss-boundary',['late-hash'])
    check('D27-earliest-key-loss',['late-key'],cm=lambda c:c['keys']['other'].update(loss='55'))
    check('D28-policy-cutover-ambiguous',['ambiguous'])
    check('D29-policy-version-mismatch',['wrong-version'])
    check('D30-wrong-role',['wrong-role'])
    check('D31-required-original-altered',['final','alt'],lambda q:q['originals'].update(two='00'))
    check('D32-required-original-missing',['final','alt'],lambda q:q['originals'].pop('two'))
    check('D33-missing-parent-and-bad-sibling',['join'],lambda q:(q['nodes'].pop(l['ua']),flip(q,'observations','ub')))
    check('D34-optional-corruption-does-not-veto',['final','alt'],lambda q:flip(q,'nodes','ub'))
    check('D35-no-context-pin',['join'],pin=None)
    check('D36-bad-context-pin',['join'],pin='00'*64)
    check('D37-malformed-pack',['join'],raw=b'{"nodes":{},"nodes":{},"observations":{},"originals":{}}')
    check('D38-node-inventory-limit',['join'],lambda q:q['nodes'].update({('%0128x'%i):'00' for i in range(65)}))
    def cycle(q):
        n=l['join']; b=body(q,n); b['parents']=sorted([n,l['ua']])
        q['nodes'][n]=g.signed(KEYS['late'],'statement',b).hex()
    r=check('D39-cycle-alias',['join'],cycle)
    g.need('cycle' in r['routes'][l['join']]['reasons'])
    check('D40-redundant-parent-union',['redundant'])
    check('D41-four-parent-boundary',['four-parents'])
    check('D42-terminal-key-unaccepted',['join'],cm=lambda c:c['keys']['late'].update(loss='200'))
    check('D43-hash-context-unaccepted',['join'],cm=lambda c:c['hashes'].update(sha512='300'))
    # Independent depth fixture (not a cycle); the limits are longest path, not path count.
    q,z=empty()
    append(q,z,'root',kind='initial',key='producer',lo=None,hi=10)
    for i in range(1,25):
        append(q,z,'g'+str(i),['root' if i==1 else 'g'+str(i-1)],lo=20+i,hi=20+i)
    r=check('D44-depth-boundary',['g23'],source=(q,z))
    g.need(r['routes'][z['g23']]['depth']==24)
    check('D45-depth-limit',['g24'],source=(q,z))
    # 12 layers of 2 nodes, each child references both preceding nodes.
    # There are 2^11 root-to-terminal paths, but only 24 ancestors including
    # the selected terminal itself (root + 22 earlier layer nodes + terminal).
    q,z=empty(); append(q,z,'root',kind='initial',key='producer',lo=None,hi=10)
    parents=['root']
    for i in range(1,13):
        names=['layer'+str(i)+'a','layer'+str(i)+'b']
        for n in names:append(q,z,n,parents,lo=20+i,hi=20+i)
        parents=names
    r=check('D46-diamond-lattice',['layer12a'],source=(q,z))
    a=r['routes'][z['layer12a']]
    g.need(a['depth']==13 and len(a['ancestry'])==24 and len(set(a['ancestry']))==24)
    check('D47-missing-terminal-valid-alternative',['final','alt'],drop('nodes','final'))
    check('D48-old-proof-only-terminal',['old-join'])
    check('D49-current-root-direct',['root'],cm=lambda c:(c['keys']['producer'].update(loss='none'),c['hashes'].update(sha256='none')))
    check('D50-observer-unaccepted',['final'],cm=lambda c:c['observer'].update(loss='399'))
    return results,p,l

def main():
    a=argparse.ArgumentParser();a.add_argument('out',type=Path);args=a.parse_args()
    args.out.mkdir(parents=True,exist_ok=False)
    results,p,l=run()
    expected=json.loads(Path(__file__).with_name('dag_expected.json').read_text())
    if results!=expected:
        print(json.dumps({k:{'actual':v,'expected':expected.get(k)} for k,v in results.items() if v!=expected.get(k)},indent=2))
        raise RuntimeError('oracle mismatch')
    keep={l[k] for k in ('root','a','b','ua','ub','mixed','join','final','alt')}
    for tab in ('nodes','observations'):p[tab]={n:b for n,b in p[tab].items() if n in keep}
    raw=g.canonical(p);ctx=g.canonical(context(l,['final','alt']));pin=g.digest('sha512',ctx)
    r=g.evaluate(raw,ctx,pin)
    g.need(r['historical_claim']==V and all(x['result']==V for x in r['routes'].values()))
    for n,b in {'pack.json':raw,'context.json':ctx,'context-pin.txt':(pin+'\n').encode(),
                'offline.json':(json.dumps(r,indent=2)+'\n').encode()}.items():
        (args.out/n).write_bytes(b)
    report={'contract':g.CONTRACT,'matched':len(results),'results':results,'offline':r,
            'files_sha256':{f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted(args.out.iterdir())}}
    (args.out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({'matched':len(results),'historical':r['historical_claim'],
                      'depths':[x['depth'] for x in r['routes'].values()]},indent=2))

if __name__=='__main__':main()
