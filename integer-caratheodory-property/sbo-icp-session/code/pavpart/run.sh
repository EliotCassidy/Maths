#!/bin/bash
cd /private/tmp/claude-501/s/818939804822/scratchpad/w12
name=$1; shift; t=$1; shift
nohup timeout $t /private/tmp/claude-501/s/818939804822/scratchpad/venv/bin/python "$@" > logs/$name.log 2>&1 &
