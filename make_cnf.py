#!/usr/bin/env python3
"""Regenerate the CNFs of the erdos-796 certificate chain, one file per proof.
Usage: python3 make_cnf.py PATH_TO_erdos-796_CHECKOUT [n ...]      (default: 92 99 100, the instances in parts/)
For a whole-CNF n (data/cert_chain.log) it writes n<n>.cnf. For a cube-split n (data/cube_cert.log) it writes
c<n>_<i>.cnf, or c<n>_<i>_<j>.cnf for the cubes that were split again (n = 108). It prints each file's
SHA-256 prefix and checks it against the logs. It uses the generator of erdos-796 itself
(code/cube_certify.py -> code/gen_cnf2.py, data/seq.jsonl)."""
import sys, hashlib, os, re
R = os.path.abspath(sys.argv[1]); sys.path.insert(0, f'{R}/code')
os.environ['CERT_TMP'] = os.getcwd()
import cube_certify as cc
H = lambda s: hashlib.sha256(s.encode()).hexdigest()[:16]
ns = [int(a) for a in sys.argv[2:]] or [92, 99, 100]
cube_log = open(f'{R}/data/cube_cert.log').read(); chain_log = open(f'{R}/data/cert_chain.log').read()
logged = set(re.findall(r'sha=([0-9a-f]{16})', cube_log)) | set(re.findall(r'cnf_sha=([0-9a-f]{16})', chain_log))
bad = 0
def emit(fn, c):
    global bad
    open(fn, 'w').write(c); ok = H(c) in logged; bad += not ok
    print(f'{fn} sha={H(c)} {"in log" if ok else "NOT IN LOG"}')
for n in ns:
    base = cc.base_cnf(n); m = re.search(rf'^base n={n} .*split=([\d,]+) cubes=(\d+)$', cube_log, re.M)
    if not m:                                                            # whole CNF
        emit(f'n{n}.cnf', base); continue
    top = list(map(int, m.group(1).split(','))); assert cc.split_vars(base, len(top)) == top
    print(f'n{n} base sha={H(base)} split={",".join(map(str, top))}')
    subs = {int(i): list(map(int, s.split(','))) for i, s in re.findall(rf'^sub n={n} cube=(\d+) cube_sha=\w+ split=([\d,]+)', cube_log, re.M)}
    for i, c in enumerate(cc.cubes(base, top)):
        if i in subs:
            assert cc.split_vars(base, len(top) + len(subs[i]))[len(top):] == subs[i]
            for j, s in enumerate(cc.cubes(c, subs[i])): emit(f'c{n}_{i:03d}_{j:02d}.cnf', s)
        else: emit(f'c{n}_{i:03d}.cnf', c)
print('all files in the logs' if not bad else f'{bad} FILES NOT IN THE LOGS')
