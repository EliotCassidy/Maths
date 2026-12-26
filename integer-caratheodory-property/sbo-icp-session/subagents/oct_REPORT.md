# Three crossing blocks and two rank-three summands

## Summary

- **PROVED, with an EXACT check.** The proposed requirement in onesided §8 that the two sides admit saturated simplices inducing the same state weights is false, even for two copies of AG(2,3) joined by a 2-sum. At the example point the two sides have seven and three possible distributions respectively, with none in common. A saturated simplex exists globally.
- **OPEN.** This does not refute Conjecture M, WUC or ICP. The general SBO question remains open.

## 1. A failure of equal weights

Use two disjoint copies of the affine plane over the field of three elements, labelled by x + 3y. The bases are the noncollinear triples. The two copies use 4 as the 2-sum point. The following table specifies the capacity-one partition on the remaining sixteen elements. Join the two parts of each of A, B and C into one block. The two internal blocks stay separate. Each local base uses its own copy of 4, denoted D, exactly when the other omits it.

| Side | A | B | C | D | internal | target on 0 through 8, multiplied by 6 |
|---|---|---|---|---|---|---|
| left | 2,6,8 | 1 | 3 | 4 | 0,5,7 | 6,3,1,3,3,0,1,0,1 |
| right | 1 | 3 | 5 | 4 | 0,2,6,7,8 | 6,3,0,3,3,3,0,0,0 |

Omit D on both sides to obtain the global target. The exchange and SBO axioms of the plane are checked on all base pairs in [state.py](../code/oct/state.py). The partition has the blockwise bijection. The 2-sum is SBO by the splicing proof after Corollary U6 in ngam_REPORT. It has the plane as a minor (on the second side fix two elements completing D to a base, contract them, keep one element extending that pair to a base in place of D and delete the rest). The plane is not real representable by Sylvester–Gallai, hence is not a gammoid.

The four local labels A through D all have mass 1/2 on each side. Thus t = 3 and s = 3/2. Every local base at the target contains 0 and selects a pair of labels. On the right these pairs have unique representatives and all six work. A distribution on the pairs with these margins gives equal weights to opposite pairs, by subtracting the sums of complementary margins. Using two different opposite pairs with positive weight gives an affine dependence on the right, since both opposite sums are identical. Independence therefore requires a single opposite pair, a corner of the weight triangle. Complementing the states preserves each corner.

On the left, the three representatives of A have positive mass and are parallel after contracting 0 to the representatives of B, C and D respectively. At any corner, A must always accompany the same other label. This excludes one of its three representatives. Hence **no two independent local supports have matching weights**. Adding the auxiliary bits of the piece construction does not change this argument since they are affine functions of the local block counts. The obstruction even persists in a relative neighbourhood by closedness. For each of finitely many pairs of independent supports the compatible barycentric weights form a compact polytope whose image is closed.

For the global simplex take 0 on both sides and use these left pairs, each once with weight 1/6,

    2 3     6 4     8 1     1 3     1 4     3 4

On the right use the representatives of the complementary labels. Each displayed pair avoids parallelism, so these are common bases after forgetting D. They have the prescribed mean. In any rational combination with integral homogenized image, the first three coefficients are integral by coordinates 2,6,8 on the left. Among the last three, the total minus the left coordinate 1 recovers the last coefficient after subtracting known terms, and similarly coordinate 3 recovers the fifth. The fourth follows by subtraction. These formulas also give independence.

**EXACT check.** Saturation forces all positive coefficients to be multiples of 1/6. The checker enumerates all six-term multisets on each side after discarding fixed coordinates' incompatible vertices, and tests the gcd of maximal minors of the distinct homogenized columns. There are seven different state distributions on the left, three on the right, and no common distribution. The global support passes the same test. This is a failure of a sufficient proof strategy only.
