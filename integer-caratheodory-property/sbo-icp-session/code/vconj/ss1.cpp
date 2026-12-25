#include "vt.cpp"
// For caps instance (n k B.. c caps..): per (p,e): V-good (vertex of D^P in all caps) and SS1-good (V-good or an edge of D^P crossing one cap
// hyperplane at slope +-1 with crossing point inside all caps).  hill-climb to make as many e as possible fail SS1.
// usage: ss1 seed climbs iters
mt19937_64 rng;
int main(int c,char**v){ rng.seed(atoi(v[1])); int CL=atoi(v[2]),IT=atoi(v[3]); string line; int id=-1; Mat N; map<string,array<long,3>> TY; long tot=0,allbadV=0,allbadS=0; int shown=0;
 while(getline(cin,line)){ id++; stringstream ss(line); int n,k,q; ss>>n>>k; vector<int> a(k);for(auto&x:a)ss>>x; ss>>q; vector<int> X(q);for(auto&x:X)ss>>x; N.init(n,a); int r=N.r;
  set<int> sx(X.begin(),X.end()); vector<int> V; for(int b:a)if(!sx.count(b))V.push_back(b); int nv=V.size(); vector<int> nb; for(int i=0;i<nv;i++)for(int H:X)if(pc(V[i]&H)==r-1){nb.push_back(i);break;}
  auto rw=[&]()->ll{int t=rng()%4; return t==0?1+rng()%5:t==1?1+rng()%40:t==2?1+rng()%300:1+rng()%2000;};
  auto eval=[&](const vector<ll>&w)->double{ ll P[16]={0},D=0; for(int i=0;i<nv;i++){D+=w[i];for(int j=0;j<n;j++)if(V[i]>>j&1)P[j]+=w[i];} double f=0;int ne=0; bool anyV=false,anyS=false; vector<int> st(n,-1);
    vector<pair<ll,int>> pH; for(int H:X){ll s=0;for(int j=0;j<n;j++)if(H>>j&1)s+=P[j]; pH.push_back({s,H});} sort(pH.rbegin(),pH.rend());
    for(int e=0;e<n;e++){ if(P[e]==0||P[e]==D)continue; Split S; S.init(N,P,D,e);S.prep(); Split::X x;x.fill(0); for(int j=0;j<n-1;j++)for(int i=0;i<nv;i++)if((V[i]>>e&1)&&(V[i]>>S.el[j]&1))x[j]+=w[i];
      vector<Split::X> out; long cc=S.run(x,out,3000); if(cc<0)continue; int m=n-1; vector<int> loc(q),in(q); vector<ll> T(q); for(int z=0;z<q;z++){in[z]=X[z]>>e&1;T[z]=in[z]?S.T1:S.T0;loc[z]=0;for(int j=0;j<m;j++)if(X[z]>>S.el[j]&1)loc[z]|=1<<j;}
      auto ex=[&](const Split::X&u,int z){ ll s=0; for(int j=0;j<m;j++)if(loc[z]>>j&1)s+=in[z]?u[j]:P[S.el[j]]-u[j]; if(in[z])s+=S.T1; return s-(r-1)*T[z]; }; // excess>0 = violated
      bool gV=false; int g=0; for(auto&u:out){bool ok=true;for(int z=0;z<q;z++)if(ex(u,z)>0){ok=false;break;} if(ok){gV=true;g++;}}
      bool gS=gV; double cs=double(g)/out.size(); if(!gV){ int ng=0,na=0; for(size_t A=0;A<out.size();A++)for(size_t B=A+1;B<out.size();B++){ // edge?
            // direction must be multiple of 0/+-1 vector
            ll l=0;bool ok=true;for(int j=0;j<m&&ok;j++){ll d=llabs(out[B][j]-out[A][j]); if(d){if(!l)l=d;else if(l!=d)ok=false;}} if(!ok)continue; Split::X md; bool odd=false; // midpoint in doubled units: use Split with doubled numbers
            Split S2; ll P2[16];for(int j=0;j<n;j++)P2[j]=2*P[j]; S2.init(N,P2,2*D,e);S2.prep(); md.fill(0);for(int j=0;j<m;j++)md[j]=out[A][j]+out[B][j]; vector<ll> s1;int d1[15],d0[15],cy[15]; S2.deps(md,s1,d1,d0);
            // cyclomatic number: isvertex finds a cycle; test dimension by blocks
            int c1[15],c0[15],n1=0,n0=0; for(int i=0;i<m;i++){c1[i]=-1;for(int j=0;j<i;j++)if((d1[i]>>j&1)&&(d1[j]>>i&1)){c1[i]=c1[j];break;} if(c1[i]<0)c1[i]=n1++; c0[i]=-1;for(int j=0;j<i;j++)if((d0[i]>>j&1)&&(d0[j]>>i&1)){c0[i]=c0[j];break;} if(c0[i]<0)c0[i]=n0++;}
            vector<int> par(n1+n0);iota(par.begin(),par.end(),0); function<int(int)> F=[&](int a){while(par[a]!=a)a=par[a];return a;}; int cyc=0; for(int i=0;i<m;i++){int a=F(c1[i]),b=F(n1+c0[i]);if(a==b)cyc++;else par[a]=b;} if(cyc!=1)continue; 
            // crossing with cap z : ex linear along the edge
            for(int z=0;z<q;z++){ ll ea=ex(out[A],z),eb=ex(out[B],z); if(!((ea>0&&eb<0)||(ea<0&&eb>0)))continue; // param s = ea/(ea-eb)
               bool in_=true; for(int y=0;y<q;y++)if(y!=z){ ll fa=ex(out[A],y),fb=ex(out[B],y); __int128 val=(__int128)fa*(-eb)+(__int128)fb*ea; if(ea-eb<0)val=-val; if(val>0){in_=false;break;} } if(!in_)continue; na++; ll slope=llabs(eb-ea)/l; if(slope==1)ng++; } }
          gS=ng>0; cs=0; if(ng)cs=0.02*ng/na; }
      string z;for(auto&qq:pH)z+=(qq.second>>e&1)?'1':'0'; TY[z][0]++;TY[z][1]+=!gV;TY[z][2]+=!gS; anyV|=gV;anyS|=gS; st[e]=gV?2:gS?1:0; f+=cs;ne++; }
    if(!ne)return 9; tot++; allbadV+=!anyV; allbadS+=!anyS; if(!anyS&&shown<3){shown++;printf("ALLBAD id=%d D=%lld P=",id,D);for(int j=0;j<n;j++)printf("%lld ",P[j]);puts("");} return f/ne; };
  for(int cl=0;cl<CL;cl++){ vector<ll> w(nv,0); int sup=3+rng()%min(12,nv); for(int i=0;i<sup;i++)w[(nb.size()&&rng()%2)?nb[rng()%nb.size()]:rng()%nv]=rw(); double f=eval(w);
   for(int it=0;it<IT&&f>0;it++){ vector<ll> u=w; int nm=1+rng()%2; while(nm--){int i=(nb.size()&&rng()%2)?nb[rng()%nb.size()]:rng()%nv; int t=rng()%4; if(t==0)u[i]=0; else if(t==1)u[i]=rw(); else if(t==2)u[i]=u[i]*(1+rng()%3)+rng()%3; else u[i]=u[i]/2+rng()%2;} int sp=0;for(ll x:u)sp+=x>0; if(sp<2)continue; double g=eval(u); if(g<=f){f=g;w=u;} } } }
 for(auto&z:TY)printf("  %s n=%ld Vbad=%ld SS1bad=%ld\n",z.first.c_str(),z.second[0],z.second[1],z.second[2]); printf("evals=%ld allbadV=%ld allbadSS1=%ld\n",tot,allbadV,allbadS); }
