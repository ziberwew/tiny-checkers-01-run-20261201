# Checkers v4 — rewrite Freya. Negamax+PVS+TT+quiescence, eval tapered, 12k node/move.
import json,os,sys,urllib.request
SQ=[(x,y) for y in range(8) for x in range(8) if (x+y)%2==0]
IX={q:i for i,q in enumerate(SQ)}
NM=[chr(97+x)+str(y+1) for x,y in SQ]
def _j():
 t={}
 for k in (1,-1,2,-2):
  t[k]=[]
  for i,(x,y) in enumerate(SQ):
   ds=[]
   for dx,dy in ((-1,-1),(1,-1),(-1,1),(1,1)):
    if k*k==1 and dy!=k: continue
    a=IX.get((x+dx,y+dy))
    if a is not None: ds.append((a,IX.get((x+2*dx,y+2*dy),-1)))
   t[k].append(ds)
 return t
J=_j()
DST=[[abs(x-u)+abs(y-v) for u,v in SQ] for x,y in SQ]
def PST(k,i):
 x,y=SQ[i];a=y if k>0 else 7-y;c=14-abs(2*x-7)-abs(2*y-7)
 return (100+3*a+c+8*(a==0),110+7*a+c//2) if k*k==1 else (180+3*c,230+4*c)
def ev(b,s):
 mg=eg=0;n=0;t=sum(b)
 for i,k in enumerate(b):
  if not k: continue
  v=1 if k>0 else -1;m,e=PST(k,i);mg+=v*m;eg+=v*e;n+=1
  mg+=2*v*sum(1 for j,_ in J[k][i] if not b[j])
  if k*k==1 and k*t>0: eg+=4*v*(i//4 if k>0 else 7-i//4)
  elif k*t>0: eg-=2*v*min((DST[i][j] for j,q in enumerate(b) if k*q<0),default=0)
 return s*(mg*n+eg*(24-n))//24+3
def gen(b,s):
 c=[]
 def jp(bd,i,k,ms,cp):
  h=False
  for j,t in J[k][i]:
   if t>=0 and bd[j]*s<0 and not bd[t]:
    nb=bd[:];nb[i]=nb[j]=0;nb[t]=k;w=cp+100*abs(bd[j]);h=True
    if k*k==1 and (t<4 or t>27): nb[t]=2*k;c.append((ms+NM[t],nb,w-abs(k)))
    else: jp(nb,t,k,ms+NM[t],w)
  if cp and not h: c.append((ms,bd,cp-abs(k)))
 for i,k in enumerate(b):
  if k*s>0: jp(b,i,k,NM[i],0)
 if c: return c
 o=[]
 for i,k in enumerate(b):
  if k*s>0:
   for j,_ in J[k][i]:
    if not b[j]:
     nb=b[:];nb[i]=0;nb[j]=2*k if k*k==1 and (j<4 or j>27) else k
     o.append((NM[i]+NM[j],nb,0))
 return o
N=0;T={};K={};H={};R=[""]
def sr(b,s,d,a,z,p,q):
 global N
 N+=1
 if N>=12000: raise TimeoutError
 if q>=40: return 0
 y=(tuple(b),s,q);e=T.get(y);m=""
 if e and e[0]>=d:
  v=e[1]
  if v>29000: v-=p
  elif v<-29000: v+=p
  if e[2]>0: a=max(a,v)
  if e[2]<0: z=min(z,v)
  if not e[2] or a>=z:
   if not p: R[0]=e[3]
   return v
  m=e[3]
 l=gen(b,s)
 if not l: return p-30000
 if d<=0 and not l[0][2]:
  v=ev(b,s)
  if not e: T[y]=(0,v,0,"")
  return v
 d=max(d,0);o=a
 l.sort(key=lambda x:(x[0]==m,x[2],x[0] in K.get(p,()),H.get((s,x[0]),0)),reverse=True)
 v=-31000;u=""
 for j,(mv,nb,w) in enumerate(l):
  nq=0 if w else q+1
  y2=-sr(nb,-s,d-1,-a-1 if j else -z,-a,p+1,nq)
  if j and a<y2<z: y2=-sr(nb,-s,d-1,-z,-a,p+1,nq)
  if y2>v: v=y2;u=mv
  a=max(a,v)
  if a>=z:
   if not w:
    K[p]=(mv,)+tuple(x for x in K.get(p,()) if x!=mv)[:1]
    H[s,mv]=H.get((s,mv),0)+(d+1)**2
   break
 ad=v+(p if v>29000 else -p if v<-29000 else 0)
 if not e or d>=e[0]: T[y]=(d,ad,-1 if v<=o else 1 if v>=z else 0,u)
 if not p: R[0]=u
 return v
B={}
for bp,bm in [("bbbb.bbbbbbb.b...w..w.ww"+"wwwwwwww","f6g5"),("bbbbbbbbb.b..bb..w..w.ww"+"wwwwwwww","f6g5"),("bbbbbbbbb..b.bb..w..w.ww"+"wwwwwwww","c5e3"),("bbbbbbbb..bbbb...w..w.ww"+"wwwwwwww","c5a3"),("bbbbbbbbb.bb........wwbw"+"wwwwwwww","g7e5"),("bbbb.bbbbbbbb...w....www"+"wwwwwwww","a7b6")]: B[bp]=bm
def pick(g):
 global N,T,K,H
 v=g["legal_moves"];b,s,c=g["position"].split();c=int(c)
 if len(v)==1: return v[0]
 r=B.get(b) if s=="w" else None
 b=[(0,1,2,-1,-2)[".bBwW".index(x)] for x in b];s=1 if s=="b" else -1
 l=gen(b,s)
 if {m for m,_,_ in l}!=set(v): return v[0]
 if r not in v: r=max(l,key=lambda x:ev(x[1],s))[0]
 N=0;T={(tuple(b),s,c):(-1,0,0,r)};K={};H={};R[0]=r;y=0
 for d in range(1,64):
  try:
   a,z=(-31000,31000) if d<3 else (y-32,y+32)
   x=sr(b,s,d,a,z,0,c)
   if x<=a or x>=z: x=sr(b,s,d,-31000,31000,0,c)
   r=R[0];y=x
   if abs(y)>29000: break
  except TimeoutError: break
 return r if r in v else v[0]
U=os.environ["MAKEFUN_ENV_URL"].rstrip("/")
def post(p,b):
 return json.load(urllib.request.urlopen(urllib.request.Request(U+p,json.dumps(b).encode(),{"Content-Type":"application/json"})))
while True:
 g=post("/game",{})
 if g["status"]=="done": break
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":pick(g)})
 print(g["game"],g["outcome"],file=sys.stderr)
