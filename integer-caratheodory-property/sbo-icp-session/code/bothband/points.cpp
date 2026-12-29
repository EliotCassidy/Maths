// EXACT. Second check of the finite claims in bothband_REPORT.md, sharing no code with finite.py.
//  cube : enumerates every independent set of forbidden corners (Lemma 43).
//  line : enumerates actual point sets and rows (counting facts in Lemma 44).
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <set>
#include <vector>
#include <algorithm>
typedef unsigned u; typedef unsigned long long ull;
static int pc(ull x){return __builtin_popcountll(x);}
struct Cube{int p,V;std::vector<u> nb,par;
 Cube(int p):p(p),V(1<<p),nb(V,0){for(int v=0;v<V;v++)for(int i=0;i<p;i++)nb[v]|=1u<<(v^1<<i);
  for(int a=0;a<p;a++)for(int b=a+1;b<p;b++)for(int c=b+1;c<p;c++)for(int v=0;v<V;v++)if(!(v>>a&1||v>>b&1||v>>c&1))
   for(int q=0;q<2;q++){u m=0;for(int t=0;t<8;t++)if(pc(t)%2==q)m|=1u<<(v^(t&1)<<a^(t>>1&1)<<b^(t>>2&1)<<c);par.push_back(m);}}
 bool indep(u S)const{for(u t=S;t;t&=t-1)if(nb[__builtin_ctz(t)]&S)return false;return true;}
 template<class F>void all(int v,u S,F f)const{ // independent sets without an alternating three-cube
  if(v==V){for(u m:par)if((S&m)==m)return;f(S);return;}
  all(v+1,S,f); if(!(nb[v]&S))all(v+1,S|1u<<v,f);}
};
int main(int c,char**a){bool ok=true;
 if(c>1&&!strcmp(a[1],"cube")){
  for(int p=3;p<=4;p++){Cube Q(p);long bad=0,n=0;u full=Q.V==32?~0u:(1u<<Q.V)-1;
   Q.all(0,0,[&](u F){n++;u P=full&~F; // permitted corners; star = nothing, a corner or an edge
    std::vector<u> st{0};for(int v=0;v<Q.V;v++)if(P>>v&1){st.push_back(1u<<v);for(int w=v+1;w<Q.V;w++)if((P&Q.nb[v])>>w&1)st.push_back(1u<<v|1u<<w);}
    for(u s:st){u R=P&~s;bool good=true;for(u t=R;t;t&=t-1)if(pc(Q.nb[__builtin_ctz(t)]&R)>1)good=false;bad+=good;}});
   printf("odd p=%d: %ld sets of forbidden corners, no usable pair in %ld\n",p,n,bad);ok&=(bad==0)==(p==4);}
  for(int p=4;p<=5;p++){Cube Q(p);std::set<u> need;long pat=0; // need = corners with at least two points in H
   for(int d=0,D=1<<2*p;d<D;d++){int rem=0,add=0;for(int i=0;i<p;i++)rem+=d>>2*i&1,add+=d>>(2*i+1)&1;
    for(int h=std::max(rem,p-add);h<=p+2;h++){pat++;u m=0;for(int v=0;v<Q.V;v++){int e=h;for(int i=0;i<p;i++)if(v>>i&1)e+=(d>>(2*i+1)&1)-(d>>2*i&1);if(e>=2)m|=1u<<v;}need.insert(m);}}
   std::vector<u> mn;for(u m:need){bool min=true;for(u k:need)if(k!=m&&(k&m)==k){min=false;break;}if(min)mn.push_back(m);} // smaller is harder
   long bad=0,n=0;Q.all(0,0,[&](u F){n++;for(u m:mn)if(Q.indep(m&~F))bad++;});
   printf("even p=%d: %ld ordered patterns, %zu minimal, %ld sets of forbidden corners, no good corner in %ld\n",p,pat,mn.size(),n,bad);if(p==5)ok&=bad==0;}
 }else{
  // Odd nodes: v = {0..r-1}. Fix one half, vary the other. Rows are r-sets K; both sizes n = 2r+1 and n = 2r-1.
  for(int r=4;r<=6;r++)for(int n=2*r-1;n<=2*r+1;n+=2){u E=(1u<<n)-1,v=(1u<<r)-1;int most=0;bool two=false;
   for(int dir=0;dir<2;dir++){std::vector<std::vector<u>> full(n);
    for(int i=0;i<n;i++){bool in=i<r;if(in!=(dir==0))continue;u T=v^1u<<i;     // dir 0: i removes, j adds
     for(u K=0;K<=E;K++)if(pc(K)==r){int m=0,tot=0;for(int j=0;j<n;j++){bool jn=j<r;if(jn==in)continue;tot++;u w=T^1u<<j;
        m+=n==2*r+1?!(w&K):pc(w&K)==1;}                    // height rho-1
       if(m==tot&&m>2)full[i].push_back(K);else most=std::max(most,m);}}
    for(int i=0;i<n;i++)for(int k=i+1;k<n;k++)for(u K:full[i])for(u L:full[k])if(K==L||pc(K&L)<=r-2)two=true;}
   printf("odd r=%d n=%d: at most %d states per row, two exceptional halves %s\n",r,n,most,two?"POSSIBLE":"impossible");ok&=most==2&&!two;}
  // Even nodes: two clean pairs give at least two points of H; at most three halves of each kind are not clean.
  for(int r=5;r<=7;r++){int n=2*r;u E=(1u<<n)-1,v=(1u<<r)-1;long bad=0,cnt=0;int un=0;
   for(u H=0;H<=E;H++)if(pc(H)==r){int h=pc(H&v);cnt++;std::vector<int>A,C;
     for(int i=0;i<r;i++)if(h>3||!(H>>i&1))A.push_back(i);
     for(int j=r;j<n;j++)if(h>3||H>>j&1)C.push_back(j);
     un=std::max(un,std::max(r-(int)A.size(),r-(int)C.size()));
     for(int i:A)for(int k:A)if(i<k)for(int j:C)for(int l:C)if(j<l)bad+=pc((v^1u<<i^1u<<k^1u<<j^1u<<l)&H)<2;}
   printf("even r=%d: %ld rows, not clean at most %d, failures %ld\n",r,cnt,un,bad);ok&=!bad&&un<=3;}
  // Final averages: M >= 80 gives a contradiction for every s <= 1/2 (linear in s, so test the ends).
  auto fails=[](long M){return M-16>=64;};  // (1-s)(M-16) >= 64 s at s = 1/2
  printf("averages: M=80 %s, M=79 %s\n",fails(80)?"contradiction":"open",fails(79)?"contradiction":"open");ok&=fails(80)&&!fails(79);
 }
 puts(ok?"OK":"FAILED");return !ok;}
