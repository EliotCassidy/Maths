#!/bin/sh
# Reproduce the splitting-search note. Exact checks first, then bounded random runs (about a minute each, in parallel).
set -e
cd "$(dirname "$0")"
PY=${PYTHON:-python3}
T=$(mktemp -d)
for f in split hunt hunt2 climb4 unif inst extend; do clang++ -O3 -std=c++17 -march=native $f.cpp -o "$T/$f"; done
echo "== exact certificates"
$PY verify_nonint.py data/fractional_vertex.txt
$PY transv.py
$PY ag_cover.py
$PY sbo_check.py data/vamos.txt 8 4
$PY check_target.py data/single_failure_k12.txt
$PY obstr.py
$PY prod.py
"$T/inst" data/blow.txt 3000000
echo "== control: a pair with a non-SBO matroid"
$PY check_target.py data/control_icp_failure.txt
$PY desc.py data/control_icp_failure.txt
$PY icp.py data/control_icp_failure.txt
$PY idp.py data/control_icp_failure.txt 3
echo "== nine-element Vamos extensions"
"$T/extend" 4 8 1 data/vamos.txt > "$T/v9.txt"
cmp "$T/v9.txt" data/vamos9.txt && echo "regenerated list identical to data/vamos9.txt"
echo "== bounded random runs"
S=55
for s in 1 2; do "$T/split" data/sbo48.txt data/sbo48.txt 8 4 $S $s 4 10 > "$T/s48_$s" 2> "$T/s48_$s.err" & done
"$T/split" data/sbo38.txt data/sbo38.txt 8 3 $S 3 4 10 > "$T/s38" 2> "$T/s38.err" &
"$T/split" data/vamos9.txt data/vamos9.txt 9 4 $S 4 4 10 > "$T/s9" 2> "$T/s9.err" &
"$T/hunt2" data/vamos9.txt data/vamos9.txt 9 4 $S 5 12 24 9 > "$T/h9" 2> "$T/h9.err" &
"$T/hunt2" data/sbo48.txt data/sbo48.txt 8 4 $S 6 12 24 9 > "$T/h48" 2> "$T/h48.err" &
"$T/unif" data/vamos9.txt data/vamos9.txt 9 4 $S 7 18 > "$T/u9" 2> "$T/u9.err" &
"$T/climb4" data/sbo48.txt data/sbo48.txt 8 4 $S 8 8 24 150 > "$T/c48" 2> "$T/c48.err" &
"$T/climb4" data/p37_A.txt data/p37_B.txt 7 3 $S 9 8 40 400 1 > "$T/c37" 2> "$T/c37.err" &
"$T/climb4" data/all38.txt data/all38.txt 8 3 $S 10 8 24 150 > "$T/ca38" 2> "$T/ca38.err" &
wait
for f in s48_1 s48_2 s38 s9 h9 h48 u9 c48 c37 ca38; do echo "-- $f: $(head -c 400 "$T/$f.err" | tr '\n' ' ')"; echo "   lines reporting failures: $(grep -c -E 'NOVERTEX|ALLFAIL' "$T/$f" || true)"; done
echo "largest number of failing elements found by the climbs (orderable pairs, then the non-SBO control):"
for f in c48 c37 ca38; do echo "   $f: $(sed -n 's/^bad=\([0-9]*\).*/\1/p' "$T/$f" | sort -n | tail -1)"; done
echo "temporary files in $T"
