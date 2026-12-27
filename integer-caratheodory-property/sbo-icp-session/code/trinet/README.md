# Three active rank-three summands

[Theorem T3](../../subagents/trinet_REPORT.md) is a reduction of the three-summand problem. In the case with one critical line in each summand, the removal step always works.

Use Python 3.13 with z3-solver 5.5.0.0 and cvc5 1.5.0, assertions enabled, from this directory.

```sh
timeout 90 python3 -B single.py
timeout 30 python3 -B charges.py
```

The first command must give UNSAT in both engines. It checks one symbolic table on all 27 count vectors, with arbitrary positive real demands below two. The second checks two systems of weight inequalities and the local exchange calculation on 36 ordered triangles in the seven-point core. Both scripts reuse the SMT assertion exporter in ../multi/marked.py. Z3 and cvc5 check the same encoding. The proof of the weighted inequality and the reasons that the final table cannot occur are in the report.
