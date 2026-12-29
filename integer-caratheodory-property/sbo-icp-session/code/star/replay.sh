#!/bin/bash
# Run from code/star with a fresh absolute scratch directory.
set -euo pipefail
w=${1:?supply a scratch directory}
(cd ../clusters && timeout 3200 bash replay.sh "$w" > "$w/prior30")
timeout 5 diff -u ../clusters/results.txt "$w/prior30"
timeout 30 python3 -B filter.py < "$w/all94" > "$w/star94"
test "$(wc -l < "$w/star94")" -eq 1610
timeout 1500 bash ../onenode/run.sh "$w" 9 4 "$w/star94" 0 1 > "$w/starlog"
read -r status tag proved extra < "$w/starlog"
[[ $status == CHECKED && $tag == types && $proved -eq 1610 ]]
cat "$w/starlog"
timeout 90 python3 -B audit.py "$w/sbo"
