import sys, itertools
L=open('/Users/cassidy/Documents/Maths/sbo-icp-session/code/cand15b.txt').read().split('\n')
n=int(L[0])
def check(bases):
    Bs=set(bases)
    # basis exchange
    for A in bases:
        for B in bases:
            for a in range(n):
                if (A>>a)&1 and not (B>>a)&1:
                    if not any((B>>b)&1 and not (A>>b)&1 and ((A&~(1<<a))|(1<<b)) in Bs for b in range(n)): return 'not matroid'
    # SBO: for all ordered pairs, bijection sigma: A\B -> B\A with A-X+sigma(X) and B-sigma(X)+X bases for all X
    for A in bases:
        for B in bases:
            Ad=[i for i in range(n) if (A>>i)&1 and not (B>>i)&1]; Bd=[i for i in range(n) if (B>>i)&1 and not (A>>i)&1]
            ok=False
            for perm in itertools.permutations(Bd):
                good=True
                for r in range(1,len(Ad)+1):
                    for X in itertools.combinations(range(len(Ad)),r):
                        mx=sum(1<<Ad[i] for i in X); my=sum(1<<perm[i] for i in X)
                        if ((A&~mx)|my) not in Bs or ((B&~my)|mx) not in Bs: good=False; break
                    if not good: break
                if good: ok=True; break
            if not ok: return 'not SBO'
    return 'SBO'
for line in L[1:3]:
    a=list(map(int,line.split())); print('rank',a[0],'bases',a[1],check(a[2:]))
