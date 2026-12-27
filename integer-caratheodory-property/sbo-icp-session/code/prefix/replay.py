"""Standalone verification on 25 elements from the matching presentation."""
from itertools import product, combinations

if not __debug__:
    raise RuntimeError("Enable assertions")

# Positions 0..8 are points and 9..24 are the successive pairs.
points = set(range(9))
pairs = [{i, i+1} for i in range(9, 25, 2)]
left, right = pairs[:4], pairs[4:]
edges = [(0, 0), (0, 4), (4, 0), (1, 0), (0, 1),
         (2, 4), (4, 2), (3, 4), (4, 3)]


def plane_base(S):
    (a, b), (c, d), (e, f) = [(i % 3, i // 3) for i in S]
    return ((c-a)*(f-b)-(e-a)*(d-b)) % 3 != 0


def complete(selected, extra):
    """Match the slots and extra left vertices to symbols and tokens."""
    tokens = [25+j for j in range(5)]
    neighbors = [set() for _ in range(5)]
    for i, j in edges:
        neighbors[i].add(tokens[j])
    for i in range(4):
        neighbors[i].add(max(left[i]))
        neighbors[i+1].add(min(left[i]))
        neighbors += [{min(right[i]), tokens[i+1]}, {max(right[i]), tokens[i]}]
    neighbors = [v & (selected | set(tokens)) for v in neighbors]
    neighbors += [selected]*extra
    matched = {}

    def augment(i, seen):
        for v in neighbors[i]:
            if v in seen:
                continue
            seen.add(v)
            if v not in matched or augment(matched[v], seen):
                matched[v] = i
                return True
        return False

    return all(augment(i, set()) for i in range(len(neighbors)))


def projected():
    """Remaining three left positions must be allocated to distinct plane ports."""
    for choice in product(*[[{min(a)}, {max(a)}, a] for a in pairs]):
        A = set.union(*choice)
        h = len(A)-8
        if h > 3 or not complete(A, h):
            continue
        offers = [range(3) if i < 4 else range(3, 6)
                  for i, selected in enumerate(choice) if len(selected) == 2]
        for R in combinations(points, 3-h):
            for allocation in product(*offers):
                used = set(R+allocation)
                if len(used) == 3 and plane_base(used):
                    yield frozenset(A.union(R))
                    break


def certificate_rows(x, k):
    a, b, c, d = (x[max(pair)] for pair in left)
    e, f, g, h = (x[min(pair)] for pair in right)
    gap = sum(x[9:])-8*k
    return [gap]+[u+3*gap for u in (
        k-a+b-d-e+f-h, d-b+h, d+h-f, a-b, e-f, b-c, f-g, c-d, g-h)]


def determinant(M):
    divisor = 1
    for i in range(len(M)-1):
        j = next(j for j in range(i, len(M)) if M[j][i])
        M[i], M[j] = M[j], M[i]
        for row in M[i+1:]:
            for t in range(i+1, len(M)):
                u = M[i][i]*row[t]-row[i]*M[i][t]
                assert u % divisor == 0
                row[t] = u//divisor
        divisor = M[i][i]
    return abs(M[-1][-1])


Q = set(projected())
assert len(Q) == 15151
for base in Q:
    rows = certificate_rows([int(i in base) for i in range(25)], 1)
    assert min(rows) >= 0 and max(rows) >= 1
plane = [{0, 1, 3}, {2, 5, 6}, {4, 7, 8}, {0, 2, 3}, {1, 2, 3},
         {0, 1, 4}, {0, 3, 4}, {0, 1, 5}, {0, 1, 7}]
words = [{max(u) if t < i else min(u) for t, u in enumerate(left)} |
         {min(u) if t < j else max(u) for t, u in enumerate(right)} for i, j in edges]
support = [u | plane[t//3] for t, u in enumerate(words)]
support += [words[0] | s for s in plane[1:]]
support += [words[0] | u | ({0, 3} if t < 4 else {0, 1}) for t, u in enumerate(pairs)]
assert len(support) == 25 and all(frozenset(v) in Q for v in support)
assert determinant([[1]+[int(i in v) for i in range(24)] for v in support]) == 1
w = [sum(80 if j < 9 else 1 for j, v in enumerate(support) if i in v)
     for i in range(25)]
bounds = certificate_rows(w, 736)
assert min(w+[736-a for a in w]) == 240 and max(bounds) == 118
print(len(Q), 'common bases, unit determinant, degree 736, bounds', bounds)
print('target', w)
