set -e
t=$(mktemp -d)
python3 -B check.py witnesses.jsonl 0 1 > $t/a
for i in 0 1 2; do python3 -B check.py witnesses9.jsonl $i 3 > $t/b$i & p="$p $!"; done
for q in $p; do wait $q; done
cat $t/a $t/b0 $t/b1 $t/b2; rm -r $t
