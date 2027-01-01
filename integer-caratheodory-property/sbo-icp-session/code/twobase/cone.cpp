// PART OF THE PROOF of Lemma 3 in twobase_REPORT.md.
// (1) rigid shapes with degrees (1,1,2): all have entries at most 3 once a generator of degree one is spatially zero.
// (2) two groups with two annihilated bases, z1=(1;0,0), z2=(1;1,1), total degree at most 6, entries at most 6.
#include "region.h"
int main() {
  long n = 0, m = 0; int big = 0;
  for (int r = 0; r < 2; r++) for (int s = 0; s < 2; s++) for (int p = -12; p <= 12; p++) for (int q = -12; q <= 12; q++)
    for (int t = -12; t <= 12; t++) for (int w = -12; w <= 12; w++) {
      V a = {1, p, q}, b = {1, t, w}, e = {2, r, s};
      if (((p + t + r) & 1) || ((q + w + s) & 1) || cls(a) == cls(b) || cls(e) == 1 || !det(a, b, e)) continue;
      n++; if (!miss(zono({0, 0, 0}, {a, b, e}))) continue;
      m++; V B = b - a, E = e - 2 * a; if (abs(B.x) != 1 || abs(B.y) != 1) { puts("FAIL diagonal"); return 1; }
      big = max({big, abs(B.x), abs(B.y), abs(E.x), abs(E.y)}); }
  printf("rigid candidates %ld missing %ld largest entry %d\n", n, m, big); if (big > 3) return 1;
  long tot = 0, found = 0; const int R = 6; V z1 = {1, 0, 0}, z2 = {1, 1, 1};
  for (int d = 0; d <= 4; d++) for (int e = d; d + e <= 4; e++) for (int r1 = 1; d + e + r1 < 6; r1++) for (int r2 = 1; d + e + r1 + r2 <= 6; r2++)
    for (int x = -R; x <= R; x++) for (int y = -R; y <= R; y++) for (int u = -R; u <= R; u++) for (int v = -R; v <= R; v++) {
      V a = {d, x, y}, b = {e, u, v};
      if (!det(a, b, z1) || !det(a, b, z2)) continue;
      tot++; if (!miss(zono({0, 0, 0}, {a, b, r1 * z1, r2 * z2}))) continue;
      found++; auto is = [](V p, int i, int j) { return p.d == 1 && p.x == i && p.y == j; };
      bool ok = r1 == 1 && r2 == 1 && ((is(a, 1, -1) && is(b, 2, 0)) || (is(b, 1, -1) && is(a, 2, 0)) || (is(a, -1, 1) && is(b, 0, 2)) || (is(b, -1, 1) && is(a, 0, 2)));
      if (!ok) { puts("FAIL shape"); return 1; } }
  printf("two groups, two bases: tested %ld missing %ld, all equal to the cone on a diamond\n", tot, found);
}
