import os,sys,json as J
from urllib.request import*
U=os.environ['MAKEFUN_ENV_URL']
def P(p,b):
 q=Request(U+p,data=J.dumps(b).encode(),headers={'content-type':'application/json'})
 try:
  with urlopen(q) as r:return J.load(r)
 except Exception:return None
D=((1,-1),(1,1),(-1,-1),(-1,1))
SP=[];JP=[]
for s in range(64):
 r,f=s>>3,s&7;a=[];b=[]
 for dr,df in D:
  x,y=r+dr,f+df;X,Y=r+2*dr,f+2*df
  a.append(x*8+y if 0<=x<8 and 0<=y<8 else -1)
  b.append((x*8+y,X*8+Y) if 0<=X<8 and 0<=Y<8 else (-1,-1))
 SP.append(a);JP.append(b)
Z=[(i+1)*0x9E3779B97F4A7C15&0xFFFFFFFFFFFFFFFF for i in range(257)]
B=[0]*64;SD=0;H=0;N=0;TT={};KL=[[0,0] for _ in range(64)];HS=[0]*4096
BUD=25000;K=230
class X(Exception):pass
def dirs(v):return (0,1) if v==1 else (2,3) if v==3 else (0,1,2,3)
def jf(s,v,p,c,o):
 g=0
 for k in dirs(v):
  m,t=JP[s][k]
  if t>=0 and not B[t] and B[m] and (B[m]<3)!=(v<3):
   g=1;cv=B[m];B[s]=0;B[t]=v;B[m]=0
   if v==1 and t>55 or v==3 and t<8:o.append((p+(t,),c+((m,cv),)))
   else:jf(t,v,p+(t,),c+((m,cv),),o)
   B[m]=cv;B[t]=0;B[s]=v
 if not g and c:o.append((p,c))
def gen(tt=None,pl=0,q=0):
 o=[]
 for s in range(64):
  v=B[s]
  if v and (v<3)==(SD==0):jf(s,v,(s,),(),o)
 if o:
  r=[]
  for p,c in o:
   v=B[p[0]];sc=1000+sum(100 if cv in(1,3) else K for _,cv in c)-(5 if v in(2,4) else 0)
   if (v==1 and p[-1]>55) or (v==3 and p[-1]<8):sc+=500
   if p==tt:sc=100000
   r.append((sc,p,c))
  r.sort(reverse=True);return r
 if q:return []
 r=[]
 for s in range(64):
  v=B[s]
  if v and (v<3)==(SD==0):
   for k in dirs(v):
    t=SP[s][k]
    if t>=0 and not B[t]:
     p=(s,t);sc=100
     if (v==1 and t>55) or (v==3 and t<8):sc+=500
     if p==KL[pl][0]:sc+=900
     elif p==KL[pl][1]:sc+=450
     sc+=min(HS[s*64+t]//32,150)
     if p==tt:sc=100000
     r.append((sc,p,()))
 r.sort(reverse=True);return r
def mk(p,c):
 global H,SD
 f=p[0];t=p[-1];v=B[f];h=H;ch=[(f,v)];B[f]=0
 for s,cv in c:ch.append((s,cv));B[s]=0;H^=Z[s*4+cv-1]
 nv=2 if v==1 and t>55 else 4 if v==3 and t<8 else v
 ch.append((t,0));B[t]=nv;H^=Z[f*4+v-1]^Z[t*4+nv-1]^Z[256];SD^=1
 return (ch,h)
def un(st):
 global H,SD
 ch,h=st
 for s,v in reversed(ch):B[s]=v
 H=h;SD^=1
def E():
 s=0
 for i in range(64):
  v=B[i]
  if v:
   r=i>>3;f=i&7
   if v==1:s+=100+6*r+(4 if 3<=f<=4 else 0)+(6 if r==0 else 0)
   elif v==2:s+=K+(4-max(abs(r-3),abs(f-3)))*2
   elif v==3:s-=100+6*(7-r)+(4 if 3<=f<=4 else 0)+(6 if r==7 else 0)
   else:s-=K+(4-max(abs(r-3),abs(f-3)))*2
 return (s if SD==0 else -s)+5
def Q(a,b,pl):
 global N
 N+=1
 if N>BUD:raise X
 s=E()
 if s>=b:return b
 if s>a:a=s
 if pl>32:return a
 for sc,p,c in gen(None,pl,1):
  st=mk(p,c);v=-Q(-b,-a,pl+1);un(st)
  if v>=b:return b
  if v>a:a=v
 return a
def S(d,a,b,pl):
 global N
 N+=1
 if N>BUD:raise X
 e=TT.get(H)
 if e and e[0]>=d:
  if e[1]==0:return e[2]
  if e[1]==1 and e[2]>=b:return e[2]
  if e[1]==2 and e[2]<=a:return e[2]
 if d<=0:return Q(a,b,pl)
 mv=gen(e[3] if e else None,pl)
 if not mv:return -10000+pl
 a0=a;bp=None;bv=-99999
 for sc,p,c in mv:
  st=mk(p,c);v=-S(d-1,-b,-a,pl+1);un(st)
  if v>bv:bv=v;bp=p
  if v>a:a=v
  if a>=b:
   if not c:
    if KL[pl][0]!=p:KL[pl][1]=KL[pl][0];KL[pl][0]=p
    HS[p[0]*64+p[-1]]+=d*d
   TT[H]=(d,1,bv,p);return bv
 TT[H]=(d,2 if bv<=a0 else 0,bv,bp)
 return bv
def best():
 global N
 mv=gen(None,0)
 if len(mv)==1:return mv[0][1]
 bm=mv[0][1]
 for d in range(4,13):
  N=0
  try:
   mv.sort(key=lambda m:m[1]!=bm);a=-99999
   for sc,p,c in mv:
    st=mk(p,c);v=-S(d-1,-99999,-a,1);un(st)
    if v>a:a=v;bm=p
  except X:break
 return bm
def parse(p):
 global B,H,SD
 B=[0]*64;H=0;f=p.split()
 for i,ch in enumerate(f[0]):
  if ch!='.':
   s=(i//4)*8+(i%4)*2+(i//4)%2;v={'b':1,'B':2,'w':3,'W':4}[ch];B[s]=v;H^=Z[s*4+v-1]
 SD=0 if f[1]=='b' else 1
 if SD:H^=Z[256]
def ms(p):return ''.join(chr(97+(s&7))+str((s>>3)+1) for s in p)
def choose(g):
 parse(g['position']);s=ms(best())
 return s if s in g['legal_moves'] else g['legal_moves'][0]
if __name__=='__main__':
 while 1:
  g=P('/game',{}) or P('/game',{})
  if not g or g.get('status')=='done':break
  while g.get('status')=='your_move':
   g=P('/move',{'game':g['game'],'move':choose(g)}) or P('/game',{})
   if not g:break
