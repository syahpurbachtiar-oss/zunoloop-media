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
MM=[[0,4,2,None,5,4,None,2, 1,None,3,1,None,0,2,None],[2,None,2,3,None,4,3,None, 5,None,4,None,3,2,None,0],[0,2,None,3,2,None,5,None, 4,3,None,2,None,3,1,None],[5,None,3,4,None,2,3,1, None,2,4,None,5,3,None,2]]
def ceria(t0,t1,g=1,tr=0,mel=0):
    N=lambda s:440*2**((s+tr)/12)
    MEL=MM[mel]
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
def ngendap(t0,t1,g=1,tr=0):
    N=lambda s:440*2**((s+tr)/12)
    k=0;t=t0
    while t<t1-.05:
        ch=Cm_[int(k//8)%4]
        if k%2==0:add(mus,t,pluck(N(ch[[0,2,1,2][(k//2)%4]])/2,.35,.5),.34*g)
        if k%8 in(3,7):add(mus,t,mar(N(ch[1]+12),.3),.10*g)
        t+=b/2;k+=1
def drone(t0,t1):
    t=tt(t1-t0);e=np.minimum(1,t/.8)*np.minimum(1,(t1-t0-t)/.25);add(mus,t0,(np.sin(2*np.pi*65.4*t)+.6*np.sin(2*np.pi*98*t+.4*np.sin(2*np.pi*5*t))+.35*np.sin(2*np.pi*77.8*t))*e,.13)
    for i in range(int((t1-t0)/.5)):add(mus,t0+i*.5,mar(N(24),.12),.05)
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

def pad(t0,t1,g=1,tr=0,chs=((-21,-9,-5,0),(-25,-9,-4,0),(-18,-6,-2,3),(-23,-7,-4,2)),arp=True):
    L=8*b*.95;t=t0;k=0
    while t<t1-.1:
        D=min(L+.6,t1-t);x=tt(D);e=np.minimum(1,x/1.0)*np.minimum(1,(D-x)/.6);c=chs[k%len(chs)]
        for j,s_ in enumerate(c):
            f=N(s_+tr);add(mus,t,(np.sin(2*np.pi*f*x)+.35*np.sin(2*np.pi*f*2*x+.3*np.sin(2*np.pi*4*x)))*e,.075*g*(1.3 if j==0 else 1))
        if arp:
            for i in range(8):
                if t+i*L/8<t1-.3:add(mus,t+i*L/8,mar(N(c[1+(i*2)%3]+12+tr),.7),.075*g)
        t+=L;k+=1
HARAP=((-21,-9,-5,0),(-14,-7,-2,2),(-16,-4,0,3),(-19,-7,-4,0))
def kartuM(t0):
    # tanda pengenal kartu nota: selalu sama
    for i,(q,s_) in enumerate([(0,-9),(.35,-9),(.7,-4),(1.05,-9),(1.4,-2),(1.9,3),(2.25,3),(2.6,0),(2.95,3),(3.3,7),(3.65,3),(4.0,0),(4.35,3)]):
        add(mus,t0+q,pluck(N(s_)/2,.4),.32);add(mus,t0+q,mar(N(s_+12),.35),.10);add(mus,t0+q,kick() if i%2==0 else clap(),.26 if i%2==0 else .06)
        add(mus,t0+q+.175,hat(),.02)
KT=[92.65,151.2,208.9,258.5,317.5]
PAD=lambda a,b_,g,*r:pad(a,b_,g*.62,*r)
ceria(0,13.3);ceria(14.0,24.4,.95,0,1);ngendap(24.5,29.4);drone(29.5,33.6)
ngendap(38.4,42.3);ceria(42.45,58.3,1,0,2);ngendap(58.4,74.75);ceria(74.95,77.65);ngendap(77.7,82.5,1.05);drone(82.55,84.65);ceria(84.75,92.5,1,0,1)
ceria(98.25,105.8,1,2,1);ngendap(105.9,125.4,1,2);ceria(125.5,129.55,1,2,2);ngendap(129.7,148.15,1,2);ceria(148.25,151.0,1,2,1)
ceria(156.9,167.0,1,-2,3);ngendap(167.1,175.6,1,-2);ceria(175.75,195.7,1,-2,0);ngendap(195.8,203.8,1,-2);ceria(203.9,208.75,1,-2,3)
ngendap(214.8,228.2,1,3);PAD(228.3,233.9,1.0,3);ngendap(233.95,255.1,1.05,3);ceria(255.2,258.35,1,3,0)
ngendap(264.3,269.8,1,-3);ceria(269.9,285.8,1,-3,1);ngendap(285.95,293.15,1.05,-3);drone(293.2,295.1);ngendap(296.5,303.8,1,-3);ceria(303.95,317.35,1,-3,2)
ceria(323.3,332.55,1,0,3);ngendap(332.7,342.9);ceria(342.95,344.5,1,0,3);PAD(344.75,364.2,1.0)
ceria(364.4,368.4,.85,0,2);ngendap(368.5,376.2,.95);PAD(376.45,391.1,1.0);ngendap(391.25,401.15);PAD(401.35,408.9,1.0)
PAD(409.1,421.1,.95,3,HARAP);PAD(421.2,429.2,1.0,3);ceria(429.4,440.3,.8,0,1);ngendap(440.4,453.3)
ceria(453.55,483.05,1,2,0);ceria(483.2,495.75,1,2,1);ceria(496.0,T+.5,1,2,2)
for q in KT:kartuM(q+.05)

from scipy.signal import lfilter,butter
def noise(D,lo,hi):
    x=rng.standard_normal(int(D*SR));b_,a_=butter(2,[lo/(SR/2),hi/(SR/2)],'band');y=lfilter(b_,a_,x);return y/np.abs(y).max()
def env(y,a=.05,r=.2):
    n_=len(y);t=np.arange(n_)/SR;return y*np.minimum(1,t/a)*np.minimum(1,(n_/SR-t)/r)
def air(t0,D,g=.2,lo=250,hi=2600):add(fx,t0,env(noise(D,lo,hi)*(1+.4*np.sin(2*np.pi*3.1*tt(D)[:int(D*SR)])),.2,.4),g)
def duk(g=1):t=tt(.3);return g*(np.sin(2*np.pi*(150*np.exp(-t*22)+58)*t)*np.exp(-t*13))
def boing(f=220):t=tt(.55);return np.sin(2*np.pi*f*t+6*np.sin(2*np.pi*11*t)*np.exp(-t*5))*np.exp(-t*6)
def slide(f0,f1,D):t=tt(D);f=f0*(f1/f0)**(t/D);return env(np.sin(2*np.pi*np.cumsum(f)/SR),.02,.1)
def beep(f=880,D=.12):t=tt(D);return env(np.sin(2*np.pi*f*t)+.3*np.sin(2*np.pi*2*f*t),.005,.03)
def krek(D=.2):t=tt(D);return noise(D,900,6000)[:len(t)]*(np.sin(2*np.pi*38*t)>.3)*np.exp(-t*6)
def rip(D=.5):t=tt(D);return noise(D,1200,8000)[:len(t)]*(.4+.6*(np.sin(2*np.pi*70*t)>0))*np.exp(-t*4)
def perut(D=.55,f=62):t=tt(D);return env(np.tanh(3*np.sin(2*np.pi*f*t+3*np.sin(2*np.pi*7*t)))*(.6+.4*np.sin(2*np.pi*19*t)),.04,.15)
def cetak(t0):
    add(fx,t0+.38,klik(),.45)
    for a,c in((.55,.95),(1.05,1.4),(1.5,1.9)):
        k=a
        while k<c:add(fx,t0+k,klik(),.2);k+=.038
        add(fx,t0+a,env(noise(c-a,1500,6000),.01,.03),.12)
    add(fx,t0+1.98,ding(2093,.9),.16);add(fx,t0+2.06,ding(2637,.9),.13);add(fx,t0+1.98,stamp(),.22)
def shim(t0,D=1.2):
    for i in range(int(D/.06)):add(fx,t0+i*.06,ding(1568*2**([0,4,7,12,16,19][i%6]/12),.5),.028)
def dunn(t0,g=.2):add(fx,t0,dun(),g)
S_=lambda ts,f,g:[add(fx,t,f(),g) for t in ts]
W_=lambda ts,g=.32,D=.45:[add(fx,t,whoosh(D),g) for t in ts]
for q in KT:cetak(q)
import json as J
EV,SHT,WP=J.load(open('ev.json'));last={}
for t,k,s_ in EV:
    if 33.6<t<38.2:continue
    if t-last.get(k+s_[-6:],-9)<.4 or t-last.get('x',-9)<.09:continue
    last[k+s_[-6:]]=t;last['x']=t
    if k=='stempel':add(fx,t,stamp(),.55)
    elif k=='silang':add(fx,t,whoosh(.16),.34);add(fx,t+.14,whoosh(.16),.34);add(fx,t+.26,klik(),.25)
    elif k=='kotak':add(fx,t,P(520,.12),.26);add(fx,t+.1,ding(1175,.6),.05)
    elif k=='balon':add(fx,t,P(880,.09),.26)
    else:add(fx,t,P(380,.13),.24)
W_(WP,.25,.5)
def motor(t0,D,g=.05,f0=62,f1=78):
    t=tt(D);f=np.linspace(f0,f1,len(t));p=2*np.pi*np.cumsum(f)/SR;y=np.tanh(2.2*np.sin(p)+.9*np.sin(2*p))*(.7+.3*np.sin(p/2));b_,a_=butter(2,900/(SR/2));add(fx,t0,env(lfilter(b_,a_,y),.15,.3),g)
def klakson(f=440,D=.22):t=tt(D);return env(np.tanh(1.8*(np.sin(2*np.pi*f*t)+.8*np.sin(2*np.pi*f*1.26*t))),.01,.04)
def deg(t0,g=.42):add(fx,t0,duk(),g);add(fx,t0+.2,duk(),g*.6)
def detak(a,b_,hz,g=.36):
    t=a
    while t<b_-.2:deg(t,g);t+=1/hz
def peluit(D=.6):t=tt(D);return env(np.sin(2*np.pi*(2300+90*np.sign(np.sin(2*np.pi*26*t)))*t),.01,.08)
def sorak(t0,D,g=.12):x=noise(D,500,2600)*(1+.35*np.sin(2*np.pi*4.3*tt(D)[:int(D*SR)]));add(fx,t0,env(x,.35,.6),g)
def sirene(t0,D,g=.055):
    x=tt(D);fr=np.where((x*1.7)%1<.5,640,820);p=2*np.pi*np.cumsum(fr)/SR;add(fx,t0,env(np.sin(p)+.3*np.sin(2*p),.25,.5),g)
def gelembung(t0,D):
    t=0
    while t<D:add(fx,t0+t,P(500+300*((t*7)%1),.08),.07);t+=.27
# --- pembuka
add(fx,.25,slide(300,520,.6),.05);add(fx,2.05,stamp(),.32);add(fx,2.06,ding(2349,.4),.05);add(fx,3.05,stamp(),.32);S_([3.45,3.62,3.8],plop,.3);add(fx,4.55,stamp(),.32);air(4.7,1.3,.05,2500,8000)
for i in range(7):add(fx,6.1+i*.27,duk(),.28)
sorak(8.05,2.2,.05);add(fx,8.3,peluit(.35),.03);S_([10.35,10.5,10.65,10.8],klik,.25)
add(fx,13.35,whoosh(.7),.5)
for i in range(7):add(fx,14.1+i*.39,plop(),.24);add(fx,14.1+i*.39+.2,duk(),.2)
detak(16.95,19.1,2.2,.22);air(16.95,2.2,.08,200,900)
for i in range(14):add(fx,19.2+i*.13,P(520+i*40),.13)
add(fx,21.45,stamp(),.6);add(fx,21.5,buzz(.3),.08);add(fx,22.5,ding(1568,.9),.10);add(fx,22.6,ding(2093,.9),.08)
for i in range(20):add(fx,24.55+i*.062,P(420+i*22,.07),.15)
add(fx,27.5,turun(),.25);add(fx,28.3,ding(2093,.5),.09);add(fx,31.62,dun(),.24);detak(31.7,33.6,2.6,.3)
o_=4.55
add(fx,29.15+o_,whoosh(.45),.4)
for t,s in[(29.55,3),(29.8,7),(30.05,10),(30.35,15)]:add(mus,t+o_,pluck(N(s),.9,.5),.22);add(mus,t+o_,mar(N(s+12),.7),.16)
for s in(3,7,10,15):add(mus,30.95+o_,pluck(N(s),1.8,.45),.13)
add(mus,29.55+o_,pluck(N(-21),1.2),.35);add(mus,30.95+o_,pluck(N(-21),1.6),.4);add(mus,30.95+o_,kick(),.4)
for i in range(8):add(fx,30.2+o_+i*.06,ding(2093*2**(i*2/12),.35),.028)
# --- kenalan
add(fx,41.0,klik(),.5);add(fx,41.02,env(noise(.25,3000,9000),.005,.2),.2)
for i in range(14):add(fx,42.78+i*.085,P(420+30*i,.08),.2)
motor(44.95,1.95,.045);motor(46.9,.9,.09,110,60);add(fx,47.65,krek(.25),.12);add(fx,49.75,whoosh(.35),.3);add(fx,50.2,duk(),.4);S_([50.25,50.4],lambda:ding(1568,.3),.08)
detak(51.6,54.1,1.1,.3);motor(54.2,4.1,.05,70,84);S_([55,56.1,57.2],lambda:klakson(520,.1),.025)
S_([58.9,59.2],lambda:ding(2637,.25),.05);add(fx,60.0,slide(420,240,.5),.06);S_([64.0,64.45,64.9,65.35],duk,.25)
shim(66.7,1.6);S_([68.1,68.6,69.1],plop,.12);W_([70.1],.3,.5);add(fx,72.3,klik(),.25)
motor(74.95,2.7,.05);add(fx,78.35,slide(700,180,.35),.12);add(fx,78.7,duk(),.8);add(fx,78.7,env(noise(.8,120,900),.01,.6),.35);S_([79.2,79.45,79.8],lambda:klakson(),.05)
S_([80.5,81.0],lambda:perut(.5,58),.12);add(fx,81.6,turun(),.22);add(fx,82.75,dun(),.22);detak(82.6,84.6,3.2,.34)
S_([87.7,88.12,88.54],klik,.3);add(fx,89.95,whoosh(.3),.3);add(fx,90.4,peluit(.5),.05)
# --- tilang 1
S_([98.4],lambda:ding(1568,.8),.09);add(fx,98.6,ding(1976,.8),.08);sorak(100.5,3.7,.05)
add(fx,104.35,slide(700,200,.25),.10);add(fx,104.58,duk(),.7);add(fx,104.9,env(noise(.9,3000,9000),.05,.5),.05)
air(105.9,2.7,.16,150,700);S_([106.6,107.3,108.0],lambda:slide(180,120,.4),.06)
for i in range(3):
    t=108.6
    while t<110.7:
        if abs((t*7+i*1.4)%(2*np.pi)-np.pi)<.12:add(fx,t,duk(),.45);add(fx,t,krek(.12),.2)
        t+=.03
motor(110.75,1.3,.07,80,120);add(fx,111.0,slide(500,900,.6),.05);add(fx,112.8,boing(160),.22);S_([113.4,114.4],lambda:boing(220),.12);add(fx,113.65,boing(180),.18)
add(fx,115.1,slide(140,90,1.0),.10);air(115.0,3.0,.10,150,600);motor(118.0,4.0,.045);add(fx,119.15,boing(260),.25);add(fx,119.7,duk(),.45);add(fx,119.72,krek(.2),.2)
motor(122.0,1.0,.06,90,60);S_([122.95,123.1],lambda:ding(1568,.3),.08);add(fx,123.55,slide(260,520,.3),.08);add(fx,124.0,turun(),.18)
for i in range(6):add(fx,123.9+i*.25,env(noise(.12,200,500),.02,.05),.08)
add(fx,130.76,stamp(),.7);add(fx,130.76,ding(700,.5),.10)
for i in range(24):add(fx,132.35+i*.088,env(noise(.06,1500,7000),.005,.04),.14)
add(fx,136.4,slide(200,420,1.1),.07);add(fx,139.75,slide(200,640,1.4),.08);add(fx,141.2,stamp(),.35);add(fx,142.6,duk(),.35);add(fx,143.8,slide(800,250,.6),.08);add(fx,144.4,ding(2093,.5),.08);add(fx,145.95,plop(),.25);add(fx,147.0,duk(),.55);add(fx,147.0,slide(200,500,.35),.10);S_([148.7,149.0,149.3],klik,.35);add(fx,149.6,buzz(.3),.09)
# --- tilang 2
motor(157.3,1.5,.10,60,45);S_([157.7,158.1,158.5],lambda:beep(1000,.16),.05);add(fx,158.8,slide(120,260,.6),.09)
for i in range(8):add(fx,159.6+i*.13,plop(),.34)
air(160.75,6.3,.06,2200,6500)
S_([161.83,162.98,164.08,166.03],lambda:env(noise(.7,2000,7000),.01,.6),.16);S_([161.83,162.98,164.08,166.03],plop,.35);add(fx,166.1,boing(320),.2)
for i in range(11):add(fx,167.3+i*.38,plop(),.13)
add(fx,171.95,slide(90,170,.6),.14);add(fx,171.95,krek(.5),.18)
for i in range(9):add(fx,172.6+i*.36,boing(300+20*i),.07);add(fx,172.7+i*.36,plop(),.2)
for i in range(5):add(fx,175.8+i*.35,duk(),.3)
for i in range(4):add(fx,177.0+i*.63,env(noise(.3,2500,8000),.05,.15),.12)
for q in(179.9,180.35,180.8,181.25):add(fx,q,whoosh(.2),.2);add(fx,q+.24,plop(),.5)
add(fx,181.7,perut(.5,55),.16);add(fx,182.4,slide(700,150,.5),.10);add(fx,182.95,duk(),.9);add(fx,182.95,env(noise(.6,100,700),.01,.4),.3);S_([185.42,185.78],duk,.7)
add(fx,186.3,slide(110,190,1.3),.10);add(fx,187.7,krek(.2),.15);S_([190.2],lambda:P(500),.35)
for i in range(7):add(fx,193.75+i*.2,P(480+i*50),.34);add(fx,193.8+i*.2,klik(),.2)
S_([194.9,195.2,195.5],lambda:klakson(),.05)
add(fx,196.3,boing(150),.18);add(fx,196.9,ding(2637,.6),.07);add(fx,196.9,klik(),.35)
for i in range(26):add(fx,198.85+i*.065,klik(),.10)
for i in range(11):add(fx,202.08+i*.1,P(700+i*40),.2)
add(fx,205.3,whoosh(.4),.35);S_([206.05,206.8,207.65],stamp,.35)
# --- tilang 3
S_([215.0,216.0,217.0],klik,.10);air(214.8,3.4,.05,80,300)
air(218.3,4.2,.06,100,400)
for i in range(16):add(fx,223.0+i*.1,klik(),.26)
for i in range(6):add(fx,224.75+i*.13,ding(1760,.16),.09)
add(fx,226.2,slide(260,520,.7),.07);detak(225.7,228.2,1.9,.26)
for i in range(3):add(fx,228.6+i*1.25,env(noise(.8,150,500),.3,.4),.10)
add(fx,230.4,slide(520,230,1.3),.05)
for i in range(4):add(fx,232.4+i*.4,beep(4200,.05),.03);add(fx,232.48+i*.4,beep(4200,.05),.03)
motor(233.9,3.2,.10,70,86);S_([234.4,234.9,235.9,236.5],lambda:klakson(),.045)
for i in range(11):add(fx,237.5+i*.16,duk(),.28);add(fx,237.5+i*.16,env(noise(.06,1500,6000),.005,.04),.12)
for i in range(20):add(fx,241.3+i*.095,klik(),.14)
add(fx,243.2,ding(1175,.6),.10);detak(244.4,248.3,1.8,.28)
S_([248.6,249.2,249.8,250.4],lambda:slide(600,900,.28),.05);detak(248.5,250.8,2.2,.3);detak(250.85,252.4,3.4,.36)
motor(252.45,2.7,.13,90,120);S_([252.9,253.7,254.4],lambda:krek(.25),.16);add(fx,255.3,ding(1319,.6),.08);add(fx,257.3,turun(),.2)
# --- tilang 4
motor(264.3,2.2,.04,60,60);add(fx,270.15,duk(),.7);S_([270.65,271.15],duk,.35)
sorak(271.6,3.45,.13);add(fx,271.8,peluit(.7),.06);add(fx,273.3,duk(),.5);sorak(274.1,1.4,.16)
S_([275.6,276.2,276.8],lambda:env(noise(.18,2500,7000),.01,.08),.10);add(fx,278.0,slide(200,320,.5),.06);add(fx,280.1,slide(200,760,1.6),.09);add(fx,281.55,stamp(),.4)
add(fx,283.5,slide(200,320,.4),.06);add(fx,285.0,turun(),.12)
sorak(285.95,1.1,.06);add(fx,286.6,peluit(.35),.07);sorak(287.0,1.8,.10);add(fx,287.05,slide(300,700,.5),.08)
for i in range(12):add(fx,288.95+i*.14,env(np.sign(np.sin(2*np.pi*(180+40*(i%3))*tt(.08)))*1.0,.003,.05),.05);add(fx,288.95+i*.14,slide(900,1700,.09),.05)
detak(290.7,293.1,3.6,.36);add(fx,291.7,slide(260,900,.7),.09)
for i in range(20):add(fx,293.4+i*.088,krek(.07),.05+.012*i)
add(fx,295.15,duk(),1.0);add(fx,295.15,env(noise(1.1,80,1500),.005,.9),.5);add(fx,295.16,stamp(),.6)
for i in range(5):add(fx,295.75+i*.13,duk(),.3)
S_([296.5,296.9,297.3],lambda:slide(700,1000,.3),.06)
for i in range(16):add(fx,297.4+i*.12,plop(),.12)
for i in range(34):add(fx,300.98+i*.066,duk(),.22)
motor(303.9,1.2,.09,86,60);add(fx,304.95,krek(.3),.2);S_([305.9,306.2,306.55,306.9,307.1],lambda:klakson(),.05)
sorak(307.7,2.8,.05);add(fx,311.3,slide(760,300,.7),.08);add(fx,315.5,slide(300,340,.8),.03);add(fx,316.35,plop(),.4)
for i in range(8):add(fx,316.45+i*.1,krek(.12),.22);add(fx,316.75+i*.08,duk(),.3)
# --- tilang 5
for q in(323.75,324.5,324.7,325.25):add(fx,q,klakson(440 if q<324 else 523),.06)
S_([327.2,328.1],lambda:perut(.6,55),.15);add(fx,329.4,ding(2637,.7),.10);add(fx,330.4,ding(2093,.5),.09)
add(fx,332.8,slide(800,180,.35),.10);add(fx,333.1,duk(),1.0);add(fx,333.1,env(noise(.5,90,700),.01,.3),.35)
detak(335.0,340.6,1.9,.26)
for i in range(10):add(fx,343.25+i*.13,env(noise(.11,1800,6500),.01,.03),.22)
add(fx,344.7,dun(),.2)
for i in range(28):add(fx,347.7+i*.057,klik(),.12)
for i in range(25):add(fx,353.3+i*.04,klik(),.12)
S_([355.6,356.1,356.65,357.15],lambda:env(noise(.3,1800,6500),.03,.1),.12);S_([356.0,357.0],lambda:klakson(),.04);air(357.5,1.8,.10,3000,9000)
for i in range(12):add(fx,360.2+i*.29,klik(),.22)
detak(359.4,364.2,1.0,.22)
# --- paling cepat
S_([364.6,364.75,364.9,365.05,365.2],klik,.2)
t=370.7
while t<373.4:add(fx,t,klik(),.28);t+=.22
for i in range(8):add(fx,374.9+i*.1,P(460+40*i),.2)
air(376.4,9.8,.06,120,700);S_([383.65],lambda:ding(880,.9),.05)
for i in range(26):add(fx,387.0+i*.085,plop(),.08)
motor(391.25,2.9,.045);add(fx,395.75,krek(.3),.4);add(fx,395.78,duk(),.5)
for i in range(13):add(fx,395.95+i*.09,plop(),.22)
sorak(397.7,1.9,.12);add(fx,397.8,peluit(.35),.05);sirene(399.65,1.6,.06)
for i in range(51):add(fx,402.28+i*.085,env(noise(.05,1200,5000),.004,.03),.10)
add(fx,405.05,stamp(),.4);add(fx,405.1,ding(2093,.8),.08)
# --- bisa balik
t=412.3
while t<417:add(fx,t,beep(940,.08),.035);t+=.95
add(fx,417.1,slide(180,320,1.7),.05);add(fx,419.35,slide(200,700,.8),.08);add(fx,419.4,krek(.5),.22);add(fx,420.1,ding(1568,.9),.11);motor(420.15,1.0,.06)
for i in range(9):add(fx,423.3+i*.33,P(900+60*(i%3),.06),.07)
S_([426.65,426.95],plop,.4);gelembung(429.4,8.5);S_([430.2,431.4],lambda:slide(200,360,.4),.06)
add(fx,433.2,whoosh(.35),.5);add(fx,433.5,ding(2637,.4),.10);add(fx,435.2,slide(260,780,1.6),.08);add(fx,437.12,ding(1568,.9),.10)
t=440.4
while t<442.9:add(fx,t,klik(),.3);t+=.16
t=444.6
while t<447.5:add(fx,t,klik(),.2);t+=.35
S_([448.27,448.59,448.91],lambda:beep(1209,.12),.09);add(fx,449.0,buzz(.18),.05);sirene(449.2,1.95,.06);add(fx,451.5,slide(500,200,.35),.07);add(fx,451.85,stamp(),.4)
# --- penutup
W_([456.0],.4,.6)
for q in[457.0,459.45,461.1,462.65,466.55]:add(fx,q,P(560),.2)
add(fx,464.3,ding(1568,.7),.11);S_([463.4,464.0,464.65,465.3],duk,.2)
for i in range(26):add(fx,469.8+i*.06,P(700+15*i,.05),.08)
for i in range(10):add(fx,472.95+i*.09,P(420+30*i),.16)
for i in range(9):add(fx,473.95+i*.13,ding(1175*2**([0,2,4,5,7,9,11,12,14][i]/12),.4),.06)
add(fx,477.9,slide(200,560,.5),.07);add(fx,479.4,slide(560,280,1.8),.07);add(fx,481.4,ding(1568,.8),.10)
S_([484.05,484.8,485.5],lambda:ding(1319,.6),.10);detak(486.3,489.1,1.3,.3);W_([491.1],.45,.6);motor(492.8,3.0,.05)
motor(496.9,.7,.12,120,60);S_([497.4,497.58,497.8,498.1,498.3,498.6],lambda:klakson(),.09);add(fx,497.5,krek(.25),.14);add(fx,500.1,ding(2093,.8),.08)

mus=mus[:n];fx=fx[:n];mus*=np.minimum(1,np.arange(n)/SR/.1);mus[-int(2.5*SR):]*=np.linspace(1,0,int(2.5*SR))
sf.write('music.wav',(mus*.75).astype(np.float32),SR);sf.write('fx.wav',np.clip(fx,-1,1).astype(np.float32),SR)
subprocess.run(['ffmpeg','-v','error','-y','-i','vo.wav','-i','music.wav','-i','fx.wav','-filter_complex','[0:a]asplit=3[v][k][k2];[1:a]volume=0.62[m];[m][k]sidechaincompress=threshold=0.03:ratio=5:attack=12:release=300[md];[2:a]volume=0.8[f0];[f0][k2]sidechaincompress=threshold=0.05:ratio=3:attack=5:release=180[f];[v]volume=1.25[v1];[v1][md][f]amix=inputs=3:normalize=0,highpass=f=50,acompressor=threshold=-13dB:ratio=2.5:attack=12:release=200,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo[a]','-map','[a]','-c:a','pcm_s16le','mix.wav'],check=True)
r=lambda f,a,b:20*np.log10(np.sqrt((sf.read(f)[0][int(a*SR):int(b*SR)]**2).mean())+1e-9)
print('vo',round(r('vo.wav',.4,8.5),1),'musik',round(r('music.wav',.4,8.5),1),'fx',round(r('fx.wav',12,16),1))
