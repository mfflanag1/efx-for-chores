// Optional independent cross-check of the sparse-complement lemma.
// Labels are masks of low agents. A pile is a mask of item positions.
#include <cstdint>
#include <algorithm>
#include <array>
#include <iostream>
#include <stdexcept>
#include <vector>
using namespace std;
using A=array<int,5>;
using U=uint64_t;
int pop(int n){return __builtin_popcount(unsigned(n));}
void need(bool condition){if(!condition)throw runtime_error("invalid witness");}
int k,m,upper;
A cheap{},degree{};
array<int,12> labels{};
vector<A> partitions[3];
struct Stats{
 U generated=0,passed=0,solved[3]{},tests=0;
} stats;
void pairings(int e,A p,int j,int left){
 if(!left){partitions[e].push_back(p);return;}
 int a=left&-left;
 for(int w=left^a;w;w&=w-1){
  int b=w&-w;p[j]=a|b;pairings(e,p,j+1,left^p[j]);
 }
}
void initialize(int e){
 int all=(1<<(2*k+e))-1;

 if(e==2){
   for(int t=all;t;t--)if(pop(t)==4){A p{};p[k-1]=t;pairings(2,p,0,all^t);}
 }
 for(int t=all;t;t--)if(pop(t)==3){
  A p{};p[k-1]=t;
  if(e==1){pairings(1,p,0,all^t);continue;}
  for(int u=all^t;u;u=(u-1)&(all^t))if(pop(u)==3&&u>t){
   p[k-2]=u;pairings(2,p,0,all^t^u);
  }
 }
}
A owner{};
bool match(int pos,const A& options,int left){
 if(pos==k)return true;
 for(int w=options[pos]&left;w;w&=w-1){
  int bit=w&-w;owner[pos]=__builtin_ctz(bit);
  if(match(pos+1,options,left^bit))return true;
 }
 return false;
}
void verify(int e,const A& p){
 int n=2*k+e,seen=0;
 for(int i=0;i<k;i++){
  int own=p[owner[i]];
  need(!(seen&own)&&2<=pop(own)&&pop(own)<=4);
  seen|=own;
  for(int price=0;price<=1;price++){
   auto cost=[&](int mask){
    int z=0;
    for(int j=0;j<n;j++)if(mask>>j&1)z+=(labels[j]>>i&1)?price:price+1;
    return z;
   };
   for(int t=own;t;t&=t-1){
    int after=cost(own^(t&-t));
    need(after<=2*(price+1));
    for(int j=0;j<k;j++){
     need(after<=cost(p[j]));stats.tests++;
    }
   }
  }
 }
 need(seen==(1<<n)-1);
}
bool assign(int e){
 for(const auto &p:partitions[e]){
  A options{};
  int n=0;
  for(int i=0;i<k;i++){
   int lows=cheap[i];
   int choices=0;
   {
    // For each hypothetical owner compare both endpoint costs to the
    // cheapest pile in her view after removal of her cheapest chore.
    int minimum=5,two=8;
    for(int j=0;j<k;j++){
     int h=pop(p[j]&~lows);minimum=min(minimum,h);two=min(two,h+pop(p[j]));
    }
    for(int j=0;j<k;j++){
     int t=pop(p[j]),h=pop(p[j]&~lows);h-=h==t;
     if(h<=minimum&&t+h-1<=two&&h<=2&&t+h-1<=4)choices|=1<<j;
    }
   }
   if(!choices)break;
   options[i]=choices;n++;
  }
  if(n==k&&match(0,options,(1<<k)-1)){verify(e,p);return true;}
 }
 return false;
}
void profile(){
 stats.generated++;
 for(int i=0;i<k;i++){
  degree[i]=pop(cheap[i]);
  if(degree[i]<2||(i&&degree[i]<degree[i-1]))return;
 }
 int duplicate=0,unionMask=0;
 for(int i=0;i<k;i++){
  int size=count(cheap.begin(),cheap.begin()+k,cheap[i]);
  duplicate+=size-1;
  if(duplicate>2)return;
  unionMask|=cheap[i];
 }
 if(pop(unionMask)<k+1)return;
 if(count(cheap.begin(),cheap.begin()+k,unionMask)==2){
  for(int i=0;i<k;i++)if(cheap[i]!=unionMask&&pop(unionMask)-degree[i]<3)return;
 }
 stats.passed++;
 // e=1 keeps the original H triple. e=2 appends one more empty label.
 for(int e=1;e<=min(k,2);e++)if(assign(e)){stats.solved[e]++;return;}
 throw runtime_error("no completion");
}
void enumerate(int j,int lower){
 if(j==m){profile();return;}
 for(int v=lower;v<=upper;v++){
  labels[j]=v;
  for(int x=v;x;x&=x-1)cheap[__builtin_ctz(x)]|=1<<j;
  enumerate(j+1,v);
  for(int x=v;x;x&=x-1)cheap[__builtin_ctz(x)]^=1<<j;
 }
}
int main(){
 for(k=1;k<=5;k++){
  m=2*k+1;upper=(1<<k)-1;
  stats={};cheap={};labels={};
  for(int e=1;e<=min(k,2);e++){partitions[e].clear();initialize(e);}
  // Fill the first positions with the number of empty items guaranteed
  // by k+3 nonempty occurrences. Allow more zeros in the enumeration.
  enumerate(max(0,m-k-3),0);
  need(stats.passed==stats.solved[1]+stats.solved[2]);
  cout<<"k "<<k<<" generated "<<stats.generated<<" admissible "<<stats.passed
      <<" retained "<<stats.solved[1]<<" shortened "<<stats.solved[2]<<" comparisons "<<stats.tests<<endl;
 }
 cout<<"PASS"<<endl;
}
