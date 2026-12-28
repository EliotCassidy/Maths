# Nine-element pairs

[Report and proofs](../../subagents/nine_REPORT.md). From this directory use Python 3.10+ without optimization and a C++17 compiler with signed and unsigned 128-bit integers. Enable assertions. The two renamed, unused main functions in the earlier enumeration and split sources may produce compiler warnings about implicit returns.

## Census and point

```sh
set -e
w=$(mktemp -d)
timeout 30 c++ -O3 -std=c++17 ../../../matroids/eight/enumerate.cpp -o "$w/eight"
timeout 30 c++ -O3 -std=c++17 generate.cpp -o "$w/generate"
timeout 30 c++ -O3 -std=c++17 ../ngam/sbo.cpp -o "$w/sbo"
# For libc++ on macOS, supply the repository's replacement header.
timeout 5 mkdir -p "$w/bits"
timeout 5 cp ../stdc++.h "$w/bits/"
timeout 30 c++ -O3 -std=c++17 -I"$w" rigid.cpp -o "$w/rigid"
timeout 120 "$w/eight" 4 8 1 > "$w/e8"
timeout 600 "$w/generate" < "$w/e8" > "$w/e9"
timeout 600 "$w/rigid" < "$w/e9" > "$w/core"
timeout 600 python3 -B audit.py "$w/sbo" "$w/e9" "$w/core" > "$w/small"
timeout 5 diff -u small.txt "$w/small"
timeout 20 python3 -B point.py
```

With a native GNU bits/stdc++.h, omit the replacement header steps and the include flag. The last census line should give 52,092 SBO types, 1,748 product, 47,630 cut and 2,714 rigid. The Python audit also checks the graphic control. The point check must give height counts 50, 8, 9 and support eight of index one.

## All-degree cover

```sh
timeout 30 c++ -O3 -std=c++17 cover.cpp -o "$w/cover"
timeout 2400 python3 -B run.py "$w/cover" "$w/core" "$w/logs" 6 > "$w/output"
timeout 5 diff -u results.txt "$w/output"
timeout 5 python3 -B totals.py < "$w/output"
```

The last argument limits concurrent processes. Reduce it to fit the machine. To aggregate a completed directory use `-` in place of the executable. One quick run is `timeout 60 "$w/cover" 0 0 < small.txt`. A full replay takes several minutes. Each two-line record gives the input indices, order of the first automorphism group, number of distinct labelled second sides surviving the filter before taking first-side orbits, total number of orbits for this type pair, shard, JA fallback count, failure count, directly covered domains over all domains at dimensions eight and seven, and feasible dictionary nodes in the single-removal search. The second line gives counts by common-base cardinality. A blank line means no retained orbits. All counts starting with the fallback count are local to the shard. Only pair 3 × 3 uses four shards.

The first twelve types have indices 0 through 11 in the full sorted file. The driver requires 2,714 lines from the census, selects the first 97 and checks the first twelve against small.txt. A line is the indicator string of the bases in increasing order of four-element masks from 0 through 511. With second index 12 or higher the executable enforces the 55-common-base cutoff. The report proves why the remaining input lines need no test for that cutoff.

## Recheck of the lower-dimensional result

The cover uses [D6](../../subagents/alln_REPORT.md). These are the checks rerun for this report. For the independent dimension-six checker see [alln](../alln/README.md).

```sh
for d in 2 3 4 5; do
  timeout 30 c++ -O3 -std=c++17 -DD="$d" ../alln/chk.cpp -o "$w/check"
  timeout 90 "$w/check" "../alln/cert/d$d.txt"
done
timeout 30 c++ -O3 -std=c++17 -DD=6 ../alln/covt.cpp -o "$w/prove6"
timeout 900 "$w/prove6" 800 "$w/newcert" 1 4 > "$w/proof6"
timeout 5 grep 'total 3913) left 0' "$w/proof6"
```

Require four ACCEPTED lines and all 3,913 classes proved. The intermediate counts and times of the threaded prover can vary.
