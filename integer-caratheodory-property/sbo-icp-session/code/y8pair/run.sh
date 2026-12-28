#!/bin/bash
# run.sh SEARCH MODE H PART PARTS : search and independent check in one pipe
set -o pipefail
"$1" "$2" "$3" "$4" "$5" < y8.txt | python3 check.py y8.txt "$2" "$3" "$4" "$5"
