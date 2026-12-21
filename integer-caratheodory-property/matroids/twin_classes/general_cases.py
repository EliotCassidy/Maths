"""general_cases.py q t workers: decide the relaxation of general.py with two named elements, split into cases by their positions on both sides."""
import sys,itertools as I,time,multiprocessing as M
from general import *
pos=[]
free=('N0','N0'); sp=[('P0','Z0'),('Z0','P0'),('Z0','Z0')]
for r1 in [free]+sp:
    for r2 in sp+([('N0','N0'),('N0','N1'),('N1','N0'),('N1','N1')] if r1==free else [('N1','N1')]): pos.append((r1,r2))
def job(a):
    q,t,u,v=a; t0=time.time(); S,aa,k,out,y=build(2,q,t,1,1,1); S.set('timeout',400000)
    for sd,c in ((0,pos[u]),(1,pos[v])):
        for i in (0,1):
            for z in (0,1): S.add(Bool(f'at{sd}{z}_{i}_{c[i][z]}'))
    r=S.check()
    if r==sat: show(S,aa,k,out,y)
    return u,v,str(r),time.time()-t0
if __name__=='__main__':
    q,t=int(sys.argv[1]),int(sys.argv[2]); J=[(q,t,u,v) for u in range(len(pos)) for v in range(u,len(pos))]; t0=time.time(); res={}; mx=0
    with M.Pool(int(sys.argv[3])) as p:
        for u,v,r,s in p.imap_unordered(job,J): res[r]=res.get(r,0)+1; mx=max(mx,s); (r!='unsat') and print(u,v,r,flush=True)
    print('q',q,'extra lines',t,'cases',len(J),res,f'slowest {mx:.0f}s total {time.time()-t0:.0f}s')
