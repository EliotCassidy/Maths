# A gammoid attached to each of two SBO matroids

## Summary

- **PROVED, Theorem H2.** A sufficient condition for WUC of a pair of 2-sums, each joining an SBO matroid of rank or corank at most three to a gammoid. The two separations may differ. The condition includes cases with both partners connected and non-gammoid.
- **EXACT.** Two connected rank-six non-gammoids on 17 elements with no common product separation satisfy the theorem. Their 3,649 common bases have affine dimension 16.
- **OPEN.** The proof requires a numerical restriction on the gammoid parts, or the more precise matching count test below. It does not settle arbitrary 2-sum pairs.

## Theorem H2 (PROVED)

On the common ground set E take subsets X,Y and put Z = E−(X ∪ Y). Choose distinct glue labels g,h outside E. Let
```
M = A ⊕₂ P,    A on X+g,    P on (E−X)+g,
N = B ⊕₂ Q,    B on Y+h,    Q on (E−Y)+h.
```
Here + adds the named element and the 2-sums are along the displayed glue points, neither loops nor coloops. Assume equal total rank, A and B SBO of rank or corank at most three, and P,Q gammoids. Write a = r(A), b = r(B), s = r(P), t = r(Q), so a+s = b+t.

**If either t ≥ a+|Z| or t+|X ∩ Y| ≤ a, the common bases have WUC and affine ICP in every degree.** In particular two rank-three cores with equally ranked gammoid attachments of rank at least 3+|Z| qualify. The construction preserves SBO by direct matching exchange for gammoids and splicing the exchange arrows through the glue points as in [O2](oct_REPORT.md).

### Construction

Use the full matching representations of [H1 §1](onechoice_REPORT.md), reflecting P to put its ports on the left and leaving Q ports on the right. All nonport vertices are required. The following operations leave only right ports, with port matroid A ⊕ B*.

- For each z in Z join the two corresponding ports by an edge and make both required. The joining edge is used exactly when neither presentation selects z. Thus the two selections of z agree.
- For each element of X−Y keep the Q port as an A port. For each element of Y−X make the P port required and attach a fresh right leaf as a B* port. Its bit is one minus the P selection.
- Make the P port g required and attach a right leaf for g in A. Keep the Q port h as the h port of B*. These two choices implement the opposite glue convention in each 2-sum.
- For each element of X ∩ Y add a required left vertex adjacent to its two new right ports in A and B*. This chooses complementary bits.

Before imposing the port matroid, every full matching induces bases of P,Q agreeing on Z and a freely chosen subset of X ∩ Y. Conversely every such choice lifts. Indeed in each presentation the required internal vertices are covered as before and deleting the joining and leaf edges recovers the corresponding matching. Each A port records the actual A selection and each B* port the complement of the B selection. Consequently after imposing the port matroid the projection onto E gives exactly the common bases. For z use one minus the joining bit. Elsewhere use the appropriate port degree or its complement.

### Count and saturation

Let u and v be the bits of g in the P base and h in the Q base, respectively. Let j be the number selected on Z and i the number selected on X ∩ Y. In an unrestricted full matching the number of A ports covered is
```
c = t − j − v + 1 − u + i.
```
The corresponding number of B elements before complementation is s−j−u+1−v+i. Their difference is t−s = a−b, so the total port count is a+r(B*), as required.

In particular t−|Z|−1 ≤ c ≤ t+1+|X ∩ Y|. The first hypothesis gives c ≥ a−1 and the second gives c ≤ a+1. These are precisely the two orientations of the sufficient cut condition of [H1 §§2–3](onechoice_REPORT.md) on this graph. This proves WUC in edge space. More generally the same conclusion follows whenever the **actual** minimum is at least a−1 or maximum at most a+1 over all the choices above, assuming feasibility.

Projection requires some care since we keep the selections on Z as well as the port data. At fixed common coordinates all port degrees are fixed. In particular the glue degrees are recovered by the local rank equations, using a−x(X) and 1−b+x(Y) for A and B* respectively. The joining edges at Z are fixed too. Thus the fibre is a bipartite graph with prescribed degrees and some fixed edges, by the edge description in H1. Take a vertex of the fibre. Its remaining positive edges form a forest since any cycle would permit alternating perturbations. On the minimal face the absent edges stay zero. Subtract the fixed edges at each vertex and eliminate leaves to obtain all hidden coordinates by integral affine formulas. Saturation and independence therefore descend to the original coordinates as in H1. ∎

## Example (EXACT)

Take X = 0,…,7 and Y = 8,…,15, with Z = {16}. The cores are AG(2,3) with the ninth point used as glue. For P use a transversal on four slots numbered cyclically. Local labels 0,…,7 denote Y in order and each can use its own residue modulo four or the next slot. Label 8 is 16 and can use slot 0 or 2. Label 9 is g and can use slot 1 or 3. Interchange X,Y to define Q. This is a gammoid presentation by arcs to slots. Here t = 4 = 3+|Z|. The unrestricted counts c are exactly 2,3,4,5.

[planes.py](../code/opposite/planes.py) checks exchange and strong base orderings on all base pairs of both factors. Each transversal has 190 bases and each 2-sum has 6,384. Connectedness is checked by the fundamental exchange graph at a fixed base. In both summands of the pair, contracting local labels 0,1,2 of the transversal and deleting all its remaining visible elements except 3 recovers the plane, as checked by exact minor enumeration. Hence neither is a gammoid by the real representability obstruction in [O §1](oct_REPORT.md).

To test product separations enumerate all subsets of sizes 2 through 15 avoiding element 16, one orientation per cut. At each level a missing recombination with a fixed base at that level certifies failure. On survivors compare the number of bases at each level to the product of the two projection cardinalities. The other matroid is obtained by the indicated permutation. Each has five such separations and none is shared. Thus the common-separation reduction does not decide the pair directly. We do not claim split rigidity.

Direct intersection and reconstruction from the two transversal bases agreeing on label 8 give the same 3,649 common bases. Exact affine elimination gives dimension 16. The all-point result uses H2. It inherits the SBO and matching controls of H1.
