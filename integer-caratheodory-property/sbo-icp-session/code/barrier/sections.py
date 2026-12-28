"""Enumerate exact two-dimensional sections with z exceeding a free mass."""
from collections import Counter
from itertools import product


if not __debug__:
    raise RuntimeError("Enable assertions")


def examine(z, x, p, q, beta, gamma, g, stats):
    # w_B = (z-x,x,y,z-y), w_C = (z-y,y,t,z-t).
    # At mass 2z the corresponding right totals have first entries z+p,z+q.
    # B,C each omit first+third and retain first+fourth with caps b,g.
    SB, SC = z-abs(p), z-max(abs(p), abs(q))
    b = SB-beta
    yl = max(0, p, z-x-max(0, -p)-b)
    yh = min(z, z+p, z-x-min(0, -p)+b)
    tl, th = max(0, q), min(z, z+q)
    low = z-max(0, -p-q)-g
    high = z-min(0, -p-q)+g

    def inside(y, t):
        return yl <= y <= yh and tl <= t <= th and low <= y+t <= high

    def safe(y, t):
        return (min(0, p)-beta <= y-x <= max(0, p)+beta and
                min(0, q-p)-gamma <= t-y <= max(0, q-p)+gamma)

    def pins(y, t):
        fb = min(x, z-x, y, z-y)
        fc = min(y, z-y, t, z-t)
        m = max(0, z-x-y-max(0, -p), x+y-z-max(0, p))
        n = max(0, z-t-y-max(0, -p-q), t+y-z-max(0, p+q))
        assert m <= b and n <= g
        return (y == x and fb > 0 and m+fb <= b,
                y == t and fc > 0 and n+fc <= g)

    # Keep only sections with the joint zero in their interior.
    if not (yl < x < yh and tl < x < th and low < 2*x < high):
        return
    corners = set(product([yl, yh], [tl, th]))
    for h in (low, high):
        corners.update((y, h-y) for y in (yl, yh))
        corners.update((h-t, t) for t in (tl, th))
    corners = sorted((y, t) for y, t in corners if inside(y, t))
    stats['sections'] += 1
    if any(safe(y, t) for y, t in corners):
        stats['corner'] += 1
        return
    if all(pins(x, x)):
        stats['joint'] += 1
        return
    # Look for one pin on an edge. At a C pin no C pair row can be tight.
    answers = []
    for t in (tl, th, low-x, high-x):
        if inside(x, t) and safe(x, t) and pins(x, t)[0]:
            answers.append((x, t, 'B'))
    for y in (yl, yh, tl, th):
        if inside(y, y) and safe(y, y) and pins(y, y)[1]:
            answers.append((y, y, 'C'))
    assert answers, (z, x, p, q, beta, gamma, g, corners)
    stats['boundary'] += 1
    if (z, x, p, q, beta, gamma, g) == (24, 6, -2, 2, 2, 12, 13):
        print('example corners', corners, 'joint pins', pins(x, x), 'boundary', answers)


stats = Counter()
for z in range(6, 25):
    for x in range(2, z//2+1):
        for p in range(-x+1, 0):
            for q in (-p, 0, p):
                for beta in range(1, x):
                    for gamma in range(x+beta, z-max(abs(p), abs(q))):
                        for g in range(z-gamma, z-max(abs(p), abs(q))):
                            examine(z, x, p, q, beta, gamma, g, stats)
print(sorted(stats.items()))
