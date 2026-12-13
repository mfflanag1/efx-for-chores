// Independent reconstruction for the size-two deficiency case.
#include <algorithm>
#include <array>
#include <fstream>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
using W=vector<int>;
ifstream in("w"), extra("extras");
long rows=0, gen=0, shortcases=0, hardest=0, actual=0, del=0, protect=0;
void require(bool ok){if(!ok)throw runtime_error("bad coverage, record or inequality");}
void check(W b,string word,bool unit,bool placeholder){
 require(word.size()==b.size());
 if(placeholder)require(word.back()>='4');
 for(char who:word)require(who>='0'&&who<='5');
 for(int i=0;i<6;i++)for(int hi=1;hi<=2;hi++){
  int load[6]={};
  for(int j=0;j<b.size();j++)load[word[j]-48]+=hi-(b[j]>>i&1);
  if(unit&&i<4)for(int v:load){require(load[i]-(hi-1)<=v);protect++;}
  for(int j=0;j<b.size();j++)if(word[j]-48==i)for(int v:load){
   require(load[i]-(hi-(b[j]>>i&1))<=v);del++;
  }
 }
}
bool can_match(array<int,4> adj,int i,int used){
 if(i==4)return true;
 int available=adj[i]&~used;
 for(;available;available&=available-1)if(can_match(adj,i+1,used|(available&-available)))return true;
 return false;
}
bool canonical(const W&b){
 array<int,4> adj{},d{},p{0,1,2,3};
 for(int i=0;i<4;i++){
  for(int j=0;j<b.size();j++)if(b[j]>>i&1)adj[i]|=1<<j;
  d[i]=__builtin_popcount(adj[i]);if(!d[i]||(i&&d[i]<d[i-1]))return false;
 }
 if(!can_match(adj,0,0))return false;
 while(next_permutation(p.begin(),p.end())){
  bool same=true;for(int i=0;i<4;i++)same&=d[p[i]]==d[i];if(!same)continue;
  W trial=b;
  for(int&x:trial){
    int z=0;for(int i=0;i<4;i++)z|=((x>>i)&1)<<p[i];
    x=z;
  }
  sort(trial.begin(),trial.end());if(trial<b)return false;
 }
 return true;
}
void consume(W b,int t){
 string token;require(bool(in>>token));rows++;
 if(token!="*"){
  if(t)b.push_back(63);
  check(b,token,true,t);gen++;return;
 }
 require(b[3]==0);
 if(b.size()+t<=12){shortcases++;return;}
 require(t==1&&b.size()==12);hardest++;
 for(int x=16;x<64;x++)if(__builtin_popcount(x)<=4){
  W y=b;y.push_back(x);
  require(bool(extra>>token));check(y,token,false,false);actual++;
 }
}
void inventory(W&b,int n){
 if(b.size()==n){if(canonical(b)){consume(b,0);consume(b,1);}return;}
 int first=b.empty()?0:b.back();
 if(b.size()>=5)first=max(1,first);
 for(int x=first;x<16;x++){b.push_back(x);inventory(b,n);b.pop_back();}
}
int main(){
 W b;
 for(int n=7;n<=12;n++){inventory(b,n);cout<<n<<" rows "<<rows<<" generic "<<gen<<" small "<<shortcases<<" size13 "<<hardest<<" explicit "<<actual<<endl;}
 string end;require(!(in>>end)&&in.eof()&&!(extra>>end)&&extra.eof());
 cout<<del<<" deletions "<<protect<<" protected PASS"<<endl;
}
