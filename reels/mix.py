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
# Newer episodes: M = (bpm, chords (4 bars), melody in 8th notes or 0, drums, chord style, lead octave); X = effects per episode
Cm=[(60,63,67),(56,60,63),(58,62,65),(55,59,62)];CM=[(60,64,67),(57,60,64),(65,69,72),(67,71,74)];Am=[(57,60,64),(53,57,60),(55,59,62),(52,56,59)]
M={'jasoos':(92,Cm,[60,0,63,0,67,0,66,65,0,63,0,60,58,0,59,0],'swing','stab',0),
'bank':(118,Am,[57,57,0,60,0,62,0,63,62,60,57,0,55,0,56,0],'beat','bass',0),
'debate':(126,Cm,[72,72,0,72,75,0,72,0,70,70,0,70,74,0,70,0],'four','stab',0),
'hero':(132,[(60,64,67),(58,62,65),(56,60,63),(58,62,65)],[60,0,60,67,0,65,64,0,65,0,67,0,72,0,70,67],'march','stab',12),
'judwa':(108,Am,[69,0,72,71,69,0,68,69,71,0,74,72,71,0,69,0],'disco','stab',0),
'shaadi':(116,CM,[72,72,74,76,0,76,77,76,74,74,72,74,76,0,72,0],'dhol','stab',0),
'school':(112,CM,[67,64,67,72,71,67,0,0,69,65,69,74,72,69,0,0],'swing','pluck',12),
'time':(120,Am,[57,64,69,72,71,64,60,64,53,60,65,69,67,60,57,60],'four','arp',12),
'station':(104,CM,[76,0,74,72,0,69,0,72,74,0,76,74,72,0,67,0],'train','pluck',0),
'race':(140,CM,[60,64,67,72,0,72,71,72,62,65,69,74,0,74,72,74],'four','stab',0),
'kitchen':(114,[(60,64,69),(62,65,69),(59,62,67),(60,64,67)],[76,0,0,74,72,0,69,0,71,0,0,72,74,0,72,0],'bossa','pluck',0),
'quiz':(86,[(50,57,62),(50,56,62),(48,55,60),(49,56,61)],0,'pulse','pad',0),
'serial':(80,[(57,60,64),(56,59,64),(55,58,62),(52,56,59)],[69,0,0,72,71,0,69,0,68,0,0,71,69,0,64,0],'soft','pad',0),
'gym':(136,Am,[57,0,57,60,57,0,62,60,57,0,57,64,63,62,60,0],'rock','bass',0)}
def boom(t,a=.4):put(t,sw(90,30,.9,a,4));put(t,lp(r.normal(size=20000),30)*np.exp(-np.arange(20000)/5000)*a*2)
def ding(t,m=88,a=.12):put(t,nt(hz(m),a,4,.9));put(t+.09,nt(hz(m+5),a,4,.9))
def buzz(t,d=.5,a=.1):q=A(d);put(t,a*np.sign(np.sin(6.2832*110*q))*np.minimum(1,(d-q)/.05))
def siren(t,d=1.2,a=.07):q=A(d);put(t,a*np.sin(6.2832*np.cumsum(700+220*np.sin(6.2832*1.7*q))/SR)*np.minimum(1,(d-q)/.1))
def boing(t,a=.14):put(t,sw(180,620,.28,a,5))
def claps(t,d=1.4,a=.1):
  for k in range(int(d*42)):n=700;z=r.normal(size=n);put(t+r.random()*d,(z-lp(z,9))*np.exp(-np.arange(n)/140)*a*(.4+r.random()*.6))
def riser(t,d=.7,a=.07):put(t-d,sw(200,1500,d,a,.2)[::1]*np.linspace(0,1,len(A(d))))
def slide(t,a=.12):put(t,sw(1500,240,.5,a,2))
def pop(t,a=.14):put(t,sw(500,1100,.07,a,18))
def fan(t,a=.12):
  for k,m in enumerate((60,64,67,72)):put(t+k*.1,nt(hz(m+12),a,3.5,.8,(1,.6,.4,.2)))
def dhum(t):
  for k in range(3):boom(t+k*.26,.24);put(t+k*.26,sum(nt(hz(m),.06,2.5,1) for m in(52,58,64,70)))
def train(t,d=2,a=.1):
  for k in range(int(d/.13)):put(t+k*.13,lp(r.normal(size=1500),4)*np.exp(-np.arange(1500)/350)*a*(1.3 if k%4==0 else .7))
def puff(t):put(t,lp(r.normal(size=9000),6)*np.hanning(9000)*.14)
X={'jasoos':lambda:(sting(0,.1),pop(S_(2)-.1),thud(E_(3)+.02,.2),wh(S_(4)),ding(S_(5)-.4),boom(S_(6)-.15,.25),[thud(S_(i)-.12,.3) for i in(7,8,9)],riser(S_(10)-.05,.5),fan(S_(10)-.08,.08),boing(S_(11)),wh(S_(12))),
'bank':lambda:(thud(0),wh(S_(1)),wh(S_(2)),slide(S_(3)-.4),siren(E_(3)+.02,.9),wh(S_(4)),boing(E_(5)-.1),pop(S_(6)),ding(S_(7),80,.07),boom(S_(8)-.5,.4),fan(S_(8)-.35,.09),slide(S_(9)),wh(S_(10))),
'debate':lambda:(sting(0,.12),wh(S_(1)),buzz(S_(2)-.05,.16,.06),boing(E_(3)),fan(S_(4)-.4,.09),wh(S_(5)),wh(S_(7)-.55,.3,.6),slide(S_(7)-.55),siren(S_(7)-.05,.9,.05),sting(S_(7),.14),buzz(E_(8),.3,.07),ding(S_(9)-.3),wh(S_(10))),
'hero':lambda:(boom(0,.4),wh(S_(1)),riser(S_(2)-.1,.5,.09),boom(S_(2)-.12,.35),fan(S_(2)-.1,.1),boing(S_(3)),put(E_(4)-.25,sw(400,1700,.35,.12,3)),puff(S_(5)-.3),puff(S_(5)+.5),wh(S_(6)),ding(S_(7)),slide(E_(8)-.2),pop(S_(9)),wh(S_(10))),
'judwa':lambda:(boom(.05,.25),wh(.2),boom(S_(1)-.15,.25),wh(S_(1)),boing(S_(2)-.2),dhum(S_(3)-.45),ding(S_(4)-.15),slide(S_(5)-.1),pop(S_(6)-.05),wh(S_(7)),ding(S_(8)-.1),fan(S_(9)-.4,.11),wh(S_(10))),
'shaadi':lambda:(claps(0,.6,.05),put(E_(0)+.02,sw(1300,200,.4,.2,3)),dhum(S_(1)-.5),wh(S_(2)),boing(E_(3)-.1),buzz(S_(4)-.12,.2,.07),wh(S_(5)),ding(S_(6)-.1),claps(E_(6)-.2,.6,.06),pop(S_(7)-.1),slide(S_(8)-.3),wh(S_(9))),
'school':lambda:([put(k*.09,nt(1700,.1,9,.2)) for k in range(4)],wh(S_(1)),ding(S_(2)-.15),wh(S_(3)),buzz(S_(4)-.15,.18,.06),wh(S_(5)),pop(S_(6)-.1),boom(S_(7)-.25,.25),thud(S_(8)-.1),wh(S_(9)),ding(S_(10)-.1),wh(S_(11))),
'time':lambda:(pop(.05),siren(S_(1)-.55,.45,.05),boom(S_(1)-.12,.4),riser(S_(1)-.1,.45,.09),put(S_(2),sw(900,1200,.1,.07,8)),boing(S_(3)-.25),buzz(S_(5)-.12,.18,.07),wh(S_(6)),thud(S_(7)-.1),put(S_(8)-.2,sw(1200,900,.15,.08,8)),slide(S_(9)-.1),riser(E_(9)+.55,.5,.07),wh(S_(10))),
'station':lambda:([put(.02+k*.17,nt(hz(m),.14,3,.8)) for k,m in enumerate((76,72,79))],wh(S_(1)),put(S_(2)-.2,nt(2300,.1,5,.35)),wh(S_(3)),pop(S_(4)-.1),ding(S_(5)-.2),boing(S_(6)-.1),ding(S_(7)-.2),put(S_(8)-.85,sum(nt(f,.09,1.2,.8) for f in(520,655,780))),train(S_(8)-.8,2.2),slide(S_(9)-.3),wh(S_(10))),
'race':lambda:(put(.0,lp(r.normal(size=5000),3)*np.exp(-np.arange(5000)/700)*.5),claps(.1,1.5,.05),wh(S_(1)),wh(S_(2)),wh(S_(3)),fan(S_(4)-.3,.1),boom(S_(5)-.2,.3),claps(S_(5),1.4,.07),wh(S_(6)),ding(S_(7)-.3),thud(S_(8)-.1),[put(E_(8)+.03+k*.09,nt(1500,.07,20,.07)) for k in range(4)],ding(S_(9)-.2,90),wh(S_(10))),
'kitchen':lambda:(ding(.03),[put(S_(1)-.1+k*.1,nt(2600+k*200,.05,14,.15)) for k in range(3)],pop(S_(2)-.1),wh(S_(3)),ding(S_(4)-.1),puff(S_(5)-.45),puff(S_(5)),put(S_(5)-.4,sum(sw(f,f*1.12,.6,.05,.4) for f in(1500,1512))),boing(S_(6)-.2),pop(S_(7)-.2),wh(S_(8)),buzz(S_(9)-.12,.16,.06),wh(S_(10))),
'quiz':lambda:(boom(.05,.35),riser(.55,.5),pop(S_(1)),boom(S_(2)-.65,.4),buzz(S_(2)-.35,.35,.09),boing(S_(3)),claps(E_(4)-.4,1.1,.07),riser(S_(5)-.02,.35),pop(S_(6)),boom(S_(7)-.5,.35),buzz(S_(7)-.35,.3,.08),ding(S_(7)+.6),slide(S_(8)-.35),siren(S_(9)-.1,.8,.04),fan(S_(10)-.5,.08)),
'serial':lambda:(dhum(.0),dhum(E_(0)+.06),wh(S_(2)),fan(S_(3)-.55,.1),ding(S_(4)-.1),dhum(S_(5)-.32),dhum(E_(5)-.05),pop(S_(6)-.1),wh(S_(7)),buzz(S_(8)+.6,.16,.05),boing(S_(9)-.2),claps(E_(9)-.2,.8,.05),wh(S_(10))),
'gym':lambda:(put(.02,nt(2300,.12,5,.35)),put(.18,nt(2300,.12,5,.35)),wh(S_(1)),pop(S_(2)-.1),puff(S_(3)-.3),put(S_(4)-.12,nt(2300,.12,5,.35)),boom(S_(5)-.3,.3),thud(S_(6)-.1),slide(E_(6)-.3),puff(S_(7)-.2),ding(S_(8)-.1),riser(S_(9)-.1,.6,.08),fan(S_(9)-.08,.1),claps(S_(9),1.4,.06),wh(S_(10)))}
if name in M:
  bpm,ch,me,dr,st,oc=M[name];b=60/bpm
  for j in range(int(T/b)+1):
    t0=j*b;c=ch[(j//4)%4];o=j%2
    if dr in('four','disco'):kick(t0);[hat(t0+b/2,.16)];clap(t0,.28) if o else 0;hat(t0+b*.25,.06);hat(t0+b*.75,.06)
    elif dr=='beat':kick(t0,.8 if not o else 0);kick(t0+b*.75,.5 if j%4==1 else 0);clap(t0,.3) if o else 0;[hat(t0+q*b,.09) for q in(0,.25,.5,.75)]
    elif dr=='march':kick(t0,.8);[clap(t0+q*b,.13) for q in((0,.5,.75) if o else (0,.5))]
    elif dr=='dhol':
      for q,a in((0,.8),(.5,.35),(.75,.55)):kick(t0+q*b,a);pm(t0+q*b,sw(260,180,.09,a*.3,22))
      clap(t0+b*.5,.2);hat(t0,.1)
    elif dr=='swing':kick(t0,.45);hat(t0,.08);hat(t0+b*.66,.11);clap(t0,.12) if o else 0
    elif dr=='train':[hat(t0+q*b,.16 if q in(0,.5) else .07) for q in(0,.25,.5,.75)];kick(t0,.4);clap(t0,.1) if o else 0
    elif dr=='bossa':kick(t0,.5);kick(t0+b*.75,.3);hat(t0,.07);hat(t0+b/2,.1);pm(t0+(b*.5 if o else 0),sw(1900,1700,.03,.12,60))
    elif dr=='pulse':kick(t0,.6);kick(t0+b*.3,.35)
    elif dr=='rock':kick(t0,.8);kick(t0+b/2,.4 if o else .7);clap(t0,.4) if o else 0;hat(t0,.12);hat(t0+b/2,.12)
    elif dr=='soft' and j%4==0:kick(t0,.4)
    if st=='stab' and j%4 in(0,1,3):[pm(t0+(b*.5 if j%4==1 else 0),nt(hz(m),.24,6,.4,(1,.7,.5,.3))) for m in c]
    elif st=='pluck' and o:[pm(t0+k*.02,nt(hz(m),.22,6,.5,(1,.4,.2))) for k,m in enumerate(c)]
    elif st=='pad' and j%4==0:[pm(t0,nt(hz(m),.26,.7,b*4.2,(1,.5,.35,.2))*np.minimum(1,A(b*4.2)/.15)) for m in c]
    elif st=='arp':[pm(t0+k*b/4,nt(hz(c[k%3]+12),.14,9,.25,(1,.5,.5,.3))) for k in range(4)]
    pm(t0,nt(hz(c[0]-24),.6,5,.5,(1,.6,.4,.3)))
    if st=='bass':pm(t0+b/2,nt(hz(c[0]-24+(3 if o else 0)),.55,6,.35,(1,.8,.6,.4)))
    if me:
      for q in(0,1):
        m=me[(j*2+q)%16]
        if m:pm(t0+q*b/2,nt(hz(m+oc),.26,4,.5,(1,.35,.2)))
  if dr=='rock' or st=='bass':mu=np.tanh(mu*1.6)
  X[name]()
mu=mu[:N];du=lp(np.pad(np.repeat(env,h),(0,max(0,N-len(env)*h)))[:N],4800);g=np.ones(N)
def mute(a,z):g[max(0,int(a*SR)):int(z*SR)]=.0
if name=='crime':mute(S_(9)-.35,S_(9));mute(E_(9),E_(9)+.25)
if name=='horror':mute(S_(2)-.18,E_(2)+.15);mute(S_(10)-.4,E_(11))
if name=='court':mute(S_(7)-.75,S_(7)-.65);mute(E_(3)-.05,E_(4)+.1)
if name=='darzi':mute(E_(8),S_(9)+.1)
if name=='chadar':mute(S_(3)-.6,S_(3)+.4)
if name=='cricket':mute(S_(6)-.62,S_(6)+.2);mute(S_(8)-.2,S_(8)+.2)
Q={'jasoos':[(E_(2),E_(3)+.15)],'bank':[(E_(3),S_(4))],'debate':[(E_(6),S_(7)-.5),(E_(5),S_(6))],'judwa':[(S_(5)-.1,E_(5))],'shaadi':[(E_(0),S_(1)-.5)],'time':[(E_(6),S_(7))],'kitchen':[(S_(6)-.25,E_(6)+.2)],'quiz':[(E_(1),S_(2)-.6),(E_(6),S_(7)-.5)],'serial':[(S_(5)-.35,E_(5)+.6)],'race':[],'station':[(S_(9)-.4,S_(9))]} if name in M else {}
for a_,z_ in Q.get(name,[]):mute(a_,z_)
g=lp(g,900);mu=mu/np.percentile(abs(mu),99.7)*.15*g*(1-.5*np.clip(du*1.4,0,1))*np.minimum(1,(N-np.arange(N))/SR/1.2)
o=v*1.08+np.clip(mu,-.25,.25)+fx[:N];sf.write(f'build/{name}/mix.wav',o/max(1,abs(o).max()/.95),SR);print(name,round(T,1),'s')
