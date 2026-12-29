#!/bin/sh
# Replays the checks of bothband_REPORT.md. A few seconds, six processes.
set -eu
cd "$(dirname "$0")"
D=$(mktemp -d); trap 'rm -rf "$D"' EXIT
c++ -std=c++17 -O2 -o "$D/points" points.cpp
for m in even odd line polygon; do timeout 60 python3 finite.py $m > "$D/f_$m" & done
for m in cube line; do timeout 60 "$D/points" $m > "$D/p_$m" & done
wait
cat "$D"/f_* "$D"/p_*
test "$(cat "$D"/f_* "$D"/p_* | grep -c '^OK$')" = 6 && echo "ALL SIX PARTS OK"
