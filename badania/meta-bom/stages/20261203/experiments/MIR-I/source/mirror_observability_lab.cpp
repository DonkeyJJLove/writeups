#include <array>
#include <vector>
#include <algorithm>
#include <random>
#include <iostream>
#include <fstream>
#include <chrono>
#include <cstdint>
#include <cassert>
#include <set>
using namespace std;
constexpr int N=12, K=8, T=8;
using R=uint16_t;
using Mat=array<R,N>;
struct Basis {array<R,N> b{}; int rank=0; bool add(R v){while(v){int p=31-__builtin_clz((unsigned)v); if(b[p])v^=b[p];else{b[p]=v;++rank;return true;}}return false;} bool contains(R v) const {while(v){int p=31-__builtin_clz((unsigned)v);if(!b[p])return false;v^=b[p];}return true;} };
struct Pair {R a,b;};
using Obs=array<array<Pair,K>,T>;
void add(Basis& b,Pair p){b.add(p.a);b.add(p.b);}
Mat eye(){Mat A{};for(int i=0;i<N;i++)A[i]=1<<i;return A;}
R prod(R r,const Mat& A){R v=0;while(r){int i=__builtin_ctz((unsigned)r);v^=A[i];r&=r-1;}return v;}
Mat compose(const Mat&A,const Mat&B){Mat C{};for(int i=0;i<N;i++) C[i]=prod(A[i],B);return C;}
Mat dense(mt19937_64& g){Mat A{};Basis b;for(int i=0;i<N;i++){R r;do{r=g()&4095;}while(!b.add(r));A[i]=r;}return A;}
Mat perm(mt19937_64&g){Mat A=eye();shuffle(A.begin(),A.end(),g);return A;}
Mat block(mt19937_64&g){Mat A{};for(int j=0;j<N;j+=4){Basis b;for(int i=j;i<j+4;i++){R r;do{r=(g()&15)<<j;}while(!b.add(r));A[i]=r;}}return A;}
struct Stat {long long full=0, sumrank=0, target=0, parity=0;array<long long,13> hist{};void save(const Basis&b){full+=b.rank==N;sumrank+=b.rank;target+=b.contains(3);parity+=b.contains(4095);hist[b.rank]++;}};
struct Result {Basis b;array<int,T> ids{};};
Result greedy(const Obs&o,int steps){Result res;for(int t=0;t<steps;t++){int best=-1;Basis win;for(int j=0;j<K;j++){Basis b=res.b;add(b,o[t][j]);if(best<0||b.rank>win.rank){best=j;win=b;}}res.b=win;res.ids[t]=best;}return res;}
int exact(const Obs&o,int t,Basis b,int best,long long&nodes){++nodes;if(t==6)return max(best,b.rank);if(min(N,b.rank+2*(6-t))<=best)return best;array<pair<int,int>,K> ord{};for(int j=0;j<K;j++){Basis c=b;add(c,o[t][j]);ord[j]={c.rank,j};}sort(ord.rbegin(),ord.rend());for(auto [rank,j]:ord){if(min(N,rank+2*(5-t))<=best)continue;Basis c=b;add(c,o[t][j]);best=exact(o,t+1,c,best,nodes);if(best==N)return best;}return best;}
int main(){const int reps=40000;const uint64_t seed=20261203;mt19937_64 g(seed);auto start=chrono::steady_clock::now();ofstream f("/mnt/data/mirror_observability_summary.csv");f<<"model,schedule,n,full,sum_rank,target_x0_x1,parity_all,hist_0,hist_1,hist_2,hist_3,hist_4,hist_5,hist_6,hist_7,hist_8,hist_9,hist_10,hist_11,hist_12\n";ofstream aux("/mnt/data/mirror_observability_checks.csv");aux<<"model,rotation_equivalence_checks,rotation_mismatches,exact_cases,greedy_optimal,exact_full,greedy_full_in_exact,exact_nodes,full_rank_6,detected_single_errors_6,total_single_errors_6,full_rank_8,detected_single_errors_8,total_single_errors_8\n";const char*names[]={"identity","permutation","block_diagonal","dense_invertible","time_varying_dense"};const char* schedules[]={"fixed_first","cyclic","random","best_fixed","greedy_rank","greedy_rank_8"};
for(int mode=0;mode<5;mode++){array<Stat,6> s{};long long eq=0,mis=0,optimal=0,exfull=0,greedyfull=0,nodes=0,detect6=0,detect8=0,err6=0,err8=0,full6=0,full8=0;for(int z=0;z<reps;z++){Mat A=mode==0?eye():mode==1?perm(g):mode==2?block(g):dense(g);Mat P=eye();array<pair<int,int>,K> sensors{};set<pair<int,int>> used;for(auto& se:sensors){int i,j;do{i=g()%N;j=g()%N;if(i>j)swap(i,j);}while(i==j||!used.insert({i,j}).second);se={i,j};}Obs o{};for(int t=0;t<T;t++){for(int k=0;k<K;k++)o[t][k]={P[sensors[k].first],P[sensors[k].second]};P=compose(mode==4?dense(g):A,P);}Basis fixed,cyc,rnd,rot,bestfix;for(int t=0;t<6;t++){add(fixed,o[t][0]);add(cyc,o[t][t%K]);add(rnd,o[t][g()%K]);auto [a,b]=o[t][0];switch(g()%6){case 0:add(rot,{a,b});break;case 1:add(rot,{b,a});break;case 2:add(rot,{a,R(a^b)});break;case 3:add(rot,{R(a^b),a});break;case 4:add(rot,{b,R(a^b)});break;case 5:add(rot,{R(a^b),b});break;}}eq++;bool same=fixed.rank==rot.rank;for(R r:fixed.b)same&=rot.contains(r);for(R r:rot.b)same&=fixed.contains(r);mis+=!same;for(int j=0;j<K;j++){Basis b;for(int t=0;t<6;t++)add(b,o[t][j]);if(b.rank>bestfix.rank)bestfix=b;}auto gr=greedy(o,6),gr8=greedy(o,8);s[0].save(fixed);s[1].save(cyc);s[2].save(rnd);s[3].save(bestfix);s[4].save(gr.b);s[5].save(gr8.b);
if(z<200){int opt=exact(o,0,Basis{},gr.b.rank,nodes);optimal+=opt==gr.b.rank;exfull+=opt==N;greedyfull+=gr.b.rank==N;}
for(int steps:{6,8}){const auto& result=steps==6?gr:gr8;if(result.b.rank!=N)continue;auto& ful=steps==6?full6:full8;auto& det=steps==6?detect6:detect8;auto& err=steps==6?err6:err8;++ful;vector<R> rows;for(int t=0;t<steps;t++){auto p=o[t][result.ids[t]];rows.push_back(p.a);rows.push_back(p.b);}for(int i=0;i<(int)rows.size();i++){Basis b;for(int j=0;j<(int)rows.size();j++)if(i!=j)b.add(rows[j]);det+=b.rank==N;err++;}}
}for(int j=0;j<6;j++){auto a=s[j];f<<names[mode]<<','<<schedules[j]<<','<<reps<<','<<a.full<<','<<a.sumrank<<','<<a.target<<','<<a.parity;for(auto x:a.hist)f<<','<<x;f<<'\n';}aux<<names[mode]<<','<<eq<<','<<mis<<','<<200<<','<<optimal<<','<<exfull<<','<<greedyfull<<','<<nodes<<','<<full6<<','<<detect6<<','<<err6<<','<<full8<<','<<detect8<<','<<err8<<'\n';cerr<<names[mode]<<" done\n";}
cerr<<"elapsed_ms "<<chrono::duration<double,milli>(chrono::steady_clock::now()-start).count()<<'\n';}
