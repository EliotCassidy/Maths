// Exact search over possible minimal counterexamples for rooted out-arborescences.
// A non-root i has parent j with multiplicity w[i][j]; index n is the root.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdlib>
#include <iostream>
#include <vector>
#include <numeric>
using namespace std;

constexpr int M=6;
struct Row {
    int w[M+1]{}, order[M]{}, degree=0, type[M+1]{};
    bool operator<(const Row& b) const {
        return lexicographical_compare(type,type+M+1,b.type,b.type+M+1);
    }
};
int n,k,all;
vector<Row> rows[M];
int begin_type[M][10000], type_id[M][10000];
void make_rows(int i,int j,int rem,Row a){
    if(j==n+1){
        if(rem!=0) return;
        for(int p=0;p<=n;p++) if(a.w[p]) a.order[a.degree++]=p;
        if(a.degree<2) return;
        // Order row types by root multiplicity and multiset of nonroot multiplicities.
        a.type[0]=a.w[n];
        copy(a.w,a.w+n,a.type+1);
        sort(a.type+1,a.type+n+1);
        sort(a.order,a.order+a.degree,[&](int p,int q){return a.w[p]>a.w[q];});
        rows[i].push_back(a);
        return;
    }
    make_rows(i,j+1,rem,a);
    if(i!=j) for(int x=2;x<=rem;x++) {a.w[j]=x; make_rows(i,j+1,rem-x,a);}
}
int id[M];
const Row* x[M];
long long visited,core,attempts,miss,fallback;
int slack[1<<M], children[M+1], parent[M];
bool strong(){
    int seen=1,todo=1;
    while(todo){
        int i=__builtin_ctz(todo);
        todo&=todo-1;
        int extra=children[i]&~seen;
        todo|=extra;
        seen|=extra;
    }
    if(seen!=all) return false;
    seen=todo=1;
    while(todo){
        int i=__builtin_ctz(todo);
        todo&=todo-1;
        for(int j=0;j<n;j++)if(x[i]->w[j] && !(seen&(1<<j))){
            seen|=1<<j;
            todo|=1<<j;
        }
    }
    return seen==all;
}
// For permutations within equal row types, require nondecreasing outgoing sums.
// Ties may leave duplicates, which are harmless.
bool ordered(){
    int prev=0;
    for(int i=0;i<n;i++){
        int out=0;
        for(int j=0;j<n;j++) out+=x[j]->w[i];
        if(i>0 && id[i]==id[i-1] && out<prev) return false;
        prev=out;
    }
    return true;
}
int req[1<<M], len;
bool valid(int a){
    for(int t=0;t<len;t++){
        int S=req[t], e=-1;
        for(int B=S;B;B&=B-1)
            e+=!(S & (1<<parent[__builtin_ctz(B)]));
        if(e*a>slack[S]) return false;
    }
    return true;
}
// Second pass for harder cases. Determine the largest real t such that
// x - t*T belongs to (k-t)P. Accept a positive integer t, since an
// additional inequality is then tight in the residual point.
bool integral_limit(){
    int num=k, den=1;
    for(int i=0;i<n;i++) num=min(num,x[i]->w[parent[i]]);
    for(int S=1;S<=all;S++){
        int e=-1;
        for(int B=S;B;B&=B-1)
            e+=!(S & (1<<parent[__builtin_ctz(B)]));
        if(e>0 && slack[S]*den<num*e) {num=slack[S]; den=e;}
    }
    return num>0 && num%den==0;
}
// Find a packed tree T containing arc j->i of minimum multiplicity a.
// Reject cycles as soon as the last vertex of a cycle is assigned.
bool choose(int i, int skip, int a) {
    if(i==n) { attempts++; return a ? valid(a) : integral_limit(); }
    if(i==skip) return choose(i+1,skip,a);
    for(int t=0;t<x[i]->degree;t++){
        int p=x[i]->order[t], q=p;
        while(q<i||q==skip) q=parent[q];
        if(q==i) continue;
        parent[i]=p;
        if(choose(i+1,skip,a)) return true;
    }
    return false;
}
void solve(){
    visited++;
    if(!ordered() || !strong()) return;
    core++;
    int a=k;
    for(int i=0;i<n;i++) a=min(a,x[i]->w[x[i]->order[x[i]->degree-1]]);
    len=0;
    for(int S=1;S<=all;S++) if(slack[S]<a*(__builtin_popcount(S)-1)) req[len++]=S;
    for(int i=0;i<n;i++)
        for(int j=0;j<=n;j++) if(x[i]->w[j]==a){
            parent[i]=j;
            if(choose(0,i,a)) return;
        }
    fallback++;
    if(choose(0,-1,0)) return;
    miss++;
    if(miss<=5){
        cerr<<"Miss n="<<n<<" k="<<k<<"\n";
        for(int i=0;i<n;i++){
            for(int j=0;j<=n;j++) cerr<<x[i]->w[j]<<" ";
            cerr<<"\n";
        }
    }
}
void enumerate(int i, int start){
    // By construction, slack[S] = k*(|S|-1) - total weight internal to S.
    const int bit=1<<i;
    for(int h=start;h<(int)rows[i].size();h++){
        const Row &r=rows[i][h];
        int S=1;
        for(;S<bit;S++){
            int b=S|bit, z=slack[S]+k;
            for(int B=S;B;B&=B-1){
                int j=__builtin_ctz(B);
                z-=r.w[j]+x[j]->w[i];
            }
            if(z<2 && !(b==all && z==0)) break;
            slack[b]=z;
        }
        if(S<bit) continue;
        x[i]=&r; id[i]=type_id[i][h];
        for(int t=0;t<r.degree;t++) children[r.order[t]]|=bit;
        if(i==n-1) solve();
        else enumerate(i+1,begin_type[i][h]);
        for(int t=0;t<r.degree;t++) children[r.order[t]]^=bit;
    }
}
int main(int argc,char** argv){
    if(argc!=3) return 1;
    n=atoi(argv[1]); int maxk=atoi(argv[2]);
    assert(n>=2 && n<=M && maxk>=4 && maxk<=20);
    all=(1<<n)-1;
    cout<<"nonroots k rows visited filtered tree_checks second_pass unresolved\n";
    for(k=4;k<=maxk;k++){
        visited=core=attempts=miss=fallback=0;
        for(int i=0;i<n;i++){
            rows[i].clear();
            make_rows(i,0,k,Row());
            auto& v=rows[i];
            sort(v.begin(),v.end());
            assert(v.size()<10000);
            int b=0;
            for(int h=0;h<(int)v.size();h++){
                if(h && v[h-1]<v[h]) b=h;
                begin_type[i][h]=b; type_id[i][h]=b;
            }
        }
        enumerate(0,0);
        cout<<n<<" "<<k<<" "<<rows[0].size()<<" "<<visited<<" "<<core<<" "<<attempts<<" "<<fallback<<" "<<miss<<endl;
    }
}
