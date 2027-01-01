set -e
t=$(mktemp -d)
for i in 0 1 2 3; do python3 -B check.py $i 4 > $t/$i & p="$p $!"; done
for q in $p; do wait $q; done
cat $t/[0-3]; python3 -B limits.py; rm -r $t
