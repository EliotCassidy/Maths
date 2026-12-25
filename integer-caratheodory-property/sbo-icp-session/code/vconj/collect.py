import json,glob
seen=set(); out=[]
for fn in sorted(glob.glob('w1[0-7]/out*/*.jsonl')+glob.glob('w1[0-7]/*.jsonl')+['/Users/cassidy/Documents/Maths/sbo-icp-session/code/bridge/out/annd_prism-2025231_7.jsonl']):
    c=0
    for L in open(fn):
        try: f=json.loads(L)
        except Exception: continue
        if not isinstance(f,dict) or 'B1' not in f or 'B2' not in f or not f['B1'] or not f['B2']: continue
        B1,B2=f['B1'],f['B2']; n=max(max(B1),max(B2)).bit_length(); V=set(B1)&set(B2); k=frozenset(V)
        if k in seen or len(V)<6 or n>14: continue
        seen.add(k); out.append((fn,len(out),n,len(V),B1,B2)); c+=1
    if c: print(fn,c)
with open('w18/i_all.txt','w') as g, open('w18/i_all.src','w') as h:
    for fn,i,n,v,B1,B2 in out: g.write(' '.join(map(str,[n,len(B1),*B1,len(B2),*B2]))+'\n'); h.write(f'{i} {fn} n={n} V={v}\n')
print(len(out))
