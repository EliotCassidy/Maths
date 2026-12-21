// Degree twelve, nine-column mixed-coordinate maximizers of rank seven.
// The ambient dimension is unrestricted. See README.md.
#include "../six_cube.hpp"

// Construct every possible nine-set in an injective six-coordinate projection.
set<M> candidates() {
  set<M> S = {1};
  for (int d = 1; d <= 6; d++) {
    set<M> A;
    for (auto w : S)
      each(i, ~w) A.insert(canon(w | bit(i)));
    S = std::move(A);
  }
  set<M> eight, nine;
  for (M w : S) {
    Basis B(w);
    if (B.d < 2)
      continue;
    each(i, ~w) if (minimal(B, i)) eight.insert(canon(w | bit(i)));
  }
  for (M w : eight) {
    M allow = ~w;
    each(i, w) {
      Basis B(w ^ bit(i));
      if (!B.d)
        continue;
      each(j, allow) if (!minimal(B, j)) allow &= ~bit(j);
      if (!allow)
        break;
    }
    each(j, allow) nine.insert(canon(w | bit(j)));
  }
  cout << "Projected classes: " << S.size() << " " << eight.size() << " "
       << nine.size() << endl;
  return nine;
}

// A normalized row must be binary on the nine columns and linear
// on their homogenized span. Assign bits on B, then extend uniquely.
vector<M> possible_rows(M w, const Basis &B) {
  vector<M> X;
  for (int u = 0; u < 128; u++) {
    M row = 0;
    bool good = true;
    each(i, w) {
      int z = 0;
      each(l, u) z += B.u[i][l];
      if (z != B.d && z != 0) {
        good = false;
        break;
      }
      if (z)
        row |= bit(i);
    }
    if (good && !(row & 1) && row)
      X.push_back(row);
  }
  return X;
}

int binary_rank(const vector<M> &rows) {
  array<M, 64> piv = {};
  int r = 0;
  for (M x : rows)
    while (x) {
      auto &v = piv[__builtin_ctzll(x)];
      if (v)
        x ^= v;
      else {
        v = x;
        r++;
        break;
      }
    }
  return r;
}

// The projected residue must lift integrally on every possible row.
bool lifts(const vector<M> &rows, Fiber &F, V h) {
  V a = F.numer(h);
  for (M x : rows) {
    int z = 0;
    for (int j = 0; j < 7; j++)
      if (bit(F.B.col[j]) & x)
        z += a[j];
    if (z % F.B.d)
      return false;
  }
  return true;
}

void check(M w) {
  assert(pc(w) == 9 && (w & 1));
  vector<M> L;
  bases(w, L);
  M b = 0;
  for (M a : L) {
    Basis B(a);
    if (!B.d)
      continue;
    if (!b)
      b = a;
    each(i, w ^ a) if (!minimal(B, i)) return;
  }
  assert(b);
  ctr[0]++;
  Fiber F(w, b);
  auto X = possible_rows(w, F.B);
  vector<M> P;
  for (M p = w; p; p = (p - 1) & w) {
    bool ok = !(pc(p) % 2);
    for (M x : X)
      if (pc(x & p) % 2)
        ok = false;
    if (ok)
      P.push_back(p);
  }
  vector<M> D;
  bases(w, D, 0, 3);
  for (auto d : D) {
    bool ok = true;
    for (M p : P)
      if (2 * pc(d & p) < pc(p))
        ok = false;
    if (!ok)
      continue;
    ctr[1]++;
    vector<M> R;
    for (M x : X) {
      bool good = true;
      for (M p : P)
        if (pc(p) == 2 * pc(p & d) && (pc(x & d) == 0 || pc(x & d) == 3) &&
            pc(x & p) != 0 && pc(x & p) != pc(p))
          good = false;
      if (good)
        R.push_back(x);
    }
    if (binary_rank(R) < 6)
      continue;
    ctr[2]++;
    V y{};
    each(i, w) y = add(y, cube[i], 1 + !!(bit(i) & d));
    Target t{y, 9, 2};
    if (F.bad(t))
      continue;
    ctr[3]++;
    M basis;
    for (V h : holes(w, basis)) {
      if (lifts(R, F, h) && F.atom(t, h)) {
        ok = false;
        break;
      }
    }
    if (!ok)
      continue;
    ctr[4]++;
    cout << "Unresolved " << w << " " << d << endl;
  }
}

int main() {
  init();
  assert(K == 12);
  for (auto w : candidates())
    check(w);
  cout << "Classes after relation tests: " << ctr[0] << endl;
  cout << "Doubled triples after parity, mixed rows, direct moves, lifted "
          "blocks:";
  for (int j = 1; j <= 4; j++)
    cout << " " << ctr[j];
  cout << endl;
  assert(!ctr[4]);
}
