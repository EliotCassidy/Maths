"""maximal presentation of a transversal matroid from cyclic flats; verified by regenerating the bases"""
import sys
from cyc import cyc
from sysx import *
def pres(M,n):
    r=pc(M[0]); C=[(0,0)]+[(q,sum(1<<i for i in F)) for q,F in cyc(M,n)]; full=(1<<n)-1
    C=[c for c in C if c[0]<r]; mult={}
    for q,F in sorted(C,reverse=True):
        mult[F]=r-q-sum(m for G,m in mult.items() if F&~G==0 and G!=F)
        if mult[F]<0: return None
    T=[full&~F for F,m in mult.items() for _ in range(m)]
    c={0}
    for A in T: c={S|1<<x for S in c for x in range(n) if A>>x&1 and not S>>x&1}
    return T if c==set(M) else None
if __name__=='__main__':
    for i,l in enumerate(open(sys.argv[1])):
        n,M1,M2,p=parse(l); T=pres(M1,n); T2=pres(M2,n); print(T,T2)
        body=l.split('| ')[1]; open(f'{sys.argv[2]}{i}.txt','w').write('tv '+' '.join(map(str,T))+' tw '+' '.join(map(str,T2))+' ; AAA | '+body)
