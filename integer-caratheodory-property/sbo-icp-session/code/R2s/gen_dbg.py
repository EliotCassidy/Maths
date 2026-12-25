import random, time
from lib9 import *
rng=random.Random(1); t=time.time(); stats={'tries':0,'part':0,'dim':0,'sbo':0}
while time.time()-t<60:
    stats['tries']+=1
    n = rng.randint(8, 9); r = rng.randint(3, min(5, n - 3))
    hyps = random_paving(n, r, rng, tries=rng.randint(4, 40), sparse=rng.random() < 0.3)
    if not hyps: continue
    B1 = paving_bases(n, r, hyps)
    part = random_partition(n, r, rng)
    if part is None: continue
    stats['part']+=1
    blocks, caps = part
    B2 = partition_bases(blocks, caps, n)
    C, V = common(B1, B2, n)
    if len(V) < 6: continue
    d=Chart(V).d
    if d<5: continue
    stats['dim']+=1
    if sbo(B1,n)=='SBO': stats['sbo']+=1
print(stats)
