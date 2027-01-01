# Checks for the shapes of three and four groups

[Proof](../../subagents/shapes_REPORT.md) · [Expected output](results.txt) · [Previous step](../zerorank/README.md)

Run in this directory with Python 3.10 or later, assertions enabled, a C++17 compiler with OpenMP and GNU timeout. It takes about three minutes on four cores. Most of this is the complete list for total degrees up to twelve.

```sh
set -eu
d=$(timeout 5 mktemp -d)
timeout 1500 sh run.sh > "$d/test"
timeout 5 diff -u results.txt "$d/test"
```

* [shapes.cpp](shapes.cpp) with [core.h](core.h) is **part of the proof**. It lists all shapes of total degree at most twelve, within bounds proved in the report.
* [slopes.py](slopes.py) is **part of the proof**. It treats larger total degree, starting from the slices listed by [slices.cpp](../zerorank/slices.cpp).
* [families.py](families.py) sorts the list into families and exceptions. It recomputes the missed classes with separate code, searches small boxes independently for omissions, and treats the parallelograms of Proposition 3, where it is also **part of the proof**.

Vectors are printed as $(d;u_1,u_2,u_3,u_4)$. Missed classes are printed as the parities of $(d,u_1,u_2,u_3)$, measured from the corner $X$.
