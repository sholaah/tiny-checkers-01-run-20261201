import os,json
import http.client as Y
h,p=os.getenv('MAKEFUN_ENV_URL')[7:].split(':');C=Y.HTTPConnection(h,int(p))
def P(a,b):
 C.request('POST',a,json.dumps(b))
 r=C.getresponse();t=r.read()
 if r.status-200:raise Exception
 return json.loads(t)
S=[-1]*128;J=S[:];F=[0]*32;G=F[:]
for q in range(32):
 r=q//4;f=(q%4)*2+(r&1)
 for d in range(4):
  x=r+1-d//2*2;y=f+d%2*2-1
  if 0<=x<8 and 0<=y<8:S[q*4+d]=x*4+y//2
  x=r+2-d//2*4;y=f+d%2*4-2
  if 0<=x<8 and 0<=y<8:J[q*4+d]=x*4+y//2
 F[q]=100+(0,0,2,4,7,11,16,0)[r]+3*(2<=r<=5 and 2<=f<=5)-(f in(0,7))+((0,8,4,8)[f//2] if r==0 else 0)
 G[q]=175+3*(min(f,7-f)+min(r,7-r))-6
T=100000;TT={};KL={};HS={};Z=[0]*4
def E(B,W,K,s):
 m=v=n=0;x=B
 while x:
  q=(x&-x).bit_length()-1;x&=x-1;n+=1;k=K>>q&1;m+=175 if k else 100;v+=G[q] if k else F[q]
 x=W
 while x:
  q=(x&-x).bit_length()-1;x&=x-1;n+=1;k=K>>q&1;m-=175 if k else 100;v-=G[31-q] if k else F[31-q]
 v+=int(m*(24-n)/96)
 return v if s==0 else -v
def jm(fr,sq,kg,ds,oc,th,tk,pa,cr,ms,sn):
 a=0
 for d in ds:
  l=J[sq*4+d]
  if l<0 or oc>>l&1:continue
  md=S[sq*4+d]
  if not th>>md&1:continue
  a=1;t=tk|1<<md
  if not kg and cr>>l&1:
   k=(fr,l,t)
   if k not in sn:sn.add(k);ms.append((fr,l,t,1,pa+(l,)))
  else:jm(fr,l,kg,ds,oc&~(1<<md),th&~(1<<md),t,pa+(l,),cr,ms,sn)
 if not a and tk:
  k=(fr,sq,tk)
  if k not in sn:sn.add(k);ms.append((fr,sq,tk,0,pa))
def gn(B,W,K,s):
 u=B if s==0 else W;th=W if s==0 else B;o=B|W;cr=0xF0000000 if s==0 else 15;ms=[];sn=set();x=u
 while x:
  q=(x&-x).bit_length()-1;x&=x-1;kg=K>>q&1
  jm(q,q,kg,(0,1,2,3)if kg else(0,1)if s==0 else(2,3),o&~(1<<q),th,0,(q,),cr,ms,sn)
 if ms:return ms
 x=u
 while x:
  q=(x&-x).bit_length()-1;x&=x-1;kg=K>>q&1
  for d in(0,1,2,3)if kg else(0,1)if s==0 else(2,3):
   t=S[q*4+d]
   if t>=0 and not o>>t&1:ms.append((q,t,0,1 if not kg and cr>>t&1 else 0,(q,t)))
 return ms
def mk(B,W,K,s,m,q):
 f,t,tk,cr,_=m;fb=1<<f;tb=1<<t;kg=K>>f&1
 K=K&~fb&~tk
 if kg or cr:K|=tb
 if s==0:B=B&~fb|tb;W=W&~tk
 else:W=W&~fb|tb;B=B&~tk
 return B,W,K,1-s,0 if tk else q+1
def sr(B,W,K,s,q,pl,dp,a,b):
 Z[0]+=1
 if Z[2] and Z[0]>=Z[2]:Z[1]=1;return 0
 if q>=40:return 0
 mv=gn(B,W,K,s)
 if not mv:return -T+pl
 if Z[3]+pl>=400:return 0
 cp=mv[0][2]!=0
 if pl>=128 or dp<=0 and not cp:return E(B,W,K,s)
 dp=dp if dp>0 else 0
 k=(B,W,K,s,q);e=TT.get(k);tm=None
 if e and e[0]>=dp:
  v=e[1]-(pl if e[1]>90000 else -pl if e[1]<-90000 else 0)
  if e[2]==0 or e[2]==1 and v>=b or e[2]==2 and v<=a:return v
  tm=e[3:]
 o=[]
 for m in mv:
  if tm and m[:3]==tm:v=100000
  elif m[2]:v=10000+16*m[2].bit_count()+(100 if m[3] else 0)
  elif m[3]:v=5000
  elif KL.get(pl)==(m[0],m[1]):v=4000
  else:v=HS.get((s,m[0],m[1]),0)
  o.append((v,m))
 o.sort(reverse=True)
 a0=a;bs=-T-1;bm=o[0][1]
 for _,m in o:
  v=-sr(*mk(B,W,K,s,m,q),pl+1,dp-1,-b,-a)
  if Z[1]:return 0
  if v>bs:bs=v;bm=m
  if v>a:a=v
  if a>=b:
   if not m[2] and not m[3]:KL[pl]=(m[0],m[1]);HS[(s,m[0],m[1])]=HS.get((s,m[0],m[1]),0)+dp*dp+1
   break
 w=bs+(pl if bs>90000 else -pl if bs<-90000 else 0)
 TT[k]=(dp,w,2 if bs<=a0 else 1 if bs>=b else 0,*bm[:3])
 return bs
def rt(B,W,K,s,q,gp):
 mv=gn(B,W,K,s)
 if len(mv)==1:return mv[0]
 Z[3]=gp
 n=(B|W).bit_count();L=4000 if n>=17 else 7000 if n>=11 else 12000;o=[(0,m) for m in mv];bs=mv[0]
 for d in range(1,64):
  Z[2]=0 if d==1 else L;Z[0]=0;Z[1]=0;al=-T-1
  for i,(_,m) in enumerate(o):
   v=-sr(*mk(B,W,K,s,m,q),1,d-1,-T-1,-al)
   if Z[1]:break
   o[i]=(v,m)
   if v>al:al=v
  if Z[1]:break
  o.sort(reverse=True);bs=o[0][1]
  if o[0][0]>T-200:break
 return bs
def nm(s):
 r=s//4;return 'abcdefgh'[(s%4)*2+(r&1)]+str(r+1)
while True:
 g=P('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':
  t=g['position'];B=W=K=0
  for i in range(32):
   c=t[i]
   if c=='.':continue
   if c in 'bB':B|=1<<i
   else:W|=1<<i
   if c.isupper():K|=1<<i
  try:m=rt(B,W,K,t[33]!='b',int(t[35:]),g['plies'])
  except:m=None
  mv=''.join(nm(s) for s in m[4]) if m else g['legal_moves'][0]
  try:g=P('/move',{'game':g['game'],'move':mv})
  except:print('refused',mv);g=P('/move',{'game':g['game'],'move':g['legal_moves'][0]})
