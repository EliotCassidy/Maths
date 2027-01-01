// Verifies the case proofs of square_REPORT.md.  Usage: check < certificates.txt
// PART OF THE PROOF.  Shares no code with search.py.  All arithmetic is in integers.
// A slack is l*d+a*x+b*y with value k at J.  Every known fact is a lower bound k >= (A*l+B)/C with C=1 or 3.
// Each test below compares such bounds, so its truth for l in a fixed class modulo 3 is constant once l exceeds
// 3*(2*M+2), where M bounds all |B|.  The final assertion shows that the range l<=LMAX passes that point.
#include <array>
#include <cstdio>
#include <cstdlib>
#include <iostream>
#include <map>
#include <set>
#include <sstream>
#include <string>
#include <vector>
using namespace std;
typedef array<int, 3> P;
const int LMAX = 400;
int M = 0;
[[noreturn]] void fail(const string& s) { cout << "REJECTED: " << s << endl; exit(1); }
int ceil3(int a) { return a >= 0 ? (a + 2) / 3 : -((-a) / 3); }
P diff(P a, P b) { return {a[0] - b[0], a[1] - b[1], a[2] - b[2]}; }
P times(int n, P a) { return {n * a[0], n * a[1], n * a[2]}; }
struct Form { int l, a, b; int at(P p) const { M = max(M, abs(a * p[1] + b * p[2])); return l * p[0] + a * p[1] + b * p[2]; } };
struct Case {
  vector<P> z; P w; array<int, 3> T;
  int start(const Form& f, bool& ok) const {  // least k allowed by g(W)>=4, the three copies, and the face
    vector<int> c; for (P q : z) c.push_back(f.at(q));
    int m = c[0], cnt = 0, s = 0; for (int x : c) m = min(m, x);
    ok = m >= 0 && (f.l || f.a || f.b); if (!ok) return 0;
    for (int x : c) cnt += x == m;
    for (int t : T) s += c[t];
    int need = max(4, 3 * m + (m > 0 && cnt == 1 ? 1 : 0));
    need = max(need, s + (T[0] == T[1] && T[1] == T[2] && s > 0 ? 1 : 0));
    M = max(M, 8); return ceil3(need - f.at(w)); } };
struct Facts { vector<P> in, out; };
template <class Fn> bool every(const Case& c, const Facts& h, Fn fn) {  // fn(form, least k)
  for (int a = -1; a <= 1; a++) for (int b = -1; b <= 1; b++) for (int l = 0; l <= LMAX; l++) {
    Form f{l, a, b}; bool ok; int k = c.start(f, ok); if (!ok) continue;
    for (P p : h.in) k = max(k, -f.at(p));
    if (!fn(f, k)) return false; }
  return true; }
bool inside(const Case& c, const Facts& h, P p) { return every(c, h, [&](Form f, int k) { return k + f.at(p) >= 0; }); }
bool outside(const Case& c, const Facts& h, P p) {  // some excluded point o: every slack negative at o is negative at p
  for (P o : h.out) if (every(c, h, [&](Form f, int k) { return k + f.at(o) >= 0 || f.at(p) <= f.at(o); })) return true;
  return false; }
string line() { string s; if (!getline(cin, s)) fail("end of file"); return s; }
P combo(const Case& c, const vector<int>& n) { P p{0, 0, 0}; for (size_t i = 0; i < n.size(); i++) { if (n[i] < 0) fail("sign"); p = diff(p, times(-n[i], c.z[i])); } return p; }
typedef vector<vector<P>> Alts;
Alts alternatives(const Case& c, const Facts& h, istringstream& s) {
  string r; P U; s >> r; for (int& x : U) s >> x;
  size_t q = c.z.size(); vector<int> n(q); for (int& x : n) s >> x;
  if (!s) fail("syntax");
  if (!inside(c, h, U)) fail("U not known to be in the cone");
  P zn = combo(c, n), D = diff(c.w, times(3, U)); Alts A;
  if (r == "T") {                                 // W=2U+V+sum n_i z_i uses two distinct annihilated bases
    P V = diff(diff(c.w, times(2, U)), zn); if (!inside(c, h, V)) fail("V not known to be in the cone");
    vector<size_t> u; for (size_t i = 0; i < q; i++) if (n[i]) u.push_back(i);
    if (u.size() > 1) fail("nothing to conclude");
    for (size_t i = 0; i < q; i++) for (size_t j = 0; j < q; j++) { if (i == j) continue;
      if (u.size() == 1) { if (i != u[0]) continue; A.push_back({diff(U, c.z[j])}); A.push_back({diff(V, c.z[j])}); }
      else { A.push_back({diff(diff(U, c.z[i]), c.z[j])}); A.push_back({diff(diff(V, c.z[i]), c.z[j])}); A.push_back({diff(U, c.z[i]), diff(V, c.z[j])}); } }
    return A; }
  if (!inside(c, h, diff(U, zn))) fail("U minus bases not known to be in the cone");
  vector<Form> block; bool small = true;          // slacks that can stop three copies of an active column of U
  every(c, h, [&](Form f, int) { if (f.at(D) + 3 * f.at(zn) < 0) block.push_back(f); if (f.at(D) < -2) small = false; return true; });
  if (r == "B") { if (!block.empty()) fail("a blocking slack exists"); return A; }
  if (r != "F") fail("unknown rule");
  if (block.size() != 1 || !small) fail("blocking slack not unique");
  vector<int> n2(q); for (int& x : n2) s >> x; if (!s) fail("syntax");
  P V = diff(diff(c.w, times(2, U)), combo(c, n2)); if (!inside(c, h, V)) fail("V not known to be in the cone");
  for (size_t i = 0; i < q; i++) if (block[0].at(c.z[i]) > 0) { if (n2[i]) fail("nothing to conclude"); A.push_back({diff(V, c.z[i])}); }
  return A; }
long steps = 0;
void prove(const Case& c, Facts h) {
  for (;;) {
    steps++; istringstream s(line()); string t; s >> t;
    if (t == "X") { for (P o : h.out) if (inside(c, h, o)) return; fail("no contradiction"); }
    if (t == "S") { P p; for (int& x : p) s >> x; if (!s) fail("syntax");
      Facts a = h, b = h; a.out.push_back(p); b.in.push_back(p); prove(c, a); prove(c, b); return; }
    if (t != "0" && t != "1") fail("syntax");
    Alts A = alternatives(c, h, s); set<set<P>> left;
    for (auto& alt : A) { bool dead = false; set<P> need; for (P p : alt) { if (outside(c, h, p)) dead = true; else if (!inside(c, h, p)) need.insert(p); } if (!dead) left.insert(need); }
    if (t == "0") { if (!left.empty()) fail("alternatives remain"); return; }
    if (left.size() != 1) fail("not a single alternative");
    for (P p : *left.begin()) h.in.push_back(p); } }
int main() {
  const P corner[4] = {{1, 0, 0}, {1, 1, 0}, {1, 0, 1}, {1, 1, 1}}; set<string> seen; map<string, int> count; string s;
  while (getline(cin, s)) {
    if (!seen.insert(s).second) fail("repeated case");
    istringstream h(s); string t, face; array<int, 3> r; Case c; h >> t >> face >> r[0] >> r[1] >> r[2] >> c.T[0] >> c.T[1] >> c.T[2];
    if (!h || t != "C") fail("header");
    if (face != "03" && face != "01" && face != "012" && face != "0123") fail("face");
    for (char x : face) c.z.push_back(corner[x - '0']);
    for (int i = 0; i < 3; i++) if (r[i] < 0 || r[i] > 2 || c.T[i] < 0 || c.T[i] >= (int)face.size() || (i && c.T[i] < c.T[i - 1])) fail("header");
    c.w = {0, 0, 0}; for (int i = 0; i < 3; i++) c.w = diff(c.w, times(-r[i], corner[i]));
    prove(c, Facts()); count[face]++; }
  // 27 residues times the multisets of three available bases
  if (count["03"] != 27 * 4 || count["01"] != 27 * 4 || count["012"] != 27 * 10 || count["0123"] != 27 * 20) fail("cases missing");
  if (3 * (2 * M + 2) + 3 > LMAX) fail("range too small");
  printf("opposite pair %d, adjacent pair %d, three bases %d, four bases %d: all cases proved, %ld steps, offsets at most %d\n", count["03"], count["01"], count["012"], count["0123"], steps, M); }
