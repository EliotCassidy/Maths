#!/bin/bash
# Run in code/forest with an absolute scratch directory.
set -euo pipefail
w=${1:?supply a scratch directory}
if [[ ${2:-} != --reuse-star ]]; then
    (cd ../star && timeout 4800 bash replay.sh "$w" > "$w/prior31")
    timeout 5 diff -u ../star/results.txt "$w/prior31"
fi
test "$(wc -l < "$w/all94")" -eq 52092
timeout 30 python3 -B filter.py < "$w/all94" > "$w/forest94"
test "$(wc -l < "$w/forest94")" -eq 192
timeout 900 bash ../onenode/run.sh "$w" 9 4 "$w/forest94" 0 1 > "$w/forestlog"
read -r status tag proved extra < "$w/forestlog"
[[ $status == CHECKED && $tag == types && $proved -eq 192 ]]
cat "$w/forestlog"
timeout 90 python3 -B audit.py "$w/sbo"
