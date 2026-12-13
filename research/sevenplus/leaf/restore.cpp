// The batch need not be the last one removed. Work backwards only when proving its possible labels.
#include "proof.hpp"
#include <iostream>
#include <array>
#include <map>
#include <set>
using namespace std;
long long freshCount,reps,sets,placeholder,swaps,eliminated,leaves,mass,joins,weak,sole;
int h,z;
array<string,6> cand;
int bits[6];
string initial;
set<W> pending;
long long requests=0,singles=0,doubles=0,groups=0,noRemoval=0;
#include "restore.hpp"

// With three empty masks left and H full, at most two batches were removed.
// If one admits protection, choose it. Otherwise both are on this list.
void finish(){
 if(pending.empty())return;
 groups++;
 for(auto&k:pending){
  require(prove(initial+k,0,0,false));singles++;
  for(auto&l:pending)if(k<=l){
   require(prove(initial+k+l,0,0,false));doubles++;
  }
 }
 pending.clear();
}
bool swapout(const W&a,int i,int x){
 for(int j=0;j<a.size();j++)if(!(a[j]&~h)&&(i==5||(a[j]>>i&1))){
  W b=a;b[j]=x;
  if(prove(b,0,0,true,1)){swaps++;return true;}
 }
 return false;
}
void examine(W a){
 sets++;
 int v=pop(h);
 if(z){
  W b=a+W(6-v,0);
  if(prove(b,h,h,true,1)){placeholder++;return;}
  if(fullsolve(a,0,h,31)){
   validate(b,h,h,true,digits(b,h));placeholder++;return;
  }
 }
 int n=0;
 for(int i=0;i<=5;i++)if(i==5?!z:((h>>i)&1)){
  W row;
  for(int x=0;x<=30;x++)if(!(x&~h)&&(i==5||(x>>i&1))&&!swapout(a,i,x))row+=char(x);
  if(row.empty()){eliminated++;return;}
  for(int k=0;k<(i==5?6-v:1);k++){cand[n]=row;bits[n++]=i==5?0:1<<i;}
 }
 if(z)while(n<6){cand[n]=W(1,0);bits[n++]=0;}
 require(n==6);
 long long ways=1;
 for(int i=0;i<6;i++){
  for(int j=i+1;j<6;j++)if((!bits[j]&&bits[i])||((!bits[j])==(!bits[i])&&cand[j].size()<cand[i].size())){
   swap(cand[i],cand[j]);swap(bits[i],bits[j]);
  }
  ways*=cand[i].size();
 }
 recent.clear();auto start=mass;dfs(a,0,h,ways);require(mass==start+ways);
}
int main(int argc,char**argv){
 require(argc==3);
 string line;long long pos=0;
 while(cin>>line){
  if((pos++%stoi(argv[2]))!=stoi(argv[1]))continue;
  reps++;initial=decode(line);z=count(initial.begin(),initial.end(),0);
  if(initial.size()>12){require(prove(initial,0,0,false));noRemoval++;}
  if(z>4)continue;
  if(!z){
   require(count(initial.begin(),initial.end(),16)>=3);
   require(fullsolve(initial,0,0,16));W w=digits(initial,0);
   validate(initial,0,0,false,w);
   for(int hi=1;hi<=2;hi++){
    int c[6]={};
    for(int i=0;i<w.size();i++)c[int(w[i])]+=hi-((initial[i]>>4)&1);
    for(int x:c)require(c[4]-(hi-1)<=x);
   }
   sole++;
  }
  for(h=1;h<32;h++)if(z?pop(h)>z:((h&16)&&h!=16))examine(initial);
  finish();
 }
 require(cin.eof());
 require(certificates==placeholder+swaps+joins+leaves-requests+sole+noRemoval+singles+doubles);
 cerr<<"reps "<<reps<<" H "<<sets<<" templates "<<placeholder<<" eliminated "<<eliminated<<" joins "<<joins<<" leaves "<<leaves<<" mass "<<mass<<" swaps "<<swaps<<" weak "<<weak<<" fresh "<<freshCount<<" sole "<<sole<<" long "<<noRemoval<<" postponed "<<requests<<" groups "<<groups<<" singles "<<singles<<" doubles "<<doubles<<" validated "<<certificates<<" deletions "<<comparisons<<" units "<<units<<endl;
}
