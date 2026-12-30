// Enumerate lex-positive bases in the degree quotient. The verifier
// recomputes all matrices and tests the exchange closure of this list.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <set>
#include <vector>
#ifdef NDEBUG
#error Enable assertions
#endif
using namespace std;
using Mask = __uint128_t;
using Row = array<int64_t,14>;
Mask bit(int i) { return Mask(1)<<i; }
int low(Mask m) {
    return uint64_t(m) ? __builtin_ctzll(uint64_t(m)) : 64+__builtin_ctzll(uint64_t(m>>64));
}
int p, n, N;
Row column[90];
vector<Mask> families;
Mask extensions(Mask z) {
    static map<Mask,Mask> memo;
    z &= -bit(p);
    if (memo.count(z)) return memo[z];
    Mask a = bit(p)-1;
    for (Mask t:families) if ((z&t)==z) a |= t;
    return memo[z]=a;
}
int64_t dot(const Row &a,const Row &b) {
    int64_t value=0;
    for (int i=0;i<n;++i) value+=a[i]*b[i];
    return value;
}
int sign(const Row &r) {
    for (int j=0;j<p;++j) {
        auto z=dot(r,column[j]);
        if (z) return z>0 ? 1 : -1;
    }
    assert(false);
    return 0;
}
struct Basis {
    Mask mask=0;
    int64_t det=1;
    array<int,14> id{};
    array<Row,14> adj{};
    Row direction(int h) const {
        Row r{};
        for (int i=0;i<n;++i) r[i]=dot(adj[i],column[h]);
        return r;
    }
    int leaving(const Row &v) const {
        int l=-1;
        for (int i=0;i<n;++i) if (v[i]>0) {
            if (l<0) { l=i; continue; }
            Row r{};
            for (int j=0;j<n;++j) r[j]=adj[i][j]*v[l]-adj[l][j]*v[i];
            if (sign(r)<0) l=i;
        }
        return l;
    }
    void pivot(int h,int l,const Row &v) {
        assert(v[l] && !(mask&bit(h)));
        mask ^= bit(h)|bit(id[l]);
        id[l]=h;
        for (int i=0;i<n;++i) if (i!=l)
            for (int j=0;j<n;++j) {
                int64_t a=v[l]*adj[i][j]-v[i]*adj[l][j];
                assert(a%det==0);
                adj[i][j]=a/det;
            }
        det=abs(v[l]);
        if (v[l]<0) for (auto &row:adj) for (auto &x:row) x=-x;
        for (auto &row:adj) for (auto x:row) assert(abs(x)<10000);
    }
};
int main(){
    int a,b;
    cin>>p>>N>>a>>b;
    assert((p==15 || p==20) && N<90);
    n=p-6;
    for(int h=0;h<N;++h) for(int j=0;j<n;++j) {
        cin>>column[h][j];
        assert(abs(column[h][j])<=10);
    }
    vector<Mask> flags;
    for(int i=0;i<a+b;++i) {
        int count; cin>>count;
        Mask z=0;
        while(count--) {int h;cin>>h;assert(p<=h && h<N);z|=bit(h);}
        flags.push_back(z);
    }
    assert(cin);
    for(int i=0;i<a;++i) for(int j=a;j<a+b;++j) families.push_back(flags[i]|flags[j]);
    Basis root;
    for (int j=0;j<n;++j) {
        root.adj[j][j]=1;
        int i=0;
        while(i<p && column[i]!=root.adj[j]) ++i;
        assert(i<p);
        root.id[j]=i;
        root.mask|=bit(i);
    }
    // A coordinate-only starting cone. Success is checked, not assumed.
    for(int steps=0;;++steps) {
        assert(steps<500);
        int l=-1;
        for(int i=0;i<n;++i) if(sign(root.adj[i])<0 && (l<0||root.id[i]<root.id[l])) l=i;
        if(l<0) break;
        int e=0;
        while(e<p && root.direction(e)[l]>=0) ++e;
        assert(e<p);
        root.pivot(e,l,root.direction(e));
    }
    set<Mask> seen{root.mask};
    vector<Basis> pool{root};
    while(!pool.empty()) {
        Basis r=pool.back();pool.pop_back();
        for(Mask z=extensions(r.mask)&~r.mask;z;z&=z-1) {
            int e=low(z);
            Row v=r.direction(e);
            int l=r.leaving(v);
            if(l<0) continue;
            Mask next=r.mask^bit(e)^bit(r.id[l]);
            if(!seen.insert(next).second) continue;
            Basis child=r;
            child.pivot(e,l,v);
            pool.push_back(child);
        }
    }
    cout<<seen.size()<<'\n';
    for (Mask z:seen) {
        for (;z;z&=z-1) cout<<low(z)<<' ';
        cout<<'\n';
    }
}
