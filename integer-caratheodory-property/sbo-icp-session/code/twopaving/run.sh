#!/bin/sh
# Replays the checks of twopaving_REPORT.md. About one minute, up to eight processes at a time.
set -eu
cd "$(dirname "$0")"
D=$(mktemp -d); trap 'rm -rf "$D"' EXIT
c++ -std=c++17 -O2 -o "$D/units" units.cpp
c++ -std=c++17 -O2 -o "$D/real" real.cpp
{
  timeout 60 "$D/units" 3 3 3 1 && timeout 60 "$D/units" 3 2 3 central 3 2 && timeout 60 "$D/units" 3 2 2 central 4 3
  for a in "2 2 2 1" "2 2 2 0" "2 2 2 central 3 2" "2 2 2 central 2 2"; do timeout 60 "$D/units" $a; done
} > "$D/1" &
for a in "2 2 2 1" "2 2 2 0" "2 2 2 central 3 2" "2 2 2 central 2 2"; do timeout 60 python3 units.py $a; done > "$D/2" &
for i in 1 2 3; do timeout 60 "$D/real" $i 6000 > "$D/3$i" & done
for i in 1 2 3; do timeout 60 python3 sample.py $i 1000 > "$D/4$i" & done
wait
timeout 60 python3 sample.py 1 5 k4 > "$D/5"
cat "$D"/[1-5]*
