# Coning over cells

[Report and proofs](../../subagents/coning_REPORT.md). Python 3.10+ without optimization, a C++17 compiler with 128-bit integers, assertions enabled. Run from this directory with `w` a scratch directory. Matroids are 0/1 strings of the bases in increasing order of masks, as in [gcnine](../gcnine/README.md). `$w/e37`, `$w/e38`, `$w/e8` are the lists of SBO types of rank three on seven and eight points and rank four on eight points from the eight-point generator (64, 183 and 543 lines).

| file | purpose |
|---|---|
| `rank3.py` | criterion of Theorem R3, with every cell of the proof rebuilt and checked on base lists |
| `construct.py` | the proof as an algorithm on sums of P7: explicit index-one simplices, exact fractions (sampling) |
| `star.cpp` | search for the star condition, prints certificates |
| `ray.cpp` | search for the weaker ray condition |
| `verify.cpp` | verifier for both, sharing no code with the two searches (it includes `../gcnine/check.cpp`) |
| `eight.cert` | certificates for the 645 seven- and eight-point types, four sections |

## Hand proof

```sh
echo 11110111111011011111110111111011111 > "$w/p7"
echo 01111110111111011101 > "$w/k4"
python3 rank3.py 7 < "$w/p7"        # criterion holds 1
python3 rank3.py 6 < "$w/k4"        # control: fails for [0]
python3 rank3.py 7 < "$w/e37"       # 18 simple types, holds for 18
python3 rank3.py 8 < "$w/e38"       # 48 simple types, holds for 45, fails for [58, 88, 130]
for a in "1 1500 11" "1 1500 21" "2 700 12" "3 100 13"; do python3 construct.py $a & done; wait
```

Each `construct.py` line must report as many verified as points, with no `search limit`. It starts with controls on the index test. Runs take 15 to 35 seconds.

## Certificates

```sh
set -e
c++ -O3 -std=c++17 verify.cpp -o "$w/verify"
awk -v w="$w" '/^#/{f=w"/cert."$2;next}{print > f}' eight.cert
"$w/verify" "$w/e37" "$w/cert.73" 7 3 0 1                                        # 46, star
"$w/verify" "$w/e38" "$w/cert.83" 8 3 0 1                                        # 151, star
for i in 0 1 2 3; do "$w/verify" "$w/e8" "$w/cert.84" 8 4 $i 4 & done; wait      # 441, star
for i in 0 1 2 3 4 5 6; do "$w/verify" "$w/e8" "$w/cert.84ray" 8 4 $i 7 & done; wait   # 7, ray
```

The last two arguments are a shard and the number of shards. No line may start with `FAIL`. The star part takes seconds, the ray part up to a few minutes. A certificate has a header `index bases GC|NODES` and then one cell per line: `kind side k sets` with kind 0 free, 1 P7, 2 P7*, side 1 for the dual, `k` contracted labels and one set of labels per target, all as masks. Deleting the last cell of the P7 certificate must give `FAIL`.

To repeat the search, compile `star.cpp` and `ray.cpp` with `-DNN=8 -DRR=4` (8 3, 7 3, 6 3) and run `star START STEP 3000 1 1 < list`, where the last argument 1 allows gammoid cells only and 3 adds P7 and P7*. For the eight-point rank-four types that remain use `star … 6000 1 3` and then `ray … 4000 1 3`. `STUCK` proves nothing. Types 58 and 130 of rank three and 201 of rank four remain. On M(K₄) both searches must end `STUCK`. In the search output the index, number of bases and status follow some counters. The order in which types are read seeds the generator.

## Nine elements

This uses the seven nodes of [gcnine](../gcnine/README.md) that are in the class. `$w/n462` lists the 462 types marked `NODES` there, in the order of `$w/rest`.

```text
sed 's/growNode(1+t%(kinds-1),/growNode(proven[t%7],/; s/^mt19937_64 rng;/const int proven[7]={1,2,3,6,8,9,10};\
mt19937_64 rng;/' ../gcnine/cells.cpp > ../gcnine/proven.cpp        # delete afterwards
c++ -O3 -std=c++17 ../gcnine/proven.cpp -o "$w/proven"
for i in 0 1 2 3 4 5; do "$w/proven" $i 6 3000 1 < "$w/n462" > "$w/p$i" & done; wait
for i in 0 1 2 3 4 5; do "$w/check" "$w/n462" "$w/p$i" 9 4 0 1 & done; wait
```

This gave 285 `NODES` and 177 `STUCK`. All 285 were verified (44, 47, 50, 45, 48 and 51 per shard). The certificates are not stored.
