#!/bin/bash
PY=/private/tmp/claude-501/s/818939804822/scratchpad/venv/bin/python
cd /private/tmp/claude-501/s/818939804822/scratchpad/w13
M=$1; shift
for s in "$@"; do timeout 1700 $PY t_lemA.py $s $M > logs/lem${M}_${s//[:,]/_}.log 2>&1; done
