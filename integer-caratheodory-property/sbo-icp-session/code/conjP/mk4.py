# strict two-sided SBO brute force on M(K4) (edges of K4; bases = spanning trees)
import itertools
E=list(itertools.combinations(range(4),2)); n=6
def acyclic(S):
    par=list(range(4))
    def f(a):
        while par[a]!=a: a=par[a]
        return a
    for i in S:
        a,b=f(E[i][0]),f(E[i][1])
        if a==b: return False
        par[a]=b
    return True
bases=[sum(1<<i for i in S) for S in itertools.combinations(range(n),3) if acyclic(S)]
Bs=set(bases)
def sbo_pair(A,B):
    Ad=[i for i in range(n) if A>>i&1 and not B>>i&1]; Bd=[i for i in range(n) if B>>i&1 and not A>>i&1]
    for perm in itertools.permutations(Bd):
        if all(((A&~sum(1<<Ad[i] for i in X))|sum(1<<perm[i] for i in X)) in Bs and ((B&~sum(1<<perm[i] for i in X))|sum(1<<Ad[i] for i in X)) in Bs
               for r in range(1,len(Ad)+1) for X in itertools.combinations(range(len(Ad)),r)): return True
    return False
bad=[(A,B) for A in bases for B in bases if not sbo_pair(A,B)]
print(len(bases),'bases; failing ordered pairs:',len(bad), bad[:2])
