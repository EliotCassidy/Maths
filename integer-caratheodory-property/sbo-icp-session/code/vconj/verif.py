import sys,itertools; sys.path.insert(0,'/Users/cassidy/Documents/Maths/sbo-icp-session/code'); from sbo_strict import is_matroid
import vq; from fractions import Fraction as Fr
def sbo2(B,n):
    """own strict SBO test (independent of sbo_strict / sbo.cpp): backtracking on partial bijections, all subsets both sides"""
    Bs=set(B)
    for A in B:
        for C in B:
            if A>=C: continue
            d=[i for i in range(n) if A>>i&1 and not C>>i&1]; c=[i for i in range(n) if C>>i&1 and not A>>i&1]
            def rec(k,used,cube):
                if k==len(d): return True
                for y in c:
                    if used>>y&1: continue
                    new=[((a&~(1<<d[k]))|(1<<y),(b&~(1<<y))|(1<<d[k])) for a,b in cube]
                    if all(a in Bs and b in Bs for a,b in new) and rec(k+1,used|1<<y,cube+new): return True
                return False
            if not rec(0,0,[(A,C)]): return False
    return True
for fn in sys.argv[1:]:
  for L in open(fn):
    a=list(map(int,L.split())); n=a[0]; k=a[1]; B1=a[2:2+k]; k2=a[2+k]; B2=a[3+k:3+k+k2]; w=a[3+k+k2:]; V=[b for b in B1 if b in set(B2)]
    D=sum(w); p=[Fr(sum(x for x,b in zip(w,V) if b>>i&1),D) for i in range(n)]
    print(fn,'n',n,'|B1|',len(B1),'|B2|',len(B2),'common',len(V),'matroid',is_matroid(B1,n),is_matroid(B2,n),'SBO',sbo2(B1,n),sbo2(B2,n),flush=True)
    print('p =',[str(x) for x in p])
    o=vq.analyse(B1,B2,n,p); print('V holds:',any(s['V1']+s['V2'] for s in o.values()),' SS holds:',any(1 in s['ind'] for s in o.values()))
    for e,s in o.items(): print(' ',e,s,flush=True)
