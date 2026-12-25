import numpy as np, itertools
def group_tables(d):
    pts = list(itertools.product((0,1), repeat=d)); idx = {p: i for i, p in enumerate(pts)}
    T = []
    for perm in itertools.permutations(range(d)):
        for flip in itertools.product((0,1), repeat=d):
            T.append([idx[tuple(p[perm[i]] ^ flip[i] for i in range(d))] for p in pts])
    return pts, np.array(T, dtype=np.int64)
def canon(T, S):
    """S: list of point indices; returns canonical bitmask (int) of the orbit"""
    if not S: return 0
    im = T[:, S]                       # g x |S|
    masks = np.zeros(len(T), dtype=object)
    w = (np.int64(1) << im.astype(np.int64))  # works for <= 62 points
    m = w.sum(axis=1) if T.shape[1] <= 62 else None
    return int(m.min())
