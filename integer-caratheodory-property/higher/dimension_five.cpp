// All-degree check for faces of affine dimension five. See dimension_five.md.
// c++ -O3 -std=c++17 dimension_five.cpp -o /tmp/icp5
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <limits>
#include <map>
#include <numeric>
#include <set>
#include <utility>
#include <vector>
#ifdef NDEBUG
#error Enable assertions for this verifier.
#endif

using namespace std;
using Mask = uint32_t;
using Vector = array<int, 6>;
constexpr Mask ALL = numeric_limits<Mask>::max();
constexpr int NUM_BASES = 906192; // binomial(32,6)
int binom[33][7], determinants[NUM_BASES];
Vector cube[32];
vector<array<int, 32>> symmetries;
map<Vector, vector<Mask>> splits;

Mask bit(int i) { return Mask(1) << i; }
int population(Mask w) { return __builtin_popcount(w); }

// Indices of the set bits, low to high.
struct Bits {
    Mask w;
    Bits begin() const { return *this; }
    Bits end() const { return {0}; }
    int operator*() const { return __builtin_ctz(w); }
    bool operator!=(Bits other) const { return w != other.w; }
    void operator++() { w &= w-1; }
};

Mask next_subset(Mask w) {
    // Next larger 32-bit mask of the same population, or zero at the end.
    Mask low = w & -w, high = w + low;
    return high ? high | (((w ^ high) >> 2) / low) : 0;
}

int index_of(Mask w) {
    int answer = 0, k = 1;
    for (int j : Bits{w}) answer += binom[j][k++];
    assert(k == 7 && answer < NUM_BASES);
    return answer;
}

int determinant(Mask w) { return determinants[index_of(w)]; }

Mask canonical(Mask w) {
    Mask best = ALL;
    for (int origin : Bits{w}) {
        for (const auto& p : symmetries) {
            Mask a = 0;
            for (int i : Bits{w}) {
                a |= bit(p[i ^ origin]);
                if (a >= best) break;
            }
            best = min(a, best);
        }
    }
    assert(population(best) == population(w));
    return best;
}

int laplace(array<Vector,6> a, int n) {
    if (n == 1) return a[0][0];
    int value = 0;
    for (int i = 0; i < n; ++i) if (a[n-1][i]) {
        for (int j = 0; j < n; ++j) swap(a[j][i], a[j][n-1]);
        value += (i == n-1 ? 1 : -1)*laplace(a, n-1);
        for (int j = 0; j < n; ++j) swap(a[j][i], a[j][n-1]);
    }
    return value;
}

// Independent determinant cross-check by fraction-free elimination.
int bareiss(array<Vector,6> a) {
    int previous = 1, sign = 1;
    for (int i = 0; i < 5; ++i) {
        int p = i;
        while (p < 6 && !a[p][i]) ++p;
        if (p == 6) return 0;
        if (p != i) { swap(a[i], a[p]); sign = -sign; }
        for (int j = i+1; j < 6; ++j) for (int k = i+1; k < 6; ++k) {
            int v = a[i][i]*a[j][k] - a[j][i]*a[i][k];
            assert(v % previous == 0);
            a[j][k] = v/previous;
        }
        previous = a[i][i];
    }
    return sign*a[5][5];
}

void init() {
    for (int i = 0; i <= 32; ++i)
        for (int j = 0; j <= min(6,i); ++j)
            binom[i][j] = j ? binom[i-1][j-1] + binom[i-1][j] : 1;
    array<int, 5> perm{0,1,2,3,4};
    do {
        array<int,32> p{};
        for (int i = 0; i < 32; ++i)
            for (int j = 0; j < 5; ++j) p[i] |= ((i >> j) & 1) << perm[j];
        symmetries.push_back(p);
    } while (next_permutation(perm.begin(), perm.end()));
    for (int i = 0; i < 32; ++i) {
        cube[i][0] = 1;
        for (int j = 1; j < 6; ++j) cube[i][j] = (i >> (j-1)) & 1;
    }
    for (int i = 0; i < 32; ++i) for (int j = i; j < 32; ++j) {
        Vector s;
        for (int t = 0; t < 6; ++t) s[t] = cube[i][t] + cube[j][t];
        Mask w = bit(i) | bit(j);
        splits[s].push_back(w);
        for (int k = j; k < 32; ++k) {
            Vector a = s;
            for (int t = 0; t < 6; ++t) a[t] += cube[k][t];
            splits[a].push_back(w | bit(k));
        }
    }
    int count = 0;
    for (Mask w = 63; w; w = next_subset(w)) {
        array<Vector,6> a;
        int k = 0;
        for (int i : Bits{w}) a[k++] = cube[i];
        int d = laplace(a, 6);
        assert(abs(d) <= 6 && d == bareiss(a));
        assert(index_of(w) == count);
        determinants[count++] = d;
    }
    assert(count == NUM_BASES);
}

struct Move { int j; Vector num; };
struct Basis { Mask mask; Vector col; int d; vector<Move> moves; };

// Keep only bases that cannot already represent all of the group Z W.
vector<Basis> unresolved(Mask w) {
    vector<Basis> result;
    for (Mask sub = w; sub; sub = (sub-1) & w) {
        if (population(sub) != 6) continue;
        int d = determinant(sub);
        if (abs(d) < 2) continue;
        Basis b{sub, {}, abs(d), {}};
        int k = 0;
        for (int i : Bits{sub}) b.col[k++] = i;
        bool nonintegral = false;
        for (int j : Bits{w ^ sub}) {
            Move u{j, {}};
            for (int l = 0; l < 6; ++l) {
                Mask rest = sub ^ bit(b.col[l]);
                int shift = l - population(rest & (bit(j)-1));
                u.num[l] = determinant(rest | bit(j)) * (d > 0 ? 1 : -1)
                           * (shift % 2 ? -1 : 1);
                if (u.num[l] % b.d) nonintegral = true;
            }
            for (int q = 0; q < 6; ++q) {
                int value = 0;
                for (int t = 0; t < 6; ++t) value += cube[b.col[t]][q]*u.num[t];
                assert(value == b.d*cube[j][q]);
            }
            b.moves.push_back(u);
        }
        if (nonintegral) result.push_back(std::move(b));
    }
    return result;
}

// Substitute a new column until the first old coefficient vanishes.
// Every positive pivot in this substitution must lead to a covered basis.
void propagate(vector<Basis>& bases) {
    set<Mask> pending;
    for (auto& b : bases) pending.insert(b.mask);
    bool changed = true;
    while (changed) {
        changed = false;
        for (auto& b : bases) if (pending.count(b.mask)) {
            for (auto& u : b.moves) {
                bool ok = true;
                for (int i = 0; i < 6; ++i) if (u.num[i] > 0) {
                    Mask next = b.mask ^ bit(b.col[i]) ^ bit(u.j);
                    if (pending.count(next)) { ok = false; break; }
                }
                if (ok) { pending.erase(b.mask); changed = true; break; }
            }
        }
    }
    bases.erase(remove_if(bases.begin(), bases.end(),
                [&](const Basis& b) { return !pending.count(b.mask); }), bases.end());
}

Vector forced_block(Mask w, const vector<Basis>& bases) {
    set<Vector> options;
    for (auto& b : bases) for (auto& u : b.moves) for (int t = 1; t < b.d; ++t) {
        Vector h{};
        for (int i = 0; i < 6; ++i) {
            int r = (u.num[i]*t % b.d + b.d) % b.d;
            for (int j = 0; j < 6; ++j) h[j] += cube[b.col[i]][j]*r;
        }
        for (int& x : h) { assert(x % b.d == 0); x /= b.d; }
        if (h[0] == 2 || h[0] == 3) options.insert(h);
    }
    // Prefer a small number of branches. The score is irrelevant to validity.
    int best = 1000000;
    Vector keep{};
    for (auto& h : options) {
        int cost = 0;
        for (Mask e : splits.at(h)) {
            if (!(e & ~w)) { cost = 1000000; break; }
            cost += 100 + population(e & ~w);
        }
        if (cost < best) { best = cost; keep = h; }
    }
    return keep;
}

// One facet of conv(W) whose primitive spatial normal has magnitude >1
// in some coordinate. Return all cube vertices strictly beyond it.
Mask outside(Mask w) {
    Mask best = ALL;
    for (Mask t = 31; t; t = next_subset(t)) {
        if (t & ~w) continue;
        Mask pos = 0, neg = 0;
        array<int,32> h{};
        for (int i : Bits{~t}) {
            int v = determinant(t | bit(i));
            if (population(t & (bit(i)-1)) % 2) v = -v;
            h[i] = v;
            if (v > 0) pos |= bit(i);
            if (v < 0) neg |= bit(i);
        }
        if ((pos & w) && (neg & w)) continue;
        if (!(pos & w) && !(neg & w)) continue;
        Mask out = (pos & w) ? neg : pos;
        if (population(out) >= population(best)) continue;
        int g = 0, largest = 0;
        for (int j = 0; j < 5; ++j) {
            int a = abs(h[1 << j] - h[0]);
            g = gcd(a, g);
            largest = max(largest, a);
        }
        if (largest > g) {
            for (int i = 0; i < 32; ++i) {
                int value = h[0];
                for (int j = 0; j < 5; ++j)
                    if (i & (1 << j)) value += h[1 << j] - h[0];
                assert(value == h[i]);
            }
            assert(out && !(out & w));
            best = out;
        }
    }
    return best;
}

set<Mask> seen;
int covered = 0, blocks = 0, facets = 0, largest = 0;

void visit(Mask w) {
    w = canonical(w);
    if (!seen.insert(w).second) return;
    largest = max(largest, population(w));
    auto bases = unresolved(w);
    propagate(bases);
    if (bases.empty()) { ++covered; return; }
    Vector h = forced_block(w, bases);
    if (h[0]) {
        ++blocks;
        for (Mask e : splits.at(h)) {
            assert(e & ~w);
            visit(w | e);
        }
        return;
    }
    Mask out = outside(w);
    if (out == ALL) cerr << "Unresolved mask " << w << endl;
    assert(out != ALL && out);
    ++facets;
    for (int i : Bits{out}) visit(w | bit(i));
}

int main() {
    init();
    set<Mask> roots;
    int checked = 0;
    // Seven points include the origin after a cube symmetry.
    for (Mask w = 127; w; w = next_subset(w)) if (w & 1) {
        ++checked;
        int g = 0, high = 0, low = 0, sign = 1;
        for (int i : Bits{w}) {
            int x = sign*determinant(w ^ bit(i));
            g = gcd(g, x);
            high = max(high, x);
            low = min(low, x);
            sign *= -1;
        }
        if (g && high > g && low < -g) roots.insert(canonical(w));
    }
    assert(checked == 736281 && roots.size() == 211);
    cout << "Seven-sets checked, canonical roots: " << checked << " " << roots.size() << endl;
    for (Mask w : roots) visit(w);
    cout << "States, largest size: " << seen.size() << " " << largest << endl;
    cout << "Covered, IDP branches, facet branches: " << covered << " "
         << blocks << " " << facets << endl;
    assert(covered + blocks + facets == (int)seen.size());
    cout << "All checks passed." << endl;
}
