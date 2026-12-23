#!/bin/bash
PY=/private/tmp/claude-501/s/818939804822/scratchpad/venv/bin/python
cd /private/tmp/claude-501/s/818939804822/scratchpad/w13
SB=$1; shift
for s in "$@"; do SBOONLY=$SB timeout 1700 $PY t_nb.py $s 21 400 > logs/nb2_${SB}_${s//[:,]/_}.log 2>&1; done
