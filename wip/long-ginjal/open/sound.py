import json,subprocess,numpy as np,soundfile as sf
SR=44100;d=json.load(open('data.json'));T=d['total'];n=int(SR*T);rng=np.random.default_rng(5)
mus=np.zeros(n+SR*3);fx=np.zeros(n+SR*3)
def add(b,t,y,g=1):
    i=int(t*SR)
    if i<0 or i>=n:return
    b[i:i+len(y)]+=y[:len(b)-i]*g
tt=lambda D:np.arange(int(D*SR))/SR
N=lambda s:440*2**(s/12)
def pluck(f,D=.5,br=.6):t=tt(D);return sum(br**k*np.sin(2*np.pi*f*(k+1)*t)*np.exp(-t*(7+4*k)) for k in range(5))*(1-np.exp(-t*900))
def mar(f,D=.45):t=tt(D);return (np.sin(2*np.pi*f*t)*np.exp(-t*9)+.35*np.sin(2*np.pi*f*3.93*t)*np.exp(-t*28))*(1-np.exp(-t*1200))
def kick():t=tt(.2);return np.sin(2*np.pi*(95*np.exp(-t*25)+46)*t)*np.exp(-t*16)
def hat(D=.05):t=tt(D);x=rng.standard_normal(len(t));return np.diff(x,prepend=0)*np.exp(-t*75)
def clap():t=tt(.13);x=rng.standard_normal(len(t));return np.diff(x,prepend=0)*np.exp(-t*34)
BPM=116;b=60/BPM
C=[[-9,-5,-2],[-12,-9,-5],[-16,-12,-9],[-14,-10,-7]]          # C Am F G
Cm_=[[-12,-9,-5],[-13,-9,-5],[-14,-9,-5],[-13,-10,-5]]
MEL=[0,4,2,None,5,4,None,2, 1,None,3,1,None,0,2,None]
def ceria(t0,t1,g=1):
    k=0;t=t0
    while t<t1-.05:
        bar=int(k//8)%4;ch=C[bar];e=k%8
        if e in(0,4):add(mus,t,pluck(N(ch[0])/2,.5),.34*g);add(mus,t,kick(),.30*g)
        if e in(2,6):
            for s in ch:add(mus,t,pluck(N(s),.22,.4),.09*g)
            add(mus,t,clap(),.045*g)
        add(mus,t,hat(),.02*g*(1 if e%2 else .6))
        m_=MEL[k%16]
        if m_ is not None:sc=[ch[0]+12,ch[1]+12,ch[2]+12,ch[0]+24,ch[1]+24,ch[2]+24];add(mus,t,mar(N(sc[m_%6])),.13*g)
        t+=b/2;k+=1
def ngendap(t0,t1,g=1):
    k=0;t=t0
    while t<t1-.05:
        ch=Cm_[int(k//8)%4]
        if k%2==0:add(mus,t,pluck(N(ch[[0,2,1,2][(k//2)%4]])/2,.35,.5),.34*g)
        if k%8 in(3,7):add(mus,t,mar(N(ch[1]+12),.3),.10*g)
        t+=b/2;k+=1
def drone(t0,t1):
    t=tt(t1-t0);e=np.minimum(1,t/.8)*np.minimum(1,(t1-t0-t)/.25);add(mus,t0,(np.sin(2*np.pi*65.4*t)+.6*np.sin(2*np.pi*98*t+.4*np.sin(2*np.pi*5*t))+.35*np.sin(2*np.pi*77.8*t))*e,.13)
    for i in range(int((t1-t0)/.5)):add(mus,t0+i*.5,mar(N(24),.12),.05)
ceria(0,11.2);ceria(12.0,24.35,.95);drone(24.5,29.15);ngendap(33.95,37.0);ceria(37.2,T+1)
# ---- efek
def P(f=700,D=.1):t=tt(D);return np.sin(2*np.pi*(f*(1+1.1*t/D))*t)*np.exp(-t*30)*(1-np.exp(-t*2500))
def whoosh(D=.45,up=True):
    t=tt(D);x=rng.standard_normal(len(t));y=np.zeros(len(t));a=0;f=(.02+.3*(t/D if up else 1-t/D))
    for i in range(len(t)):a+=f[i]*(x[i]-a);y[i]=a
    return y*np.sin(np.pi*t/D)**1.5*1.6
def plop():t=tt(.16);return np.sin(2*np.pi*(320*np.exp(-t*14)+120)*t)*np.exp(-t*24)
def stamp(g=1):t=tt(.25);return (np.sin(2*np.pi*(120*np.exp(-t*30)+55)*t)*np.exp(-t*18)+.35*rng.standard_normal(len(t))*np.exp(-t*60))*g
def ding(f=1568,D=1.1):t=tt(D);return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*5))*np.exp(-t*4.2)*(1-np.exp(-t*3000))
def dun():t=tt(1.1);return sum(np.sin(2*np.pi*f*t)/(1+i*.4) for i,f in enumerate([65.4,130.8,155.6,196]))*np.exp(-t*3.2)
def turun():t=tt(.8);return np.sin(2*np.pi*np.cumsum(420*np.exp(-t*2.4)+40)/SR)*np.exp(-t*2.6)
def klik():t=tt(.05);return rng.standard_normal(len(t))*np.exp(-t*140)+np.sin(2*np.pi*180*t)*np.exp(-t*60)
def buzz(D=.35):t=tt(D);return np.sign(np.sin(2*np.pi*100*t))*(.5+.5*np.sign(np.sin(2*np.pi*13*t)))*np.exp(-t*3)*.4
for t in(1.8,4.75):add(fx,t,whoosh(.4),.34);add(fx,t+.4,klik(),.28)
add(fx,3.9,stamp(),.32)
for i in range(3):add(fx,7.3+i*.2,whoosh(.3),.22);add(fx,7.68+i*.2,klik(),.2)
add(fx,13.0,P(420,.14),.34)
for t,f in[(9.88,600),(9.97,680),(10.06,760),(10.15,840)]:add(fx,t,P(f),.34)
add(fx,11.25,whoosh(.8),.55);add(fx,11.24,P(900,.16),.3)
for i in range(14):add(fx,12.25+i*.27+.5,plop(),.26)
for i in range(9):add(fx,16.05+i*.085,klik(),.10)
add(fx,17.0,stamp(),.55);add(fx,17.72,whoosh(.3),.35)
for i in range(9):add(fx,18.05+i*.075,whoosh(.06),.18)
add(fx,18.88,ding(1175),.13);add(fx,18.98,ding(1568),.13)
for i in range(20):add(fx,20.5+i*.062,P(420+i*22,.07),.17)
add(fx,24.45,turun(),.30);add(fx,25.6,ding(2093,.5),.10)
add(fx,27.5,stamp(),.35);add(fx,27.95,dun(),.24);add(fx,27.95,stamp(),.5)
add(fx,29.15,whoosh(.45),.4)
for t,s in[(29.55,3),(29.8,7),(30.05,10),(30.35,15)]:
    add(mus,t,pluck(N(s),.9,.5),.22);add(mus,t,mar(N(s+12),.7),.16)
for s in(3,7,10,15):add(mus,30.95,pluck(N(s),1.8,.45),.13)
add(mus,29.55,pluck(N(-21),1.2),.35);add(mus,30.95,pluck(N(-21),1.6),.4);add(mus,30.95,kick(),.4)
for i in range(8):add(fx,30.2+i*.06,ding(2093*2**(i*2/12),.35),.028)
for a in(15.75,20.17,33.3,41.2):add(fx,a,whoosh(.5),.32)
add(fx,33.75,klik(),.35);add(fx,33.95,klik(),.4);add(fx,35.1,whoosh(.35),.25)
for i in range(6):add(fx,38.2+i*.13,P(480+i*60),.28)
add(fx,39.2,whoosh(.35),.25)
for i in range(6):add(fx,39.45+i*.1,P(560+i*60),.22)
add(fx,40.45,buzz(),.12);add(fx,40.67,buzz(),.12);add(fx,40.95,ding(1568,.7),.09)
add(fx,42.05,whoosh(.45),.42);add(fx,42.57,P(500),.32);add(fx,42.75,P(600),.32)
t=tt(T-41.3);x=rng.standard_normal(len(t));a=0;y=np.zeros(len(t))
for i in range(len(t)):a+=.03*(x[i]-a);y[i]=a
add(fx,41.3,y*(1+.7*np.sin(2*np.pi*2.4*t))*np.minimum(1,t/.4)*np.minimum(1,(T-41.3-t)/.4),.30)
mus=mus[:n];fx=fx[:n];mus*=np.minimum(1,np.arange(n)/SR/.1);mus[-int(.6*SR):]*=np.linspace(1,0,int(.6*SR))
sf.write('music.wav',(mus*.75).astype(np.float32),SR);sf.write('fx.wav',np.clip(fx,-1,1).astype(np.float32),SR)
subprocess.run(['ffmpeg','-v','error','-y','-i','vo.wav','-i','music.wav','-i','fx.wav','-filter_complex','[0:a]asplit=2[v][k];[1:a]volume=0.62[m];[m][k]sidechaincompress=threshold=0.03:ratio=5:attack=12:release=300[md];[2:a]volume=0.8[f];[v]volume=1.25[v1];[v1][md][f]amix=inputs=3:normalize=0,highpass=f=50,acompressor=threshold=-13dB:ratio=2.5:attack=12:release=200,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo[a]','-map','[a]','-c:a','pcm_s16le','mix.wav'],check=True)
r=lambda f,a,b:20*np.log10(np.sqrt((sf.read(f)[0][int(a*SR):int(b*SR)]**2).mean())+1e-9)
print('vo',round(r('vo.wav',.4,8.5),1),'musik',round(r('music.wav',.4,8.5),1),'fx',round(r('fx.wav',12,16),1))
