import sys, time, random, itertools
sys.path.insert(0,'/Users/cassidy/Documents/Maths/sbo-icp-session/code/general')
from famlib import *
from exD_load import load
def runV(V,label,npts=600,seed=1):
    t=time.time(); I=Inst(V); t1=time.time()-t
    rng=random.Random(seed); P=gen_points(I,rng,npts)
    R=I.test([l for k,l in P]); t2=time.time()-t-t1
    agg={}
    for (k,l),r in zip(P,R):
        if r is None: agg[(k,'bnd')]=agg.get((k,'bnd'),0)+1; continue
        for key in ('SS','PY','R2any','R2all'):
            agg[(k,key)]=agg.get((k,key),0)+(1-r[key])
        agg[(k,'n')]=agg.get((k,'n'),0)+1
        agg[(k,'maxfail')]=max(agg.get((k,'maxfail'),0),r['nfail'])
        if '0' in r['st']: agg[(k,'zero')]=agg.get((k,'zero'),0)+1
    print(label,'dim',I.d,'#V',len(V),'facets',len(I.fac),I.hdr.get('faces'),'hist',I.hdr.get('hist'),'prep %.1fs test %.1fs'%(t1,t2))
    print('   ',dict(sorted(agg.items())))
    I.close(); return I
n,B1,B2,V=load(); runV(V,'ExD')
L=open('/Users/cassidy/Documents/Maths/sbo-icp-session/code/general/cfdata/bghmw.txt').read().split('\n')
Vb=[tuple(map(int,l.split())) for l in L[1:11]]; runV(Vb,'BGHMW')
P5=[v for v in itertools.product((0,1),repeat=5) if sum(v)%2==1]; runV(P5,'odd5')
