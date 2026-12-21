#!/bin/sh
# Reproduce results.txt. Needs a C++17 compiler with 128-bit integers and a Python with z3-solver (set PY).
# The ten-element check takes several minutes on 8 threads, everything else about two minutes.
# Programs and lists are left in a new temporary directory, whose name goes to standard error.
here=$(cd "$(dirname "$0")" && pwd)
PY=${PY:-python3}
work=$(mktemp -d) || exit 1
echo "working in $work" >&2
cd "$work" || exit 1
export PYTHONDONTWRITEBYTECODE=1
c++ -O3 -std=c++17 "$here/../eight/enumerate.cpp" -o enumerate -pthread || exit 1
for n in 8 9 10 11; do
  c++ -O3 -std=c++17 -DNN=$n "$here/grid.cpp" -o grid$n -pthread || exit 1
done
echo "== control with the M(K4) pattern admitted, some pairs must stay unresolved"
CONTROL=1 ./grid8 60 2>&1 >/dev/null
for n in 8 9 10; do
  echo "== all pairs on $n elements"
  ./grid$n 3000 2>&1 >two$n
  cat two$n
done
echo "== evenly spaced sample on 11 elements, not a proof"
./grid11 600 977 2>&1
echo "== audit by z3, independent of grid.cpp"
./enumerate 3 7 1 >list 2>/dev/null
"$PY" "$here/audit.py" 80 1 list two9 >audit1 &
"$PY" "$here/audit.py" 80 2 list two9 >audit2 &
"$PY" "$here/audit.py" 80 3 list two9 >audit3 &
wait
cat audit1 audit2 audit3
