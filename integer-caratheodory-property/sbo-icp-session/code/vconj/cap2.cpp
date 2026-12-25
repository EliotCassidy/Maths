#include "vt.cpp"
// 2C adversary: instance line n k B (bases of N).  For random pairs of caps H,K and e in H\K (or other patterns), hill-climb p in Q
// to minimise the fraction of D^P_e(p) vertices lying in both caps.  Also test lex rules at every evaluated p.
// usage: cap2 seed pairs iters pattern(0: e in H\K, 1: e in H&K, 2: e in neither) mind(|H\K| >=)
mt19937_64 rng;
int main(int c,char**v){ rng.seed(atoi(v[1])); int NP=atoi(v[2]),IT=atoi(v[3]),pat=atoi(v[4]); int mind=c>5?atoi(v[5]):2; string line; int id=-1; long tot=0,fail2=0,lx=0,ly=0,sumf=0,mxf=0; Mat N;
 while(getline(cin,line)){ id++; stringstream ss(line); int n,k; ss>>n>>k; vector<int> a(k);for(auto&x:a)ss>>x; N.init(n,a); int r=N.r;
  for(int pp=0;pp<NP;pp++){ int H,K,tr=0; do{H=a[rng()%k];K=a[rng()%k];}while(pc(H&~K)<mind&&++tr<500); if(tr>=500)break; vector<int> es; for(int e=0;e<n;e++){bool h=H>>e&1,q=K>>e&1; if(pat==0?(h&&!q):pat==1?(h&&q):(!h&&!q))es.push_back(e);} if(es.empty())continue; int e=es[rng()%es.size()];
   vector<int> V;for(int b:a)if(b!=H&&b!=K)V.push_back(b); int nv=V.size(); if(nv<3)continue;
   auto rw=[&]()->ll{int t=rng()%4; return t==0?1+rng()%5:t==1?1+rng()%40:t==2?1+rng()%300:1+rng()%2000;};
   vector<int> nb; for(int i=0;i<nv;i++)if(pc(V[i]&H)==r-1||pc(V[i]&K)==r-1)nb.push_back(i);
   auto eval=[&](const vector<ll>&w,bool rec)->double{ ll P[16]={0},D=0; for(int i=0;i<nv;i++){D+=w[i];for(int j=0;j<n;j++)if(V[i]>>j&1)P[j]+=w[i];} if(P[e]==0||P[e]==D)return 9;
     Split S; S.init(N,P,D,e);S.prep(); Split::X x;x.fill(0); for(int j=0;j<n-1;j++)for(int i=0;i<nv;i++)if((V[i]>>e&1)&&(V[i]>>S.el[j]&1))x[j]+=w[i];
     vector<Split::X> out; long cc=S.run(x,out,20000); if(cc<0)return 8; int g=0; 
     // side with e: caps containing e apply to q1 ; caps not containing e to q0
     ll bx=0,by=0,cx=0,cy=0; bool f1=true; 
     for(auto&u:out){ ll h=0,q=0; // value*T of the relevant side minus (r-1)T
        auto val=[&](int Z){ ll s=0; bool in=Z>>e&1; for(int j=0;j<n-1;j++)if(Z>>S.el[j]&1)s+=in?u[j]:P[S.el[j]]-u[j]; if(in)s+=S.T1; return s-(r-1)*(in?S.T1:S.T0);}; h=val(H);q=val(K); if(h<=0&&q<=0)g++;
        if(f1||h<bx||(h==bx&&q<by)){bx=h;by=q;} if(f1||q<cy||(q==cy&&h<cx)){cy=q;cx=h;} f1=false; }
     if(rec){tot++; if(g==0)fail2++; bool l1=bx<=0&&by<=0,l2=cx<=0&&cy<=0; if(!l1)lx++; if(!l2)ly++; 
       if((g==0&&fail2<=5)||((!l1||!l2)&&g&&lx+ly<=6)){ printf("%s id=%d n=%d H=%d K=%d e=%d nvert=%zu good=%d w:",g==0?"FAIL2C":"LEXFAIL",id,n,H,K,e,out.size(),g); for(int i=0;i<nv;i++)if(w[i])printf(" %d:%lld",V[i],w[i]); puts("");fflush(stdout);} }
     return double(g)/out.size(); };
   vector<ll> w(nv,0); int sup=3+rng()%min(12,nv); for(int i=0;i<sup;i++)w[(nb.size()&&rng()%2)?nb[rng()%nb.size()]:rng()%nv]=rw(); double f=eval(w,true);
   for(int it=0;it<IT&&f>0;it++){ vector<ll> u=w; int nm=1+rng()%2; while(nm--){int i=(nb.size()&&rng()%2)?nb[rng()%nb.size()]:rng()%nv; int t=rng()%4; if(t==0)u[i]=0; else if(t==1)u[i]=rw(); else if(t==2)u[i]=u[i]*(1+rng()%3)+rng()%3; else u[i]=u[i]/2+rng()%2;} int sp=0;for(ll x:u)sp+=x>0; if(sp<2)continue; double g=eval(u,true); if(g<=f){f=g;w=u;} }
   mxf++; if(f<0.02&&f>0)sumf++; } }
 printf("pattern %d: evals=%ld noGoodVertex=%ld lexH-first fails=%ld lexK-first fails=%ld | climbs=%ld with final ratio<.02: %ld\n",pat,tot,fail2,lx,ly,mxf,sumf); }
