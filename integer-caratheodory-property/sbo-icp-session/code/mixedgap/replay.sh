#!/bin/bash
# Run in code/mixedgap with an empty scratch directory as argument.
set -euo pipefail
w=${1:?supply a scratch directory}
for name in search check; do
    timeout 30 c++ -std=c++17 -O3 "../onenode/$name.cpp" -o "$w/$name"
done
timeout 30 c++ -std=c++17 -O3 ../../../matroids/eight/enumerate.cpp -o "$w/eight"
for pair in '6 3 14' '7 3 46' '8 3 153' '8 4 449'; do
    read -r n r expected <<< "$pair"
    timeout 120 "$w/eight" "$r" "$n" 1 > "$w/all$n$r"
    timeout 180 bash ../onenode/run.sh "$w" "$n" "$r" "$w/all$n$r" 0 1 > "$w/log$n$r"
    read -r status tag proved extra < "$w/log$n$r"
    [[ $status == CHECKED && $tag == types && $proved -eq $expected ]]
    cat "$w/log$n$r"
done
timeout 30 python3 -B check.py
timeout 30 c++ -std=c++17 -O3 ../ngam/sbo.cpp -o "$w/sbo"
timeout 60 python3 -B ../pavingnode/check.py "$w/sbo" "$w"
timeout 30 python3 -B ../nodecube/check.py
timeout 30 python3 -B ../nine/point.py
