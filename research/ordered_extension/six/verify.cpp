// Exact direct check. Build with c++ -std=c++17 -O3 verify.cpp -o verify.
// No dependency on the discovery code, the subsidy algorithm or order of cores.
#include <algorithm>
#include <array>
#include <fstream>
#include <iostream>
#include <set>
#include <stdexcept>
#include <string>
using namespace std;
using Rows=array<int,6>;
set<Rows> covered[7];
long tested[7],valid[7],reps[7],checks=0;
long costs[7][18];
int maxima[7];
void ensure(bool b){if(!b)throw runtime_error("invalid coverage or record");}
bool minimal(const Rows &a,int k){
 // All input rows are already mixed. Test the exact negated conditions
 // after removing each coordinate, including collapse to two rows.
 int full=(1<<k)-1;
 if(a[0]==a[5])return false;
 bool third=false;
 for(int v:a)if(v!=a[0]&&v!=a[5])third=true;
 if(!third)return false;
 for(int bit=1;bit<=full;bit*=2){
  int use=full^bit;
  int first=-1,second=-1;
  bool mixed=true,many=false;
  for(int v:a){
   int x=v&use;
   if(!x||x==use){mixed=false;break;}
   if(first<0)first=x;
   else if(x!=first){
    if(second<0)second=x;
    else if(x!=second)many=true;
   }
  }
  if(mixed&&many)return false;
 }
 return true;
}
void enumerate(int k,Rows &a,int r=0){
 if(r<6){
  for(a[r]=(r?a[r-1]:1);a[r]<(1<<k)-1;a[r]++)enumerate(k,a,r+1);
  return;
 }
 ++tested[k];
 if(!minimal(a,k))return;
 ++valid[k];
 ensure(covered[k].count(a));
}
int main(){
 ifstream input("assignments.txt");ensure(input.good());
 int k;
 while(input>>k){
  ensure(3<=k&&k<=6);
  Rows a{},stock{};
  int n=(1<<k)-1,total=0,cap=0;
  for(int&v:a)ensure((input>>v)&&v>0&&v<n);
  ensure(is_sorted(a.begin(),a.end())&&minimal(a,k));
  ensure(!covered[k].count(a));reps[k]++;
  for(int i=0;i<k;i++){ensure((input>>stock[i])&&0<=stock[i]&&stock[i]<=17);total+=stock[i];cap=max(cap,stock[i]);}
  ensure(total>0&&total%6==0);
  maxima[k]=max(maxima[k],cap);costs[k][cap]++;
  for(int m=0;m<64;m++){
   int h[6][6]={};Rows used{};
   for(int j=0;j<6;j++){
    string pile;ensure(bool(input>>pile)&&int(pile.size())==total/6);
    for(char c:pile){
      int b=c-'0';ensure(0<=b&&b<k);used[b]++;
      for(int i=0;i<6;i++)if(!(a[i]>>b&1))h[i][j]++;
    }
   }
   ensure(used==stock);
   for(int i=0;i<6;i++)for(int j=0;j<6;j++){
    ensure(h[i][i]+(m>>i&1)<=h[i][j]+(m>>j&1));++checks;
   }
  }
  Rows pi{0,1,2,3,4,5};
  do{
   Rows x{};
   for(int i=0;i<6;i++)for(int j=0;j<k;j++)x[i]|=((a[i]>>j)&1)<<pi[j];
   sort(x.begin(),x.end());covered[k].insert(x);
  }while(next_permutation(pi.begin(),pi.begin()+k));
 }
 ensure(input.eof());
 for(int k=3;k<=6;k++){
  Rows a{};enumerate(k,a);
  ensure(valid[k]==long(covered[k].size()));
  cout<<k<<" columns, row multisets tested "<<tested[k]<<", minimal "<<valid[k]<<", representatives "<<reps[k]<<", max stock "<<maxima[k]<<", stocked";
  for(int i=1;i<=17;i++)if(costs[k][i])cout<<" ["<<i<<","<<costs[k][i]<<"]";
  cout<<endl;
 }
 cout<<checks<<" compensation inequalities PASS"<<endl;
}
