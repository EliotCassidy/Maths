// helper library: walks between simplices containing x; strong-order refutations
#include <bits/stdc++.h>
using namespace std; typedef unsigned U; static mt19937_64 rng(1);
extern "C" void seed(long s){rng.seed(s);}
static int ri(int a){return rng()%a;}
// cols N x d (row major per column), bas size d, x size d; fixed[N]=1 for columns always present (shorter clauses). returns number of unimodular simplices written
extern "C" int walks(int d,int N,const double*A,const int*bas0,const double*x0,const unsigned char*fx,double unit,int tries,int maxs,int*out,int want){
 vector<double> T(d*N);auto at=[&](int i,int j)->double&{return T[i*N+j];};int got=0;set<vector<int>> seen;
 for(int t=0;t<tries&&got<want;t++){for(int j=0;j<N;j++)for(int i=0;i<d;i++)at(i,j)=A[j*d+i];vector<int> bas(bas0,bas0+d);vector<double> x(x0,x0+d);double det=1;
  for(int c=0;c<d;c++){int p=c;for(int i=c;i<d;i++)if(fabs(at(i,bas[c]))>fabs(at(p,bas[c])))p=i;if(fabs(at(p,bas[c]))<1e-7)return -1;if(p!=c)for(int j=0;j<N;j++)swap(at(p,j),at(c,j));double q=at(c,bas[c]);det*=fabs(q);for(int j=0;j<N;j++)at(c,j)/=q;for(int i=0;i<d;i++)if(i!=c){double f=at(i,bas[c]);if(f!=0)for(int j=0;j<N;j++)at(i,j)-=f*at(c,j);}}
  vector<char> in(N);for(int s=0;s<maxs;s++){if(det<unit*1.01){vector<int> b(bas);sort(b.begin(),b.end());if(seen.insert(b).second){for(int i=0;i<d;i++)out[got*d+i]=b[i];got++;}break;}
   fill(in.begin(),in.end(),0);for(int b:bas)in[b]=1;double bf=1e9;int bi=-1,bj=-1,cnt=0,ra=-1,rb=-1,rc=0;
   for(int j=0;j<N;j++)if(!in[j]){int b=-1;double m=1e300;for(int i=0;i<d;i++)if(at(i,j)>1e-7){double q=x[i]/at(i,j);if(q<m){m=q;b=i;}}if(b<0)continue;double f=at(b,j)+(fx[bas[b]]?0.15:0)+(fx[j]?-0.1:0);rc++;if(!ri(rc)){ra=b;rb=j;}if(f<bf-1e-9){bf=f;bi=b;bj=j;cnt=1;}else if(f<bf+1e-9&&!ri(++cnt)){bi=b;bj=j;}}
   if(ra<0)break;int i=bi,j=bj;if(!(bf<1.0&&ri(10)<8)&&!(bf<1.2&&ri(10)<5)){i=ra;j=rb;}
   double q=at(i,j);det*=fabs(q);for(int k=0;k<N;k++)at(i,k)/=q;x[i]/=q;for(int a=0;a<d;a++)if(a!=i){double f=at(a,j);if(fabs(f)>1e-9){for(int k=0;k<N;k++)at(a,k)-=f*at(i,k);x[a]-=f*x[i];}}bas[i]=j;}}
 return got;}
// full fibre: 1 found unimodular (written to out), 0 none exists, -1 cap
extern "C" int fibre(int d,int N,const double*A,const int*bas0,const double*x0,double unit,int cap,int*out){
 struct S{vector<double> T,x;vector<int> b;double det;};S s;s.T.resize(d*N);s.b.assign(bas0,bas0+d);s.x.assign(x0,x0+d);s.det=1;for(int j=0;j<N;j++)for(int i=0;i<d;i++)s.T[i*N+j]=A[j*d+i];
 for(int c=0;c<d;c++){int p=c;for(int i=c;i<d;i++)if(fabs(s.T[i*N+s.b[c]])>fabs(s.T[p*N+s.b[c]]))p=i;if(p!=c)for(int j=0;j<N;j++)swap(s.T[p*N+j],s.T[c*N+j]);double q=s.T[c*N+s.b[c]];s.det*=fabs(q);for(int j=0;j<N;j++)s.T[c*N+j]/=q;for(int i=0;i<d;i++)if(i!=c){double f=s.T[i*N+s.b[c]];if(f!=0)for(int j=0;j<N;j++)s.T[i*N+j]-=f*s.T[c*N+j];}}
 set<vector<int>> seen;auto key=[](vector<int> b){sort(b.begin(),b.end());return b;};seen.insert(key(s.b));vector<S> st{s};int tot=0;while(!st.empty()){S t=move(st.back());st.pop_back();if(t.det<unit*1.01){for(int i=0;i<d;i++)out[i]=t.b[i];return 1;}if(++tot>cap)return -1;set<int> in(t.b.begin(),t.b.end());
  for(int j=0;j<N;j++)if(!in.count(j)){int b=-1;double m=1e300;for(int i=0;i<d;i++)if(t.T[i*N+j]>1e-7){double q=t.x[i]/t.T[i*N+j];if(q<m){m=q;b=i;}}if(b<0)continue;auto nb=t.b;nb[b]=j;if(!seen.insert(key(nb)).second)continue;S n=t;double q=n.T[b*N+j];n.det*=fabs(q);for(int k=0;k<N;k++)n.T[b*N+k]/=q;n.x[b]/=q;for(int a=0;a<d;a++)if(a!=b){double f=n.T[a*N+j];if(fabs(f)>1e-9){for(int k=0;k<N;k++)n.T[a*N+k]-=f*n.T[b*N+k];n.x[a]-=f*n.x[b];}}n.b[b]=j;st.push_back(move(n));}}return 0;}
// strong ordering: isb[mask]; finds up to want violating pairs; out: A,B,count,masks...
extern "C" int sbo(int n,const unsigned char*isb,int want,U*out,int cap){vector<U> L;for(U x=0;x<(1u<<n);x++)if(isb[x])L.push_back(x);vector<pair<U,U>> P;for(size_t i=0;i<L.size();i++)for(size_t j=i+1;j<L.size();j++)if(__builtin_popcount(L[i]&~L[j])>=3)P.push_back({L[i],L[j]});shuffle(P.begin(),P.end(),rng);int found=0,pos=0;
 for(auto&pr:P){U A=pr.first,B=pr.second;vector<int> a,c;for(U x=A&~B;x;x&=x-1)a.push_back(__builtin_ctz(x));for(U x=B&~A;x;x&=x-1)c.push_back(__builtin_ctz(x));shuffle(a.begin(),a.end(),rng);shuffle(c.begin(),c.end(),rng);int d=a.size();vector<U> S(1<<d);S[0]=A;int used=0;set<U> bad;
  function<bool(int)> go=[&](int k)->bool{if(k==d)return true;for(int t=0;t<d;t++)if(!(used>>t&1)){U sw=(1u<<a[k])|(1u<<c[t]);U f=0;for(int s=0;s<(1<<k);s++){U z=S[s]^sw;if(!isb[z]){if(!f||bad.count(z))f=z;}S[s|(1<<k)]=z;}if(f){bad.insert(f);continue;}used|=1<<t;if(go(k+1))return true;used&=~(1<<t);}return false;};
  if(!go(0)){if(pos+3+(int)bad.size()>cap)return found;out[pos++]=A;out[pos++]=B;out[pos++]=bad.size();for(U z:bad)out[pos++]=z;if(++found>=want)break;}}
 return found;}
