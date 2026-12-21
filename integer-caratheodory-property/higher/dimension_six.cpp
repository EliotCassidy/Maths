// Exact dimension-six verification. See dimension_six.md for the argument.
// Run with assertions enabled. No saved search data are inputs.
#include "six_cube.hpp"

// A possible facet with primitive normal in {-1,0,1}^6.
// ht is the vertex slack. Record the excluded, tight and high vertices.
struct Cut {
  V h;
  M out, eq, hi;
  T ht;
};
vector<Cut> cuts;
void allcuts() {
  for (int m = 0; m < 729; m++) {
    V h{};
    int upper = 0, l = 0;
    for (int j = 1, t = m; j <= 6; j++, t /= 3) {
      h[j] = t % 3 - 1;
      upper += h[j] > 0;
      l -= h[j] < 0;
    }
    for (int b = l + 2; b < upper; b++) {
      h[0] = b;
      Cut c{h, 0, 0, 0, {}};
      for (int i = 0; i < 64; i++) {
        int z = b - inner_product(cube[i].begin() + 1, cube[i].end(),
                                  h.begin() + 1, 0);
        c.ht[i] = z;
        if (z < 0)
          c.out |= bit(i);
        if (z == 0)
          c.eq |= bit(i);
        if (z >= 2)
          c.hi |= bit(i);
      }
      cuts.push_back(c);
    }
  }
}
int slack(V y, V h) {
  return y[0] * h[0] - inner_product(y.begin() + 1, y.end(), h.begin() + 1, 0);
}
struct Req {
  M out, eq;
};
array<vector<Req>, 64> need;
// Every actual vertex needs a facet attaining a fractional endpoint.
bool endpoints(M w, Target t, const vector<Cut *> &L) {
  M todo = w;
  T bound;
  each(i, ~M(0)) {
    int u = t.maxcount + 1;
    for (int j = 1; j <= 6; j++)
      u = min(u, cube[i][j] ? t.y[j] : K - t.y[j]);
    bound[i] = u;
    need[i].clear();
  }
  for (auto p : L) {
    int s = slack(t.y, p->h);
    if (s < 2 || s >= 5 * (K - t.s + 1))
      continue;
    each(i, p->hi) {
      int r = p->ht[i];
      if (s < r * bound[i] && s % r) {
        todo &= ~bit(i);
        need[i].push_back({p->out, p->eq});
      }
    }
  }
  return !todo;
}
M root;
bool constraints(M w, M allowed) {
  each(i, w) {
    bool ok = false;
    for (auto [out, eq] : need[i])
      if (!(out & w) && pc(eq & allowed) >= 6) {
        ok = true;
        break;
      }
    if (!ok)
      return false;
  }
  return true;
}
// Delete unsupported optional vertices. For a required vertex exclude
// every point that lies beyond all its possible endpoint facets.
M shrink(M w, M live) {
  M old;
  do {
    old = live;
    each(i, live) {
      if (!(live & bit(i)))
        continue; // An earlier iteration may have removed this optional point.
      M bad = live;
      for (auto [out, eq] : need[i])
        if (!(out & w) && pc(eq & live) >= 6) {
          bad &= out;
          if (!bad)
            break;
        }
      if (bad == live) {
        if (bit(i) & w)
          return 0;
        live &= ~bit(i);
      } else if (w & bit(i))
        live &= ~bad;
    }
    assert(!(live & ~old) && !(w & ~live));
  } while (old != live);
  return live;
}
long long nodes;
// For rank-six supports we first test each possible auxiliary vertex on
// one side separately. An unfinished test keeps the vertex as possible.
int pass_budget = 0;
long long two_sided;
M permitted = ~M(0);
map<V, M> retained;
long long second_passes;
// True means unresolved. Exhaust the original unsplit blocks first.
// Once they are exhausted, search all bases in the enlarged vertex set.
bool recurse(Fiber &F, Target t, const vector<V> &H, M w, M live) {
  ++nodes;
  if (pass_budget && (nodes > pass_budget || pc(w) > (pass_budget == 15 ? 12 : 14)))
    return true;
  live = shrink(w, live);
  if (!live)
    return false;
  vector<M> best;
  for (auto h : H) {
    vector<M> A;
    bool done = false;
    for (auto e : splits.at(h))
      if (!(e & ~live)) {
        if (!(e & ~w)) {
          done = true;
          break;
        }
        A.push_back(e);
      }
    if (done)
      continue;
    if (A.empty())
      return false;
    if (best.empty() || A.size() < best.size())
      best.swap(A);
  }
  if (best.empty()) {
    M b;
    auto G = holes(w, b);
    for (auto h : G)
      if (F.atom(t, h))
        return false;
    if (G.empty()) {
      ctr[6]++;
      return true;
    }
    for (auto h : G) {
      vector<M> A;
      for (auto e : splits.at(h))
        if (!(e & ~live))
          A.push_back(e);
      if (!A.size())
        return false;
      if (best.empty() || A.size() < best.size())
        best.swap(A);
    }
  }
  for (M e : best) {
    if (!constraints(w | e, live))
      continue;
    if (!F.bad(t, (w | e) & ~root) && recurse(F, t, H, w | e, live))
      return true;
  }
  return false;
}

void report(string name) {
  cout << K << " " << name;
  for (int i : {0, 1, 2, 3, 4, 5, 7, 8})
    cout << " " << ctr[i];
  cout << endl;
  if (K >= 14 && name != "8/7") {
    cout << "Auxiliary branches rechecked: " << second_passes << endl;
    second_passes = 0;
    if (K == 15) {
      cout << "Two-sided targets rechecked: " << two_sided << endl;
      two_sided = 0;
    }
  }
  assert(!ctr[8]);
  fill(begin(ctr), end(ctr), 0);
}
void test(M w, M start, const vector<Target> &D) {
  initial = w;
  root = start;
  M b;
  auto H = holes(start, b);
  assert(b);
  Fiber F(start, b);
  vector<Cut *> L;
  for (auto &c : cuts)
    if (!(c.out & start))
      L.push_back(&c);
  for (auto t : D) {
    if (F.bad(t))
      continue;
    if (permitted == ~M(0))
      ctr[2]++;
    bool ok = true;
    for (auto h : H)
      if (F.atom(t, h)) {
        ok = false;
        break;
      }
    if (!ok)
      continue;
    if (permitted == ~M(0))
      ctr[3]++;
    if (!endpoints(start, t, L))
      continue;
    if (permitted == ~M(0))
      ctr[4]++;
    M allowed = start;
    each(i, ~start) if (!F.bad(t, bit(i))) allowed |= bit(i);
    allowed = shrink(start, allowed & permitted);
    if (!allowed)
      continue;
    if (permitted == ~M(0))
      ctr[5]++;
    nodes = 0;
    bool pass = recurse(F, t, H, start, allowed);
    ctr[7] += nodes;
    if (!pass)
      continue;
    if (pass_budget) {
      retained[t.y] |= start ^ w;
      continue;
    }
    ctr[8]++;
    cout << w << " " << start;
    for (int x : t.y)
      cout << " " << x;
    cout << endl;
  }
}
// Every true vertex on this side would survive its own first-pass
// branch. Intersect the live set with this necessary condition.
void on_side(M w, M side, M on) {
  multis(w);
  if (targets.empty())
    return;
  pass_budget = K >= 14 ? 15 : 0;
  retained.clear();
  each(i, side) test(w, w | bit(i), targets);
  if (!pass_budget)
    return;
  auto first = retained;
  retained.clear();
  pass_budget = K == 15 ? 500 : 0;
  int s = pc(w);
  for (const auto &[y, candidates] : first) {
    permitted = ~side | candidates;
    each(i, candidates) {
      ++second_passes;
      test(w, w | bit(i), {{y, s, K - s}});
    }
  }
  // An interior target on this hyperplane needs vertices on BOTH
  // sides. Each actual vertex must survive testing as the auxiliary.
  auto second = retained;
  for (const auto &[y, candidates] : second) {
    ++two_sided;
    M other = ~(on | side);
    permitted = ~side | candidates;
    for (int j = 0; j < 5; j++) {
      M before = permitted;
      pass_budget = j < 3 ? 15 : 500;
      retained.clear();
      each(i, permitted & ~on) test(w, w | bit(i), {{y, s, K - s}});
      permitted = on | retained[y];
      if (!(permitted & side) || !(permitted & other))
        break;
      if (j >= 3 && before == permitted)
        break;
    }
    if ((permitted & side) && (permitted & other)) {
      pass_budget = 0;
      each(i, permitted & side) test(w, w | bit(i), {{y, s, K - s}});
    }
  }
  pass_budget = 0;
  permitted = ~M(0);
}
M varying(M w) {
  int lo = 63, hi = 0;
  each(i, w) {
    lo &= i;
    hi |= i;
  }
  return lo ^ hi;
}
// Complete six columns by a cube vertex in an affine frame. Its
// coefficient detects the two sides of the hyperplane of the six.
bool flat(M w, M &on, M &side) {
  vector<M> L;
  bases(w, L, 0, 6);

  for (M a : L) {
    int i = __builtin_ctzll(w ^ a);
    each(j, ~a) {
      if (pc(j) > 1)
        continue;
      Basis B(a | bit(j));
      if (!B.d)
        continue;
      int k = 0;
      while (B.col[k] != int(j))
        k++;
      if (B.u[i][k] || !minimal(B, i))
        return false;
      M positive = 0, negative = 0;
      for (int t = 0; t < 64; t++) {
        if (B.u[t][k] > 0)
          positive |= bit(t);
        if (B.u[t][k] < 0)
          negative |= bit(t);
      }
      on = ~(positive | negative);
      side = pc(positive) < pc(negative) ? positive : negative;
      return true;
    }
  }
  return false;
}
int main(int argc, char **argv) {
  init();
  allcuts();
  if (argc != 2 || (string(argv[1]) != "12" && string(argv[1]) != "13" &&
                    string(argv[1]) != "14" && string(argv[1]) != "15")) {
    cerr << "Supply a degree from 12 to 15." << endl;
    return 2;
  }
  K = stoi(argv[1]);
  set<M> S = {1};
  for (int d = 1; d <= 6; d++) {
    set<M> A;
    for (auto w : S)
      each(i, ~w) A.insert(canon(w | bit(i)));
    S = std::move(A);
  }
  set<M> full, U;
  map<M, M> R;
  for (M w : S) {
    Basis B(w);
    if (B.d >= 2) {
      each(i, ~w) if (minimal(B, i)) full.insert(canon(w | bit(i)));
    } else if (!B.d) {
      M on, side;
      if (!flat(w, on, side))
        continue;
      if (varying(w) == 63)
        R[w] = side;
      each(i, on & ~w) {
        M q = w | bit(i);
        if (varying(q) != 63)
          continue;
        bool ok = true;
        each(j, w) {
          M dummy, s;
          if (!flat(q ^ bit(j), dummy, s)) {
            ok = false;
            break;
          }
        }
        if (ok)
          U.insert(canon(q));
      }
    }
  }
  cout << "Seven-sets and support classes (size/rank 7/6, 8/6, 8/7): "
       << S.size() << " " << R.size() << " " << U.size() << " " << full.size()
       << endl;
  assert(S.size() == 19735 && R.size() == 1167 && U.size() == 50 &&
         full.size() == 29696);
  cout << "Degree size/rank multisets filtered direct blocks endpoints live "
          "nodes unresolved"
       << endl;
  for (auto [w, side] : R) {
    M on, check;
    assert(flat(w, on, check) && check == side);
    on_side(w, side, on);
  }
  report("7/6");
  for (M w : U) {
    M on, side;
    bool ok = flat(w ^ (w & -w), on, side);
    assert(ok && !(w & ~on));
    on_side(w, side, on);
  }
  report("8/6");
  for (M w : full) {
    multis(w);
    if (!targets.empty())
      test(w, w, targets);
  }
  report("8/7");
}
