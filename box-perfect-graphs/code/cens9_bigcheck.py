"""Test the face invariants (number of bad faces, minor values, dimension, min |W|) on the known larger minimal
obstructions: the 5 minimal k=3 zigzag realisations (n=10) and Z_4, Z'_4 (n=12) from special_zig3_out / special_zk4_out."""
import time
from cens9_lib import g6_decode
from cens9_analyze import bad_faces, extension_search, face_type
L = ["IhCN}I@@O", "IhCN}i@@O", "IhCN~i@@O", "IhCN~Y@@O", "IhCN~y@@O", "KhCGGF~is?_I", "KhCGGF~~s?_I"]
t = time.time()
for s in L:
    n, adj = g6_decode(s)
    BF = bad_faces(n, adj)
    for f in BF:
        e = extension_search(n, f)
        print("%s n=%d #bad=%d rank=%d dim=%d nverts=%d simplex=%s minors=%s classmult=%s | minW=%s det=%s units=%d Wweights=%s trunc=%s  %.0fs" % (
            s, n, len(BF), f["rank"], f["dim"], f["nverts"], f["simplex"], f["minors"], face_type(n, f["stable"])[0],
            e["minW"], e.get("det"), len(e.get("units", [])), e.get("W_weights"), e["truncated"], time.time() - t), flush=True)
