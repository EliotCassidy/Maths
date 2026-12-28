# Cell covers on nine elements

[Report and proofs](../../subagents/gcnine_REPORT.md). Run from this directory with Python 3.10+ without optimization and a C++17 compiler with 128-bit integers and assertions enabled. Matroids are 0/1 strings of the bases in increasing order of masks, as in [nine](../nine/README.md). Follow the census commands there first; below `$w/e9` and `$w/core` are its outputs, `$w/e8` the eight-point rank-four list and `$w/sbo` the SBO test.

| file | purpose |
|---|---|
| `gc.cpp` | search for gammoid covers, prints certificates |
| `cells.cpp` | the same with cells induced from the ten nodes |
| `check.cpp` | independent checker for both certificate formats, 64-bit with overflow checks (`-DWIDE`: 128-bit) |
| `check.py` | the same method with fractions, gammoid certificates only, slow |
| `trees.py`, `count.py` | the 91 cell types, and their labelled counts by generating functions |
| `mkpairs.py`, `runpairs.py` | cell-pair verifier derived from the KF verifier, and its driver |
| `orbits.py` | independent count of relative labellings for every pair |
| `sample.py` | explicit index-one simplices at random points (sampling) |
| `p7.py`, `p7minor.cpp`, `ingleton.cpp` | P7 enumeration, P7 and P7* minors, Ingleton violations |
| `pairs.txt` | output of the full run on all 4,186 pairs |
| `mkcover.sh` | KF verifier without the cutoff at 55 common bases |
| `status.py`, `status.txt` | status of all 2,714 rigid types by base count |

## Rigid types

```sh
set -e
sort "$w/core" | awk '{n=gsub(/1/,"1"); print n, $0}' | sort -k1,1n -k2,2 | cut -d' ' -f2 > "$w/sorted"
for n in p7minor ingleton gc cells check; do c++ -O3 -std=c++17 $n.cpp -o "$w/$n"; done
"$w/p7minor" < "$w/sorted" > "$w/flag"                       # 1,547 ones
paste -d' ' "$w/flag" "$w/sorted" | awk '$1==0{print $2}' > "$w/free"
for i in 0 1 2 3 4 5 6 7; do timeout 6000 "$w/gc" $i 8 20000 1 < "$w/free" > "$w/gc.$i" & done; wait
python3 rest.py "$w/sorted" "$w/free" "$w"/gc.? > "$w/rest"  # types without a GC certificate
for i in 0 1 2 3 4; do timeout 6000 "$w/cells" $i 5 3000 1 < "$w/rest" > "$w/cells.$i" & done; wait
"$w/check" "$w/free" "$w/gc.0" 9 4 0 1                       # likewise for each file
"$w/check" "$w/rest" "$w/cells.0" 9 4 0 1
```

```sh
"$w/ingleton" < "$w/sorted" > "$w/ing"
python3 status.py "$w/sorted" "$w/free" "$w/rest" "$w/flag" "$w/ing" -- "$w"/gc.? -- "$w"/cells.? | diff status.txt -
```

The last two arguments of `check` are a shard and the number of shards. Every type marked `GC` or `NODES` must be verified and no line may start with `FAIL`. The searches are seeded by the position in the input and hence reproducible for the same input file and standard library. `STUCK` proves nothing. Certificates are several megabytes and are not stored here.

For the count over all 52,092 types run `p7minor` on `$w/e9`, keep the 37,745 types flagged 0 in their order, and run `gc $i 7 3000 1` for i = 0,…,6. This gives 36,830 GC and 915 STUCK in under half an hour on seven cores. Checking all of these certificates takes several CPU hours.

## Smaller matroids

Compile with `-DNN=8 -DRR=4` (or 8 3, 7 3, 6 3) and run `cells 0 1 4000 1` on the connected SBO lists from the eight-point generator (`eight R N 1`). The checker takes N and R as arguments. Expect 449, 153, 46 and 14 connected types, all covered. `DISCONNECTED` types are skipped. Deleting the last presentation of each type must make all 46 seven-point checks fail. On M(K₄), string `01111110111111011101` with `-DNN=6 -DRR=3`, the search must end `STUCK` at the uniform point.

## Cell pairs

```sh
python3 trees.py 9 4 > "$w/trees"                 # 91 types
python3 count.py "$w/trees" 9 4                   # ACCEPTED 6136851
cut -d' ' -f3 "$w/trees" > "$w/types"
python3 mkpairs.py "$w/pair"
python3 runpairs.py "$w/pair" "$w/types" 8 > "$w/pairs"
diff pairs.txt "$w/pairs"
python3 orbits.py "$w/types" "$w/pairs"           # COMPLETE
python3 sample.py "$w/types" 3000 11
python3 p7.py
```

The run on all pairs takes a few CPU hours. Its last line must start `ALL VERIFIED`. A pair line gives the two types, orbits, orbits of dimension below eight, JA fallbacks, failures, dictionary nodes, and the directly settled and all domains in dimensions eight and seven.
