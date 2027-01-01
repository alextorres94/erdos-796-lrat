#!/usr/bin/env python3
"""Regenerate the CNFs whose LRAT proofs are in parts/.
Usage: python3 make_cnf.py PATH_TO_erdos-796_CHECKOUT   (writes n99.cnf, c92_000.cnf .. c92_015.cnf and c100_000.cnf .. c100_015.cnf here)
Uses the generator of alextorres94/erdos-796 itself (code/cube_certify.py -> code/gen_cnf2.py, data/seq.jsonl)."""
import sys, hashlib, os
R = os.path.abspath(sys.argv[1]); sys.path.insert(0, f'{R}/code')
os.environ['CERT_TMP'] = os.getcwd()
import cube_certify as cc
out = []
c99 = cc.base_cnf(99); open('n99.cnf', 'w').write(c99)                 # n = 99: the whole CNF
out.append(f'n99.cnf sha={hashlib.sha256(c99.encode()).hexdigest()[:16]}')
c92 = cc.base_cnf(92)
out.append(f'n92 base sha={hashlib.sha256(c92.encode()).hexdigest()[:16]} split={",".join(map(str, cc.split_vars(c92, 4)))}')
for n in (92, 100):                                                    # n = 92 and n = 100: 16 cubes each, k = 4
    base = c92 if n == 92 else cc.base_cnf(n); vs = cc.split_vars(base, 4)
    if n != 92: out.append(f'n{n} base sha={hashlib.sha256(base.encode()).hexdigest()[:16]} split={",".join(map(str, vs))}')
    for i, c in enumerate(cc.cubes(base, vs)):
        fn = f'c{n}_{i:03d}.cnf'; open(fn, 'w').write(c)
        out.append(f'{fn} sha={hashlib.sha256(c.encode()).hexdigest()[:16]}')
print('\n'.join(out))
