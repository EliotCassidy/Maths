set -e
t=$(mktemp -d)
g++ -O2 -std=c++17 cone.cpp -o $t/cone
for i in 0 1 2; do $t/cone 5 $i 3 > $t/c$i & p="$p $!"; done
$t/cone 3 0 1; $t/cone 4 0 1; $t/cone 3 0 1 x
python3 -B check.py 3 0 1 2>/dev/null; python3 -B check.py 4 0 1 2>/dev/null; python3 -B check.py 3 0 1 x 2>/dev/null
python3 -B hard28.py
for q in $p; do wait $q; done
cat $t/c0 $t/c1 $t/c2; rm -r $t
