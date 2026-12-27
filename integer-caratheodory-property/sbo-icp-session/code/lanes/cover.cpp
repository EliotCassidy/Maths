// Cover the cone of tagged columns by unit determinants. Facets from inputs.py.
#include <algorithm>
#include <array>
#include <bitset>
#include <cassert>
#include <climits>
#include <iostream>
#include <utility>
#include <vector>
#ifdef NDEBUG
#error Enable assertions
#endif
using namespace std;
constexpr int N = 14, Max = 256, Bound = 1000000;
using Point = array<int,N>;
using Mat = array<Point,N>;
using List = vector<int>;
using Set = bitset<Max>;
using I = long long;
int n, nv, nh;
Point V[Max], H[Max];
int slack[Max][Max];
Set tight[Max];
Mat simplex;
I leaves, nonunit, nodes, tries;
int largest, deepest;

int exact(I num, int den) {
    assert(den && num % den == 0);
    I x = num / den;
    assert(-Bound <= x && x <= Bound);
    return int(x);
}

int dot(const Point &a, const Point &v) {
    int z = 0;
    for (int i=0; i<n; ++i) z += a[i]*v[i];
    return z;
}

// The invariant is inv * current_columns = det * I, det > 0.
// A replacement at i gives determinant multiplier a[i]/det.
bool cover(int det, const Mat &inv, int depth) {
    assert(det > 1);
    if (depth > 6 || ++tries > 20000) return false;
    ++nodes;
    deepest = max(deepest,depth);
    for (int limit : {det-1, det}) {
        if (depth >= 4 && limit == det) break;
        for (int v=0; v<nv; ++v) {
            Point a{};
            int peak = 0;
            for (int i=0; i<n; ++i) {
                a[i] = dot(inv[i],V[v]);
                peak = max(peak,a[i]);
                if (peak > limit) break;
            }
            if (peak > limit || (limit == det && peak < det)) continue;
            assert(peak > 0);
            bool ok = true;
            for (int i=0; i<n && ok; ++i) if (a[i] > 1) {
                Mat next = inv;
                for (int j=0; j<n; ++j) if (j != i)
                    for (int k=0; k<n; ++k)
                        next[j][k] = exact(I(a[i])*inv[j][k]-I(a[j])*inv[i][k],det);
                ok = cover(a[i],next,depth+1);
            }
            if (ok) return true;
        }
    }
    return false;
}

bool check_simplex(Mat a) {
    // Fraction-free Gauss-Jordan with row interchanges.
    ++leaves;
    Mat inv{};
    int det = 1;
    for (int i=0; i<n; ++i) inv[i][i] = 1;
    for (int i=0; i<n; ++i) {
        int j = i;
        while (j<n && !a[j][i]) ++j;
        assert(j<n);
        swap(a[i],a[j]);
        swap(inv[i],inv[j]);
        int d = a[i][i];
        for (int l=0; l<n; ++l) if (l != i) {
            for (int k=0; k<n; ++k)
                inv[l][k] = exact(I(d)*inv[l][k]-I(a[l][i])*inv[i][k],det);
            for (int k=i+1; k<n; ++k)
                a[l][k] = exact(I(d)*a[l][k]-I(a[l][i])*a[i][k],det);
        }
        det = d;
    }
    if (det < 0) {
        det = -det;
        for (auto &row:inv) for (int &x:row) x = -x;
    }
    for (int i=0; i<n; ++i) for (int j=0; j<n; ++j) {
        int z = 0;
        for (int k=0; k<n; ++k) z += inv[i][k]*simplex[k][j];
        assert(z == (i==j ? det : 0));
    }
    largest = max(largest,det);
    if (det == 1) return true;
    ++nonunit;
    tries = 0;
    return cover(det,inv,0);
}

bool descend(const List &vs, const List &hs, int k) {
    assert(k>0 && int(vs.size())>=k);
    if (int(vs.size()) == k) {
        for (int i=0; i<k; ++i) for (int j=0; j<n; ++j) simplex[j][i] = V[vs[i]][j];
        return check_simplex(simplex);
    }
    Set mask;
    for (int v:vs) mask.set(v);
    // Inclusion-maximal proper intersections are the facets of this face.
    vector<pair<Set,int>> fac;
    for (int i:hs) {
        Set z = tight[i] & mask;
        if (z==mask || int(z.count())<k-1) continue;
        bool use = true;
        for (auto &p:fac) if ((z & p.first) == z) {use=false; break;}
        if (use) {
            fac.erase(remove_if(fac.begin(),fac.end(),
                      [&](auto &p){return (p.first & z)==p.first;}),fac.end());
            fac.emplace_back(z,i);
        }
    }
    List hh;
    for (auto &p:fac) hh.push_back(p.second);
    int best = INT_MAX, u = -1;
    for (int v:vs) {
        int cost = 0;
        for (int i:hh) if (slack[i][v]) cost += 1+(slack[i][v]-1)*100;
        if (cost < best) {best=cost; u=v;}
    }
    assert(u>=0 && best>0);
    for (int j=0; j<n; ++j) simplex[j][k-1] = V[u][j];
    for (int i:hh) if (slack[i][u]) {
        List sub;
        for (int v:vs) if (!slack[i][v]) sub.push_back(v);
        if (!descend(sub,hh,k-1)) return false;
    }
    return true;
}

int main() {
    cin >> n >> nv >> nh;
    assert(cin && n>0 && n<=N && nv>=n && nv<=Max && nh>=n && nh<=Max);
    List vs,hs;
    for (int i=0; i<nv; ++i) {
        vs.push_back(i);
        for (int j=0; j<n; ++j) {
            cin >> V[i][j];
            assert(cin && (V[i][j]==0 || V[i][j]==1));
        }
    }
    for (int i=0; i<nh; ++i) {
        hs.push_back(i);
        for (int j=0; j<n; ++j) {
            cin >> H[i][j];
            assert(cin && H[i][j]>=-100 && H[i][j]<=100);
        }
        for (int v=0; v<nv; ++v) {
            slack[i][v] = dot(H[i],V[v]);
            assert(slack[i][v]>=0);
            if (!slack[i][v]) tight[i].set(v);
        }
    }
    bool ok = descend(vs,hs,n);
    cout << "rows " << n << " columns " << nv << " facets " << nh
         << " simplices " << leaves << " nonunit " << nonunit << " max " << largest
         << " search " << nodes << " depth " << deepest << " covered " << ok << endl;
    return ok ? 0 : 1;
}
