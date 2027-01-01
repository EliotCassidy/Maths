#!/bin/sh
# Usage: sh run.sh > output ; diff -u results.txt output
set -eu
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
for f in cone planar successor; do timeout 60 c++ -O3 -std=c++17 $f.cpp -o "$d/$f"; done
timeout 60 "$d/cone" > "$d/1" & a=$!
timeout 60 "$d/planar" > "$d/2" & b=$!
timeout 60 "$d/successor" 0 1 4 3 4 2 > "$d/3" & c=$!
wait $a; wait $b; wait $c
cat "$d/1" "$d/2" "$d/3"
timeout 60 python3 -B replay.py
timeout 300 python3 -B audit.py
