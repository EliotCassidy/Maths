# Exact checks of the hand proof for six symbols

[Proof and audit](../../subagents/joint_REPORT.md) · [Expected output](results.txt) · [Manuscript](../../../theory/shared6.tex)

Use Python 3.10+ without optimisation from this directory. Both scripts use only integer arithmetic and the standard library, importing the rank generators in [whole](../whole/README.md).

```sh
set -eu
out=$(timeout 5 mktemp -d)
timeout 30 python3 -B rows.py > "$out/joint"
timeout 90 python3 -B faces.py >> "$out/joint"
timeout 5 diff -u results.txt "$out/joint"
```

[rows.py](rows.py) tests the local reduction in Lemma 11.1. It forms all 68 labelled ranks on four real symbols, adjoins a free symbol, and uses caps zero through five (all higher caps agree with five). It tries all 20 triples and all 32 active subsets. Each test is written as a lower bound on the private slack, with coefficients on the removed mass and every possible residual triple. Each discarded test is dominated coefficient by coefficient by a retained test or by the bound from the total private count. This comparison allows arbitrary nonnegative real weights. The test verifies both the sign property in (ii) and the overlap inequality and extra mixed-state conditions in (i).

[faces.py](faces.py) checks the last combinatorial steps. It starts with all 2,053 labelled rank-three matroids on six elements. Among the 941 without loops or coloops it imposes two necessary consequences of the free symbol on the local face, proved in §§11.3 and 11.5. This leaves 812 candidate projections per side. The code tries ordered pairs with complementation and exchange of the marker names on side two. It checks which intersections have strictly interior degrees in some representation and which can keep all degrees interior at each hypothetical failed removal. Then it tests necessary line, exchange, direct-sum and pairing conditions from §§11.2–11.5. A pairing assignment may use either no matching or one of the three matchings on each side.

The tests deliberately retain some patterns that need not be realisable. The second test assumes the structural implications proved in the paper. It does not independently prove their matroid hypotheses. Neither program is a premise of Theorem B. The [old finite argument](../shared6/README.md) has a separate replay.
