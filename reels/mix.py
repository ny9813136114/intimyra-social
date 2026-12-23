"""python mix.py <episode>: voices + self-made music and effects -> build/<episode>/mix.wav, line times -> times.js"""
import numpy as np,soundfile as sf,json,sys,episodes as eps
SR=24000;name=sys.argv[1];S=eps.E[name];W=[sf.read(f'build/{name}/{i:02d}.wav')[0] for i in range(len(S))]
r=np.random.default_rng(5);t=0;ln=[]
def A(d):return np.arange(int(d*SR))/SR
def hz(m):return 440*2**((m-69)/12)
def nt(f,a,d,L=.9,h=(1,.4,.2)):q=A(L);return a*np.exp(-d*q)*sum(c*np.sin(6.2832*f*(k+1)*q)*np.exp(-4*k*q) for k,c in enumerate(h))*np.minimum(1,q/.003)*np.minimum(1,(L-q)/.02)
for y,l in zip(W,S):s=t+l[3];e=s+len(y)/SR;ln.append([round(s,3),round(e,3),l[0]]);t=e
T=t+1.6;N=int(T*SR);v=np.zeros(N+SR*2)
for y,l,k in zip(W,ln,S):
  i=int(l[0]*SR);v[i:i+len(y)]+=y
  if k[0]=='bhoot':
    for d,a in((.11,.38),(.23,.22),(.37,.12)):j=i+int(d*SR);v[j:j+len(y)]+=y*a
  if k[0]=='nar':
    for d,a in((.09,.2),(.18,.1)):j=i+int(d*SR);v[j:j+len(y)]+=y*a
v=v[:N];h=SR//30;fr=int(T*30)
dry=np.zeros(N)
for y,l in zip(W,ln):i=int(l[0]*SR);dry[i:i+len(y)]+=y
env=np.array([np.sqrt(np.mean(dry[max(0,i*h-200):(i+1)*h+200]**2)) for i in range(fr)]);env=np.minimum(1,env/np.percentile(env[env>.01],88))
open(f'build/{name}/times.js','w').write('const TD_='+json.dumps({'ln':ln,'env':[round(float(e),2) for e in env],'T':T,'cap':[l[2] for l in S]}))
mu=np.zeros(N+SR*3);fx=np.zeros(N+SR*3)
def pm(t,z):i=max(0,int(t*SR));z=z[:max(0,len(mu)-i)];mu[i:i+len(z)]+=z
def put(t,z):i=max(0,int(t*SR));z=z[:max(0,len(fx)-i)];fx[i:i+len(z)]+=z
def lp(x,n):return np.convolve(x,np.ones(n)/n,'same')
def sw(f0,f1,d,a,dec=6):q=A(d);f=np.linspace(f0,f1,len(q));return a*np.sin(6.2832*np.cumsum(f)/SR)*np.exp(-dec*q)*np.minimum(1,q/.004)*np.minimum(1,(d-q)/.01)
def wh(t,a=.12,d=.3):n=int(d*SR);put(t-d*.6,lp(r.normal(size=n),7)*np.sin(np.pi*np.arange(n)/n)**2*a)
def thud(t,a=.34):put(t,sw(140,42,.4,a,9))
def kick(t,a=.8):pm(t,sw(120,45,.18,a,14))
def hat(t,a=.12):n=int(.05*SR);z=r.normal(size=n);pm(t,(z-lp(z,5))*np.exp(-60*np.arange(n)/SR)*a)
def clap(t,a=.3):n=int(.14*SR);z=r.normal(size=n);pm(t,(z-lp(z,12))*np.exp(-26*np.arange(n)/SR)*a)
def sting(t,a=.16):
  for m in(38,44,50,56,62):put(t,nt(hz(m),a*.5,2.4,1.3,(1,.6,.5,.4)))
  thud(t,.3)
S_=lambda i:ln[i][0]; E_=lambda i:ln[i][1]
if name=='crime':
  b=60/112
  for j in range(int(T/b)+1):
    kick(j*b)
    if j%2:clap(j*b)
    for q in(0,.5):hat((j+q)*b)
    for q,m in enumerate((40,40,43,40,46,45,43,39)):
      if q//2==j%4:pm((j+(q%2)*.5)*b,nt(hz(m),.75,7,.4,(1,.7,.5,.35)))
    if j%8==0:pm(j*b,nt(hz(64),.3,1.5,1.8));pm(j*b,nt(hz(70),.3,1.5,1.8))
  sting(0);sting(S_(1)-.3,.1);thud(S_(4)-.1);put(S_(4)+1.9,nt(880,.1,8));sting(E_(4)-.55,.13);wh(S_(6));put(S_(7)-.25,sw(500,1500,.25,.13,2));wh(S_(8),.16,.4);put(S_(9)-.2,sw(900,300,.2,.09,5));sting(S_(10)-.6,.12)
  for i in range(4):put(S_(7)+.8+i*.13,sw(300,180,.07,.12,20))
elif name=='horror':
  q=np.arange(N+SR*3)/SR
  mu+=.32*np.sin(6.2832*55*q+1.5*np.sin(6.2832*.17*q))+.22*np.sin(6.2832*77.8*q)*(.6+.4*np.sin(6.2832*.11*q))+lp(r.normal(size=len(q)),160)*2.4*(.6+.4*np.sin(6.2832*.13*q))
  me=[76,75,76,71,72,68,69,0,76,75,79,71,72,65,64,0]
  for j in range(int(T/.42)):
    m=me[j%16]
    if m:pm(j*.42,nt(hz(m),.42,3.2,1.2,(1,.05,.3)));pm(j*.42+.02,nt(hz(m+12),.12,4,1,(1,.2)))
  def thunder(t,a=.5):n=int(1.5*SR);z=lp(r.normal(size=n),38)*np.exp(-2.4*np.arange(n)/SR)*a*2.2;put(t,z);put(t,r.normal(size=1800)*np.linspace(1,0,1800)*.12)
  def scream(t):put(t,sum(sw(f,f*1.5,.5,.05,3) for f in(700,745,1050,1115)))
  thunder(.0,.42)
  for i in range(3):put(.15+i*.3,nt(hz(47),.16,2.5,.8,(1,.6,.5)))
  thunder(E_(2)+.15);scream(S_(3)-.1);thud(S_(4)-.05);put(S_(4)-.05,sw(300,1300,.2,.12,4));wh(S_(5));put(S_(6)-.05,sw(900,1300,.12,.08,14));thud(S_(10)-.3,.2);thunder(S_(11)-.12,.4);wh(S_(12)-.3,.12,.5)
elif name=='cricket':
  b=60/132
  for j in range(int(T/b)+1):
    kick(j*b,.7);kick((j+.5)*b,.3 if j%2 else 0)
    if j%2:clap(j*b,.35)
    for q in(0,.25,.5,.75):hat((j+q)*b,.1)
    ch=[(60,64,67),(65,69,72),(67,71,74),(60,64,67)][(j//4)%4]
    if j%4 in(0,1,3):
      for m in ch:pm(j*b,nt(hz(m),.26,6,.45,(1,.7,.5,.3)))
    pm(j*b,nt(hz(ch[0]-24),.7,6,.4))
  cr=lp(r.normal(size=N+SR*3),5)-lp(r.normal(size=N+SR*3),40)*.5;q=np.arange(len(cr))/SR
  def cheer(t,d,a):put(t,(cr[:int(d*SR)])*np.sin(np.pi*np.minimum(1,np.arange(int(d*SR))/SR/d))**.6*a)
  fx+=cr*.010*(1+.3*np.sin(6.2832*.4*q));cheer(0,2.2,.055);wh(S_(3)-.1,.14,.4)
  for i in(3,4):put(E_(i)-.45,nt(988,.13,6));put(E_(i)-.36,nt(1319,.13,6))
  put(S_(6)-.62,sum(sw(90+k*0,95,.05,0) for k in range(1)))
  for k in range(12):put(S_(6)-.6+k*.045,sw(190,150,.05,.05+.012*k,10))
  cheer(E_(6)-.5,3.4,.13);put(S_(7)-.12,sw(2100,300,.06,.3,20));thud(S_(7)-.1)
  put(S_(8)-.25,sw(1000,120,.28,.13,4));
  for k in range(2):put(S_(10)-.22+k*.24,np.sin(6.2832*(2100*A(.2)+20*np.sin(6.2832*28*A(.2))/3))*.06*np.minimum(1,(.2-A(.2))/.03))
  cheer(S_(11),3.5,.05)
  me=[72,76,79,84]
  for k,m in enumerate(me):put(k*.09,nt(hz(m),.1,5,.7,(1,.7,.5)))
elif name=='court':
  b=60/104 # adalat: bhari strings + dhol
  for j in range(int(T/b)+1):
    kick(j*b,.8);kick((j+.75)*b,.35)
    if j%2:clap(j*b,.22)
    rt=(50,50,46,45)[(j//4)%4]
    for q in(0,.5):
      for m in(rt,rt+7,rt+12+(3 if j%8<4 else 4)):pm((j+q)*b,nt(hz(m),.3,7,.3,(1,.7,.5,.35)))
    if j%4==3:pm((j+.5)*b,nt(hz(rt+24),.3,5,.5,(1,.5,.3)))
  gavel=lambda t:[(put(t+k*.17,sw(420,190,.1,.3,30)),put(t+k*.17,sw(150,70,.16,.25,18))) for k in(0,1)]
  sting(0,.12);wh(S_(1),.12);gavel(S_(2)-.28);wh(S_(3)-.1);put(S_(3)+.1,nt(1320,.08,7));put(S_(3)+.2,nt(1760,.08,7));gavel(S_(4)-.18);gavel(S_(5)-.4)
  for k,m in enumerate((67,71,74,79)):put(S_(6)-.1+k*.08,nt(hz(m),.12,5,.7))
  sting(S_(7)-.65,.2);sting(S_(7)-.25,.14);sting(S_(8)-.3,.18);gavel(S_(9)-.32);wh(S_(10)-.1);[put(S_(10)-.3+k*.07,sw(1900,1500,.05,.07,30)) for k in range(4)];gavel(E_(11)-.1);sting(S_(12)-.5,.08)
elif name=='darzi':
  b=60/126 # dukaan: halka swing, bansuri jaisi dhun
  me=[72,0,76,77,79,0,77,76,74,0,77,79,81,79,77,74]
  for j in range(int(T/b)+1):
    kick(j*b,.6);hat(j*b,.08);hat((j+.66)*b,.12)
    if j%2:clap(j*b,.2)
    ch=[(60,64,67),(57,60,64),(62,65,69),(55,59,65)][(j//4)%4]
    pm(j*b,nt(hz(ch[0]-24),.7,6,.4))
    if j%2:
      for m in ch:pm(j*b,nt(hz(m),.22,8,.3,(1,.5,.3)))
    if me[j%16]:pm(j*b,nt(hz(me[j%16]+12),.22,4,.5,(1,.12,.05)))
  for k in(0,1):put(k*.14,nt(1568,.14,4,.8))
  wh(S_(1),.12);put(S_(2)-.1,sw(300,900,.18,.12,4));[put(S_(3)-.25+k*.04,sw(2400,1800,.03,.05,40)) for k in range(9)]
  thud(S_(4)-.15,.2);put(S_(4)-.2,nt(1047,.12,5));put(S_(4)-.1,nt(1568,.12,5));wh(S_(5));put(S_(6)-.15,sw(700,1500,.14,.13,5));put(S_(7),sw(500,250,.35,.1,4))
  put(S_(8)+1.0,sw(1600,250,.5,.13,2));
  for k,m in enumerate((67,67,69,67,72,71)):put(S_(9)-.5+k*.1-.05,nt(hz(m+12),.08,6,.4))
  sting(S_(9)-.12,.1);wh(S_(10));put(S_(11)-.4,nt(1568,.12,4,.8))
elif name=='chadar':
  b=60/84;R=S_(10)-.75 # purani film: rone wali strings, phir rang aate hi khushi
  for j in range(int(R/b)+1):
    if j*b>R-.3:break
    rt=(45,45,41,40)[(j//4)%4]
    for m in(rt,rt+12,rt+15,rt+19):pm(j*b,nt(hz(m),.3,1.7,1.1,(1,.6,.45,.3))*(1+.2*np.sin(6.2832*6*A(1.1))))
    if j%2==0:pm(j*b,nt(hz((76,72,77,71)[(j//2)%4]),.4,1.6,1.3,(1,.5,.3))*(1+.25*np.sin(6.2832*5.5*A(1.3))))
  b2=60/128
  for j in range(int((T-R)/b2)+1):
    t0=R+.4+j*b2;kick(t0,.6);hat(t0+b2/2)
    if j%2:clap(t0,.25)
    for m in[(60,64,67),(65,69,72),(67,71,74),(60,64,67)][(j//4)%4]:pm(t0,nt(hz(m),.28,6,.4,(1,.6,.4)))
  fx+=lp(r.normal(size=len(fx)),3)*.006*(np.arange(len(fx))/SR<R)
  for k in range(int(R*3)):put(r.random()*R,r.normal(size=60)*np.linspace(1,0,60)*.05)
  def thunder(t,a=.5):n=int(1.4*SR);put(t,lp(r.normal(size=n),38)*np.exp(-2.4*np.arange(n)/SR)*a*2.2);put(t,r.normal(size=1500)*np.linspace(1,0,1500)*.1)
  thunder(.05,.45);sting(.3,.1);sting(E_(0)+.05,.12);thunder(S_(2)-.15,.4);put(S_(3)-.55,sw(250,1300,.45,.15,1.5));wh(S_(3)-.1);sting(S_(4)-.15,.16);wh(S_(6));sting(E_(6),.12);put(S_(9)-.1,sw(900,300,.2,.1,5))
  put(R-.05,sw(400,2600,.6,.12,1));
  for k,m in enumerate((72,76,79,84,88)):put(R+.3+k*.07,nt(hz(m),.12,4,.8))
mu=mu[:N];du=lp(np.pad(np.repeat(env,h),(0,max(0,N-len(env)*h)))[:N],4800);g=np.ones(N)
def mute(a,z):g[max(0,int(a*SR)):int(z*SR)]=.0
if name=='crime':mute(S_(9)-.35,S_(9));mute(E_(9),E_(9)+.25)
if name=='horror':mute(S_(2)-.18,E_(2)+.15);mute(S_(10)-.4,E_(11))
if name=='court':mute(S_(7)-.75,S_(7)-.65);mute(E_(3)-.05,E_(4)+.1)
if name=='darzi':mute(E_(8),S_(9)+.1)
if name=='chadar':mute(S_(3)-.6,S_(3)+.4)
if name=='cricket':mute(S_(6)-.62,S_(6)+.2);mute(S_(8)-.2,S_(8)+.2)
g=lp(g,900);mu=mu/np.percentile(abs(mu),99.7)*.15*g*(1-.5*np.clip(du*1.4,0,1))*np.minimum(1,(N-np.arange(N))/SR/1.2)
o=v*1.08+np.clip(mu,-.25,.25)+fx[:N];sf.write(f'build/{name}/mix.wav',o/max(1,abs(o).max()/.95),SR);print(name,round(T,1),'s')
