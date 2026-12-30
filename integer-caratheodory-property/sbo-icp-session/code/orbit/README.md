# Checking Theorem 75 and Corollary 76

Read [the proof](../../subagents/orbit_REPORT.md) for the reduction to finite lists. Python 3.10+ suffices for the search. Use assertions and ordinary unbounded integers. The controls additionally require C++17.

Run from this directory. The larger cases can take several minutes each.

```sh
set -e
w=$(timeout 5 mktemp -d)
timeout 1200 python3 -B check.py > "$w/results.txt"
timeout 1200 python3 -B zero.py >> "$w/results.txt"
timeout 1200 python3 -B rank.py >> "$w/results.txt"
timeout 300 python3 -B audit.py >> "$w/results.txt"
timeout 5 diff -u results.txt "$w/results.txt"
(
  cd ../line
  timeout 30 c++ -O3 -std=c++17 ../ngam/sbo.cpp -o "$w/sbo"
  timeout 90 python3 -B replay.py "$w/sbo" > "$w/controls.txt"
  timeout 5 diff -u results.txt "$w/controls.txt"
)
```

- [check.py](check.py) lists the signatures directly by component mass. Each line in [results.txt](results.txt) gives the coordinate mode with its parameter if applicable, mass, initial number of lists, counts after the parity and ray fixed points, then counts after each separately tracked bit. Counts refer to lists with a nonempty mask, ignoring the number of possible outside parity vectors. In free mode the parameter is the power of two dividing all lattice degrees. In base mode it is R. Zero mode has no parameter.
- [zero.py](zero.py) finishes mass 15 for zero degree on the kernel. It repeats the individual bit tests, requires a possible predecessor inside the remaining set, checks that all surviving tables preserve whole groups and tracks three bit counts at once.
- [rank.py](rank.py) tests the additional hypothesis of closed incidence rank at most nine throughout. Its first two numbers are mass and R. It uses the same fixed points.
- [audit.py](audit.py) is supplementary. It cross-checks the table generator cell by cell for totals through six. For all compatible transitions after the first free mass-13 fixed point it compares both directions of the ray test with a separate rational Gaussian elimination and direct evaluation of the coefficients at the first zero. It shares the signature enumeration with the main proof.
- [The previous replay](../line/README.md) includes K₄, C10P, the merger example and the SBO checks for pair G. No new matroid examples or counterexamples are asserted.

The proof needs only necessary tests. A remaining signature in a larger search would not certify a counterexample.
