import itertools
def is_matroid(bases,n):
    Bs=set(bases)
    for A in bases:
        for B in bases:
            for a in range(n):
                if A>>a&1 and not B>>a&1:
                    if not any(B>>b&1 and not A>>b&1 and ((A&~(1<<a))|(1<<b)) in Bs for b in range(n)): return False
    return True
def is_sbo(bases,n):
    Bs=set(bases)
    for A in bases:
        for B in bases:
            if A>=B: continue   # symmetric condition: check unordered pairs
            d=[i for i in range(n) if A>>i&1 and not B>>i&1]; c=[i for i in range(n) if B>>i&1 and not A>>i&1]
            found=False
            for perm in itertools.permutations(c):
                good=True
                for k in range(1,len(d)):
                    for sub in itertools.combinations(range(len(d)),k):
                        mx=sum(1<<d[j] for j in sub); my=sum(1<<perm[j] for j in sub)
                        if ((A&~mx)|my) not in Bs or ((B&~my)|mx) not in Bs: good=False;break
                    if not good: break
                if good: found=True;break
            if not found: return False
    return True
