#include "domain.hpp"
#include "deep.hpp"
#include "flex.hpp"
#include <stdexcept>
Find ff;
long long keys,cheap,strong,no,needed,extra,protected_choices,checks;
void demand(bool b){if(!b)throw runtime_error("invalid certificate");}
string getword(const string& a){
 int count[64][6]={};
 for(int t=0;t<6;t++)for(int j=0;j<num;j++)count[tags[j]][t]+=sol[t].v[j];
 string w;
 for(int x:a){
  int i=0;while(i<6&&!count[x][i])i++;demand(i!=6);count[x][i]--;w+=char(i);
 }
 return w;
}
bool verify(string a,const string&w,int live){
 demand(w.size()==a.size());
 int n[6]={},d[6][6]={};
 for(int j=0;j<int(a.size());j++){
  int t=w[j];demand(t>=0&&t<6);n[t]++;
  for(int i=0;i<6;i++)d[i][t]+=!(a[j]>>i&1);
 }
 for(int i=0;i<6;i++){
  int h=d[i][i]-(!(live>>i&1)&&n[i]&&n[i]==d[i][i]);
  for(int j=0;j<6;j++)if(h>d[i][j]||h+n[i]-1>d[i][j]+n[j])return false;
 }
 checks+=72;return true;
}
string code(string a){for(char&c:a)c+=48;return a;}
void take(int n,int z){
 keys++;
 string a;for(int i=0;i<n;i++)a+=char(used[i]);ff.active=63;
 string w;
 // Give the only item low for the sixth owner to that owner, even when low to all.
 if(ff.check(a,0,32,70)||ff.check(a,0,32,380,0)){cheap++;w.assign(ff.own,ff.own+n);w+=char(5);}
 else if(fullsolve(a,63,0,63)){strong++;w=getword(a+char(63));}
 if(!w.empty()){
  demand(w.back()==5&&verify(a+char(63),w,63));protected_choices+=26;return;
 }
 needed++;
 int lack=0;
 for(int x=0;x<31;x++)if(pop(x)<=3){
  string b=a+char(x|32);
  if(!w.empty()&&verify(b,w,31)){protected_choices++;continue;}
  ff.active=31;
  if(ff.check(b,0,0,80)||ff.check(b,0,0,270,0))w.assign(ff.own,ff.own+n+1);
  else if(fullsolve(b,0,0,31))w=getword(b);
  else{lack++;cout<<code(b)<<"\n";continue;}
  demand(verify(b,w,31));extra++;protected_choices++;
 }
 no+=lack;
}
int main(int argc,char**argv){
 demand(argc==3);int r=stoi(argv[1]),n=stoi(argv[2]);run(r,n);
 demand(protected_choices+no==26*keys);
 cerr<<"r "<<r<<" n "<<n<<" keys "<<keys<<" fast "<<cheap<<" deep "<<strong<<" concrete "<<needed<<" found "<<extra<<" checks "<<checks<<" covered "<<protected_choices<<" deferred "<<no<<endl;
}
