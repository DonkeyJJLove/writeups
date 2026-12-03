#include <array>
#include <algorithm>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <random>
#include <vector>
using namespace std;
constexpr int T=64, TAU=24,H=32,C=20,R=500, S=5,P=5;
constexpr double eps=.05,alpha=.01,hazard=.025;
using Perm=array<int,8>;
int obs(int x,int a){if(a<3)return (x>>a)&1; return (x&1)^(((x>>1)&1)&((x>>2)&1));}
struct Catalog{array<Perm,4> f; int bit[T][H][4];};
struct Row{int seq=-1, bound=-1, oracle=-1, selected=-1, pre=0;};
int main(int argc,char**argv){string dir=argc>1?argv[1]:"."; ofstream out(dir+"/trials.csv");out<<"catalog,trial,scenario,policy,seq_alarm,bound_alarm,oracle_divergence,selected_divergence,anchor_alarm,fused_alarm\n";mt19937_64 rng(20261203);auto rnd=[&](int n){return int(rng()%n);};auto unif=[&](){return generate_canonical<double,53>(rng);};
 int cutoff[T];for(int t=1;t<=T;t++){int k;for(k=0;k<=t;k++){double tail=0;for(int j=k+1;j<=t;j++)tail+=exp(lgamma(t+1)-lgamma(j+1)-lgamma(t-j+1)+j*log(eps)+(t-j)*log1p(-eps));if(tail<=alpha/T)break;}cutoff[t-1]=k;}
 auto start=chrono::steady_clock::now();
 for(int c=0;c<C;c++){
 Catalog cat; for(int i=0;i<4;i++){do{iota(cat.f[i].begin(),cat.f[i].end(),0);shuffle(cat.f[i].begin(),cat.f[i].end(),rng);}while(find(cat.f.begin(),cat.f.begin()+i,cat.f[i])!=cat.f.begin()+i);}
 for(int m=0;m<4;m++)for(int x=0;x<8;x++){int z=x;for(int t=0;t<T;t++){for(int a=0;a<4;a++)cat.bit[t][m*8+x][a]=obs(z,a);z=cat.f[m][z];}}
 for(int r=0;r<R;r++){
 int m=rnd(4), x0=rnd(8);Perm alt;do{iota(alt.begin(),alt.end(),0);shuffle(alt.begin(),alt.end(),rng);}while(find(cat.f.begin(),cat.f.end(),alt)!=cat.f.end());Perm local=cat.f[m];int i=rnd(8),j=rnd(7);if(j>=i)j++;swap(local[i],local[j]); // local may coincide with another catalog member; still a switch of mechanism
 int noise[T];for(int t=0;t<T;t++)noise[t]=unif()<eps;
 int clean[S][T][5],nom[T];for(int s=0;s<S;s++){int x=x0;for(int t=0;t<T;t++){if(t>0){const Perm&f=(t>=TAU&&s==1)?alt:(t>=TAU&&s==2)?local:cat.f[m];x=f[x];}for(int a=0;a<4;a++)clean[s][t][a]=obs(x,a);clean[s][t][4]=(s==3&&t>=TAU);}}
 for(int s=0;s<S;s++)for(int p=0;p<P;p++){
 array<double,H>L,pre;L.fill(1);pre.fill(1.0/H);double post=0;array<int,H>miss{};Row row;int visits[4]{};int phase=0; double aPre=1,aPost=0,aNull=1; int anchorAlarm=-1, fused=-1, genHalf=-1;
 for(int t=0;t<T;t++){
 int a=0;if(p==1)a=t%4;else if(p>=2){if(t%(p==4?4:8)==0)a=4;else if(p==2||p==4)a=(phase++)%4;else{double sum=accumulate(L.begin(),L.end(),0.0),best=-1e9;for(int b=0;b<4;b++){double one=0;for(int h=0;h<H;h++)one+=L[h]*cat.bit[t][h][b];double conf=abs(one/sum-.5);double score=conf-.035*visits[b];if(score>best){best=score;a=b;}}visits[a]++;}}
 bool any=false;for(int b=0;b<5;b++)any|=clean[s][t][b]!=clean[0][t][b];if(any&&row.oracle<0)row.oracle=t;if(clean[s][t][a]!=clean[0][t][a]&&row.selected<0)row.selected=t;
 int y=clean[s][t][a]^noise[t]^(s==4&&t>=TAU&&t<TAU+8);double prev=accumulate(pre.begin(),pre.end(),0.0);post=(post+hazard*prev)*.5;double mx=0;int mm=T;
 for(int h=0;h<H;h++){int z=a==4?0:cat.bit[t][h][a];bool bad=z!=y;double pr=bad?eps:1-eps;L[h]*=pr;pre[h]*=(1-hazard)*pr;miss[h]+=bad;mx=max(mx,L[h]);mm=min(mm,miss[h]);}
 double Q=post+accumulate(pre.begin(),pre.end(),0.0);if(row.seq<0&&Q>=mx/alpha)row.seq=t;if(row.bound<0&&mm>cutoff[t])row.bound=t;
 if(genHalf<0&&Q>=2*mx/alpha)genHalf=t; if(a==4){double z0=y?eps:1-eps,z1=1-z0; aPost=(aPost+.15*aPre)*z1;aPre*=.85*z0;aNull*=z0;if(anchorAlarm<0&&aPre+aPost>=2*aNull/alpha)anchorAlarm=t;} if(fused<0&&(genHalf>=0||anchorAlarm>=0))fused=t;
 }
 out<<c<<','<<r<<','<<s<<','<<p<<','<<row.seq<<','<<row.bound<<','<<row.oracle<<','<<row.selected<<','<<anchorAlarm<<','<<fused<<'\n';
 }
 }
 }
 out.close();cerr<<"elapsed_ms="<<chrono::duration<double,milli>(chrono::steady_clock::now()-start).count()<<"\n";
}
