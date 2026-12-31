#!/usr/bin/env python3
"""Split each X.lrat.xz into parts below 95 MB (parts/X.lrat.xz.000, .001, ...) and write MANIFEST.tsv."""
import os, re, hashlib, sys
src, dst = sys.argv[1], sys.argv[2]
P = 95 * 1024 * 1024
rows = []
for l in open(f'{src}/lrat.log'):
    f = dict(re.findall(r'(\w+)=(\S+)', l)); name = l.split()[0][:-4]
    xzf = f'{src}/{name}.lrat.xz'; data = open(xzf, 'rb').read()
    xsha = hashlib.sha256(data).hexdigest()
    os.makedirs(f'{dst}/parts', exist_ok=True); k = 0
    for i in range(0, len(data), P):
        open(f'{dst}/parts/{name}.lrat.xz.{k:03d}', 'wb').write(data[i:i + P]); k += 1
    rows.append((name, f['cnf_sha'], 'VERIFIED' in l, f['lratKB'], f['lrat_sha'], xsha, len(data), k))
with open(f'{dst}/MANIFEST.tsv', 'w') as o:
    o.write('instance\tcnf_sha256_prefix\tdrat_trim_verified\tlrat_KB\tlrat_sha256_prefix\tlrat_xz_sha256\tlrat_xz_bytes\tparts\n')
    for r in sorted(rows): o.write('\t'.join(map(str, r)) + '\n')
print(len(rows), 'instances')
