# Independent re-enumeration for the companion

[Manuscript](../../../papers/common-bases.pdf) · [Proof audit](../../subagents/companion_REPORT.md) · [Expected output](results.txt) · [Original finite proof](../shared6/README.md)

These checks use Python 3.10+ and the standard library, with assertions enabled. Both programs generate their inputs locally. They import no project modules and read no files. The expected output is used only by the final comparison.

```sh
set -eu
out=$(timeout 5 mktemp)
timeout 15 python3 -B local.py > "$out"
timeout 300 python3 -B audit.py >> "$out"
timeout 5 diff -u results.txt "$out"
```

## Lemma 9.1

[local.py](local.py) fixes the two distinct pairings after contracting one of the two private elements and requires each shared element to survive after contracting both. This determines all triples except the four triples of shared elements. The basis exchange axiom accepts one of the 16 completions. A direct spanning-tree calculation identifies it with the cycle matroid of $K_4$ and checks the failed strong ordering used in §9.

A second loop checks the loss formula over all three pairings, sizes 2, 3 and 4, every state and six caps from $-1$ through 4. Lower caps give the same affine expression. Higher caps cannot bind. The 900 tests include both the affine cases and the pointwise upper bound $|Z|/2$ in the other cases.

## Lemma 11.2

[audit.py](audit.py) repeats the enumeration without the original compressed coordinates, list of bases, C++ verifier or output files. This is supplementary to the certificate verification in [shared6](../shared6/README.md). Both computations use the combinatorial reductions proved in the paper.

1. Enumerate normalised ranks on four elements using increments zero or one and submodularity on every square. These local inequalities imply diminishing returns. Test possible transitions by the upward closure of the rank drop. Generate all chain sets recursively at caps 9 and 12 and require identical families before retaining maximal members. Use the same two ordered pairing representatives as the paper.
2. In increasing mask order the first six forms are mass and degrees 1 through 5. Append coordinate forms at positions 0 through 8 for size two, and 0 through 14 except 9 for size three. Positions start at zero. Integer elimination using only unit pivots certifies the starting determinant. Dropping the first six rows of the inverse gives a map with kernel precisely the fixed forms. Its values identify duplicate rank rows modulo those forms. Each stored representative keeps its actual scale.
3. At each visited basis distribute the noncoordinate forms over both sides in every compatible way. Take the union of possible entering forms. For each entrant compute the ordinary ratio test by cross multiplication and compare the coefficient vectors of the infinitesimal polynomials lexicographically. A missing positive denominator means the step is unbounded. Store newly reached bases by their sets of forms. The connectivity argument on page 16 proves that this traversal covers every compatible positive basis.
4. For a pivot let $D$ be the old absolute determinant, $r$ the released row of the scaled inverse and $v$ the incoming column. Write $a=r v$. The new absolute determinant is $|a|$ and the new released row is $\operatorname{sign}(a)r$. Every other stored row $s$ becomes

$$
\frac{|a|s-\operatorname{sign}(a)(s v)r}{D}.
$$

   Multiplication against the new columns proves the update. Each division is checked. The positive traversal and the negative blocking pivots both use this formula, with arbitrary-precision integers.

5. For each nonunit basis and each valid assignment, test whether one release succeeds for every negative blocker. For the remaining assignments check depth two. A blocker with derivative $-1$ gives a unit child immediately. For every other blocker keep its assigned side when passing to the child. Zero moves and infeasible abstract branches are covered by the same sufficient test.

The four runs reproduce 171,983 positive bases, 2,166,012 directed bounded pivots, 3,159 nonunit bases and 3,889 assignments on nonunit bases. Exactly 29 assignments require depth two **under this sufficient test**. These counts describe the finite systems in the proof. They count neither matroid pairs nor failures of ICP.
