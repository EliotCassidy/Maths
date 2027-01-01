// Smallest region around a finite set of integral points (d;x,y): bounds f+l*d+c>=0, f in {0,+-x,+-y,+-x+-y}, l,c integers.
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
struct V { int d, x, y; };
inline V operator+(V a, V b) { return {a.d + b.d, a.x + b.x, a.y + b.y}; }
inline V operator-(V a, V b) { return {a.d - b.d, a.x - b.x, a.y - b.y}; }
inline V operator*(int k, V a) { return {k * a.d, k * a.x, k * a.y}; }
inline int fl(int a, int b) { return a >= 0 ? a / b : -((-a + b - 1) / b); }
// p is outside iff an integral bound valid on all points of c is at most -1 at p
inline bool outside(const vector<V>& c, V p) {
  for (int A = -1; A <= 1; A++) for (int B = -1; B <= 1; B++) {
    if (!A && !B) continue;
    int lo = -1000000, hi = 1000000; bool ok = true;
    for (size_t s = 0; s < c.size() && ok; s++) {
      int D = c[s].d - p.d, F = A * (c[s].x - p.x) + B * (c[s].y - p.y) + 1;  // need l*D >= F
      if (!D) ok = F <= 0; else if (D > 0) lo = max(lo, -fl(-F, D)); else hi = min(hi, fl(-F, -D));
      if (lo > hi) ok = false;
    }
    if (ok) return true;
  }
  return false;
}
inline int cls(V p) { return 1 << ((p.d & 1) * 4 + (p.x & 1) * 2 + (p.y & 1)); }
// classes modulo two in `want` that the region misses
inline int miss(const vector<V>& c, int want = 255) {
  int got = 255 & ~want; V l = c[0], h = c[0];
  for (auto& p : c) { got |= cls(p); l = {min(l.d, p.d), min(l.x, p.x), min(l.y, p.y)}; h = {max(h.d, p.d), max(h.x, p.x), max(h.y, p.y)}; }
  for (int d = l.d; d <= h.d && got != 255; d++) for (int x = l.x; x <= h.x && got != 255; x++) for (int y = l.y; y <= h.y; y++) {
    V p = {d, x, y}; if (!(got & cls(p)) && !outside(c, p)) got |= cls(p); }
  return 255 & ~got;
}
inline vector<V> zono(V o, const vector<V>& g) {
  vector<V> c; for (int m = 0; m < 1 << g.size(); m++) { V p = o; for (size_t i = 0; i < g.size(); i++) if (m >> i & 1) p = p + g[i]; c.push_back(p); } return c; }
inline int det(V a, V b, V c) { return a.d * (b.x * c.y - b.y * c.x) - a.x * (b.d * c.y - b.y * c.d) + a.y * (b.d * c.x - b.x * c.d); }
