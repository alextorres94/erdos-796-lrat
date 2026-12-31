# LRAT proofs for Erdős #796: g₃(92) = 67 and g₃(99) = 73

Alex Torres, with Claude (Anthropic). This repository accompanies [alextorres94/erdos-796](https://github.com/alextorres94/erdos-796), Erdős Problem a Day row [qp040q](https://erdosproblemaday.com/submission/qp040q).

The referee asked for LRAT proofs of the n = 92 and n = 99 instances, so that the new range can be checked without solving again. This repository holds them:

| instance | what it shows | proofs | LRAT size (uncompressed) | xz |
|---|---|---|---|---|
| n = 99 | no valid A ⊆ [99] with \|A\| ≥ 74, so g₃(99) = 73 | 1 (whole CNF) | 3.35 GB | 0.70 GB |
| n = 92 | no valid A ⊆ [92] with \|A\| ≥ 68, so g₃(92) = 67 | 16 cubes | 8.68 GB | 1.81 GB |

These are the same CNFs as in `data/cert_chain.log` and `data/cube_cert.log` of erdos-796. Their SHA-256 prefixes are `be180118567a4e62` (n = 99) and `20dd991f8373012e` (n = 92, before splitting); the 16 cubes have the prefixes listed in `MANIFEST.tsv`. For n = 92 the CNF is split on the elements 12, 30, 24 and 6 (k = 4, as in the original run). The 16 sign patterns cover every assignment, so the CNF is UNSAT once all 16 cubes are.

As in erdos-796, each CNF also contains the prefix cuts |A ∩ [k]| ≤ g₃(k) for k < n (Lemma C). Those bounds are certified earlier in the chain, so the proofs here cover the steps n = 92 and n = 99 of that chain.

## How they were made (31 Dec 2026)

`run_one.sh X.cnf`:
1. kissat 4.0.5 (`kissat -q --unsat`) writes a binary DRAT proof;
2. drat-trim checks it in backward mode and writes the core lemmas as LRAT (`-L`). All 17 report `s VERIFIED` (`lrat.log`);
3. xz -6 compresses the result.

Each LRAT file ends with the addition of the empty clause. We have not run cake_lpr on these files ourselves.

## Files

- `parts/X.lrat.xz.NNN`: each proof, xz-compressed and cut into pieces below 95 MB (GitHub's file limit).
- `MANIFEST.tsv`: for each instance, the CNF's SHA-256 prefix, the size and SHA-256 prefix of the uncompressed LRAT, and the full SHA-256 of the `.lrat.xz`.
- `make_cnf.py`: regenerates the 17 CNFs with the generator of erdos-796.
- `run_one.sh`, `lrat.log`: the commands as run, and their log.
- `finish.py`: the split and the manifest.

## Checking

```bash
git clone https://github.com/alextorres94/erdos-796 && git clone https://github.com/alextorres94/erdos-796-lrat
cd erdos-796-lrat
python3 make_cnf.py ../erdos-796          # prints the CNF SHA-256 prefixes; compare with MANIFEST.tsv
cat parts/n99.lrat.xz.* > n99.lrat.xz && sha256sum n99.lrat.xz && xz -d n99.lrat.xz
cake_lpr n99.cnf n99.lrat                 # should print s VERIFIED UNSAT
for i in $(seq -w 0 15); do f=c92_0$i; cat parts/$f.lrat.xz.* | xz -dc > $f.lrat; cake_lpr $f.cnf $f.lrat; rm $f.lrat; done
```
