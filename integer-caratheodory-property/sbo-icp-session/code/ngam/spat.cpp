// Attack on Property S' (and kappa<=2) for one pair of matroids. usage: spat seconds seed K [T0 [pointfile]] < "n k1 B1.. k2 B2.." (several lines allowed: time per line)
// seconds = 0: only evaluate S' at the points of the point file (lines: tag pairindex k w0..). Points p = w/K, exact integers. Slacks of ALL inequalities of G* (x_e, 1-x_e, all subsets of both matroids).
// Stage 1: minimise the number of bases removable by Rule 1' (some f with f(v)=1 becomes tight first). Stage 2 (none left): minimise the
// number of odd pairs u,v with f(u)=f(v)=1 at level f(p), over all f. If that is 0, LC_f fails for all f, hence S' fails.
// At every improved stage-2 point S' itself is evaluated: T_f(p,mu) at mu=f(p), T(p,mu') at mu'=j*mu/24 (exact per level).
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
#include <map>
#include <array>
#include <set>
#include <string>
#include <cstring>
#include <cmath>
#include <random>
#include <chrono>
using namespace std; typedef long long ll; typedef unsigned U;
static int n; static vector<U> Q; static vector<vector<unsigned char>> H; /* H[v][g] */ static int N,G; static vector<vector<float>> I1,I2; static mt19937_64 rg;
static vector<int> rk(const vector<U>&B){ int M=1<<n; vector<char> ind(M,0); vector<U> st=B; for(U b:B) ind[b]=1; while(!st.empty()){ U b=st.back(); st.pop_back(); for(U x=b;x;x&=x-1){ U c=b^(x&-x); if(!ind[c]){ind[c]=1;st.push_back(c);} } }
  vector<int> r(M,0); for(int s=1;s<M;s++) if(ind[s]) r[s]=__builtin_popcount(s); else for(U x=s;x;x&=x-1) r[s]=max(r[s],r[s^(x&-x)]); return r; }
static const ll L=420;
struct TW{ bool holds,single; ll odd; };
// windows for bases E (indices), level m on scale where slacks are S (both already scaled); T = t*m*L in [0,mL]
static TW windows(const vector<int>&E,const vector<ll>&s,ll m,ll sc){ static vector<int> cr; cr.clear(); for(int g=0;g<G;g++) if(s[g]>0){ int mx=0; for(int v:E) mx=max(mx,(int)H[v][g]); if(mx*m>s[g]*sc) cr.push_back(g); }
  int c=cr.size(),K=E.size(); static vector<int> h; h.resize((size_t)K*c+1); static vector<ll> sl; sl.resize(c); for(int j=0;j<c;j++) sl[j]=s[cr[j]]*sc; vector<vector<int>> uniq; { set<vector<int>> z; for(int a=0;a<K;a++){ vector<int> r(c); for(int j=0;j<c;j++) r[j]=H[E[a]][cr[j]]; z.insert(r);} uniq.assign(z.begin(),z.end()); }
  K=uniq.size(); ll TM=m*L; vector<pair<ll,ll>> iv; ll odd=-1; bool single=false; long cnt=0;
  for(int a=0;a<K;a++) for(int b=0;b<=a;b++){ const int*u=uniq[a].data(),*v=uniq[b].data(); ll lo=0,hi=TM; bool lo1=false,hi1=false,ok=true; for(int j=0;j<c;j++){ int d=u[j]-v[j]; if(!d){ if(u[j]*m>sl[j]){ok=false;break;} continue; } ll q=(sl[j]-m*v[j])*L/d; // exact since |d|<=7
        if(d>0){ if(q<hi){hi=q;hi1=d==1;} else if(q==hi&&d==1) hi1=true; } else { if(q>lo){lo=q;lo1=d==-1;} else if(q==lo&&d==-1) lo1=true; } if(lo>hi){ok=false;break;} }
      if(!ok) continue; iv.push_back({lo,hi}); iv.push_back({TM-hi,TM-lo}); if(lo==0||hi==TM) single=true; auto od=[&](ll t){ if(t>0&&t<TM){ cnt++; odd=max(odd,min(t,TM-t)); } }; if(lo1) od(lo); if(hi1&&hi!=lo) od(hi); else if(hi1&&!lo1) od(hi); }
  TW r; r.single=single; r.odd=cnt; if(odd<0&&!single){ r.holds=false; return r; } ll cur=max(odd,(ll)0); sort(iv.begin(),iv.end()); if(odd<0){ /* need 0 in W */ } for(auto&i:iv){ if(i.first>cur) break; cur=max(cur,i.second); } r.holds=2*cur>=TM; return r; }
static bool face(int v,const vector<ll>&s){ for(int g=0;g<G;g++) if(!s[g]&&H[v][g]) return false; return true; }
static long options(const vector<ll>&s,ll K){ // odd pairs over all f, only f with s_f<K
  vector<int> F; for(int v=0;v<N;v++) if(face(v,s)) F.push_back(v); long c=0; set<vector<int>> done; for(int f=0;f<G;f++) if(s[f]>0&&s[f]<K){ vector<int> E; for(int v:F) if(H[v][f]==1) E.push_back(v); if(E.empty()) continue; vector<int> key=E; key.push_back(-(int)s[f]); if(!done.insert(key).second) continue; TW t=windows(E,s,s[f],1); c+=t.odd+(t.single?1000:0); if(c>200000) break; } return c; }
// S': returns 1 ok, 0 fails ; info
static int Sprime(const vector<ll>&s,ll K,string&info){ vector<int> F; for(int v=0;v<N;v++) if(face(v,s)) F.push_back(v); if(F.size()<2) return 1; set<ll> lev; for(int g=0;g<G;g++) if(s[g]>0&&s[g]<K) lev.insert(s[g]); int ix=0; for(ll m:lev){ ix++; if(!windows(F,s,m,1).holds){ info="T fails at level "+to_string(m)+"/"+to_string(K); return 0; }
    for(int f=0;f<G;f++) if(s[f]==m){ vector<int> E; for(int v:F) if(H[v][f]==1) E.push_back(v); if(E.empty()) continue; TW t=windows(E,s,m,1); if(t.holds){ for(int j=1;j<24;j++) if(!windows(F,s,m*j,24).holds){ info="T fails at lower level "+to_string(m*j)+"/"+to_string(24*K); return 0; } info="ok at level #"+to_string(ix)+" "+to_string(m)+"/"+to_string(K); return 1; } } } info="no f"; return 0; }
static int R1; static double J1(const vector<ll>&s){ static vector<float> sf; sf.resize(G); for(int g=0;g<G;g++) sf[g]=s[g]>0?(float)s[g]:1e-3f; double J=0; R1=0; for(int v=0;v<N;v++){ const float*a=I1[v].data(),*b=I2[v].data(); float x=1e18f,y=1e18f; const float*z=sf.data(); for(int g=0;g<G;g++){ float t=z[g]*a[g],w=z[g]*b[g]; x=t<x?t:x; y=w<y?w:y; } if(min(x,y)<.4f) continue; /* outside the minimal face */ double r=x/y; if(r<=1+1e-6){ R1++; J+=1+3*(1-r); } else J+=.3*exp(-8*(r-1)); } return J; }
int main(int c,char**v){ double TT=atof(v[1]); rg.seed(atoll(v[2])); ll K=atoll(v[3]),K0=K; const char*PF=c>5?v[5]:0; bool EV=TT<=0; double T0=c>4?atof(v[4]):.15; int k,line=0; setvbuf(stdout,0,_IOLBF,0); auto R=[&](int m){ return (int)(rg()%m); }; auto Un=[&](){ return (rg()>>11)*0x1p-53; };
 while(scanf("%d %d",&n,&k)==2){ vector<U> A(k); for(auto&b:A) if(scanf("%u",&b)!=1) return 1; if(scanf("%d",&k)!=1) return 1; vector<U> B(k); for(auto&b:B) if(scanf("%u",&b)!=1) return 1; { set<U> z(A.begin(),A.end()); Q.clear(); for(U b:B) if(z.count(b)) Q.push_back(b); }
  N=Q.size(); vector<int> r1=rk(A),r2=rk(B); map<vector<unsigned char>,array<int,3>> hs; /* slack = a*K + c*w(S) */ vector<unsigned char> h(N); auto add=[&](int a,int co,U S){ if(*max_element(h.begin(),h.end())>0) hs.insert({h,{a,co,(int)S}}); }; for(int e=0;e<n;e++){ for(int i=0;i<N;i++) h[i]=Q[i]>>e&1; add(0,1,1u<<e); for(auto&x:h) x=1-x; add(1,-1,1u<<e); } for(int t=0;t<2;t++) for(U S=1;S<(1u<<n);S++){ auto&r=t?r2:r1; for(int i=0;i<N;i++) h[i]=r[S]-__builtin_popcount(S&Q[i]); add(r[S],-1,S); }
  G=hs.size(); H.assign(N,vector<unsigned char>(G)); I1.assign(N,vector<float>(G,1e9f)); I2=I1; int g=0; vector<array<int,3>> def; for(auto&y:hs){ auto&x=y.first; def.push_back(y.second); for(int i=0;i<N;i++){ H[i][g]=x[i]; if(x[i]==1) I1[i][g]=1; else if(x[i]>1) I2[i][g]=1.f/x[i]; } g++; }
  vector<ll> w(n),s(G); auto slack=[&](){ for(int g=0;g<G;g++){ ll t=0; for(int x=0;x<n;x++) if(def[g][2]>>x&1) t+=w[x]; s[g]=def[g][0]*K+def[g][1]*t; if(s[g]<0) return false; } return true; };
  auto rnd=[&](){ K=K0; fill(w.begin(),w.end(),0); int m=2+R(40); vector<int> z(m); for(int&x:z) x=R(N); for(int i=0;i<K;i++){ U b=Q[z[R(m)]]; for(int x=0;x<n;x++) w[x]+=b>>x&1; } if(!slack()) abort(); };
  vector<vector<ll>> P; if(PF){ FILE*f=fopen(PF,"r"); int l; ll kk; char tag[8]; while(fscanf(f,"%7s %d %lld",tag,&l,&kk)==3){ vector<ll> q(n+64); vector<ll> z; ll x; int ch; while((ch=fgetc(f))!='\n'&&ch!=EOF){ ungetc(ch,f); if(fscanf(f,"%lld",&x)==1) z.push_back(x); while((ch=fgetc(f))==' '); ungetc(ch,f); } if(l==line){ z.push_back(kk); P.push_back(z);} } fclose(f); }
  auto start=[&](){ if(P.empty()){ rnd(); return; } auto&z=P[R(P.size())]; ll q=max((ll)1,K0/z[n]); K=z[n]*q; for(int x=0;x<n;x++) w[x]=z[x]*q; if(!slack()){ printf("bad start point\n"); exit(1);} };
  long opt=0; auto energy=[&](){ double j=J1(s); if(R1>0) return 12+log(1+j); opt=options(s,K); return opt==0?-5.:min(11.9,log(1.+opt)); };
  auto pr=[&](const char*t,double e){ string inf; int ok=Sprime(s,K,inf); printf("%s line %d E %.3f rule1' %d odd %ld S' %d %s | %lld",t,line,e,R1,opt,ok,inf.c_str(),K); for(ll x:w) printf(" %lld",x); puts(""); if(!ok) printf("*** S' FAILS line %d\n",line); return ok; };
  if(EV){ long tot=0,bl=0,bad=0; for(auto&z:P){ K=z[n]; for(int x=0;x<n;x++) w[x]=z[x]; if(!slack()){ printf("point outside Q\n"); continue; } if(K>200000000000LL) { printf("skipped, K large\n"); continue; } J1(s); tot++; if(!R1) bl++; string inf; if(!Sprime(s,K,inf)){ bad++; opt=options(s,K); pr("eval",0); } } printf("EVAL line %d points %ld without-Rule1'-base %ld S'-fail %ld\n",line,tot,bl,bad); line++; continue; }
  auto t0=chrono::steady_clock::now(); auto el=[&](){ return chrono::duration<double>(chrono::steady_clock::now()-t0).count(); }; start(); double e=energy(),best=e; long st=0,blk=0,s2=0,sp=0; double tr=el(); int fails=0;
  while(el()<TT&&fails<3){ st++; double T=T0*max(.05,1-(el()-tr)/(TT/4+1e-9)); if(el()-tr>TT/4){ start(); e=energy(); tr=el(); if(e<best){ best=e; if(e<12){ sp++; if(!pr("best",e)) fails++; } } continue; }
    vector<ll> s0=s,w0=w; int q=1+R(3); bool ok=true; for(int i=0;i<q;i++){ int a=R(N),b=R(N); ll d=max((ll)1,(ll)(K*.15*pow(2.,-Un()*8))); for(int g=0;g<G;g++) s[g]+=d*((int)H[b][g]-(int)H[a][g]); for(int x=0;x<n;x++) w[x]+=d*((int)(Q[b]>>x&1)-(int)(Q[a]>>x&1)); } for(int g=0;g<G;g++) if(s[g]<0){ ok=false; break; }
    if(!ok){ s=s0; w=w0; continue; } double f=energy(); if(f<12) blk++; if(f<=e||Un()<exp((e-f)/T)){ e=f; if(f<best-1e-3){ best=f; if(f<12){ sp++; if(!pr("best",f)) fails++; } } else if(f<12&&++s2%20==0){ string inf; sp++; if(!Sprime(s,K,inf)){ pr("smp",f); fails++; } } } else { s=s0; w=w0; } }
  printf("END line %d n %d N %d G %d steps %ld blocked-evals %ld S'-tests %ld best %.3f\n",line,n,N,G,st,blk,sp,best); line++; } }
