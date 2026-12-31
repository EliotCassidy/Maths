# Checks for the size-independent repair

**EXACT, supplementary.** [Theorem 8.2 of the companion](../../../theory/oddcycles.tex) is a hand proof. The [report](../../subagents/oddcycles_REPORT.md) explains the argument. Run from here with Python 3.10+ and assertions enabled.

```sh
timeout 30 python3 -B check.py > /tmp/oddcycles.txt
timeout 5 diff -u results.txt /tmp/oddcycles.txt
```

[check.py](check.py) uses integers and exact fractions. It enumerates bijections between disjoint bases of ranks two through seven after common elements are suppressed, with all four symbols active or any one ignored. It checks which pairs to exchange, assuming that a strong ordering is supplied. It computes the incidence determinants for up to four cycles of lengths 3, 5 and 7, and separately solves for the alternating change on cycles through length 19.

For two triangles it tests all 19,683 arrays of joining capacities in {0,1,2}. Even letting each row freely claim any adjacent pair on which it supplies strictly more than half of the two column sums, no array allows all three rows a claim. This tests a necessary condition in the contradiction argument. The final test counts labelled packings of the example in §5 of the main paper before and after the change of tail. See the [expected transcript](results.txt).
