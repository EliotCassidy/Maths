"""rigid.py sbo : for the standard non-gammoids: number of level splits, of splits with both halves SBO, and of stressed relaxed sets with SBO tightening (Theorem 6: a smallest counterexample has none)."""
import sys, subprocess
from olib import *
def sbo(exe,n,Bs):
    o=subprocess.run([exe],input=''.join(' '.join(map(str,[n,len(B),*B]))+'\n' for B in Bs),capture_output=True,text=True).stdout.split('\n')
    return [' SBO 1 ' in l for l in o if l]
if __name__=='__main__':
    AG=ag23(); V=vamos(); P7=lines(7,[(0,1,2),(0,3,4),(1,3,5),(2,3,6),(4,5,6)]); D=[('AG(2,3)',9,AG),('AG minus point',*[(lambda q:(8,q[1]))(minor(9,AG,0,1<<8))][0]),('P7',7,P7),('V8',8,V),('C10',*freecoext(9,AG)),('U24',4,uniform(2,4)),('U36',6,uniform(3,6))]
    for nm,n,B in D:
        sp=splits(n,B); hs=[halves(B,S,k) for S,k in sp]; ok=sbo(sys.argv[1],n,[h for x in hs for h in x]) if hs else []
        st=stressed_relaxed(n,B); so=sbo(sys.argv[1],n,[tighten(B,H) for H in st]) if st else []
        print(nm,'n',n,'r',pc(B[0]),'bases',len(B),'level splits',len(sp),'both halves SBO',sum(ok[2*i] and ok[2*i+1] for i in range(len(sp))),'stressed relaxed sets',len(st),'SBO after tightening',sum(so),flush=True)
