# Replay for transfers and two compatible nodes

[Report](../../subagents/transfer_REPORT.md) · [Expected output](results.txt)

Run here with Python 3.10+ with assertions, Bash, GNU timeout and C++17.

```sh
set -e
w=$(mktemp -d)
timeout 360 bash replay.sh "$w" > "$w/output"
timeout 5 diff -u results.txt "$w/output"
```

- **Exact instances.** `paired.py` reconstructs type 7 and its relabelling from [the nine-point data](../nine/small.txt), then the transversal families from [the eight paired inputs](../convt/instances/r14.json). It enumerates distinct bases, invokes [sbo.cpp](../ngam/sbo.cpp) for ordinary exchange and strong orderings, and checks all rank inequalities and all common vertices. Both controls are repeated, including the independent KF-P calculations in [point.py](../nine/point.py).
- **Output.** Masks use bit zero for element zero. The SBO count sums unordered base pairs of the two inputs. A move tests an ordered common vertex pair and a changed coordinate. Radius is the largest minimum number of exchanges for a conformal edge transfer preserving jointly tight rows. Cover is the minimum number of subset bounds with strict high-height stops before the first unit event covering all indicated vertices, computed by exact set cover. On a given subset only the tighter bound is retained. The final covers restrict to vertices taking the minimum literals, in coordinate order. Each edge certificate lists both masks, a coordinate and its required bit, a flag for minimum mass, a tight subset mask, the two weights and denominator. All operations use integers or fractions.
- **Proof checks.** `audit.py` constructs small padded matroids by individual extensions and compares with the count formula and every cut. It checks all 36 rank-two matroids on four labelled points, plus a rank-one and a rank-three example. It also checks the compatible row identities on all feasible size tuples through 16 elements, two-cut determinants for totals 2–21 and heights 2–8, intersecting blocker families on three rows per side, and counting constants. These are bounded consistency checks. The unbounded arguments are in the report. The replay does not rerun Theorems D6 or 21, or certify the minor hypothesis for arbitrary inputs.
