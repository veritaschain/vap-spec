#!/usr/bin/env python3
"""Bounded multi-parent LTEP DAG lab; not a production verifier."""
import argparse
import hashlib
import json
import re
import struct
from pathlib import Path
from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey, Ed25519PublicKey

V, I, U = 'VALID', 'INVALID', 'INDETERMINATE'
CONTRACT = 'LTEP-DAG-LAB-v0'
MAX_NODES, MAX_DEPTH, MAX_TERMINALS, MAX_ORIGINALS = 64, 24, 8, 16
MAX_PARENTS = 4
MAX_PACK, MAX_RECORD = 8 * 1024 * 1024, 65536
HEX = re.compile(r'(?:[0-9a-f]{2})*\Z')
ID = re.compile(r'[a-z][a-z0-9-]{0,31}\Z')
ALGS = {'sha256': 32, 'sha512': 64}


class Limit(Exception):
    pass


def need(condition):
    if not condition:
        raise ValueError('lab contract mismatch')


def combine(*checks):
    return I if I in checks else U if U in checks else V


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=True).encode('ascii')


def decode(raw, maximum=MAX_RECORD):
    if len(raw) > maximum:
        raise Limit('byte limit')
    def pairs(items):
        d = {}
        for k, v in items:
            need(k not in d)
            d[k] = v
        return d
    try:
        v = json.loads(raw, object_pairs_hook=pairs, parse_constant=lambda _: need(False))
        stack = [(v, 0)]
        while stack:
            x, depth = stack.pop()
            if depth > 12:
                raise Limit('JSON nesting')
            if type(x) is dict:
                stack.extend((y, depth+1) for y in x.values())
            elif type(x) is list:
                stack.extend((y, depth+1) for y in x)
            else:
                need(x is None or type(x) is str)
        need(canonical(v) == raw)
        return v
    except RecursionError as e:
        raise Limit('JSON nesting') from e


def hx(s, size=None):
    need(type(s) is str and HEX.fullmatch(s) is not None)
    if size is not None:
        need(len(s) == 2*size)
    return bytes.fromhex(s)


def tick(s):
    need(type(s) is str and re.fullmatch(r'0|[1-9][0-9]{0,9}', s) is not None)
    return int(s)


def cutoff(s):
    return s if s in (None, 'none') else tick(s)


def frame(label, *parts):
    return CONTRACT.encode()+b'\0'+label.encode()+b'\0'+struct.pack('>I', len(parts))+b''.join(struct.pack('>I', len(x))+x for x in parts)


def digest(alg, data):
    return hashlib.new(alg, data).hexdigest()


def identity(raw):
    return digest('sha512', frame('node-id', raw))


def signed(key, label, body):
    raw = canonical(body)
    return canonical({'body':body, 'signature':key.sign(frame(label, raw)).hex()})


def verify_signed(raw, key, label):
    if raw is None:
        return U, None
    try:
        e = decode(raw); need(type(e) is dict and set(e)=={'body','signature'} and type(e['body']) is dict)
        sig = hx(e['signature'],64)
        if key is None:
            return U, e['body']  # may inspect structure; never trust claims
        Ed25519PublicKey.from_public_bytes(hx(key,32)).verify(sig, frame(label,canonical(e['body'])))
        return V, e['body']
    except Limit:
        return U, None
    except (ValueError, TypeError, InvalidSignature, KeyError, UnicodeError):
        return I, None


def bound(lo, hi, end):
    """Strict-before an independently selected boundary. None = unknown, 'none' = no cutoff in snapshot."""
    if hi is None:
        return U
    if end == 'none':
        return V
    if end is None or hi >= end:
        return U
    return V


def current(end, at):
    return V if end == 'none' or type(end) is int and at < end else U


def row(alg, name, data):
    return [name, digest(alg,frame('object',name.encode('ascii'),data))]


def merkle(alg, rows):
    if not rows:
        return digest(alg,b'')
    if len(rows)==1:
        return digest(alg,b'\0'+canonical(rows[0]))
    k=1 << ((len(rows)-1).bit_length()-1)
    return digest(alg,b'\1'+bytes.fromhex(merkle(alg,rows[:k]))+bytes.fromhex(merkle(alg,rows[k:])))


def context(raw, pin):
    """Caller pin must be obtained outside the pack. No self-selected trust."""
    if raw is None or pin is None:
        return U, None
    try:
        hx(pin,64)
        need(digest('sha512',raw)==pin)
        c=decode(raw,MAX_PACK)
        need(set(c)=={'contract','claim','root','terminals','original_ids','asof','cutover','policies','keys','observer','hashes'})
        need(c['contract']==CONTRACT and ID.fullmatch(c['claim']) is not None)
        hx(c['root'],64)
        need(type(c['terminals']) is list and len(set(c['terminals']))==len(c['terminals']))
        if not 1<=len(c['terminals'])<=MAX_TERMINALS: raise Limit('terminal limit')
        for x in c['terminals']: hx(x,64)
        ids=c['original_ids']; need(type(ids) is list and ids==sorted(set(ids)) and all(ID.fullmatch(x) for x in ids))
        if not 1<=len(ids)<=MAX_ORIGINALS: raise Limit('original limit')
        at=tick(c['asof']); cut=tick(c['cutover']); need(cut<=at)
        need(set(c['policies'])=={'v1','v2'} and set(c['hashes'])==set(ALGS))
        need(type(c['keys']) is dict and len(c['keys'])<=32)
        pubs=[]
        for name,k in c['keys'].items():
            need(ID.fullmatch(name) is not None and set(k)=={'public','role','loss'})
            if k['public'] is not None: pubs.append(hx(k['public'],32))
            need(k['role'] in ('producer','holder')); cutoff(k['loss'])
        obs=c['observer']; need(set(obs)=={'public','loss'})
        if obs['public'] is not None:
            op=hx(obs['public'],32); need(op not in pubs)
        need(len(pubs)==len(set(pubs)))
        cutoff(obs['loss'])
        for a in c['hashes'].values(): cutoff(a)
        # The caller pin, policy digests and node IDs depend on SHA-512.
        if current(cutoff(c['hashes']['sha512']),at)!=V: return U,None
        for version, rules in c['policies'].items():
            need(set(rules)=={'initial','proof','hash-tree'} and all(type(v) is list and v==sorted(set(v)) and all(a in ALGS for a in v) for v in rules.values()))
        return V,c
    except Limit: return U,None
    except (ValueError,TypeError,KeyError,AttributeError): return I,None


def evaluate(pack_raw, ctx_raw, pin):
    cs,c=context(ctx_raw,pin)
    out={'contract':CONTRACT,'context':cs,'pack':U,'root':U,'routes':{},'closed_candidate_set':U,'historical_claim':U,'external_time':'NOT_ASSESSED'}
    if c is None: return out
    try:
        p=decode(pack_raw,MAX_PACK); need(set(p)=={'nodes','observations','originals'})
        for k in p: need(type(p[k]) is dict)
        if max(len(p['nodes']),len(p['observations']))>MAX_NODES or len(p['originals'])>MAX_ORIGINALS: raise Limit('inventory limit')
        for k in (*p['nodes'],*p['observations']): hx(k,64)
        need(set(p['originals'])<=set(c['original_ids']))
        nodes={k:hx(v) for k,v in p['nodes'].items()}; obs={k:hx(v) for k,v in p['observations'].items()}
        originals={k:hx(v) for k,v in p['originals'].items()}
        if any(len(b)>MAX_RECORD for b in (*nodes.values(),*obs.values(),*originals.values())): raise Limit('object limit')
        out['pack']=V
    except Limit as e:
        out['reason']=str(e);return out
    except (ValueError,TypeError,KeyError,AttributeError):
        out['pack']=I;return out  # malformed input, not proof of original corruption
    asof=tick(c['asof']); cut=tick(c['cutover']); root_id=c['root']; evaluated={}
    # Node checks do not accept producer-claimed timing or keys from the pack.
    def inspect(n):
        if n in evaluated:return evaluated[n]
        raw=nodes.get(n); rr={'identity':U,'signature':U,'statement':U,'observer':U,'policy':U,'key_time':U,'hash_time':U,'manifest':U}
        b=None; interval=None; key=None
        if raw is None:
            evaluated[n]=(rr,None,None,None);return evaluated[n]
        rr['identity']=V if identity(raw)==n else I
        pre,body=verify_signed(raw,None,'statement')
        if pre==U and body is None:
            evaluated[n]=(rr,None,None,None);return evaluated[n]
        try:
            need(body is not None and set(body)=={'contract','claim','kind','generation','parents','hash','key','version','policy_digest','manifest','root','serial'})
            b=body; need(b['contract']==CONTRACT and b['claim']==c['claim'] and b['kind'] in ('initial','proof','hash-tree') and b['hash'] in ALGS and b['version'] in c['policies'])
            need(ID.fullmatch(b['serial']) is not None)
            g=tick(b['generation']); parents=b['parents']
            need(type(parents) is list and parents==sorted(set(parents)))
            if len(parents)>MAX_PARENTS: raise Limit('parent limit')
            for parent in parents: hx(parent,64)
            need((not parents)==(b['kind']=='initial') and (g==0)==(b['kind']=='initial'))
            need(ID.fullmatch(b['key']) is not None)
            m=b['manifest'];need(type(m) is list)
            if len(m)>2*MAX_NODES+MAX_ORIGINALS:raise Limit('manifest row limit')
            names=[]
            for a in m:
                need(type(a) is list and len(a)==2 and type(a[0]) is str);name,h=a;hx(h,ALGS[b['hash']]);names.append(name)
                typ,sep,ref=name.partition('/');need(sep=='/' and typ in ('original','node','observation'))
                if typ=='original':need(ref in c['original_ids'])
                else:hx(ref,64)
            need(names==sorted(set(names)) and merkle(b['hash'],m)==b['root'])
            rr['statement']=V
            key=c['keys'].get(b['key']); rr['signature'],_=verify_signed(raw,None if key is None else key['public'],'statement')
            if key is not None and key['role']!=('producer' if b['kind']=='initial' else 'holder'):rr['statement']=I
            rules=c['policies'][b['version']]
            if b['policy_digest']!=digest('sha512',canonical(rules)) or b['hash'] not in rules[b['kind']]:rr['policy']=I
            observed,ob=verify_signed(obs.get(n),c['observer']['public'],'observation'); rr['observer']=observed
            if observed==V:
                need(set(ob)=={'contract','claim','node','lo','hi'} and ob['contract']==CONTRACT and ob['claim']==c['claim'] and ob['node']==n)
                lo=None if ob['lo'] is None else tick(ob['lo']); hi=None if ob['hi'] is None else tick(ob['hi'])
                if (hi is not None and hi>asof) or (lo is not None and lo>asof) or (lo is not None and hi is not None and lo>hi):rr['observer']=I
                elif current(cutoff(c['observer']['loss']),asof)!=V:rr['observer']=U
                else:
                    interval=(lo,hi)
                    selected='v1' if hi is not None and hi<cut else 'v2' if lo is not None and lo>=cut else None
                    rr['policy']=combine(rr['policy'] if rr['policy']==I else V,U if selected is None else V if selected==b['version'] else I)
                    rr['key_time']=U if key is None else bound(lo,hi,cutoff(key['loss']))
                    rr['hash_time']=bound(lo,hi,cutoff(c['hashes'][b['hash']]))
            checks=[]
            for name,h in m:
                t,_,ref=name.partition('/'); source={'original':originals,'node':nodes,'observation':obs}[t]; data=source.get(ref)
                checks.append(U if data is None else V if row(b['hash'],name,data)[1]==h else I)
            rr['manifest']=combine(*checks) if checks else U
        except Limit:rr['statement']=U;b=None
        except (ValueError,TypeError,KeyError,AttributeError,IndexError):rr['statement']=I;b=None
        evaluated[n]=(rr,b,interval,key);return evaluated[n]
    def walk(terminal):
        """Evaluate an AND ancestry closure, not exponentially many paths.

        OR is applied only across caller-selected candidate terminals.
        Each supplied ID is inspected once and each reachable edge is checked.
        The number of missing IDs is bounded by the node and parent limits.
        """
        state={}; closure={}; depths={}; order=[]; reasons=[]; checks={}
        def visit(n):
            if state.get(n)==1:
                checks['topology/cycle']=I
                if 'cycle' not in reasons: reasons.append('cycle')
                return set(), None, False
            if state.get(n)==2:
                return closure[n]
            state[n]=1
            rr,b,interval,key=inspect(n)
            checks.update({f'{n}/{k}':v for k,v in rr.items()})
            if b is None:
                checks[f'{n}/topology']=combine(rr['identity'],rr['statement'],U)
                parents=[]; ancestors=set(); depth=None; complete=False
            else:
                parents=b['parents']; ancestors=set(); parent_depths=[]; complete=True
                for parent in parents:
                    anc,d,ok=visit(parent)
                    ancestors.update(anc); ancestors.add(parent)
                    parent_depths.append(d); complete=complete and ok
                if not parents:
                    depth=1
                    checks[f'{n}/topology']=V if n==root_id else I
                    complete=n==root_id
                else:
                    if all(d is not None for d in parent_depths):
                        depth=1+max(parent_depths)
                    else: depth=None
                    checks[f'{n}/topology']=V if complete else U
                if depth is not None and depth>MAX_DEPTH:
                    checks[f'{n}/depth']=U
                    if 'depth limit' not in reasons: reasons.append('depth limit')
                actual={x[0] for x in b['manifest']}
                required=None
                if b['kind']=='initial':
                    required={'original/'+x for x in c['original_ids']}
                elif b['kind']=='proof':
                    required={k+'/'+x for x in parents for k in ('node','observation')}
                elif complete:
                    required={'original/'+x for x in c['original_ids']}|{k+'/'+x for x in ancestors for k in ('node','observation')}
                checks[f'{n}/scope']=U if required is None else I if not actual<=required else V if actual==required else U
                if parents:
                    prior=[(parent,inspect(parent)) for parent in parents]
                    known=[pb for _,(_,pb,_,_) in prior if pb is not None]
                    checks[f'{n}/generation']=U if len(known)!=len(parents) else V if tick(b['generation'])==1+max(tick(pb['generation']) for pb in known) else I
                    if b['kind']=='proof':
                        rule=I if any(b['hash']!=pb['hash'] for pb in known) else V if len(known)==len(parents) else U
                    else:
                        # A mixed SHA-256/SHA-512 join is an upgrade only if
                        # at least one immediate predecessor still uses SHA-256.
                        rule=I if b['hash']!='sha512' else U if len(known)!=len(parents) else V if any(pb['hash']=='sha256' for pb in known) else I
                    checks[f'{n}/transition']=rule
                    for parent,(_,pb,pi,pk) in prior:
                        edge=f'{parent}->{n}/edge'
                        if pb is None or interval is None:
                            checks[edge]=U;continue
                        lo,hi=interval
                        checks[edge]=combine(U if pk is None else bound(lo,hi,cutoff(pk['loss'])),bound(lo,hi,cutoff(c['hashes'][pb['hash']])))
                        if pi is not None and pi[0] is not None and hi is not None and hi<pi[0]:
                            checks[edge]=I
            closure[n]=(ancestors,depth,complete);state[n]=2;order.append(n)
            return closure[n]
        _,depth,_=visit(terminal)
        last=inspect(terminal)
        checks['terminal']=U if last[1] is None or last[3] is None else combine(current(cutoff(last[3]['loss']),asof),current(cutoff(c['hashes'][last[1]['hash']]),asof),current(cutoff(c['observer']['loss']),asof))
        return {'result':combine(*checks.values()),'ancestry':order,'depth':depth,'checks':checks,'reasons':reasons}
    # Original-data checks are a global claim about the explicitly pinned root, not every submitted fork.
    rr,b,_,_=inspect(root_id)
    rs=U if b is None else I if b['kind']!='initial' or b['parents']!=[] or not {x[0] for x in b['manifest']}<={'original/'+x for x in c['original_ids']} else V if {x[0] for x in b['manifest']}=={'original/'+x for x in c['original_ids']} else U
    out['root']=combine(*rr.values(),rs)
    out['routes']={n:walk(n) for n in c['terminals']}
    vals=[r['result'] for r in out['routes'].values()]
    out['closed_candidate_set']=V if V in vals else I if all(x==I for x in vals) else U
    # An all-invalid *selected* route set is not proof that no other preservation route exists.
    out['historical_claim']=I if out['root']==I else V if out['root']==V and V in vals else U
    out['selected_route']=next((n for n,r in out['routes'].items() if r['result']==V),None)
    out['unassessed_nodes']=sorted(set(nodes)-set(evaluated))
    out['new_hash_tree_diagnostic']={a:'ACCEPTED' if a in c['policies']['v2']['hash-tree'] and current(cutoff(c['hashes'][a]),asof)==V else 'NOT_ACCEPTED' for a in ALGS}
    return out


def main():
    p=argparse.ArgumentParser();p.add_argument('pack',type=Path);p.add_argument('--context',type=Path,required=True);p.add_argument('--context-pin',required=True);a=p.parse_args()
    if a.pack.stat().st_size>MAX_PACK or a.context.stat().st_size>MAX_PACK:
        print(json.dumps({'historical_claim':U,'reason':'file size limit'}));return 1
    r=evaluate(a.pack.read_bytes(),a.context.read_bytes(),a.context_pin)
    print(json.dumps(r,indent=2));return 0 if r['historical_claim']==V else 1


if __name__=='__main__':raise SystemExit(main())
