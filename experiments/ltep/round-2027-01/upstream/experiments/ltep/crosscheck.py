"""First-party cross-runtime check of the synthetic Node sample, not a verifier."""
import hashlib
import json
import struct
import sys
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.hazmat.primitives.serialization import Encoding, PublicFormat


def canonical(x):
    if x is None:
        return b'null'
    if isinstance(x, str):
        assert all(32 <= ord(c) <= 126 for c in x)
    elif isinstance(x, list):
        for item in x:
            canonical(item)
    elif isinstance(x, dict):
        for k, v in x.items():
            canonical(k)
            canonical(v)
    else:
        raise ValueError('outside the constructed ASCII fixture domain')
    return json.dumps(x, ensure_ascii=True, sort_keys=True, separators=(',', ':')).encode('ascii')


def frame(label, *parts):
    return (b'LTEP-LAB-v0\0' + label.encode('ascii') + b'\0' + struct.pack('>I', len(parts))
            + b''.join(struct.pack('>I', len(p)) + p for p in parts))


def digest(alg, data):
    return hashlib.new(alg, data).digest()


def tree(alg, leaves):
    if not leaves:
        return digest(alg, b'')
    if len(leaves) == 1:
        return digest(alg, b'\x00' + leaves[0])
    split = 1 << ((len(leaves) - 1).bit_length() - 1)
    return digest(alg, b'\x01' + tree(alg, leaves[:split]) + tree(alg, leaves[split:]))


def load_canonical(h):
    raw = bytes.fromhex(h)
    obj = json.loads(raw)
    assert canonical(obj) == raw
    return raw, obj


def check_envelope(s, name, roles):
    raw, stmt = load_canonical(s[name + '_statement_hex'])
    entries = [load_canonical(h) for h in s[name + '_signature_entries_hex']]
    assert [x['id'] for _, x in entries] == roles
    assert [x['id'] for x in stmt['slots']] == roles
    for (_, entry), slot in zip(entries, stmt['slots']):
        n = {'producer': 1, 'witness': 2, 'holder': 3}[slot['id']]
        key = Ed25519PrivateKey.from_private_bytes(bytes([n]) * 32).public_key()
        assert slot['key_digest'] == digest('sha256', key.public_bytes(Encoding.Raw, PublicFormat.Raw)).hex()
        key.verify(bytes.fromhex(entry['signature']), frame('sign', raw, canonical(slot)))
    assert digest(stmt['commit_algo'], frame('commit', raw, *(r for r, _ in entries))).hex() == s[name + '_commitment']
    return stmt


def main():
    sample = json.load(sys.stdin)
    policy, _ = load_canonical(sample['policy_hex'])
    batch = check_envelope(sample, 'batch', ['producer', 'witness'])
    renewal = check_envelope(sample, 'renewal', ['holder'])
    assert batch['policy_digest'] == renewal['policy_digest'] == digest('sha512', policy).hex()
    assert tree('sha256', [bytes.fromhex(h) for h in sample['leaf_inputs_hex']]).hex() == sample['original_root'] == batch['root']
    rows = [load_canonical(h) for h in sample['manifest_entries_hex']]
    assert [obj for _, obj in rows] == renewal['manifest']
    assert tree('sha512', [r for r, _ in rows]).hex() == sample['renewal_root'] == renewal['root']
    assert renewal['renews'] == sample['batch_commitment']
    # No claim of general manifest, historical policy, receipt or key-admission verification.
    print('PASS: two statement commitments, three Ed25519 signatures, two tree roots, policy digest, renewal reference')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('run without Python -O; assertions are test checks')
    main()
