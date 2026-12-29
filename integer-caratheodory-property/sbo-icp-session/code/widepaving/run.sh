#!/bin/sh
# Replays the checks of widepaving_REPORT.md. About one minute, at most eight processes at a time.
set -eu
cd "$(dirname "$0")"
D=$(mktemp -d); trap 'rm -rf "$D"' EXIT
c++ -std=c++17 -O2 -o "$D/model" model.cpp
c++ -std=c++17 -O2 -o "$D/real" real.cpp
n=0
for a in "2 2 2 2" "2 1 3 2" "1 2 3 2" "3 0 3 2" "0 3 2 2" "0 1 4 2" "2 2 2 1"; do n=$((n+1)); timeout 100 "$D/model" $a > "$D/1$n" & done
wait
for i in 1 2 3 4 5 6 7; do timeout 100 "$D/real" $i 5000 > "$D/2$i" & done
wait
for i in 1 2 3 4 5 6 7; do timeout 100 python3 sample.py $i 100000 > "$D/3$i" & done
timeout 100 python3 sample.py 1 5 k4 > "$D/4" &
wait
cat "$D"/[1-4]*
