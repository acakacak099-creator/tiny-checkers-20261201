import json,os,sys,urllib.request as U
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh"
N=[];J=[]
for i in range(32):
 r=i//4;f=(i%4)*2+(r&1);a=[];b=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  x=r+dr;y=f+df;z=r+2*dr;w=f+2*df
  a.append(x*4+y//2 if 0<=x<8 and 0<=y<8 else -1)
  b.append(z*4+w//2 if 0<=z<8 and 0<=w<8 else -1)
 N.append(a);J.append(b)
PM=(2,2,2,2,5,6,6,5,9,10,10,9,13,14,14,13,17,18,18,17,22,23,23,22,27,28,28,27,32,33,33,32)
PK=(0,1,1,0,1,3,3,1,1,3,4,3,3,4,5,4,4,5,4,3,3,4,3,1,1,3,3,1,0,1,1,0)
TV=((0,)*32,tuple(100+x for x in PM),tuple(175+x for x in PK),tuple(-100-PM[31-i] for i in range(32)),tuple(-175-PK[i] for i in range(32)))
T={};ND=0;NB=8000
class A(Exception):pass
def D(b,s,i,v,p,o):
 f=0
 for d in((0,1) if s==0 else(2,3))if v&1 else(0,1,2,3):
  n=N[i][d];l=J[i][d]
  if l>=0 and not b[l] and b[n] and(b[n]-1)//2!=s:
   f=1;x=b[n];b[i]=0;b[l]=v;b[n]=0;q=p+(l,)
   if v==1 and l>27 or v==3 and l<4:o.append(q)
   else:D(b,s,l,v,q,o)
   b[i]=v;b[l]=0;b[n]=x
 if not f and len(p)>1:o.append(p)
def G(b,s):
 c=[];q=[]
 for i,v in enumerate(b):
  if v and(v-1)//2==s:
   for d in((0,1)if s==0 else(2,3))if v&1 else(0,1,2,3):
    n=N[i][d]
    if n>=0:
     if b[n] and(b[n]-1)//2!=s:
      l=J[i][d]
      if l>=0 and not b[l]:D(b,s,i,v,(i,),c);break
     elif not b[n]:q.append((i,n))
 return c or q
def V(b):
 return sum(TV[v][i] for i,v in enumerate(b) if v)
def P(b,p):
 v=b[p[0]];c=b[:];c[p[0]]=0;e=-TV[v][p[0]]
 for a,z in zip(p,p[1:]):
  if abs(a//4-z//4)==2:
   m=(a+z)//2+(a//4&1);e-=TV[c[m]][m];c[m]=0
 if v==1 and p[-1]>27:v=2
 elif v==3 and p[-1]<4:v=4
 c[p[-1]]=v;e+=TV[v][p[-1]]
 return c,e
def Q(b,s,a,bb,y,e):
 global ND;ND+=1
 if ND>NB:raise A
 v=e if s==0 else-e
 if v>=bb:return bb
 if v>a:a=v
 m=G(b,s)
 if not m:return-9999+y
 if abs(m[0][1]//4-m[0][0]//4)!=2:return a
 m.sort(key=lambda p:-len(p))
 for p in m:
  c,w=P(b,p);x=-Q(c,1-s,-bb,-a,y+1,e+w)
  if x>=bb:return bb
  if x>a:a=x
 return a
def R(b,s,d,a,bb,y,e):
 global ND;ND+=1
 if ND>NB:raise A
 if d<=0:return Q(b,s,a,bb,y,e)
 k=(bytes(b),s);t=T.get(k)
 if t and t[0]>=d:
  if t[1]==0:return t[2]
  if t[1]==1 and t[2]>=bb:return t[2]
  if t[1]==2 and t[2]<=a:return t[2]
 m=G(b,s)
 if not m:return-9999+y
 if t and t[3] in m:m.remove(t[3]);m.insert(0,t[3])
 a0=a;bv=-10**9;bm=m[0]
 for p in m:
  c,w=P(b,p);x=-R(c,1-s,d-1,-bb,-a,y+1,e+w)
  if x>bv:bv=x;bm=p
  if bv>a:a=bv
  if a>=bb:break
 T[k]=(d,0 if a0<bv<bb else(1 if bv>=bb else 2),bv,bm)
 if len(T)>200000:T.clear()
 return bv
def B(b,s):
 m=G(b,s)
 if len(m)==1:return m[0]
 global ND,NB
 n=sum(1 for v in b if v)
 NB=27000+(24-n)*4100
 ND=0;r=m[0];e0=V(b)
 for d in range(1,13):
  try:
   k=(bytes(b),s);e=T.get(k);o=m[:]
   if e and e[3] in o:o.remove(e[3]);o.insert(0,e[3])
   a=-10**9;bm=o[0]
   for p in o:
    c,w=P(b,p);x=-R(c,1-s,d-1,-10**9,-a,1,e0+w)
    if x>a:a=x;bm=p
   r=bm
  except A:break
 return r
def post(p,y):
 q=U.Request(E+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with U.urlopen(q)as z:return json.load(z)
 except Exception as e:sys.exit(p+" "+str(e))
def nm(i):
 r=i//4;return F[(i%4)*2+(r&1)]+str(r+1)
def parse(t):
 p=t.split();b=[0]*32
 for i,c in enumerate(p[0]):b[i]={"b":1,"B":2,"w":3,"W":4}.get(c,0)
 return b,0 if p[1]=="b" else 1
if __name__=="__main__":
 while True:
  g=post("/game",{})
  if g.get("status")=="done":break
  while g.get("status")=="your_move":
   b,s=parse(g["position"])
   mv="".join(nm(i)for i in B(b,s))
   if mv not in g["legal_moves"]:mv=g["legal_moves"][0]
   g=post("/move",{"game":g["game"],"move":mv})
  print("game",g["game"],g.get("outcome"),g.get("reason"),file=sys.stderr)
