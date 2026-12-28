// Rank four, ninth point of maximum base incidence.
#define main unused_enumerate
#include "../../../matroids/eight/enumerate.cpp"
#undef main
#include <cassert>
#include <iostream>
using namespace std;

int main(){
 vector<U> T;
 for(U x=0;x<512;x++) if(pc(x)==4) T.push_back(x);
 string line;
 set<pair<L,L>> seen;
 long simple=0,raw=0,three=0;
 while(cin>>line){
  assert(line.size()==70);
  Mat A{8,vector<char>(256)};
  bool ok=true;
  for(int x=0;x<256;x++){
   for(int j=0;j<70;j++) if(line[j]=='1')
    A.r[x]=max<int>(A.r[x],pc(x&T[j]));
   if(pc(x)==2 && A.r[x]<2) ok=false;
  }
  if(!ok) continue;
  simple++;
  auto H=flats(A,3);
  assert(H.size()<=56);
  vector<L> pencils;
  L cover[256]={};
  for(int x=0;x<256;x++)
   for(int i=0;i<int(H.size());i++) if(!(x&~H[i])) cover[x]|=1ull<<i;
  for(U g:flats(A,2)) pencils.push_back(cover[g]);
  int deg[8]={};
  for(U b:T) if(b<256 && A.r[b]==4){
   for(int i=0;i<8;i++) deg[i]+=b>>i&1;
  }
  vector<U> triples;
  for(U x=0;x<256;x++) if(pc(x)==3 && A.r[x]==3) triples.push_back(x);
  function<void(L,L)> extend=[&](L s,L ban){
   int lack[8]={};
   for(U x:triples) if(!(cover[x]&s))
    for(int i=0;i<8;i++) lack[i]+=!(x>>i&1);
   for(int i=0;i<8;i++) if(lack[i]<deg[i]) return;
   Mat B{9,A.r}; B.r.resize(512);
   for(int x=0;x<256;x++) B.r[x|256]=A.r[x]+bool(cover[x]&~s);
   raw++;
   bool good=true;
   for(int x=1;x<256;x++) if(B.r[x]+B.r[511^x]<4+min({2,pc(x),9-pc(x)})){good=false;break;}
   if(good){
    three++;
    M128 m=canon(B,T).m;
    if(seen.emplace(L(m>>64),L(m)).second && sbo(B)){
     for(int i=0;i<126;i++) putchar('0'+int(m>>i&1));
     puts("");
    }
   }
   for(int i=0;i<int(H.size());i++) if(!((s|ban)>>i&1)){
    L t=s|1ull<<i, old;
    do{
     old=t;
     for(L q:pencils) if(__builtin_popcountll(q&t)>=2) t|=q;
    }while(old!=t);
    if(!(t&ban)) extend(t,ban);
    ban|=1ull<<i;
   }
  };
  extend(0,0);
 }
 cerr<<"simple deletions "<<simple<<" extensions "<<raw<<" three "<<three<<" unique "<<seen.size()<<endl;
}
