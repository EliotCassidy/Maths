#!/bin/bash
PY=/private/tmp/claude-501/s/818939804822/scratchpad/venv/bin/python
cd /private/tmp/claude-501/s/818939804822/scratchpad/w13
while read s; do timeout 1750 $PY verify_cert.py $s >> logs/vc_$2.log 2>&1; done < $1
