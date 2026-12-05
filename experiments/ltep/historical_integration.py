#!/usr/bin/env python3
"""Fixed G0-G3 historical continuity lab; not a production PKIX verifier."""
import argparse
import copy
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import time
from datetime import datetime, timezone

from cryptography import x509
from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey, Ed25519PublicKey
import tsa_chain as ts
import integrated_chain as ic
import historical_policy as hp
from pq_scitt import Lab, ALGS, V, I, U, need

CONTRACT = 'LTEP-HISTORY-INTEGRATED-LAB-v0'
ISSUERS = ('a', 'b', 'b', 'c')
HASHES = ('sha256', 'sha256', 'sha512', 'sha512')
DAY = 86400
H = lambda b: hashlib.sha512(b).hexdigest()
J = lambda x: json.dumps(x, sort_keys=True, separators=(',', ':'), ensure_ascii=True).encode('ascii')
UTC = lambda n: datetime.fromtimestamp(n, timezone.utc)
EPOCH = lambda t: int(t.timestamp())


def read(p, max_size=1048576):
    if not p.is_file():
        return None
    need(p.stat().st_size <= max_size)
    return p.read_bytes()


def obj(b):
    def pairs(items):
        d = {}
        for k, v in items:
            need(k not in d)
            d[k] = v
        return d
    return json.loads(b, object_pairs_hook=pairs, parse_constant=lambda _: need(False))


def signed(key, label, body):
    raw = J(body)
    return J({'body': body, 'signature': key.sign(ts.frame(label, raw)).hex()})


def authenticate(raw, key, label, pin=None):
    if raw is None:
        return U, None
    if pin is not None and H(raw) != pin:
        return I, None
    if key is None:
        return U, None
    try:
        s = obj(raw); need(set(s) == {'body', 'signature'})
        Ed25519PublicKey.from_public_bytes(key).verify(bytes.fromhex(s['signature']), ts.frame(label, J(s['body'])))
        return V, s['body']
    except (ValueError, TypeError, KeyError, InvalidSignature):
        return I, None


def epoch(s):
    return ts.response_epoch(s)


def proof_bytes(s):
    return ts.frame('history-proof-v0', *(ts.UN(s[k]) for k in ('data', 'query', 'response')))


def pin_cert(der):
    return H(der)


def cert_der(cert):
    return cert.public_bytes(serialization.Encoding.DER)


def crl_bytes(ca, key, first, last, serial=None, invalidity=None, revocation=None):
    b = x509.CertificateRevocationListBuilder().issuer_name(ca.subject).last_update(UTC(first)).next_update(UTC(last))
    if serial is not None:
        r = (x509.RevokedCertificateBuilder().serial_number(serial).revocation_date(UTC(revocation))
             .add_extension(x509.CRLReason(x509.ReasonFlags.key_compromise), False)
             .add_extension(x509.InvalidityDate(UTC(invalidity)), False).build())
        b = b.add_revoked_certificate(r)
    return b.sign(key, None if isinstance(key, Ed25519PrivateKey) else hashes.SHA256()).public_bytes(serialization.Encoding.PEM)


def make_crls(dirs, trust, start, final, asof):
    """Signed by the actual TSA CAs. All status dates are simulated lab facts."""
    pins = {}
    for r, d in dirs.items():
        ca = x509.load_pem_x509_certificate((d/'ca.pem').read_bytes())
        signer = x509.load_pem_x509_certificate((d/'tsa.pem').read_bytes())
        key = serialization.load_pem_private_key((d/'ca.key').read_bytes(), None)
        before = crl_bytes(ca, key, start-DAY, final+DAY)
        if r in ('a', 'b'):
            loss = final + 2*DAY
            later = crl_bytes(ca, key, final+3*DAY, asof+DAY, signer.serial_number, loss, final+3*DAY)
        else:
            later = crl_bytes(ca, key, asof-DAY, asof+DAY)
        for suffix, data in [('historical.crl.pem', before), ('latest.crl.pem', later)]:
            (trust/(r+'.'+suffix)).write_bytes(data)
        pins[r] = {'root': H((trust/(r+'.pem')).read_bytes()), 'signer': pin_cert(cert_der(signer)),
                   'historical_crl': H(before), 'latest_crl': H(later)}
    return pins


def token_cert(stage, expected, temp):
    """Extract the single directly issued lab TSA leaf; ts -verify checks its CMS signature."""
    (temp/'response.der').write_bytes(ts.UN(stage['response']))
    tok = ts.openssl(temp, 'ts', '-reply', '-in', 'response.der', '-token_out', '-out', 'token.der', ok=False)
    need(tok.returncode == 0)
    # Extract certificates using OpenSSL's PKCS#7 parser. The earlier token_out
    # representation triggered a BER fallback warning in cryptography 46.0.4.
    ts.openssl(temp, 'pkcs7', '-inform','DER','-in','token.der','-print_certs','-quiet','-out','certs.pem')
    certs = x509.load_pem_x509_certificates((temp/'certs.pem').read_bytes())
    need(len(certs) == 1 and pin_cert(cert_der(certs[0])) == expected)
    return certs[0]


def status(crl_raw, expected_digest, ca, signer, at):
    if crl_raw is None:
        return U, None
    try:
        need(H(crl_raw) == expected_digest)
        crl = x509.load_pem_x509_crl(crl_raw)
        need(crl.issuer == ca.subject and crl.is_signature_valid(ca.public_key()))
        if not EPOCH(crl.last_update_utc) <= at < EPOCH(crl.next_update_utc):
            return U, None
        entry = crl.get_revoked_certificate_by_serial_number(signer.serial_number)
        if entry is None:
            return V, {'loss': None, 'revoked': False}
        reason = entry.extensions.get_extension_for_class(x509.CRLReason).value.reason
        if reason != x509.ReasonFlags.key_compromise:
            return U, None  # no general revocation-reason handling in the lab
        loss = EPOCH(entry.extensions.get_extension_for_class(x509.InvalidityDate).value.invalidity_date_utc)
        revoked = EPOCH(entry.revocation_date_utc)
        need(loss <= revoked <= EPOCH(crl.last_update_utc))
        return V, {'loss': loss, 'revocation': revoked, 'revoked': True}
    except x509.ExtensionNotFound:
        return U, None
    except (ValueError, TypeError, AttributeError, InvalidSignature):
        return I, None


def tsa_history(stage, issuer, alg, trust, pins, asof):
    """Actual timestamp + direct leaf path at token genTime; latest CRL separately."""
    result = {'timestamp': U, 'historical_status': U, 'latest_status': U, 'at_evaluation': U, 'path_at_evaluation': U, 'revocation_at_evaluation': U}
    if stage is None or any(stage.get(k) is None for k in ('data','query','response')):
        return result, None, None
    if pins is None or not (trust/(issuer+'.pem')).is_file():
        return result, None, None
    try:
        ca_path = trust/(issuer+'.pem')
        need(H(ca_path.read_bytes()) == pins['root'])
        ca = x509.load_pem_x509_certificate(ca_path.read_bytes())
        t = epoch(stage)
        need(t <= asof)
        with tempfile.TemporaryDirectory() as d:
            temp = Path(d); signer = token_cert(stage, pins['signer'], temp)
            result['timestamp'] = ts.check_tsa(stage, alg, ca_path.resolve(), t)
            before = read(trust/(issuer+'.historical.crl.pem'))
            latest = read(trust/(issuer+'.latest.crl.pem'))
            hist, old = status(before, pins['historical_crl'], ca, signer, t)
            if hist == V:
                (temp/'signer.pem').write_bytes(signer.public_bytes(serialization.Encoding.PEM))
                (temp/'crl.pem').write_bytes(before)
                p = ts.openssl(temp, 'verify', '-no-CAfile','-no-CApath','-no-CAstore',
                               '-CAfile',ca_path.resolve(),'-purpose','timestampsign','-attime',str(t),
                               '-crl_check','-CRLfile','crl.pem','signer.pem',ok=False)
                hist = V if p.returncode == 0 and not old['revoked'] else I
            result['historical_status'] = hist
            result['latest_status'], fact = status(latest, pins['latest_crl'], ca, signer, asof)
            # Diagnostic only: current expiry/revocation is not historical INVALID.
            current = ts.check_tsa(stage, alg, ca_path.resolve(), asof)
            result['path_at_evaluation'] = current
            if result['latest_status'] == V:
                result['revocation_at_evaluation'] = I if fact['revoked'] else V
            result['at_evaluation'] = hp.combine(current, result['revocation_at_evaluation'])
            return result, t, fact
    except (ValueError, TypeError, KeyError, IndexError, AssertionError, RuntimeError, AttributeError, subprocess.SubprocessError):
        result['timestamp'] = I
        return result, None, None


def evaluate(raw, parts, trust, prior, asof, policy_raw, policy_key, policy_pin, witness_raw, witness_key):
    checks = {'initial':U, 'g1_binding':U, 'g2_binding':U, 'coverage':U, 'prior':U, 'predecessor':U,
              'signature/ed':U, 'signature/ml':U, 'signature/slh':U, 'outer':U,'binding':U,'inclusion':U,
              'policy_context':U, 'witness_context':U, 'terminal':U, 'hash_transition':U}
    diagnostics = {}; stages = [None]*4; facts = [None]*4; times = [None]*4
    if policy_pin is None:
        policy_status, p = U, None
    else:
        policy_status, p = authenticate(policy_raw, policy_key, 'history-policy-v0', policy_pin)
    checks['policy_context'] = policy_status
    if p is not None:
        try:
            need(set(p)=={'contract','asof','prior','cutover','sha256_loss','pins','role_pins','versions','witness_key'})
            need(p['contract']==CONTRACT and p['asof']==asof and p['prior']==prior.hex())
            need(p['versions']==['v1','v1','v1','v2'] and set(p['pins'])==set(ISSUERS) and set(p['role_pins'])==set(ALGS))
            need(type(p['cutover']) is int and (p['sha256_loss'] is None or type(p['sha256_loss']) is int))
            if witness_key is not None:
                need(H(witness_key)==p['witness_key'] and witness_key!=policy_key)
        except (ValueError, TypeError, KeyError):
            checks['policy_context']=I; p=None
    try:
        o, old = ic.objects(raw,trust)
        if old is not None:
            originals=[ts.UN(v) for v in old['originals']]
            stages[:3]=old['stages']
            data,_,_=ts.initial(old['sample'],originals)
            checks['initial']=V if ts.UN(stages[0]['data'])==data and bytes.fromhex(old['sample']['batch_commitment'])==prior else I
            for i in (1,2):
                checks[f'g{i}_binding']=ts.bind(i,ts.UN(stages[i]['data']),ts.objects(old['sample'],originals,stages[:i],trust),ts.UN(stages[i-1]['data'])) if all((trust/(r+'.pem')).is_file() for r in ('a','b')) else U
    except (ValueError,TypeError,KeyError,IndexError,AssertionError,InvalidSignature,AttributeError):
        o={}; checks['original_structure']=I
    b,s,r,g = parts
    with tempfile.TemporaryDirectory() as tmp:
        l=Lab.__new__(Lab); l.root=Path(tmp); l.prior=prior
        # Never trust keys merely because they occur in the envelope or its manifest.
        l.trust={k:o['pq-key/'+k] for k in ALGS if 'pq-key/'+k in o and p is not None and H(o['pq-key/'+k])==p['role_pins'][k]}
        if p is not None and any('pq-key/'+k in o and H(o['pq-key/'+k])!=p['role_pins'][k] for k in ALGS): checks['role_pin']=I
        checks.update(ic.check_inner(l,b,o))
        checks['outer']=U if s is None or 'issuer' not in l.trust else l.cose_check('issuer',s,l.trust)
        checks['binding']=U if s is None else l.binding(s,b)
        checks['inclusion']=U if s is None else l.inclusion(s,r,l.trust)
    if all(x is not None for x in parts):
        try:
            g3=obj(g); need(set(g3)=={'query','response'})
            stages[3]={**g3,'data':ts.B64(ic.anchor_data(b,s,r))}
        except (ValueError,TypeError,KeyError): checks['g3_structure']=I
    for i in range(4):
        pin=None if p is None else p['pins'][ISSUERS[i]]
        a,t,f=tsa_history(stages[i],ISSUERS[i],HASHES[i],trust,pin,asof)
        times[i],facts[i]=t,f
        for k in ('timestamp','historical_status','latest_status'): checks[f'g{i}/{k}']=a[k]
        for k in ('at_evaluation','path_at_evaluation','revocation_at_evaluation'):
            diagnostics[f'g{i}/{k}']=a[k]
    # A policy-selected observer asserts exact proof bytes and observation interval.
    # This is local synthetic context, not a trusted clock or real independent witness.
    wstatus,w=authenticate(witness_raw,witness_key if p is not None else None,'history-witness-v0')
    checks['witness_context']=wstatus
    intervals=[None]*4; usable=[False]*4
    if w is not None:
        try:
            need(set(w)=={'contract','prior','policy_pin','observations'} and w['contract']==CONTRACT and w['prior']==prior.hex() and w['policy_pin']==policy_pin)
            obs=w['observations']; need(type(obs) is list and [x['generation'] for x in obs]==list(range(4)))
            for i,x in enumerate(obs):
                need(set(x)=={'generation','proof','lo','hi'} and all(v is None or type(v) is int for v in (x['lo'],x['hi'])))
                st=stages[i]; lo,hi=x['lo'],x['hi']; intervals[i]=(lo,hi)
                if st is None or times[i] is None:
                    checks[f'g{i}/observation']=U; continue
                if H(proof_bytes(st))!=x['proof'] or (hi is not None and (hi<times[i] or hi>asof)) or (lo is not None and hi is not None and lo>hi):
                    checks[f'g{i}/observation']=I; continue
                checks[f'g{i}/observation']=V
                usable[i]=True
        except (ValueError, TypeError, KeyError, IndexError): checks['witness_context']=I
    for i in range(4):
        checks.setdefault(f'g{i}/observation',U)
        # Reuse the H-series half-open cutover rule; times are observation times,
        # NOT lower bounds on the original event or signature creation time.
        if p is None or not usable[i]: checks[f'g{i}/policy']=U
        else:
            lo,hi=intervals[i]; c=p['cutover']
            checks[f'g{i}/policy']=hp.policy((None if lo is None else lo-c+100,None if hi is None else hi-c+100),p['versions'][i])
    for i in range(3):
        # The policy records accepted status at asof; the next protected generation
        # must be independently observed before the earlier key's earliest loss.
        f=facts[i]; bound=intervals[i+1][1] if usable[i+1] else None
        deadline=None if f is None else f['loss']
        edge=checks[['g1_binding','g2_binding','coverage'][i]]
        if i==2: edge=hp.combine(edge,checks['predecessor'],checks['prior'],checks['signature/ed'],checks['signature/ml'],checks['signature/slh'],checks['outer'],checks['binding'],checks['inclusion'])
        if f is not None and not f['revoked']:
            checks[f'edge/{i}-{i+1}']=hp.combine(edge,V if usable[i+1] else U)
        else:
            checks[f'edge/{i}-{i+1}']=hp.timely(bound,deadline,usable[i+1],edge,checks[f'g{i+1}/timestamp'])
    if p is not None:
        # G1 still depends on SHA-256; only G2 covers the original bytes under SHA-512.
        checks['hash_transition']=hp.timely(intervals[2][1] if usable[2] else None,p['sha256_loss'],usable[2],checks['g2_binding'],checks['g2/timestamp'])
    if all(t is not None for t in times): checks['local_order']=V if times==sorted(times) else I
    else: checks['local_order']=U
    terminal=facts[3]
    if terminal is not None:
        checks['terminal']=hp.combine(checks['g3/timestamp'],checks['g3/latest_status'],V if not terminal['revoked'] and diagnostics['g3/at_evaluation']==V else U)
    diagnostics['sha256_new_use']=U if p is None or p['sha256_loss'] is None else I if asof>=p['sha256_loss'] else V
    return {'checks':checks,'current_status_diagnostic':diagnostics,'status_facts':facts,'token_claimed_epochs':times,
            'overall':hp.combine(*checks.values()),'external_time':'NOT_ASSESSED'}


def material(pack, trust, prior, asof, pin):
    return dict(raw=read(pack/'prior.json'), parts=tuple(read(pack/n) for n in ic.FILES),
                trust=trust, prior=prior, asof=asof, policy_raw=read(pack/'history-policy.json'),
                policy_key=read(trust/'policy.pub'), policy_pin=pin,
                witness_raw=read(pack/'history-witness.json'), witness_key=read(trust/'observer.pub'))


def generate(out):
    out.mkdir(parents=True, exist_ok=False)
    pack=out/'pack'; pack.mkdir(); trust=out/'trust'; trust.mkdir()
    sample=json.loads(subprocess.check_output(['node',str(Path(__file__).with_name('run.mjs'))],timeout=20))
    data,_,_=ts.initial(sample,ts.ORIGINALS)
    prior=bytes.fromhex(sample['batch_commitment'])
    with tempfile.TemporaryDirectory(prefix='ltep-history-integration-') as tmp:
        tmp=Path(tmp); dirs={r:tmp/r for r in ('a','b','c')}
        for r,d in dirs.items():
            ts.issuer(d,r)
            if r=='c':
                ts.openssl(d,'x509','-req','-in','tsa.csr','-CA','ca.pem','-CAkey','ca.key','-CAcreateserial',
                           '-days','1000','-sha256','-extfile','ext.cnf','-out','tsa.pem')
            shutil.copyfile(d/'ca.pem',trust/(r+'.pem'))
        stages=[ts.issue(dirs['a'],data,'sha256')]
        for i in (1,2):
            o=ts.objects(sample,ts.ORIGINALS,stages,trust)
            stages.append(ts.issue(dirs['b'],ts.signed(ts.statement(i,o,ts.scope(i),ts.UN(stages[-1]['data']))),HASHES[i]))
        used=('policy_hex','batch_statement_hex','batch_signature_entries_hex','batch_commitment','leaf_inputs_hex','original_root')
        raw=J({'sample':{k:sample[k] for k in used},'originals':[ts.B64(x) for x in ts.ORIGINALS],'stages':stages})
        (pack/'prior.json').write_bytes(raw)
        (tmp/'pq').mkdir(); l=Lab(tmp/'pq',prior)
        for r,k in l.trust.items(): (trust/(r+'.pub.der')).write_bytes(k)
        o,_=ic.objects(raw,trust); need(sorted(o)==ic.SCOPE)
        inner=ic.make_inner(l,o,ic.SCOPE); outer=l.outer(inner); receipt=l.receipt(outer)
        cutover=epoch(stages[2])+1
        delay=max(0,cutover+0.05-time.time()); need(delay<3); time.sleep(delay)
        g3=ts.issue(dirs['c'],ic.anchor_data(inner,outer,receipt),'sha512'); stages.append(g3)
        for n,b in zip(ic.FILES,(inner,outer,receipt,J({k:g3[k] for k in ('query','response')}))): (pack/n).write_bytes(b)
        times=[epoch(s) for s in stages]; need(times==sorted(times) and times[3]>=cutover)
        final=times[-1]; asof=final+400*DAY
        pins=make_crls(dirs,trust,times[0],final,asof)
        authority, observer=Ed25519PrivateKey.generate(),Ed25519PrivateKey.generate()
        pub=authority.public_key().public_bytes_raw(); wpub=observer.public_key().public_bytes_raw()
        (trust/'policy.pub').write_bytes(pub); (trust/'observer.pub').write_bytes(wpub)
        policy={'contract':CONTRACT,'asof':asof,'prior':prior.hex(),'cutover':cutover,'sha256_loss':final+DAY,
                'pins':pins,'role_pins':{r:H(l.trust[r]) for r in ALGS},'versions':['v1','v1','v1','v2'],'witness_key':H(wpub)}
        policy_raw=signed(authority,'history-policy-v0',policy); pin=H(policy_raw)
        witness={'contract':CONTRACT,'prior':prior.hex(),'policy_pin':pin,
                 'observations':[{'generation':i,'proof':H(proof_bytes(s)),'lo':None if i<3 else times[i],'hi':times[i]} for i,s in enumerate(stages)]}
        witness_raw=signed(observer,'history-witness-v0',witness)
        (pack/'history-policy.json').write_bytes(policy_raw); (pack/'history-witness.json').write_bytes(witness_raw)
        args=material(pack,trust,prior,asof,pin); results={}
        def check(name,want,**updates):
            result=evaluate(**{**args,**updates}); results[name]=result
            if result['overall']!=want:
                raise RuntimeError(f'{name}: {result}, want {want}')
            return result
        def change_context(pm=None,wm=None):
            p=copy.deepcopy(policy); w=copy.deepcopy(witness)
            if pm: pm(p)
            pr=signed(authority,'history-policy-v0',p); pp=H(pr); w['policy_pin']=pp
            if wm: wm(w)
            return dict(policy_raw=pr,policy_pin=pp,witness_raw=signed(observer,'history-witness-v0',w))
        def changed_trust(name,file,new=None):
            d=tmp/name; shutil.copytree(trust,d); (d/file).unlink()
            if new is not None: (d/file).write_bytes(new)
            return d
        good=check('J01-historical-chain-after-expiry',V)
        need(all(good['current_status_diagnostic'][f'g{i}/at_evaluation']==I for i in range(3)))
        need(good['current_status_diagnostic']['g3/at_evaluation']==V)
        check('J02-missing-policy',U,policy_raw=None)
        check('J03-missing-policy-pin',U,policy_pin=None)
        check('J04-policy-pin-mismatch',I,policy_pin='00'*64)
        tampered=obj(policy_raw); tampered['body']['sha256_loss']=final+999*DAY
        check('J05-policy-signature-tamper',I,policy_raw=J(tampered),policy_pin=H(J(tampered)))
        check('J06-missing-observer-key',U,witness_key=None)
        check('J07-missing-observer-record',U,witness_raw=None)
        bad=obj(witness_raw); bad['body']['observations'][3]['hi']+=1
        check('J08-observer-signature-tamper',I,witness_raw=J(bad))
        check('J09-observer-wrong-policy-pin',I,**change_context(wm=lambda w:w.update(policy_pin='00'*64)))
        check('J10-observer-wrong-exact-proof',I,**change_context(wm=lambda w:w['observations'][2].update(proof='00'*64)))
        q=check('J11-cutover-upper-only',U,**change_context(wm=lambda w:w['observations'][3].update(lo=None)))
        need(q['checks']['g3/policy']==U)
        q=check('J12-cutover-established-mismatch',I,**change_context(pm=lambda p:p.update(cutover=times[3]+1)))
        need(q['checks']['g3/policy']==I)
        q=check('J13-late-key-protection',U,**change_context(wm=lambda w:w['observations'][3].update(hi=final+3*DAY)))
        need(q['checks']['edge/2-3']==U)
        q=check('J14-key-loss-boundary',U,**change_context(wm=lambda w:w['observations'][3].update(hi=final+2*DAY)))
        need(q['checks']['edge/2-3']==U)
        q=check('J15-unknown-hash-loss',U,**change_context(pm=lambda p:p.update(sha256_loss=None)))
        need(q['checks']['hash_transition']==U)
        q=check('J16-hash-transition-at-loss',U,**change_context(pm=lambda p:p.update(sha256_loss=times[2])))
        need(q['checks']['hash_transition']==U)
        check('J17-missing-latest-crl',U,trust=changed_trust('missing-crl','b.latest.crl.pem'))
        check('J18-rollback-crl-against-pin',I,trust=changed_trust('rollback','b.latest.crl.pem',(trust/'b.historical.crl.pem').read_bytes()))
        stale=(trust/'b.historical.crl.pem').read_bytes()
        q=check('J19-authenticated-stale-crl',U,trust=changed_trust('stale','b.latest.crl.pem',stale),
                **change_context(pm=lambda p:p['pins']['b'].update(latest_crl=H(stale))))
        need(q['checks']['g2/latest_status']==U)
        check('J20-wrong-root',I,trust=changed_trust('wrong-root','c.pem',(trust/'a.pem').read_bytes()))
        bad=obj(raw); bad['originals'][1]=ts.B64(b'changed')
        check('J21-changed-original',I,raw=J(bad))
        check('J22-missing-new-token',U,parts=(*args['parts'][:3],None))
        check('J23-mismatch-despite-missing-token',I,raw=J(bad),parts=(*args['parts'][:3],None))
        check('J24-missing-ml-key',U,trust=changed_trust('missing-ml','ml.pub.der'))
        check('J25-altered-outer',I,parts=(inner,outer[:-1]+bytes([outer[-1]^1]),receipt,args['parts'][3]))
        check('J26-wrong-expected-prior',I,prior=bytes(32))
        check('J27-wrong-observer-key',I,witness_key=pub)
        check('J28-missing-old-proof',U,raw=None)
        check('J29-witness-conflicting-bounds',I,**change_context(wm=lambda w:w['observations'][3].update(lo=final+1,hi=final)))
        check('J30-witness-upper-before-token-claim',I,**change_context(wm=lambda w:w['observations'][3].update(lo=None,hi=final-1)))
        ca_b=x509.load_pem_x509_certificate((dirs['b']/'ca.pem').read_bytes())
        wrong_ca_key=serialization.load_pem_private_key((dirs['a']/'ca.key').read_bytes(),None)
        forged=crl_bytes(ca_b,wrong_ca_key,asof-DAY,asof+DAY)
        q=check('J31-pinned-crl-wrong-signer',I,trust=changed_trust('forged-crl','b.latest.crl.pem',forged),
                **change_context(pm=lambda p:p['pins']['b'].update(latest_crl=H(forged))))
        need(q['checks']['g2/latest_status']==I)
        check('J32-policy-wrong-tsa-leaf-pin',I,**change_context(pm=lambda p:p['pins']['a'].update(signer='00'*64)))
        check('J33-pin-mismatch-with-missing-key',I,policy_pin='00'*64,policy_key=None)
        check('J34-observation-after-assessment',I,**change_context(wm=lambda w:w['observations'][3].update(hi=asof+1)))
        check('J35-missing-historical-crl',U,trust=changed_trust('missing-history','a.historical.crl.pem'))
        check('J36-same-policy-and-observer-key',I,witness_key=pub,**change_context(pm=lambda p:p.update(witness_key=H(pub))))
        ca_c=x509.load_pem_x509_certificate((dirs['c']/'ca.pem').read_bytes())
        leaf_c=x509.load_pem_x509_certificate((dirs['c']/'tsa.pem').read_bytes())
        ca_c_key=serialization.load_pem_private_key((dirs['c']/'ca.key').read_bytes(),None)
        revoked=crl_bytes(ca_c,ca_c_key,asof-DAY,asof+DAY,leaf_c.serial_number,final+2*DAY,asof-DAY)
        q=check('J37-terminal-revoked-no-successor',U,trust=changed_trust('revoked-terminal','c.latest.crl.pem',revoked),
                **change_context(pm=lambda p:p['pins']['c'].update(latest_crl=H(revoked))))
        need(q['checks']['terminal']==U)
        oracle=obj(Path(__file__).with_name('history_integration_expected.json').read_bytes())
        need({k:v['overall'] for k,v in results.items()}==oracle)
    offline=evaluate(**material(pack,trust,prior,asof,pin)); need(offline['overall']==V)
    report={'contract':CONTRACT,'evaluation_epoch':asof,'expected_prior':prior.hex(),'policy_pin_sha512':pin,
            'token_epochs':times,'cutover':cutover,'matched':len(results),'results':results,'offline':offline,
            'scope':'local synthetic CA/CRL dates, separately selected policy and observer fixture keys; no independent time or historical trust'}
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n'); print(json.dumps(report,indent=2))


def main():
    if not __debug__: raise RuntimeError('do not run this lab under Python -O')
    p=argparse.ArgumentParser(); sub=p.add_subparsers(dest='cmd',required=True)
    g=sub.add_parser('generate'); g.add_argument('out',type=Path)
    v=sub.add_parser('verify'); v.add_argument('pack',type=Path); v.add_argument('--trust',type=Path,required=True)
    v.add_argument('--expected-prior',required=True); v.add_argument('--attime',type=int,required=True); v.add_argument('--policy-pin',required=True)
    a=p.parse_args()
    if a.cmd=='generate': generate(a.out.resolve())
    else:
        prior=bytes.fromhex(a.expected_prior); need(len(prior)==32)
        result=evaluate(**material(a.pack.resolve(),a.trust.resolve(),prior,a.attime,a.policy_pin))
        print(json.dumps(result,indent=2)); raise SystemExit(0 if result['overall']==V else 1)

if __name__=='__main__': main()
