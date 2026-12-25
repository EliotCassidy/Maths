#!/bin/bash
PY=/private/tmp/claude-501/s/818939804822/scratchpad/venv/bin/python
cd /private/tmp/claude-501/s/818939804822/scratchpad/w13
SB=$1; shift
for s in "$@"; do SBOONLY=$SB timeout 1500 $PY t_pair.py $s 31 150 25 > logs/pair_${SB}_${s//[:,]/_}.log 2>&1; done
