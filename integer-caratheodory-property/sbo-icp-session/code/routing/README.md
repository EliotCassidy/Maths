# Two trees and a matching problem per block

[Proof and limits](../../subagents/routing_REPORT.md). Run from this directory. Use Python 3.10+ and a C++17 compiler with signed 128-bit arithmetic. Keep assertions on. No solver is required.

```sh
work=$(mktemp -d)
timeout 880 sh run.sh > "$work/cover"
diff -u cover.txt "$work/cover"
timeout 20 python3 -B verify.py > "$work/results"
diff -u expected.txt "$work/results"
```

- [seed.py](seed.py) reads records B and G of [the marked data](../marked/seeds.json). Only B's first matroid and a new permutation are used for the infinite family. It builds each matching graph from diagonal edges and three turns. Endpoint enumeration must agree with the rank inequalities.
- [run.sh](run.sh) first checks the two seed matroids, both G partners and all four edge matroids with [sbo.cpp](../ngam/sbo.cpp). The eight lines in [cover.txt](cover.txt) must show zero failures. Closure under the operations for the general family is proved in the report.
- The script then runs [the JA checker](../adaptive/cover.cpp) on both local matching polytopes, in each of two edge orders. Each invocation covers q = 1 through 12 without sharding. Each must give zero failures. The same checker is used throughout. See [the arithmetic audit](../../subagents/adaptive_REPORT.md#finite-covering-and-arithmetic) for the infeasibility identities and [the negative control](../adaptive/README.md).
- [verify.py](verify.py) checks the finite inputs used in the hand proofs. It verifies all cyclic flats of the seed partners, their cut and level tests, the conflict graphs and the rank-three minors of every possible representation. It checks all pairs of transfer subsets of the four-block paths by block counts, then compares the actual local outputs against the matching construction in every compatible state. [Expected results](expected.txt) include the sum of products counting common bases. There is no enumeration over t in the all-t proof.

The earlier [marked verification](../marked/README.md) can be rerun for G's original split-rigidity certificates. The new lower bound on lifts of G uses only its explicit common bases.
