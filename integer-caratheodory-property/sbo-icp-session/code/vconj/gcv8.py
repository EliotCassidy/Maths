import sys,json,random; sys.path.insert(0,'lib'); import cert, importlib.util
spec=importlib.util.spec_from_file_location('gcov','gc.py'); g=importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
n,B,_=cert.vamos(); R=g.cover(B,n,1); print(json.dumps(dict(n=n,sbo=True,sp=True,nb=len(B),res=R[0],B=B,pres=[(k,A) for k,A,_ in R[1]])))
