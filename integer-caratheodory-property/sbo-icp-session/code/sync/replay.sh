#!/usr/bin/env bash
set -euo pipefail
: "${1:?pass an absolute scratch directory}"
timeout 30 c++ -std=c++17 -O3 ../ngam/sbo.cpp -o "$1/sbo"
timeout 30 c++ -std=c++17 -O3 prove.cpp -o "$1/prove"
timeout 30 python3 -B audit.py "$1/sbo"
timeout 20 python3 -B cells.py > "$1/cells"
timeout 120 "$1/prove" < "$1/cells"
timeout 200 python3 -B ../transfer/paired.py "$1/sbo"
(cd ../nine && timeout 15 python3 -B point.py)
