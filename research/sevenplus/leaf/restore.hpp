vector<W> recent;
bool works(const W&a,const W&w,bool strong){
 int high[6][6]={},n[6]={};
 for(int j=0;j<a.size();j++){
  int t=w[j];n[t]++;for(int i=0;i<6;i++)high[i][t]+=!(a[j]>>i&1);
 }
 for(int i=0;i<6;i++){
  int threshold=high[i][i]-((!strong||i==5)&&n[i]==high[i][i]);
  for(int j=0;j<6;j++)if(high[i][j]<threshold||n[j]+high[i][j]<n[i]+threshold-1)return false;
 }
 return true;
}
void dfs(W&a,int step,int live,long long weight){
 // A largest active set minimizes the empty padding of a removed batch.
 bool strong=z==0||z+2*(6-pop(h))<=5;
 if(step+pop(live)==6&&live&&prove(a,live,h,strong,0)){
  mass+=weight;joins++;if(!strong)weak+=weight;return;
 }
 if(step==6){
  require(weight==1&&!live);require(strong||z+2*(6-pop(h))>5);leaves++;mass++;
  weak+=!strong;
  for(int i=0;i<recent.size();i++)if(works(a,recent[i],strong)){
   validate(a,0,0,strong,recent[i]);swap(recent[i],recent[0]);return;
  }
  W fresh;
  searcher.active=strong?31:0;searcher.fixed=0;
  if(searcher.check(a,0,0,75)||searcher.check(a,0,0,600,0)){
   for(int j=0;j<a.size();j++)fresh+=char(searcher.own[j]);
  }else if(fullsolve(a,0,0,strong?31:0)){
   fresh=digits(a,0);
  }else{
   require(z==3&&h==31&&a.size()==initial.size()+6);
   W batch=a.substr(initial.size());
   sort(batch.begin(),batch.end());
   pending.insert(batch);requests++;
   return;
  }
  validate(a,0,0,strong,fresh);recent.insert(recent.begin(),fresh);if(recent.size()>64)recent.pop_back();
  freshCount++;return;
 }
 require(!cand[step].empty()&&!(weight%cand[step].size()));
 for(char c:cand[step]){
  a+=c;dfs(a,step+1,live^bits[step],weight/cand[step].size());a.pop_back();
 }
}
