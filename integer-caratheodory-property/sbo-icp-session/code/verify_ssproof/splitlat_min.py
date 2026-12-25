# exact integer echelon form and lattice index (extracted from splitlat.py)
def echelon(M, track=False):
    """Integer row echelon form by unimodular row ops. Returns (H, U, pivots)."""
    M = [list(r) for r in M]
    R = len(M); C = len(M[0]) if R else 0
    U = [[int(i == j) for j in range(R)] for i in range(R)] if track else None
    row = 0; piv = []
    for col in range(C):
        if row >= R: break
        while True:
            nz = [i for i in range(row, R) if M[i][col] != 0]
            if not nz: break
            i0 = min(nz, key=lambda i: abs(M[i][col]))
            M[row], M[i0] = M[i0], M[row]
            if track: U[row], U[i0] = U[i0], U[row]
            done = True
            for i in range(row + 1, R):
                if M[i][col]:
                    q = M[i][col] // M[row][col]
                    M[i] = [a - q * b for a, b in zip(M[i], M[row])]
                    if track: U[i] = [a - q * b for a, b in zip(U[i], U[row])]
                    if M[i][col]: done = False
            if done: break
        if any(M[i][col] for i in range(row, R)):
            piv.append(col); row += 1
    return M, U, piv

def index_of(vecs):
    """[Z^n cap span : lattice gen by vecs] (vecs linearly independent), else None."""
    if not vecs: return 1
    n = len(vecs[0]); m = len(vecs)
    Y = [[vecs[j][i] for j in range(m)] for i in range(n)]
    H, _, piv = echelon(Y)
    if len(piv) < m: return None
    d = 1
    for i in range(m): d *= abs(H[i][i])
    return d

