#!/bin/sh
# From this directory. Keep large, regenerated lists outside the checkout.
set -eu
work=$(timeout 5 mktemp -d "${TMPDIR:-/tmp}/shared6.XXXXXXXX")
# Keep inputs and proof lists for independent inspection.
echo "Replay directory $work" >&2
timeout 30 python3 -B flags.py "$work"
timeout 30 python3 -B rebuild.py "$work"
timeout 30 c++ -std=c++17 -O3 -Wall -Wextra enumerate.cpp -o "$work/enumerate"
timeout 30 c++ -std=c++17 -O3 -Wall -Wextra check.cpp -o "$work/check"
for v in 2same 2diff 3same 3diff
do
    echo "$v"
    timeout 90 "$work/enumerate" < "$work/$v.in" > "$work/$v.bases"
    timeout 180 "$work/check" "$work/$v.full" "$work/$v.bases"
done
