#pragma once
// Shared six-cube basis, residue and integer fiber routines.
#ifdef NDEBUG
#error Enable assertions
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <string>
#include <unordered_map>
#include <vector>
using namespace std;
using M = uint64_t;
using V = array<int, 7>;
using T = array<int, 64>;
#define each(i, x)                                                             \
  for (M _##i = (x), i = 0; _##i && (i = __builtin_ctzll(_##i), true);         \
       _##i &= _##i - 1)
M bit(int i) { return M(1) << i; }
int pc(M a) { return __builtin_popcountll(a); }
vector<T> syms;
V cube[64];
map<V, vector<M>> splits;
int K = 12;
// Every signed permutation can be normalized at one of the vertices.
M canon(M w) {
  M best = ~M(0);
  each(v, w) for (auto &p : syms) {
    M a = 0;
    each(i, w) {
      a |= bit(p[i ^ v]);
      if (a >= best)
        break;
    }
    best = min(best, a);
  }
  return best;
}
void init() {
  array<int, 6> perm{0, 1, 2, 3, 4, 5};
  do {
    T p{};
    for (int i = 0; i < 64; i++)
      for (int j = 0; j < 6; j++)
        p[i] |= ((i >> j) & 1) << perm[j];
    syms.push_back(p);
  } while (next_permutation(perm.begin(), perm.end()));
  for (int i = 0; i < 64; i++) {
    cube[i][0] = 1;
    for (int j = 1; j < 7; j++)
      cube[i][j] = i >> (j - 1) & 1;
  }
  for (int i = 0; i < 64; i++)
    for (int j = i; j < 64; j++) {
      V s;
      for (int t = 0; t < 7; t++)
        s[t] = cube[i][t] + cube[j][t];
      M w = bit(i) | bit(j);
      splits[s].push_back(w);
      for (int k = j; k < 64; k++) {
        V a = s;
        for (int t = 0; t < 7; t++)
          a[t] += cube[k][t];
        splits[a].push_back(w | bit(k));
      }
    }
}
// u[i] = |det B| times the coordinates of cube point i in basis B.
// Fraction-free elimination with row interchanges. The sign of d is
// used only with the correspondingly permuted inverse numerator.
struct Basis {
  V col;
  int d;
  array<V, 64> u;
  Basis(M w, bool only_det = false) {
    assert(pc(w) == 7);
    array<V, 7> a = {}, b = {};
    int k = 0;
    each(i, w) {
      col[k] = i;
      b[k][k] = 1;
      for (int j = 0; j < 7; j++)
        a[j][k] = cube[i][j];
      k++;
    }
    assert(k == 7);
    d = 1;
    for (int i = 0; i < 7; i++) {
      int j = i;
      while (j < 7 && !a[j][i])
        j++;
      if (j == 7) {
        d = 0;
        return;
      }
      swap(a[i], a[j]);
      swap(b[i], b[j]);
      for (int l = 0; l < 7; l++)
        if (l != i) {
          int f = a[l][i];
          for (int t = 0; t < 7; t++) {
            assert((b[l][t] * a[i][i] - f * b[i][t]) % d == 0);
            assert((a[l][t] * a[i][i] - f * a[i][t]) % d == 0);
            b[l][t] = (b[l][t] * a[i][i] - f * b[i][t]) / d;
            a[l][t] = (a[l][t] * a[i][i] - f * a[i][t]) / d;
          }
        }
      d = a[i][i];
    }
    assert(d && abs(d) <= 14);
    if (only_det)
      return;
    for (int i = 0; i < 64; i++)
      for (int j = 0; j < 7; j++)
        u[i][j] = (d < 0 ? -1 : 1) *
                  inner_product(b[j].begin(), b[j].end(), cube[i].begin(), 0);
    d = abs(d);
    for (int i = 0; i < 64; i++)
      for (int j = 0; j < 7; j++) {
        int s = 0;
        for (int l = 0; l < 7; l++)
          s += u[i][l] * cube[col[l]][j];
        assert(s == d * cube[i][j]);
      }
  }
  // Residues of lattice points in the half-open basis parallelepiped.
  vector<V> holes() {
    set<V> S;
    for (int i = 0; i <= 6; i++) {
      int v = i ? 1 << (i - 1) : 0;
      set<V> old = S;
      old.insert(V{});
      for (auto z : old)
        for (int t = 1; t < d; t++) {
          V r;
          for (int j = 0; j < 7; j++)
            r[j] = ((z[j] + u[v][j] * t) % d + d) % d;
          S.insert(r);
        }
    }
    assert((int)S.size() == d);
    vector<V> out;
    for (auto &z : S) {
      V h{};
      for (int j = 0; j < 7; j++)
        for (int i = 0; i < 7; i++)
          h[j] += z[i] * cube[col[i]][j];
      for (int &x : h) {
        assert(x % d == 0);
        x /= d;
      }
      if (h[0] == 2 || h[0] == 3)
        out.push_back(h);
    }
    return out;
  }
};
// Necessary condition on the signs of the primitive relation.
bool minimal(Basis &B, int i) {
  int g = B.d, maxpos = 0, maxneg = B.d;
  for (int u : B.u[i]) {
    g = gcd(u, g);
    maxpos = max(maxpos, u);
    maxneg = max(maxneg, -u);
  }
  return maxpos > g && maxneg > g;
}
struct Target {
  V y;
  int s, maxcount;
};
vector<Target> targets;
V add(V a, const V &b, int f = 1) {
  for (int i = 0; i < 7; i++)
    a[i] += b[i] * f;
  return a;
}
int xorword(M m) {
  int z = 0;
  each(i, m) z ^= i;
  return z;
}
long long ctr[30];
// Add extra copies in nondecreasing order. D records the repeated vertices.
void multis(M w) {
  targets.clear();
  int s = pc(w);
  vector<M> parity;
  V a{};
  each(i, w) a = add(a, cube[i]);
  for (M p = w; p; p = (p - 1) & w)
    if (pc(p) % 2 == 0 && !xorword(p))
      parity.push_back(p);
  auto rec = [&](auto &self, V y, M D, M avail, int last, int largest) -> void {
    if (y[0] == K) {
      ctr[0]++;
      for (M p : parity)
        if (2 * pc(p & D) < pc(p))
          return;
      for (int i = 1; i <= 6; i++)
        if (y[i] < 2 || y[i] > K - 2)
          return;
      targets.push_back({y, s, s == 8 ? largest : K - s});
      return;
    }
    each(j, avail) {
      int t = (D & bit(j)) ? last + 1 : 2;
      if (t <= K - s)
        self(self, add(y, cube[j]), D | bit(j), avail & (~M(0) << j), t,
             max(t, largest));
    }
  };
  rec(rec, a, 0, w, 1, 1);
  ctr[1] += targets.size();
}
M initial;
// Keep a fixed basis. Enumerate multiplicities on all other columns,
// then use the inverse numerators to recover the basis coefficients.
struct Fiber {
  Basis B;
  M extra;
  Fiber(M w, M b) : B(b), extra(w ^ b) { assert(B.d > 0); }
  V numer(V y) {
    V a{};
    for (int i = 0; i < 7; i++)
      a[i] = B.u[0][i] * y[0];
    for (int j = 1; j <= 6; j++)
      for (int i = 0; i < 7; i++)
        a[i] += (B.u[bit(j - 1)][i] - B.u[0][i]) * y[j];
    return a;
  }
  bool solve(V a, int deg, M x, int cost, int reps, int s, M used = 0) {
    if (cost > s || deg < 0)
      return false;
    int size = cost, r = reps;
    for (int j : a) {
      if (j < 0 || j % B.d)
        goto more;
      size += (j > 0);
      r += (j > B.d);
    }
    if (size < s || (size == s && r < 2))
      return true;
    // The equality pc(used)==cost excludes fictitious slots of an
    // unsplit block. Only actual vertices can certify independence here.
    if (s == 7 && size == 7 && pc(used) == cost) {
      M sub = used;
      for (int j = 0; j < 7; j++)
        if (a[j])
          sub |= bit(B.col[j]);
      if (sub != initial && Basis(sub, true).d)
        return true;
    }
  more:
    each(i, x) {
      V u = a;
      for (int t = 1; t <= deg; t++) {
        u = add(u, B.u[i], -1);
        if (solve(u, deg - t, x & ~((bit(i) - 1) | bit(i)), cost + 1,
                  reps + (t > 1), s, used | bit(i)))
          return true;
      }
    }
    return false;
  }
  bool bad(Target t, M more = 0) {
    return solve(numer(t.y), K, extra | more, 0, 0, t.s);
  }
  // Charge h[0] slots for reusing a single split of h.
  bool atom(Target t, V h) {
    V a = numer(t.y), b = numer(h);
    for (int u = 1; u * h[0] <= K; u++) {
      a = add(a, b, -1);
      if (solve(a, K - u * h[0], extra, h[0], (u > 1) * h[0], t.s))
        return true;
    }
    return false;
  }
};
void bases(M w, vector<M> &L, M a = 0, int k = 7) {
  if (!k) {
    L.push_back(a);
    return;
  }
  while (pc(w) >= k) {
    M i = w & -w;
    w -= i;
    bases(w, L, a | i, k - 1);
  }
}
// Cache only by vertex set. The contents never depend on the target.
unordered_map<M, pair<M, vector<V>>> cache;
vector<V> holes(M w, M &basis) {
  auto it = cache.find(w);
  if (it != cache.end()) {
    basis = it->second.first;
    return it->second.second;
  }

  vector<M> L;
  bases(w, L);
  set<V> H;
  basis = 0;
  for (M a : L) {
    Basis b(a);
    if (!b.d)
      continue;
    if (!basis)
      basis = a;
    if (b.d < 2)
      continue;
    for (V h : b.holes())
      H.insert(h);
  }
  vector<V> ans;
  for (auto h : H) {
    bool found = false;
    for (M e : splits.at(h))
      if (!(e & ~w)) {
        found = true;
        break;
      }
    if (!found)
      ans.push_back(h);
  }
  sort(ans.begin(), ans.end(), [](auto a, auto b) {
    return make_pair(splits.at(a).size(), a) <
           make_pair(splits.at(b).size(), b);
  });
  if (cache.size() > 40000)
    cache.clear();
  cache.emplace(w, make_pair(basis, ans));
  return ans;
}
