// Independent itemwise endpoints and per-owner protection flags.
#pragma once
#include <algorithm>
#include <cstdint>
#include <string>
#include <stdexcept>
struct LiteralLeaf {
 using U=uint64_t;
 U accepted=0,deletions=0,units=0;
 bool valid(const std::string& a,const std::string& owners,int lowMask){
  if(owners.size()!=a.size())throw std::runtime_error("arity");
  int m=a.size();
  for(int k=0;k<m;k++)if(unsigned(a[k])>63||unsigned(owners[k])>=6)throw std::runtime_error("digit");
  for(int i=0;i<6;i++){
   int slope[6]{},atTwo[6]{};
   for(int k=0;k<m;k++){
    int t=owners[k];bool cheap=(a[k]>>i)&1;
    slope[t]+=cheap?0:1;atTwo[t]+=cheap?1:2;
   }
   int s=*std::min_element(slope,slope+6),r=*std::min_element(atTwo,atTwo+6);
   if((lowMask>>i&1)&&(slope[i]>s||atTwo[i]-1>r))return false;
   for(int k=0;k<m;k++)if(owners[k]==i){
    bool cheap=(a[k]>>i)&1;
    if(slope[i]-(cheap?0:1)>s||atTwo[i]-(cheap?1:2)>r)return false;
   }
  }
  accepted++;deletions+=12*m;units+=12*__builtin_popcount(unsigned(lowMask));return true;
 }
} literal;
