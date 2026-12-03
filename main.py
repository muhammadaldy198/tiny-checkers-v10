import json,os,urllib.request as U
# 32-square PVS/TT/LMR engine, texel-style PST, deterministic node budget
A=[0,3,6,11,18,30,48,0];C=[-4,4,6,0,0,6,4,-4];MP=[100+A[i//4]+C[(i//4&1)*4+i%4]+(7 if i<4 else 0)for i in range(32)];KP=[180-(abs(2*(i//4)-7)+abs(4*(i%4)+2*(i//4&1)-7))//2 for i in range(32)];T=((MP,KP),([-x for x in MP[::-1]],[-x for x in KP[::-1]]));NB=[]
for i in range(32):
 r=i//4;c=2*(i%4)+(r&1);NB.append([((r+dr)*4+(c+dc)//2 if 0<=r+dr<8 and 0<=c+dc<8 else-1,(r+2*dr)*4+(c+2*dc)//2 if 0<=r+2*dr<8 and 0<=c+2*dc<8 else-1)for dr,dc in((1,-1),(1,1),(-1,1),(-1,-1))])
TT={};nd=[0];bd=[0];sp=[0];INF=10**9
class X(Exception):pass
def cp(B,W,K,t):
 out=[]
 def jmp(p,b,w,k,cap,frm,pth):
  kg=k>>p&1;fd=0
  for mid,land in(NB[p]if kg else NB[p][t*2:t*2+2]):
   if land>=0 and((w if t==0 else b)>>mid&1)and not((b|w)>>land&1):
    fd=1;mb,lb=1<<mid,1<<land;nb,nw=((b^(1<<p))|lb,w&~mb)if t==0 else(b&~mb,(w^(1<<p))|lb);nk=k&~(mb|(1<<p))
    if kg:nk|=lb
    pr=not kg and land//4==(7 if t==0 else 0)
    if pr or not jmp(land,nb,nw,nk,cap|mb,frm,pth+(land,)):out.append((frm,land,cap|mb,pr,pth+(land,)))
  return fd
 bb=B if t==0 else W
 while bb:
  l=bb&-bb;i=l.bit_length()-1;bb^=l;jmp(i,B,W,K,0,i,(i,))
 return out
def gn(B,W,K,t):
 mv=cp(B,W,K,t)
 if mv:return mv
 out=[];bb=B if t==0 else W
 while bb:
  l=bb&-bb;i=l.bit_length()-1;bb^=l;kg=K>>i&1
  for to,_ in(NB[i]if kg else NB[i][t*2:t*2+2]):
   if to>=0 and not((B|W)>>to&1):out.append((i,to,0,to//4==(7 if t==0 else 0)and not kg,(i,to)))
 return out
def ap(B,W,K,t,m,ev):
 frm,to,cap,pr=m[:4];fb,tb=1<<frm,1<<to;wk=K>>frm&1;ev+=T[t][wk or pr][to]-T[t][wk][frm];c=cap
 while c:
  l=c&-c;i=l.bit_length()-1;c^=l;ev-=T[1-t][K>>i&1][i]
 B,W=((B^fb)|tb,W&~cap)if t==0 else(B&~cap,(W^fb)|tb);K&=~(fb|cap)
 if wk or pr:K|=tb
 return B,W,K,ev
def q(B,W,K,t,a,b,ev):
 nd[0]+=1
 if nd[0]>bd[0]:raise X
 mv=cp(B,W,K,t)
 if not mv:
  e=ev+(ev//10 if abs(ev)>160 else 0);return e if t==0 else-e
 best=-INF
 for m in mv:
  nb,nw,nk,nev=ap(B,W,K,t,m,ev);v=-q(nb,nw,nk,1-t,-b,-a,nev);best=max(best,v);a=max(a,v)
  if a>=b:break
 return best
def S(B,W,K,t,dep,a,b,nc,ev):
 nd[0]+=1
 if nd[0]>bd[0]:raise X
 if nc>=40:return 0
 if dep<=0:return q(B,W,K,t,a,b,ev)
 key=(B,W,K,t,nc//29*nc);e=TT.get(key);ttm=e[2]if e else None
 if e and e[0]>=dep:return e[1]
 mv=gn(B,W,K,t)
 if not mv:return-99999-dep
 mv.sort(key=lambda m:(m[:4]==ttm,m[2].bit_count()+m[3]),reverse=True);best=-INF;bm=mv[0];a0=a
 for i,m in enumerate(mv):
  nb,nw,nk,nev=ap(B,W,K,t,m,ev);nn=0 if m[2]else nc+1;rd=dep-1-(dep>=3 and i>2 and not m[2]and not m[3])
  if i==0:v=-S(nb,nw,nk,1-t,rd,-b,-a,nn,nev)
  else:
   v=-S(nb,nw,nk,1-t,rd,-a-1,-a,nn,nev)
   if a<v<b:v=-S(nb,nw,nk,1-t,dep-1,-b,-a,nn,nev)
  if v>best:best,bm=v,m
  a=max(a,v)
  if a>=b:break
 if len(TT)<400000:TT[key]=(dep if a0<best<b else-dep,best,bm[:4]);return best
def choose(pos,rt=1385,bn=None):
 s=pos.split();B=W=K=ev=0
 for i,ch in enumerate(s[0]):
  if ch in'bB':B|=1<<i;ev+=T[0][ch=='B'][i]
  if ch in'wW':W|=1<<i;ev+=T[1][ch=='W'][i]
  if ch in'BW':K|=1<<i
 t=s[1]!='b';nc=int(s[2]);mv=gn(B,W,K,t);best=mv[0]
 if len(mv)>1:
  bd[0]=bn or max(3000,min(120000,3000*1.55**(rt/100-9),(7500000-sp[0])/48));nd[0]=0;order=mv
  try:
   for dep in range(1,48):
    sc=[];a=-INF
    for m in order:
     nb,nw,nk,nev=ap(B,W,K,t,m,ev);v=-S(nb,nw,nk,1-t,dep-1,-INF,-a if sc else INF,0 if m[2]else nc+1,nev);sc.append((v,m));a=max(a,v)
    sc.sort(reverse=True);best=sc[0][1];order=[m for _,m in sc]
    if nd[0]>bd[0]/2:break
  except X:pass
  sp[0]+=nd[0]
 return''.join(chr(97+2*(i%4)+(i//4&1))+str(i//4+1)for i in best[4])
def main():
 u=os.environ['MAKEFUN_ENV_URL'].rstrip('/');TT.clear();sp[0]=0
 def post(p,o):return json.load(U.urlopen(U.Request(u+p,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'})))
 g=post('/game',{})
 while g['status']=='your_move':
  m=choose(g['position'],g['opponent_rating']);g=post('/move',{'game':g['game'],'move':m if m in g['legal_moves']else g['legal_moves'][0]})
  if g['status']=='over':g=post('/game',{})
if __name__=='__main__':main()
