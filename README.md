# LRAT proofs for Erdős #796: g₃(92) = 67, g₃(99) = 73 and g₃(100) = 73

Alex Torres, with Claude (Anthropic). This repository accompanies [alextorres94/erdos-796](https://github.com/alextorres94/erdos-796), Erdős Problem a Day row [qp040q](https://erdosproblemaday.com/submission/qp040q).

The referee asked for LRAT proofs, delivered in stages, so that the new range can be checked without solving again. This repository holds them:

| instance | what it shows | proofs | LRAT size (uncompressed) | xz | added |
|---|---|---|---|---|---|
| n = 92 | no valid A ⊆ [92] with \|A\| ≥ 68, so g₃(92) = 67 | 16 cubes | 8.68 GB | 1.81 GB | 31 Dec 2026 |
| n = 99 | no valid A ⊆ [99] with \|A\| ≥ 74, so g₃(99) = 73 | 1 (whole CNF) | 3.35 GB | 0.70 GB | 31 Dec 2026 |
| n = 100 | no valid A ⊆ [100] with \|A\| ≥ 74, so g₃(100) = 73 | 16 cubes | 13.87 GB | 2.86 GB | 1 Jan 2027 |

The referee checked both stages with cake_lpr on 1 Jan 2027: n = 92 and n = 99 (17 proofs), then n = 100 (16 proofs), all printing `s VERIFIED UNSAT`.

Later stages are in their own repositories so that each stays near 5 GB: n = 104 (32 cubes, 23.0 GB, 4.8 GB xz) is in [alextorres94/erdos-796-lrat-104](https://github.com/alextorres94/erdos-796-lrat-104), which the referee checked on 2 Jan 2027. n = 105 (32 cubes, 39.3 GB, 9.96 GB xz -1) is in [alextorres94/erdos-796-lrat-105a](https://github.com/alextorres94/erdos-796-lrat-105a) (c105_000 to c105_022) and [alextorres94/erdos-796-lrat-105b](https://github.com/alextorres94/erdos-796-lrat-105b) (c105_023 to c105_031).

These are the same CNFs as in `data/cert_chain.log` and `data/cube_cert.log` of erdos-796. Their SHA-256 prefixes are:
- `be180118567a4e62` for n = 99;
- `20dd991f8373012e` for n = 92 before splitting, which is split on the elements 12, 30, 24, 6;
- `6ab4617b33afc9b7` for n = 100 before splitting, which is split on 12, 24, 30, 20.

Both splits use k = 4, as in the original run. The prefix of every cube is listed in `MANIFEST.tsv`. The 16 sign patterns cover every assignment, so a CNF is UNSAT once all 16 of its cubes are.

As in erdos-796, each CNF also contains the prefix cuts |A ∩ [k]| ≤ g₃(k) for k < n (Lemma C). Those bounds are certified earlier in the chain, so the proofs here cover the steps n = 92, 99 and 100 of that chain. The next values n = 101, 102 and 103 are jumps, g₃(n) = g₃(n − 1) + 1. At a jump the upper bound g₃(n) ≤ g₃(n − 1) + 1 is free, so n = 100 settles the values up to n = 103.

## How they were made

`run_one.sh X.cnf`:
1. kissat 4.0.5 (`kissat -q --unsat`) writes a binary DRAT proof;
2. drat-trim checks it in backward mode and writes the core lemmas as LRAT (`-L`);
3. xz -6 compresses the result.

All 33 runs report `s VERIFIED` (`lrat.log` for n = 92 and 99, `lrat_100.log` for n = 100). Each LRAT file ends with the addition of the empty clause. We have not run cake_lpr on these files ourselves.

## Files

- `parts/X.lrat.xz.NNN`: each proof, xz-compressed and cut into pieces below 95 MB (GitHub's file limit).
- `MANIFEST.tsv`: for each instance, the CNF's SHA-256 prefix, the size and SHA-256 prefix of the uncompressed LRAT, and the full SHA-256 of the `.lrat.xz`.
- `make_cnf.py`: regenerates the CNFs with the generator of erdos-796 and checks each SHA-256 prefix against its logs. By default it builds the 33 instances here. `make_cnf.py ../erdos-796 104 105 108` builds the 170 cube files of the later stages, including the second-level split of six n = 108 cubes.
- `run_one.sh`, `lrat.log`, `lrat_100.log`: the commands as run, and their logs.
- `finish.py`: the split and the manifest.

## Checking

```bash
git clone https://github.com/alextorres94/erdos-796 && git clone https://github.com/alextorres94/erdos-796-lrat
cd erdos-796-lrat
python3 make_cnf.py ../erdos-796          # prints the CNF SHA-256 prefixes; compare with MANIFEST.tsv
cat parts/n99.lrat.xz.* > n99.lrat.xz && sha256sum n99.lrat.xz && xz -d n99.lrat.xz
cake_lpr n99.cnf n99.lrat                 # should print s VERIFIED UNSAT
for n in 92 100; do for i in $(seq -w 0 15); do f=c${n}_0$i; cat parts/$f.lrat.xz.* | xz -dc > $f.lrat; cake_lpr $f.cnf $f.lrat; rm $f.lrat; done; done
```
