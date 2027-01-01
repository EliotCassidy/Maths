set -e
for s in 1 2 3 4; do (python3 -B peel.py $s 300 | python3 -B check.py > /tmp/local.$$.$s) & p="$p $!"; done
python3 -B limits.py > /tmp/local.$$.5
for q in $p; do wait $q; done
cat /tmp/local.$$.[1-5]; rm /tmp/local.$$.[1-5]
