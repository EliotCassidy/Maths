# Sparse paving SBO × partition matroid with capacities: report of the caps agent

(Work dir `scratchpad/w13`; scripts copied to `code/caps/`. All decisions exact: z3 linear real arithmetic,
Python Fractions, integer determinants. `code/pavpart/plib.py` and `code/general/gpoly.py` reused unmodified.)

**Status: in progress (report written incrementally).**

## 0. Setting

M₁ sparse paving of rank r on E = ⊔_j S_j, M₂ = ⊕_j U(c_j,S_j), Σc_j = r. X = circuit-hyperplanes of M₁ that are
M₂-bases (a code: |x △ x′| ≥ 4). Q = Π_jΔ(c_j,S_j) ∩ {y(E∖x) ≥ 1 : x ∈ X}; vertices = M₂-bases not in X.
Slack s_x(p) = p(E∖x) − 1 = Σ_{e∈x}(1−p_e) − 1. m_v = min(p_e (e∈v), 1−p_e (e∉v)).
x *captures* v iff d = |v∖x| ≥ 3 and s_x < (d−1)m_v (pavpart §6.1); v is a good pyramid apex if no x captures it.
By pavpart §6.1 (face reduction, per-block complementation) the target is: a saturated join at every interior
point of every full-dimensional instance with ≥ 2 blocks, all s_j ≥ 2c_j, some c_j ≥ 2.

(sections follow)
