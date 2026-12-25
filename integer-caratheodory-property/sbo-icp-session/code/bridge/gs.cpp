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
    // all ordered pairs of faces (i,j) (including the full face) with r_i + r_j = d and T_i + T_j = R^d; print index
    long long ng=0, nb=0; map<ll,ll> hist;
    for (size_t i = 0; i < faces.size(); i++) for (size_t j = 0; j < faces.size(); j++) {
        if (faces[i].r + faces[j].r != d) continue;
        vector<vector<ll>> M = faces[i].D; for (auto& r : faces[j].D) M.push_back(r);
        ll dt = llabs(bareiss(M)); if (!dt) continue;
        ll q = faces[i].del * faces[j].del; if (dt % q) { fprintf(stderr, "index not integral\n"); return 1; }
        ll ix = dt / q; hist[ix]++;
        if (ix == 1) ng++; else nb++;
        printf("G %lld :", ix); for (int v : faces[i].vid) printf(" %d", v); printf(" :"); for (int v : faces[j].vid) printf(" %d", v); printf("\n");
    }
    printf("# pairs good %lld bad %lld\n", ng, nb);
    printf("# indexhist"); for (auto& kv : hist) printf(" %lld:%lld", kv.first, kv.second); printf("\n");
    return 0;
}
