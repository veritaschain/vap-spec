#!/usr/bin/env python3
"""Public-only recheck under the same fixed LTEP-PQ-SCITT lab contract."""
import argparse
import json
import pathlib
import tempfile
from pq_scitt import ALGS, Lab, V, U, combine


def read_optional(path):
    if not path.is_file():
        return None
    if path.stat().st_size > 131072:
        raise ValueError('outside lab object bound')
    return path.read_bytes()


def main():
    p=argparse.ArgumentParser()
    p.add_argument('pack',type=pathlib.Path)
    p.add_argument('--trust',type=pathlib.Path,required=True)
    p.add_argument('--expected-prior',required=True)
    a=p.parse_args()
    prior=bytes.fromhex(a.expected_prior)
    if len(prior)!=32:
        p.error('expected-prior must encode 32 bytes')
    trust={r:b for r in ALGS if (b:=read_optional(a.trust/(r+'.pub.der'))) is not None}
    inner,outer,receipt=[read_optional(a.pack/n) for n in ('inner.cbor','statement.cbor','receipt.cbor')]
    with tempfile.TemporaryDirectory() as d:
        l=Lab.__new__(Lab)
        l.root=pathlib.Path(d); l.prior=prior; l.trust=trust
        checks={'inner.'+k:v for k,v in l.inner_checks(inner,trust).items()} if inner is not None else {'inner':U}
        checks['outer']=l.cose_check('issuer',outer,trust) if outer is not None else U
        checks['binding']=l.binding(outer,inner) if outer is not None else U
        checks['inclusion']=l.inclusion(outer,receipt,trust) if outer is not None else U
    overall=combine(checks)
    print(json.dumps({'contract':'LTEP-PQ-SCITT-LAB-v0','checks':checks,'overall':overall,'authenticated_time':'NOT_ASSESSED'},indent=2))
    return 0 if overall==V else 1


if __name__=='__main__':
    raise SystemExit(main())
