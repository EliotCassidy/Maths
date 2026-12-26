// split.cpp : product separations and level splits of matroids given by bases (bit masks), exact.
//  split seps  < pairs   : lines "n k1 B1.. k2 B2.."; product separations S (2<=|S|<=n-2, up to complement) of M1, of M2, common ones; level splits (S,k)
//  split desc SEED TRIES < matroids : lines "n k B.."; TRIES random descents: replace M by a random SBO half of a random level split until no split has an SBO half.
//        prints the end matroid as "n k B.." (each distinct end once). "rigid" = no level split at which BOTH halves are SBO; descent uses such splits only.
#include <bits/stdc++.h>
using namespace std; typedef unsigned U; typedef vector<U> V;
static int n; static vector<int> t1,t2; static int ts=0;
struct Lv{int a,c,m;};
static void levels(const V&B,U S,array<Lv,33>&L){ L.fill({0,0,0}); static vector<array<int,2>> dummy; ts++; U F=((n==32?0:1u<<n)-1)&~S;
  for(U b:B){ int l=__builtin_popcount(b&S); L[l].m++; if(t1[b&S]!=ts){t1[b&S]=ts;L[l].a++;} if(t2[b&F]!=ts){t2[b&F]=ts;L[l].c++;} } }
// strict SBO test (all pairs of bases, bijection by backtracking, both sides)
static vector<char> is; static int d; static U A_,B_; static int x_[32],y_[32]; static U X[1<<12],Y[1<<12];
static bool rec(int k,U used){ if(k==d) return true; for(int j=0;j<d;j++) if(!(used>>j&1)){ bool ok=true; int N=1<<k; for(int m=0;m<N&&ok;m++){ U a=X[m]|1u<<x_[k],b=Y[m]|1u<<y_[j]; X[N+m]=a;Y[N+m]=b; if(!is[(A_&~a)|b]||!is[(B_&~b)|a]) ok=false; } if(ok&&rec(k+1,used|1u<<j)) return true; } return false; }
static bool sbo(const V&B){ is.assign(1u<<n,0); for(U b:B) is[b]=1; mt19937 g(5); V L=B; shuffle(L.begin(),L.end(),g); for(size_t i=0;i<L.size();i++) for(size_t j=0;j<i;j++){ A_=L[i];B_=L[j]; d=0;int e=0; for(int q=0;q<n;q++){ if((A_&~B_)>>q&1) x_[d++]=q; if((B_&~A_)>>q&1) y_[e++]=q; } X[0]=Y[0]=0; if(!rec(0,0)) return false; } return true; }
static vector<pair<U,int>> splits(const V&B){ vector<pair<U,int>> o; array<Lv,33> L; for(U S=1;S<(1u<<(n-1));S++){ int p=__builtin_popcount(S); if(p<2||p>n-2) continue; levels(B,S,L); int lo=0,hi=32; while(!L[lo].m)lo++; while(!L[hi].m)hi--; for(int k=lo+1;k<hi;k++) if((long)L[k].a*L[k].c==L[k].m) o.push_back({S,k}); } return o; }
static V seps(const V&B){ V o; array<Lv,33> L; for(U S=1;S<(1u<<(n-1));S++){ int p=__builtin_popcount(S); if(p<2||p>n-2) continue; levels(B,S,L); bool ok=true; for(auto&l:L) if((long)l.a*l.c!=l.m) ok=false; if(ok) o.push_back(S);} return o; }
int main(int c,char**v){ string md=v[1]; if(md=="seps"){ int k; while(scanf("%d",&n)==1){ t1.assign(1u<<n,0);t2=t1;ts=0; V M[2]; for(auto&m:M){ if(scanf("%d",&k)!=1) return 1; m.resize(k); for(auto&b:m) if(scanf("%u",&b)!=1) return 1; }
    V a=seps(M[0]),b=seps(M[1]),z; set_intersection(a.begin(),a.end(),b.begin(),b.end(),back_inserter(z)); printf("n %d product separations M1 %zu [",n,a.size()); for(size_t i=0;i<a.size()&&i<6;i++) printf(" %u",a[i]); printf(" ] M2 %zu common %zu | level splits M1 %zu M2 %zu\n",b.size(),z.size(),splits(M[0]).size(),splits(M[1]).size()); fflush(stdout);} return 0; }
  mt19937 g(atoi(v[2])); int T=atoi(v[3]),k; while(scanf("%d %d",&n,&k)==2){ t1.assign(1u<<n,0);t2=t1;ts=0; V B0(k); for(auto&b:B0) if(scanf("%u",&b)!=1) return 1; set<V> seen; map<pair<U,int>,int> dummy;
    for(int t=0;t<T;t++){ V B=B0; int steps=0; for(;;){ auto s=splits(B); shuffle(s.begin(),s.end(),g); bool mv=false; for(auto&q:s){ V h[2]; for(U b:B){ int l=__builtin_popcount(b&q.first); if(l<=q.second)h[0].push_back(b); if(l>=q.second)h[1].push_back(b);} 
          if(sbo(h[0])&&sbo(h[1])){ // prefer the bigger half with probability 3/4
            int w=h[0].size()>=h[1].size()?0:1; if(g()%4==0) w^=1; B=h[w]; mv=true; steps++; break; } }
        if(!mv) break; }
      sort(B.begin(),B.end()); if(seen.insert(B).second){ printf("%d %zu",n,B.size()); for(U b:B) printf(" %u",b); printf("\n"); fflush(stdout); fprintf(stderr,"start %zu bases, steps %d, end %zu bases, seps %zu\n",B0.size(),steps,B.size(),seps(B).size()); } } } }
