# For rank-3 M and weight w: is w in k*B(N) for a transversal N with bases(N) subset bases(M)?
# Equivalent: w=w1+w2+w3, |wi|=k, supports Ai with every SDR a basis. Exhaustive over supports via mask assignment.
import itertools,sys
def cover(n,lines,w,k):
    dep=set()
    for L in lines:
        for t in itertools.combinations(L,3): dep.add(frozenset(t))
    # assign each element nonempty subset of {0,1,2}; check SDR condition incrementally; then Hall feasibility
    masks=range(1,8); found=[None]
    A=[0]*n
    def ok(i):
        for a,b in itertools.combinations(range(i),2):
            if frozenset((a,b,i)) in dep:
                m=(A[a],A[b],A[i])
                if any((m[0]>>p[0]&1) and (m[1]>>p[1]&1) and (m[2]>>p[2]&1) for p in itertools.permutations(range(3))): return False
        return True
    def hall():
        for s in range(1,8):
            c=bin(s).count('1')
            if sum(w[e] for e in range(n) if A[e]&~s==0)>c*k: return False
        return True
    def rec(i):
        if i==n: return hall()
        for m in masks:
            A[i]=m
            if ok(i) and rec(i+1): return True
        A[i]=0; return False
    return list(A) if rec(0) else None
seven=[(4,0,1),(4,2,3),(5,0,3),(6,1,2)]
print('7pt split example',cover(7,seven,(11,11,11,11,8,7,7),22))
print('7pt uniform',cover(7,seven,(3,)*7,7))
ag=[t for t in itertools.combinations(range(9),3) if sum(x%3 for x in t)%3==0 and sum(x//3 for x in t)%3==0]
print('AG(2,3) uniform',len(ag),cover(9,ag,(1,)*9,3))
ag8=[t for t in ag if 8 not in t]; print('AG-pt uniform',cover(8,ag8,(3,)*8,8))
