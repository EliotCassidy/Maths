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
    int h[1024]{};
    Cut(int s,int r) {
        a[10]=r;
        int pos=abs(s)&1023, neg=abs(s)>>10;
        assert(!(pos&neg));
        for(int i=0;i<10;i++)
            a[i]=(s>0?-1:1)*(((pos>>i)&1)-((neg>>i)&1));
        for(int v=0;v<1024;v++)
            h[v]=r+(s>0?-1:1)*(bits(v&pos)-bits(v&neg));
    }
};

bool subset(const Vec &a,const Vec &b) {
    return includes(b.begin(),b.end(),a.begin(),a.end());
}

// Affine dimension from the rank of the homogeneous columns.
int dim(const Vec& V) {
    array<Row,11> piv{};
    int rank=0;
    for(int v:V) {
        Row x{};
        for(int i=0;i<10;i++) x[i]=v>>i&1;
        x[10]=1;
        for(int i=0;i<11;i++) if(x[i]) {
            if(!piv[i][i]) {
                piv[i]=x;
                rank++;
                break;
            }
            I g=0, c=x[i];
            for(int j=i;j<11;j++) {
                x[j]=safe(Wide(x[j])*piv[i][i]-Wide(c)*piv[i][j]);
                g=gcd(g,x[j]);
            }
            if(g) for(int j=i;j<11;j++) x[j]/=g;
        }
    }
    return rank-1;
}

long nodes=0, direct=0, rays=0, failures=0, small=0;
struct Face {
    vector<Cut> F;
    Vec V;
    bool solve(Dictionary D,int depth) {
        assert(depth<1024);
        if(!D.feasible()) return true;
        nodes++;
        Row p=D.point();
        assert(p[10]>0);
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
void visit(const Vec &V,const vector<Cut> &H,int id) {
    if(V.size()<2 || !seen.insert(V).second) return;
    int d=dim(V);
    Dictionary D;
    D.add(Form{0,0,0,0,0,0,0,0,0,0,1},1);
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
    int score[1024]{};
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
int main(int argc,char **argv) {
    assert(argc==2);
    variables=11;
    int id,s,t,m,q,ct=0;
    while(cin>>id>>s>>t>>m>>q) {
        assert(id==ct++);
        vector<Cut> H;
        while(m--){
            int a,b;cin>>a>>b;assert(cin && a && abs(a)<(1<<20));H.emplace_back(a,b);
        }
        Vec V;
        for(int v=0;v<1024;v++)
            if(all_of(H.begin(),H.end(),[&](auto &f){return f.h[v]>=0;}))
                V.push_back(v);
        assert(q>0 && (int)V.size()==q);
        for(int v:V){int u;cin>>u;assert(v==u);}
        visit(V,H,id);
    }
    cout<<"cells "<<ct<<" compressed "<<small<<" direct "<<direct<<" rays "<<rays<<" nodes "<<nodes<<" failures "<<failures<<endl;
    assert(ct==atoi(argv[1]));
    return failures?1:0;
}
