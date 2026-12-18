import sys, time
from multiprocessing import Pool
from boxperfect import box_perfect, induced
from mntu import build_extension
from constructions import construct_cycle_II
m = int(sys.argv[1])
A, R, H = construct_cycle_II(m); M, nG, EG = build_extension(A, R, H)
def job(v):
    t = time.time(); bp = box_perfect(*induced(nG, EG, [u for u in range(nG) if u != v]))
    return v, bp, time.time() - t
if __name__ == "__main__":
    with Pool(4) as p:
        for v, bp, dt in p.imap_unordered(job, range(nG)):
            print("Sigma_%d minus vertex %d: box-perfect=%s [%.0fs]" % (m, v, bp, dt), flush=True)
