import json,os,urllib.request,urllib.error
U=os.environ["MAKEFUN_ENV_URL"]
NM=[];ST=[-1]*128;JP=[-1]*128
PM=[];PK=[]
for s in range(32):
 r,f=s>>2,((s&3)<<1)|((s>>2)&1)
 NM.append("abcdefgh"[f]+str(r+1))
 for d,(dr,df) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  r1,f1=r+dr,f+df
  if 0<=r1<8 and 0<=f1<8:
   ST[s*4+d]=r1*4+(f1>>1)
   r2,f2=r1+dr,f1+df
   if 0<=r2<8 and 0<=f2<8:JP[s*4+d]=r2*4+(f2>>1)
 m=(0,0,2,4,7,11,16,0)[r]
 if 2<=r<=5 and 2<=f<=5:m+=3
 if f==0 or f==7:m-=1
 if r==0:m+=8 if f in(2,6)else 4 if f==4 else 0
 PM.append(m);PK.append(3*(min(f,7-f)+min(r,7-r))-6)
def bits(m):
 while m:
  b=m&-m;yield b.bit_length()-1;m^=b
def ev(B,W,K,sd):
 mt=0;ps=0
 for m,sg in((B,1),(W,-1)):
  for i in bits(m):
   j=i if sg>0 else 31-i
   if K>>i&1:mt+=sg*170;ps+=sg*PK[j]
   else:mt+=sg*100;ps+=sg*PM[j]
 pc=(B|W).bit_count();t=mt*(24-pc)
 v=mt+ps+int(t/96)
 return v if sd==0 else -v
def mk(B,W,K,sd,st,en,tk,kg,cr):
 if sd==0:B=B^(1<<st)|(1<<en);W&=~tk
 else:W=W^(1<<st)|(1<<en);B&=~tk
 K&=~tk
 if kg:K=K&~(1<<st)|(1<<en)
 elif cr:K|=1<<en
 return(B,W,K,tk,cr)
def gen(B,W,K,sd):
 us=B if sd==0 else W;th=W if sd==0 else B;oc=B|W
 fw=(0,1)if sd==0 else(2,3);caps=[];stk=[]
 for st in bits(us):
  stk.append((st,st,bool(K>>st&1),oc^(1<<st),th,0))
 while stk:
  sq,st,kg,o,tm,tk=stk.pop()
  ds=range(4)if kg else fw;any=0
  for d in ds:
   ln=JP[sq*4+d]
   if ln<0 or o>>ln&1:continue
   md=ST[sq*4+d]
   if not tm>>md&1:continue
   any=1;nt=tk|(1<<md)
   if not kg and(ln>=28 if sd==0 else ln<4):caps.append(mk(B,W,K,sd,st,ln,nt,kg,1))
   else:stk.append((ln,st,kg,o^(1<<md),tm^(1<<md),nt))
  if not any and tk:caps.append(mk(B,W,K,sd,st,sq,tk,kg,0))
 if caps:return caps
 out=[]
 for st in bits(us):
  kg=bool(K>>st&1);ds=range(4)if kg else fw
  for d in ds:
   to=ST[st*4+d]
   if to>=0 and not oc>>to&1:out.append(mk(B,W,K,sd,st,to,0,kg,not kg and(to>=28 if sd==0 else to<4)))
 return out
TT={};ND=[0];BUD=[0]
class AB(Exception):pass
def neg(B,W,K,sd,dp,al,be,pl,qu):
 ND[0]+=1
 if ND[0]>BUD[0]:raise AB
 if qu>=40:return 0
 key=B|W<<32|K<<64|sd<<96|qu<<97
 e=TT.get(key);tm=e[3]if e else None
 if e and e[0]>=dp:
  s=e[1];f=e[2]
  if f==0 or f==1 and s>=be or f==2 and s<=al:return s
 ms=gen(B,W,K,sd)
 if not ms:return-10**5+pl
 if dp<=0 and ms[0][3]==0:return ev(B,W,K,sd)
 ms.sort(key=lambda m:(tm and m[:3]==tm[:3],m[3].bit_count(),m[4]),reverse=True)
 bst=-10**6;bm=None;a0=al
 for m in ms:
  s=-neg(m[0],m[1],m[2],sd^1,dp-1,-be,-al,pl+1,0 if m[3]else qu+1)
  if s>bst:bst=s;bm=m
  if s>al:al=s
  if al>=be:break
 TT[key]=(dp,bst,0 if a0<bst<be else 1 if bst>=be else 2,bm)
 if len(TT)>250000:TT.clear()
 return bst
def appl(B,W,K,s):
 p=[NM.index(s[i:i+2])for i in range(0,len(s),2)]
 st,en=p[0],p[-1];tk=0
 for a,b in zip(p,p[1:]):
  d=[d for d in range(4)if JP[a*4+d]==b]
  if d:tk|=1<<ST[a*4+d[0]]
 sd=0 if B>>st&1 else 1;kg=bool(K>>st&1)
 return mk(B,W,K,sd,st,en,tk,kg,not kg and(en>=28 if sd==0 else en<4))
def choose(pos,lg,pl):
 if len(lg)==1:return lg[0]
 p=pos.split();sd=0 if p[1]=="b"else 1;qu=int(p[2]);B=W=K=0
 for i,c in enumerate(p[0]):
  if c in"bB":B|=1<<i
  if c in"wW":W|=1<<i
  if c.isupper():K|=1<<i
 ms=gen(B,W,K,sd)
 BUD[0]=(10500+(24-(B|W).bit_count())*750)//(1+pl//60)
 ND[0]=0;bst=ms[0];sc={}
 for d in range(1,14):
  try:
   al=-10**6;cur=None
   ms.sort(key=lambda m:-sc.get(m[:3],0))
   for m in ms:
    s=-neg(m[0],m[1],m[2],sd^1,d-1,-10**6,-al,1,0 if m[3]else qu+1)
    sc[m[:3]]=s
    if s>al:al=s;cur=m
  except AB:break
  if cur:bst=cur
 for s in lg:
  if appl(B,W,K,s)[:4]==bst[:4]:return s
 return lg[0]
def post(pa,b):
 rq=urllib.request.Request(U+pa,data=json.dumps(b).encode())
 with urllib.request.urlopen(rq)as r:return json.load(r)
def main():
 while True:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   mv=choose(g["position"],g["legal_moves"],g["plies"])
   try:g=post("/move",{"game":g["game"],"move":mv})
   except urllib.error.HTTPError:g=post("/move",{"game":g["game"],"move":g["legal_moves"][0]})
if __name__=="__main__":main()
