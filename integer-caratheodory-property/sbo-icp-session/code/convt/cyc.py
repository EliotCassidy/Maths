import sys
from sysx import *
def cyc(M,n):
    r=rankfn(M,n); o=[]
    for S in range(1,1<<n):
        if all((r[S^(1<<x)]==r[S]) if S>>x&1 else r[S|1<<x]>r[S] for x in range(n)): o.append((int(r[S]),[j for j in range(n) if S>>j&1]))
    return sorted(o)
if __name__=='__main__':
    for i,l in enumerate(open(sys.argv[1])):
        n,M1,M2,p=parse(l); print(i,len(M1),cyc(M1,n)); open(f'M_{i}','w').write(f"{n} {len(M1)} "+' '.join(map(str,M1)))
