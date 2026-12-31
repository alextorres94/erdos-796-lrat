#!/usr/bin/env python3
"""Regenerate the CNFs whose LRAT proofs are in parts/.
Usage: python3 make_cnf.py PATH_TO_erdos-796_CHECKOUT   (writes n99.cnf and c92_000.cnf .. c92_015.cnf here)
Uses the generator of alextorres94/erdos-796 itself (code/cube_certify.py -> code/gen_cnf2.py, data/seq.jsonl)."""
import sys, hashlib, os
R = os.path.abspath(sys.argv[1]); sys.path.insert(0, f'{R}/code')
os.environ['CERT_TMP'] = os.getcwd()
import cube_certify as cc
out = []
c99 = cc.base_cnf(99); open('n99.cnf', 'w').write(c99)                 # n = 99: the whole CNF
out.append(f'n99.cnf sha={hashlib.sha256(c99.encode()).hexdigest()[:16]}')
c92 = cc.base_cnf(92); vs = cc.split_vars(c92, 4)                      # n = 92: 16 cubes, k = 4
out.append(f'n92 base sha={hashlib.sha256(c92.encode()).hexdigest()[:16]} split={",".join(map(str, vs))}')
for i, c in enumerate(cc.cubes(c92, vs)):
    fn = f'c92_{i:03d}.cnf'; open(fn, 'w').write(c)
    out.append(f'{fn} sha={hashlib.sha256(c.encode()).hexdigest()[:16]}')
print('\n'.join(out))
