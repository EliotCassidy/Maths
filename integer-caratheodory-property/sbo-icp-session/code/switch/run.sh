#!/bin/sh
# Regenerate the seed, SBO and exact cover logs sequentially.
set -eu
work=$(mktemp -d)
echo "Temporary outputs in $work" >&2
timeout 30 c++ -std=c++17 -O3 ../ngam/sbo.cpp -o "$work/sbo"
timeout 10 python3 -B hub.py --bases > "$work/lists"
timeout 45 "$work/sbo" < "$work/lists" > "$work/sbo.log"
test "$(grep -c 'matroid 1 SBO 1 .* bad 0$' "$work/sbo.log")" -eq 2
cat "$work/sbo.log"
timeout 30 c++ -std=c++17 -O3 -Wall -Wextra ../adaptive/cover.cpp -o "$work/cover"
for order in normal reverse
do
  echo "hub $order"
  timeout 10 python3 -B hub.py "$order" > "$work/in"
  head -1 "$work/in"
  timeout 300 "$work/cover" 1 13 0 1 < "$work/in"
done
