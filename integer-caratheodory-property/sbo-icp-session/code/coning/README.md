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

## Weak nodes

[Report and proofs](../../subagents/weak_REPORT.md).

| file | purpose |
|---|---|
| `lines.py` | all simple rank-three types without M(K4) up to nine points: finite part and step 1 of Theorem T3 |
| `windows.py` | exact tests of the inequalities of Theorems T3 and SP, and strings for `weak.cpp` |
| `weak.cpp` | exact proof that no interior point outside the given cells is a combination of bad bases |
| `slack.py` | the same for facets only, with other code and other case splits |
| `y8.cells` | the 38 cells inside Y8, in the format `kind side k sets` |

```sh
python3 lines.py 9        # 25 s: types 2 4 8 18 48 218, criterion holds for 2 4 8 18 45 189
python3 windows.py        # 1 s: all steps hold, two windows impossible iff points >= 2 rank + 2
c++ -O3 -std=c++17 -DWIDE weak.cpp -o "$w/weak"
k4=$(python3 windows.py lines 6 013 024 125 345)
p7=$(python3 windows.py lines 7 014 025 135 126 346)
x7=$(python3 windows.py lines 8 015 026 136 456 127 047 357)
x8=$(python3 windows.py lines 8 014 025 135 126 346 037 247 567)
"$w/weak" 6 3 $k4 /dev/null 0 1 100000      # control: ALL BAD, support 7 25 42 52
"$w/weak" 7 3 $p7 /dev/null 0 1 100000      # control: ALL BAD without cells
cat > "$w/p7.cells" <<'END'
0 0 1 173 133 218 128
  0 0 0 101 33 90
  0 0 1 167 24 92 167
  0 0 2 17 403 292 403 328
  0 1 1 133 215 42 80 133
  0 1 2 187 24 33 326 187 326
  0 0 2 167 120 80 167 511
END
"$w/weak" 7 3 $p7 "$w/p7.cells" 0 1 100000  # 14 functionals PROVED
"$w/weak" 8 3 $x8 /dev/null 0 1 1000000     # 16 PROVED, seconds
"$w/weak" 8 3 $x7 /dev/null 0 1 1000000     # 16 PROVED, 12 s
y8=$(cat y8.string)
for g in 0 1 4 6; do "$w/weak" 8 4 $y8 y8.cells $g 100 20000000 & done; wait   # 4 PROVED
python3 slack.py X8; python3 slack.py X7    # second program: HOLDS, 8 s and 19 s
```

Arguments of `weak` are the number of elements, rank, base string, cell file, first functional, step and a limit on the number of systems. Functionals are y₀,…, then 1 − y₀,…. `LIMIT` proves nothing. For Y8 the functionals 0, 1, 4, 6 represent the four orbits. Three of them take seconds and functional 4 takes one to two minutes. `python3 windows.py paving N R SEED` gives random sparse paving matroids for tests of Theorem SP.

`weak.cpp` recomputes every cell from its presentation with the routines of `../gcnine/check.cpp`. That file's test for redundant bounds may not terminate on some degenerate cells, which then crash the program. It never accepts a wrong bound, and none of the cells here are affected.

The list of admissible nodes in `star.cpp` and `ray.cpp` contained Y8 itself until this version. It is only used with a last argument of 6 or more, which no command above uses.
