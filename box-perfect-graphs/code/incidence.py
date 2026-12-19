"""Recognition, realization and perfect-host verification of parity pairs.
The MWSS callback takes an integer weight tuple and returns a stable bitmask.
It must maximize weight on the given perfect host, including with negative
weights (delete those vertices). No graph enumeration in the verifier.
"""
from itertools import combinations

import networkx as nx
import sympy as sp


def insert(pivots, x):
    while x:
        i = x.bit_length()-1
        if i not in pivots:
            pivots[i] = x
            return True
        x ^= pivots[i]
    return False


def incidence(k, columns):
    """Are these marked neighbourhoods, given as k-bit masks, realizable?"""
    if k < 3 or any(not 0 < c < 1 << k or c.bit_count()%2 for c in columns):
        return False
    pivots = {}
    total = parity = 0
    for c in columns:
        insert(pivots, c)
        parity ^= c
        total += c.bit_count()
    return len(pivots) == k-1 and not parity and total%4 == 2


def realize(k, columns):
    """Mark 0,...,m-1. Attach one private ear for each selected row."""
    if not incidence(k, columns):
        raise ValueError('not a parity incidence graph')
    m = len(columns)
    H = nx.complete_graph(m)
    rows = []
    for i in range(k):
        neigh = [j for j, c in enumerate(columns) if c >> i & 1]
        H.add_edges_from((m+i, j) for j in neigh)
        rows.append((1 << (m+i)) | sum(1 << j for j in neigh))
    return H, (1 << m)-1, rows


def saturated_binary_basis(rows):
    """Reduce an independent integral row family after removing factors of 2."""
    rows = [list(row) for row in rows]
    while True:
        pivots = {}
        for i, row in enumerate(rows):
            x = sum((a%2) << j for j, a in enumerate(row))
            which = 1 << i
            while x and x.bit_length() in pivots:
                y, mask = pivots[x.bit_length()]
                x ^= y
                which ^= mask
            if not x:
                idx = [j for j in range(i+1) if which >> j & 1]
                rows[i] = [sum(rows[j][k] for j in idx)//2 for k in range(len(row))]
                break
            pivots[x.bit_length()] = x, which
        else:
            return {k-1: v for k, (v, _) in pivots.items()}


def transversal_space(n, rows, mwss):
    """Return binary difference space pivots, or None if no transversal."""
    w = tuple(sum(r >> i & 1 for r in rows) for i in range(n))
    s = mwss(w)
    if sum(a for i, a in enumerate(w) if s >> i & 1) != len(rows):
        return None
    directions = []
    normals = sp.zeros(0, n)
    while len(directions) + normals.rows < n:
        B = sp.Matrix(directions) if directions else sp.zeros(0, n)
        # Keep a basis of objectives already proved constant. Choose the
        # new objective from a nullspace basis computed from differences
        # alone, so its bit length is bounded by small-matrix minors.
        h = next(v for v in B.nullspace()
                 if normals.col_join(v.T).rank() > normals.rows)
        factor = sp.ilcm(1, 1, *(a.q for a in h))
        coeff = [int(a*factor) for a in h]
        scale = 1 + sum(map(abs, coeff))
        for sign in (-1, 1):
            t = mwss(tuple(scale*a+sign*b for a, b in zip(w, coeff)))
            d = [(t >> i & 1)-(s >> i & 1) for i in range(n)]
            if sum(a*b for a, b in zip(d, coeff)):
                directions.append(d)
                break
        else:
            normals = normals.col_join(h.T)
    return saturated_binary_basis(directions)


def verify_pair(H, c, rows, mwss):
    """Perfect graph H on range(n). Test the proposed pair, maximal or not."""
    n = len(H)
    if c < 0 or c >= 1 << n or c.bit_count() > n-3:
        return False
    if any(r <= 0 or r >= 1 << n or any(not H.has_edge(i, j)
           for i, j in combinations([i for i in range(n) if r >> i & 1], 2))
           for r in rows):
        return False
    columns = [sum(((r >> i) & 1) << j for j, r in enumerate(rows))
               for i in range(n) if c >> i & 1]
    if not incidence(len(rows), columns):
        return False
    basis = transversal_space(n, rows, mwss)
    return basis is not None and not insert(basis, c)


def forced_vertices(H, c, rows, mwss):
    """Return the forced bitmask for a proposed pair, or None if inadmissible.
    Requires at most (n-|C|+1)(2n+1) calls on the original perfect graph.
    """
    if not verify_pair(H, c, rows, mwss):
        return None
    forced = c
    for v in range(len(H)):
        if c >> v & 1:
            continue

        def avoiding(w):
            # A stable set can always drop a negative-weight vertex.
            return mwss(w[:v] + (-1,) + w[v+1:])

        # Keep the original pair and ambient order. We only restrict the
        # allowed transversals, with no new size test on the smaller support.
        basis = transversal_space(len(H), rows, avoiding)
        if basis is None or insert(basis, c):
            forced |= 1 << v
    return forced
