import json,os,sys,urllib.request
C=[(i%4*2+i//4%2,i//4) for i in range(32)]
I={v:i for i,v in enumerate(C)}
Q=[chr(97+x)+str(y+1) for x,y in C]
D={p:[[(I[x+u,y+v],I.get((x+2*u,y+2*v),-1)) for u in(-1,1) for v in(-1,1) if (p*p>1 or v==p) and (x+u,y+v) in I] for x,y in C] for p in(-2,-1,1,2)}
A=[[abs(x-u)+abs(y-v) for u,v in C] for x,y in C]
P={}
for p in D:
 P[p]=[]
 for x,y in C:
  a=y if p>0 else 7-y;c=14-abs(2*x-7)-abs(2*y-7)
  P[p].append((100+3*a+c+8*(a==0),110+7*a+c//2) if p*p==1 else(180+3*c,230+4*c))
B={
"bbbb.bbbbbbb.b...w..w.ww""wwwwwwww":"f6g5",
"bbbbbbbbb.b..bb..w..w.ww""wwwwwwww":"f6g5",
"bbbbbbbbb..b.bb..w..w.ww""wwwwwwww":"c5e3",
"bbbbbbbb..bbbb...w..w.ww""wwwwwwww":"c5a3",
"bbbbbbbbb.bb........wwbw""wwwwwwww":"g7e5",
"bbbb.bbbbbbbb...w....www""wwwwwwww":"a7b6"}
def G(b,s):
 l=[]
 def f(b,i,p,m,v):
  a=0
  for j,k in D[p][i]:
   if k>=0 and b[j]*s<0 and not b[k]:
    t=b[:];t[i]=t[j]=0;t[k]=p;w=v+100*abs(b[j]);a=1
    if p*p==1 and (k<4 or k>27):t[k]=2*p;l.append((m+Q[k],t,w-abs(p)))
    else:f(t,k,p,m+Q[k],w)
  if v and not a:l.append((m,b,v-abs(p)))
 for i,p in enumerate(b):
  if p*s>0:f(b,i,p,Q[i],0)
 if l:return l
 for i,p in enumerate(b):
  if p*s>0:
   for j,k in D[p][i]:
    if not b[j]:
     t=b[:];t[i]=0;t[j]=2*p if p*p==1 and (j<4 or j>27) else p;l.append((Q[i]+Q[j],t,0))
 return l
def E(b,s):
 m=e=n=0;t=sum(b)
 for i,p in enumerate(b):
  if p:
   x,y=P[p][i];v=1 if p>0 else -1;m+=v*x;e+=v*y;n+=1
   m+=2*v*sum(not b[j] for j,k in D[p][i])
   if p*p==1 and p*t>0:e+=4*v*(i//4 if p>0 else 7-i//4)
   if p*p>1 and p*t>0:e-=2*v*min((A[i][j] for j,q in enumerate(b) if p*q<0),default=0)
 return s*(m*n+e*(24-n))//24+3
def S(b,s,d,a,z,p,c):
 global n,R
 n+=1
 if n>=12000:raise TimeoutError
 if c>=40:return 0
 k=tuple(b),s,c;t=T.get(k)
 if t and t[0]>=d:
  v=t[1];v+=-p if v>29000 else p if v<-29000 else 0
  if t[2]>0:a=max(a,v)
  if t[2]<0:z=min(z,v)
  if not t[2] or a>=z:
   if not p:R=t[3]
   return v
 l=G(b,s)
 if not l:return p-30000
 if d<=0 and not l[0][2]:
  v=E(b,s)
  if not t:T[k]=0,v,0,""
  return v
 d=max(d,0);o=a
 l.sort(key=lambda x:(x[0]==(t[3] if t else ""),x[2],x[0] in K.get(p,()),H.get((s,x[0]),0)),reverse=True)
 v=-31000
 for j,(m,b,w) in enumerate(l):
  q=0 if w else c+1
  y=-S(b,-s,d-1,-a-1 if j else -z,-a,p+1,q)
  if j and a<y<z:y=-S(b,-s,d-1,-z,-a,p+1,q)
  if y>v:v=y;u=m
  a=max(a,v)
  if a>=z:
   if not w:
    K[p]=(m,)+tuple(x for x in K.get(p,()) if x!=m)[:1]
    H[s,m]=H.get((s,m),0)+(d+1)**2
   break
 if not t or d>=t[0]:T[k]=d,v+(p if v>29000 else -p if v<-29000 else 0),-1 if v<=o else 1 if v>=z else 0,u
 if not p:R=u
 return v
def choose(g):
 global n,T,K,H,R
 v=g["legal_moves"];b,s,c=g["position"].split();c=int(c)
 if len(v)==1:return v[0]
 r=B.get(b) if s=="w" else None
 b=[(0,1,2,-1,-2)[".bBwW".index(x)] for x in b];s=1 if s=="b" else -1
 l=G(b,s)
 if {m for m,_,_ in l}!=set(v):return v[0]
 if r not in v:r=max(l,key=lambda x:E(x[1],s))[0]
 n=0;T={(tuple(b),s,c):(-1,0,0,r)};K={};H={};R=r;y=0
 for d in range(1,64):
  try:
   a,z=(-31000,31000) if d<3 else(y-32,y+32)
   x=S(b,s,d,a,z,0,c)
   if x<=a or x>=z:x=S(b,s,d,-31000,31000,0,c)
   r=R;y=x
   if abs(y)>29000:break
  except TimeoutError:break
 return r if r in v else v[0]
U=os.environ["MAKEFUN_ENV_URL"].rstrip("/")
def post(p,b):
 return json.load(urllib.request.urlopen(urllib.request.Request(U+p,json.dumps(b).encode(),{"Content-Type":"application/json"})))
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":choose(g)})
 print(g["game"],g["outcome"],file=sys.stderr)
