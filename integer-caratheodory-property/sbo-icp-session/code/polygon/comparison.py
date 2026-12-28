"""One comparison point serves both tests in each JY example."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'residual'))
with redirect_stdout(StringIO()):
    import example as jy

if not __debug__:
    raise RuntimeError("Enable assertions")

for k, z in [(28, 12), (42, 18)]:
    w = (z, 0, z, 0)+(z//2,)*8
    if k == 28:
        data = jy.info
        for (ids, demands), arr, orig in zip(jy.parts, jy.lift(z, w), jy.links, strict=True):
            assert all(0 <= v <= z and 0 <= t-v <= k-z for v, t in zip(arr, jy.add(orig)))
            assert tuple(sum(arr[j::3]) for j in range(3)) == tuple(z*d for d in demands)
            for i, t in enumerate(ids):
                assert w[t]+sum(arr[3*i:3*i+3]) == 2*z
    else:
        data = [((24, 12, 24, 24), (12, 11, 1))]+[((24, 24, 18, 18), (17, 17, 2))]*2
    orig = sum((p for p, caps in data), ())
    for ids, count in [(jy.D, 2), (jy.E, 4)]:
        assert sum(orig[t] for t in ids) == k*count
        assert sum(w[t] for t in ids) == z*count
    for i, (p, caps) in enumerate(data):
        t = w[4*i:4*i+4]
        assert sum(t) == 2*z and sum(p) == 2*k
        assert all(0 <= v <= z and 0 <= b-v <= k-z for v, b in zip(t, p))
        d = tuple(t[0]+t[j]-z for j in (2, 3, 1))
        D = tuple(p[0]+p[j]-k for j in (2, 3, 1))
        m = tuple(max(0, a-max(0, b), min(0, b)-a) for a, b in zip(d, D))
        assert all(x <= c for x, c in zip(m, caps)) and d[2] == m[2] == 0
        if i:
            assert z <= min(min(p), k-max(p))
        else:
            assert p[3] == k-z and t[3] == 0
        print(k, z, i, t, 'd', d, 'D', D, 'losses', m)
