// Standalone verification. Reconstruct both domains and check all inequalities.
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
using Map=array<int,64>;
long keys,marks,request,generic,actual,patch,repair,del,protect;
int l,k,p;
vector<Map> renameS;
vector<W> tails;
ifstream bulk,extra,bare("p2"),restored("p3");
void require(bool good){if(!good)throw runtime_error("invalid proof table or coverage");}
string getword(ifstream&in){ string w;require(bool(in>>w));return w; }
void endfile(ifstream&in){ string w;require(!(in>>w)&&in.eof());in.close(); }
void check(const W &b,string owners,int protected_count){
 require(owners.size()==b.size());
 for(char who:owners)require('0'<=who&&who<='5');
 for(int i=0;i<6;i++)for(int hi=1;hi<=2;hi++){
  int cost[6]={};
  for(int j=0;j<b.size();j++)cost[owners[j]-'0']+=hi-((b[j]>>i)&1);
  for(int rival:cost){
   if(i<protected_count){require(cost[i]-(hi-1)<=rival);protect++;}
   for(int j=0;j<b.size();j++)if(owners[j]=='0'+i){
    require(cost[i]-(hi-((b[j]>>i)&1))<=rival);del++;
   }
  }
 }
}
void checkOwners(const string&w,int a,int b){
 require(w.size()>=b-a);
 string s=w.substr(w.size()-(b-a));sort(s.begin(),s.end());
 for(int i=a;i<b;i++)require(s[i-a]=='0'+i);
}
void genT(W&v,int low){
 if(v.size()<k){
  for(int m=low;m<64;m++)if(__builtin_popcount(m)<=4){
   if(k>2&&__builtin_popcount(m>>l)<2)continue;
   v.push_back(m);genT(v,m);v.pop_back();
  }
  return;
 }
 for(int a=p;a<64;a+=p){
  int h=__builtin_popcount(a),c=0;for(int m:v)c+=!!(a&m);
  if(c<h+(h>=2&&h<k))return;
 }
 for(const auto&tab:renameS){
  W r=v;for(int&x:r)x=tab[x];sort(r.begin(),r.end());if(r<v)return;
 }
 tails.push_back(v);
}
bool match(const W&adj,int i,int used){
 if(i==l)return true;
 for(int m=adj[i]&~used;m;m&=m-1)if(match(adj,i+1,used|(m&-m)))return true;
 return false;
}
bool use(const W&b){
 W adj(l),d(l),a(l);iota(a.begin(),a.end(),0);
 for(int i=0;i<l;i++){
  for(int j=0;j<b.size();j++)if((b[j]>>i)&1)adj[i]|=1<<j;
  d[i]=__builtin_popcount(adj[i]);if(!d[i]||(l==4&&i&&d[i]<d[i-1]))return false;
 }
 if(!match(adj,0,0))return false;
 if(l==4)while(next_permutation(a.begin(),a.end())){
  bool same=true;for(int i=0;i<l;i++)same&=d[a[i]]==d[i];if(!same)continue;
  W r=b;
  for(int&x:r){int y=0;for(int i=0;i<l;i++)y|=((x>>i)&1)<<a[i];x=y;}
  sort(r.begin(),r.end());if(r<b)return false;
 }
 return true;
}
void consume(const W&b){
 keys++;string word=getword(bulk);
 if(word!="*"){
  W r=b;r.insert(r.end(),k,63);
  checkOwners(word,l,6);check(r,word,l);generic++;return;
 }
 marks++;
 for(const W&t:tails){
  W r=b;r.insert(r.end(),t.begin(),t.end());request++;
  string w=getword(extra);
  if(w!="*"){check(r,w,l);actual++;continue;}
  require(l==4&&b[2]==0);
  check(r,getword(bare),0);patch++;
  if(b[3]!=0){
   r.insert(r.begin(),2,0);r.insert(r.end(),4,15);
   w=getword(restored);checkOwners(w,0,4);check(r,w,0);repair++;
  }
 }
}
void inventory(W&b,int n){
 if(b.size()==n){if(use(b))consume(b);return;}
 int start=b.empty()?0:b.back();
 if(b.size()>=5)start=max(1,start);
 for(int x=start;x<p;x++){b.push_back(x);inventory(b,n);b.pop_back();}
}
int main(){
 for(l=1;l<=4;l++){
  k=6-l;p=1<<l;W perm(6);iota(perm.begin(),perm.end(),0);
  renameS.clear();tails.clear();
  do{
   Map a{};for(int m=0;m<64;m++)for(int i=0;i<6;i++)a[m]|=((m>>i)&1)<<perm[i];
   renameS.push_back(a);
  }while(next_permutation(perm.begin()+l,perm.end()));
  W v;genT(v,p);require(!tails.empty());
  bulk.open(l==4?"w":"g"+to_string(l));extra.open(l==4?"extras":"ex"+to_string(l));
  long b0=keys,m0=marks,r0=request;
  for(int m=6+(l==4);m<=11+(l==4);m++)inventory(v,m);
  cout<<"k "<<k<<" bulk "<<keys-b0<<" markers "<<marks-m0<<" tails "<<tails.size()<<" requests "<<request-r0<<endl;
  endfile(bulk);endfile(extra);
 }
 endfile(bare);endfile(restored);
 cout<<"bulk "<<keys<<" generic "<<generic<<" markers "<<marks<<" actual protected "<<actual
     <<" unpeeled "<<patch<<" one batch "<<repair<<" deletions "<<del<<" protected "<<protect<<" PASS"<<endl;
}
