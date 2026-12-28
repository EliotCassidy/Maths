#!/bin/sh
set -eu
work=$(mktemp -d)
echo "Temporary outputs in $work" >&2
timeout 30 c++ -std=c++17 -O3 -Wall -Wextra -pedantic ../lanes/cover.cpp -o "$work/cover"
for mode in normal reverse graphic ten
do
    echo "$mode"
    case "$mode" in
        normal|reverse) gen=hubdata.py ;;
        graphic|ten) gen=../lanes/inputs.py ;;
    esac
    timeout 20 python3 -B "$gen" "$mode" > "$work/data" 2> "$work/info" || {
        cat "$work/info" >&2
        exit 1
    }
    cat "$work/info"
    code=0
    timeout 180 "$work/cover" < "$work/data" || code=$?
    case "$mode" in
        normal|reverse) test "$code" -eq 0 ;;
        graphic|ten) test "$code" -eq 1 ;;
    esac
done
