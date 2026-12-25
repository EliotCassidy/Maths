#!/bin/bash
PY=/private/tmp/claude-501/s/818939804822/scratchpad/venv/bin/python
cd /private/tmp/claude-501/s/818939804822/scratchpad/w13
for s in "$@"; do timeout 1700 $PY t_py.py $s 11 300 mix > logs/py_${s//[:,]/_}.log 2>&1; done
