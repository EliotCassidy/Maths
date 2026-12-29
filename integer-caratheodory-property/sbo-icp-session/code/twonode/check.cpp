// check NAME N R FILE < proofs : checks proof trees for two copies of one matroid. No code is shared with the search.
// The model is rebuilt from its definition in the report. Facets are found by affine rank, not by connectivity.
// Integers only, with overflow checks.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <map>
#include <set>
#include <sstream>
#include <string>
#include <tuple>
#include <vector>
std::string current = "start";
#define REQUIRE(c) do { if (!(c)) { std::cout << "FAIL source line " << __LINE__ << " case " << current << std::endl; std::exit(1); } } while (0)
using Mask = unsigned;
using Big = __int128;
int bits(Mask m) { int k = 0; for (; m; m &= m - 1) k++; return k; }

struct Matroid {
    int n, r; std::vector<Mask> bases; std::vector<int> number; std::vector<Mask> facet; std::vector<int> bound;
    static int rankOf(std::vector<std::vector<long long>> a) {                 // fraction-free elimination
        int rk = 0, cols = a.empty() ? 0 : a[0].size(); long long prev = 1;
        for (int c = 0; c < cols && rk < (int)a.size(); c++) {
            size_t p = rk; while (p < a.size() && !a[p][c]) p++;
            if (p == a.size()) continue;
            std::swap(a[p], a[rk]);
            for (size_t i = rk + 1; i < a.size(); i++) { for (int d = c + 1; d < cols; d++) a[i][d] = (a[i][d] * a[rk][c] - a[i][c] * a[rk][d]) / prev; a[i][c] = 0; }
            prev = a[rk][c]; rk++;
        }
        return rk;
    }
    int dimension(const std::vector<Mask>& f) const { std::vector<std::vector<long long>> a; for (Mask b : f) { a.emplace_back(n); for (int e = 0; e < n; e++) a.back()[e] = b >> e & 1; } return rankOf(a); }
    bool base(Mask m) const { return number[m] >= 0; }
    Matroid(int n_, int r_, const std::string& s) : n(n_), r(r_), number(1u << n_, -1) {
        size_t j = 0;
        for (Mask m = 0; m < 1u << n; m++) if (bits(m) == r) { REQUIRE(j < s.size()); if (s[j++] == '1') number[m] = bases.size(), bases.push_back(m); }
        REQUIRE(j == s.size());
        for (Mask a : bases) for (Mask b : bases) for (int e = 0; e < n; e++) if ((a & ~b) >> e & 1) {     // basis exchange
            bool ok = false; for (int f = 0; f < n; f++) if ((b & ~a) >> f & 1) ok |= base((a ^ 1u << e) | 1u << f);
            REQUIRE(ok); }
        REQUIRE(dimension(bases) == n);                                        // connected
        for (Mask a : bases) for (Mask b : bases) if (a < b) REQUIRE(ordered(a, b));  // SBO
        for (Mask m = 1; m + 1 < 1u << n; m++) if (bits(m) > 1 && bits(m) < n - 1) {
            int top = 0; for (Mask b : bases) top = std::max(top, bits(b & m));
            std::vector<Mask> tight; for (Mask b : bases) if (bits(b & m) == top) tight.push_back(b);
            if ((int)tight.size() >= n - 1 && dimension(tight) == n - 1) facet.push_back(m), bound.push_back(top);
        }
    }
    bool ordered(Mask a, Mask b) const {
        std::vector<Mask> p, q; for (int e = 0; e < n; e++) { if ((a & ~b) >> e & 1) p.push_back(1u << e); if ((b & ~a) >> e & 1) q.push_back(1u << e); }
        auto extend = [&](auto&& self, size_t i, Mask used, const std::vector<Mask>& mix) -> bool {
            if (i == p.size()) return true;
            for (size_t k = 0; k < q.size(); k++) if (!(used >> k & 1)) {
                std::vector<Mask> more = mix; bool ok = true;
                for (Mask m : mix) { Mask x = m ^ p[i] ^ q[k]; if (!base(x)) { ok = false; break; } more.push_back(x); }
                if (ok && self(self, i + 1, used | 1u << k, more)) return true; }
            return false; };
        return extend(extend, 0, 0, {a});
    }
};

// A linear form in y (both copies), g and the constant 1.
constexpr int MAXW = 20;
using Form = std::array<int, MAXW>;
struct Row { Form f; bool strict; };
struct Few { std::array<Mask, 16> v; size_t k = 0; void push_back(Mask m) { REQUIRE(k < v.size()); v[k++] = m; } };   // sets of exchanged points
struct Type { int trace[2]; int g; };                                           // numbers of the traces on the two copies

struct Checker {
    const Matroid& M; int n, m, copies = 2, F; std::vector<Type> type; std::vector<char> on; std::vector<unsigned> reason; std::vector<Row> rows;
    std::vector<std::vector<int>> occurs; std::vector<int> removed; std::vector<std::pair<int, unsigned>> oldReason;
    std::vector<std::vector<std::vector<std::pair<int, int>>>> split;           // split[a][b]: pairs of bases with the sum a + b
    std::vector<std::vector<int>> witness; long nodes = 0, tests = 0, notes = 0;
    std::vector<unsigned long long> bad; std::vector<size_t> badTrail;          // pairs shown to violate (E) at this node or above
    int id(int g, int a, int b) const { return ((1 - g) * m + a) * m + b; }
    explicit Checker(const Matroid& M_) : M(M_), n(M_.n), m(M_.bases.size()), F(M_.facet.size()) {
        REQUIRE(2 * n + 2 <= MAXW && 2 * F <= 32);
        for (int g = 1; g >= 0; g--) for (int a = 0; a < m; a++) for (int b = 0; b < m; b++) { REQUIRE(id(g, a, b) == (int)type.size()); type.push_back({{a, b}, g}); }
        split.assign(m, std::vector<std::vector<std::pair<int, int>>>(m));
        std::map<std::pair<Mask, Mask>, std::vector<std::pair<int, int>>> sum;
        for (int a = 0; a < m; a++) for (int b = 0; b < m; b++) sum[{M.bases[a] & M.bases[b], M.bases[a] | M.bases[b]}].push_back({a, b});
        for (int a = 0; a < m; a++) for (int b = 0; b < m; b++) split[a][b] = sum[{M.bases[a] & M.bases[b], M.bases[a] | M.bases[b]}];
        bad.assign((type.size() * type.size() + 63) / 64, 0);
    }
    int height(int c, int f) const { return M.bound[f % F] - bits(M.bases[type[c].trace[f / F]] & M.facet[f % F]); }
    // functionals: 0 is g, then y_e, then 1 - y_e, then the slacks of the facets of copy one and copy two
    int functionals() const { return 1 + 4 * n + 2 * F; }
    Form functional(int p) const {
        Form f; f.fill(0);
        if (p == 0) f[2 * n] = 1;
        else if (p <= 2 * n) f[p - 1] = 1;
        else if (p <= 4 * n) f[p - 1 - 2 * n] = -1, f[2 * n + 1] = 1;
        else { int k = p - 1 - 4 * n, c = k / F; k %= F; for (int e = 0; e < n; e++) if (M.facet[k] >> e & 1) f[c * n + e] = -1; f[2 * n + 1] = M.bound[k]; }
        return f; }
    long long value(const Form& f, int c) const { long long v = f[2 * n + 1]; if (type[c].g) v += f[2 * n]; for (int t = 0; t < 2; t++) for (int e = 0; e < n; e++) if (M.bases[type[c].trace[t]] >> e & 1) v += f[t * n + e]; return v; }
    static Form combine(int a, const Form& x, int b, const Form& y) { Form z; for (int i = 0; i < MAXW; i++) z[i] = a * x[i] + b * y[i]; return z; }
    void remove(int c) { if (on[c]) on[c] = 0, removed.push_back(c); }
    void weaken(int f, int h, int p) {                                         // h * p(x) <= slack f: f is no reason for bases of height h where p has height one
        Form q = functional(p);
        for (int c = 0; c < (int)type.size(); c++) if (on[c] && (reason[c] >> f & 1) && height(c, f) == h && value(q, c) == 1) { oldReason.push_back({c, reason[c]}); reason[c] &= ~(1u << f); if (!reason[c]) remove(c); } }

    // (E) at copy t for bases w and u with g(w) >= g(u)
    bool exchange(int t, const Type& w, const Type& u) {
        int a = w.trace[t], b = u.trace[t]; if (a == b) return true;
        Mask A = M.bases[a], B = M.bases[b]; Mask p[16], q[16]; int k = 0, l = 0;
        for (int e = 0; e < n; e++) { Mask z = 1u << e; if (A & ~B & z) p[k++] = z; if (B & ~A & z) q[l++] = z; }
        const auto& others = split[w.trace[1 - t]][u.trace[1 - t]];
        auto possible = [&](Mask d) {                                          // both bases after exchanging the points in d
            int x = M.number[A ^ d], y = M.number[B ^ d]; if (x < 0 && y < 0) return true;
            for (auto& z : others) {
                bool ok = true;
                if (x >= 0) ok = on[t ? id(w.g, z.first, x) : id(w.g, x, z.first)];
                if (ok && y >= 0) ok = on[t ? id(u.g, z.second, y) : id(u.g, y, z.second)];
                if (ok) return true; }
            return false; };
        auto extend = [&](auto&& self, int i, Mask used, bool leave, Few& mix) -> bool {
            if (i == k) return true;
            size_t old = mix.k;
            for (int j = 0; j < k; j++) if (!(used >> j & 1)) {
                bool ok = true;
                for (size_t h = 0; h < old && ok; h++) { Mask d = mix.v[h] | p[i] | q[j]; ok = possible(d); mix.push_back(d); }
                if (ok && self(self, i + 1, used | 1u << j, leave, mix)) return true;
                mix.k = old;
                if (leave && self(self, i + 1, used | 1u << j, false, mix)) return true; }
            return false; };
        Few mix; mix.push_back(0);
        return extend(extend, 0, 0, w.g != u.g, mix); }
    // Do w and u force a type in K? True if every pairing whose exchanges are all possible has an exchange that always gives a type in K.
    bool forces(int t, const Type& w, const Type& u, const std::vector<char>& K) {
        int a = w.trace[t], b = u.trace[t]; if (a == b) return false;
        Mask A = M.bases[a], B = M.bases[b]; std::vector<Mask> p, q;
        for (int e = 0; e < n; e++) { Mask z = 1u << e; if (A & ~B & z) p.push_back(z); if (B & ~A & z) q.push_back(z); }
        const auto& others = split[w.trace[1 - t]][u.trace[1 - t]]; int k = p.size();
        auto look = [&](Mask d) {                                              // 0 impossible, 1 possible, 2 possible and always in K
            int x = M.number[A ^ d], y = M.number[B ^ d]; if (x < 0 && y < 0) return 1;
            bool any = false, all = true;
            for (auto& z : others) {
                int f = x < 0 ? -1 : t ? id(w.g, z.first, x) : id(w.g, x, z.first), h = y < 0 ? -1 : t ? id(u.g, z.second, y) : id(u.g, y, z.second);
                if ((f >= 0 && !on[f]) || (h >= 0 && !on[h])) continue;
                any = true; all = all && ((f >= 0 && K[f]) || (h >= 0 && K[h])); }
            return !any ? 0 : all ? 2 : 1; };
        auto escape = [&](auto&& self, int i, Mask used, bool leave, const std::vector<Mask>& mix) -> bool {
            if (i == k) return true;
            for (int j = 0; j < k; j++) if (!(used >> j & 1)) {
                std::vector<Mask> more = mix; bool go = true;
                for (Mask m : mix) { Mask d = m | p[i] | q[j]; if (look(d) != 1) { go = false; break; } more.push_back(d); }
                if (go && self(self, i + 1, used | 1u << j, leave, more)) return true;
                if (leave && self(self, i + 1, used | 1u << j, false, mix)) return true; }
            return false; };
        return !escape(escape, 0, 0, w.g != u.g, {0}); }
    bool together(int c, int d) {
        if (c == d) return true;
        if (c > d) std::swap(c, d);
        size_t key = (size_t)c * type.size() + d;
        if (bad[key >> 6] >> (key & 63) & 1) return false;
        tests++;
        if (exchange(0, type[c], type[d]) && exchange(1, type[c], type[d])) return true;
        bad[key >> 6] |= 1ull << (key & 63); badTrail.push_back(key); return false; }
    // remove all types that violate (E) with every possible member of an occurring class; false if a class is empty
    bool close() {
        while (witness.size() < occurs.size()) witness.emplace_back(type.size(), -1);
        for (bool again = true; again;) { again = false;
            for (size_t k = 0; k < occurs.size(); k++) {
                std::vector<int> member; std::vector<char> in(type.size(), 0); for (int c : occurs[k]) if (on[c]) member.push_back(c), in[c] = 1;
                if (member.empty()) return false;
                bool implied = false;                                          // a class that contains another occurring type excludes nothing more
                for (size_t h = 0; h < occurs.size() && !implied; h++) implied = h != k && occurs[h].size() == 1 && (occurs[k].size() > 1) && in[occurs[h][0]];
                if (implied) continue;
                for (int c = 0; c < (int)type.size(); c++) if (on[c] && !in[c]) {
                    int h = witness[k][c]; if (h >= 0 && in[h] && on[h] && together(h, c)) continue;
                    bool ok = false; for (int d : member) if (on[d] && together(d, c)) { witness[k][c] = d; ok = true; break; }
                    if (!ok) remove(c), again = true; } } }
        for (auto& k : occurs) { bool any = false; for (int c : k) any |= on[c]; if (!any) return false; }
        return true; }

    struct Mark { size_t rows, occurs, removed, reasons, bad; };
    Mark mark() const { return {rows.size(), occurs.size(), removed.size(), oldReason.size(), badTrail.size()}; }
    void back(const Mark& k) {
        rows.resize(k.rows); occurs.resize(k.occurs);
        while (removed.size() > k.removed) on[removed.back()] = 1, removed.pop_back();
        while (oldReason.size() > k.reasons) reason[oldReason.back().first] = oldReason.back().second, oldReason.pop_back();
        while (badTrail.size() > k.bad) bad[badTrail.back() >> 6] &= ~(1ull << (badTrail.back() & 63)), badTrail.pop_back(); }
    // The text of one tree. The systems are numbered in the order of the text; size[i] is the number of systems in the subtree at i.
    // Only systems with a number in [low, high) need a verdict: a subtree without such a system is skipped, all others are checked in full.
    std::vector<std::string> text; size_t next = 0; std::vector<long> size; long low = 0, high = 0, checked = 0;
    const std::string& line() { REQUIRE(next < text.size()); return text[next++]; }
    void load() {
        text.clear(); size.clear(); next = 0; std::vector<std::pair<long, int>> open; std::string s; bool complete = false;
        while (!complete) {
            REQUIRE(std::getline(std::cin, s)); text.push_back(s); std::istringstream in(s); char kind; REQUIRE(bool(in >> kind));
            if (kind == 'C' || kind == 'D') continue;
            REQUIRE(kind == 'N' || kind == 'P' || kind == 'L' || kind == 'X'); long me = size.size(); size.push_back(1);
            if (kind == 'N' || kind == 'P') { open.push_back({me, 0}); continue; }
            while (!open.empty() && open.back().second == 1) { size[open.back().first] = size.size() - open.back().first; open.pop_back(); }
            if (open.empty()) complete = true; else open.back().second = 1; } }
    // a nonnegative combination of the rows with a positive weight on a strict one: the possible types with a positive value. One of them occurs.
    std::vector<char> positive(std::istringstream& in) {
        std::vector<std::pair<int, long long>> y; int i; long long v; while (in >> i >> v) { REQUIRE(0 <= i && i < (int)rows.size() && v >= 0); y.push_back({i, v}); }
        REQUIRE(in.eof()); bool strict = false; std::array<Big, MAXW> total; total.fill(0);
        for (auto& z : y) { strict |= z.second > 0 && rows[z.first].strict; for (int e = 0; e < MAXW; e++) { Big part; REQUIRE(!__builtin_mul_overflow((Big)z.second, (Big)rows[z.first].f[e], &part)); REQUIRE(!__builtin_add_overflow(total[e], part, &total[e])); } }
        REQUIRE(strict);
        for (Big b : total) REQUIRE(b < ((Big)1 << 120) && b > -((Big)1 << 120));
        std::vector<char> out(type.size(), 0);
        for (int c = 0; c < (int)type.size(); c++) if (on[c]) { Big u = total[2 * n + 1]; if (type[c].g) u += total[2 * n]; for (int t = 0; t < 2; t++) for (int e = 0; e < n; e++) if (M.bases[type[c].trace[t]] >> e & 1) u += total[t * n + e]; out[c] = u > 0; }
        return out; }
    bool add(const std::vector<int>& k) { occurs.push_back(k); witness.resize(std::min(witness.size(), occurs.size() - 1)); return close(); }
    // reads one subtree. done: the node is already closed, and the subtree is only skipped
    void tree(bool done) {
        REQUIRE(nodes < (long)size.size()); long me = nodes++; Mark here = mark();
        if (me + size[me] <= low || me >= high) done = true; else if (!done) checked++;
        if (!done) done = !close();
        std::istringstream in(line()); char kind; REQUIRE(bool(in >> kind));
        while (kind == 'C' || kind == 'D') {
            if (done) { in = std::istringstream(line()); REQUIRE(bool(in >> kind)); continue; }
            std::vector<int> k; notes++;
            if (kind == 'C') { auto K = positive(in); for (int c = 0; c < (int)type.size(); c++) if (K[c]) k.push_back(c); }
            else {
                int a, b, t, c; REQUIRE(bool(in >> a >> b >> t) && 0 <= a && a < (int)occurs.size() && 0 <= b && b < (int)occurs.size() && a != b && (t == 0 || t == 1)); std::vector<char> K(type.size(), 0);
                while (in >> c) { REQUIRE(0 <= c && c < (int)type.size()); K[c] = 1; k.push_back(c); } REQUIRE(in.eof());
                for (int x : occurs[a]) if (on[x]) for (int y : occurs[b]) if (on[y]) REQUIRE(forces(t, type[x], type[y], K)); }
            done = !add(k); in = std::istringstream(line()); REQUIRE(bool(in >> kind)); }
        if (kind == 'X') REQUIRE(done);
        else if (kind == 'L') { if (!done) {
            for (char z : positive(in)) REQUIRE(!z); } }
        else if (kind == 'N') {
            int f, h, p; REQUIRE(bool(in >> f >> h >> p) && 0 <= f && f < 2 * F && h >= 1 && h <= n && 0 <= p && p < functionals());
            Form q = combine(h, functional(p), -1, functional(1 + 4 * n + f)); Mark k = mark();
            if (!done) { weaken(f, h, p); rows.push_back({combine(-1, q, 0, q), false}); }
            tree(done); back(k);
            if (!done) rows.push_back({q, true});
            tree(done); }
        else if (kind == 'P') {
            std::vector<int> k; int c; while (in >> c) { REQUIRE(0 <= c && c < (int)type.size()); k.push_back(c); } REQUIRE(in.eof() && !k.empty()); Mark o = mark();
            if (!done) occurs.push_back(k), witness.resize(std::min(witness.size(), occurs.size() - 1));
            tree(done); back(o); witness.resize(std::min(witness.size(), occurs.size()));
            if (!done) for (int d : k) remove(d);
            tree(done); }
        else REQUIRE(false);
        back(here); }

    // the events of a case: facets whose slack may lie between 2s and 3s, and the bases of height three there that are not bad at the critical facets
    std::vector<int> eventFacet; std::vector<std::vector<int>> eventType;
    void start(int h0, int h1) {                                              // critical facets, -1 for none
        int H[2] = {h0, h1 < 0 ? -1 : F + h1}; REQUIRE(h0 >= -1 && h0 < F && h1 >= -1 && h1 < F);
        on.assign(type.size(), 1); reason.assign(type.size(), 0); rows.clear(); occurs.clear(); removed.clear(); oldReason.clear(); witness.clear(); for (size_t k : badTrail) bad[k >> 6] = 0; badTrail.clear();
        for (int c = 0; c < (int)type.size(); c++) { for (int f = 0; f < 2 * F; f++) if (height(c, f) >= 2) reason[c] |= 1u << f; if (!reason[c]) on[c] = 0; }
        Form g = functional(0), one; one.fill(0); one[2 * n + 1] = 1;
        rows.push_back({g, true}); for (int p = 1; p <= 4 * n; p++) rows.push_back({combine(1, functional(p), -1, g), false});
        rows.push_back({combine(1, one, -2, g), false}); for (int f = 0; f < 2 * F; f++) rows.push_back({functional(1 + 4 * n + f), true});
        for (int f = 0; f < 2 * F; f++) { Form d = functional(1 + 4 * n + f); if (f == H[0] || f == H[1]) rows.push_back({combine(2, g, -1, d), true}); else rows.push_back({combine(1, d, -2, g), false}), weaken(f, 2, 0); }
        eventFacet.clear(); eventType.clear();
        for (int i = 0; i < F; i++) for (int t = 0; t < 2; t++) { int f = t * F + i; if (f == H[t]) continue; std::vector<int> k;
            for (int c = 0; c < (int)type.size(); c++) if (on[c] && type[c].g && height(c, f) == 3) { bool fine = true; for (int h : H) if (h >= 0 && height(c, h) >= 2) fine = false; if (fine) k.push_back(c); }
            if (!k.empty()) eventFacet.push_back(f), eventType.push_back(k); } }
    void pattern(const std::string& s, const int* z) {                        // and the range z0/z1 <= s < z2/z3
        REQUIRE(s.size() == eventFacet.size()); std::vector<int> all(type.size(), 0), no(type.size(), 0);
        for (size_t k = 0; k < s.size(); k++) { REQUIRE(s[k] == '+' || s[k] == '-' || s[k] == '?'); for (int c : eventType[k]) all[c]++, no[c] += s[k] == '-'; }
        for (int c = 0; c < (int)type.size(); c++) if (all[c] && all[c] == no[c]) remove(c);
        for (size_t k = 0; k < s.size(); k++) if (s[k] == '+') { occurs.push_back(eventType[k]); rows.push_back({combine(3, functional(0), -1, functional(1 + 4 * n + eventFacet[k])), true}); }
        REQUIRE(z[0] >= 0 && z[1] > 0 && z[2] > 0 && z[3] > 0); Form g = functional(0), one; one.fill(0); one[2 * n + 1] = 1;
        rows.push_back({combine(z[1], g, -z[0], one), false}); rows.push_back({combine(-z[3], g, z[2], one), true}); }
};

// Do the patterns and their images under the symmetries of the critical pair cover all sign vectors?
bool covers(size_t n, const std::set<std::string>& have, const std::set<std::vector<int>>& group) {
    std::vector<std::pair<Mask, Mask>> cube;                                   // decided places, and their signs
    for (auto& g : group) for (auto& p : have) { REQUIRE(p.size() == n); Mask a = 0, b = 0; for (size_t i = 0; i < n; i++) if (p[i] != '?') { a |= 1u << g[i]; if (p[i] == '+') b |= 1u << g[i]; } cube.push_back({a, b}); }
    for (Mask v = 0; v < 1u << n; v++) { bool in = false; for (auto& q : cube) if ((v & q.first) == q.second) { in = true; break; } if (!in) return false; }
    return true; }

int main(int argc, char** argv) {
    REQUIRE(argc == 4 || argc == 5); int n = std::atoi(argv[1]), r = std::atoi(argv[2]); std::ifstream in(argv[3]); std::string word; REQUIRE(bool(in >> word));
    Matroid M(n, r, word); Checker C(M); std::string s; long cases = 0, nodes = 0, largest = 0;
    if (argc == 5) {                                                           // the input lists checked cases: h0 h1 pattern. Do they suffice?
        std::map<std::pair<int, int>, std::set<std::string>> have; std::map<std::tuple<int, int, std::string>, std::vector<std::array<long, 4>>> ranges; int a, b; std::string p; std::array<long, 4> z;
        while (std::cin >> a >> b >> p >> z[0] >> z[1] >> z[2] >> z[3]) { REQUIRE(z[0] >= 0 && z[1] > 0 && z[2] > 0 && z[3] > 0); ranges[{a, b, p}].push_back(z); cases++; }
        REQUIRE(std::cin.eof());
        for (auto& k : ranges) {                                              // the ranges of s of one pattern must cover [0, 1/2]
            auto v = k.second; std::sort(v.begin(), v.end(), [](auto& x, auto& y) { return x[0] * y[1] < y[0] * x[1]; }); long u = 0, w = 1; bool ok = true;
            for (auto& x : v) { if (x[0] * w > u * x[1]) ok = false; if (x[2] * w > u * x[3]) u = x[2], w = x[3]; }
            if (ok && 2 * u > w) have[{std::get<0>(k.first), std::get<1>(k.first)}].insert(std::get<2>(k.first)); }
        std::vector<std::vector<int>> aut, dual; std::vector<int> pi(n); for (int i = 0; i < n; i++) pi[i] = i;
        do { bool ok = true; std::vector<int> f(C.F, -1); auto image = [&](Mask x) { Mask y = 0; for (int e = 0; e < n; e++) if (x >> e & 1) y |= 1u << pi[e]; return y; };
            Mask all = (1u << n) - 1;
            for (Mask x : M.bases) if (!M.base(image(x))) { ok = false; break; }
            if (ok) { for (int i = 0; i < C.F; i++) { for (int j = 0; j < C.F; j++) if (M.facet[j] == image(M.facet[i])) f[i] = j; REQUIRE(f[i] >= 0); } aut.push_back(f); }
            ok = 2 * r == n; for (Mask x : M.bases) if (!ok || !M.base(all ^ image(x))) { ok = false; break; }
            if (ok) { f.assign(C.F, -1); for (int i = 0; i < C.F; i++) { for (int j = 0; j < C.F; j++) if (M.facet[j] == (all ^ image(M.facet[i]))) f[i] = j; REQUIRE(f[i] >= 0); } dual.push_back(f); } } while (std::next_permutation(pi.begin(), pi.end()));
        std::set<std::pair<int, int>> settled;
        for (auto& k : have) { C.start(k.first.first, k.first.second); current = std::to_string(k.first.first) + " " + std::to_string(k.first.second);
            std::set<std::vector<int>> group; const int H[2] = {k.first.first, k.first.second}; std::map<int, int> place; for (size_t i = 0; i < C.eventFacet.size(); i++) place[C.eventFacet[i]] = i;
            for (auto* maps : {&aut, &dual}) for (auto& x : *maps) for (auto& y : *maps) for (int swap = 0; swap < 2; swap++) {   // facet f of copy t goes to the other copy if swap
                const std::vector<int>* on[2] = {&x, &y}; bool fixes = true; for (int t = 0; t < 2; t++) fixes &= H[t ^ swap] == (H[t] < 0 ? -1 : (*on[t])[H[t]]);
                if (!fixes) continue;
                std::vector<int> g; for (int f : C.eventFacet) { auto it = place.find((f / C.F ^ swap) * C.F + (*on[f / C.F])[f % C.F]); REQUIRE(it != place.end()); g.push_back(it->second); }
                group.insert(g); }
            if (!covers(C.eventFacet.size(), k.second, group)) { std::cout << "INCOMPLETE " << current << std::endl; continue; }
            for (auto* maps : {&aut, &dual}) for (auto& x : *maps) for (auto& y : *maps) { int u = k.first.first < 0 ? -1 : x[k.first.first], v = k.first.second < 0 ? -1 : y[k.first.second]; settled.insert({u, v}); settled.insert({v, u}); } }
        for (int i = 0; i < C.F; i++) for (int j = 0; j < i; j++) REQUIRE(bits(M.facet[i]) == 4 && M.bound[i] == 3 && bits(M.facet[i] & M.facet[j]) <= 2);  // at most one critical facet on a copy
        std::cout << (settled.size() == (size_t)(C.F + 1) * (C.F + 1) ? "COVERED " : "NOT COVERED ") << settled.size() << " of " << (C.F + 1) * (C.F + 1) << " critical pairs, " << cases << " cases, " << aut.size() << " automorphisms, " << dual.size() << " dualities" << std::endl; return 0; }
    while (std::getline(std::cin, s)) {
        std::istringstream l(s); std::string key, p; int a, b, z[4]; REQUIRE(bool(l >> key >> a >> b >> p >> z[0] >> z[1] >> z[2] >> z[3]) && key == "CASE"); current = s;
        C.load(); C.low = 0; C.high = C.size.size(); bool part = false; if (l >> C.low) { REQUIRE(bool(l >> C.high)); part = true; REQUIRE(0 <= C.low && C.low < C.high && C.high <= (long)C.size.size()); }
        C.start(a, b); C.pattern(p, z); C.nodes = C.checked = 0; C.tree(false); std::string e; REQUIRE(std::getline(std::cin, e) && e.substr(0, 4) == "DONE"); REQUIRE(C.next == C.text.size() && C.nodes == (long)C.size.size());
        if (part) { std::cout << "PART " << a << " " << b << " " << p << " " << z[0] << " " << z[1] << " " << z[2] << " " << z[3] << " " << C.low << " " << C.high << " " << C.nodes << std::endl; continue; }   // not a verdict on the case
        std::cout << "OK " << a << " " << b << " " << p << " " << z[0] << " " << z[1] << " " << z[2] << " " << z[3] << " " << C.nodes << std::endl; cases++; nodes += C.nodes; largest = std::max(largest, C.nodes); }
    std::cout << "CHECKED cases " << cases << " nodes " << nodes << " largest " << largest << " derived " << C.notes << std::endl; }
