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
int rankV(){vector<vector<double>>M;int k=0;vector<vector<double>>E;for(int t=0;t<min(nb,400);t++){int v=nb<=400?t:ri(nb);vector<double>a(m);for(int j=0;j<m;j++)a[j]=(double)(V[v]>>j&1)-(double)(V[0]>>j&1);for(auto&e:E){int p=0;while(fabs(e[p])<1e-9)p++;double f=a[p]/e[p];if(f)for(int j=0;j<m;j++)a[j]-=f*e[j];}double mx=0;for(double z:a)mx=max(mx,fabs(z));if(mx>1e-7){E.push_back(a);k++;}}return k;}
struct Res{long one,two;int crit;double mm;double slackhelp=0;double T=0;int c=0;};
bool pairok(const double*d,const signed char*a,const signed char*b){ // polygon vertices of x*a_g+y*b_g<=d_g
 double mn[8][8];for(auto&r:mn)for(double&z:r)z=1e18;for(int i=0;i<nr;i++){int p=min<int>(a[i],7),q=min<int>(b[i],7);if(d[i]<mn[p][q])mn[p][q]=d[i];}
 struct C{int p,q;double d;};C c[64];int k=0;for(int p=0;p<8;p++)for(int q=0;q<8;q++)if((p||q)&&mn[p][q]<1e17)c[k++]={p,q,mn[p][q]};
 // walk: start on y=0 : x max
 double x=1e18,y=0;int cur=-1;for(int i=0;i<k;i++)if(c[i].p){double t=c[i].d/c[i].p;if(t<x-1e-13||(t<x+1e-13&&cur>=0&&c[i].q*(double)c[cur].p>c[cur].q*(double)c[i].p)){x=min(x,t);cur=i;}}
 while(cur>=0&&c[cur].p){ // move along row cur: direction (-q,p)
  double dx=-c[cur].q,dy=c[cur].p,best=c[cur].q?x/c[cur].q:1e18;int nx=-1;for(int i=0;i<k;i++)if(i!=cur){double s=c[i].p*dx+c[i].q*dy;if(s>1e-12){double t=(c[i].d-c[i].p*x-c[i].q*y)/s;if(t<best-1e-13||(nx>=0&&best<1e17&&t<best+1e-13&&c[i].q*(double)c[nx].p>c[nx].q*(double)c[i].p)){best=min(best,t);nx=i;}}}
  if(nx<0||best<-1e-9)return 0;x+=best*dx;y+=best*dy;if(x<1e-11)return 0;if(y>1e-11&&abs(c[cur].p*c[nx].q-c[cur].q*c[nx].p)==1)return 1;cur=nx;}
 return 0;}
void getT(const vector<double>&d,Res&R){vector<double>mv(nb,1);double M=0;for(int v=0;v<nb;v++){for(int i=0;i<nr;i++)if(G[v][i]==1)mv[v]=min(mv[v],d[i]);M=max(M,mv[v]);}
 vector<char>left(nb,1);int rem=nb;while(rem){double b=-1;int bi=-1;double bt=0;for(int i=2*m;i<nr;i++){int k=0;for(int v=0;v<nb;v++)k+=left[v]&&mv[v]*G[v][i]>d[i]+1e-12;if(!k)continue;double t=d[i]/max(2.,floor(d[i]/M+1e-9)+1);if(k/(t+1e-12)>b)b=k/(t+1e-12),bi=i,bt=t;}if(bi<0){R.T=99;return;}R.T+=bt;R.c++;for(int v=0;v<nb;v++)if(left[v]&&mv[v]*G[v][bi]>d[bi]+1e-12)left[v]=0,rem--;}}
double evenm(const vector<double>&d){double mu=1;for(int i=0;i<nr;i++)if(d[i]>1e-9)mu=min(mu,d[i]);double best=0;
 static vector<int>ord;ord.resize(nr);iota(ord.begin(),ord.end(),0);sort(ord.begin(),ord.end(),[&](int a,int b){return d[a]<d[b];});
 for(int u=0;u<nb;u++)for(int v=u;v<nb;v++){double t=1e18;for(int i:ord){int h=G[u][i]+G[v][i];if(h){double q=2*d[i]/h;if(q<t){t=q;if(t<=best)break;}}}best=max(best,t);}return best/mu;}
Res eval(const vector<double>&d,long cap){Res R{0,0,0,0};for(int v=0;v<nb;v++){double t=1e18,t1=1e18;for(int i=0;i<nr;i++)if(G[v][i]){t=min(t,d[i]/G[v][i]);if(G[v][i]==1)t1=min(t1,d[i]);}R.slackhelp=max(R.slackhelp,0.)+(t1<=t+1e-12?1-0*t:max(0.,1-4*(t1/t-1)))*1./nb*6;bool ok=0;for(int i=0;i<nr&&!ok;i++)if(G[v][i]==1&&d[i]<=t+1e-12)ok=1;R.one+=ok;}
 double s=1;for(int i=0;i<2*m;i++)s=min(s,d[i]);R.mm=s;vector<int>mh(nr,0);for(int i=2*m;i<nr;i++){for(int v=0;v<nb;v++)mh[i]=max<int>(mh[i],G[v][i]);R.crit+=d[i]<s*mh[i];}
 R.T=evenm(d);return R;long tot=0;if(tot<=cap){for(int u=0;u<nb;u++)for(int v=u+1;v<nb;v++)R.two+=pairok(d.data(),G[u].data(),G[v].data());}
 else{long h=0;for(long t=0;t<cap;t++){int u=ri(nb),v=ri(nb);if(u!=v)h+=pairok(d.data(),G[u].data(),G[v].data());}R.two=h?max(1L,(long)((double)h*tot/cap)):0;
  if(!h)for(int u=0;u<nb;u++)for(int v=u+1;v<nb;v++)R.two+=pairok(d.data(),G[u].data(),G[v].data());}
 return R;}
int main(int c,char**a){g.seed(atoi(a[1]));double secs=atof(a[2]);int cross=atoi(a[3]),steps=atoi(a[4]);vector<string>fs(a+5,a+c);for(auto&f:fs){string p=f.substr(0,f.find(':'));if(F.count(p))continue;ifstream i(p);string l;while(getline(i,l)){istringstream q(l);F[p].push_back(rdn(q));}}
 if(getenv("CHK")){string l;ifstream q(getenv("CHK"));while(getline(q,l)){istringstream z(l);int k;z>>k;N.clear();string nm;while(k--){z>>nm;for(auto&f:F)for(auto&d:f.second)if(d.s==nm){N.push_back(d);goto ok;}ok:;}int t;z>>t;m=t/2;var_.assign(t,0);sg.assign(t,0);for(int i=0;i<t;i++)z>>var_[i]>>sg[i];build();vector<double>x(m);for(double&y:x)z>>y;vector<double>d;for(double y:x)d.push_back(y),d.push_back(1-y);int off=0;for(auto&n:N){for(auto&r:n.R){double s=r.second;for(int e=0;e<n.n;e++)if(r.first>>e&1)s-=sg[off+e]?1-x[var_[off+e]]:x[var_[off+e]];d.push_back(s);}off+=n.n;}Res R=eval(d,1L<<40);printf("%d %ld %ld\n",nb,R.one,R.two);}return 0;}
 auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
 long inst=0,pts=0,blk=0,fail=0;int minc=99;map<int,long>ch;double minF=1e9;vector<pair<double,string>>top;map<int,long>dims;vector<double>fr;double minratio=99;
 while(el()<secs){N.clear();int tot=0;string nm;for(auto&f:fs){size_t p=f.find(':');auto&S=F[f.substr(0,p)];static int pick;if(&f==&fs[0])pick=g()>>1&0x3fffffff;if(p==string::npos)N.push_back(S[cross==2?pick%S.size():ri(S.size())]);else for(auto&d:S)if(d.s==f.substr(p+1)){N.push_back(d);break;}tot+=N.back().n;nm+=N.back().s+" ";}
  m=tot/2;vector<int>o(tot);if(cross==2){for(int i=0;i<m;i++)o[2*i]=i,o[2*i+1]=m+i;}else if(cross){vector<int>p(m);iota(p.begin(),p.end(),0);shuffle(p.begin(),p.end(),g);for(int i=0;i<m;i++)o[2*i]=i,o[2*i+1]=m+p[i];}else{iota(o.begin(),o.end(),0);shuffle(o.begin(),o.end(),g);}
  var_.assign(tot,0);sg.assign(tot,0);for(int i=0;i<m;i++){var_[o[2*i]]=i;var_[o[2*i+1]]=i;sg[o[2*i+1]]=1;}
  if(!build()||nb<m)continue;int dim=rankV();if(dim<3)continue;inst++;dims[dim]++;
  // start: random mixture of few bases, x as weights only through d
  vector<double>d(nr,0);{int k=dim+1+ri(4);double s=0;vector<double>w(k);for(double&z:w)s+=z=-log(rd()+1e-9);bool fl=ri(2);if(fl)k=nb,w.assign(nb,1.),s=nb;for(int i=0;i<k;i++){int v=fl?i:ri(nb);for(int j=0;j<nr;j++)d[j]+=w[i]/s*G[v][j];}}
  auto sc=[&](const Res&r){return 8*r.T;};
  Res R=eval(d,4000);double f=sc(R),T=.5;pts++;Res br=R;double bf=f;vector<double>bd=d;
  for(int s=0;s<steps&&el()<secs;s++){T*=pow(.05,1./steps);vector<double>e=d;double h=pow(rd(),3)*.25;int v=ri(nb);if(ri(2)){for(int j=0;j<nr;j++)e[j]=(1-h)*d[j]+h*G[v][j];}else{int u=ri(nb);bool ok=1;for(int j=0;j<nr;j++){e[j]=d[j]+h*(G[v][j]-G[u][j]);if(e[j]<1e-9&&(e[j]<-1e-12||d[j]>1e-9))ok=0;}if(!ok)continue;}
   Res Q=eval(e,4000);pts++;if(Q.T<1-1e-9){blk++;if(getenv("LOG")&&ri(400)==0){printf("FAIL %smap",nm.c_str());for(size_t i=0;i<var_.size();i++)printf(" %d%c",var_[i],sg[i]?'-':'+');printf(" x");for(int j=0;j<m;j++)printf(" %.12f",e[2*j]);puts("");}ch[Q.crit]++;minratio=min(minratio,Q.crit*Q.mm);minc=min(minc,Q.crit);}double q=sc(Q);if(q<=f||rd()<exp((f-q)/T)){d=e;f=q;R=Q;if(f<bf){bf=f;br=R;bd=d;if(0){Res X=eval(d,1L<<40);if(!X.two){fail++;printf("FAIL %s nb %d dim %d crit %d min %.5f map",nm.c_str(),nb,dim,X.crit,X.mm);for(size_t i=0;i<var_.size();i++)printf(" %d%c",var_[i],sg[i]?'-':'+');printf(" x");for(int j=0;j<m;j++)printf(" %.10f",d[2*j]);puts("");fflush(stdout);break;}}}}}
  Res X=eval(bd,1L<<40);fr.push_back((double)X.two/((double)nb*(nb-1)/2));ostringstream z;z<<nm<<"nb "<<nb<<" dim "<<dim<<" one "<<X.one<<" two "<<X.two<<" crit "<<X.crit<<" 1/m "<<1/X.mm<<" x";z.precision(9);for(int j=0;j<m;j++)z<<" "<<bd[2*j];{ostringstream y;y<<"T "<<X.T<<" c "<<X.c<<" "<<z.str()<<" map";for(size_t i=0;i<var_.size();i++)y<<" "<<var_[i]<<(sg[i]?'-':'+');top.push_back({X.T,y.str()});}}
 sort(top.begin(),top.end());sort(fr.begin(),fr.end());printf("== ");for(auto&f:fs)printf("%s ",f.c_str());printf("instances %ld points %ld blocked %ld FAIL %ld min critical rows %d min crit*m %.3f dims",inst,pts,blk,fail,minc,minratio);for(auto&x:dims)printf(" %d:%ld",x.first,x.second);printf(" | final pair share min %.4f med %.4f\n crit at blocked:",fr.empty()?0:fr[0],fr.empty()?0:fr[fr.size()/2]);for(auto&x:ch)printf(" %d:%ld",x.first,x.second);puts("");for(size_t i=0;i<top.size()&&i<3;i++)printf("   %.5f %s\n",top[i].first,top[i].second.c_str());}
