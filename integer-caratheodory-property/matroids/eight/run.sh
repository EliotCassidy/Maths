#!/bin/sh
# Reproduce results.txt. Needs a C++17 compiler with 128-bit integers and a Python with z3-solver (set PY).
# Uses up to 8 threads for about two minutes. Intermediate files (about 1 GB) go to a temporary directory.
set -e
here=$(cd "$(dirname "$0")" && pwd); PY=${PY:-python3}; D=$(mktemp -d); trap 'rm -rf "$D"' EXIT; cd "$D"
export PYTHONDONTWRITEBYTECODE=1
for f in enumerate pairs cover; do c++ -O3 -std=c++17 "$here/$f.cpp" -o $f -pthread; done
echo "== enumeration controls, all loopless matroids"
for r in 3 4; do ./enumerate $r 8 0 2>&1 >/dev/null | tail -1 | sed "s/^/rank $r /"; done
for r in 3 4; do
  echo "== rank $r"
  ./enumerate $r 8 1 > sbo$r 2> log; tail -1 log | sed 's/count/SBO count/'
  "$PY" "$here/patterns.py" sbo$r $r > pat$r
  ./pairs pat$r $r > rem$r; head -1 rem$r
  ./cover 600 5000 1 $r < rem$r 2>&1 > un$r | sed 's/, [0-9.]*s$//'
  test ! -s un$r
  "$PY" "$here/uncross.py" sbo$r $r
done
echo "== control, M(K4) with opposite pairs plus U(1,2), must stay unresolved"
./cover 20 5000 1 4 < "$here/control.txt" 2>&1 >/dev/null | sed 's/, [0-9.]*s$//'
