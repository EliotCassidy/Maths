set -e
t=$(mktemp -d)
g++ -O3 -std=c++17 bb.cpp -o $t/bb
python3 -B check.py > $t/a & p=$!
python3 -B refute.py > $t/b & q=$!
$t/bb 7 3 3fdefbfdf 5a73cd2af "3 3 3 3 3 3 3" 7 0 > $t/c
$t/bb test > $t/d
wait $p; wait $q
cat $t/b $t/c $t/d $t/a; rm -r $t
