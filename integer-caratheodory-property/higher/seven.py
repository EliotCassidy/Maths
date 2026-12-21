"""Exact exclusion of seven-element minimum supports at degree ten.

No optimization package, external data, or stochastic choices are used.
See README.md for the mathematical reduction.
"""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
from argparse import ArgumentParser
from math import gcd

AUDIT = False

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

def dot(a,b):
    return sum(x*y for x,y in zip(a,b,strict=True))

def modular_rank(rows):
    # All matrices queried are binary, with at most seven columns.
    # A minor of order h <= 7 has absolute value <= h^(h/2) < 1009.
    A = [list(row) for row in rows]
    if not A:
        return 0
    assert all(len(r)<=7 and set(r)<={0,1} for r in A)
    base = 0
    for j in reversed(range(len(A[0]))):
        pivot = next((i for i in range(base,len(A)) if A[i][j]%1009),None)
        if pivot is None:
            continue
        A[base],A[pivot] = A[pivot],A[base]
        u = A[base]
        for i in range(base+1,len(A)):
            t = A[i][j]*pow(u[j],-1,1009)
            A[i] = [(x-t*y)%1009 for x,y in zip(A[i],u,strict=True)]
        base += 1
    return base

def rank(rows):
    if AUDIT:
        return modular_rank(rows)
    # Integer elimination over Q. A nonzero pivot is never divided out.
    basis = {}
    for row in rows:
        for i in range(len(row)):
            x = row[i]
            if not x:
                continue
            if i not in basis:
                basis[i] = row
                break
            v = basis[i]
            row = tuple(v[i]*a-x*b for a,b in zip(row,v,strict=True))
    return len(basis)

def restrict(x,indices):
    return tuple(x[i] for i in indices)

def check_rank_five():
    # A putative rank-five support with every five columns independent.
    triples = [x for x in product((0,1),repeat=7) if sum(x)==3]
    checked = 0
    for B in combinations(triples,4):
        if any(dot(x,y)!=1 for x,y in combinations(B,2)):
            continue
        checked += 1
        rows = ((1,)*7,)+B
        assert any(rank([restrict(r,I) for r in rows])<5
                   for I in combinations(range(7),5))
    print("rank-five row choices excluded:",checked)

@lru_cache(None)
def binary_rows(c):
    return frozenset(x for x in product((0,1),repeat=7)
                     if not x[0] and any(x) and not dot(x,c))

def possible_states(k):
    # Hadamard gives |c_i| <= 6. Keep a single sign and ordering.
    for c in combinations_with_replacement(range(-6,7),7):
        if sum(c) or gcd(*c)!=1 or c[-1]<2 or c.count(0)>1:
            continue
        if c>tuple(-i for i in reversed(c)) or rank(binary_rows(c))<5:
            continue
        for extra in combinations_with_replacement(range(7),k-7):
            m = tuple(1+extra.count(i) for i in range(7))
            if any(c[i]==c[i+1] and m[i]>m[i+1] for i in range(6)):
                continue
            if not AUDIT and any(min(u+sign*v for u,v in zip(m,c))==0 for sign in (-1,1)):
                continue
            odd = [i for i in range(7) if c[i]%2]
            if not AUDIT and 2*sum(m[i]==1 for i in odd)>len(odd):
                continue
            yield c,m

def block_vectors(c):
    # A*r = A*frac(j*c/q) because A*c=0.
    H = set()
    for q in set(map(abs,c)):
        for j in range(1,q):
            r = tuple(-(j*x//q) for x in c)
            assert sum(r)>0 and all(0<=q*y+j*x<q for x,y in zip(c,r))
            H.add(r)
    return sorted(H)

def replacements(state,k):
    c,m = state
    H = block_vectors(c)
    # Search a sufficient finite set of identities. A missed identity can
    # only reduce pruning. Every identity used is checked exactly.
    for length in (1,2):
        for blocks in combinations(H,length):
            cost = sum(map(sum,blocks))
            if cost>7:
                continue
            for counts in product(*(range(1,1+k//sum(r)) for r in blocks)):
                if dot(counts,tuple(map(sum,blocks)))>k:
                    continue
                used = tuple(dot(counts,col) for col in zip(*blocks))
                limit = 20 if AUDIT else 10
                for d in range(-limit,limit+1):
                    left = tuple(m[i]-used[i]+d*c[i] for i in range(7))
                    if min(left)<0 or cost+sum(t>0 for t in left)>7:
                        continue
                    keep = tuple(i for i,t in enumerate(left) if t)
                    mult = restrict(left,keep)+tuple(t for r,t in zip(blocks,counts)
                                                     for _ in range(sum(r)))
                    assert sum(mult)==k
                    yield keep,blocks,mult

@lru_cache(None)
def alignments(m,out,sizes):
    # Place target columns in the order of the retained columns and
    # then the new blocks. Order within a block never affects a sum.
    b = 7-sum(sizes)
    starts = set(range(b))
    for length in sizes:
        starts.add(b)
        b += length
    def visit(prefix):
        i = len(prefix)
        if i==7:
            yield prefix
            return
        for j,x in enumerate(m):
            if x==out[i] and j not in prefix and (i in starts or j>prefix[-1]):
                yield from visit(prefix+(j,))
    return tuple(visit(()))

def split_signature(y,order,sizes):
    b = len(order)-sum(sizes)
    old = restrict(y,order[:b])
    counts = []
    for length in sizes:
        counts.append(sum(y[j] for j in order[b:b+length]))
        b += length
    return old,tuple(counts)

def reverse_signature(sig,sizes):
    old,counts = sig
    return tuple(1-t for t in old),tuple(a-b for a,b in zip(sizes,counts))

def relation_edges(state,move,target):
    # For each possible reordering, record all compatible pairs of
    # canonical source and target rows. Require rank five on both ends.
    keep,blocks,out = move
    sizes = tuple(map(sum,blocks))
    c,m = state
    e,t = target
    if sorted(out)!=sorted(t):
        return
    wanted = defaultdict(list)
    for x in binary_rows(c):
        sig = restrict(x,keep),tuple(dot(x,r) for r in blocks)
        wanted[sig].append(x)
        wanted[reverse_signature(sig,sizes)].append(x)
    for order in alignments(t,out,sizes):
        matches = [(x,y) for y in binary_rows(e)
                   for x in wanted.get(split_signature(y,order,sizes),())]
        if len(matches)<5:
            continue
        if rank({x for x,y in matches})>=5 and rank({y for x,y in matches})>=5:
            yield target,order,matches

def prune(states,moves,edges):
    # On a real instance all its coordinate types must survive every pass.
    while True:
        before = sum(len(X) for X in states.values())
        for p in (reversed(list(states)) if AUDIT else list(states)):
            for move in moves[p]:
                cover = set()
                for q,order,pairs in edges[p,move]:
                    if q not in states:
                        continue
                    ok = [(x,y) for x,y in pairs if x in states[p] and y in states[q]]
                    X = {x for x,y in ok}
                    if rank(X)>=5 and rank({y for x,y in ok})>=5:
                        cover.update(X)
                states[p] &= cover
                if rank(states[p])<5:
                    del states[p]
                    break
        after = sum(len(X) for X in states.values())
        print("remaining states and row types:",len(states),after)
        if before==after:
            return

def joint_sets(p,states,moves,edges):
    # Choose ONE decomposition h=u+v shared by all tied identities for h.
    # Canonicalize by the first source column, so the two appended bits
    # record the actual u,v bits in this orientation.
    assert moves[p]
    block, = moves[p][0][1]
    assert sum(block)==2
    families = []
    for move in moves[p]:
        keep,blocks,_ = move
        assert blocks==(block,)
        choices = set()
        for q,order,_ in edges[p,move]:
            if q not in states:
                continue
            for seq in (order,order[:-2]+order[-2:][::-1]):
                allowed = {restrict(y,seq) for y in states[q]}
                allowed |= {tuple(1-i for i in y) for y in allowed}
                R = frozenset(x+bits for x in states[p]
                              for bits in product((0,1),repeat=2)
                              if sum(bits)==dot(x,block) and restrict(x,keep)+bits in allowed)
                if rank({r[:7] for r in R})>=5:
                    choices.add(R)
        families.append(choices)
    intersections = {frozenset.intersection(*group) for group in product(*families)}
    return {R for R in intersections if rank({row[:7] for row in R})>=5}

def smaller_support(R,m):
    # Try all multisets of k columns of the nine-column extension.
    # A solution on a superset of the actual rows also works on those rows.
    for J in combinations_with_replacement(range(9),sum(m)):
        if len(set(J))<7 and all(sum(x[i] for i in J)==dot(x[:7],m) for x in R):
            return J
    return None

def main(k):
    check_rank_five()
    candidates = list(possible_states(k))
    if AUDIT:
        candidates.sort(key=lambda p:p[1])
    moves = {p:sorted(set(replacements(p,k))) for p in candidates}
    S = {p:binary_rows(p[0]) for p in candidates
         if all(len(move[2])==7 for move in moves[p])}
    print("initial states, surviving direct replacements:",len(candidates),len(S))
    edges = {(p,M):[a for q in S for a in relation_edges(p,M,q)]
             for p in S for M in moves[p]}
    prune(S,moves,edges)
    for p in list(S):
        if p not in S:
            continue
        pairs = sorted({M[1] for M in moves[p] if len(M[1])==1 and sum(M[1][0])==2})
        for H in pairs:
            use = [M for M in moves[p] if M[1]==H]
            joint = joint_sets(p,S,{p:use},edges)
            if all(smaller_support(R,p[1]) is not None for R in joint):
                print("joint elimination",p,"row sets:",len(joint))
                del S[p]
                prune(S,moves,edges)
                break
    if k==10:
        assert not S, S
        print("All checks passed.")
    else:
        print("Unresolved seven-column patterns (necessary conditions only):",len(S))
        for p in sorted(S):
            print(p, "possible rows:", " ".join("".join(map(str,x)) for x in sorted(S[p])))

if __name__=="__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--degree",type=int,choices=[10,11,12],default=10,
                        help="10 for the direct check, 11 or 12 for intermediate profiles")
    parser.add_argument("--audit",action="store_true",
                        help="rerun with modular ranks, fewer exclusions, and changed order")
    args = parser.parse_args()
    AUDIT = args.audit
    main(args.degree)
