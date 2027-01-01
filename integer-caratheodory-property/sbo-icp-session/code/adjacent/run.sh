#!/bin/sh
# Usage: sh run.sh > output ; diff -u results.txt output
set -eu
timeout 60 python3 -B check.py
timeout 60 python3 -B replay.py
