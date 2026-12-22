#!/bin/sh
# Reproduce results.txt. Needs a Python with z3-solver (set PY). Takes about twenty minutes on 8 threads.
# Case lists are left in a new temporary directory, whose name goes to standard error.
here=$(cd "$(dirname "$0")" && pwd)
PY=${PY:-python3}
work=$(mktemp -d) || exit 1
echo "working in $work" >&2
cd "$work" || exit 1
export PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$here"
echo "== all pairs of side cases, by the largest number of critical lines on a side"
for t in 0 1 2 3; do "$PY" "$here/cases.py" $t 13 8 1500 cases$t.tsv | tail -1; done
echo "== controls"
"$PY" "$here/control.py"
echo "== concrete pairs and targets inside the relaxation"
for s in 1 2; do "$PY" "$here/embed.py" 120 $s >embed$s & done
for s in 3 4; do "$PY" "$here/embed.py" 120 $s tri >embed$s & done
wait
cat embed1 embed2 embed3 embed4
