// Row compatibility for tied eight-vertex moves. See README.md.
// Bit i of a row encodes column i. A Mask indexes rows in increasing
// numerical order. Bits indexes complement classes of projected signatures.
#include <algorithm>
#include <array>
#include <cassert>
#include <vector>
#include <numeric>
#include <iostream>
#include <map>
#include <cstdint>
using namespace std;
using A=array<int,8>;
using Mask=uint32_t;
using Bits=__uint128_t;
struct Signature {
    Bits available=0;
    array<unsigned char,32> code{};
    int n=0;
    // Simultaneous complement in mixed radix takes v to full-v.
    void add(int v,int full){
        int u=min(v,full-v);
        assert(u>=0 && u<128 && n<32);
        code[n++]=u;
        available|=Bits(1)<<u;
    }
    Mask subset(Bits b,Mask m)const{
        Mask a=0;
        while(m){
            auto i=__builtin_ctz(m);
            if((b>>code[i])&1)a|=Mask(1)<<i;
            m&=m-1;
        }
        return a;
    }
};
struct Kind{
    vector<pair<int,int>> specs; // block length and output multiplicity
    int full=1;
    bool operator<(const Kind &other)const{return specs<other.specs;}
};
struct Move{Kind kind;Signature src;};
struct State{
    A c,m;
    vector<int> rows;
    Mask active;
    vector<Move> moves;
    map<Mask,bool> known;
    bool spans(Mask mask){
        if(__builtin_popcount(mask)<6)return false;
        auto it=known.find(mask);
        if(it!=known.end())return it->second;
        int b[8][8]{},r=0;
        Mask orig=mask;
        for(;mask;mask&=mask-1){
            int x=rows[__builtin_ctz(mask)];
            int a[8];
            for(int i=1;i<8;i++)a[i]=(x>>i)&1;
            for(int i=1;i<8;i++)if(a[i]){
                if(!b[i][i]){
                    copy(a+i,a+8,b[i]+i);
                    if(++r>=6)return known[orig]=true;
                    break;
                }
                int t=a[i];
                for(int j=i;j<8;j++)a[j]=(a[j]*b[i][i]-t*b[i][j])%1009;
            }
        }
        return known[orig]=false;
    }
};
int val(int x,const A &c){
    int r=0;
    for(;x;x&=x-1)r+=c[__builtin_ctz(x)];
    return r;
}
vector<State> states;
struct Target{Signature dst;int id;};
using Index=map<Kind,vector<pair<int,int>>>;
void read(){
    int n;cin>>n;
    states.resize(n);
    for(auto &s:states){
        for(int &x:s.c)cin>>x;
        for(int &x:s.m)cin>>x;
        for(int x=2;x<256;x+=2)if(!val(x,s.c))s.rows.push_back(x);
        assert(s.rows.size()<32);
        cin>>s.active;
        assert(s.active<(Mask(1)<<s.rows.size()) && s.spans(s.active));
        int count;cin>>count;
        while(count--){
            int z;cin>>z; vector<pair<pair<int,int>,A>> G;
            A total{};
            for(int g=0;g<z;g++){
                int t;cin>>t;
                A a;for(int &x:a)cin>>x;
                G.push_back({{accumulate(a.begin(),a.end(),0),t},a});
                for(int i=0;i<8;i++)total[i]+=a[i]*t;
            }
            sort(G.begin(),G.end());
            Move move;
            auto &K=move.kind;
            int deg=0;
            for(auto &g:G){
                K.specs.push_back(g.first);
                K.full*=1+g.first.first;
                deg+=g.first.first;
            }
            assert(deg==8 && K.full<=256);
            for(int x:s.rows){
                assert(val(x,total)==val(x,s.m));
                int u=0;
                for(auto &g:G){
                    int y=val(x,g.second);
                    assert(y>=0 && y<=g.first.first);
                    u=u*(g.first.first+1)+y;
                }
                move.src.add(u,K.full-1);
            }
            s.moves.push_back(move);
        }
    }
    assert(cin);
}
void align(const Kind &K,State &s,int id,int i,int unused,vector<int>&parts,vector<Target>&T){
    if(!unused){
        Signature dst;
        for(int x:s.rows){
            int z=0;
            for(int j=0;j<i;j++)z=z*(1+K.specs[j].first)+__builtin_popcount(parts[j]&x);
            dst.add(z,K.full-1);
        }
        T.push_back({dst,id});return;
    }
    auto [len,t]=K.specs[i];
    int P=0;
    for(int j=0;j<8;j++)if(t==s.m[j])P|=1<<j;
    P&=unused;
    for(int q=P;q;q=(q-1)&P)if(__builtin_popcount(q)==len){
        parts.push_back(q);
        align(K,s,id,i+1,unused^q,parts,T);
        parts.pop_back();
    }
}
int main(){
    read();
    while(true){
        int removed=0;
        Index todo;
        for(int i=0;i<(int)states.size();i++)if(states[i].active)
            for(int j=0;j<(int)states[i].moves.size();j++)todo[states[i].moves[j].kind].push_back({i,j});
        for(auto &[K,L]:todo){
            vector<Target>T;
            vector<int> parts;
            // Projecting a block of length b to its sum loses at most b-1 dimensions.
            int distinct=6;
            for(auto [b,t]:K.specs)distinct-=b-1;
            for(int i=0;i<(int)states.size();i++)if(states[i].active)align(K,states[i],i,0,255,parts,T);
            for(auto [i,j]:L){
                auto &s=states[i];
                if(!s.active)continue;
                auto &M=s.moves[j].src;
                Mask cover=0;
                for(auto &target:T){
                    auto &q=states[target.id];
                    if(!q.active)continue;
                    auto &Y=target.dst;
                    Bits common=M.available&Y.available;
                    if(__builtin_popcountll(common)+__builtin_popcountll(common>>64)<distinct)continue;
                    Mask a=M.subset(common,s.active);
                    if(!(a&~cover)||!s.spans(a))continue;
                    Mask b=Y.subset(common,q.active);
                    if(!q.spans(b))continue;
                    // Recompute common values on live rows.
                    Bits av=0,bv=0;
                    for(auto t=a;t;t&=t-1)av|=Bits(1)<<M.code[__builtin_ctz(t)];
                    for(auto t=b;t;t&=t-1)bv|=Bits(1)<<Y.code[__builtin_ctz(t)];
                    a=M.subset(bv,a);
                    b=Y.subset(av,b);
                    if(!s.spans(a)||!q.spans(b))continue;
                    cover|=a;
                    if(cover==s.active)break;
                }
                if(!s.spans(cover))cover=0;
                if(cover!=s.active)removed++;
                s.active=cover;
            }
        }
        int count=0,sum=0;
        for(auto &s:states)if(s.active){count++;sum+=__builtin_popcount(s.active);}
        cerr<<count<<" "<<sum<<endl;
        if(!removed)break;
    }
    for(int i=0;i<(int)states.size();i++)if(states[i].active)cout<<i<<" "<<states[i].active<<"\n";
}
