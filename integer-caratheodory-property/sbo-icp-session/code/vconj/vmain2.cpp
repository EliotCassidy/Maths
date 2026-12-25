#include "vt.cpp"
// usage: vmain mode seed iters  < instances ; instance line: n k1 B1.. k2 B2..  [then for mode eval: D? w per common base]
// mode anneal: hill-climb weights on common bases to make number of good (e,vertex) zero. Prints best.
mt19937_64 rng;
struct Res{ vector<int> nv1,nv2,g1,g2; bool ok; };
int ONLY2=0; Mat M1,M2; Poly Q1,Q2; vector<int> V;
double evalw(const vector<ll>&w,Res&R,bool quick){ int n=M1.n; ll P[16]={0},D=0; for(size_t i=0;i<V.size();i++){D+=w[i];for(int j=0;j<n;j++)if(V[i]>>j&1)P[j]+=w[i];}
  R.nv1.assign(n,0);R.nv2=R.g1=R.g2=R.nv1; R.ok=true; double f=0; int ng=0,ne=0;
  for(int e=0;e<n;e++){ if(P[e]==0||P[e]==D)continue; Split::X x; x.fill(0); int k=0; for(int j=0;j<n;j++)if(j!=e){for(size_t i=0;i<V.size();i++)if((V[i]>>e&1)&&(V[i]>>j&1))x[k]+=w[i];k++;}
    int g=0; for(int side=ONLY2;side<2;side++){ Split S; S.init(side?M2:M1,P,D,e); S.prep(); vector<Split::X> out; long c=S.run(x,out); if(c<0){R.ok=false;} (side?R.nv2:R.nv1)[e]=out.size(); for(auto&v:out){bool gd;S.viol(v,side?Q1:Q2,gd); if(gd){(side?R.g2:R.g1)[e]++;g++;}} }
    double q=double(g)/max(1,R.nv1[e]+R.nv2[e]); f+=q; ne++; ng+=g; }
  return ng==0?-1:(ne?f/ne:9); }
int main(int c,char**v){ string mode=v[1]; if(mode=="eval2"){ONLY2=1;mode="eval";} if(mode=="anneal2"){ONLY2=1;mode="anneal";} rng.seed(atoi(v[2])); int iters=atoi(v[3]); int maxsup=c>4?atoi(v[4]):1000; string line; int id=-1; 
  while(getline(cin,line)){ id++; stringstream ss(line); int n,k; ss>>n>>k; vector<int> a(k); for(auto&x:a)ss>>x; ss>>k; vector<int> b(k); for(auto&x:b)ss>>x; M1.init(n,a);M2.init(n,b); Q1.C.clear();Q2.C.clear(); for(int S:M1.F)Q1.C.push_back({S,M1.R[S]}); for(int S:M2.F)Q2.C.push_back({S,M2.R[S]});
    set<int> sb(b.begin(),b.end()); V.clear(); for(int x:a)if(sb.count(x))V.push_back(x); if(V.size()<2)continue; int nv=V.size(); Res R;
    if(mode=="eval"){ vector<ll> w(nv); for(auto&x:w)ss>>x; double f=evalw(w,R,false); printf("%d f=%.3f ok=%d |",id,f,R.ok); for(int e=0;e<n;e++)printf(" %d:%d/%d,%d/%d",e,R.g1[e],R.nv1[e],R.g2[e],R.nv2[e]); puts(""); continue; }
    auto rw=[&]()->ll{int t=rng()%4; return t==0?1+rng()%5:t==1?1+rng()%40:t==2?1+rng()%300:1+rng()%2000;};
    int its=0; double best=1e18; vector<ll> bw; bool allok=true; int restarts=0;
    vector<ll> w0; {ll z;while(ss>>z)w0.push_back(z);} while(its<iters&&best>=0){ restarts++; vector<ll> w(nv,0); int sup=2+rng()%min(nv-1,maxsup); for(int i=0;i<sup;i++)w[rng()%nv]=rw(); if((int)w0.size()==nv){w=w0; for(auto&x:w)x=x*50+rng()%(restarts*3);}  double f=evalw(w,R,false); if(R.nv2==vector<int>(n,0)){its++;continue;} allok&=R.ok; its++; int st=0;
      if(f<best){best=f;bw=w;} while(its<iters&&st<60&&best>=0){ vector<ll> u=w; int nm=1+rng()%2; while(nm--){int i=rng()%nv; int t=rng()%4; if(t==0)u[i]=0; else if(t==1)u[i]=rw(); else if(t==2)u[i]=u[i]*(1+rng()%3)+rng()%3; else u[i]=u[i]/2+rng()%2;} int sp=0;for(ll x:u)sp+=x>0; if(sp<2||sp>maxsup){st++;continue;} double g=evalw(u,R,false);its++; bool any=false;for(int e=0;e<n;e++)any|=R.nv2[e]>0; if(!any)continue; allok&=R.ok; if(g<=f){ if(g<f)st=0;else st++; f=g;w=u; if(f<best){best=f;bw=w;} } else st++; } }
    printf("%d n=%d |V|=%d best=%.3f ok=%d %s w=",id,n,nv,best,allok,best<0?"FAIL":"holds"); for(ll x:bw)printf("%lld ",x); puts(""); fflush(stdout); } }
