// Second check for mixedpaving_REPORT.md, no code shared with facts.py. Works on actual random matroids.
//  line : sparse paving A in the band and paving B, both random. Halves on both nodes, all orientations. Tests the lines
//         in Lemma 50(1): for the choices of the proof at most one member is forbidden on B, and on A at most one is forbidden,
//         at most one is a complement of a row (even), and every row blocks at most two (odd).
//  pairs, hard: fact (E) on random paving matroids, and on ones built to forbid many pairs.
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <random>
#include <vector>
#include <algorithm>
using namespace std; typedef unsigned U; mt19937 R; int rnd(int n){return R()%n;} int pc(U x){return __builtin_popcount(x);}
struct Pav{int n,r;vector<U> h; bool bad(U w)const{for(U k:h)if(!(w&~k))return true;return false;}};
Pav gen(int n,int r,bool sparse){Pav P{n,r,{}};vector<int>p(n);for(int i=0;i<n;i++)p[i]=i;int cap=1+rnd(60);
 for(int t=0;t<300&&(int)P.h.size()<cap;t++){int z=sparse?r:t<40?r+rnd(n-r-1):r;shuffle(p.begin(),p.end(),R);U m=0;for(int i=0;i<z;i++)m|=1u<<p[i];bool ok=true;for(U k:P.h)ok=ok&&pc(k&m)<=r-2;if(ok)P.h.push_back(m);}return P;}
// w = {0..r-1}, exchanges i -> r+i; rows are chosen to contain traces after two or three exchanges
Pav hard(int r){Pav P{2*r,r,{}};U w=(1u<<r)-1;for(int t=0;t<40;t++){int m=0;do m=rnd(8);while(pc(m)<2);U x=w;for(int i=0;i<3;i++)if(m>>i&1)x^=1u<<i|1u<<(r+i);if(rnd(2))x|=1u<<rnd(2*r);bool ok=(w&~x)!=0;for(U k:P.h)ok=ok&&pc(k&x)<=r-2;if(ok)P.h.push_back(x);}return P;}
U pick(int n,int r){vector<int>p(n);for(int i=0;i<n;i++)p[i]=i;shuffle(p.begin(),p.end(),R);U m=0;for(int i=0;i<r;i++)m|=1u<<p[i];return m;}
// a trace that is close to the complement of a row, so that rows matter
U near(const Pav&P){U E=(1u<<P.n)-1;for(;;){U w;if(!P.h.empty()&&rnd(4)){w=E&~P.h[rnd(P.h.size())];for(int t=rnd(3);t--;){U o=E&~w;int a,b;do a=rnd(P.n);while(!(w>>a&1));do b=rnd(P.n);while(!(o>>b&1));w^=1u<<a|1u<<b;}while(pc(w)>P.r)w&=w-1;while(pc(w)<P.r){int b=rnd(P.n);w|=1u<<b;}}else w=pick(P.n,P.r);if(!P.bad(w))return w;}}
int main(int c,char**v){R.seed(atoi(v[2]));long N=atol(v[3]),bad=0,tests=0,touched=0;
 if(!strcmp(v[1],"hard")){long three=0;for(;N--;){int r=3+rnd(6);Pav P=hard(r);U w=(1u<<r)-1;if(P.bad(w))continue;auto e=[&](int m){U x=w;for(int i=0;i<3;i++)if(m>>i&1)x^=1u<<i|1u<<(r+i);return P.bad(x);};int f=e(3)+e(5)+e(6);tests++;touched+=f>0;three+=f==3;bad+=f==3&&e(7);}printf("all three pairs forbidden %ld times; ",three);}
 else if(!strcmp(v[1],"pairs")){for(;N--;){int r=4+rnd(4),n=2*r+rnd(3);Pav P=gen(n,r,false);for(int t=0;t<20;t++){U w=near(P);vector<int>a,b;for(int i=0;i<n;i++)(w>>i&1?a:b).push_back(i);shuffle(a.begin(),a.end(),R);shuffle(b.begin(),b.end(),R);
    auto e=[&](int m){U x=w;for(int i=0;i<3;i++)if(m>>i&1)x^=1u<<a[i]|1u<<b[i];return P.bad(x);};int f=e(3)+e(5)+e(6);tests++;touched+=f>0;bad+=f==3&&e(7);}}}
 else for(;N--;){int r=8+rnd(3),n=2*r-1+rnd(3);Pav A=gen(n,r,true);int rb=9+rnd(2),nb=2*rb+rnd(3)-(rnd(2)?2:0);Pav B=gen(nb,rb,false);U EA=(1u<<n)-1;
   for(int t=0;t<10;t++){U va=near(A),vb=near(B);bool flip=rnd(2);   // flip: halves that remove on B remove on A too
     vector<int> ra,aa,rB,aB;for(int i=0;i<n;i++)(va>>i&1?ra:aa).push_back(i);for(int i=0;i<nb;i++)(vb>>i&1?rB:aB).push_back(i);for(auto*x:{&ra,&aa,&rB,&aB})shuffle(x->begin(),x->end(),R);
     int k=min({ra.size(),aa.size(),rB.size(),aB.size()}); if(k<8)continue; k=8; vector<int>&Y=flip?ra:aa,&Z=flip?aa:ra; // y: removes rB[y], on A uses Y[y]; z: adds aB[z], on A uses Z[z]
     auto TA=[&](initializer_list<int>y,initializer_list<int>z){U w=va;for(int i:y)w^=1u<<Y[i];for(int i:z)w^=1u<<Z[i];return w;};
     auto TB=[&](initializer_list<int>y,initializer_list<int>z){U w=vb;for(int i:y)w^=1u<<rB[i];for(int i:z)w^=1u<<aB[i];return w;};
     if(n==2*r){ // two pairs; take every row as H
       for(U H:A.h){int h=pc(va&H);if(h>3&&rnd(3))continue;auto clean=[&](int e){return h>3||((va>>e&1)?!(H>>e&1):(H>>e&1)!=0);};vector<int>cy,cz;for(int i=0;i<k;i++){if(clean(Y[i]))cy.push_back(i);if(clean(Z[i]))cz.push_back(i);}
         if(cy.size()<5||cz.size()<2){bad+=1;continue;} int z1=cz[0],z2=cz[1],y1=-1;for(int y:cy)if(!B.bad(TB({y},{z1}))){y1=y;break;} if(y1<0||B.bad(TB({y1},{z1}))){bad++;continue;}
         int fa=0,co=0,fb=0,lo=0,g=0;for(int y:cy)if(y!=y1){U wa=TA({y1,y},{z1,z2});bool x=A.bad(wa),cc=false;for(U K:A.h)cc|=wa==(EA&~K);bool b=B.bad(TB({y1,y},{z1,z2}));fa+=x;co+=cc;fb+=b;lo+=pc(wa&H)<2;g+=!x&&!cc&&!b;}
         tests++;touched+=fa+co+fb>0;bad+=fa>1||co>1||fb>1||lo>0||g<1;}}
     else{int exc=0;for(int z=0;z<k;z++){int fa=0,fb=0,most=0;for(int y=0;y<k;y++){fa+=A.bad(TA({y},{z}));fb+=B.bad(TB({y},{z}));}
         for(U K:A.h){int m=0;for(int y=0;y<k;y++){U w=TA({y},{z});m+=pc(w&K)==(n==2*r+1?0:1);}most=max(most,m);}
         exc+=most>2;tests++;touched+=fa+fb>0||most>0;bad+=fa>1||fb>1;}bad+=exc>1;}}}
 printf("%s seed %s: tests %ld, with a forbidden or blocked member %ld, failures %ld\n",v[1],v[2],tests,touched,bad);return bad>0;}
