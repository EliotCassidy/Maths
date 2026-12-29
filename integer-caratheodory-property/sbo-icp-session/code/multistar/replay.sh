#!/bin/bash
set -euo pipefail
w=${1:?supply an absolute scratch directory}
if [[ ${2:-} != --local ]]; then
    (cd ../forest && timeout 6000 bash replay.sh "$w" > "$w/prior52")
    timeout 5 diff -u ../forest/results.txt "$w/prior52"
fi
# Use only the proposal routine, through the end of point().
timeout 5 sed '/^\/\/ bases a /,$d' ../onenode/search.cpp > "$w/simplex.hpp"
timeout 45 c++ -std=c++17 -O3 -I "$w" propose.cpp -o "$w/propose"
timeout 600 python3 -B check.py "$w/propose"
timeout 90 python3 -B audit.py
