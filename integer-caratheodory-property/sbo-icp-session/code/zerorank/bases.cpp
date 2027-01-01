// SAMPLING, exact integers.  As groups.cpp, when some bases annihilate the low rows.  They are vectors (1;u1,u2,u3) with
// 0/1 entries and u1+u2+u3+u4=s.  AV is a bit mask of the available ones.  Slacks are nonnegative on these.  A state also
// has their multiplicities r.  It must have a dependent support, a parity relation and no forbidden triple.
// Usage: bases SEED REGIONS s BOX DEGREEBOX CAP FULL AV     (FULL=1 also uses reallocations)
#include <bits/stdc++.h>
using namespace std;
typedef array<int,4> V;
V operator+(V a,V b){for(int i=0;i<4;i++)a[i]+=b[i];return a;}
V operator-(V a,V b){for(int i=0;i<4;i++)a[i]-=b[i];return a;}
V operator*(int n,V a){for(int&x:a)x*=n;return a;}
int NF[14][3];const int LM=12;vector<V> Zb;int nz;bool allowed[14][2*LM+1];
struct Reg{int M[14][2*LM+1];int lo=1e6,hi=-1e6;Reg(){for(auto&r:M)for(int&x:r)x=1e6;}
 void add(V p){lo=min(lo,p[0]);hi=max(hi,p[0]);for(int f=0;f<14;f++){int c=NF[f][0]*p[1]+NF[f][1]*p[2]+NF[f][2]*p[3];for(int l=-LM;l<=LM;l++)M[f][l+LM]=min(M[f][l+LM],l*p[0]+c);}}
 // W>0 on every slack nonzero on K: a form constant on all points has value at least one there
 bool has(V p)const{int z0=lo==hi;if(p[0]<lo-z0||p[0]>hi+z0)return false;for(int f=0;f<14;f++){int c=NF[f][0]*p[1]+NF[f][1]*p[2]+NF[f][2]*p[3],g=f<7?f+7:f-7;
   for(int l=-LM;l<=LM;l++){if(!allowed[f][l+LM])continue;int m=M[f][l+LM];if(m==-M[g][-l+LM])m--;if(l*p[0]+c<m)return false;}}return true;}};
int cls(V v){return (v[0]&1)|(v[1]&1)<<1|(v[2]&1)<<2|(v[3]&1)<<3;}
int rk(vector<V> a){int r=0;for(int c=0;c<4&&r<(int)a.size();c++){int p=-1;for(int i=r;i<(int)a.size();i++)if(a[i][c]){p=i;break;}if(p<0)continue;swap(a[p],a[r]);for(int i=r+1;i<(int)a.size();i++)if(a[i][c]){int u=a[i][c],w=a[r][c],g=0;for(int j=0;j<4;j++){a[i][j]=a[i][j]*w-a[r][j]*u;g=__gcd(g,abs(a[i][j]));}if(g>1)for(int&x:a[i])x/=g;}r++;}return r;}
V ss(const vector<V>&e,int J){V s{};for(size_t i=0;i<e.size();i++)if(J>>i&1)s=s+e[i];return s;}
int bar(vector<V> e){vector<V> b;for(V v:e){b.push_back(v);if(rk(b)<(int)b.size())b.pop_back();}e=b;int n=e.size();
 for(;;){int J=0;for(int K=1;K<1<<n;K++)if(!cls(ss(e,K))){J=K;break;}if(!J)break;V s=ss(e,J);for(int&x:s)x/=2;e[__builtin_ctz(J)]=s;}
 int r=0;for(int K=0;K<1<<n;K++)r|=1<<cls(ss(e,K));return r;}
int S_;bool zcone(V v){ // nonnegative integral combination of the available bases (all of the hypersimplex available)
 if(v[0]<0)return false;if(v==V{})return true;int u4=S_*v[0]-v[1]-v[2]-v[3];for(int x:{v[1],v[2],v[3],u4})if(x<0||x>v[0])return false;for(V z:Zb)if(zcone(v-z))return true;return false;}
struct St{V X;vector<V> e;vector<int> r;};
V zs(const vector<int>&r){V s{};for(int i=0;i<nz;i++)s=s+r[i]*Zb[i];return s;}
int UC;V W,m;
bool good(const St&s){int n=s.e.size();vector<V> a=s.e;for(int i=0;i<nz;i++){auto b=s.e;b.push_back(Zb[i]);if(rk(b)<=n)return false;if(s.r[i])a.push_back(Zb[i]);}
 // triple: W=3*alpha+nonnegative combination of bases, with alpha an integral point of the collection
 V R=zs(s.r);for(int J=1;J<1<<n;J++){V E=ss(s.e,J)+R;int lo=-9,hi=9;V v;
   // candidates alpha=A_J+v with v in the box spanned by the zonotope
   V mn{},mx{};for(int i=0;i<n;i++)if(J>>i&1)for(int c=0;c<4;c++){mn[c]+=min(0,s.e[i][c]);mx[c]+=max(0,s.e[i][c]);}for(int i=0;i<nz;i++)for(int c=0;c<4;c++)mx[c]+=s.r[i]*max(0,Zb[i][c]);
   Reg q;bool built=false;for(v[0]=mn[0];v[0]<=mx[0];v[0]++)for(v[1]=mn[1];v[1]<=mx[1];v[1]++)for(v[2]=mn[2];v[2]<=mx[2];v[2]++)for(v[3]=mn[3];v[3]<=mx[3];v[3]++)if(zcone(E-3*v)){
     if(!built){built=true;for(int K=J;;K=(K-1)&J){V p=ss(s.e,K);for(int c=0;c<1<<nz;c++){V w=p;for(int i=0;i<nz;i++)if(c>>i&1)w=w+s.r[i]*Zb[i];q.add(w);}if(!K)break;}}
     // closure only (no interior bonus): test all allowed forms
     bool in=true;for(int f=0;f<14&&in;f++){int c=NF[f][0]*v[1]+NF[f][1]*v[2]+NF[f][2]*v[3];for(int l=-LM;l<=LM;l++)if(allowed[f][l+LM]&&l*v[0]+c<q.M[f][l+LM]){in=false;break;}}
     if(in)return false;}}
 // dependent support
 if(rk(a)==(int)a.size()&&!(bar(a)>>UC&1))return false;
 // a parity relation with at least one group
 int k=a.size();for(int K=1;K<1<<k;K++)if((K&((1<<n)-1))&&!cls(ss(a,K)))return true;return false;}
typedef pair<V,vector<int>> Key;struct Hh{size_t operator()(const vector<int>&k)const{size_t h=1469598103934665603ULL;for(int x:k){h^=x+60;h*=1099511628211ULL;}return h;}};
vector<int> key(V X,const vector<int>&r,vector<V> e){sort(e.begin(),e.end());vector<int> k(X.begin(),X.end());k.insert(k.end(),r.begin(),r.end());for(V v:e)k.insert(k.end(),v.begin(),v.end());return k;}
int main(int ac,char**av){for(int s=1;s<8;s++)for(int i=0;i<3;i++){NF[s-1][i]=s>>i&1;NF[s+6][i]=-(s>>i&1);}
 int seed=atoi(av[1]);long NR=atol(av[2]);S_=atoi(av[3]);int B=atoi(av[4]),XD=atoi(av[5]);size_t CAP=atol(av[6]);bool full=atoi(av[7]);
 for(int x=0;x<2;x++)for(int y=0;y<2;y++)for(int z=0;z<2;z++){int u=S_-x-y-z;if(u==0||u==1)Zb.push_back({1,x,y,z});}int AV=atoi(av[8]);{vector<V> q;for(size_t i=0;i<Zb.size();i++)if(AV>>i&1)q.push_back(Zb[i]);Zb=q;}nz=Zb.size();
 for(int f=0;f<14;f++)for(int l=-LM;l<=LM;l++){bool a=true;for(V z:Zb)if(l+NF[f][0]*z[1]+NF[f][1]*z[2]+NF[f][2]*z[3]<0)a=false;allowed[f][l+LM]=a;}
 mt19937 g(seed);
 long starts=0,regs=0,over=0,traps=0,mxs=0;map<int,int> rounds;
 while(regs<NR){int n=1+g()%3;St s0;s0.X=V{};s0.e.resize(n);for(V&v:s0.e){v[0]=int(g()%3)-1;for(int i=1;i<4;i++)v[i]=int(g()%3)-1;}s0.r.assign(nz,0);int t=1+g()%3;while(t--)s0.r[g()%nz]++;
  UC=1+g()%15;if(!good(s0))continue;W=ss(s0.e,(1<<n)-1)+zs(s0.r);m=W+V{UC&1,UC>>1&1,UC>>2&1,UC>>3&1};
  vector<V> box,mp;for(int d=-XD;d<=XD+W[0];d++)for(int x=-B;x<=B;x++)for(int y=-B;y<=B;y++)for(int z=-B;z<=B;z++){V p{d,x,y,z};box.push_back(p);if(!cls(p-m))mp.push_back(p);}
  auto misses=[&](const Reg&r){for(V p:mp)if(r.has(p))return false;return true;};
  Reg r;for(int K=0;K<1<<n;K++)for(int c=0;c<1<<nz;c++){V p=ss(s0.e,K);for(int i=0;i<nz;i++)if(c>>i&1)p=p+s0.r[i]*Zb[i];r.add(p);}
  if(!misses(r))continue;
  vector<pair<double,V>> o;for(V p:box){double q=0;for(int i=0;i<4;i++)q+=abs(p[i]-W[i]/2.0);o.push_back({q*(0.3+(g()%1000)/1000.0),p});}sort(o.begin(),o.end());
  for(auto&q:o){if(r.has(q.second))continue;Reg t2=r;t2.add(q.second);if(misses(t2))r=t2;}
  regs++;vector<V> P;set<V> in;for(V p:box)if(r.has(p)){P.push_back(p);in.insert(p);}
  vector<St> st;bool ov=false;
  for(V X:P){vector<int> rr(nz,0);function<void(int)> rec=[&](int i){if(ov)return;if(i==nz){V z=zs(rr),t=W-3*X-z;if(!in.count(X+t+z)||!in.count(X+z)||!in.count(X+t))return;
     auto push=[&](vector<V> e){int n=e.size();for(int K=1;K<1<<n;K++){V p=X+ss(e,K);if(!in.count(p)||!in.count(p+z))return;}sort(e.begin(),e.end());St s{X,e,rr};if(good(s)){st.push_back(s);if(st.size()>CAP)ov=true;}};
     if(t==V{})return;push({t});vector<V> c;for(V p:P){V q=p-X;if(q==V{}||q==t)continue;if(in.count(X+t-q)&&in.count(X+q+z))c.push_back(q);}sort(c.begin(),c.end());
     for(size_t i=0;i<c.size()&&!ov;i++){V q=t-c[i];if(!(q<c[i]))push({c[i],q});for(size_t j=i+1;j<c.size()&&!ov;j++){if(!in.count(X+c[i]+c[j]))continue;V u=q-c[j];if(c[j]<u)push({c[i],c[j],u});}}
     return;}
    for(rr[i]=0;;rr[i]++){if(!in.count(X+zs(rr)))break;rec(i+1);if(ov)break;}rr[i]=0;};rec(0);if(ov)break;}
  if(ov){over++;continue;}assert(!st.empty());starts+=st.size();mxs=max(mxs,(long)st.size());int it=0;bool stage=false;
  // prover moves: collection J, q copies, shift v.  adversary: a,b copies inserted in the doubled and single part.
  while(!st.empty()){it++;unordered_set<vector<int>,Hh> ks;for(auto&s:st){int n=s.e.size();for(int J=0;J+1<1<<n;J++){vector<V> q;for(int i=0;i<n;i++)if(J>>i&1)q.push_back(s.e[i]);ks.insert(key(s.X,s.r,q));}}
   vector<vector<int>> as;{vector<int> a(nz,0);function<void(int,int)> f=[&](int i,int l){if(i==nz){as.push_back(a);return;}for(a[i]=0;a[i]<=l;a[i]++)f(i+1,l-a[i]);a[i]=0;};f(0,3);}
   vector<St> nx;for(auto&s:st){int n=s.e.size();bool ok=true;
    for(int J=1;J<1<<n&&ok;J++){vector<V> rest;for(int i=0;i<n;i++)if(!(J>>i&1))rest.push_back(s.e[i]);
     for(int E=0;E<1<<nz&&ok;E++){bool can=true;V q=ss(s.e,J);for(int i=0;i<nz;i++)if(E>>i&1){if(!s.r[i])can=false;q=q+Zb[i];}if(!can)continue;
      if(!cls(q)){V h;for(int i=0;i<4;i++)h[i]=q[i]/2;bool f=false;for(auto&a:as){vector<int> r2=s.r;for(int i=0;i<nz;i++)r2[i]+=2*a[i]-(E>>i&1);if(ks.count(key(s.X+h-zs(a),r2,rest))){f=true;break;}}if(!f)ok=false;}
      if(ok&&stage&&full){ // reallocations with these copies on the single side
       Reg c;for(int K=J;;K=(K-1)&J){V p=ss(s.e,K);for(int F=E;;F=(F-1)&E){V w=p;for(int i=0;i<nz;i++)if(F>>i&1)w=w+Zb[i];c.add(w);}if(!K)break;}
       auto inc=[&](V v){if(v[0]<c.lo||v[0]>c.hi)return false;for(int f=0;f<14;f++){int t=NF[f][0]*v[1]+NF[f][1]*v[2]+NF[f][2]*v[3];for(int l=-LM;l<=LM;l++)if(allowed[f][l+LM]&&l*v[0]+t<c.M[f][l+LM])return false;}return true;};
       for(V p:P){V v=p-s.X;if(v==V{}||!inc(v)||!inc(q-2*v))continue;bool f=false;for(auto&a:as){for(auto&b:as){vector<int> r2=s.r;for(int i=0;i<nz;i++)r2[i]+=2*a[i]+b[i]-(E>>i&1);if(ks.count(key(s.X+v-zs(a),r2,rest))){f=true;break;}}if(f)break;}if(!f){ok=false;break;}}}
     }}
    if(ok)nx.push_back(s);}
   bool same=nx.size()==st.size();st.swap(nx);if(same){if(!full||stage)break;stage=true;}}
  rounds[it]++;if(!st.empty()){traps++;if(traps<=1){printf("TRAP seed %d s %d W %d %d %d %d class %d pts %zu states %zu\n",seed,S_,W[0],W[1],W[2],W[3],UC,P.size(),st.size());for(size_t i=0;i<st.size()&&i<3;i++){auto&q=st[i];printf("  X %d %d %d %d e",q.X[0],q.X[1],q.X[2],q.X[3]);for(V v:q.e)printf(" (%d;%d,%d,%d)",v[0],v[1],v[2],v[3]);printf(" r");for(int x:q.r)printf(" %d",x);puts("");}fflush(stdout);}}}
 printf("seed %d s %d regions %ld over %ld states %ld maxstates %ld traps %ld rounds",seed,S_,regs,over,starts,mxs,traps);for(auto&k:rounds)printf(" %d:%d",k.first,k.second);puts("");}
