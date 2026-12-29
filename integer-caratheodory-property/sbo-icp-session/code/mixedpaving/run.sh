#!/bin/sh
# Replays the checks of mixedpaving_REPORT.md. Under a minute, seven processes.
set -eu
cd "$(dirname "$0")"
D=$(mktemp -d); trap 'rm -rf "$D"' EXIT
c++ -std=c++17 -O2 -o "$D/nodes" nodes.cpp
for m in sat count; do timeout 100 python3 facts.py $m > "$D/1$m" & done
for i in 1 2 3; do timeout 100 "$D/nodes" line $i 20000 > "$D/2$i" & done
timeout 100 "$D/nodes" pairs 1 20000 > "$D/3" &
timeout 100 "$D/nodes" hard 1 300000 > "$D/4" &
wait
cat "$D"/[1-4]*
