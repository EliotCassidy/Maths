// Attack on Peel 2*: points where no one or two common bases can be removed with unimodular recovery.
// args: seed seconds cross(0/1: match node 0 to node 1 only) steps files... each file: pick one random line; "file:name" picks a fixed node
#include <bits/stdc++.h>
using namespace std;typedef unsigned U;typedef unsigned long long L;mt19937_64 g;double rd(){return (g()>>11)*(1.0/9007199254740992.0);}int ri(int a){return g()%a;}
struct Nd{string s;int n,r;vector<U>B;vector<pair<U,int>>R;};
map<string,vector<Nd>>F;Nd rdn(istringstream&q){Nd d;int k;q>>d.s>>d.n>>d.r>>k;d.B.resize(k);for(auto&b:d.B)q>>b;q>>k;d.R.resize(k);for(auto&x:d.R)q>>x.first>>x.second;return d;}
int m;vector<int>var_,sg;vector<Nd>N;vector<L>V;vector<vector<signed char>>G;int nr,nb; // G[v][row]
bool build(){int tot=var_.size();vector<pair<L,L>>cur={{0,0}};int off=0;for(auto&d:N){L km=0;vector<pair<L,L>>P;for(U b:d.B){L a=0,k=0;bool ok=1;for(int e=0;e<d.n&&ok;e++){int j=var_[off+e];L bit=1ull<<j;int x=(b>>e&1)^sg[off+e];if(k&bit){if((a>>j&1)!=(L)x)ok=0;}else{k|=bit;if(x)a|=bit;}}if(ok){P.push_back({a,k});km=k;}}
  if(P.empty())return 0;L sh=km&cur[0].second;unordered_map<L,vector<L>>H;for(auto&p:P)H[p.first&sh].push_back(p.first);vector<pair<L,L>>nx;for(auto&c:cur){auto it=H.find(c.first&sh);if(it!=H.end())for(L a:it->second)nx.push_back({c.first|a,c.second|km});}if(nx.empty()||nx.size()>6000)return 0;cur.swap(nx);off+=d.n;}
 V.clear();for(auto&c:cur)V.push_back(c.first);nb=V.size();G.assign(nb,{});for(int v=0;v<nb;v++){auto&q=G[v];for(int j=0;j<m;j++){q.push_back(V[v]>>j&1);q.push_back(!(V[v]>>j&1));}int off=0;for(auto&d:N){U loc=0;for(int e=0;e<d.n;e++)if((V[v]>>var_[off+e]&1)^sg[off+e])loc|=1u<<e;for(auto&r:d.R)q.push_back(r.second-__builtin_popcount(loc&r.first));off+=d.n;}}
 nr=G[0].size();return 1;}
int rankV_(){vector<vector<double>>M;int k=0;vector<vector<double>>E;for(int t=0;t<min(nb,400);t++){int v=nb<=400?t:ri(nb);vector<double>a(m);for(int j=0;j<m;j++)a[j]=(double)(V[v]>>j&1)-(double)(V[0]>>j&1);for(auto&e:E){int p=0;while(fabs(e[p])<1e-9)p++;double f=a[p]/e[p];if(f)for(int j=0;j<m;j++)a[j]-=f*e[j];}double mx=0;for(double z:a)mx=max(mx,fabs(z));if(mx>1e-7){E.push_back(a);k++;}}return k;}

typedef vector<vector<double>> Mx;int D1;vector<vector<int>>X; // homogeneous lattice coordinates of bases
bool inv(const vector<int>&b,Mx&A,double&det,const vector<vector<double>>&C){int k=b.size();vector<vector<double>>a(k,vector<double>(2*k));for(int i=0;i<k;i++)for(int j=0;j<k;j++){a[i][j]=C[b[j]][i];a[i][k+j]=i==j;}det=1;for(int c=0;c<k;c++){int p=c;for(int i=c;i<k;i++)if(fabs(a[i][c])>fabs(a[p][c]))p=i;if(fabs(a[p][c])<1e-7)return 0;if(p!=c)swap(a[p],a[c]),det=-det;det*=a[c][c];double d=a[c][c];for(auto&z:a[c])z/=d;for(int i=0;i<k;i++)if(i!=c&&a[i][c]){double f=a[i][c];for(int j=0;j<2*k;j++)a[i][j]-=f*a[c][j];}}A.assign(k,vector<double>(k));for(int i=0;i<k;i++)for(int j=0;j<k;j++)A[i][j]=a[i][k+j];return 1;}
int main(int c,char**a){g.seed(atoi(a[1]));double secs=atof(a[2]);int cross=atoi(a[3]);vector<string>fs(a+4,a+c);for(auto&f:fs){string p=f.substr(0,f.find(':'));if(F.count(p))continue;ifstream i(p);string l;while(getline(i,l)){istringstream q(l);F[p].push_back(rdn(q));}}
 auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
 long inst=0,sims=0,walls=0,gaps=0,pts=0,zero=0;vector<pair<double,string>>top;
 while(el()<secs){N.clear();int tot=0;string nm;int pick=g()>>2&0xffffff;for(auto&f:fs){size_t p=f.find(':');auto&S=F[f.substr(0,p)];if(p==string::npos)N.push_back(S[cross==2?pick%S.size():ri(S.size())]);else for(auto&d:S)if(d.s==f.substr(p+1)){N.push_back(d);break;}tot+=N.back().n;nm+=N.back().s+" ";}
  m=tot/2;vector<int>o(tot);if(cross==2){for(int i=0;i<m;i++)o[2*i]=i,o[2*i+1]=m+i;}else{iota(o.begin(),o.end(),0);shuffle(o.begin(),o.end(),g);}
  var_.assign(tot,0);sg.assign(tot,0);for(int i=0;i<m;i++){var_[o[2*i]]=i;var_[o[2*i+1]]=i;sg[o[2*i+1]]=1;}if(!build()||nb<m)continue;
  // rank and a coordinate subset J with unimodular projection: use echelon over integers mod nothing -> choose pivots
  vector<vector<double>>E;vector<int>J;for(int v=0;v<nb;v++){vector<double>x(m+1,1);for(int j=0;j<m;j++)x[j+1]=V[v]>>j&1;for(size_t i=0;i<E.size();i++){double f=x[J[i]];if(f)for(int j=0;j<=m;j++)x[j]-=f*E[i][j];}int p=-1;for(int j=0;j<=m;j++)if(fabs(x[j])>1e-7){p=j;break;}if(p<0)continue;double f=x[p];for(auto&z:x)z/=f;for(size_t i=0;i<E.size();i++){double q=E[i][p];if(q)for(int j=0;j<=m;j++)E[i][j]-=q*x[j];}E.push_back(x);J.push_back(p);}
  D1=E.size();if(D1<7)continue;bool integral=1;for(auto&e:E)for(double z:e)if(fabs(z-round(z))>1e-6)integral=0;if(!integral)continue; // reduced echelon integral => projection to J is a lattice isomorphism
  vector<vector<double>>C(nb,vector<double>(D1));for(int v=0;v<nb;v++)for(int i=0;i<D1;i++)C[v][i]=J[i]==0?1:(double)(V[v]>>(J[i]-1)&1);inst++;
  // walk over simplices
  vector<int>b(D1);Mx A;double det;int t=0;do{for(int&z:b)z=ri(nb);}while(!inv(b,A,det,C)&&++t<300);if(t>=300)continue;
  for(int s=0;s<400&&el()<secs;s++){int i=ri(D1),v=ri(nb);auto nbv=b;nbv[i]=v;Mx B;double de;if(!inv(nbv,B,de,C))continue;if(fabs(de)>fabs(det)+.5&&ri(3))continue;b=nbv;A=B;det=de;if(fabs(fabs(det)-1)>.01)continue;sims++;
   for(int w=0;w<D1;w++){double lo=0;int u=-1,bestneg=-99;for(int q=0;q<nb;q++){double h=0;for(int j=0;j<D1;j++)h+=A[w][j]*C[q][j];int hi=lround(h);if(hi<0&&hi>bestneg)bestneg=hi,u=q;}walls++;if(u<0||bestneg>-2)continue;gaps++;
    // point on tau pushed towards u
    auto share=[&](const vector<double>&la,int N_){vector<double>p(D1,0);for(int k=0;k<D1;k++)for(int j=0;j<D1;j++)p[j]+=(k==w?0:la[k])*C[b[k]][j];double ep=.004;for(int j=0;j<D1;j++)p[j]=(1-ep)*p[j]+ep*C[u][j];
      auto bb=b;bb[w]=u;Mx M;double d;if(!inv(bb,M,d,C))return 1.;vector<double>wt(D1);for(int i=0;i<D1;i++){wt[i]=0;for(int j=0;j<D1;j++)wt[i]+=M[i][j]*p[j];wt[i]=max(wt[i],0.);}int un=0;
      for(int s=0;s<N_;s++){int cc=ri(nb);vector<double>dd(D1,0);for(int i=0;i<D1;i++)for(int j=0;j<D1;j++)dd[i]+=M[i][j]*C[cc][j];int l=-1;double T=1e18;for(int i=0;i<D1;i++)if(dd[i]>1e-7&&wt[i]/dd[i]<T)T=wt[i]/dd[i],l=i;if(l<0)continue;for(int i=0;i<D1;i++)wt[i]=i==l?T:max(0.,wt[i]-T*dd[i]);d*=dd[l];for(auto&z:M[l])z/=dd[l];for(int i=0;i<D1;i++)if(i!=l&&fabs(dd[i])>1e-12)for(int j=0;j<D1;j++)M[i][j]-=dd[i]*M[l][j];bb[l]=cc;un+=fabs(fabs(d)-1)<.01;}return (double)un/N_;};
    vector<double>la(D1);double S=0;for(int k=0;k<D1;k++)S+=la[k]=k==w?0:.15+rd();for(double&z:la)z/=S;double f=share(la,600);pts++;
    if(f<.12)for(int q=0;q<25;q++){auto lb=la;double S=0;for(int k=0;k<D1;k++)if(k!=w){lb[k]*=exp((rd()-.5)*1.2);S+=lb[k];}for(double&z:lb)z/=S;double e=share(lb,600);pts++;if(e<=f)f=e,la=lb;if(f==0){if(share(la,60000)==0){zero++;break;}f=1e-4;}}
    ostringstream z;z<<nm<<"dim "<<D1-1<<" gap "<<-bestneg<<" nb "<<nb<<" share "<<f;top.push_back({f,z.str()});if(top.size()>4000){sort(top.begin(),top.end());top.resize(20);}break;}}
 }
 sort(top.begin(),top.end());printf("== ");for(auto&f:fs)printf("%s ",f.c_str());printf("inst %ld saturated simplices %ld walls %ld gap walls %ld points %ld ZERO %ld\n",inst,sims,walls,gaps,pts,zero);for(size_t i=0;i<3&&i<top.size();i++)puts(top[i].second.c_str());}
