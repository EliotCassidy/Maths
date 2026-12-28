#!/bin/bash
# Run in code/nodecube with an empty scratch directory as argument.
set -euo pipefail
w=${1:?supply a scratch directory}
timeout 30 c++ -std=c++17 -O3 ../../../matroids/eight/enumerate.cpp -o "$w/enumerate"
for name in search check; do
    timeout 30 c++ -std=c++17 -O3 "../onenode/$name.cpp" -o "$w/$name"
done
for pair in '6 3' '7 3' '8 4'; do
    read -r n r <<< "$pair"
    timeout 120 "$w/enumerate" "$r" "$n" 1 > "$w/all$n"
    timeout 15 python3 -B filter.py "$n" "$r" < "$w/all$n" > "$w/sp$n"
    count=$(wc -l < "$w/sp$n")
    timeout 120 "$w/search" "$n" "$r" 1000000 1 0 1 < "$w/sp$n" |
        timeout 125 "$w/check" "$n" "$r" "$w/sp$n" > "$w/log$n"
    read -r status tag proved extra < "$w/log$n"
    [[ $status == CHECKED && $tag == types && $proved -eq $count && $proved -gt 0 ]]
    echo "$n $r $proved"
done
