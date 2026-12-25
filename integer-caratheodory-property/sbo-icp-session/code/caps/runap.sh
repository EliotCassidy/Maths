#!/bin/bash
PY=/private/tmp/claude-501/s/818939804822/scratchpad/venv/bin/python
cd /private/tmp/claude-501/s/818939804822/scratchpad/w13
while read s; do timeout 1750 $PY t_ap_spec.py $s > logs/ap_${s//[:,]/_}.log 2>&1; done < $1
