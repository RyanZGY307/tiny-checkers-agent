import json,os,sys,urllib.request;E=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("no env")
def ix(f,r):return r*4+f//2
S=[[]for _ in range(32)];J=[[]for _ in range(32)];N=[]
for i in range(32):
 r=i>>2;f=(i&3)<<1|(r&1);N.append(chr(97+f)+str(r+1))
 for dr in(1,-1):
  for df in(1,-1):
   f1,r1=f+df,r+dr
   if 0<=f1<8 and 0<=r1<8:
    S[i].append((dr,ix(f1,r1)));f2,r2=f+2*df,r+2*dr
    if 0<=f2<8 and 0<=r2<8:J[i].append((dr,ix(f1,r1),ix(f2,r2)))
A=[0,0,2,4,7,11,16,0];PM=[0]*32;PK=[0]*32
for i in range(32):
 r=i>>2;f=(i&3)<<1|(r&1);v=A[r]
 if 2<=r<=5 and 2<=f<=5:v+=3
 if f==0 or f==7:v-=1
 if r==0:v+=8 if f in(2,6)else(4 if f==4 else 0)
 PM[i]=v;c=min(f,7-f)+min(r,7-r);PK[i]=3*c-6
def bits(m):
 while m:b=m&-m;yield b.bit_length()-1;m^=b
def gen(bm,bk,wm,wk,s):
 if s=='b':om,ok,em,ek,fd=bm,bk,wm,wk,1
 else:om,ok,em,ek,fd=wm,wk,bm,bk,-1
 caps=[]
 def jp(frm,i,king,om,ok,em,ek,p,cp):
  ext=0;occ=om|ok|em|ek
  for dr,mid,land in J[i]:
   if not king and dr!=fd:continue
   if(em|ek)>>mid&1 and not occ>>land&1:
    ext=1
    if em>>mid&1:em2,ek2=em^(1<<mid),ek
    else:em2,ek2=em,ek^(1<<mid)
    p.append(land);cp.append(mid)
    if not king and((s=='b' and land>=28)or(s=='w' and land<4)):caps.append((frm,p.copy(),cp.copy(),1))
    else:jp(frm,land,king,om,ok,em2,ek2,p,cp)
    p.pop();cp.pop()
  if not ext and cp:caps.append((frm,p.copy(),cp.copy(),0))
 for i in bits(om|ok):
  if ok>>i&1:jp(i,i,1,om,ok^(1<<i),em,ek,[],[])
  else:jp(i,i,0,om^(1<<i),ok,em,ek,[],[])
 if caps:return caps
 occ=om|ok|em|ek;mv=[]
 for i in bits(om):
  for dr,j in S[i]:
   if dr==fd and not occ>>j&1:mv.append((i,[j],[],1 if(s=='b' and j>=28)or(s=='w' and j<4)else 0))
 for i in bits(ok):
  for dr,j in S[i]:
   if not occ>>j&1:mv.append((i,[j],[],0))
 return mv
def app(bm,bk,wm,wk,s,mv):
 frm,p,cp,cr=mv
 if s=='b':om,ok,em,ek=bm,bk,wm,wk
 else:om,ok,em,ek=wm,wk,bm,bk
 om^=1<<frm
 for mid in cp:
  if em>>mid&1:em^=1<<mid
  else:ek^=1<<mid
 land=p[-1]
 if cr:ok|=1<<land
 else:om|=1<<land
 if s=='b':return om,ok,em,ek
 return em,ek,om,ok
def parse(pos):
 p=pos.split();bm=bk=wm=wk=0
 for i,c in enumerate(p[0]):
  if c=='b':bm|=1<<i
  elif c=='B':bk|=1<<i
  elif c=='w':wm|=1<<i
  elif c=='W':wk|=1<<i
 return bm,bk,wm,wk,p[1],int(p[2])
def ev(bm,bk,wm,wk,n,s):
 mat=0;pos=0
 for i in bits(bm):mat+=100;pos+=PM[i]
 for i in bits(bk):mat+=130;pos+=PK[i]
 for i in bits(wm):mat-=100;pos-=PM[31-i]
 for i in bits(wk):mat-=130;pos-=PK[31-i]
 t=mat*(24-n)
 if t>0:mat+=t//96
 elif t<0:mat-=-t//96
 sc=mat+pos;return sc if s=='b' else-sc
TT={};H={};C=0;CAPN=8000;MATE=30000;MAXD=48
class Abort(Exception):pass
def srch(bm,bk,wm,wk,s,npc,pl,d,a,b):
 global C;C+=1
 if C>CAPN:raise Abort
 if npc>=40 or pl>=400:return 0
 key=(bm,bk,wm,wk,s);e=TT.get(key)
 if e and e[0]>=d:
  fl,sc=e[1],e[2]
  if fl==0:return sc
  if fl==1:
   if sc>a:a=sc
  else:
   if sc<b:b=sc
  if a>=b:return sc
 mvs=gen(bm,bk,wm,wk,s)
 if not mvs:return-MATE+pl
 if d<=0 and not mvs[0][2]:return ev(bm,bk,wm,wk,(bm|bk|wm|wk).bit_count(),s)
 best=-MATE-1;bmv=mvs[0]
 if e and len(e)>3 and e[3]in mvs:mvs.remove(e[3]);mvs.insert(0,e[3])
 if len(mvs[0][2])<len(mvs[-1][2]):mvs.sort(key=lambda m:-len(m[2]))
 ns='w' if s=='b' else 'b'
 for mv in mvs:
  nb=app(bm,bk,wm,wk,s,mv);nn=0 if mv[2]else npc+1;v=-srch(nb[0],nb[1],nb[2],nb[3],ns,nn,pl+1,d-1,-b,-a)
  if v>best:
   best=v;bmv=mv
   if best>a:a=best
  if a>=b:break
 fl=1 if best>=b else(2 if best>a else 0)
 if best<=-MATE:fl=0
 TT[key]=(d,fl,best,bmv)
 if len(H)<2000000:
  k=(key[0],key[1],key[2],key[3],key[4],mv[0],mv[1][0]);H[k]=H.get(k,0)+d*d
 return best
def ordk(mv,key):
 cp=len(mv[2]);return(-cp*100000,H.get((key[0],key[1],key[2],key[3],key[4],mv[0],mv[1][0]),0),-1 if mv[3]else 0)
def choose(pos,plies,game,games):
 global C,TT,CAPN;bm,bk,wm,wk,s,npc=parse(pos);mvs=gen(bm,bk,wm,wk,s)
 if not mvs:return None
 if len(mvs)==1:return N[mvs[0][0]]+''.join(N[x]for x in mvs[0][1])
 CAPN=4500 if game<=games//3 else(3500 if game<=2*games//3 else 2800);key=(bm,bk,wm,wk,s);best=mvs[0]
 for d in range(1,MAXD+1):
  C=0;a=-MATE-1;cur=None
  try:
   for mv in mvs:
    nb=app(bm,bk,wm,wk,s,mv);nn=0 if mv[2]else npc+1;v=-srch(nb[0],nb[1],nb[2],nb[3],'w' if s=='b' else 'b',nn,plies+1,d-1,-MATE-1,-a)
    if cur is None or v>a:a=v;cur=mv
   best=cur
  except Abort:break
  if best[2]and a>=MATE-100:break
  mvs.sort(key=lambda m:ordk(m,key))
 return N[best[0]]+''.join(N[x]for x in best[1])
def post(p,b):
 r=urllib.request.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 with urllib.request.urlopen(r)as x:return json.load(x)
if __name__=="__main__":
 while True:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   mv=choose(g["position"],g.get("plies",0),g["game"],g["games"])
   if mv not in g["legal_moves"]:mv=g["legal_moves"][0]
   g=post("/move",{"game":g["game"],"move":mv})
  print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
 print("done",g.get("wins"),g.get("draws"),g.get("losses"),file=sys.stderr)
