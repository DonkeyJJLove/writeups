#include <array>
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <random>
#include <chrono>
using namespace std;
constexpr int H=76,P=16,C=6,T=10;
using Sig=array<uint8_t,P>;
struct Fault {int o=0,d=0,m=0,i=0,local=0;};
struct Catalog{array<int,16> f,m,i,inv;};
struct Hyp{Fault f;int label;};
array<Hyp,H> hyps(){array<Hyp,H>a{};int h=1;for(int c=1;c<=5;c++)for(int k=1;k<=15;k++){Fault f;if(c==1)f.o=k;if(c==2)f.d=k;if(c==3)f.m=k;if(c==4)f.i=k;if(c==5)f.m=f.i=k;a[h++]={f,c};}return a;}
Sig signature(const Catalog& c,int x0,Fault f){Sig s{};int x=x0^f.o;auto mirror=[&](int a){return c.inv[c.i[c.m[a]]^f.m];};for(int t=0;t<4;t++){int r=mirror(x);s[t]=x;s[t+4]=r;s[t+8]=c.i[r]^f.i;int next=c.f[x];if(!f.local||x==(x0^f.o))next^=f.d;x=next;}s[12]=mirror(3);s[13]=mirror(12);s[14]=c.i[5]^f.i;s[15]=c.i[10]^f.i;return s;}
struct Predictions{array<Sig,H> s;};
struct Result{int post,robust,dist,probes=0;double conf;};
int pc[16];double like[5];
int select_probe(const Predictions& pred,const array<Hyp,H>& hs,const array<double,H>& w,const array<int,P>& used,int pol){double best=1e9;int bp=0;for(int p=0;p<P;p++){double total[16]={},group[C][16]={};for(int h=0;h<H;h++){int y=pred.s[h][p];total[y]+=w[h];group[hs[h].label][y]+=w[h];}double score=0;for(int y=0;y<16;y++){score+=total[y]*total[y];if(pol!=3)for(int c=0;c<C;c++)score-=group[c][y]*group[c][y];}if(score<best-1e-12||(abs(score-best)<=1e-12&&used[p]<used[bp])){best=score;bp=p;}}return bp;}
Result run(const Predictions& pred,const array<Hyp,H>& hs,const Sig& truth,const array<int,T>& noise,const array<int,T>& randprobes,int pol){array<double,H>w{};array<int,H>d{};array<int,P> used{};for(int h=0;h<H;h++)w[h]=1.0/(C*(h?15:1));int selected=0;const int fixed[T]={0,1,12,14,4,8,2,13,15,9},audit[4]={0,1,12,14};for(int t=0;t<T;t++){int p;if(pol==0)p=8+t%4;else if(pol==1)p=randprobes[t];else if(pol==2)p=fixed[t];else if(pol==5&&t%3==0)p=audit[t/3];else p=select_probe(pred,hs,w,used,pol);used[p]++;selected|=1<<(p<4?0:p<8?1:p<12?2:p<14?3:4);int y=truth[p]^noise[t];double norm=0;for(int h=0;h<H;h++){int k=pc[y^pred.s[h][p]];d[h]+=k;w[h]*=like[k];norm+=w[h];}for(auto& a:w)a/=norm;}double mass[C]={};int labels=0;int minD=100;for(int h=0;h<H;h++){mass[hs[h].label]+=w[h];minD=min(minD,d[h]);if(d[h]<=4)labels|=1<<hs[h].label;}int post=max_element(mass,mass+C)-mass;int robust=labels==0?-2:(__builtin_popcount((unsigned)labels)==1?__builtin_ctz((unsigned)labels):-1);return {post,robust,minD,selected,mass[post]};}
// Expanded compositional model: all 16^4 mask combinations; exact bounded-error search.
struct Expanded {int mask,count,minDistance;};
Expanded expanded(const Catalog& c,int x0,const Sig& truth,const array<int,T>& noise){
 const int probes[T]={0,1,12,14,0,1,13,15,2,11};
 int y[T],md[16],id[16];for(int t=0;t<T;t++)y[t]=truth[probes[t]]^noise[t];
 auto mirror=[&](int a,int m){return c.inv[c.i[c.m[a]]^m];};
 for(int m=0;m<16;m++)md[m]=pc[y[2]^mirror(3,m)]+pc[y[6]^mirror(12,m)];
 for(int i=0;i<16;i++)id[i]=pc[y[3]^(c.i[5]^i)]+pc[y[7]^(c.i[10]^i)];
 int masks=0,n=0,mind=5;
 for(int o=0;o<16;o++){int x=x0^o;int cost0=pc[y[0]^x]+pc[y[4]^x];if(cost0>4)continue;
 for(int d=0;d<16;d++){int x1=c.f[x]^d,x2=c.f[x1]^d,x3=c.f[x2]^d;int cost1=cost0+pc[y[1]^x1]+pc[y[5]^x1]+pc[y[8]^x2];if(cost1>4)continue;
 for(int m=0;m<16;m++){int cost2=cost1+md[m];if(cost2>4)continue;
 for(int i=0;i<16;i++){int cost=cost2+id[i];if(cost>4)continue;cost+=pc[y[9]^(c.i[mirror(x3,m)]^i)];if(cost>4)continue;
 int mask=(o?1:0)|(d?2:0)|(m?4:0)|(i?8:0);masks|=1<<mask;n++;mind=min(mind,cost);
 }}}}
 return {masks==0?-2:(__builtin_popcount((unsigned)masks)==1?__builtin_ctz((unsigned)masks):-1),n,mind};
}
int main(int argc,char**argv){string dir=argc>1?argv[1]:".";for(int k=0;k<16;k++)pc[k]=__builtin_popcount((unsigned)k);for(int k=0;k<=4;k++)like[k]=pow(.05,k)*pow(.95,4-k);auto hs=hyps();ofstream out(dir+"/trials.csv"),exact(dir+"/equivalence.csv"),ex(dir+"/expanded.csv");ex<<"split,catalog,scenario,regime,truth_mask,noise_bits,diagnosis_mask,compatible_models,min_distance_capped\n";out<<"split,catalog,scenario,regime,policy,true_label,in_catalog,noise_bits,post_label,confidence,robust_label,min_distance,route_mask,alias_equal\n";exact<<"split,catalog,x0,cross_label_pairs_final,cross_label_pairs_full\n";auto start=chrono::steady_clock::now();int scenario=0;long runs=0;for(int split=0;split<2;split++){mt19937_64 rng(split?2026120405ULL:2026120305ULL);for(int cat=0;cat<12;cat++){Catalog c;for(auto* arr:{&c.f,&c.m,&c.i}){iota(arr->begin(),arr->end(),0);shuffle(arr->begin(),arr->end(),rng);}for(int i=0;i<16;i++)c.inv[c.i[i]]=i;array<Predictions,16> predictions;for(int x=0;x<16;x++){auto& pr=predictions[x];for(int h=0;h<H;h++)pr.s[h]=signature(c,x,hs[h].f);int a=0,b=0;for(int h=0;h<H;h++)for(int j=h+1;j<H;j++)if(hs[h].label!=hs[j].label){a+=equal(pr.s[h].begin()+8,pr.s[h].begin()+12,pr.s[j].begin()+8);b+=pr.s[h]==pr.s[j];}exact<<split<<','<<cat<<','<<x<<','<<a<<','<<b<<'\n';}
for(int trial=0;trial<100;trial++){int x0=rng()%16;const auto& pr=predictions[x0];array<int,T>noise{},randprobes{};int errors=0;for(int t=0;t<T;t++){for(int k=0;k<4;k++)if(rng()%10000<500)noise[t]|=1<<k;errors+=pc[noise[t]];randprobes[t]=rng()%P;}
array<Result,6> nominal;for(int regime=0;regime<9;regime++){int label=regime,in=regime<6;Fault f;int k=1+rng()%15;if(regime==1)f.o=k;if(regime==2)f.d=k;if(regime==3)f.m=k;if(regime==4)f.i=k;if(regime==5)f.m=f.i=k;if(regime==6){f.o=k;f.d=1+rng()%15;label=-1;}if(regime==7){f.d=k;f.local=1;label=2;}if(regime==8){f.o=k;label=-1;}Sig truth=signature(c,x0,f);if(regime==8)truth=pr.s[0]; // exact common-mode witness corruption control
for(int pol=0;pol<6;pol++){Result r=run(pr,hs,truth,noise,randprobes,pol);if(regime==0)nominal[pol]=r;int alias=-1;if(regime==8){auto n=nominal[pol];alias=r.post==n.post&&r.robust==n.robust&&r.dist==n.dist&&r.probes==n.probes&&r.conf==n.conf;}out<<split<<','<<cat<<','<<scenario<<','<<regime<<','<<pol<<','<<label<<','<<in<<','<<errors<<','<<r.post<<','<<r.conf<<','<<r.robust<<','<<r.dist<<','<<r.probes<<','<<alias<<'\n';runs++;}auto er=expanded(c,x0,truth,noise);int mask=(f.o?1:0)|(f.d?2:0)|(f.m?4:0)|(f.i?8:0);if(regime==8)mask=-1;ex<<split<<','<<cat<<','<<scenario<<','<<regime<<','<<mask<<','<<errors<<','<<er.mask<<','<<er.count<<','<<er.minDistance<<'\n';scenario++;}
}}
 cerr<<"split "<<split<<" completed\n";}auto end=chrono::steady_clock::now();cout<<"runs="<<runs<<" scenarios="<<scenario<<" ms="<<chrono::duration<double,milli>(end-start).count()<<"\n";}
