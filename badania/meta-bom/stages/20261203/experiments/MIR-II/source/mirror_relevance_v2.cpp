#include <array>
#include <vector>
#include <random>
#include <algorithm>
#include <cmath>
#include <iostream>
#include <fstream>
#include <iomanip>
#include <numeric>
#include <chrono>
using namespace std;
constexpr int S=32,M=8,H=S*M,A=3,C=4,T=10,K=24,R=150;
using Map=array<int,S>;
struct World {array<array<Map,A>,M+1> f; array<Map,C> sensor;};
int parity(int x){return __builtin_parity((unsigned)x);}
int target(int x){return parity(x&3);}
double entropy(double p){return p<=0 || p>=1 ? 0 : -p*log2(p)-(1-p)*log2(1-p);}
Map make_base(mt19937_64& rng,int kind){Map f{}; do { if(kind==0){iota(f.begin(),f.end(),0);shuffle(f.begin(),f.end(),rng);} else {for(auto &v:f)v=rng()%S;} bool nonlin=false;for(int x=0;x<S&&!nonlin;x++)for(int y=0;y<S;y++)if((f[x]^f[y]^f[0])!=f[x^y]){nonlin=true;break;} if(nonlin)break; }while(true);return f;}
World make_world(mt19937_64& rng,int cat){World w; int masks[A]={0,4,16};for(int m=0;m<=M;m++){int kind=(cat%3==0)?0:(cat%3==1?1:m%2);auto f=make_base(rng,kind);for(int a=0;a<A;a++)for(int x=0;x<S;x++)w.f[m][a][x]=f[x^masks[a]];}
 // Balanced sensors; no sensor directly returns target or its complement.
 vector<int> ms; for(int a=1;a<S;a++)if(a!=3)ms.push_back(a);shuffle(ms.begin(),ms.end(),rng);for(int c=0;c<2;c++)for(int x=0;x<S;x++)w.sensor[c][x]=parity(x&ms[c]);
 for(int c=2;c<C;c++){do{for(int x=0;x<S;x++)w.sensor[c][x]=x>=S/2;shuffle(w.sensor[c].begin(),w.sensor[c].end(),rng);bool differs=false,diffcomp=false,nonlin=false;for(int x=0;x<S;x++){differs|=w.sensor[c][x]!=target(x);diffcomp|=w.sensor[c][x]==target(x);}for(int x=0;x<S&&!nonlin;x++)for(int y=0;y<S;y++)if((w.sensor[c][x]^w.sensor[c][y]^w.sensor[c][0])!=w.sensor[c][x^y]){nonlin=true;break;}if(differs&&diffcomp&&nonlin)break;}while(true);} return w;}
struct Result {double p=0.5, maxstate=0,maxjoint=0,maxmodel=0;int contrad=0, minerr=0, minerr0=T+1, minerr1=T+1, true_err=0, first=0;};
Result run(const World&w,int real_m,int real_s,int regime,int policy,const array<double,T>&noise,const array<int,T>&randchoice){array<double,H> b; b.fill(1.0/H);array<int,H> st,errs{};for(int h=0;h<H;h++)st[h]=h%S;int true_s=real_s;double eps=(regime==0?0:0.05); Result out;for(int t=0;t<T;t++){
 int choice=0; double g=0;for(int h=0;h<H;h++)if(target(h%S))g+=b[h];
 if(policy==1)choice=t%C; else if(policy==2)choice=randchoice[t];else if(policy>=3){int limit=policy==4?C:A*C;double best=-1e9; for(int k=0;k<limit;k++){int a=k/C,c=k%C;double p1=0,pt1=0;for(int h=0;h<H;h++){double v=b[h]*w.sensor[c][w.f[h/S][a][st[h]]];p1+=v;if(target(h%S))pt1+=v;}double obs=eps+(1-2*eps)*p1;double score=entropy(obs);if(policy>=4){if(g>1e-14)score-=g*entropy(eps+(1-2*eps)*pt1/g);if(g<1-1e-14)score-=(1-g)*entropy(eps+(1-2*eps)*(p1-pt1)/(1-g));} if(score>best+1e-12){best=score;choice=k;}}}
 int a=choice/C,c=choice%C;true_s=w.f[real_m][a][true_s];int y=w.sensor[c][true_s]; if(regime!=0&&noise[t]<0.05)y^=1; if(regime==2&&(t==2||t==3))y^=1;out.true_err+=(y!=w.sensor[c][true_s]);
 double z=0;for(int h=0;h<H;h++){st[h]=w.f[h/S][a][st[h]];bool bad=w.sensor[c][st[h]]!=y;errs[h]+=bad;b[h]*=(bad?eps:1-eps);z+=b[h];}
 if(z<=0){out.contrad=1;return out;} double p=0;for(int h=0;h<H;h++){b[h]/=z;if(target(h%S))p+=b[h];}out.p=p;if(!out.first&&(p>=.95-1e-12||p<=.05+1e-12))out.first=t+1;
 }
 array<double,S> states{};array<double,M> models{};for(int h=0;h<H;h++){states[h%S]+=b[h];models[h/S]+=b[h];if(target(h%S))out.minerr1=min(out.minerr1,errs[h]);else out.minerr0=min(out.minerr0,errs[h]);out.maxjoint=max(out.maxjoint,b[h]);}out.maxstate=*max_element(states.begin(),states.end());out.maxmodel=*max_element(models.begin(),models.end());out.minerr=*min_element(errs.begin(),errs.end());return out;}
int main(int argc,char**argv){string file=argc>1?argv[1]:"mirror_relevance_v2.csv";mt19937_64 rng(2026120308ULL);ofstream o(file);o<<"catalog,kind,regime,episode,policy,target,p,maxstate,maxjoint,maxmodel,contrad,minerr,first,minerr0,minerr1,true_err\n";o<<setprecision(12);auto start=chrono::steady_clock::now();for(int k=0;k<K;k++){auto w=make_world(rng,k);for(int r=0;r<4;r++)for(int j=0;j<R;j++){int tm=r==3?M:rng()%M,ts=rng()%S;array<double,T> noise;array<int,T> randchoice;for(int t=0;t<T;t++){noise[t]=generate_canonical<double,53>(rng);randchoice[t]=rng()%(A*C);}for(int p=0;p<6;p++){auto v=run(w,tm,ts,r,p,noise,randchoice);o<<k<<','<<k%3<<','<<r<<','<<j<<','<<p<<','<<target(ts)<<','<<v.p<<','<<v.maxstate<<','<<v.maxjoint<<','<<v.maxmodel<<','<<v.contrad<<','<<v.minerr<<','<<v.first<<','<<v.minerr0<<','<<v.minerr1<<','<<v.true_err<<'\n';}}}cerr<<"elapsed_ms="<<chrono::duration<double,milli>(chrono::steady_clock::now()-start).count()<<'\n';}
