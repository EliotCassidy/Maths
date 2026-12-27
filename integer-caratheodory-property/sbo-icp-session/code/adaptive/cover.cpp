// Adaptive binary states on coordinate faces. Input is prepared by input.py.
// Every pruning decision is an exact infeasibility or a valid removal.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <map>
#include <utility>
#include <vector>
using namespace std;
#ifdef NDEBUG
#error Assertions required
#endif
using I = int64_t;
using Wide = __int128;
using Vec = vector<int>;
int bits(int a) { return __builtin_popcount(a); }
const int N = 14, MAXROWS = 128;
I safe(Wide x) {
  assert(x > -(Wide(1) << 50) && x < (Wide(1) << 50));
  return I(x);
}

int n, rankQ, all, part, parts, firstSize, lastSize;
Vec vertices;
vector<pair<int, int>> bounds;
struct Counts {
  long long faces = 0, tests = 0, nodes = 0, single = 0, paired = 0, alt = 0,
            altPair = 0, fail = 0;
} stats[N + 1];
int sizeF, variables;
using Form = array<int, N>;
using Row = array<I, N + 1>;

// A dictionary represents nonnegative variables by nonnegative free
// coordinates and rows (constant + coefficients * coordinates) / den.
// The last column is the constant. Initial variables are nonnegative too.
struct Dictionary {
  I den = 1;
  int id[N]{};
  // Original forms of every basic and nonbasic variable. They are
  // only swapped during a pivot, never changed by row operations.
  Row freeForm[N]{};
  vector<Row> basicForm;
  vector<Row> rows;
  Dictionary() {
    for (int j = 0; j < variables; j++)
      id[j] = j, freeForm[j][j] = 1;
  }
  void add(const Form &a, int rhs = 0) {
    Row v{};
    v[variables] = -rhs * den;
    for (int h = 0; h < variables; h++)
      if (id[h] >= variables && a[h]) {
        const Row &r = rows[id[h] - variables];
        for (int j = 0; j <= variables; j++)
          v[j] = safe(Wide(v[j]) + Wide(a[h]) * r[j]);
      }
    // Original variables still free may have changed column.

    for (int h = 0; h < variables; h++)
      if (id[h] < variables)
        v[id[h]] = safe(Wide(v[id[h]]) + Wide(a[h]) * den);
    rows.push_back(v);
    Row form{};
    for (int j = 0; j < variables; j++)
      form[j] = a[j];
    form[variables] = -rhs;
    basicForm.push_back(form);
  }
  bool feasible() {
    for (int it = 0;; it++) {
      assert(it < 5000);
      int i = -1;
      for (int h = 0; h < (int)rows.size(); h++)
        if (rows[h][variables] < 0 &&
            (i < 0 || rows[h][variables] < rows[i][variables]))
          i = h;
      if (i < 0)
        return true;
      Row &r = rows[i];
      int j = -1;
      for (int c = 0; c < variables; c++)
        if (r[c] > 0 && (j < 0 || r[c] > r[j]))
          j = c;
      if (j < 0) {
        // Check the separating combination in original coordinates.
        // den*basic + sum(-r[c])*free[c] is a negative constant.
        assert(den > 0 && r[variables] < 0);
        for (int c = 0; c < variables; c++)
          assert(r[c] <= 0);
        for (int h = 0; h <= variables; h++) {
          Wide x = Wide(den) * basicForm[i][h];
          for (int c = 0; c < variables; c++)
            x -= Wide(r[c]) * freeForm[c][h];
          assert(x == (h == variables ? r[variables] : 0));
        }
        return false;
      }
      swap(freeForm[j], basicForm[i]);
      I pivot = r[j];
      for (int h = 0; h < (int)rows.size(); h++)
        if (h != i) {
          Row &v = rows[h];
          I p = v[j];
          if (!p && den == pivot)
            continue;
          for (int c = 0; c <= variables; c++)
            if (c != j) {
              Wide x = Wide(v[c]) * pivot - Wide(p) * r[c];
              assert(x % den == 0);
              v[c] = safe(x / den);
            }
        }
      for (int c = 0; c <= variables; c++)
        if (c != j)
          r[c] = -r[c];
      r[j] = den;
      den = pivot;
      for (int h = 0; h < variables; h++) {
        if (id[h] == j)
          id[h] = variables + i;
        else if (id[h] == variables + i)
          id[h] = j;
      }
    }
  }
  Row point() const {
    Row v{};
    for (int j = 0; j < variables; j++)
      if (id[j] >= variables)
        v[j] = rows[id[j] - variables][variables];
    return v;
  }
};

Form combine(Form a, int k, const Form &b) {
  for (int j = 0; j < variables; j++) {
    I w = I(a[j]) + I(k) * b[j];
    assert(abs(w) <= 100000);
    a[j] = int(w);
  }
  return a;
}
Form neg(Form a) {
  for (auto &v : a)
    v = -v;
  return a;
}
I value(const Form &a, const Row &p) {
  Wide v = 0;
  for (int j = 0; j < variables; j++)
    v += Wide(a[j]) * p[j];
  return safe(v);
}

struct Base {
  int b;
  array<unsigned char, MAXROWS> g;
  int score = 0;
};
struct Sector {
  vector<Form> g;
  vector<Base> bases;
  vector<int> eligible;
  int nr, f;

  array<int, MAXROWS> low;

  // A witness selects the bit z, one or two vertices, and in
  // the latter case the row h which recovers the first weight.
  struct Witness {
    int z, u, v = -1, h = -1;
  };

  Witness find(const Row &pt) const {
    I s[MAXROWS];
    for (int j = 0; j < (int)g.size(); j++)
      s[j] = value(g[j], pt);
    I m = s[f];
    assert(m >= 1);
    for (int i : eligible) {
      const auto &v = bases[i];
      int j = 0;
      while (j < nr && v.g[j] * m <= s[j])
        j++;
      if (j == nr)
        return {f, i};
    }
    // Search cost only. Acceptance is by the inequalities below.
    auto two = [&](int z, const Vec &pool, int stop) -> Witness {
      I b = s[z];
      assert(b >= m);
      for (int h = 0; h < stop; h++) {
        I q = s[h] / b, a = s[h] % b;
        if (!a || q >= n)
          continue;
        Vec left, right;
        for (int i : pool) {
          const auto &v = bases[i];
          I w = (v.g[h] == q + 1 ? a : (v.g[h] == q ? b - a : 0));
          if (!w)
            continue;
          int j = 0;
          while (j < stop && w * v.g[j] <= s[j])
            j++;
          if (j == stop)
            (v.g[h] == q + 1 ? left : right).push_back(i);
        }
        for (int i : left)
          for (int l : right) {
            auto &u = bases[i];
            auto &v = bases[l];
            int j = 0;
            while (j < stop && a * u.g[j] + (b - a) * v.g[j] <= s[j])
              j++;
            if (j == stop)
              return {z, i, l, h};
          }
      }
      return {-1, -1};
    };
    Witness w = two(f, eligible, nr);
    if (w.z >= 0)
      return w;
    int ng = int(g.size());
    for (int i = 0; i < (int)bases.size(); i++) {
      auto &v = bases[i];
      int z = -1;
      for (int j = nr; j < ng; j++)
        if (v.g[j] && (z < 0 || s[j] < s[z]))
          z = j;
      assert(z >= 0);
      int j = 0;
      while (j < ng && v.g[j] * s[z] <= s[j])
        j++;
      if (j == ng)
        return {z, i};
    }
    for (int z = nr; z < ng; z++)
      if (z != f) {
        Vec pool;
        for (int i = 0; i < (int)bases.size(); i++)
          if (bases[i].g[z])
            pool.push_back(i);
        w = two(z, pool, ng);
        if (w.z >= 0)
          return w;
      }
    return {-1, -1};
  }

  // Reconstruct the region from the indices alone.
  vector<Form> region(Witness w) const {
    auto [z, i, l, h] = w;
    bool pair = l >= 0;
    assert(z >= nr && z < (int)g.size());
    const Base &u = bases.at(i), &v = bases.at(pair ? l : i);
    assert(u.g[z] == 1 && v.g[z] == 1);
    vector<Form> tests;
    auto &st = stats[sizeF];
    Form t{};
    if (pair) {
      assert(h >= 0 && h < (int)g.size() && u.g[h] == v.g[h] + 1);
      t = combine(g[h], -v.g[h], g[z]);
      tests.push_back(t);
      tests.push_back(combine(g[z], -1, t));
      (z == f ? st.paired : st.altPair)++;
    } else {
      assert(h == -1);
      (z == f ? st.single : st.alt)++;
    }
    for (int j = 0; j < (int)g.size(); j++) {
      if (j == h || j == z)
        continue;
      int peak = max(u.g[j], v.g[j]);
      if (!peak)
        continue;
      if (z == f && (j >= nr || peak <= low[j]))
        continue;
      tests.push_back(
          combine(combine(g[j], -v.g[j], g[z]), v.g[j] - u.g[j], t));
    }
    return tests;
  }
};

bool cover(const Sector &c, Dictionary &d, int depth) {
  assert(depth < 300);
  auto &st = stats[sizeF];
  st.nodes++;
  if (!d.feasible())
    return true;
  Row p = d.point();
  auto w = c.find(p);
  if (w.z < 0) {
    st.fail++;
    if (st.fail <= 3) {
      fprintf(stderr, "uncovered bit %d at", c.f);
      for (auto &a : c.g)
        fprintf(stderr, " %lld", (long long)value(a, p));
      fprintf(stderr, "\n");
    }
    return false;
  }
  auto tests = c.region(w);
  // The complement of a conjunction is split at the first failed test.
  for (int j = 0; j < (int)tests.size(); j++) {
    auto &a = tests[j];
    assert(value(a, p) >= 0);
    Dictionary e = d;
    e.add(neg(a), 1);
    if (!cover(c, e, depth + 1))
      return false;
    d.add(a);
    if (!d.feasible())
      break;
  }
  return true;
}

void face(int fixed, int freeMask, const Vec &V) {
  int q = sizeF = bits(freeMask), r = rankQ - bits(fixed);
  if (q < firstSize || q > lastSize || r <= 1 || q - r <= 1)
    return;
  if (((fixed * 8192LL + freeMask) * 1234567 % 1000000007) % parts != part)
    return;
  stats[q].faces++;
  map<int, int> limits;
  for (auto [S, k] : bounds) {
    int a = S & freeMask, b = k - bits(S & fixed);
    if (b >= min(r, bits(a)))
      continue;
    if (!limits.count(a) || b < limits[a])
      limits[a] = b;
  }
  vector<pair<int, int>> H;
  for (auto [a, b] : limits) {
    bool needed = true;
    for (auto [s, h] : limits)
      if (s != a && h + bits(a & ~s) <= b) {
        needed = false;
        break;
      }
    if (needed)
      H.push_back({a, b});
  }
  if (H.empty())
    return;
  int nr = H.size();
  Vec labels;
  for (int x = freeMask; x; x &= x - 1) {
    int e = x & -x;
    labels.push_back(e);
    H.push_back({e, 1});
    H.push_back({freeMask ^ e, r});
  }
  assert(H.size() < MAXROWS);
  Sector c;
  c.nr = nr;
  for (int b : V) {
    Base v{};
    v.b = b;
    for (int j = 0; j < (int)H.size(); j++) {
      auto [s, h] = H[j];
      int diff = h - bits(s & b);
      assert(diff >= 0);
      v.g[j] = diff;
      v.score += diff;
    }
    c.bases.push_back(v);
  }
  sort(c.bases.begin(), c.bases.end(), [](auto &a, auto &b) {
    return a.score != b.score ? a.score < b.score : a.b < b.b;
  });
  // Coordinates are m+u_i and the total mass is 2m+t.
  // Fix one bit equal to m, eliminate another by the rank equation.
  variables = q;
  Form m{}, k{};
  m[0] = 1;
  k[0] = 2;
  k[1] = 1;

  for (int f = nr; f < (int)H.size(); f++) {
    stats[q].tests++;
    c.f = f;
    c.eligible.clear();
    c.low.fill(100);
    for (int i = 0; i < (int)c.bases.size(); i++)
      if (c.bases[i].g[f]) {
        c.eligible.push_back(i);
        for (int j = 0; j < nr; j++)
          c.low[j] = min(c.low[j], int(c.bases[i].g[j]));
      }
    assert(!c.eligible.empty());
    bool automatic = false;
    for (int i : c.eligible) {
      int j = 0;
      while (j < nr && c.bases[i].g[j] == c.low[j])
        j++;
      if (j == nr) {
        automatic = true;
        break;
      }
    }
    if (automatic)
      continue;
    int mark = (f - nr) / 2;
    swap(labels[0], labels[mark]);
    vector<Form> w(q, m);
    if ((f - nr) % 2 == 0)
      w[0][1] = 1;
    for (int i = 1; i < q - 1; i++)
      w[i][i + 1] = 1;
    w[q - 1] = combine(Form{}, r, k);
    for (int i = 0; i < q - 1; i++)
      w[q - 1] = combine(w[q - 1], -1, w[i]);
    Dictionary d;
    d.add(m, 1);
    c.g.clear();
    for (auto [s, h] : H) {
      Form z = combine(Form{}, h, k);
      for (int i = 0; i < q; i++)
        if (labels[i] & s)
          z = combine(z, -1, w[i]);
      c.g.push_back(z);
    }
    assert(c.g[f] == m);
    for (int j = nr; j < (int)H.size(); j++)
      d.add(combine(c.g[j], -1, m));
    for (int j = 0; j < nr; j++)
      d.add(c.g[j]);
    swap(labels[0], labels[mark]);
    if (!cover(c, d, 0) && stats[q].fail <= 3)
      fprintf(stderr, "fixed=%d free=%d q=%d\n", fixed, freeMask, q);
  }
}

// Enumerate coordinate faces exactly once using the mask of varying positions.
void visit(int todo, int fixed, int freeMask, const Vec &V) {
  if (V.empty() || bits(todo | freeMask) < firstSize)
    return;
  int a = 0, b = all;
  for (int v : V) {
    a |= v;
    b &= v;
  }
  if ((freeMask & (a ^ b)) != freeMask)
    return;
  if (!todo) {
    face(fixed, freeMask, V);
    return;
  }
  int e = todo & -todo;
  Vec L, R;
  for (int v : V)
    (v & e ? R : L).push_back(v);
  if (bits(freeMask) < lastSize)
    visit(todo ^ e, fixed, freeMask | e, V);
  visit(todo ^ e, fixed | e, freeMask, R);
  visit(todo ^ e, fixed, freeMask, L);
}

int main(int argc, char **argv) {
  assert(argc == 5);
  firstSize = atoi(argv[1]);
  lastSize = atoi(argv[2]);
  part = atoi(argv[3]);
  parts = atoi(argv[4]);
  assert(1 <= firstSize && firstSize <= lastSize && lastSize <= 13 &&
         0 <= part && part < parts);
  int nv, nh;
  assert(scanf("%d%d%d%d", &n, &rankQ, &nv, &nh) == 4);
  assert(n <= 13 && n >= 2 && rankQ >= 1 && rankQ < n && nv > 0 && nh >= 0);
  all = (1 << n) - 1;
  for (int i = 0; i < nv; i++) {
    int a;
    assert(scanf("%d", &a) == 1 && a >= 0 && a <= all && bits(a) == rankQ);
    vertices.push_back(a);
  }
  for (int i = 0; i < nh; i++) {
    int a, b;
    assert(scanf("%d%d", &a, &b) == 2 && a >= 0 && a <= all && b >= 0 &&
           b <= n);
    bounds.push_back({a, b});
  }
  for (int b : vertices)
    for (auto [S, h] : bounds)
      assert(bits(b & S) <= h);
  visit(all, 0, 0, vertices);
  long long errors = 0;
  for (int q = firstSize; q <= lastSize; q++) {
    auto c = stats[q];
    errors += c.fail;
    printf("q %d faces %lld tests %lld nodes %lld single %lld pair %lld alt "
           "%lld altPair %lld fail %lld\n",
           q, c.faces, c.tests, c.nodes, c.single, c.paired, c.alt, c.altPair,
           c.fail);
  }
  return errors ? 1 : 0;
}
