// brute-force matroid + SBO check. input: n, then number of bases, then bases as bitmasks (one per line)
// output: "matroid 0/1  sbo 0/1" and a failing pair if any.
#include <bits/stdc++.h>
using namespace std;
int n; vector<char> isB; vector<unsigned> B;
vector<int> A, C; int m; vector<int> sig; vector<char> used; unsigned S;
// check all subsets X of {0..j} containing j: (S - X) ∪ sigma(X) basis
bool rec(int j) {
    if (j == m) return true;
    for (int c = 0; c < m; c++) if (!used[c]) {
        sig[j] = c; bool ok = true;
        for (unsigned sub = 0; sub < (1u << j) && ok; sub++) {
            unsigned X = S; X &= ~(1u << A[j]); X |= 1u << C[c];
            for (int i = 0; i < j; i++) if (sub >> i & 1) { X &= ~(1u << A[i]); X |= 1u << C[sig[i]]; }
            if (!isB[X]) ok = false;
        }
        if (ok) { used[c] = 1; if (rec(j + 1)) return true; used[c] = 0; }
    }
    return false;
}
int main() {
    int k; cin >> n >> k; isB.assign(1u << n, 0);
    for (int i = 0; i < k; i++) { unsigned b; cin >> b; B.push_back(b); isB[b] = 1; }
    // basis exchange
    bool mat = true;
    for (unsigned s : B) for (unsigned t : B) if (s != t) {
        unsigned d = s & ~t;
        for (int x = 0; x < n; x++) if (d >> x & 1) {
            bool f = false; unsigned e = t & ~s;
            for (int y = 0; y < n; y++) if (e >> y & 1) if (isB[(s & ~(1u << x)) | (1u << y)]) { f = true; break; }
            if (!f) { mat = false; }
        }
    }
    bool sbo = true; long cntfail = 0;
    for (size_t a = 0; a < B.size(); a++) for (size_t b = a + 1; b < B.size(); b++) {
        S = B[a]; unsigned T = B[b]; A.clear(); C.clear();
        for (int x = 0; x < n; x++) { if ((S & ~T) >> x & 1) A.push_back(x); if ((T & ~S) >> x & 1) C.push_back(x); }
        m = A.size(); sig.assign(m, -1); used.assign(m, 0);
        if (!rec(0)) { if (cntfail < 200) printf("fail %u %u\n", S, T); sbo = false; cntfail++; }
    }
    printf("matroid %d sbo %d nfail %ld\n", (int)mat, (int)sbo, cntfail);
}
