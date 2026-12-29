#!/bin/sh
# Replays the checks of band_REPORT.md. About one minute, at most seven processes at a time.
set -eu
cd "$(dirname "$0")"
D=$(mktemp -d); trap 'rm -rf "$D"' EXIT
c++ -std=c++17 -O2 -o "$D/near" near.cpp
for m in beta near numbers; do timeout 100 python3 bound.py $m > "$D/1$m" & done
for i in 1 2 3 4; do timeout 100 "$D/near" $i 4000 > "$D/2$i" & done
wait
cat "$D"/[12]*
