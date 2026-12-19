#!/bin/sh
set -eu
cd "$(dirname "$0")"
src=../code/audit
export PYTHONDONTWRITEBYTECODE=1
d=$(mktemp -d)
echo "Temporary outputs in $d"
c++ -O3 -std=c++17 "$src/enumerate.cpp" -o "$d/enum"
c++ -O3 -std=c++17 "$src/classes.cpp" -o "$d/classes"
"$d/enum" > "$d/arrays"
"$d/classes" < "$d/arrays" > "$d/classes.txt"
python3 "$src/matrix_checks.py" "$d/arrays" "$d/classes.txt" > matrices.log
python3 "$src/graph_checks.py" > graphs.log
python3 "$src/parity_checks.py" > parity.log
python3 "$src/extension_checks.py" > extensions.log
python3 "$src/reduction_checks.py" > small.log
cat matrices.log graphs.log parity.log extensions.log small.log
