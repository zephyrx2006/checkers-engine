import json,os,sys,urllib.request as u
E=os.environ['MAKEFUN_ENV_URL']
def P(p,b):
 r=u.Request(E+p,data=json.dumps(b).encode(),headers={'content-type':'application/json'})
 try:
  with u.urlopen(r) as x:return json.load(x)
 except Exception:sys.exit(1)
S=[[],[]];J=[[],[]]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2
 for k,dr in enumerate((1,-1)):
  s=[];j=[]
  for df in(-1,1):
   a,b=r+dr,f+df
   if 0<=a<8 and 0<=b<8:
    s.append(a*4+b//2);c,d=r+2*dr,f+2*df
    if 0<=c<8 and 0<=d<8:j.append((c*4+d//2,a*4+b//2))
  S[k].append(s);J[k].append(j)
M=[0]*32;K=[0]*32
for i in range(32):
 r=i//4;M[i]=r*5+(8 if r==0 else 2 if r==1 else 0)
 f=(i%4)*2+r%2;K[i]=6 if 2<=f<=5 and 2<=r<=5 else 0
for i in(13,14,17,18):M[i]+=4
def ev(b):
 s=0
 for i,p in enumerate(b):
  if p==1:s+=100+M[i]
  elif p==2:s+=200+K[i]
  elif p==3:s-=100+M[31-i]
  elif p==4:s-=200+K[31-i]
 return s
def cap(b,sd,pos):
 p=b[pos];kg=p in(2,4)
 dl=J[0][pos]+J[1][pos] if kg else J[0][pos] if sd==1 else J[1][pos]
 fo=(3,4) if sd==1 else(1,2);o=[]
 for t,m in dl:
  if b[m] in fo and b[t]==0:
   n=list(b);n[t]=n[pos];n[pos]=0;n[m]=0
   if sd==1 and t//4==7 and p==1 or sd==-1 and t//4==0 and p==3:
    n[t]=2 if sd==1 else 4;o.append(((pos,t),tuple(n)));continue
   c=cap(tuple(n),sd,t)
   if c:
    for pa,bd in c:o.append(((pos,)+pa,bd))
   else:o.append(((pos,t),tuple(n)))
 return o
def gen(b,sd):
 c=[]
 for i,p in enumerate(b):
  if sd==1 and p in(1,2) or sd==-1 and p in(3,4):c+=cap(b,sd,i)
 if c:return c
 o=[]
 for i,p in enumerate(b):
  if sd==1 and p in(1,2) or sd==-1 and p in(3,4):
   dl=S[0][i]+S[1][i] if p in(2,4) else S[0][i] if sd==1 else S[1][i]
   for t in dl:
    if b[t]==0:
     n=list(b);n[t]=n[i];n[i]=0
     if sd==1 and t//4==7 and p==1:n[t]=2
     if sd==-1 and t//4==0 and p==3:n[t]=4
     o.append(((i,t),tuple(n)))
 return o
T={};ND=0;BG=15000;KL=[[0,0] for _ in range(64)]
class X(Exception):pass
def qs(b,sd,a,be,pl):
 global ND
 c=[];h=False
 for i,p in enumerate(b):
  if sd==1 and p in(1,2) or sd==-1 and p in(3,4):
   c+=cap(b,sd,i)
   dl=S[0][i]+S[1][i] if p in(2,4) else S[0][i] if sd==1 else S[1][i]
   if any(b[t]==0 for t in dl):h=True
 if not c:return -100000+pl if not h else sd*ev(b)+6
 ND+=1
 if ND>BG:raise X
 c.sort(key=lambda m:-len(m[0]));s=-10**9
 for pa,nb in c:
  v=-qs(nb,-sd,-be,-a,pl+1)
  if v>s:s=v
  if s>a:a=s
  if a>=be:break
 return s
def sr(b,sd,d,a,be,pl):
 global ND
 ND+=1
 if ND>BG:raise X
 k=(b,sd);t=T.get(k)
 if t and t[0]>=d:
  _,v,fl,_,_=t
  if fl==0:return v
  if fl==1 and v>=be:return v
  if fl==2 and v<=a:return v
 mv=gen(b,sd)
 if not mv:return-100000+pl
 if d<=0:return qs(b,sd,a,be,pl)
 tm=t[3] if t else None
 kk=KL[pl]
 mv.sort(key=lambda m:(0 if tm and m[0]==tm else 1,-(len(m[0])>2 or abs(m[0][1]//4-m[0][0]//4)==2),0 if m[0][0]*32+m[0][1] in kk else 1))
 bs=-10**9;bm=None;al=a;fi=1
 for pa,nb in mv:
  if fi:v=-sr(nb,-sd,d-1,-be,-al,pl+1);fi=0
  else:
   v=-sr(nb,-sd,d-1,-al-1,-al,pl+1)
   if v>al:v=-sr(nb,-sd,d-1,-be,-al,pl+1)
  if v>bs:bs=v;bm=pa
  if bs>al:al=bs
  if al>=be:
   if len(pa)==2 and abs(pa[1]//4-pa[0]//4)==1:
    e=pa[0]*32+pa[1]
    if kk[0]!=e:kk[1]=kk[0];kk[0]=e
   break
 T[k]=(d,bs,2 if bs<=a else 1 if bs>=be else 0,bm,0)
 return bs
def sq(i):
 r=i//4;return 'abcdefgh'[(i%4)*2+r%2]+str(r+1)
def choose(pos,legal):
 mp={'.':0,'b':1,'B':2,'w':3,'W':4}
 f=pos.split();b=tuple(mp[c] for c in f[0]);sd=1 if f[1]=='b' else-1
 def pa(m):
  o=[]
  for j in range(0,len(m),2):
   fl=ord(m[j])-97;rk=int(m[j+1])-1;o.append(rk*4+(fl-rk%2)//2)
  return tuple(o)
 ps=[pa(m) for m in legal]
 if len(ps)==1:return legal[0]
 global T,ND
 if len(T)>300000:T.clear()
 ND=0;best=ps[0]
 for d in range(1,31):
  try:sr(b,sd,d,-10**9,10**9,0)
  except X:break
  t=T.get((b,sd))
  if t and t[3]:best=t[3]
  if ND>=BG:break
 return ''.join(sq(i) for i in best)
while True:
 g=P('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':
  g=P('/move',{'game':g['game'],'move':choose(g['position'],g['legal_moves'])})
 print('game',g['game'],g['outcome'],g['reason'],file=sys.stderr)
