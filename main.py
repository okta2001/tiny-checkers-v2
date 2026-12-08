import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit()
def P(p,b):
 q=urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 with urllib.request.urlopen(q) as r:return json.load(r)
V={".":0,"b":1,"B":2,"w":-1,"W":-2}
F="abcdefgh"
ST=[];JU=[]
for i in range(64):
 r=i>>3;f=i&7
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  a=r+dr;c=f+df;ST.append(a*8+c if 0<=a<8 and 0<=c<8 else-1)
  x=r+2*dr;e=f+2*df;JU.append(x*8+e if 0<=x<8 and 0<=e<8 else-1)
ST=tuple(ST);JU=tuple(JU)
MT=[];AV=[0,0,2,4,7,11,16,0]
for p in(-2,-1,0,1,2):
 for i in range(64):
  r=i>>3;f=i&7
  if not p:MT.append(0);continue
  x,y=(r,f) if p>0 else(7-r,7-f)
  if p*p==1:
   m=AV[x]
   if 2<=x<=5 and 2<=y<=5:m+=3
   if y==0 or y==7:m-=1
   if x==0:m+=8 if y in(2,6) else(4 if y==4 else 0)
   v=100+m
  else:v=124+3*(min(y,7-y)+min(x,7-x))
  MT.append(v if p>0 else-v)
MT=tuple(MT)
def parse(s):
 b=[0]*64
 for k,c in enumerate(s[:32]):
  r=k>>2;b[r*8+(k&3)*2+(r&1)]=V[c]
 return b
def nm(i):return F[i&7]+str((i>>3)+1)
def sq(t):return (int(t[1])-1)*8+ord(t[0])-97
def dg(p,s):return(0,1,2,3) if p*p==4 else((0,1) if s>0 else(2,3))
def jmps(b,i,s,path):
 o=[];p=b[i]
 for d in dg(p,s):
  j=ST[i*4+d]
  if j<0 or b[j]*s>=0:continue
  k=JU[i*4+d]
  if k<0 or b[k]:continue
  c=list(b);c[i]=0;c[j]=0;q=p
  if q==1 and k>>3==7:q=2
  if q==-1 and k>>3==0:q=-2
  c[k]=q
  if q!=p:o.append(path+(k,))
  else:
   z=jmps(c,k,s,path+(k,));o+=z if z else[path+(k,)]
 return o
def gen(b,s):
 cp=[];qu=[]
 for i,p in enumerate(b):
  if p*s<=0:continue
  g=dg(p,s);f=0
  for d in g:
   j=ST[i*4+d]
   if j>=0 and b[j]*s<0 and JU[i*4+d]>=0 and not b[JU[i*4+d]]:f=1;break
  if f:
   z=jmps(b,i,s,(i,))
   if z:cp+=z;continue
  for d in g:
   j=ST[i*4+d]
   if j>=0 and not b[j]:qu.append((i,j))
 return cp or qu
def ev(b):
 t=0;m=0;n=0
 for i,p in enumerate(b):
  if p:
   t+=MT[(p+2)*64+i];n+=1
   m+=100 if p==1 else(-100 if p==-1 else(130 if p==2 else-130))
 return t+int(m*(24-n)/96)
def ap(b,m):
 c=list(b);p=c[m[0]];c[m[0]]=0
 for a,z in zip(m,m[1:]):
  if abs(z-a)>9:c[(a+z)//2]=0
 e=m[-1]
 if p==1 and e>>3==7:p=2
 if p==-1 and e>>3==0:p=-2
 c[e]=p
 return c
N=0;TT={};HI={};KL=[0]*64;BUD=30000
class X(Exception):pass
def S(b,s,d,a,be,q,pl,qu):
 global N;N+=1
 if N>BUD:raise X
 if qu>=40:return 0
 K=(tuple(b),s,qu);E=TT.get(K)
 if E and E[0]>=d:
  if E[2]==0:return E[1]
  if E[2]==1 and E[1]>=be:return E[1]
  if E[2]==2 and E[1]<=a:return E[1]
 ms=gen(b,s)
 if not ms:return pl-10000
 if d<=0:
  cp=[m for m in ms if abs(m[1]-m[0])>9]
  if not cp or q>7:return s*ev(b)+4
  ms=cp;ms.sort(key=lambda m:(-len(m),-abs(b[(m[0]+m[1])//2])))
 else:
  ms.sort(key=lambda m:(-len(m),-abs(b[(m[0]+m[1])//2]),-HI.get(m,0)))
  k=KL[pl]
  if k in ms:ms.remove(k);ms.insert(0,k)
  if E and E[3] in ms:ms.remove(E[3]);ms.insert(0,E[3])
 ao=a;bst=-10001;bm=ms[0];fh=0
 for m in ms:
  v=-S(ap(b,m),-s,d-1,-be,-a,q+1 if d<=0 else 0,pl+1,0 if abs(m[1]-m[0])>9 else qu+1)
  if v>bst:bst=v;bm=m
  if v>a:a=v
  if a>=be:fh=1;break
 if d>0 and abs(bst)<9000:
  if fh and len(bm)==2:HI[bm]=HI.get(bm,0)+d*d;KL[pl]=bm
  if len(TT)>100000:TT.clear()
  TT[K]=(d,bst,1 if fh else(2 if bst<=ao else 0),bm)
 return bst
def choose(b,s,legal,qu):
 global N
 if len(legal)==1:return legal[0]
 ms=[tuple(sq(m[i:i+2]) for i in range(0,len(m),2)) for m in legal]
 sc={m:-len(m) for m in ms};best=ms[0];N=0
 for d in(2,4,6,8,10,12,14,16):
  try:
   ms.sort(key=lambda m:sc[m],reverse=True);ns={}
   for m in ms:ns[m]=-S(ap(b,m),-s,d-1,-10001,10001,0,1,qu)
   sc=ns;best=max(ms,key=lambda m:sc[m])
  except X:break
 return"".join(nm(i) for i in best)
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  p=g["position"].split();b=parse(p[0]);s=1 if p[1]=="b" else-1
  g=P("/move",{"game":g["game"],"move":choose(b,s,g["legal_moves"],int(p[2]))})
 print("game",g["game"],g.get("outcome"),file=sys.stderr)
