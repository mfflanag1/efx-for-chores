#pragma once
#include "deep.hpp"
#include "flex.hpp"
#include <stdexcept>
Find searcher;
long long comparisons,units,certificates;
void require(bool ok){if(!ok)throw runtime_error("invalid coverage or assignment");}
void validate(const W&a,int live,int H,bool strong,const W&owners){
 require(owners.size()==a.size()&&!(live&~H));
 int d[6][6]{},n[6]{};
 auto give=[&](int x,int j){
  require(j>=0&&j<6&&x>=0&&x<32);
  n[j]++;for(int i=0;i<6;i++)d[i][j]+=!(x>>i&1);
 };
 for(int k=0;k<a.size();k++)give(a[k],owners[k]);
 for(int j=0;j<5;j++)if(live>>j&1)give(H,j);
 for(int i=0;i<6;i++)for(int j=0;j<6;j++){
  int gap=d[i][i]-d[i][j],size=n[i]-n[j];
  int all=d[i][i]==n[i];
  if(n[i]){require(gap<=all&&size+gap<=1+all);comparisons+=2*n[i];}
  if(strong&&i<5){require(gap<=0&&size+gap<=1);units+=2;}
 }
 certificates++;
}
W digits(const W&a,int live){
 int available[32][6]{};
 for(int j=0;j<6;j++){
  require(sol[j].v[out]==((live>>j)&1));
  for(int k=0;k<out;k++)available[tags[k]][j]+=sol[j].v[k];
 }
 W w;
 for(int x:a){
  int j=0;while(j<6&&!available[x][j])j++;
  require(j<6);available[x][j]--;w+=char(j);
 }
 return w;
}
bool prove(const W&a,int live=0,int H=0,bool strong=true,int level=2){
 searcher.active=strong?31:0;searcher.fixed=H;
 W w;
 if(searcher.check(a,live,0,level==2?42:75)||(level&&searcher.check(a,live,0,level==2?250:600,0))){
  for(int i=0;i<a.size();i++)w+=char(searcher.own[i]);
 }else{
  if(!level||live)return false;
  if(!fullsolve(a,0,0,strong?31:0))return false;
  w=digits(a,0);
 }
 validate(a,live,H,strong,w);return true;
}
W code(W w){for(char&c:w)c+=48;return w;}
W decode(W w){for(char&c:w)c-=48;return w;}
