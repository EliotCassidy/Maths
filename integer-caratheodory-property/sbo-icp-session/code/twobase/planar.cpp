// Supplementary bounded check of Lemmas 4 and 5 in twobase_REPORT.md.
#include "region.h"
int main() {
  long n = 0, a1 = 0, a2 = 0, n3 = 0, bad = 0;
  for (int dg = 0; dg < 2; dg++) for (int sw = 0; sw < 2; sw++) { V z1 = {1, 0, 0}, z2 = {1, 1, dg}; if (sw) swap(z1, z2);
    for (int u = 1; u <= 5; u++) for (int d = 2; d <= 12; d++) {
      V e = u * z1 - d * z2; auto H = zono({0, 0, 0}, {z1, z2, e}); int lo = min(0, u - d) - 3, hi = max(2, 2 + u - d) + 3;
      for (int t = lo; t <= hi; t++) for (int x = -7; x <= 7; x++) for (int y = -7; y <= 7; y++) {
        if (dg ? x == y : !y) continue;
        auto U = H; U.push_back({t, x, y}); n++; if (!miss(U)) continue;
        if (!dg && u == 1) a1++; else if (u == d && 0 <= t && t <= 2) a2++; else bad++; }
      for (int i = 0; i < 2; i++) for (int j = 0; j < 2; j++) { V z = {1, i, j}; if ((z.x == z1.x && z.y == z1.y) || (z.x == z2.x && z.y == z2.y)) continue;
        auto U = H; U.push_back(2 * z); n3++; if (miss(U)) bad++; } } }
  printf("one point off the plane: %ld tests, missing %ld (adjacent, u=1) and %ld (degree zero), others %ld\n", n, a1, a2, bad);
  printf("two copies of a third base: %ld tests, none missing\n", n3); return bad != 0;
}
