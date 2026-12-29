#!/bin/bash
# Run in code/clusters with an empty scratch directory as argument.
set -euo pipefail
w=${1:?supply an absolute scratch directory}
(cd ../mixedgap && timeout 1200 bash replay.sh "$w" > "$w/prior")
timeout 5 diff -u ../mixedgap/results.txt "$w/prior"
timeout 60 python3 -B ../nested/audit.py "$w/sbo" > "$w/one"
timeout 5 diff -u ../nested/results.txt "$w/one"
timeout 120 "$w/eight" 3 9 1 > "$w/all93"
timeout 240 bash ../onenode/run.sh "$w" 9 3 "$w/all93" 0 1 > "$w/log93"
timeout 30 c++ -std=c++17 -O3 ../nine/generate.cpp -o "$w/nine"
timeout 600 "$w/nine" < "$w/all84" > "$w/all94"
test "$(wc -l < "$w/all94")" -eq 52092
timeout 30 python3 -B filter.py < "$w/all94" > "$w/filter94"
test "$(wc -l < "$w/filter94")" -eq 450
timeout 900 bash ../onenode/run.sh "$w" 9 4 "$w/filter94" 0 1 > "$w/clusterlog"
for pair in 'log93 623' 'clusterlog 450'; do
    read -r name expected <<< "$pair"
    read -r status tag proved extra < "$w/$name"
    [[ $status == CHECKED && $tag == types && $proved -eq $expected ]]
    cat "$w/$name"
done
timeout 60 python3 -B audit.py "$w/sbo"
