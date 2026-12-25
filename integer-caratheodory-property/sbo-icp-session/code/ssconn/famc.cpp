// fam.cpp -- point tests of PY / Lemma SS / R2s / J on a lattice 0/1 polytope Q = conv V (given in a unimodular chart).
// Exact integer face lattice, join enumeration and indices; floating-point (tol 1e-9, closed) point containment.
// stdin:
//   n d N
//   N lines: x_0..x_{n-1} (0/1 original coords)  y_0..y_{d-1} (chart coords, ints)
//   F
//   F lines: a_0..a_{d-1} b     (facet a.y <= b, a primitive in chart lattice)
//   K
//   K lines: y_0..y_{d-1} x_0..x_{n-1}   (doubles; point in chart and original coords)
// argv: optional "J" (run the all-joins search at points where SS fails), "stats" (print join statistics)
// output: header lines starting with '#', then per point:
//   P k nfrac nfail SS PY R2any R2all J status   (status: per e: '-' integral, G good, B only bad joins, 0 none)
#include <bits/stdc++.h>
using namespace std;
typedef long long ll; typedef __int128 LL;
const int MAXV = 1024; typedef bitset<MAXV> BS;
int n, d, N, F;
vector<vector<int>> X, Y; vector<vector<ll>> A; vector<ll> Bf; vector<BS> fmask;
ll bareiss(vector<vector<ll>> M) {
    int m = M.size(); if (!m) return 1; ll sign = 1, prev = 1;
    for (int k = 0; k < m - 1; k++) {
        if (M[k][k] == 0) { int sw = -1; for (int i = k + 1; i < m; i++) if (M[i][k]) { sw = i; break; }
            if (sw < 0) return 0; swap(M[k], M[sw]); sign = -sign; }
        for (int i = k + 1; i < m; i++) for (int j = k + 1; j < m; j++)
            M[i][j] = (ll)(((LL)M[i][j] * M[k][k] - (LL)M[i][k] * M[k][j]) / prev);
        prev = M[k][k];
    }
    return sign * M[m - 1][m - 1];
}
// gcd of maximal minors of r x d matrix
ll deltaf(const vector<vector<ll>>& Bm) {
    int r = Bm.size(); if (!r) return 1; ll g = 0; vector<int> c(r); iota(c.begin(), c.end(), 0);
    while (true) {
        vector<vector<ll>> S(r, vector<ll>(r)); for (int i = 0; i < r; i++) for (int j = 0; j < r; j++) S[i][j] = Bm[i][c[j]];
        g = __gcd(g, llabs(bareiss(S))); if (g == 1) return 1;
        int i = r - 1; while (i >= 0 && c[i] == d - r + i) i--; if (i < 0) break; c[i]++; for (int j = i + 1; j < r; j++) c[j] = c[j - 1] + 1;
    }
    return g;
}
// incremental exact rank: echelon rows with rational reduction via fraction-free ints
struct Ech { vector<vector<ll>> rows; vector<int> piv;
    bool add(vector<ll> v) {
        for (size_t i = 0; i < rows.size(); i++) { int c = piv[i]; if (v[c]) { ll a = rows[i][c], b = v[c];
                for (int j = 0; j < d; j++) v[j] = v[j] * a - rows[i][j] * b;
                ll g = 0; for (int j = 0; j < d; j++) g = __gcd(g, llabs(v[j])); if (g > 1) for (int j = 0; j < d; j++) v[j] /= g; } }
        int c = -1; for (int j = 0; j < d; j++) if (v[j]) { c = j; break; }
        if (c < 0) return false; rows.push_back(v); piv.push_back(c); return true; } };
struct Face { BS mask; int r; int g; vector<vector<ll>> D; ll del; vector<int> strict; vector<int> vid;
    vector<char> lev; };   // lev[e]: 0,1 or -1 mixed
vector<Face> faces;
struct Join { int f0, f1; ll idx; };
vector<vector<Join>> SJ; // split joins per e
int facedim_build(Face& Fc) {
    Fc.vid.clear(); for (int i = 0; i < N; i++) if (Fc.mask[i]) Fc.vid.push_back(i);
    Fc.g = Fc.vid[0]; Ech E; Fc.D.clear();
    for (int i : Fc.vid) { if (i == Fc.g) continue; vector<ll> v(d); for (int j = 0; j < d; j++) v[j] = Y[i][j] - Y[Fc.g][j];
        if (E.add(v)) Fc.D.push_back(v); if ((int)Fc.D.size() == d) break; }
    Fc.r = Fc.D.size(); Fc.del = deltaf(Fc.D);
    for (int q = 0; q < F; q++) if ((fmask[q] & Fc.mask) != Fc.mask) Fc.strict.push_back(q);
    Fc.lev.assign(n, -1);
    for (int e = 0; e < n; e++) { int v0 = X[Fc.vid[0]][e]; bool same = true; for (int i : Fc.vid) if (X[i][e] != v0) { same = false; break; } if (same) Fc.lev[e] = v0; }
    return Fc.r;
}
// solve M^T c = rhs where M rows = D0, D1, (g1-g0) (d rows); returns false if singular
bool solve(const Face& G0, const Face& G1, const vector<double>& p, vector<double>& c) {
    double Mt[12][13]; int k = 0;
    auto put = [&](const vector<double>& col) { for (int i = 0; i < d; i++) Mt[i][k] = col[i]; k++; };
    vector<double> col(d);
    for (auto& r : G0.D) { for (int i = 0; i < d; i++) col[i] = r[i]; put(col); }
    for (auto& r : G1.D) { for (int i = 0; i < d; i++) col[i] = r[i]; put(col); }
    for (int i = 0; i < d; i++) col[i] = Y[G1.g][i] - Y[G0.g][i]; put(col);
    if (k != d) return false;
    for (int i = 0; i < d; i++) Mt[i][d] = p[i] - Y[G0.g][i];
    for (int cc = 0; cc < d; cc++) { int pv = cc; for (int i = cc + 1; i < d; i++) if (fabs(Mt[i][cc]) > fabs(Mt[pv][cc])) pv = i;
        if (fabs(Mt[pv][cc]) < 1e-12) return false; if (pv != cc) for (int j = 0; j <= d; j++) swap(Mt[pv][j], Mt[cc][j]);
        for (int i = cc + 1; i < d; i++) { double f = Mt[i][cc] / Mt[cc][cc]; if (f != 0) for (int j = cc; j <= d; j++) Mt[i][j] -= f * Mt[cc][j]; } }
    c.assign(d, 0); for (int i = d - 1; i >= 0; i--) { double s = Mt[i][d]; for (int j = i + 1; j < d; j++) s -= Mt[i][j] * c[j]; c[i] = s / Mt[i][i]; }
    return true;
}
const double TOL = 1e-9;
// p in conv(G0 u G1) (closed, tolerance)?  p = (1-s) q0 + s q1
bool contains(const Face& G0, const Face& G1, const vector<double>& p) {
    vector<double> c; if (!solve(G0, G1, p, c)) return false;
    double s = c[d - 1]; if (s < -TOL || s > 1 + TOL) return false;
    // (1-s)(q0 - g0) = D0^T alpha ; check (1-s)(a.q0 - b) <= 0 i.e. (1-s)(a.g0-b) + a.D0^T alpha <= 0
    int r0 = G0.r;
    for (int q : G0.strict) { double v = (1 - s) * (double)(0 - Bf[q]); for (int j = 0; j < d; j++) v += (1 - s) * A[q][j] * Y[G0.g][j];
        for (int t = 0; t < r0; t++) { double ad = 0; for (int j = 0; j < d; j++) ad += A[q][j] * G0.D[t][j]; v += ad * c[t]; }
        if (v > TOL) return false; }
    for (int q : G1.strict) { double v = s * (double)(0 - Bf[q]); for (int j = 0; j < d; j++) v += s * A[q][j] * Y[G1.g][j];
        for (int t = 0; t < G1.r; t++) { double ad = 0; for (int j = 0; j < d; j++) ad += A[q][j] * G1.D[t][j]; v += ad * c[r0 + t]; }
        if (v > TOL) return false; }
    return true;
}
ll joinindex(const Face& G0, const Face& G1) {
    vector<vector<ll>> M = G0.D; for (auto& r : G1.D) M.push_back(r);
    vector<ll> ba(d); for (int j = 0; j < d; j++) ba[j] = Y[G1.g][j] - Y[G0.g][j]; M.push_back(ba);
    if ((int)M.size() != d) return 0;
    ll dt = llabs(bareiss(M)); if (!dt) return 0;
    ll q = G0.del * G1.del; if (dt % q) { fprintf(stderr, "index not integral\n"); exit(1); }
    return dt / q;
}
// cheap necessary condition for a split join at e: coordinate box test in original coords
bool boxok(const Face& G0, const Face& G1, const vector<double>& x, double t) {
    for (int j = 0; j < n; j++) {
        double lo = 0, hi = 0;
        double l0 = G0.lev[j] == 1 ? 1 : 0, h0 = G0.lev[j] == 0 ? 0 : 1, l1 = G1.lev[j] == 1 ? 1 : 0, h1 = G1.lev[j] == 0 ? 0 : 1;
        lo = (1 - t) * l0 + t * l1; hi = (1 - t) * h0 + t * h1;
        if (x[j] < lo - TOL || x[j] > hi + TOL) return false;
    }
    return true;
}

// generalized cross product of d-1 integer vectors in Z^d (exact), made primitive
vector<ll> crossp(const vector<vector<ll>>& R) {
    vector<ll> a(d); ll g = 0;
    for (int j = 0; j < d; j++) { vector<vector<ll>> M; for (auto& r : R) { vector<ll> row; for (int k = 0; k < d; k++) if (k != j) row.push_back(r[k]); M.push_back(row); }
        ll v = bareiss(M); a[j] = (j % 2 ? -v : v); g = __gcd(g, llabs(a[j])); }
    if (g > 1) for (auto& x : a) x /= g; return a; }

vector<vector<int>> CAPS;
// 1 = side is fine for SS-conn (not in a cap facet, or in one with connected exchange graph); 0 = disconnected cap face
int sideok(const Face& Fc) {
    for (auto& H : CAPS) { int rH = 0; for (int j = 0; j < n; j++) rH += H[j];
        bool all = true; for (int i : Fc.vid) { int c = 0; for (int j = 0; j < n; j++) c += H[j] & X[i][j]; if (c != rH - 1) { all = false; break; } }
        if (!all) continue;
        vector<int> par(n); iota(par.begin(), par.end(), 0); vector<char> used(n, 0);
        function<int(int)> fd = [&](int x) { while (par[x] != x) { par[x] = par[par[x]]; x = par[x]; } return x; };
        for (int i : Fc.vid) { int a = -1, b = -1; for (int j = 0; j < n; j++) { if (H[j] && !X[i][j]) a = j; if (!H[j] && X[i][j]) b = j; }
            used[a] = used[b] = 1; par[fd(a)] = fd(b); }
        set<int> roots; for (int j = 0; j < n; j++) if (used[j]) roots.insert(fd(j));
        return roots.size() == 1 ? 1 : 0; }
    return 1; }
vector<vector<int>> children; // facets of each face
void build_children() { children.assign(faces.size(), {});
    for (size_t i = 0; i < faces.size(); i++) for (size_t j = 0; j < faces.size(); j++) if (faces[j].r == faces[i].r - 1 && (faces[j].mask & faces[i].mask) == faces[j].mask && faces[j].mask != faces[i].mask) children[i].push_back(j); }
// H-description of the full-dim join conv(G0 u G1): rows a.y <= b
vector<pair<vector<ll>, ll>> join_hrep(int i0, int i1) {
    vector<pair<vector<ll>, ll>> out; const Face& G0 = faces[i0]; const Face& G1 = faces[i1];
    auto addf = [&](int sub, const Face& Other, const Face& Big, bool subIs0) {
        // facet through face 'sub' (child of Big, or empty if Big is a vertex) and Other
        vector<vector<ll>> R; int base;
        if (sub >= 0) { const Face& S = faces[sub]; for (auto& r : S.D) R.push_back(r); base = S.g; } else return;
        for (auto& r : Other.D) R.push_back(r);
        vector<ll> ba(d); for (int j = 0; j < d; j++) ba[j] = Y[Other.g][j] - Y[base][j]; R.push_back(ba);
        if ((int)R.size() != d - 1) { fprintf(stderr, "hrep dim error\n"); exit(1); }
        vector<ll> a = crossp(R); ll b = 0; for (int j = 0; j < d; j++) b += a[j] * Y[base][j];
        // orient using a vertex of Big not in sub
        int w = -1; for (int v : Big.vid) if (!faces[sub].mask[v]) { w = v; break; }
        ll s = 0; for (int j = 0; j < d; j++) s += a[j] * Y[w][j];
        if (s == b) { fprintf(stderr, "hrep orient error\n"); exit(1); }
        if (s > b) { for (auto& x : a) x = -x; b = -b; }
        out.push_back({a, b}); };
    for (int c : children[i0]) addf(c, G1, G0, true);
    for (int c : children[i1]) addf(c, G0, G1, false);
    // a vertex side contributes the facet "Other's affine hull side": if G0 is a vertex, the facet is G1's hyperplane
    if (G0.r == 0 || G1.r == 0) { const Face& V0 = G0.r == 0 ? G0 : G1; const Face& O = G0.r == 0 ? G1 : G0;
        vector<vector<ll>> R = O.D; vector<ll> a = crossp(R); ll b = 0; for (int j = 0; j < d; j++) b += a[j] * Y[O.g][j];
        ll s = 0; for (int j = 0; j < d; j++) s += a[j] * Y[V0.g][j]; if (s > b) { for (auto& x : a) x = -x; b = -b; } out.push_back({a, b}); }
    return out; }
int main(int argc, char** argv) {
    bool doJ = false, stats = false; int nbad = 0, fdmin = 99;
    for (int i = 1; i < argc; i++) { if (!strcmp(argv[i], "J")) doJ = true; if (!strcmp(argv[i], "stats")) stats = true;
        if (!strcmp(argv[i], "bad") && i + 1 < argc) nbad = atoi(argv[i + 1]); if (!strcmp(argv[i], "faces") && i + 1 < argc) fdmin = atoi(argv[i + 1]); }
    if (scanf("%d %d %d", &n, &d, &N) != 3) return 1; if (N > MAXV) { printf("# too many vertices\n"); return 1; }
    X.assign(N, vector<int>(n)); Y.assign(N, vector<int>(d));
    for (int i = 0; i < N; i++) { for (auto& v : X[i]) scanf("%d", &v); for (auto& v : Y[i]) scanf("%d", &v); }
    scanf("%d", &F); A.assign(F, vector<ll>(d)); Bf.assign(F, 0); fmask.assign(F, BS());
    for (int q = 0; q < F; q++) { for (auto& v : A[q]) scanf("%lld", &v); scanf("%lld", &Bf[q]);
        for (int i = 0; i < N; i++) { ll s = 0; for (int j = 0; j < d; j++) s += A[q][j] * Y[i][j]; if (s > Bf[q]) { printf("# facet violated\n"); return 1; } if (s == Bf[q]) fmask[q][i] = 1; } }
    // face lattice
    unordered_set<BS> all; BS full; for (int i = 0; i < N; i++) full[i] = 1; all.insert(full);
    vector<BS> cur; for (int q = 0; q < F; q++) if (!all.count(fmask[q])) { all.insert(fmask[q]); cur.push_back(fmask[q]); }
    while (!cur.empty()) { vector<BS> nw; for (auto& Am : cur) for (int q = 0; q < F; q++) { BS C = Am & fmask[q]; if (C.any() && !all.count(C)) { all.insert(C); nw.push_back(C); } } cur.swap(nw); }
    for (auto& m : all) { Face Fc; Fc.mask = m; facedim_build(Fc); faces.push_back(Fc); }
    int fullid = -1; for (size_t i = 0; i < faces.size(); i++) if (faces[i].mask == full) fullid = i;
    if (faces[fullid].r != d) { printf("# not full dim\n"); return 1; }
    printf("# faces %zu\n", faces.size());
    // split joins
    SJ.assign(n, {}); map<ll, ll> hist; vector<int> active(n, 0);
    for (int e = 0; e < n; e++) {
        vector<vector<int>> L0(d), L1(d);
        for (size_t i = 0; i < faces.size(); i++) { if ((int)i == fullid) continue; auto& Fc = faces[i]; if (Fc.lev[e] == 0) L0[Fc.r].push_back(i); else if (Fc.lev[e] == 1) L1[Fc.r].push_back(i); }
        bool h0 = false, h1 = false; for (int k = 0; k < d; k++) { if (!L0[k].empty()) h0 = true; if (!L1[k].empty()) h1 = true; }
        if (!h0 || !h1) continue; active[e] = 1;
        for (int k0 = 0; k0 < d; k0++) { int k1 = d - 1 - k0; for (int i0 : L0[k0]) for (int i1 : L1[k1]) {
            ll ix = joinindex(faces[i0], faces[i1]); if (!ix) continue; SJ[e].push_back({i0, i1, ix}); hist[ix]++; } }
        // good joins first
        stable_sort(SJ[e].begin(), SJ[e].end(), [](const Join& a, const Join& b) { return (a.idx == 1) > (b.idx == 1); });
    }
    printf("# splitjoins"); for (int e = 0; e < n; e++) { ll g = 0; for (auto& j : SJ[e]) g += j.idx == 1; printf(" %zu/%lld", SJ[e].size(), (ll)SJ[e].size() - g); } printf("\n");
    printf("# indexhist"); for (auto& kv : hist) printf(" %lld:%lld", kv.first, kv.second); printf("\n"); fflush(stdout);
    if (nbad > 0) { vector<pair<int,int>> allbad; for (int e = 0; e < n; e++) for (size_t j = 0; j < SJ[e].size(); j++) if (SJ[e][j].idx > 1) allbad.push_back({e, (int)j});
        mt19937 rg(12345); shuffle(allbad.begin(), allbad.end(), rg); if ((int)allbad.size() > nbad) allbad.resize(nbad);
        for (auto& pr : allbad) { auto& J = SJ[pr.first][pr.second]; printf("# BAD %d %lld :", pr.first, J.idx); for (int v : faces[J.f0].vid) printf(" %d", v); printf(" :"); for (int v : faces[J.f1].vid) printf(" %d", v); printf("\n"); } }
    if (fdmin < 99) { for (size_t i = 0; i < faces.size(); i++) if ((int)i != fullid && faces[i].r >= fdmin) { printf("# FACE %d :", faces[i].r); for (int v : faces[i].vid) printf(" %d", v); printf("\n"); } }
    bool zconn = false; for (int i = 1; i < argc; i++) if (!strcmp(argv[i], "zconn")) zconn = true;
    if (zconn) { int k; if (scanf("%d", &k) != 1) return 1; CAPS.assign(k, vector<int>(n)); for (auto& H : CAPS) for (auto& v : H) scanf("%d", &v);
        build_children(); vector<int> ok(faces.size()); for (size_t i = 0; i < faces.size(); i++) ok[i] = sideok(faces[i]);
        for (int e = 0; e < n; e++) { printf("ZE %d %zu\n", e, SJ[e].size());
            for (auto& J : SJ[e]) { auto H = join_hrep(J.f0, J.f1); int c0 = ok[J.f0], c1 = ok[J.f1];
                printf("ZJ %zu %lld %d %d %d %d :", H.size(), J.idx, c0, c1, faces[J.f0].r, faces[J.f1].r);
                for (int v : faces[J.f0].vid) printf(" %d", v); printf(" :"); for (int v : faces[J.f1].vid) printf(" %d", v); printf("\n");
                for (auto& h : H) { for (auto x : h.first) printf("%lld ", x); printf("%lld\n", h.second); } } }
        printf("ZEND\n"); fflush(stdout); return 0; }
    bool zdump = false; for (int i = 1; i < argc; i++) if (!strcmp(argv[i], "zdump")) zdump = true;
    if (zdump) { build_children();
        for (int e = 0; e < n; e++) { ll ng = 0, nb = 0; for (auto& J : SJ[e]) { if (J.idx == 1) ng++; else nb++; }
            printf("ZE %d %lld %lld\n", e, ng, nb);
            for (auto& J : SJ[e]) { if (J.idx != 1) continue; auto H = join_hrep(J.f0, J.f1);
                vector<int> phis; for (int q = 0; q < F; q++) if ((faces[J.f0].mask & fmask[q]) == faces[J.f0].mask || (faces[J.f1].mask & fmask[q]) == faces[J.f1].mask) phis.push_back(q);
                printf("ZJ %zu %zu", H.size(), phis.size()); for (int q : phis) printf(" %d", q); printf("\n");
                for (auto& h : H) { for (auto x : h.first) printf("%lld ", x); printf("%lld\n", h.second); } } }
        // pyramids over lattice-distance-1 facets
        vector<int> facetface(F, -1); for (int q = 0; q < F; q++) for (size_t i = 0; i < faces.size(); i++) if (faces[i].mask == fmask[q]) facetface[q] = i;
        vector<int> vface(N, -1); for (size_t i = 0; i < faces.size(); i++) if (faces[i].r == 0) vface[faces[i].vid[0]] = i;
        ll npy = 0; vector<pair<int,int>> PYL;
        for (int v = 0; v < N; v++) for (int q = 0; q < F; q++) { ll s = Bf[q]; for (int j = 0; j < d; j++) s -= A[q][j] * Y[v][j]; if (s == 1) PYL.push_back({v, q}); }
        printf("ZP %zu\n", PYL.size());
        for (auto& pr : PYL) { auto H = join_hrep(vface[pr.first], facetface[pr.second]); printf("ZJ %zu 0\n", H.size()); for (auto& h : H) { for (auto x : h.first) printf("%lld ", x); printf("%lld\n", h.second); } }
        printf("ZEND\n"); fflush(stdout); return 0; }
    printf("# READY\n"); fflush(stdout);
    // J list (lazy)
    vector<pair<int,int>> Jpairs; bool Jbuilt = false;
    int K; vector<double> y(d), x(n); int kk = 0;
    while (scanf("%d", &K) == 1 && K > 0) for (int k0 = 0; k0 < K; k0++) { int k = kk++;
        for (auto& v : y) scanf("%lf", &v); for (auto& v : x) scanf("%lf", &v);
        // slacks
        vector<double> sl(F); double mn = 1e18; for (int q = 0; q < F; q++) { double s = Bf[q]; for (int j = 0; j < d; j++) s -= A[q][j] * y[j]; sl[q] = s; mn = min(mn, s); }
        if (mn < 1e-7) { printf("P %d boundary\n", k); if (k0 == K - 1) fflush(stdout); continue; }
        vector<int> tied; for (int q = 0; q < F; q++) if (sl[q] <= mn + 1e-9) tied.push_back(q);
        // PY
        bool PY = false;
        for (int v = 0; v < N && !PY; v++) { double best = 1e18; vector<int> arg; vector<double> u(d); for (int j = 0; j < d; j++) u[j] = y[j] - Y[v][j];
            for (int q = 0; q < F; q++) { double au = 0; for (int j = 0; j < d; j++) au += A[q][j] * u[j]; if (au <= 1e-12) continue;
                ll av = Bf[q]; for (int j = 0; j < d; j++) av -= A[q][j] * Y[v][j]; double ratio = av / au;
                if (ratio < best - 1e-9 * max(1.0, best)) { best = ratio; arg.assign(1, q); } else if (ratio <= best + 1e-9 * max(1.0, best)) arg.push_back(q); }
            for (int q : arg) { ll av = Bf[q]; for (int j = 0; j < d; j++) av -= A[q][j] * Y[v][j]; if (av == 1) { PY = true; break; } } }
        // SS / R2s
        string st(n, '-'); int nfrac = 0, nfail = 0; vector<char> r2sat(tied.size(), 0);
        for (int e = 0; e < n; e++) {
            double t = x[e]; if (!active[e] || t < 1e-9 || t > 1 - 1e-9) continue; nfrac++;
            char s = '0';
            // pass A: good joins with a side inside an unsatisfied tied facet
            for (auto& J : SJ[e]) { if (J.idx != 1) break; bool cand = false;
                for (size_t z = 0; z < tied.size(); z++) if (!r2sat[z]) { auto& Fm = fmask[tied[z]]; if ((faces[J.f0].mask & Fm) == faces[J.f0].mask || (faces[J.f1].mask & Fm) == faces[J.f1].mask) { cand = true; break; } }
                if (!cand) continue; if (!boxok(faces[J.f0], faces[J.f1], x, t)) continue;
                if (contains(faces[J.f0], faces[J.f1], y)) { s = 'G';
                    for (size_t z = 0; z < tied.size(); z++) { auto& Fm = fmask[tied[z]]; if ((faces[J.f0].mask & Fm) == faces[J.f0].mask || (faces[J.f1].mask & Fm) == faces[J.f1].mask) r2sat[z] = 1; } } }
            if (s != 'G') for (auto& J : SJ[e]) { if (J.idx != 1) break; if (!boxok(faces[J.f0], faces[J.f1], x, t)) continue; if (contains(faces[J.f0], faces[J.f1], y)) { s = 'G'; break; } }
            if (s != 'G') for (auto& J : SJ[e]) { if (J.idx == 1) continue; if (!boxok(faces[J.f0], faces[J.f1], x, t)) continue; if (contains(faces[J.f0], faces[J.f1], y)) { s = 'B'; break; } }
            st[e] = s; if (s != 'G') nfail++;
        }
        bool SS = nfrac > nfail; bool R2any = false, R2all = true; for (auto c : r2sat) { if (c) R2any = true; else R2all = false; }
        int Jr = -1;
        if (!SS && doJ) {
            if (!Jbuilt) { Jbuilt = true; for (size_t i = 0; i < faces.size(); i++) for (size_t j = i + 1; j < faces.size(); j++) {
                    if ((int)i == fullid || (int)j == fullid) continue; if (faces[i].r + faces[j].r != d - 1) continue; if ((faces[i].mask & faces[j].mask).any()) continue;
                    Jpairs.push_back({(int)i, (int)j}); }
                printf("# Jpairs %zu\n", Jpairs.size()); }
            Jr = 0; for (auto& pr : Jpairs) { if (contains(faces[pr.first], faces[pr.second], y) && joinindex(faces[pr.first], faces[pr.second]) == 1) { Jr = 1; break; } }
        }
        printf("P %d %d %d %d %d %d %d %d %s\n", k, nfrac, nfail, (int)SS, (int)PY, (int)R2any, (int)R2all, Jr, st.c_str());
        if (k0 == K - 1) fflush(stdout);
    }
}
