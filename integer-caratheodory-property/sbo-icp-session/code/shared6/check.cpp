// Independent verification in full state coordinates. No quotient
// matrices, enumerator tableaux or pivot histories are trusted.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <vector>
#ifdef NDEBUG
#error Enable assertions
#endif
using namespace std;
using Bits=__uint128_t;
Bits one(int i){return Bits(1)<<i;}
int first(Bits m){
    assert(m);
    if(uint64_t(m)) return __builtin_ctzll(uint64_t(m));
    return 64+__builtin_ctzll(uint64_t(m>>64));
}
int p,N;
int R[96][20];
int maxDet=0;
long long neighbors=0, bad=0, cases[3]={}, triangles=0;
vector<Bits> flags[2];
Bits extend(int side,Bits S){
    static map<Bits,Bits> saved[2];
    auto &m=saved[side];
    if(m.count(S)) return m[S];
    Bits u=0;
    for(Bits t:flags[side]) if(!(S&~t)) u|=t;
    return m[S]=u;
}
Bits compatible(Bits S){
    static map<Bits,Bits> saved;
    if(saved.count(S)) return saved[S];
    Bits answer=0;
    for(Bits x=S;;x=(x-1)&S){
        Bits y=S^x;
        if(extend(0,x)&&extend(1,y)) answer|=extend(0,x)|extend(1,y);
        if(!x)break;
    }
    assert(answer);
    return saved[S]=answer|(one(p)-1);
}

struct System {
    int id[20], det;
    int64_t adj[20][20];
    explicit System(Bits mask){
        // First six rows are the mass and five degree forms.
        for(int i=0;i<6;i++) id[i]=N+i;
        for(int i=6;i<p;i++){id[i]=first(mask);mask&=mask-1;}
        assert(!mask);
        // Fraction-free Gauss-Jordan on the matrix of columns of forms.
        int64_t M[20][40]={};
        for(int i=0;i<p;i++){
            for(int j=0;j<p;j++)M[i][j]=R[id[j]][i];
            M[i][i+p]=1;
        }
        int64_t prev=1;
        for(int j=0;j<p;j++){
            int k=j;
            while(k<p&&!M[k][j])k++;
            assert(k<p);
            if(k!=j)swap(M[j],M[k]);
            int64_t pivot=M[j][j];
            for(int i=0;i<p;i++)if(i!=j){
                int64_t a=M[i][j];
                // Previously cleared columns stay diagonal and are no
                // longer needed. All operations are checked before reuse.
                for(int l=j+1;l<2*p;l++){
                    int64_t b=pivot*M[i][l]-a*M[j][l];
                    assert(b%prev==0);
                    M[i][l]=b/prev;
                    assert(abs(M[i][l])<100000000);
                }
            }
            prev=pivot;
        }
        det=int(abs(prev));
        maxDet=max(maxDet,det);
        for(int i=0;i<p;i++)for(int j=0;j<p;j++){
            adj[i][j]=(prev<0?-1:1)*M[i][p+j];
            assert(abs(adj[i][j])<10000);
        }
        for(int i=0;i<p;i++) for(int j=0;j<p;j++)
            assert(value(i,id[j])==(i==j?det:0));
    }
    int64_t value(int i,int h)const{
        int64_t a=0;
        for(int j=0;j<p;j++)a+=adj[i][j]*R[h][j];
        return a;
    }
    void verify(Bits mask,const vector<Bits>& all)const{
        // Solve for (1,epsilon,...,epsilon^(p-1)). Each adjugate row
        // is the coefficient vector of that polynomial times det.
        for(int i=6;i<p;i++){
            int j=0;
            while(j<p&&!adj[i][j])j++;
            assert(j<p && adj[i][j]>0);
        }
        Bits extra=compatible(mask&-one(p))&~mask;
        for(;extra;extra&=extra-1){
            int h=first(extra);
            int l=-1;
            int64_t best=0;
            for(int i=6;i<p;i++){
                int64_t c=value(i,h);
                if(c<=0)continue;
                if(l!=-1){
                    int j=0;
                    while(j<p&&adj[i][j]*best==adj[l][j]*c)j++;
                    assert(j<p);
                    if(adj[i][j]*best>adj[l][j]*c)continue;
                }
                best=c;l=i;
            }
            if(l==-1)continue;
            Bits next=mask^one(h)^one(id[l]);
            assert(binary_search(all.begin(),all.end(),next));
            neighbors++;
        }
    }
};

int repair(Bits mask,Bits left,Bits right,const System& b,int limit){
    // Leave one tight inequality. Every possible exit must work.
    // Recompute each non-unit child directly from its full matrix.
    if(b.det==1)return 0;
    if(!limit)return 99;
    for(int depth=1;depth<=limit;depth++){
        for(int l=6;l<p;l++){
            Bits keep=mask^one(b.id[l]);
            Bits x=left&keep,y=right&keep;
            bool works=true;
            for(int color=0;color<=2&&works;color++){
                Bits other=color==0 ? one(p)-1 : (color==1?extend(0,x):extend(1,y));
                for(other&=~mask;other && works;other&=other-1){
                    int h=first(other);
                    int64_t a=b.value(l,h);
                    if(a>=-1)continue; // a=-1 gives a unit determinant
                    if(depth==1){works=false;break;}
                    Bits next=keep|one(h);
                    System child(next);
                    assert(child.det==-a);
                    works=repair(next,x|(color==1?one(h):0),y|(color==2?one(h):0),
                                 child,depth-1)<depth;
                }
            }
            if(works)return depth;
        }
    }
    return 99;
}

int main(int argc,char**argv){
    assert(argc==3);
    ifstream input(argv[1]),cert(argv[2]);
    int sizes[2];
    input>>p>>N>>sizes[0]>>sizes[1];
    assert((p==15||p==20)&&p<N&&N<90);
    for(int i=0;i<N+6;i++)for(int j=0;j<p;j++){
        input>>R[i][j]; assert(0<=R[i][j]&&R[i][j]<=5);
    }
    for(int s=0;s<2;s++)for(int i=0;i<sizes[s];i++){
        Bits f=0;int k;input>>k;
        while(k--){int j;input>>j;assert(p<=j&&j<N);f|=one(j);}
        flags[s].push_back(f);
    }
    assert(input);
    int count; cert>>count;
    assert(0<count&&count<1000000);
    vector<Bits> all;
    bool common=false;
    for(int i=0;i<count;i++){
        Bits m=0;
        for(int j=6;j<p;j++){
            int h;cert>>h;
            assert(cert&&0<=h&&h<N&&!(m&one(h)));
            m|=one(h);
        }
        assert(all.empty()||m>all.back());
        if(m<one(p))common=true;
        all.push_back(m);
    }
    assert(common);
    for(Bits m:all){
        System b(m);
        b.verify(m,all);
        if(b.det==1)continue;
        bad++;
        Bits z=m&-one(p);
        if(!z)triangles++;
        for(Bits x=z;;x=(x-1)&z){
            Bits y=z^x;
            if(extend(0,x)&&extend(1,y)){
                int d=repair(m,x,y,b,2);
                assert(d==1||d==2);
                cases[d]++;
            }
            if(!x)break;
        }
    }
    cout<<"flags "<<sizes[0]<<" x "<<sizes[1]<<", bases "<<count
        <<", directed pivots "<<neighbors<<", nonunit "<<bad
        <<", coordinate-only nonunit "<<triangles<<", repairs by depth "
        <<cases[1]<<" "<<cases[2]<<", max determinant tested "<<maxDet<<"\n";
}
