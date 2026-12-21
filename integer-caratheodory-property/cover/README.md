# Searching for points outside every unimodular simplex

These experiments look for a counterexample to the general question. They are **evidence only**. They found none and prove nothing.

Let $P$ be the common-base polytope of a pair of strongly base orderable (SBO) matroids. If every point of $P$ lies in a simplex of common bases whose homogenized columns generate the lattice spanned by all common bases, then every sum of common bases has an independent decomposition. With integer decomposition, which holds for SBO pairs, this gives affine ICP in every degree. So a pair failing ICP leaves some point uncovered.

* [`sample.cpp`](sample.cpp) draws random SBO pairs from paving matroids, their duals, sums, truncations and matroids induced through bipartite graphs. It starts at a point in a simplex of large determinant and pivots between simplices containing the point until one has determinant one.
* [`climb.cpp`](climb.cpp) changes both matroids step by step to lower the proportion of unimodular simplices among all simplices containing the point. It also starts from the affine plane $AG(2,3)$ and its deletion. An uncovered point would be printed as `CAND`. With seed 0 it runs a control, the [degree-20 binary obstruction](../higher/binary_obstruction.py), which it recognizes as uncovered.

| Run | Pairs or evaluations | Outcome |
|---|---:|---|
| `sample`, 35 seconds each, seeds 101–103, 7 to 10 elements | 242,126 pairs, 8,207,094 walks | Every walk reached a unimodular simplex, in at most 13 steps. Determinants up to 55, dimensions 6 to 9 |
| `climb`, 40 seconds each, seeds 201–203, 8 to 10 elements | 4,268 evaluations | No uncovered point. Lowest proportion 0.530 |
| `sample`, rank and corank at least four, 45 seconds each, seeds 401–403, 8 to 11 elements | 193,473 pairs, 6,538,680 walks | Every walk reached a unimodular simplex, in at most 13 steps. Determinants up to 243, dimensions 6 to 10 |
| `climb`, rank and corank at least four, 45 seconds each, seeds 501–504, 8 to 10 elements | 4,913 evaluations | No uncovered point. Lowest proportion 0.500 |

The last two rows matter most, since the [rank-three draft](../matroids/rank_three.md) covers smaller rank and corank.

Earlier runs gave the same outcome on about 290,000 further pairs, with lowest proportion 0.446 in about 6,000 evaluations. Runs stop after a fixed time, so counts vary between machines. Pivots use floating-point arithmetic. A reported candidate would need an exact check.

~~~sh
clang++ -O3 -std=c++17 sample.cpp -o sample && ./sample 101 35 7 10
clang++ -O3 -std=c++17 climb.cpp -o climb && ./climb 0 1 7 8 && ./climb 201 40 8 10
python3 transversal.py
~~~

The arguments are seed, seconds, least and greatest number of elements, and optionally the least rank and corank (default 3). See the [recorded output](results.txt).

## Why reduction to gammoids is not enough

If $w\in kB(N_1)\cap kB(N_2)$ for gammoids with $\mathcal B(N_i)\subseteq\mathcal B(M_i)$, then ICP for two gammoids gives an independent decomposition of $w$ for $M_1,M_2$. Strong base orderability provides such $N_i$ for a sum of two bases, since a strong exchange bijection describes a transversal matroid. It is natural to ask whether this always works.

It does not work with transversal matroids $N_i$. The affine plane $AG(2,3)$ is SBO, but the vector $(1,\dots,1)$ at $k=3$ is in no $3B(N)$ with $N$ transversal and $\mathcal B(N)\subseteq\mathcal B(AG(2,3))$. The same holds for $AG(2,3)$ minus a point with $w=(3,\dots,3)$ at $k=8$. [`transversal.py`](transversal.py) checks this by running through all presentations by three sets. Gammoids which are not transversal were not tested. This is an obstruction to one method. Both examples have rank three and satisfy ICP with any SBO partner of rank three by the [rank-three draft](../matroids/rank_three.md).
