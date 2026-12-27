#!/bin/sh
# From this directory. Jobs run sequentially.
set -eu
work=$(mktemp -d)
echo "Temporary outputs in $work" >&2
timeout 30 c++ -std=c++17 -O3 ../ngam/sbo.cpp -o "$work/sbo"
timeout 20 python3 -B seed.py --bases > "$work/lists"
timeout 60 "$work/sbo" < "$work/lists" > "$work/sbo.log"
test "$(grep -c 'matroid 1 SBO 1 .* bad 0$' "$work/sbo.log")" -eq 8
cat "$work/sbo.log"
timeout 30 c++ -std=c++17 -O3 -Wall -Wextra ../adaptive/cover.cpp -o "$work/cover"
for side in low high
do
  for order in normal reverse
  do
    echo "$side $order"
    timeout 10 python3 -B seed.py "$side" "$order" > "$work/in"
    head -1 "$work/in"
    timeout 180 "$work/cover" 1 12 0 1 < "$work/in"
  done
done
