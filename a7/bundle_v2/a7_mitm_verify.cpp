#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <limits>
#include <numeric>
#include <stdexcept>
#include <unordered_map>
#include <unordered_set>
#include <vector>

namespace {
constexpr int N=7, MAX_GAP=5, GAP_COUNT=6, RC=720, WORDS=(RC+63)/64, SUCC=6;
using Perm=std::array<int,N>;
using Mask=std::array<std::uint64_t,WORDS>;
struct MaskHash { size_t operator()(Mask const&m) const noexcept { uint64_t h=0x9e3779b97f4a7c15ULL; for(auto x:m){x^=x>>30;x*=0xbf58476d1ce4e5b9ULL;x^=x>>27;x*=0x94d049bb133111ebULL;x^=x>>31;h^=x+0x9e3779b97f4a7c15ULL+(h<<6)+(h>>2);} return (size_t)h; }};
uint32_t enc(Perm const&p){uint32_t x=0;for(int a:p)x=(x<<3)|a;return x;}
Perm rot(Perm const&p,int k){Perm q{};for(int i=0;i<N;i++)q[i]=p[(i+k)%N];return q;}
uint32_t rkey(Perm const&p){uint32_t b=UINT32_MAX;for(int k=0;k<N;k++)b=std::min(b,enc(rot(p,k)));return b;}
Perm Pmap(Perm const&z){Perm p{};p[0]=z[0];p[1]=z[6];for(int i=2;i<N;i++)p[i]=z[i-1];return p;}
Perm Ppow(Perm z,int g){while(g--)z=Pmap(z);return z;}
Perm shift(Perm const&z){Perm p{};for(int i=0;i<6;i++)p[i]=z[i+1];p[6]=z[0];return p;}

struct Sys{
 std::vector<Perm> ps, crep;
 std::unordered_map<uint32_t,int> pidx,cidx;
 std::vector<std::array<Mask,GAP_COUNT>> sup;
 std::vector<std::array<std::array<int,SUCC>,GAP_COUNT>> nxt;
 std::vector<std::array<uint16_t,RC>> relabel;
 Sys(){
  Perm p{};std::iota(p.begin(),p.end(),0);do{int id=ps.size();ps.push_back(p);pidx.emplace(enc(p),id);}while(std::next_permutation(p.begin(),p.end()));
  for(auto const&z:ps){auto k=rkey(z);if(!cidx.count(k)){int id=cidx.size();cidx[k]=id;crep.push_back(z);}}
  if(ps.size()!=5040||cidx.size()!=720)throw std::runtime_error("census");
  sup.resize(5040);nxt.resize(5040);
  for(int zi=0;zi<5040;zi++){
   auto const&z=ps[zi];auto sh=shift(z);int marker=sh[6];std::array<int,6> pre{};for(int i=0;i<6;i++)pre[i]=sh[i];
   std::array<int,6> inc{};for(int k=0;k<6;k++){Perm gen{};for(int i=0;i<6;i++)gen[i]=pre[(i+k)%6];gen[6]=marker;inc[k]=cidx.at(rkey(gen));}
   for(int g=0;g<=5;g++){
    Mask m{};for(int c:inc)m[c>>6]|=1ULL<<(c&63);for(int i=0;i<g;i++){int c=cidx.at(rkey(Ppow(z,i)));m[c>>6]&=~(1ULL<<(c&63));}sup[zi][g]=m;
    auto tr=Ppow(z,g);bool fixed[N]{};for(int i=3;i<N;i++)fixed[tr[i]]=true;std::array<int,3> rem{};int rr=0;for(int a=0;a<N;a++)if(!fixed[a])rem[rr++]=a;std::sort(rem.begin(),rem.end());int k=0;do{Perm q{};q[0]=rem[0];q[1]=rem[1];for(int i=3;i<N;i++)q[i-1]=tr[i];q[6]=rem[2];nxt[zi][g][k++]=pidx.at(enc(q));}while(std::next_permutation(rem.begin(),rem.end()));
   }
  }
  relabel.resize(5040);
  for(int zi=0;zi<5040;zi++){
   std::array<int,N> lab{};for(int i=0;i<N;i++)lab[ps[zi][i]]=i;
   for(int c=0;c<RC;c++){Perm q{};for(int i=0;i<N;i++)q[i]=lab[crep[c][i]];relabel[zi][c]=(uint16_t)cidx.at(rkey(q));}
  }
 }
 Mask norm(Mask const&m,int endpoint) const {Mask out{};for(int w=0;w<WORDS;w++){uint64_t x=m[w];while(x){int b=__builtin_ctzll(x);int c=64*w+b;if(c<RC){int d=relabel[endpoint][c];out[d>>6]|=1ULL<<(d&63);}x&=x-1;}}return out;}
};

struct Enumerator{
 Sys const&s; int L,C; bool normalize; Mask used{}; uint64_t nodes=0, leaves=0; std::unordered_set<Mask,MaskHash> recs;
 Enumerator(Sys const&ss,int l,int c,bool n):s(ss),L(l),C(c),normalize(n){recs.reserve(1000000);}
 bool dis(Mask const&m){for(int i=0;i<WORDS;i++)if(used[i]&m[i])return false;return true;}
 void tog(Mask const&m){for(int i=0;i<WORDS;i++)used[i]^=m[i];}
 void dfs(int z,int len,int cost){
  ++nodes; int rem=L-len;
  if(cost>C||cost+5*rem<C)return;
  if(len==L){if(cost==C){++leaves;recs.insert(normalize?s.norm(used,z):used);}return;}
  for(int g=0;g<=5&&cost+g<=C;g++){auto const&m=s.sup[z][g];if(!dis(m))continue;tog(m);for(int k=0;k<SUCC;k++)dfs(s.nxt[z][g][k],len+1,cost+g);tog(m);}
 }
};
}
bool masks_disjoint(Mask const&a,Mask const&b){for(int i=0;i<WORDS;i++)if(a[i]&b[i])return false;return true;}
int main(int argc,char**argv){try{
 if(argc!=5){std::cerr<<"usage: L1 C1 L2 C2\n";return 2;}
 int L1=std::stoi(argv[1]),C1=std::stoi(argv[2]),L2=std::stoi(argv[3]),C2=std::stoi(argv[4]);
 Sys s; auto t=std::chrono::steady_clock::now();
 Enumerator a(s,L1,C1,true), b(s,L2,C2,false);
 a.dfs(0,0,0); b.dfs(0,0,0);
 uint64_t pairs=0,disj=0;
 for(auto const&x:a.recs) for(auto const&y:b.recs){++pairs;if(masks_disjoint(x,y))++disj;}
 double sec=std::chrono::duration<double>(std::chrono::steady_clock::now()-t).count();
 std::cout<<"JOIN L1="<<L1<<" C1="<<C1<<" L2="<<L2<<" C2="<<C2
          <<" prefix_nodes="<<a.nodes<<" prefix_leaves="<<a.leaves<<" prefix_unique="<<a.recs.size()
          <<" suffix_nodes="<<b.nodes<<" suffix_leaves="<<b.leaves<<" suffix_unique="<<b.recs.size()
          <<" pairs="<<pairs<<" disjoint="<<disj<<" sec="<<sec<<"\n";
 return disj?1:0;
}catch(std::exception const&e){std::cerr<<e.what()<<"\n";return 2;}}
