# Long lines and cuts

See [long_REPORT.md](../../subagents/long_REPORT.md). Run from here with assertions enabled. Python 3, z3-solver 5.5.0.0, cvc5 1.5.0 were used. The two solvers check the same linear real arithmetic encoding. Each job uses a fresh process.

```sh
timeout 30 python3 -B ../oct/local.py
timeout 35 python3 -B cuts.py
for job in ssl dsl dsr ddl pdl pdr psl psr
do
    OCT_CVC5=1 timeout 600 python3 -B long.py "$job" || exit 1
done
```

All eight jobs must print UNSAT for both engines. Refinement counts can vary with model order. A timeout is inconclusive. The P/P case uses Theorem O and its [separate checks](../oct/README.md). Omitting OCT_CVC5 runs only Z3. The first two scripts use the standard library only.
