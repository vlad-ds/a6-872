#include "portable_std.hpp"
using namespace std;
#pragma pack(push,1)
struct Input{uint64_t c0,c1,l0,l1,l2;uint16_t om[7],h0,h1,k0,k1;uint8_t on,dh,dk;};
#pragma pack(pop)
struct M2{uint64_t a=0,b=0;}; struct L3{uint64_t a=0,b=0,c=0;};
static inline bool hasC(M2 m,int c){return c<64?((m.a>>c)&1):((m.b>>(c-64))&1);} 
static inline void addC(M2& m,int c){if(c<64)m.a|=1ull<<c;else m.b|=1ull<<(c-64);} 
static inline int pop(M2 m){return __builtin_popcountll(m.a)+__builtin_popcountll(m.b);} 
static inline bool hasL(L3 m,int l){return l<64?((m.a>>l)&1):l<128?((m.b>>(l-64))&1):((m.c>>(l-128))&1);} 
static inline void addL(L3& m,int l){if(l<64)m.a|=1ull<<l;else if(l<128)m.b|=1ull<<(l-64);else m.c|=1ull<<(l-128);} 
array<array<int,5>,144> LC; array<uint16_t,720> pLoop,pClass; array<M2,144> LM;
uint64_t states=0,rootTrials=0,nodes=0,maskTrials=0,valid=0;

struct Solver{
 Input in{}; int dh,dk; L3 cleanLoops; M2 cleanClasses; array<int,120> owner; vector<int> cleanLoopList;
 array<int,2> hBL,kBL,hBC,kBC; vector<int> hRoots,kRoots; L3 usedLoops; M2 usedClasses; array<int,120> own;
 int remH,remK; vector<pair<int,int>> added; // loop, owner
 vector<int> requiredLoopsH, requiredLoopsK;

 vector<int> mandatoryClasses(int l,int color) const{
  vector<int> v; auto const& BL=color==21?hBL:kBL; auto const& BC=color==21?hBC:kBC;
  for(int i=0;i<2;i++) if(BL[i]==l && find(v.begin(),v.end(),BC[i])==v.end()) v.push_back(BC[i]);
  return v;
 }
 bool rootMaskOptions(int l,int color,int targetDef, vector<pair<M2,int>>& out){
  auto mand=mandatoryClasses(l,color); int maxd=(color==21?dh:dk);
  for(int d=0;d<=maxd;d++){
   if(5-d<(int)mand.size())continue;
   for(int sm=0;sm<32;sm++) if(__builtin_popcount((unsigned)sm)==5-d){
    M2 m{}; bool ok=true; for(int j=0;j<5;j++)if(sm>>j&1)addC(m,LC[l][j]);
    for(int c:mand)if(!hasC(m,c))ok=false;
    if(!ok)continue;
    if((m.a&cleanClasses.a)||(m.b&cleanClasses.b))continue;
    out.push_back({m,d});
   }
  }
  return !out.empty();
 }
 bool allReqLoopsUsed() const{
  for(int l:requiredLoopsH)if(!hasL(usedLoops,l))return false;
  for(int l:requiredLoopsK)if(!hasL(usedLoops,l))return false;
  return true;
 }
 bool rec(int depth){
  nodes++;
  if(depth==3){
   if(remH||remK||!allReqLoopsUsed()||pop(usedClasses)!=120)return false;
   valid++;return true;
  }
  // Minimum remaining loop slots needed for unselected mandatory boundary loops.
  int missing=0; for(int l:requiredLoopsH)if(!hasL(usedLoops,l))missing++;
  for(int l:requiredLoopsK)if(!hasL(usedLoops,l))missing++;
  if(missing>3-depth)return false;
  if(remH+remK>4*(3-depth))return false;
  // Every added loop intersects the existing class union in exactly one selected class.
  for(int l=0;l<144;l++){
   if(hasL(usedLoops,l))continue;
   bool reqH=find(requiredLoopsH.begin(),requiredLoopsH.end(),l)!=requiredLoopsH.end();
   bool reqK=find(requiredLoopsK.begin(),requiredLoopsK.end(),l)!=requiredLoopsK.end();
   if(reqH&&reqK)continue;
   vector<int> mandH=reqH?mandatoryClasses(l,21):vector<int>{};
   vector<int> mandK=reqK?mandatoryClasses(l,22):vector<int>{};
   for(int sm=1;sm<32;sm++){
    maskTrials++; M2 m{}; int inter=0,parent=-1; bool ok=true;
    for(int j=0;j<5;j++)if(sm>>j&1){int c=LC[l][j];addC(m,c);if(hasC(usedClasses,c)){inter++;parent=c;}}
    if(inter!=1)continue;
    int comp=own[parent]; if(comp<0)continue;
    if(reqH&&comp!=21)continue; if(reqK&&comp!=22)continue;
    for(int c:mandH)if(!hasC(m,c))ok=false; for(int c:mandK)if(!hasC(m,c))ok=false; if(!ok)continue;
    int d=5-__builtin_popcount((unsigned)sm);
    if(comp==21){if(d>remH)continue;}else if(comp==22){if(d>remK)continue;}else if(d!=0)continue;
    // All selected new classes inherit the parent component.
    L3 oldLoops=usedLoops; M2 oldClasses=usedClasses; vector<pair<int,int>> changed;
    addL(usedLoops,l); for(int j=0;j<5;j++)if(sm>>j&1){int c=LC[l][j];if(!hasC(usedClasses,c)){addC(usedClasses,c);own[c]=comp;changed.push_back({c,-1});}}
    if(comp==21)remH-=d; else if(comp==22)remK-=d; added.push_back({l,comp});
    if(rec(depth+1))return true;
    added.pop_back(); if(comp==21)remH+=d; else if(comp==22)remK+=d;
    for(auto [c,_]:changed)own[c]=-1; usedLoops=oldLoops;usedClasses=oldClasses;
   }
  }
  return false;
 }
 bool solve(Input const& ii){
  states++; in=ii; dh=ii.dh;dk=ii.dk; cleanLoops={ii.l0,ii.l1,ii.l2};cleanClasses={ii.c0,ii.c1};
  hBL={pLoop[ii.h0],pLoop[ii.h1]};kBL={pLoop[ii.k0],pLoop[ii.k1]};hBC={pClass[ii.h0],pClass[ii.h1]};kBC={pClass[ii.k0],pClass[ii.k1]};
  requiredLoopsH.assign(hBL.begin(),hBL.end());sort(requiredLoopsH.begin(),requiredLoopsH.end());requiredLoopsH.erase(unique(requiredLoopsH.begin(),requiredLoopsH.end()),requiredLoopsH.end());
  requiredLoopsK.assign(kBL.begin(),kBL.end());sort(requiredLoopsK.begin(),requiredLoopsK.end());requiredLoopsK.erase(unique(requiredLoopsK.begin(),requiredLoopsK.end()),requiredLoopsK.end());
  for(int l:requiredLoopsH)if(find(requiredLoopsK.begin(),requiredLoopsK.end(),l)!=requiredLoopsK.end())return false;
  own.fill(-1); cleanLoopList.clear(); int cid=0; M2 recon{};
  // Reconstruct each clean root's selected mask from its loop and the recorded omitted incidence IDs.
  for(int l=0;l<144;l++)if(hasL(cleanLoops,l)){
   cleanLoopList.push_back(l);M2 m=LM[l];
   for(int q=0;q<ii.on;q++){int iid=ii.om[q];if(iid/5==l){int c=LC[l][iid%5];if(c<64)m.a&=~(1ull<<c);else m.b&=~(1ull<<(c-64));}}
   for(int j=0;j<5;j++){int c=LC[l][j];if(hasC(m,c)){if(own[c]!=-1)return false;own[c]=cid;addC(recon,c);}}
   cid++;
  }
  if(cid!=21 || recon.a!=cleanClasses.a || recon.b!=cleanClasses.b)return false;
  // Root each anomalous component at one of its boundary loops. This is complete because a tree may be rerooted at any loop vertex.
  for(int hr:requiredLoopsH) for(int kr:requiredLoopsK){
   if(hr==kr||hasL(cleanLoops,hr)||hasL(cleanLoops,kr))continue; rootTrials++;
   vector<pair<M2,int>> ho,ko;rootMaskOptions(hr,21,dh,ho);rootMaskOptions(kr,22,dk,ko);
   for(auto [hm,hd]:ho)for(auto [km,kd]:ko){
    if((hm.a&km.a)||(hm.b&km.b))continue;
    usedLoops=cleanLoops;addL(usedLoops,hr);addL(usedLoops,kr);usedClasses=cleanClasses;own=owner; // overwritten below
    // restore clean owners (owner member was not populated; use local reconstruction again)
    own.fill(-1);int cc=0;for(int l:cleanLoopList){M2 m=LM[l];for(int q=0;q<ii.on;q++){int iid=ii.om[q];if(iid/5==l){int c=LC[l][iid%5];if(c<64)m.a&=~(1ull<<c);else m.b&=~(1ull<<(c-64));}}for(int j=0;j<5;j++){int c=LC[l][j];if(hasC(m,c))own[c]=cc;}cc++;}
    bool ok=true;for(int j=0;j<5;j++){int c=LC[hr][j];if(hasC(hm,c)){if(own[c]!=-1)ok=false;own[c]=21;addC(usedClasses,c);}}for(int j=0;j<5;j++){int c=LC[kr][j];if(hasC(km,c)){if(own[c]!=-1)ok=false;own[c]=22;addC(usedClasses,c);}}if(!ok)continue;
    remH=dh-hd;remK=dk-kd;added.clear();if(rec(0))return true;
   }
  }
  return false;
 }
};
int main(int argc,char**argv){
 if(argc<2){cerr<<"usage: file [begin end]\n";return 2;}ifstream ld("loop_data.bin",ios::binary);uint16_t l,c;array<int,144> n{};
 for(int p=0;p<720;p++){ld.read((char*)&l,2);ld.read((char*)&c,2);pLoop[p]=l;pClass[p]=c;if(n[l]<5)LC[l][n[l]++]=c;}
 for(int x=0;x<144;x++){ld.read((char*)&LM[x].a,8);ld.read((char*)&LM[x].b,8);sort(LC[x].begin(),LC[x].end());}
 ifstream f(argv[1],ios::binary);uint64_t N;f.read((char*)&N,8);vector<Input> rows(N);f.read((char*)rows.data(),N*sizeof(Input));uint64_t b=argc>2?stoull(argv[2]):0,e=argc>3?stoull(argv[3]):N; e=min(e,N);
 Solver S;auto t=chrono::steady_clock::now();uint64_t found=0;for(uint64_t i=b;i<e;i++)if(S.solve(rows[i])){cout<<"FOUND "<<i<<"\n";found++;break;}
 cout<<"DONE file "<<argv[1]<<" begin "<<b<<" end "<<e<<" states "<<(e-b)<<" found "<<found<<" roots "<<rootTrials<<" nodes "<<nodes<<" masks "<<maskTrials<<" valid "<<valid<<" sec "<<chrono::duration<double>(chrono::steady_clock::now()-t).count()<<"\n";return found?2:0;
}
