# Verification for Theorems JC and JC+

[Proof and scope](../../subagents/cycle_REPORT.md). Run from this directory. Use Python 3.10+ with assertions enabled and a C++17 compiler supporting signed 128-bit arithmetic. No solver is required.

```sh
work=$(mktemp -d)
(cd ../routing && timeout 880 sh run.sh) > "$work/cover"
timeout 5 diff -u ../routing/cover.txt "$work/cover"
timeout 20 python3 -B ../routing/verify.py > "$work/seeds"
timeout 5 diff -u ../routing/expected.txt "$work/seeds"
timeout 30 python3 -B verify.py > "$work/results"
timeout 5 diff -u expected.txt "$work/results"
timeout 15 python3 -B replay.py
```

All diffs should be empty. The last line should read `72 protected common bases, determinant 1`.

- The [routing checks](../routing/README.md) verify the input seeds, SBO, product and level tests, non-gammoid minors, the two local matching graphs and their exact JA covers. Both edge orders use the same cover program. See also the [graphic negative control](../adaptive/README.md).
- [verify.py](verify.py) builds the two cycles for 8, 10, 12 and 14 blocks. It groups **all** activation subsets of each partner by block counts. For every compatible state it checks protection, compares the real outputs obtained directly from the seeds with the turn formulas and counts common bases. For eight blocks it also constructs the saturated support in [expected.txt](expected.txt) using the existing lattice code.
- [replay.py](replay.py) checks that support using the standard library only. It reads the seed bounds, lists the physical arcs directly, reverses every subset of transfers on each mask and computes a unit minor by Bareiss elimination. This is an independent point check. The all-points assertion uses JC and the two local covers.
- Split rigidity of the descendants and preservation of the entire intersection follow by the cycle lemma. The programs do not enumerate the descendants or assume split rigidity of the original transfer matroids.
