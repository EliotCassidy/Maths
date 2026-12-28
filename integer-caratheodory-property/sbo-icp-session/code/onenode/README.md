# One arbitrary SBO node

[Report and proofs](../../subagents/onenode_REPORT.md). Python 3.10+ without optimization, a C++17 compiler with 128-bit integers, assertions enabled. Run from this directory with `w` a scratch directory. Matroids are 0/1 strings of the bases in increasing order of masks.

| file | purpose |
|---|---|
| `search.cpp` | proof trees for the finite question about one node, on at most 12 elements |
| `check.cpp` | rebuilds the model and checks the trees, no shared code |
| `run.sh` | pipes the first into the second |
| `two.txt`, `two.cert` | the two types where the search stops, and their covers by gammoid polytopes |
| `random.cpp` | random representable SBO matroids |
| `sample.py` | exact test of the conclusion on real systems (sampling) |
| `y8.txt` | Y₈ |

```sh
for f in search check random; do c++ -O3 -std=c++17 $f.cpp -o "$w/$f"; done
timeout 20 bash run.sh "$w" 8 4 y8.txt 0 1                      # CHECKED types 1 nodes 1127
```

## Nine elements

`$w/e9` is the list of 52,092 types from the [census](../nine/README.md).

```sh
grep -vxFf two.txt "$w/e9" > "$w/closed"                        # 52,090 lines
mkdir -p "$w/full"
seq 0 63 | xargs -P 8 -I{} bash -c 'timeout 3000 bash run.sh "$0" 9 4 "$0/closed" {} 64 > "$0/full/{}" 2>&1; echo "exit $?" >> "$0/full/{}"' "$w"
grep -l "exit 0" "$w"/full/* | wc -l                            # 64
cat "$w"/full/* | awk '/^CHECKED/{t+=$3;n+=$5;if($7>m)m=$7}END{print t,n,m}'
```

This takes about half an hour with eight pairs of processes. The number of types must be 52,090. The number of systems depends on floating-point choices and may differ between compilers. Shards with an `OPEN`, `STOP` or `FAIL` line prove nothing.

The two remaining types, with the programs of [gcnine](../gcnine/README.md):

```sh
c++ -O3 -std=c++17 ../gcnine/check.cpp -o "$w/gccheck"
timeout 60 "$w/gccheck" two.txt two.cert 9 4 0 1                # verified 2 of 2
timeout 60 "$w/search" 9 4 200000 0 0 1 < two.txt               # two lines OPEN
```

## Other sizes

`$w/e36`, `$w/e37`, `$w/e38`, `$w/e8` are the lists of [coning](../coning/README.md). Disconnected types are skipped. Expect 14, 46, 153 and 449 checked types.

```sh
for t in "6 3 e36" "7 3 e37" "8 3 e38" "8 4 e8"; do set -- $t; timeout 100 bash run.sh "$w" $1 $2 "$w/$3" 0 1; done
timeout 60 "$w/random" 10 4 1 40 1 > "$w/ten"
seq 0 9 | xargs -P 5 -I{} timeout 90 bash run.sh "$w" 10 4 "$w/ten" {} 10      # ten lines CHECKED types 4
```

## Controls

```sh
echo 01111110111111011101 | "$w/search" 6 3 1000 0 0 1          # M(K4): OPEN
NOEXCHANGE=1 "$w/search" 8 4 20000 0 0 1 < y8.txt               # OPEN
"$w/search" 8 4 1000000 1 0 1 < y8.txt | sed 's/^P 30 1$/P 45 1/' | "$w/check" 8 4 y8.txt     # FAIL
for s in 1 2; do timeout 90 python3 sample.py "$w/core" $s 50 & done; wait     # rigid types of the census
```

Arguments of `search`: elements, rank, limit on systems per type, 1 to print trees, shard, number of shards. A tree has lines `X`, `L` (pairs of row and weight), `N` (coefficients of an inequality) and `P` (trace and g of a type), explained in section 2 of the report.
