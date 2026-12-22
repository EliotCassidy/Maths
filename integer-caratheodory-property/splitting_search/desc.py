import sys,itertools as I
line=open(sys.argv[1]).read().split('\n')[int(sys.argv[2]) if len(sys.argv)>2 else 0]
A=[int(x) for x in line.split('A=')[1].split('B=')[0].split()]; B=[int(x) for x in line.split('B=')[1].split()]
w=[int(x) for x in line.split('w=')[1].split('A=')[0].split()]; n=len(w); rho=bin(A[0]).count('1')
L='abcdefghijk'[:n]
s=lambda b:''.join(L[i] for i in range(n) if b>>i&1)
def info(Bs):
    S=set(Bs); nb=[t for t in I.combinations(range(n),rho) if sum(1<<i for i in t) not in S]
    r=lambda X:max(bin(X&b).count('1') for b in Bs)
    loops=[L[i] for i in range(n) if r(1<<i)==0]
    par=[(L[i],L[j]) for i,j in I.combinations(range(n),2) if r(1<<i|1<<j)==1 and r(1<<i) and r(1<<j)]
    # flats of rank rho-1 with > rho-1 elements
    hyp=set()
    for t in I.combinations(range(n),rho-1):
        X=sum(1<<i for i in t)
        if r(X)<rho-1: continue
        cl=X|sum(1<<e for e in range(n) if r(X|1<<e)==r(X)); 
        if bin(cl).count('1')>rho-1: hyp.add(cl)
    return dict(loops=loops,parallel=par,big_hyperplanes=sorted(s(h) for h in hyp))
print('w',dict(zip(L,w)))
print('A',info(A)); print('B',info(B))
