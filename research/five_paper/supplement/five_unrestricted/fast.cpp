#include <algorithm>
#include <vector>
#include <array>
#include <string>
#include <iostream>
#include <fstream>
#include <cstdint>
#include <numeric>
#include <cstdio>
#include <cstdlib>
// Bounded search for a witness. Only the resulting digits enter the proof.
// The independent verifier recomputes costs and ignores all search/pruning choices.
using namespace std;
int m,h[5][5],n[5],item[32],owner[32],nodes,cap,order[32],rest[33][5];
int key[32];
bool solve(int k){
 if(k==m)return true;
 if(++nodes>cap)return false;
 int j=order[k],x=item[j];
 int sorted[5],rank[5];
 for(int t=0;t<5;t++){
  int f=n[t]*5+(!(x>>t&1))*9;
  int z=t;while(z&&rank[z-1]>f){rank[z]=rank[z-1];sorted[z]=sorted[z-1];z--;}
  sorted[z]=t;rank[z]=f;
 }
 for(int t:sorted){
  if(k&&item[order[k-1]]==x&&owner[order[k-1]]>t)continue;
  owner[j]=t;
  for(int i=0;i<5;i++)h[i][t]+=!(x>>i&1);
  n[t]++;
  // For each rival, bound how many items it needs before the owner
  // can have a minimal expensive count and unit trim at r=2.
  int todo=m-1-k;bool ok=true;
  int need[5]={};
  for(int i=0;i<5&&ok;i++){
   int hh=h[i][i],pay=hh+n[i]-1,high=0;
   for(int a=0;a<5;a++){
    int d=hh-h[i][a];
    high+=max(0,d);
    need[a]=max({need[a],d,(pay-n[a]-h[i][a]+1)/2});
   }
   if(high>rest[k+1][i])ok=false;
  }
  if(ok&&accumulate(need,need+5,0)<=todo&&solve(k+1))return true;
  n[t]--;
  for(int i=0;i<5;i++)h[i][t]-=!(x>>i&1);
  if(nodes>cap)return false;
 }
 return false;
}
bool check(const string&s,int budget,int style){
 m=s.size();nodes=0;cap=budget;
 for(int i=0;i<5;i++){n[i]=0;for(int a=0;a<5;a++)h[i][a]=0;rest[m][i]=0;}
 for(int i=0;i<m;i++){item[i]=s[i]-65;order[i]=i;}
 if(style)sort(order,order+m,[](int i,int j){return key[item[i]]==key[item[j]] ? i<j : key[item[i]]<key[item[j]];});
 for(int k=m-1;k>=0;k--)for(int i=0;i<5;i++)rest[k][i]=rest[k+1][i]+!(item[order[k]]>>i&1);
 return solve(0);
}
bool valid(){
 int cnt[5]={},hi[5][5]={};
 for(int j=0;j<m;j++){
  cnt[owner[j]]++;
  for(int i=0;i<5;i++)if(!(item[j]&1<<i))hi[i][owner[j]]++;
 }
 for(int i=0;i<5;i++)for(int j=0;j<5;j++)
  if(hi[i][i]>hi[i][j]||cnt[i]+hi[i][i]-1>cnt[j]+hi[i][j])return false;
 return true;
}
void prep(){for(int i=0;i<32;i++)key[i]=(__builtin_popcount(i)?__builtin_popcount(i):4)*32+i;}
