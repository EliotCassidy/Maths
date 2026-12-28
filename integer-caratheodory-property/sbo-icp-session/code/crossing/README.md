# Exact checks for JV, JV-I and JW

[JV proof](../../subagents/crossing_REPORT.md) and [JW proof](../../subagents/sequence_REPORT.md). Run from this directory with Python 3.10+ and assertions enabled. The earlier cone checks use C++17 and the JR checks require signed 128-bit arithmetic.

```sh
set -e
work=$(mktemp -d)
timeout 160 python3 -B two.py > "$work/two"
timeout 5 diff -u two.txt "$work/two"
timeout 160 python3 -B three.py > "$work/three"
timeout 5 diff -u three.txt "$work/three"
timeout 15 python3 -B sequence.py > "$work/sequence"
timeout 5 diff -u sequence.txt "$work/sequence"
(cd ../routing && timeout 880 sh run.sh) > "$work/stars"
timeout 5 diff -u ../routing/cover.txt "$work/stars"
timeout 20 python3 -B ../routing/verify.py > "$work/seeds"
timeout 5 diff -u ../routing/expected.txt "$work/seeds"
for d in lanes junction
do
    (cd "../$d" && timeout 850 sh run.sh) > "$work/$d"
    timeout 5 diff -u "../$d/cover.txt" "$work/$d"
done
for t in bypass rounding split
do
    timeout 120 python3 -B "../junction/$t.py" > "$work/$t"
    timeout 5 diff -u "../junction/$t.txt" "$work/$t"
done
```

All diffs should be empty. See [JT](../lanes/README.md) and [JU](../junction/README.md) for the prior arithmetic audits and controls.

[two.py](two.py) stores a bit at the first listed end of each edge. The first six-bit example uses the two left edges, the two middle edges, then the two right edges, with the recorded ends at A,A,A,A,B,B. The test enumerates integer child means from orientation sums, tries vertices of the relaxed system and then interpolates on edges if necessary. It uses integer elimination for the ranks and [mlib](../ngam/mlib.py) for the final lattice test. The original JV tests omit two strict caps on different hubs in every case of the two sweeps. Counts of splits include cached subproblems only once. The proof of coverage at real targets is separate. [Expected output](two.txt).

[three.py](three.py) uses the same enumeration with three missing rows, permitting simultaneous pair equations when both other first caps are full. The degree-twenty path uses the edges in left-to-right order, recording both bits at A on each of the first two links, then at B and C respectively. [Expected output](three.txt).

[sequence.py](sequence.py) checks seven possible route patterns against both physical transfer systems, verifies the mask sums and two facet rows of JW+, and computes all three caps from the full JT facet list at selected module counts. It uses exact fractions and avoids expanding the integer combinations. [Expected output](sequence.txt).
