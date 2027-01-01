#!/bin/sh
# Usage: sh run.sh > output ; diff -u results.txt output
set -eu
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
timeout 60 c++ -O3 -std=c++17 classify.cpp -o "$d/classify"
timeout 60 c++ -O3 -std=c++17 successor.cpp -o "$d/successor"
timeout 60 "$d/classify"
timeout 60 "$d/successor" 0 1 2 4
timeout 60 python3 -B replay.py
