#!/bin/bash
# Run in code/pavingnode with a scratch directory as first argument.
set -euo pipefail
w=${1:?supply a scratch directory}
for name in search check; do
    timeout 30 c++ -std=c++17 -O3 "../onenode/$name.cpp" -o "$w/$name"
done
timeout 30 c++ -std=c++17 -O3 ../../../matroids/eight/enumerate.cpp -o "$w/eight"
timeout 30 c++ -std=c++17 -O3 ../nine/generate.cpp -o "$w/nine"
for pair in '6 3 14' '7 3 46' '8 3 153' '8 4 449'; do
    read -r n r expected <<< "$pair"
    timeout 120 "$w/eight" "$r" "$n" 1 > "$w/all$n$r"
    timeout 180 bash ../onenode/run.sh "$w" "$n" "$r" "$w/all$n$r" 0 1 > "$w/log$n$r"
    read -r status tag proved extra < "$w/log$n$r"
    [[ $status == CHECKED && $tag == types && $proved -eq $expected ]]
    cat "$w/log$n$r"
done
timeout 600 "$w/nine" < "$w/all84" > "$w/all94"
test "$(wc -l < "$w/all94")" -eq 52092
timeout 30 python3 -B filter.py < "$w/all94" > "$w/candidates"
test "$(wc -l < "$w/candidates")" -eq 2131
# Sequential to keep the default replay usable on a two-core machine.
for i in 0 1 2 3; do
    timeout 1200 bash ../onenode/run.sh "$w" 9 4 "$w/candidates" "$i" 4 > "$w/nine$i"
    read -r status tag proved extra < "$w/nine$i"
    [[ $status == CHECKED && $tag == types && $proved -eq $(( (2134-i)/4 )) ]]
    cat "$w/nine$i"
done
timeout 30 c++ -std=c++17 -O3 ../ngam/sbo.cpp -o "$w/sbo"
timeout 60 python3 -B check.py "$w/sbo" "$w" > "$w/extra"
timeout 5 diff -u results.txt "$w/extra"
for pair in '10 5 mixed 1' '9 4 minors 20'; do
    read -r n r name expected <<< "$pair"
    timeout 240 bash ../onenode/run.sh "$w" "$n" "$r" "$w/$name" 0 1 > "$w/$name.log"
    read -r status tag proved extra < "$w/$name.log"
    [[ $status == CHECKED && $tag == types && $proved -eq $expected ]]
    cat "$w/$name.log"
done
timeout 30 python3 -B ../nine/point.py
