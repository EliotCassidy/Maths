#!/bin/sh
# Usage: sh run.sh > output ; diff -u results.txt output
set -eu
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
timeout 60 c++ -O3 -std=c++17 audit_regions.cpp -o "$d/regions"
timeout 60 c++ -O3 -std=c++17 states.cpp -o "$d/states"
timeout 120 "$d/regions" 0 1 6
timeout 60 python3 -B audit_tubes.py
timeout 60 "$d/states" 0 1 4 3 4
timeout 60 python3 -B cooccur.py
timeout 60 python3 -B replay.py
