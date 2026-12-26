// Joint annealing of (M1,M2,p) against the peeling rules (floating point search; hits are re-verified exactly elsewhere).
// usage: ann seed seconds fixM2(0/1) mode < one line "n k1 B1.. k2 B2.."   mode 1: only Rule 1' margin; 2: Rule 1' and Rule 2
#include <vector>
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <random>
#include <algorithm>
#include <chrono>
#include <set>
#include <string>
using namespace std; typedef vector<double> vd; mt19937_64 rng; static int pc(unsigned x){return __builtin_popcount(x);} static double U(){return (rng()>>11)*0x1p-53;}
int n,r; 
struct Mat{ vector<char> b; vector<int> L; vector<signed char> rk; vector<pair<int,int>> F; vector<int> tv; };
void fin(Mat&M){ int N=1<<n; M.rk.assign(N,0); vector<char> ind(N,0); for(int S:M.L) ind[S]=1; for(int S=N-1;S>=0;S--) if(ind[S]) for(int x=0;x<n;x++) if(S>>x&1) ind[S^(1<<x)]=1; for(int S=1;S<N;S++){ if(ind[S]) M.rk[S]=pc(S); else { int m=0; for(int x=0;x<n;x++) if(S>>x&1) m=max(m,(int)M.rk[S^(1<<x)]); M.rk[S]=m; } }
  M.F.clear(); for(int S=1;S<N;S++){ int q=M.rk[S]; if(q>=r||q<1) continue; bool ok=true; for(int x=0;x<n&&ok;x++){ if(S>>x&1){ if(q>1&&M.rk[S^(1<<x)]<q) ok=false; } else if(M.rk[S|1<<x]==q) ok=false; } if(ok) M.F.push_back({S,q}); } }
bool setb(Mat&M,const vector<int>&L){ M.L=L; sort(M.L.begin(),M.L.end()); M.b.assign(1<<n,0); for(int x:M.L) M.b[x]=1; fin(M); return true; }
bool ismat(const Mat&M){ for(int A:M.L) for(int B:M.L){ int D=A&~B,E=B&~A; for(int x=0;x<n;x++) if(D>>x&1){ bool ok=false; for(int y=0;y<n&&!ok;y++) if(E>>y&1) ok=M.b[(A^(1<<x))|1<<y]; if(!ok) return false; } } return true; }
static bool sgam(const Mat&M,int rr){ int N=1<<n; vector<int> fl; for(int S=0;S<N;S++){ bool c=true; for(int x=0;x<n&&c;x++) if(!(S>>x&1)&&M.rk[S|1<<x]==M.rk[S]) c=false; if(c) fl.push_back(S);} vector<int> ord(N); for(int i=0;i<N;i++) ord[i]=i; stable_sort(ord.begin(),ord.end(),[](int a,int b){return pc(a)<pc(b);}); vector<int> al(N,0); for(int S:ord){ int v=pc(S)-M.rk[S]; for(int F:fl) if(F!=S&&!(F&~S)) v-=al[F]; al[S]=v; if(v<0) return false; } return true; }
struct Sb{ const Mat*M; int A,B; int d[16],c[16],k; int X[4096],Y[4096]; bool rec(int i,int used,int cnt){ if(i==k) return true; for(int j=0;j<k;j++) if(!(used>>j&1)){ bool ok=true; for(int s=0;s<cnt&&ok;s++){ int x=X[s]|1<<d[i],y=Y[s]|1<<c[j]; if(!M->b[(A&~x)|y]||!M->b[(B&~y)|x]) ok=false; else { X[cnt+s]=x; Y[cnt+s]=y; } } if(ok&&rec(i+1,used|1<<j,2*cnt)) return true; } return false; } };
bool sbo(const Mat&M){ static Sb S; S.M=&M; for(size_t i=0;i<M.L.size();i++) for(size_t j=0;j<i;j++){ S.A=M.L[i];S.B=M.L[j]; int D=S.A&~S.B,E=S.B&~S.A; if(pc(D)<3) continue; S.k=0; for(int x=0;x<n;x++) if(D>>x&1) S.d[S.k++]=x; int q=0; for(int x=0;x<n;x++) if(E>>x&1) S.c[q++]=x; S.X[0]=S.Y[0]=0; if(!S.rec(0,0,1)) return false; } return true; }
static bool gamm(const Mat&M){ if(sgam(M,r)) return true; Mat D; vector<int> L; for(int S:M.L) L.push_back(((1<<n)-1)^S); int R0=r; r=n-r; setb(D,L); bool g=sgam(D,r); r=R0; return g; }
bool tset(Mat&W){ int N=1<<n; static vector<char> c,d; c.assign(N,0); c[0]=1; for(int A:W.tv){ d.assign(N,0); for(int S=0;S<N;S++) if(c[S]) for(int x=A&~S;x;x&=x-1) d[S|(x&-x)]=1; c.swap(d);} vector<int> L; for(int S=0;S<N;S++) if(c[S]) L.push_back(S); if(L.empty()) return false; setb(W,L); return true; }
bool move(const Mat&M,Mat&W,string&nm){ if(M.tv.size()){ W.tv=M.tv; int k=1+(rng()%3==0)+(rng()%6==0); if(rng()%5==0){ int a=rng()%n,b=rng()%n; for(int&A:W.tv){ int x=A>>a&1,y=A>>b&1; if(x!=y) A^=(1<<a)|(1<<b);} } else if(rng()%8==0) W.tv[rng()%r]=W.tv[rng()%r]; else while(k--) W.tv[rng()%r]^=1<<(rng()%n); nm="tr"; if(W.tv==M.tv) return false; return tset(W); } double u=U(); int full=(1<<n)-1; vector<int> L; if(u<.35){ int a=rng()%n,b=rng()%n; if(a==b) return false; for(int S:M.L){ int x=S>>a&1,y=S>>b&1; if(x!=y) S^=(1<<a)|(1<<b); L.push_back(S);} if([&]{auto z=L;sort(z.begin(),z.end());return z==M.L;}()) return false; setb(W,L); nm="tr"; return true; }
  bool du=rng()&1; Mat D; if(du){ for(int S:M.L) L.push_back(full^S); r=n-r; setb(D,L); } else D=M; L.clear(); bool ok=false;
  if(u<.6){ // replace e by a principal extension
    int e=rng()%n; vector<int> K; for(int S:D.L) if(!(S>>e&1)) K.push_back(S); if(K.size()){ // flats of D\e
      vector<int> fl; for(int S=1;S<=full;S++) if(!(S>>e&1)&&D.rk[S]>0){ bool c=true; for(int x=0;x<n&&c;x++) if(x!=e&&!(S>>x&1)&&D.rk[S|1<<x]==D.rk[S]) c=false; if(c) fl.push_back(S);} int F=fl[rng()%fl.size()]; if(U()<.5){ for(int t=0;t<6;t++){ int G=fl[rng()%fl.size()]; if(pc(G)>D.rk[G]){F=G;break;} } } set<int> A(K.begin(),K.end()); for(int S:K) for(int x=0;x<n;x++) if(S>>x&1&&F>>x&1) A.insert((S^(1<<x))|1<<e); L.assign(A.begin(),A.end()); ok=L!=D.L; nm="ext"; } }
  else if(u<.75){ vector<int> ch; for(auto&f:D.F) if(f.second==r-1&&pc(f.first)==r){ bool c=true; for(int x=0;x<n&&c;x++) if(f.first>>x&1&&D.rk[f.first^(1<<x)]!=r-1) c=false; if(c) ch.push_back(f.first);} if(ch.size()){ L=D.L; L.push_back(ch[rng()%ch.size()]); ok=true; nm="rlx"; } }
  else { vector<int> c; for(int S:D.L){ bool g=true; for(int x=0;x<n&&g;x++) if(S>>x&1) for(int y=0;y<n&&g;y++) if(!(S>>y&1)&&!D.b[(S^(1<<x))|1<<y]) g=false; if(g) c.push_back(S);} if(c.size()){ int S=c[rng()%c.size()]; for(int T:D.L) if(T!=S) L.push_back(T); ok=true; nm="tgt"; } }
  if(du){ r=n-r; for(int&S:L) S=full^S; nm+="*"; } if(!ok) return false; setb(W,L); return true; }
struct Sys{ vector<vd> O; vd c; void proj(vd&q)const{ vd d(n,0); for(auto&o:O){ double t=0; for(int x=0;x<n;x++) t+=(q[x]-c[x])*o[x]; for(int x=0;x<n;x++) d[x]+=t*o[x]; } for(int x=0;x<n;x++) q[x]=max(0.,c[x]+d[x]); } vector<int> Q; vector<vector<signed char>> h; vector<char> z; vector<int> S; vector<int> q; int nx; int ncl; };
bool mk(const Mat&A,const Mat&B,Sys&Y){ for(auto*M:{&A,&B}) for(int x=0;x<n;x++) if(!M->rk[1<<x]) return false; Y.Q.clear(); for(int S:A.L) if(B.b[S]) Y.Q.push_back(S); if((int)Y.Q.size()<4) return false; Y.O.clear(); Y.c.assign(n,0); for(int x=0;x<n;x++) Y.c[x]=Y.Q[0]>>x&1; for(int S:Y.Q){ vd d(n); for(int x=0;x<n;x++) d[x]=(S>>x&1)-Y.c[x]; for(int rep=0;rep<2;rep++) for(auto&o:Y.O){ double t=0; for(int x=0;x<n;x++) t+=d[x]*o[x]; for(int x=0;x<n;x++) d[x]-=t*o[x]; } double z=0; for(double t:d) z+=t*t; if(z>1e-9){ z=sqrt(z); for(double&t:d) t/=z; Y.O.push_back(d);} } Y.S.clear();Y.q.clear(); for(int i=0;i<n;i++){Y.S.push_back(1<<i);Y.q.push_back(0);} vector<pair<int,int>> F; for(auto&f:A.F) F.push_back(f); for(auto&f:B.F) F.push_back(f); for(int p=0;p<2;p++) { for(auto&f:F) if((f.second==1)==(p==0)){ bool dup=false; for(size_t i=n;i<Y.S.size();i++) if(Y.S[i]==f.first){dup=true; if(f.second<Y.q[i]) Y.q[i]=f.second;} if(!dup){Y.S.push_back(f.first);Y.q.push_back(f.second);} } if(!p) Y.ncl=Y.S.size(); }
  Y.h.assign(Y.Q.size(),vector<signed char>(Y.S.size())); for(size_t j=0;j<Y.Q.size();j++) for(size_t i=0;i<Y.S.size();i++) Y.h[j][i]= (int)i<n? (Y.Q[j]>>i&1) : Y.q[i]-pc(Y.Q[j]&Y.S[i]); Y.z.assign(Y.S.size(),1); for(auto&h:Y.h) for(size_t i=0;i<h.size();i++) if(h[i]) Y.z[i]=0; return true; }
double T1,V2,AA; 
double eval(const Sys&Y,const vd&p,int mode){ int I=Y.S.size(); static vd s; s.assign(I,0); for(int i=0;i<I;i++){ double t=0; for(int x=0;x<n;x++) if(Y.S[i]>>x&1) t+=p[x]; s[i]= i<n? t: Y.q[i]-t; }
  double ms=1e9; for(int i=0;i<I;i++) if(!Y.z[i]) ms=min(ms,s[i]); if(ms<(mode==5?.001:.02)){ T1=0;V2=-9; return -60+ms*10; } 
  if(mode==12){ static double TT=atof(getenv("TT")); double best2=0; int N=Y.h.size(); static vector<double> is; is.assign(I,0); static vector<int> R; R.clear(); for(int i=0;i<I;i++) if(!Y.z[i]&&s[i]<ms*3.0001) {R.push_back(i);is[i]=1/s[i];} 
    static vector<float> H; int m=R.size(); H.resize((size_t)N*m); vector<double> ls(N); for(int a=0;a<N;a++){ float mx=0; for(int k=0;k<m;k++){ float q=Y.h[a][R[k]]*is[R[k]]; H[a*m+k]=q; mx=max(mx,q);} ls[a]=mx; }
    double bmin=1e9; double lo=min(TT,1-TT); vector<int> o(N); for(int a=0;a<N;a++) o[a]=a; sort(o.begin(),o.end(),[&](int a,int b){return ls[a]<ls[b];});
    for(int x=0;x<N;x++){ int a=o[x]; if(lo*ls[a]>=bmin) break; for(int y=0;y<N;y++){ int b=o[y]; if((1-TT)*ls[b]>=bmin) break; if(TT*ls[a]>=bmin) break; float mx=0; const float*A=&H[a*m],*B=&H[b*m]; float t=TT,u=1-TT; for(int k=0;k<m;k++) mx=max(mx,t*A[k]+u*B[k]); if(mx<bmin) bmin=mx; } }
    double J=1/bmin/ms; AA=J; T1=J; V2=ms; return 10-J; }
  
  // mode 13: level rule.  m0 = theta*ms ; V1 = min_v max_h (m0 h(v)-h(p))/m0 ; V = min over (u,v,g), g(u)=g(v)+1, g(v)>=1, lam=g(p)-m0 g(v) in [0,m0], of max_h (lam h(u)+(m0-lam)h(v)-h(p))/m0
  if(mode==13){ int N=Y.h.size(); static vector<int> R; double bestJ=-9,bt=0; static const double TH[]={1,.95,.9,.85,.8,.74,.68}; static int hmax[64]; 
    static vector<double> H,sR; 
    for(double th:TH){ double m0=th*ms; R.clear(); for(int i=0;i<I;i++) if(!Y.z[i]&&s[i]<m0*(r-1)){ R.push_back(i);} int m=R.size(); H.resize((size_t)N*m+1); sR.assign(m,0); for(int k=0;k<m;k++) sR[k]=s[R[k]]/m0; for(int a=0;a<N;a++) for(int k=0;k<m;k++) H[a*m+k]=Y.h[a][R[k]];
      double V1=1e9,sm=0; for(int a=0;a<N;a++){ double mx=-1e9; for(int k=0;k<m;k++) mx=max(mx,H[a*m+k]-sR[k]); if(mx<V1) V1=mx; sm+=exp(-6*mx); }
      double J; if(V1<=1e-6) J=min(V1,0.)*.5-.15*log(sm)-1; else { double V=.6; double sv=0; for(int g=0;g<m;g++) for(int b=0;b<N;b++){ double hb=H[b*m+g]; if(hb<1) continue; double lam=sR[g]-hb; if(lam<=0||lam>=1) continue; for(int a=0;a<N;a++) if(H[a*m+g]==hb+1){ double mx=0; const double*A=&H[a*m],*B=&H[b*m]; for(int k=0;k<m;k++){ double q=lam*A[k]+(1-lam)*B[k]-sR[k]; if(q>mx){ mx=q; if(mx>=V+.15) break; } } if(mx<V+.15) sv+=exp(-20*mx); if(mx<V) V=mx; } }
        J= V>1e-6? 1+V+min(V1,.3)*.1 : -.05*log(sv+1e-9)+.1*min(V1,.2); if(J>.99&&V<=1e-6) J=.99; }
      if(J>bestJ){ bestJ=J; bt=th; } }
    AA=bt; T1=bestJ; V2=ms; return bestJ; }


  // mode 16 (LC_f) / 17 (LC, all bases): scale-free count objective. S = sum over singles 4*exp(-B*#violated) + sum over odd triples exp(-B*#violated); J=-log S (max -> failure when nothing has 0 violations)
  if(mode==16||mode==17){ static const double B=getenv("BB")?atof(getenv("BB")):1.6; static double ex[64]; static bool ini=false; if(!ini){ ini=true; for(int i=0;i<64;i++) ex[i]=exp(-B*i);} int N0=Y.h.size(); static vector<int> R; R.clear(); for(int i=0;i<I;i++) if(!Y.z[i]&&s[i]<ms*(r-1)+1e-9) R.push_back(i); int m=R.size(); static vector<double> H,sR; sR.assign(m,0); for(int k=0;k<m;k++) sR[k]=s[R[k]]/ms;
    double JJ=1e9; long z0=0,z1=0; for(int f=0;f<I;f++){ if(mode==16? (Y.z[f]||s[f]>ms*(1+1e-7)) : f>0) continue; H.clear(); int N=0; for(int a=0;a<N0;a++) if(mode==17||Y.h[a][f]==1){ N++; for(int k=0;k<m;k++) H.push_back(Y.h[a][R[k]]); }
      double S1=1e-12; long c0=0,c1=0; for(int a=0;a<N;a++){ int c=0; for(int k=0;k<m;k++) if(H[a*m+k]>1.5&&H[a*m+k]>sR[k]+1e-9) c++; if(!c) c0++; S1+=4*ex[min(c,63)]; }
      double S2=0; for(int g=0;g<m;g++) for(int b=0;b<N;b++){ double hb=H[b*m+g]; if(hb<1) continue; double lam=sR[g]-hb; if(lam<=1e-7||lam>=1-1e-7) continue; for(int a=0;a<N;a++) if(H[a*m+g]==hb+1){ int c=0; const double*A=&H[a*m],*Bb=&H[b*m]; for(int k=0;k<m;k++) if(k!=g&&(A[k]>1.5||Bb[k]>1.5)&&lam*A[k]+(1-lam)*Bb[k]>sR[k]+1e-9) if(++c>6) break; if(!c) c1++; S2+=ex[c]; } }
      double J=-log(S1*(c0?5:.2)/(N+1)+S2/(N+1)/(N+1)*4)-(ms<.24?(.24-ms)*50:0); if(!c0&&!c1) J+=100; if(J<JJ){ JJ=J; z0=c0;z1=c1; } }
    AA=1/ms; T1=z0; V2=z1; return JJ; }

  // mode 18: is t=TT in W(p,ms)?  J = min over pairs (both orders) max_h (t h(u)+(1-t)h(v)-s_h) (scale ms=1); J>0 <=> t not in W. mode 19: same with t minimised over TT list
  if(mode==18){ static double t=atof(getenv("TT")); static double MU=getenv("MU")?atof(getenv("MU")):0; double lv=MU>0?MU:ms; if(MU>0&&ms<MU) return -20+10*ms; int N=Y.h.size(); static vector<int> R; R.clear(); for(int i=0;i<I;i++) if(!Y.z[i]&&s[i]<lv*(r-1)+1e-9) R.push_back(i); int m=R.size(); static vector<double> H,sR,mu,mv; H.resize(N*m+1); sR.assign(m,0); for(int k=0;k<m;k++) sR[k]=s[R[k]]/lv; for(int a=0;a<N;a++) for(int k=0;k<m;k++) H[a*m+k]=Y.h[a][R[k]];
    double J=3; vector<pair<double,int>> o(N); for(int a=0;a<N;a++){ double x=-1; for(int k=0;k<m;k++) if(H[a*m+k]>0) x=max(x,(1-t)*H[a*m+k]-sR[k]); o[a]={x,a}; } sort(o.begin(),o.end()); double sv=0;
    for(auto&q:o){ if(q.first>J+.3) break; const double*B=&H[q.second*m]; for(int a=0;a<N;a++){ const double*A=&H[a*m]; double mx=-1; for(int k=0;k<m;k++) if(A[k]>1.5||B[k]>1.5){ double z=t*A[k]+(1-t)*B[k]-sR[k]; if(z>mx){ mx=z; if(mx>J+.3) break; } } if(mx<=J+.3) sv+=exp(-20*mx); if(mx<J) J=mx; } }
    AA=1/ms; T1=J; V2=ms; return J>1e-7? 1+J : -.05*log(sv+1e-9); }

  // mode 20: pairs with g(u)+g(v)<=ceil(s_g) for all g (hypothesis of Prop. E, N=2)
  if(mode==20){ int N=Y.h.size(); static vector<int> R; R.clear(); for(int i=0;i<I;i++) if(!Y.z[i]) R.push_back(i); int m=R.size(); static vector<int> H,cl; H.resize(N*m+1); cl.assign(m,0); for(int k=0;k<m;k++) cl[k]=(int)ceil(s[R[k]]/ms-1e-7); for(int a=0;a<N;a++) for(int k=0;k<m;k++) H[a*m+k]=Y.h[a][R[k]]; double S=0; long c0=0; for(int a=0;a<N;a++) for(int b=0;b<=a;b++){ int c=0; const int*A=&H[a*m],*B=&H[b*m]; for(int k=0;k<m;k++) if(A[k]+B[k]>cl[k]) if(++c>5) break; if(!c) c0++; S+=exp(-1.3*c); }
    AA=1/ms;T1=c0;V2=0; return -log(S/N/N)-(ms<.24?(.24-ms)*50:0)+(c0?0:100); }

  // mode 21: Rule 1' (single base, any amount): t_v = min_{h(v)=1}s_h / min_{h(v)>=2} s_h/h(v); applies iff t_v<=1
  if(mode==21){ int N=Y.h.size(); double S=0; long c0=0; double mn=9; for(auto&h:Y.h){ double a=9,b=9; for(int i=0;i<I;i++) if(h[i]){ if(h[i]==1) a=min(a,s[i]); else b=min(b,s[i]/h[i]); } double t=a/b; if(t<=1+1e-9) c0++; mn=min(mn,t); S+=t<=1+1e-9? 1+5*(1-t): .5*exp(-6*(t-1)); } AA=1/ms;T1=c0;V2=mn; return -log(S/N)-(ms<.2?(.2-ms)*50:0)-(N<16?(16-N)*.2:0)+(c0?0:100); }
  // mode 14: margin of LC_f at level ms (min over attaining f). J = min(single violation, odd triple violation); only h with max(h(u),h(v))>=2 can be violated. J>0 <=> LC_f fails for all f
  if(mode==14||mode==15){ int N0=Y.h.size(); double JJ=1e9; static vector<int> R; R.clear(); for(int i=0;i<I;i++) if(!Y.z[i]&&s[i]<ms*(r-1)+1e-9) R.push_back(i); int m=R.size(); static vector<double> H,sR; sR.assign(m,0); for(int k=0;k<m;k++) sR[k]=s[R[k]]/ms;
    for(int f=0;f<I;f++){ if(mode==14? (Y.z[f]||s[f]>ms*(1+1e-7)) : f>0) continue; H.clear(); int N=0; for(int a=0;a<N0;a++) if(mode==15||Y.h[a][f]==1){ N++; for(int k=0;k<m;k++) H.push_back(Y.h[a][R[k]]); }
      double J=2,sv=0; for(int a=0;a<N;a++){ double mx=-1; for(int k=0;k<m;k++) if(H[a*m+k]>1.5) mx=max(mx,H[a*m+k]-sR[k]); J=min(J,mx); if(mx<=0) sv+=1-mx; }
      if(sv>0) J=-1.05-.1*log(sv); else for(int g=0;g<m;g++) for(int b=0;b<N;b++){ double hb=H[b*m+g]; if(hb<1) continue; double lam=sR[g]-hb; if(lam<=1e-9||lam>=1-1e-9) continue; for(int a=0;a<N;a++) if(H[a*m+g]==hb+1){ double mx=-1; const double*A=&H[a*m],*B=&H[b*m]; for(int k=0;k<m;k++) if(k!=g&&(A[k]>1.5||B[k]>1.5)){ double q=lam*A[k]+(1-lam)*B[k]-sR[k]; if(q>mx){ mx=q; if(mx>=J) break; } } if(mx<J) J=mx; } }
      JJ=min(JJ,J); }
    AA=1/ms; T1=JJ; V2=ms; return JJ; }
  double best=1e9,b2=1e9,b3=1e9,sm=0,AA1=0,AA2=1; for(auto&h:Y.h){ double a=mode==5?( h[0]? .97*(1-(1-s[0])/2)/2 : .97*(1-s[0])/2 ):1e9,b=1e9; bool z=false; for(int i=0;i<I;i++) if(h[i]){ if(s[i]<1e-9){z=true;break;} if(h[i]==1) a=min(a,s[i]); else b=min(b,s[i]/h[i]); } if(z) continue; double t=b>1e8?0:a/b; if(mode==5) t=min(t,1.05); sm+=exp(-8*min(t,1.1)); if(t<=1) AA2=min(AA2,a); AA1=max(AA1,min(a,b)); if(t<best){b3=b2;b2=best;best=t;} else if(t<b2){b3=b2;b2=t;} else b3=min(b3,t); }
  T1=best; V2=-9; double o=min(best,1.05)-.125*log(sm); if(mode==5){ double m=1-s[0],pen=max(0.,m-.4)*40+max(0.,.15-m)*40; for(int i=1;i<Y.ncl;i++) if(!Y.z[i]) pen+=20*max(0.,m*1.001-s[i]); AA=m; return best>1+1e-6&&pen==0? 3+m: min(best,1.05)-.125*log(sm)-pen; } if(mode==11){ AA=0; if(best<=1+1e-7) return o; long cnt=0; static vector<int> R; for(size_t x=0;x<Y.h.size();x++) for(size_t y=0;y<x;y++){ auto&u=Y.h[x];auto&v=Y.h[y]; R.clear(); for(int i=0;i<I;i++) if(u[i]||v[i]) R.push_back(i);
      for(size_t i1=0;i1<R.size();i1++) for(size_t j1=0;j1<i1;j1++){ int i=R[i1],j=R[j1]; int D=u[i]*v[j]-u[j]*v[i]; if(D!=1&&D!=-1) continue; double l=(s[i]*v[j]-s[j]*v[i])*D,q=(u[i]*s[j]-u[j]*s[i])*D; if(l<-1e-9||q<-1e-9) continue; bool ok=true; for(int k:R) if(l*u[k]+q*v[k]-s[k]>1e-9){ ok=false; break; } if(ok) cnt++; } } AA=cnt; V2=cnt?-1:1; return 5-.2*log(1.+cnt); }
  if(mode==4){ AA=AA1; return best>1+1e-7? 3-AA1 : o; } if(mode!=3&&mode!=6&&mode!=7&&mode!=9&&(best<=1+1e-7||mode<2)) return o; AA=mode==6?best:AA2;
  double m=1e9; for(int i=0;i<Y.ncl;i++) if(s[i]>1e-9) m=min(m,s[i]); V2=1e9; for(int f=0;f<Y.ncl;f++) if(s[f]>1e-9&&s[f]<=m*(1+1e-9)){ vector<const vector<signed char>*> E; for(auto&h:Y.h) if(h[f]==1){ bool z=false; for(int i=0;i<I;i++) if(h[i]&&s[i]<1e-9) z=true; if(!z) E.push_back(&h);} 
    // relevant flats
    vector<int> R; for(int i=Y.ncl;i<I;i++) if(s[i]<Y.q[i]*m+1e-12) R.push_back(i);
    for(size_t a=0;a<E.size();a++) for(size_t b=0;b<=a;b++){ auto&u=*E[a];auto&v=*E[b]; double lo=0,hi=1,viol=-1e9; for(int i:R){ int c=u[i]-v[i]; double t=s[i]/m-v[i]; if(!c) viol=max(viol,-t); else if(c>0) hi=min(hi,t/c); else lo=max(lo,t/c); if(max(viol,lo-hi)>=V2) break; } viol=max(viol,lo-hi); V2=min(V2,viol); if(V2<-1.5) break; } }
  if(mode==6) return V2>2e-3&&V2<8? 3+o : (V2>8?-1:V2); if((mode==7||mode==9)&&m>.42) return -m; if(mode==9) return V2>2e-3&&V2<8? 3+AA2 : (V2>8?-1:V2); if(mode==7) return V2>2e-3&&V2<8? 3+min(AA2,.368)*5+V2 : (V2>8?-1:V2); if(mode==3) return V2>2e-3&&V2<8? 3+AA2 : (V2>8?-1:V2); return 3+ (V2>8?0:V2); }
