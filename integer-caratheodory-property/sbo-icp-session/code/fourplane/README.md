# Exact checks for four exceptional elements

[Proof](../../subagents/fourplane_REPORT.md) · [Expected output](results.txt) · [Three-exception proof](../../subagents/threefree_REPORT.md)

Run in this directory with Python 3.10 or later, assertions enabled, and a C++17 compiler.

```sh
set -eu
d=$(timeout 5 mktemp -d)
timeout 30 c++ -O3 -std=c++17 ../ngam/sbo.cpp -o "$d/sbo"
timeout 60 python3 -B replay.py "$d/sbo" > "$d/test"
timeout 5 diff -u results.txt "$d/test"
```

[replay.py](replay.py) is supplementary. The theorems use hand proofs.

* For Lemma 2 enumerate twice the displacement from the center. A residue class modulo four specifies the target parity. Test all eight possible classes in each of the five minimal width profiles used by the proof, and verify the missing class in the integral-center example. A second check takes every independent triple of nonzero sum-zero generators with entries between −2 and 2, up to reversing each sign and permuting generators. Each profile is tested against its exact subset-sum intervals.
* Check all sixteen rank traces on the four elements after eliminating a singleton or a pair. With the 12|34 equation the traces 14 and 23 are the two excluded traces for the parameter choice in Corollary 3.
* For four degree-15 examples, reconstruct all common bases from the two caps, compute both ranks on every proper nonempty set and check all low restrictions and the given independent decompositions. Masks use bit i for element i. The proof in §7 constructs a strong ordering for each partner. The fourth example tests the limits of the restriction test.
* For the seven-element pair, check both matroids and all strong orderings required for SBO using the [C++ verifier](../ngam/sbo.cpp). Enumerate all multisets of common bases in degrees 8, 10 and 12. For each demand with at most three high minority counts, keep every other bit as a low row. Test Lemma 4 for one appended vector of degree zero given by each distinct oriented difference in sorted base order that vanishes on the budget-three rows. Compute the rational independence and binary selection alternatives separately over all supports. The output counts demand and direction pairs. The alternatives can both hold.
* In the binary direct sum in Theorem 5, use every possible dimension of the two kernels and the complement allowed by the two rank bounds. Enumerate pairs of sets invariant under their respective kernels, containing zero and intersecting only at zero. Verify disjointness away from zero after projection. This covers 759 pairs in the chosen coordinates.
* For the same seven-element pair in degrees 8, 10 and 12, enumerate all demands with exactly four exceptional elements and all nontrivial coordinate splits. Cut the integer lattice by the tight equations of both children using Euclidean column operations to compute the reduction of the local direction lattice. Check (9) against all integral splits, then test for an independent decomposition inducing each qualifying split. On low elements use the variant with one child of degree at most seven and at most three positions needing exemption in the other. The 42,900 qualifying splits on exceptions all have local dimension zero. Of 15,401 qualifying splits on low elements, one has local dimension one. Higher local dimensions in Theorem 5 are covered by the proof.
* Check the segment family of §7 for degrees 8 to 102 by direct enumeration of the integer splits, verifying the two endpoint mixtures after doubling and checking homogeneous independence of the displayed support. The argument for every degree in the family is in the proof.
* The [shared routines](../seven/check.py) provide integer elimination, the C++ wrapper, and the opposite-pair and C10P controls.
