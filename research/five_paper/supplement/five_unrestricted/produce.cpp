#include "fast.cpp"
#include <set>
#include <stdexcept>
vector<string> read(const string &s){
 ifstream file(s);if(!file)throw runtime_error(s);
 string v;vector<string> rows;
 while(getline(file,v))rows.push_back(v);
 return rows;
}
void write_table(int level){
 string a=level==0?"seed":level==1?"lost":"lost2",b=level==0?"remains":"batches.in";
 vector<string> x=read(a), y=read(b);
 string name="level"+to_string(level)+".bin";
 ofstream f(name,ios::binary);
 if(!f)throw runtime_error(name);
 int total=0,miss=0;
 for(const string& s:x)for(const string& r:y){
  if(count(s.begin(),s.end(),'A')+count(r.begin(),r.end(),'A')>4)continue;
  string z=s+r;
  if(z.size()>16||any_of(z.begin(),z.end(),[](char c){return c<65||c>=97;}))throw runtime_error("too large");
  total++;
  uint64_t v=0;
  if(check(z,level?180:750,1)||check(z,level?700:750,0)||check(z,20000,1)){
   if(!valid())throw runtime_error("invalid assignment");
   for(int i=0;i<m;i++)v|=uint64_t(owner[i])<<(3*i);
  }else{v=~uint64_t(0);miss++;}
  char bytes[8];for(int k=0;k<8;k++)bytes[k]=(v>>(8*k))&255;
  f.write(bytes,8);
 }
 f.close();if(!f)throw runtime_error("write failure");
 cout<<name<<" cases "<<total<<" marked "<<miss<<endl;
}
int main(int argc,char**argv){
 prep();for(int i=0;i<3;i++)if(argc==1||atoi(argv[1])==i)write_table(i);
}
