import json,os,sys,urllib.request as u
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit(1)
B=10000
D=12
K=(0,0,2,2,2,2,0,0,0,2,4,4,4,4,2,0,0,2,4,4,4,4,2,0,0,0,2,2,2,2,0,0)
V=(0,100,170,100,170)
M=["abcdefgh"[((s%4)*2+(s//4)%2)]+str(s//4+1)for s in range(32)]
N=[0];T={}
class S(Exception):pass
def P(p,b):
 r=u.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r)as x:return json.load(x)
 except u.HTTPError as e:sys.exit(f"{p}:{e.code}")
def R(s):return s//4,(s%4)*2+(s//4)%2
def J(b,s,p,t,c,o):
 r,f=R(s);k=p%2==0;v=(p-1)//2;d=(1,-1)if k else((1,)if v==0 else(-1,));x=0
 for a in d:
  for q in(-1,1):
   r1,f1=r+a,f+q
   if 0<=r1<8 and 0<=f1<8:
    s1=r1*4+f1//2;w=b[s1]
    if w and(w-1)//2!=v:
     r2,f2=r1+a,f1+q
     if 0<=r2<8 and 0<=f2<8:
      s2=r2*4+f2//2
      if not b[s2]:
       if not k and((v==0 and r2==7)or(v==1 and r2==0)):o.append((t+(s2,),c+(s1,)));x=1;continue
       b[s]=0;b[s1]=0;b[s2]=p;J(b,s2,p,t+(s2,),c+(s1,),o);b[s]=p;b[s1]=w;b[s2]=0;x=1
 if not x and len(t)>1:o.append((t,c))
def G(b,v):
 o=[]
 for s in range(32):
  p=b[s]
  if p and(p-1)//2==v:J(b,s,p,(s,),(),o)
 if o:return o
 for s in range(32):
  p=b[s]
  if p and(p-1)//2==v:
   r,f=R(s);k=p%2==0;d=(1,-1)if k else((1,)if v==0 else(-1,))
   for a in d:
    for q in(-1,1):
     r1,f1=r+a,f+q
     if 0<=r1<8 and 0<=f1<8:
      s1=r1*4+f1//2
      if not b[s1]:o.append(((s,s1),()))
 return o
def A(b,m):
 t,c=m;p=b[t[0]];b[t[0]]=0
 for j in c:b[j]=0
 r=t[-1]//4
 if p==1 and r==7:p=2
 elif p==3 and r==0:p=4
 b[t[-1]]=p
def E(b):
 s=0;m=0;n=0
 for i,p in enumerate(b):
  if p==1:s+=100+6*(i//4);m+=100;n+=1
  elif p==2:s+=300+K[i];m+=300;n+=1
  elif p==3:s-=100+6*(7-i//4);m-=100;n+=1
  elif p==4:s-=300+K[i];m-=300;n+=1
 if n<=10:s+=m*(10-n)//4
 return s
def F(b,v,d,a,e,y,c):
 N[0]+=1
 if N[0]>B:raise S
 if c>=40:return 0
 m=G(b,v)
 if not m:return-9999+y
 q=bool(m[0][1])
 if d<=0 and not q:
  z=E(b);return z if v==0 else-z
 if d<-20:
  z=E(b);return z if v==0 else-z
 k=(bytes(b),v);t=T.get(k);g=None
 if t and t[0]>=d:
  if t[1]==0:return t[2]
  if t[1]==1 and t[2]>=e:return t[2]
  if t[1]==2 and t[2]<=a:return t[2]
  g=t[3]
 def o(w):
  z=0
  if w==g:z+=100000
  for j in w[1]:z+=V[b[j]]*10
  r=w[0][-1]//4;x=b[w[0][0]]
  if(x==1 and r==7)or(x==3 and r==0):z+=500
  return-z
 m.sort(key=o);s=-100000;h=None;f=2;a0=a
 for z in m:
  n=b[:];A(n,z);w=-F(n,1-v,d-1,-e,-a,y+1,0 if z[1]else c+1)
  if w>s:s=w;h=z
  if w>a:a=w
  if a>=e:f=1;break
 else:f=0 if s<=a0 else 2
 if s>a0:f=0 if a<e else 1
 T[k]=(d,f,s,h)
 return s
def H(b,v,c):
 m=G(b,v)
 if len(m)==1:return m[0]
 N[0]=0;z=m[0]
 for d in range(1,D+1):
  try:
   a=-100000;e=100000;o=None;w=-100000
   for n in m:
    x=b[:];A(x,n);s=-F(x,1-v,d-1,-e,-a,1,0 if n[1]else c+1)
    if s>w:w=s;o=n
    if s>a:a=s
   z=o
  except S:break
 return z
def C(p):
 f=p.split();d={".":0,"b":1,"B":2,"w":3,"W":4};b=[d[c]for c in f[0]];v=0 if f[1]=="b" else 1
 return"".join(M[s]for s in H(b,v,int(f[2]))[0])
if __name__=="__main__":
 while 1:
  g=P("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":g=P("/move",{"game":g["game"],"move":C(g["position"])})
  print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
 print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
