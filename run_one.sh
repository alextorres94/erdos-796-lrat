#!/bin/bash
# run_one.sh X.cnf : kissat (binary DRAT) -> drat-trim backward check, core lemmas as LRAT -> xz
set -u
c=$1; b=${c%.cnf}; T=/home/user/erdos-796/tools
s=$(date +%s); r=$($T/kissat/build/kissat -q --unsat "$c" "$b.drat" | grep '^s '); e=$(date +%s)
dk=$(du -k "$b.drat" | cut -f1)
out=$($T/drat-trim/drat-trim "$c" "$b.drat" -L "$b.lrat" -t 200000 2>&1 | tr '\r' '\n'); rc=$?; e2=$(date +%s)
v=$(echo "$out" | grep -E '^s ' | head -1)
rm -f "$b.drat"
lk=$(du -k "$b.lrat" | cut -f1); lsha=$(sha256sum "$b.lrat" | cut -c1-16)
xz -T1 -6 -f "$b.lrat"; e3=$(date +%s); xk=$(du -k "$b.lrat.xz" | cut -f1)
echo "$(basename $c) cnf_sha=$(sha256sum "$c" | cut -c1-16) [$r] solve=$((e-s))s dratKB=$dk [drat-trim $v rc=$rc] check=$((e2-e))s lratKB=$lk lrat_sha=$lsha xzKB=$xk xz=$((e3-e2))s" >> lrat.log
