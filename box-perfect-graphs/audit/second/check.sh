#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
d=$(mktemp -d)
echo "Temporary outputs in $d"
for prog in verify circuits chains maxima
do
  echo "Testing $prog"
  python3 "../../code/audit/second/$prog.py" > "$d/$prog.log"
  diff -u "$prog.log" "$d/$prog.log"
done
