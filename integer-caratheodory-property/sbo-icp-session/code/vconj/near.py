import json,subprocess; from fractions import Fraction as Fr; from partner import weights
fn='/Users/cassidy/Documents/Maths/sbo-icp-session/code/bridge/out/annd_prism-2025231_7.jsonl'
rec=[json.loads(L) for L in open(fn) if json.loads(L)['step']==23][0]; n=rec['r']['n']; B1,B2=rec['B1'],rec['B2']
xs=[Fr(a,212) for a in (97,101,113,97,111,103)]; x=xs+[1-t for t in xs]
V=[b for b in B1 if b in set(B2)]; w=weights(V,x); print(n,len(B1),len(B2),len(V),w is not None)
line=' '.join(map(str,[n,len(B1),*B1,len(B2),*B2])); open('i_near.txt','w').write(line+' '+' '.join(map(str,w))+'\n')
print(subprocess.run(['./vmain2','eval2','1','0'],input=line+' '+' '.join(map(str,w))+'\n',capture_output=True,text=True,timeout=110).stdout)
