// transversal matroid bases. stdin: U m s_1..s_m (bitmasks). stdout: rank count bases...
#include <cstdio>
#include <vector>
#include <cstdint>
using namespace std;
int U, m; vector<uint32_t> S; int matchSet[32]; // matchSet[set] = element or -1
static bool aug(int e, uint32_t& seenSets, vector<int>& mate) { // try to match element e
  for (int i = 0; i < m; i++) if ((S[i] >> e & 1) && !(seenSets >> i & 1)) { seenSets |= 1u << i;
      if (mate[i] < 0 || aug(mate[i], seenSets, mate)) { mate[i] = e; return true; } }
  return false; }
bool indep(uint32_t X) { vector<int> mate(m, -1); for (int e = 0; e < U; e++) if (X >> e & 1) { uint32_t seen = 0; if (!aug(e, seen, mate)) return false; } return true; }
int main() { scanf("%d %d", &U, &m); S.resize(m); for (auto& s : S) scanf("%u", &s);
  // rank: greedy
  uint32_t G = 0; for (int e = 0; e < U; e++) if (indep(G | (1u << e))) G |= 1u << e; int r = __builtin_popcount(G);
  vector<uint32_t> out; if (r == 0) { printf("0 1 0\n"); return 0; }
  uint32_t x = (1u << r) - 1; while (x < (1u << U)) { if (indep(x)) out.push_back(x); uint32_t c = x & -x, rr = x + c; x = (((rr ^ x) >> 2) / c) | rr; }
  printf("%d %zu", r, out.size()); for (auto b : out) printf(" %u", b); printf("\n"); }
