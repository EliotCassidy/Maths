"""z3 job split by which AG line is critical (at most one, by the hand lemma for |S|>=8; the 'two or more' case is also queried)"""
import sys
src=open('z3_cubes.py').read().split("    print('# jobs'")[0].replace("n,part,parts=map(int,sys.argv[1:4]); start=int(sys.argv[4]) if len(sys.argv)>4 else 0;","n=int(sys.argv[1]);").replace("if __name__=='__main__':","if True:")
src=src.replace("    setcube(Q,cube)\n    while True:","    setcube(Q,cube)\n    if XTRA: XTRA(Q)\n    while True:")
XTRA=None; exec(src); S,c,mode,e,mr=jobs[int(sys.argv[2])]; Ls=[L for L in LINES if set(L)<=set(S)]
def mk(k):
    def f(Q):
        cr=[Q.p[a]+Q.p[b]+Q.p[d]>2-2*Q.m for a,b,d in Ls]
        if k==-1: Q.sol.add(z3.Not(z3.Or(cr)))
        elif k==-2: Q.sol.add(z3.Or([z3.And(x,y) for x,y in itertools.combinations(cr,2)]))
        else: Q.sol.add(cr[k],*[z3.Not(x) for i,x in enumerate(cr) if i!=k])
    return f
for k in range(-2,len(Ls)):
    XTRA=mk(k); t=time.time(); print(sys.argv[2],c,mode,e,'critical AG line:',{-1:'none',-2:'two or more'}.get(k,Ls[k] if k>=0 else 0),run(S,c,mode,e,mr,tl=1000)[:2],round(time.time()-t,1),flush=True)
