// MIT, Eliot Cassidy. Filter connected perfect graph6 input (order <= 10).
// In a minimal obstruction a bad face has full support, and its tight
// maximal cliques cover V. Enumerate intersections of transversal families
// on maximal stable sets. See REPLICATION.md for the completeness argument.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <string>
#include <unordered_set>
#include <vector>
using namespace std;
using Bits = uint64_t;
using Int = int64_t;
int n, all, adj[10];
vector<int> cliques, stable;
Bits hits[64], at[10];
unordered_set<Bits> seen;

void maximal(int chosen, int candidates, int excluded, bool complement, vector<int>& out) {
    if (!candidates && !excluded) out.push_back(chosen);
    while (candidates) {
        int v = __builtin_ctz(candidates);
        candidates ^= 1<<v;
        int neighbours = complement ? (all ^ adj[v] ^ (1<<v)) : adj[v];
        maximal(chosen | (1<<v), candidates & neighbours, excluded & neighbours,
                complement, out);
        excluded |= 1<<v;
    }
}

// Build an integer row basis by primitive elimination. Each reduction
// combines two primitive rows and divides out their gcd.
struct Basis {
    Int rows[10][10]{};
    int rank=0;
    void insert(int mask) {
        Int w[10]{};
        for (int i=0;i<n;++i) w[i]=(mask>>i)&1;
        for (int i=0;i<n;++i) if(w[i]) {
            auto &u=rows[i];
            if(!u[i]) {
                copy(w,w+n,u); ++rank; return;
            }
            Int a=u[i], b=w[i], g=0;
            for(int j=i;j<n;++j) {
                w[j]=a*w[j]-b*u[j];
                g=gcd(g,w[j]);
            }
            if(!g) return;
            for(int j=i+1;j<n;++j) w[j]/=g;
        }
    }

    // Expand on each possible column choice, merging identical minors
    // by the exterior-product recurrence. The row changes multiply all
    // maximal minors by the same nonzero factor.
    bool bad() const {
        if(rank<3 || rank>n-3) return false;
        Int coeff[1024]{1};
        int r=0;
        for(int i=0;i<n;++i) if(rows[i][i]) {
            ++r;
            for(int s=1;s<=all;++s) if(__builtin_popcount(s)==r) {
                int sign=1;
                for(int t=s;t;t&=t-1) {
                    int j=__builtin_ctz(t);
                    coeff[s]+=sign*rows[i][j]*coeff[s^(1<<j)];
                    sign=-sign;
                }
            }
        }
        Int value=0;
        for(int s=1;s<=all;++s) if(__builtin_popcount(s)==rank && coeff[s]) {
            if(value && value!=abs(coeff[s])) return true;
            value=abs(coeff[s]);
        }
        assert(value);
        return false;
    }
};

bool search(Bits transversals) {
    if(__builtin_popcountll(transversals)<4) return false;
    for(int v=0;v<n;++v) if(!(transversals & at[v])) return false;
    if(!seen.insert(transversals).second) return false;
    int covered=0;
    Bits tight=0;
    for(size_t i=0;i<cliques.size();++i) if(!(transversals & ~hits[i])) {
        tight |= Bits(1)<<i;
        covered |= cliques[i];
    }
    if(covered==all) {
        Basis basis;
        for(Bits t=tight;t;t&=t-1) basis.insert(cliques[__builtin_ctzll(t)]);
        if(basis.bad()) return true;
        if(basis.rank>=n-3) return false;
    }
    // A final cover must tighten some row containing the first missing
    // vertex. Once covered, continue to every strictly smaller family.
    int need=(all^covered)&-(all^covered);
    for(size_t i=0;i<cliques.size();++i)
        if((!need || (cliques[i]&need)) && (transversals & ~hits[i]))
            if(search(transversals & hits[i])) return true;
    return false;
}

int main() {
    string s;
    while(cin>>s) {
        n=s[0]-63;
        assert(1<=n && n<=10 && s.size()==size_t(1+(n*(n-1)/2+5)/6));
        all=(1<<n)-1;
        fill(adj,adj+n,0);
        int k=0;
        for(int j=1;j<n;++j) for(int i=0;i<j;++i,++k)
            if(((s[1+k/6]-63)>>(5-k%6))&1) {
                adj[i]|=1<<j; adj[j]|=1<<i;
            }
        stable.clear(); cliques.clear(); seen.clear();
        maximal(0,all,0,false,cliques);
        maximal(0,all,0,true,stable);
        assert(stable.size()<64 && cliques.size()<64);
        fill(at,at+n,0);
        fill(hits,hits+cliques.size(),0);
        for(size_t j=0;j<stable.size();++j) {
            for(int v=0;v<n;++v) if(stable[j]&(1<<v)) at[v]|=Bits(1)<<j;
            for(size_t i=0;i<cliques.size();++i)
                if(stable[j]&cliques[i]) hits[i]|=Bits(1)<<j;
        }
        if(search((Bits(1)<<stable.size())-1)) cout<<s<<'\n';
    }
}
