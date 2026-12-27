# Four critical lines

[Theorem T4](../../subagents/double_REPORT.md) treats the distribution (2,1,1) of critical lines when the single-line demands sum to at least two.

From this directory use Python 3.13 with z3-solver 5.5.0.0 and cvc5 1.5.0 and keep assertions enabled.

```sh
timeout 180 python3 -B four.py
```

Expect UNSAT first from Z3, then from cvc5 on the same assertions, via the exporter in ../multi/marked.py. Rational model choices can affect the number of intermediate steps. The test only needs a subset of the proved inequalities to exclude all tables.

For the additional hand exclusion in §5 run `timeout 30 python3 -B levels.py`. It checks the unit jumps and the two final linear cases. Expect “All step comparisons passed”. The 72-row test itself uses only the conditions of §§1–3.
