#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <random>
#include <vector>
using namespace std;
constexpr int T=32, N0=4,N1=12,N=16,K=78,P=8,C=24,R=100;
constexpr double eps=.05,alpha=.01;
using Rng=mt19937_64;
using Row=array<uint8_t,8>;
using Table=array<Row,24>;
using Path=array<uint8_t,T>;
using Input=array<int,T>;
using Masks=array<array<uint16_t,K>,T>;
array<array<uint8_t,64>,K> sensor;
array<bool,K> hidden;
struct Cat{Table vis;array<Table,N> models;};
Table gen(Rng& g){Table a;for(auto&r:a){for(int i=0;i<8;i++)r[i]=i;shuffle(r.begin(),r.end(),g);}return a;}
Table mutate(Table a,Rng&g,bool diffuse){vector<int> idx(24);for(int i=0;i<24;i++)idx[i]=i;shuffle(idx.begin(),idx.end(),g);for(int i=0;i<(diffuse?12:1);i++){int x=g()%8,y=g()%7;if(y>=x)y++;swap(a[idx[i]][x],a[idx[i]][y]);}return a;}
Cat makecat(Rng&g){Cat c;c.vis=gen(g);for(int i=0;i<N0;i++){do{c.models[i]=gen(g);}while(find(c.models.begin(),c.models.begin()+i,c.models[i])!=c.models.begin()+i);}for(int i=N0;i<N;i++){do{c.models[i]=mutate(c.models[g()%N0],g,(i-N0)%2);}while(find(c.models.begin(),c.models.begin()+i,c.models[i])!=c.models.begin()+i);}return c;}
Path path(const Cat&c,const Table&tab,int x,const Input&u){Path a;for(int t=0;t<T;t++){int v=x&7,h=x>>3,k=u[t]*8+v;x=c.vis[k][v]+8*tab[k][h];a[t]=x;}return a;}
void setup(){int k=0;for(int i=0;i<6;i++){for(int x=0;x<64;x++)sensor[k][x]=(x>>i)&1;k++;}for(int m=1;m<64;m++){if(__builtin_popcount((unsigned)m)==1)continue;for(int x=0;x<64;x++)sensor[k][x]=__builtin_parity((unsigned)(x&m));k++;}for(int i=0;i<6;i++)for(int j=i+1;j<6;j++){for(int x=0;x<64;x++)sensor[k][x]=((x>>i)&1)&((x>>j)&1);k++;}assert(k==K);for(int i=0;i<K;i++)for(int x=0;x<64;x++)hidden[i]|=sensor[i][x]!=sensor[i][x&7];}
double H(double p){return -p*log(p)-(1-p)*log(1-p);}
double js(double p,double q){p=eps+(1-2*eps)*p;q=eps+(1-2*eps)*q;return H((p+q)*.5)-.5*(H(p)+H(q));}
double logadd(double a,double b){double m=max(a,b);return m+log1p(exp(min(a,b)-m));}
struct Result{int alarm=-1,hqueries=0,distinct=0,first_new=-1,composite=0;uint64_t score_evals=0,trace=14695981039346656037ULL;double peak=-1e9;};
Result run(const Masks&m,const Path&actual,const array<int,T>&noise,int policy,int fixed,uint64_t seed){Rng g(seed);Result r;array<double,N>w{};for(int i=0;i<N;i++)w[i]=i<N0?1./N0:1./N1;array<int,N0>err{};array<bool,K>used{};double la=0;const double hit=log(1-eps),miss=log(eps),lt=log(1/alpha);for(int t=0;t<T;t++){int k=0;if(policy==0)k=t%3;else if(policy==1)k=g()%6;else if(policy==2)k=g()%K;else if(policy==3)k=fixed;else{
 array<double,16>a{};array<double,64>b{},c{};
 for(int j=1;j<16;j++){int bit=__builtin_ctz((unsigned)j);a[j]=a[j&(j-1)]+w[bit];}
 for(int j=1;j<64;j++){int bit=__builtin_ctz((unsigned)j);b[j]=b[j&(j-1)]+w[4+bit];c[j]=c[j&(j-1)]+w[10+bit];}
 double best=-1;int end=(policy==4||policy==7?6:K);r.score_evals+=end;
 for(int j=0;j<end;j++){unsigned z=m[t][j];double p=clamp(a[z&15],0.,1.),q=clamp(b[(z>>4)&63]+c[(z>>10)&63],0.,1.);double s=(policy==5||policy==7)?H(eps+(1-2*eps)*(p+q)*.5):js(p,q);if(s>best+1e-14){best=s;k=j;}}
 }
 if(hidden[k]){r.hqueries++;if(r.first_new<0)r.first_new=t+1;}if(k>=6)r.composite++;if(!used[k]){used[k]=true;r.distinct++;}
 int y=sensor[k][actual[t]]^noise[t];r.trace^=(uint64_t)(2*k+y+1);r.trace*=1099511628211ULL;
 unsigned z=m[t][k];double s0=0,s1=0;for(int j=0;j<N;j++){bool e=((z>>j)&1)!=unsigned(y);w[j]*=e?eps:1-eps;if(j<N0){s0+=w[j];err[j]+=e;}else s1+=w[j];}
 la+=log(s1);for(int j=0;j<N;j++)w[j]/=j<N0?s0:s1;
 int e=*min_element(err.begin(),err.end());double ln=(t+1-e)*hit+e*miss;
 // A mixture of the proposal predictive law and a fair-coin predictive law;
 // denominator is maximum likelihood over the nominal catalogue.
 double logE=logadd(la,-(t+1)*log(2.))-log(2.)-ln;
 r.peak=max(r.peak,logE);if(r.alarm<0&&logE>=lt)r.alarm=t+1;
 }return r;}
int main(int argc,char**argv){setup();uint64_t seed=argc>2?stoull(argv[2]):2026120304ULL;Rng catrng(seed),truthrng(seed+1),noiserng(seed+2);string out=argc>1?argv[1]:"trials.csv";ofstream f(out);f<<"catalog,rep,regime,policy,alarm,hidden_queries,distinct_probes,first_new,composite_queries,score_evals,logEmax,full_equiv,base_changed,trace\n";auto st=chrono::steady_clock::now();array<uint64_t,P>times{};int blind_checks=0;for(int ci=0;ci<C;ci++){Cat cat=makecat(catrng);for(int rep=0;rep<R;rep++){int start=truthrng()%64,base=truthrng()%N0;Input u;for(int&t:u)t=truthrng()%3;array<Path,N> paths;for(int i=0;i<N;i++)paths[i]=path(cat,cat.models[i],start,u);Masks m{};double best=-1;int fixed=0;for(int k=0;k<K;k++){double score=0;for(int t=0;t<T;t++){unsigned z=0;for(int j=0;j<N;j++)z|=unsigned(sensor[k][paths[j][t]])<<j;m[t][k]=z;score+=js(__builtin_popcount(z&15)/double(N0),__builtin_popcount(z>>4)/double(N1));}if(score>best+1e-14){best=score;fixed=k;}}
 array<int,T> noise;for(int&i:noise)i=(noiserng()%10000<500);auto burst=noise;int bs=noiserng()%(T-8+1);for(int i=bs;i<bs+8;i++)burst[i]^=1;
 array<Result,P> nominal;
 for(int reg=0;reg<5;reg++){Path actual=paths[base];if(reg==2||reg==3){Table tab;do{tab=mutate(cat.models[base],truthrng,reg==3);}while(find(cat.models.begin(),cat.models.end(),tab)!=cat.models.end());actual=path(cat,tab,start,u);}
 // reg=1 differs in an extra latent bit, not coupled to any accessible coordinate.
 // Therefore the accessible trajectory is exactly the same as nominal.
 bool equiv=find(paths.begin(),paths.begin()+N0,actual)!=paths.begin()+N0;bool changed=actual!=paths[base];
 for(int p=0;p<P;p++){auto before=chrono::steady_clock::now();auto r=run(m,actual,reg==4?burst:noise,p,fixed,seed+100000*ci+100*rep+p);times[p]+=chrono::duration_cast<chrono::nanoseconds>(chrono::steady_clock::now()-before).count();if(reg==0)nominal[p]=r;if(reg==1){assert(r.trace==nominal[p].trace&&r.alarm==nominal[p].alarm&&r.peak==nominal[p].peak);blind_checks++;}f<<ci<<','<<rep<<','<<reg<<','<<p<<','<<r.alarm<<','<<r.hqueries<<','<<r.distinct<<','<<r.first_new<<','<<r.composite<<','<<r.score_evals<<','<<r.peak<<','<<equiv<<','<<changed<<','<<r.trace<<'\n';}
 }
 }}f.close();double ms=chrono::duration<double,milli>(chrono::steady_clock::now()-st).count();cout<<"catalogs="<<C<<" reps="<<R<<" regimes=5 policies="<<P<<" runs="<<C*R*5*P<<" observations="<<C*R*5*P*T<<" blind_checks="<<blind_checks<<" ms="<<ms<<"\n";for(int p=0;p<P;p++)cout<<p<<','<<times[p]/1e6<<"\n";}
