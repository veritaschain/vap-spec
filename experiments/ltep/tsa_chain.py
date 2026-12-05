"""LTEP-TSA-LAB-v0: local RFC 3161 responses; bounded first-party experiment."""
import argparse
import base64
import hashlib
import json
import os
from pathlib import Path
import re
import struct
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from crosscheck import canonical, frame, tree, digest, check_envelope, load_canonical

OID = '1.3.6.1.4.1.32473.1'  # RFC 5612 documentation enterprise number
ALGS = ('sha256', 'sha256', 'sha512')
ISSUERS = ('a', 'b', 'b')
KINDS = ('initial', 'proof-renewal', 'hash-tree-renewal')
ORIGINALS = [b'event-1 original bytes', bytes.fromhex('00112233445566778899aabbccddeeff'), b'event-3 original bytes']
V, I, U = 'VALID', 'INVALID', 'INDETERMINATE'
B64 = lambda b: base64.b64encode(b).decode('ascii')
UN = lambda s: base64.b64decode(s, validate=True)


def openssl(cwd, *args, ok=True, env=None):
    p = subprocess.run(['openssl', *map(str, args)], cwd=cwd, capture_output=True,
                       env=env, timeout=20)
    if ok and p.returncode:
        raise RuntimeError(f'openssl {args[:2]}: {p.stderr.decode(errors="replace")}')
    return p


def issuer(d, name):
    d.mkdir()
    openssl(d, 'req', '-x509', '-newkey', 'rsa:2048', '-nodes', '-days', '3650',
            '-subj', f'/CN=LTEP laboratory {name} root', '-keyout', 'ca.key', '-out', 'ca.pem',
            '-addext', 'basicConstraints=critical,CA:TRUE,pathlen:0',
            '-addext', 'keyUsage=critical,keyCertSign,cRLSign', '-addext', 'subjectKeyIdentifier=hash')
    openssl(d, 'req', '-new', '-newkey', 'rsa:2048', '-nodes', '-subj', f'/CN=LTEP laboratory {name} TSA',
            '-keyout', 'tsa.key', '-out', 'tsa.csr')
    (d/'ext.cnf').write_text('basicConstraints=critical,CA:FALSE\nkeyUsage=critical,digitalSignature\n'
                             'extendedKeyUsage=critical,timeStamping\nsubjectKeyIdentifier=hash\n'
                             'authorityKeyIdentifier=keyid,issuer\n')
    openssl(d, 'x509', '-req', '-in', 'tsa.csr', '-CA', 'ca.pem', '-CAkey', 'ca.key',
            '-CAcreateserial', '-days', '365', '-sha256', '-extfile', 'ext.cnf', '-out', 'tsa.pem')
    (d/'serial').write_text('01\n')
    (d/'tsa.cnf').write_text('[tsa]\ndefault_tsa=lab\n[lab]\nserial=serial\nsigner_cert=tsa.pem\n'
                             'signer_key=tsa.key\nsigner_digest=sha256\ndefault_policy='+OID+'\n'
                             'digests=sha256,sha384,sha512\nordering=no\ntsa_name=yes\n'
                             'ess_cert_id_chain=no\ness_cert_id_alg=sha256\n')


def issue(d, data, alg):
    (d/'input.bin').write_bytes(data)
    openssl(d, 'ts', '-query', '-data', 'input.bin', '-'+alg, '-tspolicy', OID, '-cert', '-out', 'q.tsq')
    openssl(d, 'ts', '-reply', '-config', 'tsa.cnf', '-queryfile', 'q.tsq', '-out', 'r.tsr')
    return {'data': B64(data), 'query': B64((d/'q.tsq').read_bytes()), 'response': B64((d/'r.tsr').read_bytes())}


def check_tsa(s, alg, ca, evaluation_time, query=None, data=None):
    """Verify DER against both query (nonce/policy) and actual data; pin lab root."""
    if any(k not in s or s[k] is None for k in ('data', 'query', 'response')):
        return U
    with tempfile.TemporaryDirectory() as tmp:
        d = Path(tmp); (d/'empty').mkdir(); (d/'ca.pem').write_bytes(ca.read_bytes())
        (d/'q').write_bytes(UN(s['query']) if query is None else query)
        (d/'r').write_bytes(UN(s['response'])); (d/'data').write_bytes(UN(s['data']) if data is None else data)
        # Explicit root and empty CA directory; override ambient certificate paths.
        env = dict(os.environ, LC_ALL='C', SSL_CERT_FILE=str(d/'ca.pem'), SSL_CERT_DIR=str(d/'empty'))
        q = openssl(d, 'ts', '-query', '-in', 'q', '-text', ok=False, env=env)
        r = openssl(d, 'ts', '-reply', '-in', 'r', '-text', ok=False, env=env)
        if q.returncode or r.returncode:
            return I
        qt, rt = q.stdout.decode('ascii'), r.stdout.decode('ascii')
        if not all(f'Hash Algorithm: {alg}\n' in x and f'Policy OID: {OID}\n' in x and
                   re.search(r'^Nonce: 0x[0-9A-Fa-f]+$', x, re.M) for x in (qt, rt)):
            return I
        if 'Status: Granted.\n' not in rt or 'Certificate required: yes\n' not in qt:
            return I
        try:
            if token_epoch(rt)>evaluation_time:
                return I
        except (ValueError, AttributeError):
            return I
        for flag, filename in (('-queryfile','q'), ('-data','data')):
            result = openssl(d, 'ts', '-verify', '-CAfile','ca.pem','-CApath','empty','-attime',str(evaluation_time),
                             flag, filename, '-in','r', ok=False, env=env)
            if result.returncode or b'Verification: OK' not in result.stdout:
                return I
        return V


def token_epoch(text):
    value = re.search(r'^Time stamp: (.+)$', text, re.M).group(1)
    return int(datetime.strptime(value, '%b %d %H:%M:%S %Y GMT').replace(tzinfo=timezone.utc).timestamp())


def response_epoch(s):
    with tempfile.TemporaryDirectory() as tmp:
        d = Path(tmp); (d/'r').write_bytes(UN(s['response']))
        text = openssl(d, 'ts', '-reply', '-in', 'r', '-text', env=dict(os.environ, LC_ALL='C')).stdout.decode('ascii')
        return token_epoch(text)


def unpack(label, data):
    prefix = ('LTEP-LAB-v0\0'+label+'\0').encode('ascii')
    assert data.startswith(prefix)
    i = len(prefix); n = struct.unpack_from('>I', data, i)[0]; i += 4
    assert n <= 32
    parts = []
    for _ in range(n):
        size = struct.unpack_from('>I', data, i)[0]; i += 4
        assert size <= len(data)-i
        parts.append(data[i:i+size]); i += size
    assert i == len(data)
    return parts


def initial(sample, originals):
    b = check_envelope(sample, 'batch', ['producer','witness'])
    policy = bytes.fromhex(sample['policy_hex']); leaves = [bytes.fromhex(h) for h in sample['leaf_inputs_hex']]
    assert len(originals) == len(leaves) == int(b['count']) == 3
    assert tree('sha256', leaves).hex() == b['root'] == sample['original_root']
    assert policy==canonical({'id':'lab-policy','version':'1','required':['producer','witness'],'target':'lab-anchor'})
    assert b['policy_digest'] == digest('sha512', policy).hex() and b['first']=='1' and b['last']=='3'
    pub = Ed25519PrivateKey.from_private_bytes(bytes([1])*32).public_key()
    for i, (leaf, original) in enumerate(zip(leaves, originals),1):
        st, sig = unpack('event-leaf', leaf)
        e, z = json.loads(st), json.loads(sig)
        assert canonical(e)==st and canonical(z)==sig and e['id']==str(i)
        assert e['event_hash_algo']=='sha256' and e['event_hash']==digest('sha256',original).hex()
        assert e['policy_digest']==b['policy_digest'] and len(e['slots'])==1
        assert e['slots'][0]=={'id':'producer','role':'producer','algorithm':'ed25519',
                               'construction':'lab-direct-v0','key_digest_rule':'sha256-raw-ed25519',
                               'key_digest':digest('sha256',pub.public_bytes_raw()).hex()}
        assert z['id']=='producer'
        pub.verify(bytes.fromhex(z['signature']),frame('sign',st,canonical(e['slots'][0])))
    data = frame('commit', bytes.fromhex(sample['batch_statement_hex']),
                 *(bytes.fromhex(x) for x in sample['batch_signature_entries_hex']))
    assert digest('sha256',data).hex()==sample['batch_commitment']
    return data, policy, leaves


def scope(stage):
    ids = ['policy','tsa-policy','trust/a','trust/b']+[f'g{i}/{k}' for i in range(stage) for k in ('data','query','response')]
    if stage==2:
        ids += [f'{k}/{i}' for k in ('original','leaf') for i in range(1,4)]
    return sorted(ids)


def objects(sample, originals, stages, trust):
    o = {'policy':bytes.fromhex(sample['policy_hex']),
         'tsa-policy':canonical({'contract':'LTEP-TSA-LAB-v0','hashes':list(ALGS),'issuers':list(ISSUERS),'oid':OID}),
         **{f'trust/{n}':(trust/f'{n}.pem').read_bytes() for n in ('a','b')}}
    o.update({f'original/{i}':b for i,b in enumerate(originals,1)})
    o.update({f'leaf/{i}':bytes.fromhex(h) for i,h in enumerate(sample['leaf_inputs_hex'],1)})
    for i,s in enumerate(stages):
        o.update({f'g{i}/{k}':UN(v) for k,v in s.items() if v is not None})
    return o


def rows(stage, objs, ids):
    return [{'id':k,'digest':digest(ALGS[stage],frame('tsa-object-v1',k.encode(),objs[k])).hex()}
            for k in sorted(ids)]


def statement(stage, objs, ids, previous):
    m = rows(stage, objs, ids)
    return {'contract':'LTEP-TSA-LAB-v0','generation':str(stage),'kind':KINDS[stage],
            'hash':ALGS[stage],'issuer':ISSUERS[stage], 'tsa_policy':OID, 'role':'holder',
            'previous':digest(ALGS[stage-1],previous).hex(), 'previous_hash':ALGS[stage-1],
            'manifest':m,'root':tree(ALGS[stage],[canonical(x) for x in m]).hex()}


def signed(stmt):
    st = canonical(stmt); k = Ed25519PrivateKey.from_private_bytes(bytes([3])*32)
    return frame('tsa-renewal-v1',st,k.sign(frame('tsa-holder-v1',st)))


def bind(stage, data, objs, previous):
    """Fixture-only semantic check. Missing required material does not mask a mismatch."""
    st, sig = unpack('tsa-renewal-v1',data); s = json.loads(st)
    try:
        Ed25519PrivateKey.from_private_bytes(bytes([3])*32).public_key().verify(sig,frame('tsa-holder-v1',st))
    except Exception:
        return I
    ids = [x['id'] for x in s['manifest']]; required = scope(stage)
    if ids!=sorted(set(ids)) or not set(ids)<=set(required) or canonical(s)!=st:
        return I
    if s['root']!=tree(ALGS[stage],[canonical(x) for x in s['manifest']]).hex():
        return I
    # Check all header fields and predecessor under locally selected stage rule.
    header = {k:v for k,v in s.items() if k not in ('manifest','root')}
    expected = {k:v for k,v in statement(stage,{},[],previous).items() if k not in ('manifest','root')}
    if header!=expected:
        return I
    missing = ids!=required
    for row in s['manifest']:
        if row['id'] not in objs:
            missing = True
        elif row!=rows(stage,objs,[row['id']])[0]:
            return I
    return U if missing else V


def combine(*checks):
    return I if I in checks else U if U in checks else V


def verify_pack(pack, trust, epoch):
    sample=pack['sample']; originals=[UN(x) for x in pack['originals']]; stages=pack['stages']
    data, _, _ = initial(sample, originals)
    assert len(stages)==3 and UN(stages[0]['data'])==data
    result={}
    for i,s in enumerate(stages):
        result[f'g{i}_tsa']=check_tsa(s,ALGS[i],trust/f'{ISSUERS[i]}.pem',epoch)
        if i:
            result[f'g{i}_binding']=bind(i,UN(s['data']),objects(sample,originals,stages[:i],trust),UN(stages[i-1]['data']))
    if all(result[f'g{i}_tsa']==V for i in range(3)):
        times=[response_epoch(s) for s in stages]
        result['local_time_order']=V if times==sorted(times) else I
    else:
        result['local_time_order']=U
    return result


def generate(out, lab):
    out.mkdir(parents=True,exist_ok=False); trust=out/'trust'; trust.mkdir()
    sample=json.loads(subprocess.check_output(['node',str(lab/'run.mjs')],timeout=20))
    base,_,_=initial(sample,ORIGINALS); stages=[]
    with tempfile.TemporaryDirectory(prefix='ltep-local-tsa-') as tmp:
        dirs={n:Path(tmp)/n for n in ('a','b')}
        for n,d in dirs.items():
            issuer(d,n); (trust/f'{n}.pem').write_bytes((d/'ca.pem').read_bytes())
        stages.append(issue(dirs['a'],base,ALGS[0]))
        for i in (1,2):
            o=objects(sample,ORIGINALS,stages,trust)
            stages.append(issue(dirs[ISSUERS[i]],signed(statement(i,o,scope(i),UN(stages[-1]['data']))),ALGS[i]))
        allobj=objects(sample,ORIGINALS,stages[:2],trust); g1obj=objects(sample,ORIGINALS,stages[:1],trust); prev=UN(stages[1]['data']); g2=UN(stages[2]['data'])
        newq=issue(dirs['a'],base,'sha256')
        partids=[k for k in scope(2) if not k.startswith('original/')]
        part=issue(dirs['b'],signed(statement(2,allobj,partids,prev)),'sha512')
        wrong=statement(2,allobj,scope(2),prev); wrong['previous']='00'*32
        bad=issue(dirs['b'],signed(wrong),'sha512')
        # Capture a single evaluation epoch only after issuing every test token.
        # Otherwise a valid negative-control token may cross a one-second boundary.
        epoch=int(datetime.now(timezone.utc).timestamp())
        def tsa(i,s=None,**kw):
            return check_tsa(stages[i] if s is None else s,ALGS[i],trust/f'{ISSUERS[i]}.pem',epoch,**kw)
        results={}
        results['T01-initial-tsa']=tsa(0)
        results['T02-proof-renewal']=combine(tsa(1),bind(1,UN(stages[1]['data']),g1obj,base))
        results['T03-hash-tree-renewal']=combine(tsa(2),bind(2,g2,allobj,prev))
        results['T04-wrong-imprint']=tsa(0,data=base+b'changed')
        results['T05-other-nonce']=tsa(0,query=UN(newq['query']))
        results['T06-wrong-root']=check_tsa(stages[0],'sha256',trust/'b.pem',epoch)
        results['T07-altered-prior-response']=bind(1,UN(stages[1]['data']),dict(g1obj,**{'g0/response':UN(newq['response'])}),base)
        results['T08-missing-prior-response']=bind(1,UN(stages[1]['data']),{k:v for k,v in g1obj.items() if k!='g0/response'},base)
        altered=dict(allobj,**{'original/2':b'different opaque bytes'})
        results['T09-altered-original']=bind(2,g2,altered,prev)
        results['T10-missing-original']=bind(2,g2,{k:v for k,v in allobj.items() if k!='original/2'},prev)
        results['T11-digest-only-new-token']=combine(tsa(2,part),bind(2,UN(part['data']),allobj,prev))
        results['T12-signed-wrong-predecessor']=combine(tsa(2,bad),bind(2,UN(bad['data']),allobj,prev))
        results['T13-malformed-der']=tsa(0,dict(stages[0],response=B64(b'not DER')))
        results['T14-substituted-response']=tsa(2,dict(stages[2],response=stages[1]['response']))
        results['T15-missing-token']=tsa(2,dict(stages[2],response=None))
        results['T16-missing-token-and-mismatch']=combine(results['T15-missing-token'],bind(2,g2,altered,prev))
        results['T17-policy-hash-mismatch']=check_tsa(stages[0],'sha512',trust/'a.pem',epoch)
        results['T18-changed-intermediate-proof']=bind(2,g2,dict(allobj,**{'g1/response':UN(newq['response'])}),prev)
        expected=[V,V,V,I,I,I,I,U,I,U,U,I,I,I,U,I,I,I]
        assert list(results.values())==expected,results
        assert tsa(2,part)==V and tsa(2,bad)==V  # token alone does not validate manifest semantics
        used=('policy_hex','batch_statement_hex','batch_signature_entries_hex','batch_commitment','leaf_inputs_hex','original_root')
        pack={'sample':{k:sample[k] for k in used},'originals':[B64(x) for x in ORIGINALS],'stages':stages}
        (out/'pack.json').write_text(json.dumps(pack,sort_keys=True,indent=2)+'\n')
        # No private key is retained or exported. Preserve original public response bytes.
        report={'contract':'LTEP-TSA-LAB-v0','evaluation_epoch':epoch,'results':results,
                'openssl':openssl(out,'version').stdout.decode().strip(), 'python':sys.version.split()[0],
                'stages':[{'generation':i,'kind':KINDS[i],'imprint_algorithm':ALGS[i],'issuer':ISSUERS[i],
                           'imprint':digest(ALGS[i],UN(s['data'])).hex(),
                           'gen_time_utc':datetime.fromtimestamp(response_epoch(s),timezone.utc).isoformat(),
                           'response_sha256':hashlib.sha256(UN(s['response'])).hexdigest()} for i,s in enumerate(stages)]}
        (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    # Recheck after issuer directories and private keys have been removed.
    result=verify_pack(pack,trust,epoch)
    assert set(result.values())=={V},result
    print(json.dumps({'offline':result,**report},indent=2))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('lab uses assertions; do not run with -O')
    parser=argparse.ArgumentParser(); sub=parser.add_subparsers(dest='cmd',required=True)
    g=sub.add_parser('generate'); g.add_argument('out',type=Path)
    v=sub.add_parser('verify'); v.add_argument('pack',type=Path); v.add_argument('trust',type=Path); v.add_argument('--attime',type=int,required=True)
    a=parser.parse_args()
    if a.cmd=='generate':
        generate(a.out.resolve(),Path(__file__).resolve().parent)
    else:
        result=verify_pack(json.loads(a.pack.read_text()),a.trust.resolve(),a.attime)
        print(json.dumps(result,indent=2)); sys.exit(0 if set(result.values())=={V} else 1)
