import json,os,random,urllib.request as q
U=os.environ["MAKEFUN_ENV_URL"]
def post(a,b):
 r=q.Request(U+a,data=json.dumps(b).encode())
 try:
  with q.urlopen(r)as x:return json.load(x)
 except Exception:raise
A=[[-1]*4 for _ in range(32)];J=[[-1]*4 for _ in range(32)];M=[0]*32;K=[0]*32;N=[]
for s in range(32):
 r,f=s>>2,(s&3)*2+(s>>2&1)
 for d,(g,h)in enumerate(((-1,1),(1,1),(-1,-1),(1,-1))):
  a,b=f+g,r+h
  if 0<=a<8 and 0<=b<8:A[s][d]=b*4+(a>>1)
  a,b=f+2*g,r+2*h
  if 0<=a<8 and 0<=b<8:J[s][d]=b*4+(a>>1)
 m=(0,0,2,4,7,11,16,0)[r]+(3 if 2<=r<=5 and 2<=f<=5 else 0)-(f in(0,7))+(8 if r==0 and f in(2,6)else 4 if r==0 and f==4 else 0)
 M[s]=m;K[s]=3*(min(f,7-f)+min(r,7-r))-6;N.append(chr(97+f)+str(r+1))
D=((),(0,1),(0,1,2,3),(2,3),(0,1,2,3))
R=random.Random(1)
Z=[[R.getrandbits(64)for _ in range(32)]for _ in range(5)];Y=987654321
B=[0]*32;S=H=T=O=L=F=0;TT={};KL=[None]*512;HI=[0]*2048
def jm(b,s,t,p,c,o):
 x=b[s];h=0
 for d in D[x]:
  a=A[s][d];l=J[s][d]
  if l<0 or b[l]or not b[a]or b[a]//3==t:continue
  h=1;v=b[a];n=(x==1 and l>=28)or(x==3 and l<4);b[l]=x+1 if n else x;b[s]=0;b[a]=0
  if n:o.append((p+(l,),c|(1<<a)))
  else:jm(b,l,t,p+(l,),c|(1<<a),o)
  b[s]=x;b[l]=0;b[a]=v
 if not h and len(p)>1:o.append((p,c))
def gn(b,t):
 c=[];o=[]
 for s in range(32):
  x=b[s]
  if x and x//3==t:
   jm(b,s,t,(s,),0,c)
   if not c:
    for d in D[x]:
     e=A[s][d]
     if e>=0 and not b[e]:o.append(((s,e),0))
 return c if c else o
def cr(m):x=B[m[0][0]];return(x==1 and m[0][-1]>=28)or(x==3 and m[0][-1]<4)
def ap(m):
 global H,S
 p,c=m;x=B[p[0]];k=[]
 while c:
  l=c&-c;i=l.bit_length()-1;c^=l;k.append((i,B[i]));H^=Z[B[i]][i];B[i]=0
 H^=Z[x][p[0]];B[p[0]]=0;n=x+1 if(x==1 and p[-1]>=28)or(x==3 and p[-1]<4)else x;H^=Z[n][p[-1]];B[p[-1]]=n;H^=Y;S^=1;return(p[0],p[-1],x,k)
def un(u):
 global H,S
 f,t,x,k=u;H^=Y;S^=1;n=B[t];H^=Z[n][t];B[t]=0;H^=Z[x][f];B[f]=x
 for i,v in k:B[i]=v;H^=Z[v][i]
def ev():
 s=m=n=0
 for i,x in enumerate(B):
  if x:
   j=i if x<3 else 31-i;v=100+M[j]if x%2 else 130+K[j];s+=v if x<3 else-v;m+=v if x<3 else-v;n+=1
 s+=m*(24-n)//96;return s if S==0 else-s
def od(ms,t,p):
 def ky(m):
  if m==t:return 1000000
  if m[1]:return 500000+m[1].bit_count()*100+(10 if cr(m)else 0)
  if cr(m):return 400000
  k=m[0][0]*32+m[0][-1]
  if KL[p]==k:return 300002
  return HI[S*1024+k]
 ms.sort(key=ky,reverse=True)
def sr(d,a,b,p,y):
 global T,F
 T+=1
 if L and T-O>=L:F=1;return 0
 if y>=40:return 0
 ms=gn(B,S)
 if not ms:return-100000+p
 cp=ms[0][1]!=0
 if d<=0 and not cp:return ev()
 if d<0:d=0
 k=(H<<6)|y;e=TT.get(k);t=e[3]if e else None
 if e:
  if e[0]>=d:
   s=e[1]+(-p if e[1]>99600 else p if e[1]<-99600 else 0)
   if not e[2]or e[2]==1 and s>=b or e[2]==2 and s<=a:return s
 od(ms,t,p);o=-100001;z=ms[0];a0=a
 for i,m in enumerate(ms):
  u=ap(m)
  w2=0 if m[1]else y+1
  if i==0:v=-sr(d-1,-b,-a,p+1,w2)
  else:
   v=-sr(d-1,-a-1,-a,p+1,w2)
   if not F and a<v<b:v=-sr(d-1,-b,-a,p+1,w2)
  un(u)
  if F:return 0
  if v>o:o=v;z=m
  if v>a:a=v
  if a>=b:
   if not m[1]and not cr(m):
    k=m[0][0]*32+m[0][-1];KL[p]=k;HI[S*1024+k]+=d*d+1
   break
 s2=o+p if o>99600 else o-p if o<-99600 else o
 TT[k]=(d,s2,2 if o<=a0 else 1 if o>=b else 0,z);return o
def nm(m):return"".join(N[s]for s in m[0])
def ch(g):
 global B,S,H,O,L,F
 t=g["position"].split();B=[".bBwW".index(c)for c in t[0]];S=0 if t[1]=="b"else 1;H=Y if S else 0
 for i,x in enumerate(B):
  if x:H^=Z[x][i]
 y=int(t[2]);ms=gn(B,S)
 if len(ms)==1:return nm(ms[0])
 q=g["opponent_rating"];e=(10000,30000,40000)[(q>=900)+(q>=1400)]
 f=(1,.6,.4,.25)[(T>=6e6)+(T>=10e6)+(T>=13e6)]
 n=int(e*f);sc={m:0 for m in ms};bs=ms[0];O=T
 if len(TT)>500000:TT.clear()
 for d in range(1,40):
  L=0 if d==1 else n;F=0;a=-100001;w=1
  for m in ms:
   u=ap(m);v=-sr(d-1,-100001,-a,1,0 if m[1]else y+1);un(u)
   if F:w=0;break
   sc[m]=v
   if v>a:a=v
  if not w:break
  ms.sort(key=lambda m:sc[m],reverse=True);bs=ms[0]
  if sc[bs]>=99600:break
 return nm(bs)
while 1:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":g=post("/move",{"game":g["game"],"move":ch(g)})
