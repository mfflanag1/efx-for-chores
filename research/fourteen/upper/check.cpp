// A projected five-agent inventory with nine nonempty labels by occurrence.
// Search for two agents simultaneously meeting the triple lower bounds.
#include <iostream>
#include <stdexcept>
using namespace std;
int row[5],pop[512];
long long all,sortedRows,strict,admit,star;
void test(){
 all++;
 for(int i=1;i<5;i++)if(pop[row[i-1]]>pop[row[i]])return;
 sortedRows++;
 int possible[5]={30,29,27,23,15};
 int seen[32]={};
 for(int s=1;s<31;s++){
  int r=s&(s-1);
  seen[s]=seen[r]|row[__builtin_ctz(s)];
  int n=pop[seen[s]],k=pop[s];
  if(n<2*k)return;
  if(n<k+4)for(int bits=s;bits;bits&=bits-1)possible[__builtin_ctz(bits)]&=~s;
 }
 strict++;
 for(int i=0;i<5;i++)if(pop[row[i]]>=3)
  for(int j=i+1;j<5;j++)if(pop[row[j]]>=3&&(possible[i]>>j&1)){admit++;return;}
 if(pop[row[3]]==2&&pop[row[4]]>=3){star++;return;}
 cout<<"unexpected";for(int i:row)cout<<" "<<i;cout<<endl;
 throw runtime_error("uncovered");
}
void list(int index,int start){
 if(index==9){test();return;}
 for(int x=start;x<=30;x++){
  for(int a=x;a;a&=a-1)row[__builtin_ctz(a)]|=1<<index;
  list(index+1,x);
  for(int a=x;a;a&=a-1)row[__builtin_ctz(a)]^=1<<index;
 }
}
int main(){
 for(int i=0;i<512;i++)pop[i]=__builtin_popcount(i);
 list(0,1);
 cout<<"all "<<all<<" ordered degrees "<<sortedRows<<" strict "<<strict
     <<" feasible pair "<<admit<<" four degree-two rows "<<star<<endl;
}
