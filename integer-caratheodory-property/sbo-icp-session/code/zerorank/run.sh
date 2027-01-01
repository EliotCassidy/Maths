#!/bin/sh
# Usage: sh run.sh > output ; diff -u results.txt output
set -eu
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
for p in slices groups bases; do timeout 100 c++ -O3 -std=c++17 $p.cpp -o "$d/$p"; done
timeout 60 "$d/slices" 7
timeout 200 python3 -B audit_slices.py
t() { o=$1; shift; timeout 300 "$d/$@" > "$d/o$o" || echo "FAILED $*" >> "$d/o$o"; }
(t 1 groups 1 60 1 1 3 3 200000 1) &
(t 2 groups 2 2000 1 1 3 3 200000 2; t 3 groups 9 3 1 1 3 3 200000 0) &
(t 4 bases 1 100 1 4 3 60000 1 1; t 5 bases 2 100 1 4 3 60000 1 3; t 6 bases 3 30 1 4 3 60000 1 7) &
(t 7 bases 4 60 2 4 3 60000 1 33; t 8 bases 5 60 2 4 3 60000 1 3; t 9 bases 6 30 0 4 3 60000 1 1) &
wait
for i in 1 2 3 4 5 6 7 8 9; do cat "$d/o$i"; done
