// Exact enumeration of ALL vertices of matroid split polytopes D^N_e(p) and test against another polytope.
// All arithmetic in int64.  p = P/D with integer P.  Vertex coordinates x1 = D t q1, x0 = D(1-t) q0 are integers
// (polymatroid intersection integrality).
#include <bits/stdc++.h>
using namespace std; typedef long long ll; typedef vector<int> vi;
static inline int pc(unsigned x){return __builtin_popcount(x);}
struct Mat{ int n,r; vector<int> B; vector<signed char> R; vector<int> F; // F = connected flats
  void init(int n_,vector<int> B_){ n=n_;B=B_; r=pc(B[0]); R.assign(1<<n,0); for(int S=0;S<(1<<n);S++){int m=0;for(int b:B)m=max(m,pc(S&b));R[S]=m;}
    F.clear(); for(int S=1;S<(1<<n)-1;S++){ bool ok=true; for(int f=0;f<n&&ok;f++) if(!(S>>f&1)&&R[S|1<<f]==R[S]) ok=false; if(!ok)continue;
      for(int A=(S-1)&S;A&&ok;A=(A-1)&S) if(R[A]+R[S^A]==R[S]) ok=false; if(ok)F.push_back(S);} } };
struct Poly{ // extra polytope: list of (S,b): x(S)<=b
  vector<pair<int,int>> C; };
struct Vtx{ array<ll,16> x1; };
struct Split{ const Mat*N; int n,e; ll P[16],D,T1,T0; int m; int Ep; vector<int> el; int M; vector<ll> f1,f0; vector<int> ful;
  void init(const Mat&Nn,const ll*p,ll D_,int e_){ N=&Nn;n=Nn.n;e=e_;D=D_;for(int i=0;i<n;i++)P[i]=p[i];T1=P[e];T0=D-T1; el.clear();for(int i=0;i<n;i++)if(i!=e)el.push_back(i);m=n-1;M=1<<m;
    f1.assign(M,0);f0.assign(M,0);ful.assign(M,0); for(int s=0;s<M;s++){int S=0;for(int i=0;i<m;i++)if(s>>i&1)S|=1<<el[i]; ful[s]=S; f1[s]=T1*(N->R[S|1<<e]-N->R[1<<e]); f0[s]=T0*N->R[S];} }
  // x in local coords
  typedef array<ll,15> X;
  bool feasible(const X&x1){ vector<ll> s1(M,0); ll q=0; for(int i=0;i<m;i++)q+=x1[i]; if(q!=f1[M-1])return false; for(int s=1;s<M;s++){int i=__builtin_ctz(s);s1[s]=s1[s&(s-1)]+x1[i]; ll ps=0; for(int j=0;j<m;j++)if(s>>j&1)ps+=P[el[j]]; if(s1[s]>f1[s]||ps-s1[s]>f0[s])return false;} return true;}
  vector<ll> sp; void prep(){sp.assign(M,0);for(int s=1;s<M;s++)sp[s]=sp[s&(s-1)]+P[el[__builtin_ctz(s)]];}
  void deps(const X&x1,vector<ll>&s1,int*d1,int*d0){ s1.assign(M,0); for(int i=0;i<m;i++)d1[i]=d0[i]=M-1; for(int s=1;s<M;s++){s1[s]=s1[s&(s-1)]+x1[__builtin_ctz(s)]; if(s1[s]==f1[s])for(int q=s;q;q&=q-1)d1[__builtin_ctz(q)]&=s; if(sp[s]-s1[s]==f0[s])for(int q=s;q;q&=q-1)d0[__builtin_ctz(q)]&=s;} }
  // blocks (symmetric comps); returns true iff bipartite block graph is a forest
  bool isvertex(int*d1,int*d0,int*cyc=nullptr){ // comps
    int c1[15],c0[15]; for(int i=0;i<m;i++){c1[i]=i;for(int j=0;j<i;j++)if((d1[i]>>j&1)&&(d1[j]>>i&1)){c1[i]=c1[j];break;} c0[i]=i;for(int j=0;j<i;j++)if((d0[i]>>j&1)&&(d0[j]>>i&1)){c0[i]=c0[j];break;}}
    int par[30];for(int i=0;i<30;i++)par[i]=i; function<int(int)> F=[&](int a){while(par[a]!=a)a=par[a];return a;};
    vector<vector<pair<int,int>>> adj(30); for(int i=0;i<m;i++){int a=F(c1[i]),b=F(15+c0[i]); if(a==b){ if(cyc){ // path from c1[i] to 15+c0[i] in the forest
            vector<int> pe(30,-1),pv(30,-1); vector<int> st={c1[i]}; vector<char> seen(30,0); seen[c1[i]]=1; while(!st.empty()){int u=st.back();st.pop_back();for(auto&q:adj[u])if(!seen[q.first]){seen[q.first]=1;pe[q.first]=q.second;pv[q.first]=u;st.push_back(q.first);}}
            for(int j=0;j<m;j++)cyc[j]=0; int sgn=1; cyc[i]=1; int u=15+c0[i]; while(u!=c1[i]){sgn=-sgn;cyc[pe[u]]=sgn;u=pv[u];} }
          return false;} par[a]=b; adj[c1[i]].push_back({15+c0[i],i}); adj[15+c0[i]].push_back({c1[i],i}); }
    return true; }
  // max step along dir (local signs); returns num/den
  void maxstep(const vector<ll>&s1,const int*dl,ll&num,ll&den){ static thread_local vector<int> ds; ds.assign(M,0); num=-1;den=1; for(int s=1;s<M;s++){ds[s]=ds[s&(s-1)]+dl[__builtin_ctz(s)]; ll sl,dd; if(ds[s]>0){sl=f1[s]-s1[s];dd=ds[s];} else if(ds[s]<0){sl=f0[s]-(sp[s]-s1[s]);dd=-ds[s];} else continue; if(num<0||sl*den<num*dd){num=sl;den=dd;}} }
  // all vertices, starting from feasible x1. cap on count
  long run(X x1,vector<X>&out,size_t cap=200000){ out.clear(); vector<ll> s1; int d1[15],d0[15],cy[15]; for(int i=m;i<15;i++)x1[i]=0;
    // to a vertex.  steps may be fractional: scale is avoided by moving in the direction with exact divisibility, else floor (stay feasible integer)
    int guard=0; while(true){ deps(x1,s1,d1,d0); if(isvertex(d1,d0,cy))break; ll nu,de; maxstep(s1,cy,nu,de); ll st=nu/de; if(st==0){for(int i=0;i<m;i++)cy[i]=-cy[i];maxstep(s1,cy,nu,de);st=nu/de;} if(st==0||++guard>1000)return -1; for(int i=0;i<m;i++)x1[i]+=st*cy[i]; }
    set<X> seen; deque<X> q; seen.insert(x1);q.push_back(x1); 
    while(!q.empty()){ X v=q.front();q.pop_front();out.push_back(v); if(out.size()>=cap)return -2; deps(v,s1,d1,d0);
      // cycles: a -> b type1 iff a in d1[b], a!=b ; x0 loses b gains a' iff b in d0[a']
      unordered_set<ll> dirs; int path[15]; 
      // dfs over (a1,b1,a2,b2,...)
      function<void(int,int,int,int,int)> dfs=[&](int a1,int a,int A,int B,int used){ // currently at a, choose b
        for(int b=0;b<m;b++){ if(used>>b&1||!(d1[b]>>a&1))continue; int u2=used|1<<b,B2=B|1<<b; if(d0[a1]>>b&1)dirs.insert(((ll)A<<20)|B2);
          for(int c=a1+1;c<m;c++){ if(u2>>c&1||!(d0[c]>>b&1))continue; dfs(a1,c,A|1<<c,B2,u2|1<<c);} } };
      for(int a=0;a<m;a++)dfs(a,a,1<<a,0,1<<a);
      for(ll dd:dirs){ int A=dd>>20,B=dd&((1<<20)-1); int dl[15];for(int i=0;i<m;i++)dl[i]=(B>>i&1)-(A>>i&1); ll nu,de;maxstep(s1,dl,nu,de); if(nu<=0||nu%de)continue; ll st=nu/de; X w=v;for(int i=0;i<m;i++)w[i]+=st*dl[i]; if(seen.count(w))continue; vector<ll> t1;int e1[15],e0[15];deps(w,t1,e1,e0); if(!isvertex(e1,e0))continue; seen.insert(w);q.push_back(w);} }
    return out.size(); }
  // violation of vertex w.r.t. constraint list C (x(S)<=b): max over both sides of (value-b) as double; exact sign
  double viol(const X&x1,const Poly&Q,bool&good){ good=true;double mx=-1e9; ll y1[16],y0[16]; for(int i=0;i<m;i++){y1[el[i]]=x1[i];y0[el[i]]=P[el[i]]-x1[i];} y1[e]=T1;y0[e]=0; for(auto&c:Q.C){ ll a=0,b=0;for(int s=c.first;s;s&=s-1){int j=__builtin_ctz(s);a+=y1[j];b+=y0[j];} if(a>T1*c.second||b>T0*c.second)good=false; mx=max(mx,max(double(a-T1*c.second)/T1,double(b-T0*c.second)/T0)); } return mx; }
};
