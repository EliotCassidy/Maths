// Fast (double-precision conditions, exact integer indices) evaluation of split coverage.
// stdin:  d kQ
//         for e in 0..d-1, level 0,1:  m  then m points (d ints each)  then nf, then nf lines: a_0..a_{d-1} b mask
//         nS then nS sample points (d doubles each)
// mode via argv[1]: "sample" -> for each sample print d chars: G (some good full-dim join contains p), B (only bad), 0 (none)
//                   "list"   -> print for each e the number of full-dim joins and bad ones, with bad face masks
#include <bits/stdc++.h>
using namespace std;
typedef long long ll; typedef unsigned long long ull;
int d, kQ;
ll bareiss(vector<vector<ll>> A) {
    int n = A.size(); if (!n) return 1; ll sign = 1, prev = 1;
    for (int k = 0; k < n - 1; k++) {
        if (A[k][k] == 0) { int sw = -1; for (int i = k + 1; i < n; i++) if (A[i][k]) { sw = i; break; }
            if (sw < 0) return 0; swap(A[k], A[sw]); sign = -sign; }
        for (int i = k + 1; i < n; i++) for (int j = k + 1; j < n; j++)
            A[i][j] = (ll)(((__int128)A[i][j] * A[k][k] - (__int128)A[i][k] * A[k][j]) / prev);
        prev = A[k][k];
    }
    return sign * A[n - 1][n - 1];
}
vector<vector<ll>> hnf(vector<vector<ll>> M) {
    vector<vector<ll>> out; int row = 0; int R = M.size();
    for (int col = 0; col < d && row < R; col++) {
        while (true) {
            int i0 = -1; for (int i = row; i < R; i++) if (M[i][col] && (i0 < 0 || llabs(M[i][col]) < llabs(M[i0][col]))) i0 = i;
            if (i0 < 0) break; swap(M[row], M[i0]); bool done = true;
            for (int i = row + 1; i < R; i++) if (M[i][col]) { ll q = M[i][col] / M[row][col];
                for (int j = 0; j < d; j++) M[i][j] -= q * M[row][j]; if (M[i][col]) done = false; }
            if (done) break;
        }
        if (M[row][col]) row++;
    }
    for (int i = 0; i < row; i++) out.push_back(M[i]);
    return out;
}
int rk(vector<vector<ll>> M) { return hnf(M).size(); }
ll deltaf(const vector<vector<ll>>& B) {
    int r = B.size(); if (!r) return 1; ll g = 0; vector<int> c(r); iota(c.begin(), c.end(), 0);
    while (true) {
        vector<vector<ll>> S(r, vector<ll>(r)); for (int i = 0; i < r; i++) for (int j = 0; j < r; j++) S[i][j] = B[i][c[j]];
        g = __gcd(g, llabs(bareiss(S))); if (g == 1) return 1;
        int i = r - 1; while (i >= 0 && c[i] == d - r + i) i--; if (i < 0) break; c[i]++; for (int j = i + 1; j < r; j++) c[j] = c[j - 1] + 1;
    }
    return g;
}
struct Facet { vector<ll> a; ll b; ull mask; };
struct Face { ull mask; vector<ll> g; vector<vector<ll>> H; int r; ll del; vector<int> strict; };
struct Slice { vector<vector<ll>> pts; vector<Facet> F; vector<Face> faces; };
Slice S[16][2];
struct Cond { vector<double> w; double c; };
struct JoinC { int idx; vector<Cond> in, eq; ull m0, m1; };
vector<JoinC> J[16];
bool inv(vector<vector<double>> A, vector<vector<double>>& I) {
    int n = A.size(); I.assign(n, vector<double>(n, 0)); for (int i = 0; i < n; i++) I[i][i] = 1;
    for (int c = 0; c < n; c++) { int p = c; for (int i = c + 1; i < n; i++) if (fabs(A[i][c]) > fabs(A[p][c])) p = i;
        if (fabs(A[p][c]) < 1e-12) return false; swap(A[p], A[c]); swap(I[p], I[c]); double q = A[c][c];
        for (int j = 0; j < n; j++) { A[c][j] /= q; I[c][j] /= q; }
        for (int i = 0; i < n; i++) if (i != c && A[i][c] != 0) { double f = A[i][c]; for (int j = 0; j < n; j++) { A[i][j] -= f * A[c][j]; I[i][j] -= f * I[c][j]; } } }
    return true;
}
void buildFaces(Slice& s) {
    int m = s.pts.size(); ull full = (m == 64) ? ~0ULL : ((1ULL << m) - 1);
    set<ull> all; all.insert(full); set<ull> cur; for (auto& f : s.F) cur.insert(f.mask); for (ull x : cur) all.insert(x);
    while (!cur.empty()) { set<ull> nw; for (ull A : cur) for (auto& f : s.F) { ull C = A & f.mask; if (C && !all.count(C)) nw.insert(C); }
        for (ull x : nw) all.insert(x); cur = nw; }
    for (ull mk : all) {
        Face F; F.mask = mk; int g0 = __builtin_ctzll(mk); F.g = s.pts[g0]; vector<vector<ll>> D;
        for (int i = 0; i < m; i++) if ((mk >> i & 1) && i != g0) { vector<ll> v(d); for (int j = 0; j < d; j++) v[j] = s.pts[i][j] - F.g[j]; D.push_back(v); }
        F.H = hnf(D); F.r = F.H.size(); F.del = deltaf(F.H);
        for (int q = 0; q < (int)s.F.size(); q++) if ((s.F[q].mask & mk) != mk) F.strict.push_back(q);
        s.faces.push_back(F);
    }
}
void buildJoins(int e, bool fullOnly) {
    Slice& s0 = S[e][0]; Slice& s1 = S[e][1];
    for (auto& G0 : s0.faces) for (auto& G1 : s1.faces) {
        int r = G0.r + G1.r; if (fullOnly ? (r != kQ - 1) : (r > kQ - 1)) continue;
        vector<vector<ll>> M = G0.H; for (auto& h : G1.H) M.push_back(h);
        if (rk(M) != r) continue;
        ll dl = deltaf(M); ll idx = dl / (G0.del * G1.del);
        JoinC jc; jc.idx = idx; jc.m0 = G0.mask; jc.m1 = G1.mask;
        // conditions
        vector<vector<double>> U(d, vector<double>(d, 0)); vector<double> u0(d);
        for (int i = 0; i < d; i++) { U[i][i] = 1; U[i][e] -= (G1.g[i] - G0.g[i]); u0[i] = -G0.g[i]; }
        vector<vector<double>> CW(r, vector<double>(d, 0)); vector<double> C0(r, 0);
        vector<vector<double>> N(d, vector<double>(r, 0));
        if (r) {
            vector<vector<double>> MMt(r, vector<double>(r)), I;
            for (int i = 0; i < r; i++) for (int j = 0; j < r; j++) { double sm = 0; for (int q = 0; q < d; q++) sm += M[i][q] * M[j][q]; MMt[i][j] = sm; }
            inv(MMt, I);
            for (int i = 0; i < d; i++) for (int j = 0; j < r; j++) { double sm = 0; for (int k = 0; k < r; k++) sm += M[k][i] * I[k][j]; N[i][j] = sm; }
            for (int jj = 0; jj < r; jj++) { for (int j = 0; j < d; j++) { double sm = 0; for (int i = 0; i < d; i++) sm += N[i][jj] * U[i][j]; CW[jj][j] = sm; }
                double sm = 0; for (int i = 0; i < d; i++) sm += N[i][jj] * u0[i]; C0[jj] = sm; }
        }
        for (int q : G0.strict) { auto& f = s0.F[q]; double ag = 0; for (int j = 0; j < d; j++) ag += f.a[j] * G0.g[j]; double base = f.b - ag;
            Cond c; c.w.assign(d, 0); c.w[e] -= base; c.c = base;
            for (int jj = 0; jj < G0.r; jj++) { double ah = 0; for (int j = 0; j < d; j++) ah += f.a[j] * G0.H[jj][j];
                if (ah != 0) { for (int j = 0; j < d; j++) c.w[j] -= ah * CW[jj][j]; c.c -= ah * C0[jj]; } }
            jc.in.push_back(c); }
        for (int q : G1.strict) { auto& f = s1.F[q]; double ag = 0; for (int j = 0; j < d; j++) ag += f.a[j] * G1.g[j]; double base = f.b - ag;
            Cond c; c.w.assign(d, 0); c.w[e] += base; c.c = 0;
            for (int jj = 0; jj < G1.r; jj++) { double ah = 0; for (int j = 0; j < d; j++) ah += f.a[j] * G1.H[jj][j];
                if (ah != 0) { for (int j = 0; j < d; j++) c.w[j] -= ah * CW[G0.r + jj][j]; c.c -= ah * C0[G0.r + jj]; } }
            jc.in.push_back(c); }
        if (r < kQ - 1) { // equality conditions: (I - P_M) u(p) = 0
            vector<vector<double>> Pm(d, vector<double>(d, 0));
            for (int i = 0; i < d; i++) for (int j = 0; j < d; j++) { double sm = 0; for (int k = 0; k < r; k++) sm += N[i][k] * M[k][j]; Pm[i][j] = (i == j) - sm; }
            // careful: N = M^T (MM^T)^-1 so P = N M (d x d)
            for (int i = 0; i < d; i++) { Cond c; c.w.assign(d, 0); c.c = 0; for (int k = 0; k < d; k++) { for (int j = 0; j < d; j++) c.w[j] += Pm[i][k] * U[k][j]; c.c += Pm[i][k] * u0[k]; } jc.eq.push_back(c); }
        }
        J[e].push_back(jc);
    }
}
bool contains(const JoinC& j, const vector<double>& p) {
    for (auto& c : j.eq) { double s = c.c; for (int i = 0; i < d; i++) s += c.w[i] * p[i]; if (fabs(s) > 1e-9) return false; }
    for (auto& c : j.in) { double s = c.c; for (int i = 0; i < d; i++) s += c.w[i] * p[i]; if (s <= 1e-9) return false; }
    return true;
}
int main(int argc, char** argv) {
    string mode = argc > 1 ? argv[1] : "sample";
    cin >> d >> kQ;
    vector<int> active(d, 0);
    for (int e = 0; e < d; e++) for (int l = 0; l < 2; l++) {
        Slice& s = S[e][l]; int m; cin >> m; s.pts.assign(m, vector<ll>(d)); for (auto& p : s.pts) for (auto& x : p) cin >> x;
        int nf; cin >> nf; s.F.resize(nf); for (auto& f : s.F) { f.a.resize(d); for (auto& x : f.a) cin >> x; cin >> f.b >> f.mask; }
    }
    for (int e = 0; e < d; e++) if (S[e][0].pts.size() && S[e][1].pts.size()) { active[e] = 1; buildFaces(S[e][0]); buildFaces(S[e][1]); buildJoins(e, mode != "listall" && mode != "sampleall"); }
    if (mode == "listall") { for (int e = 0; e < d; e++) { int nb = 0, nbf = 0; for (auto& j : J[e]) if (j.idx > 1) { nb++; } printf("%d ", nb); } puts(""); return 0; }
    if (mode == "sampleall") mode = "sample";
    if (mode == "list") {
        for (int e = 0; e < d; e++) { int nb = 0; for (auto& j : J[e]) if (j.idx > 1) nb++; printf("e %d joins %zu bad %d\n", e, J[e].size(), nb);
            for (auto& j : J[e]) if (j.idx > 1) printf("  bad idx %d m0 %llu m1 %llu\n", j.idx, j.m0, j.m1); }
        return 0;
    }
    int nS; cin >> nS; vector<double> p(d);
    for (int t = 0; t < nS; t++) {
        for (auto& x : p) cin >> x; string out(d, '-');
        for (int e = 0; e < d; e++) { if (!active[e] || p[e] < 1e-9 || p[e] > 1 - 1e-9) continue; char st = '0';
            for (auto& j : J[e]) if (contains(j, p)) { if (j.idx == 1) { st = 'G'; break; } else st = 'B'; }
            out[e] = st; }
        puts(out.c_str());
    }
}
