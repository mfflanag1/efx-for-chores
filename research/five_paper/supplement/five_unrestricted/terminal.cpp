#include <algorithm>
#include <string>
#include <iostream>
#include <fstream>
using namespace std;
string s,w;int F,cnt[5],high[5][5],m;
int low[5],offset[5];
bool ok(){
 for(int i=0;i<5;i++){
  if(!cnt[i])continue;
  int a=high[i][i]-(high[i][i]==cnt[i]&&!(F>>i&1));
  for(int j=0;j<5;j++){
   if(a>high[i][j]||cnt[i]-1+a>cnt[j]+high[i][j])return false;
  }
 }
 return true;
}
bool run(int k){
 if(k==m)return ok();
 int j=s[k]-65;
 for(int t=(k&&s[k]==s[k-1]?w[k-1]-48:0);t<5;t++){
  w[k]=48+t;cnt[t]++;
  for(int i=0;i<5;i++)if(!(j>>i&1))high[i][t]++;
  bool success=run(k+1);
  cnt[t]--;for(int i=0;i<5;i++)if(!(j>>i&1))high[i][t]--;
  if(success)return true;
 }
 return false;
}
int main(){
 for(auto n:{"lost","lost2"}){
  ifstream f(n);
  while(f>>s){
   m=s.size();F=s.substr(0,7)=="BBBBBBB";w=string(m,'0');
   if(!run(0)){cerr<<"miss "<<s<<"\n";continue;}
   cout<<s<<" "<<F<<" 2 1 1 0 "<<w<<"\n";
  }
 }
}
