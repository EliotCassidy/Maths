# Arbitrary parallel classes

See [Theorem R](../../subagents/multi_REPORT.md) for the reduction and meanings of all flags. Run here with assertions enabled. The checks used Python 3.13, z3-solver 5.5.0.0 and cvc5 1.5.0. The first two commands use only the standard library.

```sh
timeout 30 python3 -B ../oct/local.py
timeout 60 python3 -B examples.py
for job in ssli sslo dsli dslo dsri dsro ddli ddlo pdli pdlo pdri pdro psli pslo psri psro ppli pplo
do
    OCT_CVC5=1 timeout 1800 python3 -B marked.py "$job" || exit 1
done
```

The example should give 207 local bases, 874 common bases and dimension 19. Each solver job runs in a fresh process. The first two letters give the local types. The third gives the side of the prescribed bit. The last is i for edge inclusion or o for class omission. Expect UNSAT twice per job. Z3 generates refinements and cvc5 checks the resulting assertion set from scratch. They share the mathematical encoding. Omit OCT_CVC5 for Z3 alone. Solver times and refinement counts can vary. A timeout is inconclusive.
