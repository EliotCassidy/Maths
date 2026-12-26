"""second evaluation of T at exact points (Fractions, explicit windows, no z3 clauses): T holds iff 0 in W, or 1/2 in W and some odd t1<=1/2 is >= the right end b of the last gap of W in [0,1/2].
Points: the exact blocked points of the hard pairs, at level mu = m and at mu = 0.97 m, 0.9 m."""
import sys
from sumpt import windows
from lev import *
def T(H,s,mu):
    U,od=windows(H,s,mu)
    if any(lo<=0<=hi for lo,hi in U): return 'single'
    if not any(lo<=F(1,2)<=hi for lo,hi in U): return 'FAIL'
    b=max(lo for lo,hi in U if lo<=F(1,2)); return 'odd' if any(b<=t<=F(1,2) for t in od) else 'FAIL'
if __name__=='__main__':
    from collections import Counter
    import glob
    C=Counter(); L=open('pairs1267.txt').read().split('\n'); part=int(sys.argv[1]); parts=int(sys.argv[2]); J=[]
    for f in sorted(glob.glob('sg_*.txt')):
        for l in open(f):
            if 'FAIL' in l: J.append((L[int(l.split()[0])],eval(l[l.index('('):])))
    J.append((open('k4.in').readline(),(['1']*6,'2')))
    for i,(l,(w,k)) in enumerate(J):
        if i%parts!=part: continue
        n,A,B=read(l); w=[F(x) for x in w]; k=F(k); D=1
        for x in w+[k]: D=lcm(D,x.denominator)
        W=[int(x*D) for x in w]; K=int(k*D); Q,r,I,H=system(n,A,B); s=np.array([(sum(W[j] for j in range(n) if S>>j&1) if t=='x' else q*K-sum(W[j] for j in range(n) if S>>j&1)) for t,S,q in I],dtype=object); s=100*s
        keep=(H.max(0)*int(min(s[s>0]))>s); m=int(min(s[s>0]))
        for num in (100,97,90): C[('ctl ' if i==len(J)-1 else '')+str(num),T(H[:,keep],s[keep],m*num//100)]+=1
    print(sorted(C.items()),flush=True)
