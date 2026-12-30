// Reuse the repository's exact rational dictionary for adaptive ray tests.
#define main unused_ja
#include "../adaptive/cover.cpp"
#undef main
#include <iostream>
#include <set>
#include <numeric>
using namespace std;

struct Cut {
    Form a{};
    Vec zero;
    int h[512]{};
    Cut(int s,int r) {
        a[9]=r;
        for(int i=0;i<9;i++) if(abs(s)>>i&1) a[i]=(s>0?-1:1);
        for(int v=0;v<512;v++)
            h[v]=r+(s>0?-1:1)*bits(v&abs(s));
    }
};

bool subset(const Vec &a,const Vec &b) {
    return includes(b.begin(),b.end(),a.begin(),a.end());
}

// Affine dimension from the rank of the homogeneous columns.
int dim(const Vec& V) {
    array<Row,10> piv{};
    int rank=0;
    for(int v:V) {
        Row x{};
        for(int i=0;i<9;i++) x[i]=v>>i&1;
        x[9]=1;
        for(int i=0;i<10;i++) if(x[i]) {
            if(!piv[i][i]) {
                piv[i]=x;
                rank++;
                break;
            }
            I g=0, c=x[i];
            for(int j=i;j<10;j++) {
                x[j]=safe(Wide(x[j])*piv[i][i]-Wide(c)*piv[i][j]);
                g=gcd(g,x[j]);
            }
            if(g) for(int j=i;j<10;j++) x[j]/=g;
        }
    }
    return rank-1;
}

long adaptive=0, nodes=0, direct=0, rays=0, failures=0, small=0;
struct Face {
    vector<Cut> F;
    Vec V;
    bool solve(Dictionary D,int depth) {
        assert(depth<512);
        if(!D.feasible()) return true;
        nodes++;
        Row p=D.point();
        assert(p[9]>0);
        for(int v:V) {
            I one=I(1)<<51;
            for(auto &f:F) if(f.h[v]==1) one=min(one,value(f.a,p));
            if(one==(I(1)<<51)) continue;
            bool ok=true;
            for(auto &f:F) if(f.h[v]>=2 && value(f.a,p)<one*f.h[v]){ok=false;break;}
            if(!ok) continue;
            for(auto &f:F) if(f.h[v]>=2) {
                Dictionary K=D;
                for(auto &h:F) if(h.h[v]==1)
                    K.add(combine(neg(f.a),f.h[v],h.a),1);
                if(!solve(K,depth+1)) return false;
            }
            return true;
        }
        return false;
    }
};
set<Vec> seen;
Vec kfp;
void visit(const Vec &V,const vector<Cut> &H,int id) {
    if(V.size()<2 || !seen.insert(V).second) return;
    if(id==3 && !kfp.empty() && subset(V,kfp)) return;
    int d=dim(V);

    if(id==3 && d==8 && V.size()==67 && all_of(V.begin(),V.end(),[](int v){return bits(v)==4;})){
        // JA on this entire face. Derive a complete description on the rank slice.
        kfp=V; adaptive++; n=9;rankQ=4;all=511;firstSize=3;lastSize=9;part=0;parts=1;
        bounds.clear();
        for(auto &f:H){
            int mask=0,b=f.a[9];
            for(int i=0;i<9;i++) if(f.a[i]) mask|=1<<i;
            assert(mask);
            if(f.a[__builtin_ctz(mask)]>0){mask^=511;b+=4;}
            bounds.emplace_back(mask,b);
        }
        // Eliminate duplicate and trivially implied bounds.
        map<int,int> unique;
        for(auto [m,k]:bounds) if(k<min(4,bits(m)) && (!unique.count(m)||unique[m]>k)) unique[m]=k;
        bounds.clear();
        for(auto [m,k]:unique){
            bool redundant=false;
            for(auto [a,b]:unique) if(a!=m && b+bits(m&~a)<=k) redundant=true;
            if(!redundant) bounds.emplace_back(m,k);
        }
        Vec check;
        for(int v=0;v<512;v++) if(bits(v)==4 && all_of(bounds.begin(),bounds.end(),
            [v](auto row){return bits(v&row.first)<=row.second;})) check.push_back(v);
        assert(check==V);
        visit(all,0,0,V);
        variables=10;
        cout<<"JA cell "<<id<<" bounds "<<bounds.size()<<endl;
        for(int i=3;i<=9;i++){
            assert(!stats[i].fail);
            cout<<i<<" varying, faces "<<stats[i].faces<<" sectors "<<stats[i].tests<<" nodes "<<stats[i].nodes<<endl;
        }
        return;
    }
    Dictionary D;
    D.add(Form{0,0,0,0,0,0,0,0,0,1},1);
    Face P;
    for(auto &f:H){
        Vec z;
        for(int v:V) if(!f.h[v]) z.push_back(v);
        if(z.empty()) continue;
        if(z.size()==V.size()){
            D.add(f.a);D.add(neg(f.a));continue;
        }
        bool keep=true;
        for(size_t j=0;j<P.F.size();){
            if(subset(z,P.F[j].zero)){keep=false;break;}
            if(subset(P.F[j].zero,z)){P.F[j]=P.F.back();P.F.pop_back();}
            else j++;
        }
        if(keep){
            P.F.push_back(f);
            P.F.back().zero=z;
        }
    }
    bool thin=true;
    for(auto &f:P.F) for(int v:V) if(f.h[v]>1) thin=false;
    if(thin){small++;return;}
    int score[512]{};
    for(auto &f:P.F){
        assert(dim(f.zero)==d-1);
        visit(f.zero,H,id);
        D.add(f.a,1);
        for(int v:V) score[v]+=f.h[v]>=2;
    }
    P.V=V;
    sort(P.V.begin(),P.V.end(),[&](int a,int b){return make_pair(score[a],a)<make_pair(score[b],b);});
    if(!score[P.V.front()]){direct++;return;}
    if(P.solve(D,0)){rays++;return;}
    failures++;
    cout<<"failure "<<id<<" dim "<<d<<" vertices "<<V.size()<<" facets "<<P.F.size()<<endl;
}
int main() {
    variables=10;
    int id,s,t,m,q,ct=0;
    while(cin>>id>>s>>t>>m>>q) {
        assert(id==ct++);
        vector<Cut> H;
        while(m--){
            int a,b;cin>>a>>b;assert(cin && a && abs(a)<=511);H.emplace_back(a,b);
        }
        Vec V;
        for(int v=0;v<512;v++)
            if(all_of(H.begin(),H.end(),[&](auto &f){return f.h[v]>=0;}))
                V.push_back(v);
        assert(q>0 && (int)V.size()==q);
        for(int v:V){int u;cin>>u;assert(v==u);}
        if(id==3){
            assert(s==0 && t==0);
            Vec top;
            for(int v:V){assert(bits(v)<=4); if(bits(v)==4) top.push_back(v);}
            visit(top,H,id);
        }
        visit(V,H,id);
    }
    cout<<"cells "<<ct<<" compressed "<<small<<" direct "<<direct<<" rays "<<rays<<" nodes "<<nodes<<" failures "<<failures<<endl;
    assert(ct==527 && adaptive==1);
    return failures?1:0;
}
