#!/bin/bash
# run.sh BIN N R TYPES PART PARTS : search and independent check in one pipe
set -o pipefail
"$1/search" "$2" "$3" 1000000 1 "$5" "$6" < "$4" | "$1/check" "$2" "$3" "$4"
