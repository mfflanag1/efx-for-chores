#include <iostream>
#include <fstream>
#include <sstream>
#include <array>
#include <algorithm>
#include <vector>
#include <unordered_map>
#include <map>
#include <numeric>
#include <cstdint>
#include <stdexcept>
#include <tuple>
using namespace std;
void require(bool v){if(!v)throw runtime_error("invalid certificate");}
using V=array<int,16>;
int a,mult[4],who[6];
vector<int> M,side;
int weight(int u){int r=0;for(int i=0;i<4;i++)if(u>>i&1)r+=mult[i];return r;}
using R=pair<int,int>;
bool le(R p,R q){return p.first*q.second<=p.second*q.first;}
using P=array<vector<int>,6>;
void validate(const P &p,int F,R l,R h,bool proj){
 int accept[4]={63,63,63,63};
 for(auto [hi,lo]:{l,h}){
  for(int i=0;i<(proj?3:4);i++){
   int cost[6]={};for(int j=0;j<6;j++)for(int t:p[j])cost[j]+=t>>i&1?lo:hi;
   int v=*min_element(cost,cost+6);
   for(int j=0;j<6;j++){
    if((F>>i&1)&&cost[j]-lo>v)accept[i]&=~(1<<j);
    for(int t:p[j])if(cost[j]-(t>>i&1?lo:hi)>v)accept[i]&=~(1<<j);
   }
  }
 }
 if(proj){
  for(int s=1;s<8;s++){
   int nb=0;for(int i=0;i<3;i++)if(s>>i&1)nb|=accept[i];
   require(__builtin_popcount(nb)>weight(s));
  }
 }else for(int j=0;j<6;j++)require(accept[who[j]]>>j&1);
}
constexpr int D=279936;
bool tab[D][64],universal[D];
int U[64];
int projection(const V&x,int b,int c,int d,int&support){
 int coord[7]={0,1,b,b+1,c,c+1,b+c},k=0;
 support=0;
 for(int j=6;j>=0;j--){
  int z=x[coord[j]]+x[coord[j]+d];k=k*6+z%6;
  if(j&&z>=6)support|=1<<(j-1);
 }
 return k;
}
struct Rec{int flags,support;};
unordered_map<uint64_t,vector<Rec>> full;
uint64_t indexof(const V&v,int&s){
 uint64_t z=0;s=0;for(int j:M){z=z*6+v[j]%6;if(v[j]>=6)s|=1<<j;}return z;
}
void record(const V&v,int F,bool proj){
 if(proj){
  for(auto perm:{array<int,3>{1,2,4},a==2?array<int,3>{2,1,4}:array<int,3>{1,4,2}}){
   auto relabel=[&](int t){int z=0;for(int j=0;j<3;j++)if(t>>j&1)z|=perm[j];return z;};
   V x{};for(int j=0;j<7;j++)x[relabel(j)]=v[j];
   require(x[0]<6);int s,k=projection(x,2,4,8,s);
   for(int t=0;t<64;t++)if((s&t)==s&&!(U[t]&~relabel(F)))tab[k][t]=true;
  }
 }else{
  int s;auto k=indexof(v,s);full[k].push_back({F,s});
 }
}
void load(const string&name){
 ifstream f(name);require(f.good());string l;bool proj=name[0]=='p';
 int nr=0;map<pair<V,int>,vector<pair<R,R>>> cells;
 while(getline(f,l)){
  nr++;istringstream is(l);P p;int F=15;R lo={2,1},hi={1,0};string t;
  if(name[0]=='f'){
   string own;require(bool(is>>t>>own)&&t.size()==own.size());
   for(size_t j=0;j<t.size();j++){require('0'<=own[j]&&own[j]<='5');p[own[j]-48].push_back(t[j]-'A');}
  }else{
   require(bool(is>>F>>lo.first>>lo.second>>hi.first>>hi.second));
   require(F>=0&&F<(proj?8:16));
   for(auto &pile:p){
    require(bool(is>>t));for(char c:t)pile.push_back(c-(proj?'0':'A'));
   }
  }
  require(!(is>>t));
  for(auto [x,y]:{lo,hi})require(x>0&&x<1000&&y>=0&&y<1000);
  require(lo.second&&le({2,1},lo)&&le(lo,hi));
  V v{};for(auto &pile:p)for(int u:pile){
   require(0<=u&&u<(proj?7:16)&&weight(u)<=4);require(++v[u]<12);
  }
  validate(p,F,lo,hi,proj);
  if(name[0]=='f')record(v,F,false);
  else cells[{v,F}].push_back({lo,hi});
 }
 for(auto &[key,v]:cells){
  sort(v.begin(),v.end(),[](auto x,auto y){return !le(y.first,x.first);});
  R z{2,1};for(auto [l,h]:v){require(le(l,z));if(le(z,h))z=h;}
  require(!z.second);record(key.first,key.second,proj);
 }
 cout<<name<<" intervals "<<nr<<" keys "<<(name[0]=='f'?nr:int(cells.size()))<<endl;
}
int look(const V&v,int b,int c,int d){int s;int k=projection(v,b,c,d,s);return universal[k]?2:tab[k][s];}
bool ordered(const V&x){
 if(a==2)return make_tuple(x[1],x[5]+x[9],x[13])<=make_tuple(x[2],x[6]+x[10],x[14])&&make_tuple(x[4],x[5]+x[6])<=make_tuple(x[8],x[9]+x[10]);
 auto key=[&](int j){return make_tuple(x[j],x[1+j],x[14-j]);};
 return key(2)<=key(4)&&key(4)<=key(8);
}
bool merge(const V&x,int s){
 for(int i=0;i<4;i++)for(int j=0;j<4;j++)if(i!=j){
  int low=0,high=0;
  for(int u:M)if(((u>>i)^(u>>j))&1){
   int v=(s>>u&1)?6:x[u];if(u>>i&1)low+=v;else high+=v;
  }
  if(!high&&low<=mult[i])return true;
 }
 return false;
}
int unite(int s){int u=0;for(int j:M)if(s>>j&1)u|=j;return u;}
bool direct(const vector<Rec>&recs,int s,int F){
 for(auto[r,t]:recs)if(!(t&~s)&&!(F&~r))return true;
 return false;
}
int main(int argc,char**argv){
 require(argc==2);a=atoi(argv[1]);require(a==2||a==3);
 mult[0]=a;mult[1]=4-a;mult[2]=mult[3]=1;
 int z=0;for(int i=0;i<4;i++)for(int j=0;j<mult[i];j++)who[z++]=i;
 for(int j=0;j<16;j++)if(weight(j)<=4){M.push_back(j);if(j>=8)side.push_back(j);}
 for(int s=0;s<64;s++)for(int j=1;j<7;j++)if(s>>(j-1)&1)U[s]|=j;
 for(string f:{"p","d","f"})load(f+to_string(a)+".cert");
 vector<int> hard;
 for(int i=0;i<D;i++){
  int sum=0;for(int t=i;t;t/=6)sum+=t%6;if(sum<6)tab[i][0]=true;
  universal[i]=all_of(tab[i],tab[i]+64,[](bool b){return b;});
  if(!universal[i])hard.push_back(i);
 }
 vector<pair<int,int>> requests;int all=0;
 for(int u:M)if(u)all|=1<<u;
 for(int s=all;;s=(s-1)&all){
  int f=unite(s);bool ok=true;
  for(int j:M)if((s>>j&1)&&unite(s^(1<<j))==f)ok=false;
  if(ok)requests.push_back({s,f});
  if(!s)break;
 }
 cout<<"nonuniversal "<<hard.size()<<" minimal supports "<<requests.size()<<endl;
 long long base=0,seen=0,calls=0,un=0,extra=0,small=0,fallback=0;
 int n=1;for(auto j:side)n*=6;
 for(int d:hard){
  V v{};for(int j=0,r=d;j<7;j++,r/=6)v[j]=r%6;
  for(int i=0;i<n;i++){
   V x=v;int r=i;
   for(int j:side){x[j]=r%6;r/=6;x[j-8]=(x[j-8]+6-x[j])%6;}
   if(!ordered(x))continue;
   base++;
   if(look(x,2,8,4)==2||(a==3&&look(x,4,8,2)==2))continue;
   seen++;int dummy;auto it=full.find(indexof(x,dummy));const vector<Rec> empty;
   auto &recs=it==full.end()?empty:it->second;
   for(auto [s,f]:requests){
    calls++;V y=x;for(int j:M)if(s>>j&1)y[j]+=6;
    if(look(y,2,4,8)||look(y,2,8,4)||(a==3&&look(y,4,8,2)))continue;
    un++;
    if(direct(recs,s,f))continue;
    fallback++;
    int avail=0;for(int j:M)if(j&&!(j&~f)&&!(s>>j&1))avail|=1<<j;
    for(int t=avail;;t=(t-1)&avail){
     extra++;
     if(!direct(recs,s|t,f)){
      require(merge(x,s|t));small++;
     }
     if(!t)break;
    }
   }
  }
 }
 cout<<"sorted preimages "<<base<<" hard "<<seen<<" calls "<<calls<<" direct requests "<<un<<" expanded "<<fallback<<" support checks "<<extra<<" merged "<<small<<" PASS"<<endl;
}
