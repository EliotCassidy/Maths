#!/usr/bin/env bash
set -euo pipefail
: "${1:?pass an absolute scratch directory}"
timeout 30 c++ -std=c++17 -O3 ../ngam/sbo.cpp -o "$1/sbo"
timeout 40 c++ -std=c++17 -O3 prove.cpp -o "$1/prove"
timeout 60 python3 -B audit.py "$1/sbo"
timeout 30 python3 -B cells.py rounded > "$1/rounded"
timeout 240 "$1/prove" 536 < "$1/rounded"
timeout 30 python3 -B cells.py paired > "$1/paired"
timeout 240 "$1/prove" 238 < "$1/paired"
timeout 200 python3 -B ../transfer/paired.py "$1/sbo" > "$1/controls"
timeout 5 head -1 "$1/controls"
(cd ../nine && timeout 15 python3 -B point.py)
