"""LTEP-HIST-LAB-v0: bounded policy model and local X.509/CRL experiment."""
import argparse
import hashlib
import json
import subprocess
import tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path
from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import ed25519
from cryptography.x509.oid import NameOID

V, I, U = 'VALID', 'INVALID', 'INDETERMINATE'
BASE = datetime(2026, 1, 1, tzinfo=timezone.utc)


def combine(*checks):
    return I if I in checks else U if U in checks else V


def policy(interval, declared, trusted=True):
    """Trusted closed time interval; None endpoint is unbounded. Cutover is exclusive for v1."""
    if not trusted or interval is None:
        return U
    lo, hi = interval
    if lo is not None and hi is not None and lo > hi:
        return I
    selected = 'v1' if hi is not None and hi < 100 else 'v2' if lo is not None and lo >= 100 else None
    return U if selected is None else V if selected == declared else I


def timely(upper, deadline, independent=True, bound=V, authority=V):
    """A conservative continuity check, not a finding that a deadline was violated."""
    if bound == I or authority == I:
        return I
    if bound != V or authority != V or not independent or upper is None or deadline is None:
        return U
    return V if upper < deadline else U


def route(edges, terminal=V, original=V, expected_count=2):
    """Fixed expected path: each edge supplies a separately established fact tuple."""
    count = V if len(edges) == expected_count else U
    return combine(original, terminal, count, *(timely(*e) for e in edges))


def direct_historical(new_use_allowed, historical_checks):
    """Do not import new-use prohibition into an established historical claim."""
    return {'new_use': V if new_use_allowed else I, 'historical': combine(*historical_checks)}


def attribution(signature, certificate, evidence_upper, earliest_loss, independent, exact_binding=V):
    """Signature mathematics is not historical authority; cutoff is earliest possible loss."""
    return combine(signature, certificate, timely(evidence_upper, earliest_loss, independent, exact_binding))


def model_cases():
    return {
        'H01-policy-old-upper-only': policy((None, 99), 'v1'),
        'H02-policy-new-upper-only': policy((None, 101), 'v2'),
        'H03-policy-new-exact-cutover': policy((100, 100), 'v2'),
        'H04-policy-spans-cutover': policy((99, 101), 'v1'),
        'H05-policy-mismatch-established': policy((101, 102), 'v1'),
        'H06-policy-untrusted': policy((10, 20), 'v1', False),
        'H07-before-earliest-compromise': attribution(V, V, 79, 80, True),
        'H08-at-earliest-compromise': attribution(V, V, 80, 80, True),
        'H09-suspect-tsa-self-time': attribution(V, V, 20, 80, False),
        'H10-unknown-compromise-bound': attribution(V, V, 20, None, True),
        'H11-signature-mismatch-with-unknown-time': attribution(I, V, None, 80, True),
        'H12-missing-historical-status': attribution(V, U, 20, 80, True),
        'H13-new-use-ban-direct-historical': direct_historical(False, [V, V])['historical'],
        'H14-two-timely-transitions': route([(79, 80, True, V), (199, 200, True, V)]),
        'H15-late-first-transition': route([(81, 80, True, V), (199, 200, True, V)]),
        'H16-late-second-transition': route([(79, 80, True, V), (201, 200, True, V)]),
        'H17-unknown-independent-time': route([(None, 80, True, V), (199, 200, True, V)]),
        'H18-missing-original-coverage': route([(79, 80, True, V), (199, 200, True, U)]),
        'H19-altered-prior-binding': route([(79, 80, True, I), (199, 200, True, V)]),
        'H20-terminal-proof-unaccepted': route([(79, 80, True, V)], U, expected_count=1),
        'H21-missing-time-plus-mismatch': route([(None, 80, True, V), (199, 200, True, I)]),
        'H22-unestablished-holder-authority': route([(79, 80, True, V, U)], expected_count=1),
        'H23-contradicted-holder-authority': route([(79, 80, True, V, I)], expected_count=1),
        'H24-old-policy-at-exact-cutover': policy((100, 100), 'v1'),
        'H25-missing-required-transition': route([(79, 80, True, V)]),
        'H26-new-use-prohibition': direct_historical(False, [V, V])['new_use'],
        'H27-historical-status-not-establishable': direct_historical(False, [V, U])['historical'],
        'H28-contradictory-time-bounds': policy((110, 100), 'v2'),
    }


def at(day):
    return BASE + timedelta(days=day)


def name(value):
    return x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, value)])


def certificate(subject, issuer, key, signer, serial, ca, end):
    return (x509.CertificateBuilder().subject_name(subject).issuer_name(issuer)
            .public_key(key.public_key()).serial_number(serial)
            .not_valid_before(at(-10)).not_valid_after(at(end))
            .add_extension(x509.BasicConstraints(ca=ca, path_length=0 if ca else None), critical=True)
            .add_extension(x509.KeyUsage(True, False, False, False, False, ca, ca, False, False), critical=True)
            .sign(signer, None))


def crl(issuer, key, first, last, revoked=None):
    b = x509.CertificateRevocationListBuilder().issuer_name(issuer).last_update(at(first)).next_update(at(last))
    if revoked is not None:
        b = b.add_revoked_certificate(revoked)
    return b.sign(key, None)


def pem(obj):
    return obj.public_bytes(serialization.Encoding.PEM)


def pki_cases(out):
    """Actual local signatures, direct CA and CRLs; explicit evaluation epochs, no network."""
    ca_key, leaf_key, other_key = [ed25519.Ed25519PrivateKey.generate() for _ in range(3)]
    ca = certificate(name('LTEP lab root'), name('LTEP lab root'), ca_key, ca_key, 1, True, 1000)
    leaf = certificate(name('LTEP lab signer'), ca.subject, leaf_key, ca_key, 2, False, 200)
    other = certificate(name('Other root'), name('Other root'), other_key, other_key, 3, True, 1000)
    before = crl(ca.subject, ca_key, 0, 90)
    entry = (x509.RevokedCertificateBuilder().serial_number(leaf.serial_number).revocation_date(at(120))
             .add_extension(x509.CRLReason(x509.ReasonFlags.key_compromise), False)
             .add_extension(x509.InvalidityDate(at(80)), False).build())
    after = crl(ca.subject, ca_key, 120, 180, entry)
    fake = crl(ca.subject, other_key, 120, 180, entry)
    files = {'root.pem': pem(ca), 'signer.pem': pem(leaf), 'other-root.pem': pem(other),
             'before.crl.pem': pem(before), 'after.crl.pem': pem(after), 'wrong-signer.crl.pem': pem(fake)}
    for n, data in files.items():
        (out/n).write_bytes(data)
    observations = {}
    def verify(n, day, root='root.pem', status=None):
        cmd = ['openssl', 'verify', '-no-CAfile', '-no-CApath', '-no-CAstore', '-CAfile', root,
               '-attime', str(int(at(day).timestamp()))]
        if status:
            cmd += ['-crl_check', '-CRLfile', status]
        p = subprocess.run([*cmd, 'signer.pem'], cwd=out, capture_output=True, text=True, timeout=15)
        observations[n] = {'command': cmd + ['signer.pem'], 'exit': p.returncode, 'stdout': p.stdout, 'stderr': p.stderr}
        return 'ACCEPTED' if p.returncode == 0 else 'REJECTED'
    result = {
        'X01-path-at-original-epoch': verify('X01', 50),
        'X02-expired-at-evaluation': verify('X02', 220),
        'X03-contemporaneous-crl': verify('X03', 50, status='before.crl.pem'),
        'X04-later-revoked-crl': verify('X04', 150, status='after.crl.pem'),
        'X05-stale-crl': verify('X05', 100, status='before.crl.pem'),
        'X06-wrong-root': verify('X06', 50, root='other-root.pem'),
        'X07-crl-wrong-signer': verify('X07', 150, status='wrong-signer.crl.pem'),
    }
    loaded = x509.load_pem_x509_crl((out/'after.crl.pem').read_bytes())
    rev = loaded.get_revoked_certificate_by_serial_number(leaf.serial_number)
    valid_signature = loaded.is_signature_valid(ca.public_key())
    invalidity = rev.extensions.get_extension_for_class(x509.InvalidityDate).value.invalidity_date_utc
    assert valid_signature and invalidity == at(80) and rev.revocation_date_utc == at(120)
    result['X08-invalidity-before-revocation'] = 'OBSERVED'
    result['X09-wrong-crl-signature'] = 'REJECTED' if not fake.is_signature_valid(ca.public_key()) else 'ACCEPTED'
    # Same mathematically valid signature, but different evidence about when it existed.
    data = b'LTEP historical laboratory synthetic evidence'
    sig = leaf_key.sign(data); leaf.public_key().verify(sig, data)
    (out/'message.bin').write_bytes(data); (out/'signature.bin').write_bytes(sig)
    result['X10-pre-loss-exact-byte-model'] = attribution(V, V, 79, (invalidity-BASE).days, True)
    result['X11-post-loss-math-still-valid'] = attribution(V, V, 85, (invalidity-BASE).days, True)
    # An earlier CRL can lack a compromise subsequently recorded in a later CRL.
    result['X12-earlier-crl-accepts-after-later-invalidity-date'] = verify('X12', 85, status='before.crl.pem')
    return result, observations


def main():
    if not __debug__:
        raise RuntimeError('lab requires assertions; do not run with -O')
    p = argparse.ArgumentParser(); p.add_argument('out', type=Path); a = p.parse_args()
    a.out.mkdir(parents=True, exist_ok=False)
    results = model_cases(); pki, observations = pki_cases(a.out); results.update(pki)
    oracle = json.loads(Path(__file__).with_name('historical_expected.json').read_text())
    assert results == oracle, {'actual': results, 'expected': oracle}
    report = {'contract':'LTEP-HIST-LAB-v0', 'results':results, 'matched':len(results),
              'openssl':subprocess.check_output(['openssl','version'], text=True).strip(),
              'revocation_observations':observations, 'scope':'fixed synthetic time/authority facts; local direct-CA PKI only',
              'files_sha256':{f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted(a.out.iterdir())}}
    (a.out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__ == '__main__':
    main()
