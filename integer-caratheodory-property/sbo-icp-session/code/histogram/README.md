# State weights and private matroid bases

[Theorem J and proofs](../../subagents/histogram_REPORT.md). Run from this directory with Python 3.10+ and assertions enabled. Only the standard library and the repository's `ngam/mlib.py` are needed.

```sh
timeout 30 python3 -B ranks.py
timeout 45 python3 -B core.py
timeout 45 python3 -B growth.py
```

- `ranks.py` enumerates loop sets and parallel classes and checks gcds of full column minors of the degree and total matrix. For four and five labels the independent column counts by size are respectively (6,15,20,12) and (10,45,120,195,162).
- `core.py` verifies strong orderings on the 108-base seed, the seven-point minor, both attachments, connectivity, dimensions, all product cuts, the seven versus three state distributions, and the global saturated simplices at degrees 6 and 903. The non-gammoid implication and closure under 2-sums are in the report.
- `growth.py` reruns the seed check, tests the cyclic flats and checks the first three steps on each core, including the old common bases and the new independent directions. The induction is by hand.

For a separate exhaustive exchange and strong ordering check on the three complete base lists, use the existing C++ checker. All three lines should end in `bad 0` with `matroid 1 SBO 1`.

```sh
work=$(mktemp -d)
timeout 45 c++ -O3 -std=c++17 ../ngam/sbo.cpp -o "$work/sbo"
timeout 45 python3 -B - "$work/input" <<'PY'
from core import D, M, N
import sys
with open(sys.argv[1], 'w') as f:
    for n, W in [(9,D), (14,M), (14,N)]:
        print(n, len(W), *sorted(W), file=f)
PY
timeout 90 "$work/sbo" < "$work/input"
```

## Five labels

[Theorem J5](../../subagents/fivelabel_REPORT.md) uses the same rank checks and a separate example. Run `timeout 45 python3 -B five.py`. This includes the six-point obstruction, all 32 private contractions per side, the two 1,080-base attachments, their 717 common bases and the two decompositions at degree three. To repeat the C++ check above use `from five import M5, N5` and loop over `[(13,M5), (13,N5)]`. The two lines should each give 582,660 pairs and zero failures.
