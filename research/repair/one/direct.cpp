#include "domain.hpp"
#include "proof.hpp"
long long keys,markers,plain;
void take(int n,int z){
 keys++;
 string a;for(int i=0;i<n;i++)a+=char(used[i]);
 if(prove(a))return;
 markers++;
 if(n>=13){
  if(!prove(a,0,0,false)){cerr<<"unresolved ordinary "<<code(a)<<endl;abort();}
  plain++;
 }
 if(z<5)cout<<code(a)<<"\n";
}
int main(int argc,char**argv){
 require(argc==3);int r=stoi(argv[1]),n=stoi(argv[2]);run(r,n);
 cerr<<"r "<<r<<" n "<<n<<" keys "<<keys<<" markers "<<markers<<" ordinary "<<plain<<" proofs "<<certificates<<" deletions "<<comparisons<<" protection "<<units<<endl;
}
