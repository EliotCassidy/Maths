#!/bin/sh
# Usage: sh run.sh > output ; diff -u results.txt output
set -eu
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
timeout 60 c++ -O3 -std=c++17 check.cpp -o "$d/check"
timeout 60 "$d/check" < certificates.txt
timeout 300 python3 -B search.py "$d/new"
cmp "$d/new" certificates.txt
timeout 200 python3 -B mutate.py "$d/check" certificates.txt
timeout 300 python3 -B audit.py certificates.txt "$d/check"
timeout 60 python3 -B replay.py
