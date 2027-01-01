# Checks for the reduction to counts of three

[Hand proof](../../subagents/uniformtail_REPORT.md) · [Expected output](results.txt)

Run here with Python 3.10 or later, a C++17 compiler and assertions enabled.

```sh
set -eu
d=$(timeout 5 mktemp -d)
timeout 30 c++ -O3 -std=c++17 ../ngam/sbo.cpp -o "$d/sbo"
timeout 60 python3 -B replay.py "$d/sbo" > "$d/test"
timeout 5 diff -u results.txt "$d/test"
```

The script imports the two controls and exact rank routines from [seven](../seven/check.py). The compiled verifier tests exchange and strong orderings on the two partners of the opposite-pair control. The C10P test checks the primitive facet and low slacks.

The supplementary arithmetic tests cover degree changes from −4 to 4 and multiplicities 0 through 4 at width two, interval lengths 5 through 100 with slopes from −50 to 50, and even insertions 4 through 200. The cycle inequalities use signed differences from −50 to 50 and counts and insertions from 0 to 50. The cap-two transition check uses 0 to 2 insertions per type.

For the rounding proof the script tests all admissible charge triples with entries from −1 through 14 and all exceptional residues up to the stated ordering for two types. It computes the least compatible slack from the lower bounds and congruence, checks the table and tests the blocking inequalities for three types. The printed residue lists identify the branches left by the argument. They do not certify existence of failures. The proof covers arbitrary integers without relying on these finite ranges.

The degree-thirteen example is checked by enumerating all 15-bit masks, using the rank formula `min(7, |S|, cap + |S outside the capped set|)` for each partner. The script checks the displayed decomposition by integer elimination, lists all zero bases and excludes every triple of them by one slack. The proof gives the strong ordering for both matroids.
