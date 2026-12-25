#include "vt.cpp"
// multi-cap: line: n k B(N).. c caps..  ; hill-climb p; report per e good ratio; rule tests.
// usage: cap3 seed climbs iters rule ; objective: rule 0: min over all e of (all e fail) i.e. mean ratio; rule 1: e in H^K for top two p(H)
mt19937_64 rng;
int main(int c,char**v){ rng.seed(atoi(v[1])); int CL=atoi(v[2]),IT=atoi(v[3]),rule=atoi(v[4]); string line; int id=-1; Mat N; map<string,array<long,2>> TY; long tot=0,vf=0,rf_all=0,rf_some=0; int shown=0;
 while(getline(cin,line)){ id++; stringstream ss(line); int n,k,q; ss>>n>>k; vector<int> a(k);for(auto&x:a)ss>>x; ss>>q; vector<int> X(q);for(auto&x:X)ss>>x; N.init(n,a); int r=N.r;
  set<int> sx(X.begin(),X.end()); vector<int> V; for(int b:a)if(!sx.count(b))V.push_back(b); int nv=V.size(); vector<int> nb; for(int i=0;i<nv;i++)for(int H:X)if(pc(V[i]&H)==r-1){nb.push_back(i);break;}
  auto rw=[&]()->ll{int t=rng()%4; return t==0?1+rng()%5:t==1?1+rng()%40:t==2?1+rng()%300:1+rng()%2000;};
  auto eval=[&](const vector<ll>&w)->double{ ll P[16]={0},D=0; for(int i=0;i<nv;i++){D+=w[i];for(int j=0;j<n;j++)if(V[i]>>j&1)P[j]+=w[i];} vector<double> rat(n,-1); double f=0;int ne=0; bool any=false;
    vector<pair<ll,int>> pH; for(int H:X){ll s=0;for(int j=0;j<n;j++)if(H>>j&1)s+=P[j]; pH.push_back({s,H});} sort(pH.rbegin(),pH.rend()); int tm=pH.size()>1?pH[0].second^pH[1].second:(1<<n)-1;
    double fr=0;int nr=0; bool rall=true,rsome=false;
    for(int e=0;e<n;e++){ if(P[e]==0||P[e]==D)continue; if(rule==1&&!(tm>>e&1))continue; Split S; S.init(N,P,D,e);S.prep(); Split::X x;x.fill(0); for(int j=0;j<n-1;j++)for(int i=0;i<nv;i++)if((V[i]>>e&1)&&(V[i]>>S.el[j]&1))x[j]+=w[i];
      vector<Split::X> out; long cc=S.run(x,out,20000); if(cc<0)continue; int g=0; for(auto&u:out){ bool ok=true; for(int Z:X){ ll s=0; bool in=Z>>e&1; for(int j=0;j<n-1;j++)if(Z>>S.el[j]&1)s+=in?u[j]:P[S.el[j]]-u[j]; if(in)s+=S.T1; if(s>(r-1)*(in?S.T1:S.T0)){ok=false;break;}} g+=ok; }
      rat[e]=double(g)/out.size(); {string z;for(auto&q:pH)z+=(q.second>>e&1)?'1':'0'; TY[z][0]++;TY[z][1]+=(g==0);} f+=rat[e];ne++; if(g==0){ int q=X.size(); vector<int> vm; for(auto&u:out){int m=0; for(int zi=0;zi<q;zi++){int Z=X[zi]; ll s=0; bool in=Z>>e&1; for(int j=0;j<n-1;j++)if(Z>>S.el[j]&1)s+=in?u[j]:P[S.el[j]]-u[j]; if(in)s+=S.T1; if(s>(r-1)*(in?S.T1:S.T0))m|=1<<zi;} vm.push_back(m);} 
        int bs=99,bm=0; for(int m=1;m<(1<<q);m++){bool bl=true;for(int x:vm)if(!(x&m)){bl=false;break;} if(bl&&pc(m)<bs){bs=pc(m);bm=m;}} string z="B"; int i1=0,i0=0; for(int zi=0;zi<q;zi++)if(bm>>zi&1)((X[zi]>>e&1)?i1:i0)++; z+=to_string(i1)+"in"+to_string(i0)+"out"; TY[z][0]++; if(bs>=3&&shown<8){shown++;printf("EVENT3 id=%d e=%d bm=%d P=",id,e,bm);for(int j=0;j<n;j++)printf("%lld ",P[j]);printf("D=%lld nvert=%zu vm:",D,out.size());for(int x:vm)printf(" %d",x);puts("");} } if(g)any=true; if(tm>>e&1){fr+=rat[e];nr++; if(g)rsome=true;else rall=false;} }
    if(!ne)return 9; tot++; bool strict=pH.size()<3||pH[1].first>pH[2].first; if(!any&&rule==0)vf++; if(nr&&!rall)rf_all++; if(nr&&!rsome)rf_some++;
    bool ev=rule==0?!any:(nr&&!rsome); if(ev&&shown<8){shown++; printf("EVENT id=%d rule=%d top2strict=%d D=%lld P=",id,rule,strict,D);for(int j=0;j<n;j++)printf("%lld ",P[j]); printf("| pH/D:");for(auto&z:pH)printf(" %d:%.3f",z.second,double(z.first)/D); printf(" | ratios:");for(int e=0;e<n;e++)printf(" %.2f",rat[e]);puts("");fflush(stdout);}
    return rule==0?f/ne:(nr?fr/nr:9); };
  for(int cl=0;cl<CL;cl++){ vector<ll> w(nv,0); int sup=3+rng()%min(12,nv); for(int i=0;i<sup;i++)w[(nb.size()&&rng()%2)?nb[rng()%nb.size()]:rng()%nv]=rw(); double f=eval(w);
   for(int it=0;it<IT&&f>0;it++){ vector<ll> u=w; int nm=1+rng()%2; while(nm--){int i=(nb.size()&&rng()%2)?nb[rng()%nb.size()]:rng()%nv; int t=rng()%4; if(t==0)u[i]=0; else if(t==1)u[i]=rw(); else if(t==2)u[i]=u[i]*(1+rng()%3)+rng()%3; else u[i]=u[i]/2+rng()%2;} int sp=0;for(ll x:u)sp+=x>0; if(sp<2)continue; double g=eval(u); if(g<=f){f=g;w=u;} } } }
 for(auto&z:TY)printf("  type %s: n=%ld bad=%ld\n",z.first.c_str(),z.second[0],z.second[1]); printf("evals=%ld Vfail=%ld rule: some e in H^K(top2) bad=%ld, no e good=%ld\n",tot,vf,rf_all,rf_some); }
