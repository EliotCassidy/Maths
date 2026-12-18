"""Helpers for the 9-vertex census (cens9_*): fast graph6 <-> bitmask adjacency, vertex deletion,
batch canonical labelling with nauty-labelg."""
import subprocess


def g6_decode(s):
    s = s.strip()
    n = ord(s[0]) - 63
    bits = []
    for ch in s[1:]:
        v = ord(ch) - 63
        for k in range(5, -1, -1):
            bits.append((v >> k) & 1)
    adj = [0] * n
    idx = 0
    for j in range(1, n):
        for i in range(j):
            if bits[idx]:
                adj[i] |= 1 << j; adj[j] |= 1 << i
            idx += 1
    return n, adj


def g6_encode(n, adj):
    bits = []
    for j in range(1, n):
        for i in range(j):
            bits.append((adj[i] >> j) & 1)
    while len(bits) % 6:
        bits.append(0)
    out = [chr(n + 63)]
    for k in range(0, len(bits), 6):
        v = 0
        for b in bits[k:k + 6]:
            v = (v << 1) | b
        out.append(chr(v + 63))
    return "".join(out)


def delete(n, adj, v):
    """adjacency of G - v, vertices renumbered in order"""
    out = []
    lo = (1 << v) - 1
    for u in range(n):
        if u == v: continue
        a = adj[u]
        out.append((a & lo) | ((a >> (v + 1)) << v))
    return n - 1, out


def induced(n, adj, keep):
    keep = list(keep)
    pos = {v: i for i, v in enumerate(keep)}
    out = []
    for u in keep:
        a = 0
        for w in keep:
            if adj[u] >> w & 1: a |= 1 << pos[w]
        out.append(a)
    return len(keep), out


def canon(g6list):
    """canonical graph6 strings (nauty-labelg) for a list of graph6 strings, same order"""
    if not g6list: return []
    r = subprocess.run(["nauty-labelg", "-q"], input="\n".join(g6list) + "\n", capture_output=True, text=True)
    out = r.stdout.split()
    assert len(out) == len(g6list), (len(out), len(g6list), r.stderr[:500])
    return out


def edges_of(n, adj):
    return [(u, v) for u in range(n) for v in range(u + 1, n) if adj[u] >> v & 1]


def to_nx(n, adj):
    import networkx as nx
    G = nx.Graph(); G.add_nodes_from(range(n)); G.add_edges_from(edges_of(n, adj))
    return G


def cycle_g6(n, comp=False):
    adj = [0] * n
    for i in range(n):
        for j in range(n):
            if i != j:
                e = (j - i) % n in (1, n - 1)
                if e != comp: adj[i] |= 1 << j
    return g6_encode(n, adj)
