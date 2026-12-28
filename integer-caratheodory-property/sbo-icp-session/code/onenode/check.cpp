// check N R FILE < proofs : checks the proof trees of search. No code is shared with it.
// The model is rebuilt from its definition in the report. Facets are found by affine rank, not by connectivity.
// Integers only, with overflow checks. FILE lists the matroids; each proof names its line.
#include <array>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <set>
#include <sstream>
#include <string>
#include <unordered_map>
#include <vector>
#define REQUIRE(c) do { if (!(c)) { std::cout << "FAIL line " << __LINE__ << " type " << current << std::endl; std::exit(1); } } while (0)
long current = -1;
using Mask = unsigned;
using Big = __int128;
int N, R;
constexpr int MAXW = 14;
using Form = std::array<short, MAXW>;                 // coefficients of y_0..y_{N-1}, then g, then the constant
struct Hash { size_t operator()(const Form& f) const { uint64_t h = 1469598103934665603ull; for (short c : f) h = (h ^ (uint16_t)c) * 1099511628211ull; return h; } };
int bits(Mask m) { int k = 0; for (; m; m &= m - 1) k++; return k; }

struct Matroid {
    std::vector<Mask> bases; std::vector<char> is; std::vector<Mask> facets; std::vector<int> bound;
    static int rankOf(std::vector<std::vector<long long>> a) {          // fraction-free elimination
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
    int dimension(const std::vector<Mask>& f) const { std::vector<std::vector<long long>> a; for (Mask b : f) { a.emplace_back(N); for (int e = 0; e < N; e++) a.back()[e] = b >> e & 1; } return rankOf(a); }
    explicit Matroid(const std::string& s) : is(1u << N, 0) {
        size_t j = 0;
        for (Mask m = 0; m < 1u << N; m++) if (bits(m) == R) { REQUIRE(j < s.size()); if (s[j++] == '1') bases.push_back(m), is[m] = 1; }
        REQUIRE(j == s.size());
        for (Mask a : bases) for (Mask b : bases) for (int e = 0; e < N; e++) if ((a & ~b) >> e & 1) {      // basis exchange
            bool ok = false; for (int f = 0; f < N; f++) if ((b & ~a) >> f & 1) ok |= is[(a ^ 1u << e) | 1u << f];
            REQUIRE(ok); }
        REQUIRE(dimension(bases) == N);                                     // connected
        for (Mask m = 1; m + 1 < 1u << N; m++) if (bits(m) > 1 && bits(m) < N - 1) {
            int top = 0; for (Mask b : bases) top = std::max(top, bits(b & m));
            std::vector<Mask> tight; for (Mask b : bases) if (bits(b & m) == top) tight.push_back(b);
            if ((int)tight.size() >= N - 1 && dimension(tight) == N - 1) facets.push_back(m), bound.push_back(top);
        }
    }
    bool sbo() const {
        for (Mask a : bases) for (Mask b : bases) if (a < b) {
            std::vector<int> p, q; for (int e = 0; e < N; e++) { if ((a & ~b) >> e & 1) p.push_back(e); if ((b & ~a) >> e & 1) q.push_back(e); }
            auto extend = [&](auto&& self, size_t i, Mask used, std::vector<Mask> mix) -> bool {
                if (i == p.size()) return true;
                for (size_t k = 0; k < q.size(); k++) if (!(used >> k & 1)) {
                    std::vector<Mask> more = mix; bool ok = true;
                    for (Mask m : mix) { Mask x = m ^ (1u << p[i]) ^ (1u << q[k]); if (!is[x]) { ok = false; break; } more.push_back(x); }
                    if (ok && self(self, i + 1, used | 1u << k, more)) return true; }
                return false; };
            if (!extend(extend, 0, 0, {a})) return false; }
        return true;
    }
};

struct Row { Form f; bool strict; };
struct Checker {
    const Matroid& M; std::vector<Mask> trace; std::vector<int> g; std::vector<int> at[2];
    struct Reason { int column; int broken; }; std::vector<Reason> reasons; std::vector<int> open, closed;
    std::unordered_map<Form, std::vector<int>, Hash> uses; std::vector<char> on; std::vector<int> trail; // trail: columns switched off
    std::vector<int> occurring; std::vector<Row> rows; long nodes = 0;
    Form zero() const { Form f; f.fill(0); return f; }
    explicit Checker(const Matroid& m) : M(m) {
        at[0].assign(1u << N, -1); at[1] = at[0];
        for (Mask v : M.bases) for (int h = 0; h < 2; h++) { at[h][v] = trace.size(); trace.push_back(v); g.push_back(h); }
        open.assign(trace.size(), 0); on.assign(trace.size(), 1);
        for (size_t c = 0; c < trace.size(); c++) {
            std::vector<Form> one;                                       // everything of height one at this base
            for (int e = 0; e < N; e++) { Form f = zero(); if (trace[c] >> e & 1) f[e] = 1; else f[e] = -1, f[N + 1] = 1; one.push_back(f); }
            if (g[c]) { Form f = zero(); f[N] = 1; one.push_back(f); }
            for (size_t k = 0; k < M.facets.size(); k++) if (height(k, trace[c]) == 1) one.push_back(slack(k));
            for (size_t k = 0; k < M.facets.size(); k++) { int h = height(k, trace[c]); if (h < 2) continue;
                open[c]++; std::set<Form> forms; Form s = slack(k);
                for (Form f : one) { for (int i = 0; i < N + 2; i++) f[i] = h * f[i] - s[i]; forms.insert(f); }
                for (const Form& f : forms) uses[f].push_back(reasons.size());
                reasons.push_back({(int)c, 0}); }
            if (!open[c]) on[c] = 0;
        }
        auto add = [&](std::initializer_list<std::pair<int, int>> t, bool strict) { Form f = zero(); for (auto& p : t) f[p.first] = p.second; rows.push_back({f, strict}); };
        add({{N, 1}}, true);
        for (int e = 0; e < N; e++) { add({{e, 1}, {N, -1}}, false); add({{e, -1}, {N, -1}, {N + 1, 1}}, false); }
        add({{N, -2}, {N + 1, 1}}, false);
        for (size_t k = 0; k < M.facets.size(); k++) rows.push_back({slack(k), true});
    }
    int height(size_t k, Mask v) const { return M.bound[k] - bits(M.facets[k] & v); }
    Form slack(size_t k) const { Form f = zero(); for (int e = 0; e < N; e++) f[e] = -(int)(M.facets[k] >> e & 1); f[N + 1] = M.bound[k]; return f; }
    void off(int c) { if (on[c]) on[c] = 0, trail.push_back(c); }
    bool possible(int h, Mask v) const { int c = at[h][v]; return c < 0 || on[c]; }                 // not a base of the node, or still possible
    bool compatible(int a, int b) const {
        if (trace[a] == trace[b]) return true;
        std::vector<Mask> out, in; for (int e = 0; e < N; e++) { if ((trace[a] & ~trace[b]) >> e & 1) out.push_back(1u << e); if ((trace[b] & ~trace[a]) >> e & 1) in.push_back(1u << e); }
        int excepted = g[a] == g[b] ? 0 : 1;                                // at most one pair may lie on the path that changes g
        // choose partners one after the other; mixes[] are the exchanges along the ordinary pairs so far
        auto place = [&](auto&& self, size_t i, Mask used, int left, const std::vector<Mask>& mixes) -> bool {
            if (i == out.size()) return true;
            for (size_t k = 0; k < in.size(); k++) if (!(used >> k & 1)) {
                if (left && self(self, i + 1, used | 1u << k, left - 1, mixes)) return true;
                std::vector<Mask> more = mixes; bool ok = true;
                for (Mask d : mixes) { Mask x = d ^ out[i] ^ in[k]; if (!possible(g[a], trace[a] ^ x) || !possible(g[b], trace[b] ^ x)) { ok = false; break; } more.push_back(x); }
                if (ok && self(self, i + 1, used | 1u << k, left, more)) return true; }
            return false; };
        return place(place, 0, 0, excepted, {0});
    }
    bool close() {                                                          // false: contradiction
        for (bool again = true; again;) { again = false;
            for (int a : occurring) { for (size_t b = 0; b < trace.size(); b++) if (on[b] && !compatible(a, b)) off(b), again = true; if (!on[a]) return false; } }
        return true;
    }
    void leaf(std::istringstream& in) {
        long long total[MAXW] = {}; long row, y; bool strict = false; int count = 0;
        while (in >> row >> y) { REQUIRE(row >= 0 && row < (long)rows.size() && y > 0); count++; strict |= rows[row].strict;
            for (int i = 0; i < N + 2; i++) { long long t; REQUIRE(!__builtin_mul_overflow(y, (long long)rows[row].f[i], &t) && !__builtin_add_overflow(total[i], t, &total[i])); } }
        REQUIRE(in.eof() && count && strict);
        for (size_t c = 0; c < trace.size(); c++) if (on[c]) { Big s = total[N + 1]; if (g[c]) s += total[N]; for (int e = 0; e < N; e++) if (trace[c] >> e & 1) s += total[e]; REQUIRE(s <= 0); }
    }
    void restore(size_t mark) { while (trail.size() > mark) on[trail.back()] = 1, trail.pop_back(); }
    void node() {
        nodes++; std::string line, op; REQUIRE(std::getline(std::cin, line)); std::istringstream in(line); in >> op;
        size_t mark = trail.size(); bool fine = close();
        if (op == "X") REQUIRE(!fine);
        else if (op == "L") leaf(in);
        else if (op == "N") {                                               // first f <= 0, then f > 0
            Form f = zero(); for (int i = 0; i < N + 2; i++) { int t; REQUIRE((bool)(in >> t) && std::abs(t) < 1000); f[i] = t; }
            auto it = uses.find(f); REQUIRE(it != uses.end()); size_t inner = trail.size();
            for (int k : it->second) if (!reasons[k].broken++) if (!--open[reasons[k].column]) off(reasons[k].column);
            Form minus = f; for (short& c : minus) c = -c;
            rows.push_back({minus, false}); node(); rows.pop_back(); restore(inner);
            for (int k : it->second) if (!--reasons[k].broken) ++open[reasons[k].column];
            rows.push_back({f, true}); node(); rows.pop_back();
        } else if (op == "P") {                                             // first the base occurs, then it does not
            Mask v; int h; REQUIRE((bool)(in >> v >> h) && v < 1u << N && (h == 0 || h == 1)); int c = at[h][v]; REQUIRE(c >= 0 && on[c]); size_t inner = trail.size();
            occurring.push_back(c); node(); occurring.pop_back(); restore(inner); off(c); node();
        } else REQUIRE(false);
        restore(mark);
    }
};

int main(int argc, char** argv) {
    REQUIRE(argc == 4); N = std::atoi(argv[1]); R = std::atoi(argv[2]); REQUIRE(N + 2 <= MAXW);
    std::vector<std::string> list; { std::ifstream f(argv[3]); std::string s; while (f >> s) list.push_back(s); }
    std::string line; long proved = 0, nodes = 0, largest = 0; std::set<long> seen;
    while (std::getline(std::cin, line)) {
        std::istringstream in(line); std::string word; in >> word >> current; REQUIRE(word == "TYPE" && current >= 0 && current < (long)list.size() && seen.insert(current).second);
        Matroid M(list[current]); REQUIRE(M.sbo()); Checker C(M); C.node(); REQUIRE(C.trail.empty() && C.rows.size() == 2u * N + 2 + M.facets.size());
        REQUIRE((bool)std::getline(std::cin, line)); std::istringstream end(line); long k; end >> word >> k; REQUIRE(word == "DONE" && k == current);
        proved++; nodes += C.nodes; largest = std::max(largest, C.nodes);
    }
    std::cout << "CHECKED types " << proved << " nodes " << nodes << " largest " << largest << std::endl;
}
