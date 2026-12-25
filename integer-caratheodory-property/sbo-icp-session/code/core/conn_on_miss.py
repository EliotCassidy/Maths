import sys, json, numpy as np
from fractions import Fraction as Fr
sys.path.insert(0,'/private/tmp/claude-501/s/818939804822/scratchpad/w16')
import mops, dp_conn
tot=0; ok=0; bad=[]
for fn in sys.argv[1:]:
    for f in json.load(open(fn)):
        CH=mops.circuit_hyperplanes(f['M1'],9); XN=[H for H in CH if H in set(f['FB'])]
        e=dp_conn.check_point(f['FB'],XN,[Fr(x) for x in f['p']],9,4,np.random.default_rng(7),nobj=200)
        tot+=1; ok+= e is not None
        if e is None: bad.append(f)
print('AV-miss points',tot,'SS-conn certified',ok)
json.dump(bad,open('logs16/conn_on_miss_bad.json','w'))
