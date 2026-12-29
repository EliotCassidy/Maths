#!/usr/bin/env bash
set -euo pipefail
: "${1:?pass an absolute scratch directory}"
timeout 30 c++ -std=c++17 -O3 ../ngam/sbo.cpp -o "$1/sbo"
timeout 200 python3 -B paired.py "$1/sbo"
(cd ../nine && timeout 15 python3 -B point.py)
timeout 90 python3 -B audit.py
