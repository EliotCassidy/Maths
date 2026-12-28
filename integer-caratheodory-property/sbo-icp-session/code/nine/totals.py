"""Summarize the 284 two-line logs. These are counts of ordered pair orbits
for the indicated ordering of the types, with no side swap on diagonal pairs."""
from collections import Counter
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

rows = sys.stdin.read().splitlines()
assert len(rows) == 2*284
categories = {name:Counter() for name in ("small", "additional", "minor", "all")}
for line, hist in zip(rows[::2], rows[1::2]):
    t = line.split()
    i,j = int(t[0]),int(t[2])
    which = ["small" if j < 12 else "additional", "all"]
    if i in (7,9,10) and j in (7,9,10):
        which.append("minor")
    assert t[13:15] == ["failed","0"]
    sizes = {int(k):int(v) for k,v in (p.split("=") for p in hist.split())}
    clean, total = map(int,t[16].split("/"))
    first, facets = map(int,t[18].split("/"))
    assert total == sum(sizes.values())
    for name in which:
        c = categories[name]
        c.update(sizes)
        c.update(total=total, clean=clean, facets=facets, direct=first, adaptive=int(t[12]))
for name,c in categories.items():
    sizes = sorted(k for k in c if isinstance(k,int))
    print(name, *(f"{k}={c[k]}" for k in ("total","clean","facets","direct","adaptive")))
    print("range",min(sizes),max(sizes),"at most 55",sum(c[k] for k in sizes if k<=55))
