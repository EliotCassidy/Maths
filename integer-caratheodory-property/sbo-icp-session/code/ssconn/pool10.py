import sys, os, random, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sgen, mops, seeds16
rng = random.Random(int(sys.argv[1])); n_t = int(sys.argv[2]); k = int(sys.argv[3]); out = []; t0 = time.time()
n, B, _ = sgen.v8()
while len(out) < k and time.time() - t0 < 1500:
    cur = B; m = n; ok = True
    while m < n_t:
        L, E = seeds16.random_extensions(cur, m, 1, rng, maxgen=rng.randint(1, 5))[0]
        if not sgen.is_sparse_paving(E, m + 1): ok = False; break
        cur = E; m += 1
    if not ok: continue
    t1 = time.time(); s = mops.sbo(cur, m, timeout=120)
    print(len(out), 'sbo', s, round(time.time() - t1, 1), len(cur), flush=True)
    if s: out.append(cur)
json.dump(out, open('out/pool_v8x_%d.json' % n_t, 'w'))
