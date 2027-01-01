#!/usr/bin/env python3
"""finish.py SRC DST : split each SRC/X.lrat.xz listed in SRC/lrat.log into parts below 95 MB
(DST/parts/X.lrat.xz.000, .001, ...) and add or replace its row in DST/MANIFEST.tsv."""
import os, re, hashlib, sys
src, dst = sys.argv[1], sys.argv[2]
P = 95 * 1024 * 1024
H = 'instance\tcnf_sha256_prefix\tdrat_trim_verified\tlrat_KB\tlrat_sha256_prefix\tlrat_xz_sha256\tlrat_xz_bytes\tparts'
rows = {}
if os.path.exists(f'{dst}/MANIFEST.tsv'):
    for l in open(f'{dst}/MANIFEST.tsv').read().splitlines()[1:]: rows[l.split('\t')[0]] = l
for l in open(f'{src}/lrat.log'):
    f = dict(re.findall(r'(\w+)=(\S+)', l)); name = l.split()[0][:-4]
    data = open(f'{src}/{name}.lrat.xz', 'rb').read(); xsha = hashlib.sha256(data).hexdigest()
    os.makedirs(f'{dst}/parts', exist_ok=True); k = 0
    for i in range(0, len(data), P):
        open(f'{dst}/parts/{name}.lrat.xz.{k:03d}', 'wb').write(data[i:i + P]); k += 1
    rows[name] = '\t'.join(map(str, (name, f['cnf_sha'], 'VERIFIED' in l, f['lratKB'], f['lrat_sha'], xsha, len(data), k)))
key = lambda s: (int(re.match(r'[cn](\d+)', s).group(1)), s)
with open(f'{dst}/MANIFEST.tsv', 'w') as o: o.write(H + '\n' + '\n'.join(rows[k] for k in sorted(rows, key=key)) + '\n')
print(len(rows), 'instances in manifest')
