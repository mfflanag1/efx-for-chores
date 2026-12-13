#include <iostream>
#include <fstream>
#include <algorithm>
#include <vector>
#include <array>
#include <string>
#include <cstdint>
#include <ctime>
using namespace std;
// Low r bits are the deficient side. Other active bits are the complement.
int rankR,lowMask;
int deg[5],cnt[32],used[16];
unsigned reach[16];
const unsigned digit[]={0x55555555u,0x33333333u,0xf0f0f0fu,0xff00ffu,0xffffu};
unsigned add(unsigned v,int x){
 unsigned a=v;
 for(int z=x;z;z&=z-1){int i=__builtin_ctz(z);a|=(v&digit[i])<<(1<<i);}
 return a;
}
struct Map{array<int,5> id;array<int,32> map;};
vector<Map> maps;
bool canonical(int n){
 if(!(reach[n]>>31))return false;
 for(int i=1;i<5;i++)if(i!=rankR&&deg[i]<deg[i-1])return false;
 for(auto &tab:maps){
  bool same=true;for(int i=0;i<5;i++)if(deg[i]!=deg[tab.id[i]]){same=false;break;}
  if(same)for(int j=1;j<=30;j++)if(cnt[j]!=cnt[tab.map[j]]){if(cnt[j]<cnt[tab.map[j]])return false;break;}
 }
 // deficit witness can always be chosen with complement doubly matchable.
 if(rankR>0&&rankR<5){
  for(int s=1<<rankR;s<32;s+=1<<rankR){
   int num=0;for(int a=0;a<n;a++)num+=!!((used[a]&s)&&!(used[a]&lowMask));
   if(num<2*__builtin_popcount(s))return false;
  }
 }
 return true;
}
void take(int n,int z);
void generate(int i,int a,int b,int start,int z){
 if(a+b==0){if(canonical(i))take(i,z);return;}
 int step=(a?1:(1<<rankR));
 for(int x=start;x<=30;x+=step){
  if(a&&!(x&lowMask))continue;
  if(x==0&&z>=5)continue;
  used[i]=x;reach[i+1]=add(reach[i],x);cnt[x]++;
  for(int j=0;j<5;j++)deg[j]+=(x>>j)&1;
  if(a)generate(i+1,a-1,b,a==1?0:x,z);
  else generate(i+1,0,b-1,x,z+(x==0));
  for(int j=0;j<5;j++)deg[j]-=(x>>j)&1;
  cnt[x]--;
 }
}
void run(int r,int n){
 rankR=r;lowMask=(1<<r)-1;maps.clear();reach[0]=1;
 array<int,5> p{0,1,2,3,4};
 while(next_permutation(p.begin(),p.end())){
  bool same=true;for(int i=0;i<r;i++)if(p[i]>=r)same=false;
  if(!same)continue;
  Map a{};a.id=p;
  for(int x=0;x<=30;x++)for(int j=0;j<5;j++)a.map[x]|=((x>>j)&1)<<p[j];
  maps.push_back(a);
 }
 if(!r)generate(0,0,n,0,0);
 else for(int a=n+r-10;a<=2*r-1;a++)generate(0,a,n-a,1,0);
}
