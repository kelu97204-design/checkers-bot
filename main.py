import json,os,sys,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL")or sys.exit(1)
F="abcdefgh"
P={".":0,"b":1,"B":2,"w":3,"W":4}
D=((1,-1),(1,1),(-1,-1),(-1,1))
T={};N=[0];B=24000;M=10000;K=[0]*16
MB=[0]*32;KB=[0]*32
for i in range(32):
 r,f=i//4,(i%4)*2+(i//4&1);MB[i]=6*r+(4 if r==0 else 0)+(2 if f in(3,4) else 0);KB[i]=3 if 2<=r<=5 and 2<=f<=5 else 0
def ev(b):
 t=0
 for i,p in enumerate(b):
  if p==1:t+=100+MB[i]
  elif p==2:t+=200+KB[i]
  elif p==3:t-=100+MB[31-i]
  elif p==4:t-=200+KB[31-i]
 return t
def jp(i,b,p,s,pa,ca,out):
 r,f=i//4,(i%4)*2+(i//4&1)
 for dr,df in D:
  if p==1 and dr<0:continue
  if p==3 and dr>0:continue
  a,c=r+dr,f+df;d,e=r+2*dr,f+2*df
  if 0<=d<8 and 0<=e<8:
   j=a*4+c//2;k=d*4+e//2
   if b[j] and (b[j]>2)==(s==1) and not b[k]:
    n=bytearray(b);n[j]=0;n[i]=0;q=p
    if p==1 and d==7:q=2
    if p==3 and d==0:q=4
    n[k]=q;n=bytes(n)
    if q!=p:out.append((pa+(k,),ca+(j,)))
    else:
     z=len(out);jp(k,n,q,s,pa+(k,),ca+(j,),out)
     if len(out)==z:out.append((pa+(k,),ca+(j,)))
def gn(b,s):
 out=[]
 for i,p in enumerate(b):
  if p and (p<3)==(s==1):jp(i,b,p,s,(i,),(),out)
 if out:return out
 for i,p in enumerate(b):
  if p and (p<3)==(s==1):
   r,f=i//4,(i%4)*2+(i//4&1)
   for dr,df in D:
    if p==1 and dr<0:continue
    if p==3 and dr>0:continue
    c,d=r+dr,f+df
    if 0<=c<8 and 0<=d<8:
     k=c*4+d//2
     if not b[k]:out.append(((i,k),()))
 return out
def ap(b,m):
 pa,ca=m;n=bytearray(b);p=n[pa[0]];n[pa[0]]=0
 for j in ca:n[j]=0
 r=pa[-1]//4
 if p==1 and r==7:p=2
 if p==3 and r==0:p=4
 n[pa[-1]]=p;return bytes(n)
class A(Exception):pass
def qs(b,s,a,be,q,c):
 if c>39:return 0
 N[0]+=1
 if N[0]>B:raise A
 ms=gn(b,s)
 if not ms:return-M-q
 t=ev(b)*s
 if t>=be:return be
 if t>a:a=t
 if q>15:return a
 cs=[m for m in ms if m[1]];cs.sort(key=lambda m:-len(m[1]))
 for m in cs:
  v=-qs(ap(b,m),-s,-be,-a,q+1,0)
  if v>=be:return be
  if v>a:a=v
 return a
def ab(b,s,d,a,be,c):
 if c>39:return 0
 N[0]+=1
 if N[0]>B:raise A
 k=(b,s,c);e=T.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1:a=max(a,e[1])
  else:be=min(be,e[1])
  if a>=be:return e[1]
 if d<=0:return qs(b,s,a,be,0,c)
 ms=gn(b,s)
 if not ms:return-M-d
 ms.sort(key=lambda m:(-len(m[1]),m))
 if d<16 and K[d] in ms:ms.remove(K[d]);ms.insert(0,K[d])
 if e and e[3] in ms:ms.remove(e[3]);ms.insert(0,e[3])
 o=a;bv=-10**9;bm=ms[0]
 for m in ms:
  v=-ab(ap(b,m),-s,d-1,-be,-a,0 if m[1] else c+1)
  if v>bv:bv=v;bm=m
  if v>a:a=v
  if a>=be:
   if not m[1] and d<16:K[d]=m
   break
 T[k]=(d,bv,1 if bv>=be else 2 if bv<=o else 0,bm)
 return bv
def rt(b,s,ms,d,c):
 o=-10**9;bm=ms[0];a=-10**9
 for m in ms:
  v=-ab(ap(b,m),-s,d-1,-10**9,-a,0 if m[1] else c+1)
  if v>o:o=v;bm=m
  if v>a:a=v
 return o,bm
def ps(m):
 q=[(ord(m[i])-97,int(m[i+1])-1)for i in range(0,len(m),2)];pa=tuple(r*4+f//2 for f,r in q);ca=[]
 for x,y in zip(q,q[1:]):
  if abs(x[1]-y[1])==2:ca.append((x[1]+y[1])//2*4+((x[0]+y[0])//2-((x[1]+y[1])//2&1))//2)
 return pa,tuple(ca)
def fm(m):return "".join(F[(i%4)*2+(i//4&1)]+str(i//4+1)for i in m[0])
def ch(b,s,lg,n):
 ms=[ps(m)for m in lg]
 if len(ms)==1:return 0,lg[0]
 N[0]=0;bv=0;bm=ms[0];d=1
 while d<=14:
  try:
   v,m2=rt(b,s,ms,d,n);bv=v;bm=m2
   if abs(v)>M-100:break
  except A:break
  d+=1
 return bv,fm(bm)
def post(p,b):
 r=u.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r,timeout=10)as s:return json.load(s)
 except Exception as e:sys.exit(p+" "+str(e))
# DRIVER
while True:
 g=post("/game",{})
 if g.get("status")=="done":break
 while g.get("status")=="your_move":
  f=g["position"].split();b=bytes(P[c]for c in f[0]);s=1 if f[1]=="b" else -1
  v,mv=ch(b,s,g["legal_moves"],int(f[2]))
  g=post("/move",{"game":g["game"],"move":mv})
 print("game",g.get("game"),g.get("outcome"),g.get("reason"),file=sys.stderr)
print("done",g.get("wins"),g.get("draws"),g.get("losses"),file=sys.stderr)
