import sys, itertools, time
sys.path.insert(0,'/Users/cassidy/Documents/Maths/sbo-icp-session/code/general')
from zfast import *
exec(open('calibA.py').read().split("I=Inst")[0])
r=analyse(V,candidate_ineqs(A,P,8),'ExA'); print({k:v for k,v in r.items() if k!='witnesses'}); print(r['witnesses'])
from exD_load import load
n,B1,B2,VD=load(); t=time.time()
r=analyse(VD,candidate_ineqs(B1,B2,n),'ExD',tmo=600); print({k:v for k,v in r.items() if k not in('witnesses',)}); print(r['witnesses'])
