# Exact checks for JV and JV-I

[Report and proofs](../../subagents/crossing_REPORT.md). Run from this directory with Python 3.10+ and assertions enabled. The earlier cone checks use C++17 and the JR checks require signed 128-bit arithmetic.

```sh
set -e
work=$(mktemp -d)
timeout 160 python3 -B two.py > "$work/two"
timeout 5 diff -u two.txt "$work/two"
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

[two.py](two.py) stores a bit at the first listed end of each edge. The first six-bit example uses the two left edges, the two middle edges, then the two right edges, with the recorded ends at A,A,A,A,B,B. The test enumerates integer child means from orientation sums, tries vertices of the relaxed system and then interpolates on edges if necessary. It uses integer elimination for the ranks and [mlib](../ngam/mlib.py) for the final lattice test. The tests omit two strict caps on different hubs in every case of the two sweeps. Counts of splits include cached subproblems only once. The proof of coverage at real targets is separate. [Expected output](two.txt).
