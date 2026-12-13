// Independent review of struct/{bulk,residual}.txt. C++17, run from close/.
#include <algorithm>
#include <array>
#include <iostream>
#include <fstream>
#include <map>
#include <set>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
using V=vector<int>;
ifstream bulk("../struct/bulk.txt"),res("../struct/residual.txt");
map<pair<int,int>,vector<V>> all;
int l;
long countK[4],ex[4],alt[4],deletions=0,protectedChecks=0;
void require(bool v){if(!v)throw runtime_error("bad record");}
void check(V w,string ans){
 require(w.size()==ans.size());
 for(int i=0;i<6;i++)for(int hi:{1,2}){
  int low=hi-1;
  int load[6]={};
  for(int k=0;k<w.size();k++){
   int p=ans[k]-48;require(p>=0&&p<6);load[p]+=w[k]>>i&1?low:hi;
  }
  for(int j=0;j<6;j++){
   if(i<l){require(load[i]-low<=load[j]);protectedChecks++;}
   for(int k=0;k<w.size();k++)if(ans[k]-48==i){
    require(load[i]-(w[k]>>i&1?low:hi)<=load[j]);deletions++;
   }
  }
 }
}
bool inject(const V& rows,int k,int used){
 if(k==rows.size())return true;
 for(int mask=rows[k]&~used;mask;mask&=mask-1)
  if(inject(rows,k+1,used|(mask&-mask)))return true;
 return false;
}
void special(V& y,int n,vector<V>& out){
 if(y.size()==n){
  if(!inject(y,0,(1<<l)-1))return;
  // A permutation of S rearranges its binary incidence rows across columns.
  array<int,6> p={0,1,2,3,4,5};
  do{
   V z=y;for(int &t:z){int w=0;for(int i=0;i<6;i++)w|=((t>>p[i])&1)<<i;t=w;}
   sort(z.begin(),z.end());if(z<y)return;
  }while(next_permutation(p.begin()+l,p.end()));
  out.push_back(y);return;
 }
 for(int t=y.empty()?1<<l:y.back();t<64;t++)if(__builtin_popcount(t)<=4){
  y.push_back(t);special(y,n,out);y.pop_back();
 }
}
void verify(V &b,int n){
 if(b.size()<n){
  for(int u=b.empty()?0:b.back();u<(1<<l);u++){
   b.push_back(u);verify(b,n);b.pop_back();
  }
  return;
 }
 if(!b[5])return;
 V rows(l);
 for(int i=0;i<l;i++)for(int k=0;k<n;k++)rows[i]|=((b[k]>>i)&1)<<k;
 if(!inject(rows,0,0))return;
 for(int t=0;t<6-l;t++){
  string ans;require(bool(bulk>>ans));countK[l]++;
  if(ans!="*"){
   V w=b;w.resize(n+t,63);check(w,ans);
   set<int> who;
   for(int j=n;j<n+t;j++){int x=ans[j]-48;require(x>=l&&who.insert(x).second);}
  }else{
   ex[l]++;auto &z=all[{l,t}];
   if(z.empty()){V y;special(y,t,z);require(!z.empty());}
   for(auto &v:z){
    V w=b;for(int u:v){int x;require(bool(res>>x)&&x==u);w.push_back(x);}
    require(bool(res>>ans));check(w,ans);alt[l]++;
   }
  }
 }
}
int main(){
 require(bool(bulk)&&bool(res));
 for(l=1;l<=3;l++){
  V b;for(int n=6;n<=11;n++)verify(b,n);
  cout<<"R="<<l<<" keys="<<countK[l]<<" markers="<<ex[l]<<" special="<<alt[l]<<endl;
 }
 string x;require(!(bulk>>x)&&!(res>>x));
 cout<<"individual comparisons "<<deletions<<" unit comparisons "<<protectedChecks<<" PASS\n";
}
