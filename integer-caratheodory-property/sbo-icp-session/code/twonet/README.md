# Two rank-three port summands

[Theorem TN and the exact encoding](../../subagents/twonet_REPORT.md). From this directory use Python 3.13 with z3-solver 5.5.0.0 and cvc5 1.5.0 for the solver jobs. Keep assertions enabled.

```sh
timeout 60 python3 -B ../oct/local.py
timeout 120 python3 -B three.py
for job in dd dt dp dx pt pp tt xp xt xxss xxst xxsl xxtt xxtl xxll
do
  CHECK_CVC5=1 timeout 1200 python3 -B proof.py "$job" || exit 1
done
```

Expect 420 seven-point systems and the 511-set grid check, then common-base counts 1134, 1224 and 40824. Each job must end with both UNSAT results. If no job is named the script runs all cases in one interpreter. Model order may vary.

The QF_LRA encoding uses exact rational models to select further valid clauses. The xx cases additionally check all local exchanges via localpaths.py. The crosscheck function from ../multi/marked.py sends the final declarations and assertions to cvc5. This checks solving with a second engine using the same mathematical encoding. The three examples use the exact bit-mask and rational arithmetic routines in ../ngam/mlib.py.
