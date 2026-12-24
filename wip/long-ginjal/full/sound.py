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
KT=[95.45,176.2,222.35,282.85,333.3]
ceria(0,11.2);ceria(12.0,24.35,.95);drone(24.5,29.15);ngendap(33.95,37.0);ceria(37.2,73.1)
ngendap(73.2,87.9);ceria(88.0,95.2,1,0,1)
ceria(100.8,116.2,1,2,1);ngendap(116.3,131.8,1,2);ceria(131.9,146.2,1,2,2);ngendap(146.3,165.2,1.05,2);ceria(165.35,176.0,1,2,1)
ceria(181.56,201.3,1,-2,3);ngendap(201.4,215.4,1,-2);drone(215.5,220.0)
ceria(227.7,245.0,1,3,2);ngendap(245.05,261.2,1,3);ceria(261.35,278.4,1,3,0);ngendap(278.5,282.6,1,3)
ceria(288.2,300,1,-3,1);drone(300.1,305);ngendap(305.05,328.9,1,-3);ceria(329.0,333.1,1,-3,2)
ceria(338.7,355.6,1,0,3);ngendap(355.7,362.4,1,0);ceria(362.5,372.2,.9,0,2)
PAD=lambda a,b_,g,*r:pad(a,b_,g*.62,*r)
PAD(375.3,425.4,1.0);PAD(425.6,443.7,.95,3,HARAP);PAD(443.75,479.2,1.0,3,HARAP);ceria(449.9,460.7,.55,0,1)
ceria(479.4,503.2,1,2,0);PAD(503.3,509.9,1.0);ceria(510.05,516.5,1,2,1);ceria(517.0,T+.5,1,2,2)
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
# teks: bunyi otomatis
import json as J
EV,SHT,WP=J.load(open('ev.json'));last={}
for t,k,s_ in EV:
    if t<45.3:continue
    if t-last.get(k+s_[-6:],-9)<.4 or t-last.get('x',-9)<.09:continue
    last[k+s_[-6:]]=t;last['x']=t
    if k=='stempel':add(fx,t,stamp(),.55)
    elif k=='silang':add(fx,t,whoosh(.16),.34);add(fx,t+.14,whoosh(.16),.34);add(fx,t+.26,klik(),.25)
    elif k=='kotak':add(fx,t,P(520,.12),.26);add(fx,t+.1,ding(1175,.6),.05)
    elif k=='balon':add(fx,t,P(880,.09),.26)
    else:add(fx,t,P(380,.13),.24)
W_(WP,.32,.5)
for a in(15.75,20.17,33.3,41.2):add(fx,a,whoosh(.5),.32)
# --- A
air(41.6,3.5,.10,200,900);W_([48.4],.25)
air(48.5,8.7,.07,300,2200)
for i in range(16):add(fx,49.2+i*.5,plop(),.10)
air(54.4,2.4,.13,500,3000);add(fx,56.45,ding(1568,.9),.10)
for i in range(7):add(fx,57.75+i*.42,duk(),.34);add(fx,57.75+i*.42,plop(),.22)
S_([63.4,63.85],lambda:ding(1976,.4),.08);add(fx,66.2,slide(700,380,1.0),.07);S_([66.4,66.8,67.2],klik,.15)
for i in range(9):add(fx,69.75+i*.11,P(480+i*45),.2)
add(fx,69.7,buzz(.3),.10);add(fx,72.35,turun(),.22)
for i in range(10):add(fx,77.97+i*.16,P(620+i*30),.17)
add(fx,81.35,whoosh(.4),.4);add(fx,81.75,stamp(),.5);add(fx,82.1,dun(),.16)
add(fx,83.45,slide(600,180,.4),.10);add(fx,83.86,duk(),.6);W_([84.55]);add(fx,85.35,duk(),.25)
for i in range(5):add(fx,86.65+i*.17,duk(),.5)
dunn(89.3,.2);add(fx,93.02,klik(),.4)
# --- B
add(fx,102.3,ding(1319,.6),.08);add(fx,103.85,boing(180),.16)
for i in range(12):add(fx,105.65+i*.14,ding(1200+90*(i%5),.18),.06)
S_([106.2,106.7,107.2],plop,.25)
for i in range(4):add(fx,107.85+i*.25,ding(2349,.3),.07);add(fx,111.32+i*.3,P(500+i*70),.22)
add(fx,113.45,env(noise(2.6,2500,9000),.1,.4),.13)
for i in range(26):add(fx,116.65+i*.11,klik(),.13)
S_([118.55,118.75,118.95,119.15,119.35],lambda:beep(1050,.1),.10)
for i in range(6):add(fx,120.1+i*.65,plop(),.28);add(fx,120.35+i*.65,slide(160,320,.2),.09)
for i in range(6):add(fx,124.3+i*.48,krek(.16),.12)
add(fx,127.18,rip(.6),.42);add(fx,127.2,duk(),.5)
for i in range(6):add(fx,128.5+i*.42,P(760),.2);add(fx,128.5+i*.42+2.7,plop(),.24)
W_([133.35,133.85,134.35],.24,.3);add(fx,133.75,env(noise(2.1,3000,9000)*(1+np.sin(2*np.pi*9*tt(2.1)))[:int(2.1*SR)],.05,.2),.12)
add(fx,136.5,env(noise(2.0,250,1200),.05,.2),.12);add(fx,137.2,plop(),.3)
for i in range(9):add(fx,138.05+i*.055,krek(.09),.22)
add(fx,139.6,slide(300,1100,1.2),.10);S_([140.8,141.0,141.2],lambda:beep(988,.09),.09)
for i in range(3):add(fx,144.4+i*.3,boing(330+60*i),.12)
for i in range(8):add(fx,147.4+i*.2,slide(500+60*(i%2),720,.13),.08)
add(fx,148.2,stamp(),.4);air(148.2,3.1,.30,180,2600);add(fx,148.45,boing(260),.25);W_([148.5],.35)
S_([152.0,152.5,153.0],lambda:krek(.2),.14);add(fx,153.5,turun(),.13)
air(155.7,9.6,.16,120,700)
for i in range(9):add(fx,156+i*1.05,duk(),.16)
for i,s_ in enumerate((3,7,10,15)):add(fx,165.5+i*.13,mar(N(s_+12),.6),.22)
add(fx,173.55,slide(260,520,.25),.10);W_([173.75],.5);add(fx,174.95,duk(),.55);add(fx,174.97,krek(.3),.3)
# --- C1
add(fx,184.0,krek(.3),.22);shim(184.1,1.5);S_([188.3],lambda:ding(1319,.6),.07);W_([189.3],.25)
for i in range(40):add(fx,192.9+i*.12,ding(1700+200*(i%4),.09),.035)
for i in range(7):add(fx,193.42+i*.42,klik(),.28)
S_([198.05,198.95,199.55],perut,.15);add(fx,200.2,env(noise(.5,2500,8000)*(np.sin(2*np.pi*14*tt(.5))>0)[:int(.5*SR)],.02,.1),.2)
S_([202.0,202.9,203.8],lambda:plop(),.2);add(fx,206.2,stamp(),.45);add(fx,206.35,krek(.6),.2);W_([206.4],.45,.6);air(206.6,2.9,.24,180,2200)
W_([209.55],.3);add(fx,210.45,stamp(),.7);add(fx,210.45,duk(),.6);air(209.5,1.6,.12,200,1500);S_([211.4,211.6],lambda:beep(1500,.05),.05)
for i in range(6):add(fx,212.7+i*.45,slide(900,1150,.12),.05)
t=215.5
while t<217.7:add(fx,t,klik(),.3);t+=.5
while t<219.9:add(fx,t,klik(),.26);t+=.14
for i in range(14):add(fx,217.8+i*.09,ding(1760,.18),.07)
for i in range(5):add(fx,220.3+i*.42,beep(4200,.05),.03);add(fx,220.38+i*.42,beep(4200,.05),.03)
# --- C2
shim(231.0,1.4)
for i in range(6):W_([231.3+i*.6],.10,.25)
add(fx,234.35,ding(1568,1),.12);k=0
for i in range(39):add(fx,237.1+2.4*(i/39),klik(),.2)
add(fx,239.55,stamp(),.4);add(fx,242.0,P(300,.12),.45)
for i in range(3):add(fx,242.3+i*.32,boing(280+50*i),.14);add(fx,242.8+i*.32,duk(),.25)
dunn(247.4,.16);W_([249.4],.3,.9);add(fx,251.42,P(900,.12),.35);add(fx,251.5,duk(),.35);W_([253.6],.35,.5);add(fx,254.5,turun(),.25)
air(255.4,4,.08,2500,8000);dunn(257.6,.14);dunn(259.5,.24)
for i in range(7):add(fx,261.6+i*.55+.1*(i%3),slide(2600+300*(i%3),3400,.09),.035);add(fx,261.75+i*.55,slide(3300,2700,.08),.03)
add(fx,264.4,ding(1319,.8),.10)
for i in range(7):add(fx,267.97+i*.14,ding(1976+60*i,.3),.07)
add(fx,269.35,perut(.8,48),.12)
for i in range(34):add(fx,270.55+i*.055,ding(2600+400*hash_(i),.3) if False else ding(2600+(i*137%900),.3),.035)
add(fx,271.2,krek(.8),.16);dunn(275.9,.14);dunn(278.6,.10);add(fx,280.95,P(1100,.1),.4);add(fx,281.0,ding(2800,.5),.08)
# --- D
S_([288.3,290.4],lambda:ding(420,.7),.10);add(fx,293.0,slide(420,190,1.0),.05);add(fx,295.65,ding(330,.9),.18);add(fx,295.7,duk(),.4)
S_([296.3,296.7],lambda:krek(.25),.2);add(fx,297.25,turun(),.12);S_([299.0,299.4],lambda:ding(900,.15),.05)
for i in range(4):add(fx,300.4+i*.38,krek(.12),.12)
for i in range(9):add(fx,301.95+i*.13,klik(),.4);add(fx,301.95+i*.13,boing(150+25*i),.16)
air(302.2,2.6,.14,150,900)
for i in range(5):add(fx,305.08+i*.1,P(400+i*40),.22)
add(fx,309.7,slide(900,160,1.0),.14);add(fx,310.75,duk(),.7);add(fx,310.75,env(noise(.7,120,900),.01,.5),.3);add(fx,310.76,stamp(),.5)
for i in range(5):add(fx,313.55+i*.14,duk(),.5)
S_([317.35,319.25,320.5],stamp,.4);S_([317.35,319.25,320.5],lambda:beep(660,.25),.06)
x=tt(2.9);fr=np.where((x*1.7)%1<.5,640,820);add(fx,326.05,env(np.sin(2*np.pi*np.cumsum(fr)/SR)+.3*np.sin(4*np.pi*np.cumsum(fr)/SR),.3,.8),.055);air(326.05,2.2,.12,80,500);add(fx,328.1,krek(.2),.15)
add(fx,330.0,ding(1319,.7),.10);add(fx,330.15,ding(1760,.9),.10)
air(340.4,1.2,.12,60,350);air(341.0,2.7,.24,60,900);W_([341.35],.4,.8)
for i in range(9):add(fx,343.8+i*.62,beep(1300+200*(i%3),.06),.035)
add(fx,350.0,slide(300,900,1.2),.05)
for i in range(4):add(fx,353.0+i*.3,duk(),.25);add(fx,353.02+i*.3,P(340),.2)
for i in range(22):add(fx,355.8+i*.2,slide(1900-(i%4)*200,700,.1),.045)
dunn(361.0,.2);air(362.5,12.4,.09,200,800);S_([363.0,364.1],lambda:env(noise(.3,300,1500),.05,.2),.12)
for i in range(3):add(fx,366.3+i*.9,beep(950,.09),.05)
add(fx,372.35,turun(),.26)
# --- E
W_([380.95,382.09,382.6,382.85],.3,.5);add(fx,383.95,klik(),.5);add(fx,383.95,duk(),.3);S_([386.1],lambda:slide(300,240,.5),.05)
for i in range(3):add(fx,388.1+i*1.0,env(noise(.5,3000,9000),.05,.4),.05)
for i in range(3):add(fx,403+i*1.9,beep(880,.1),.05)
S_([409.6,409.9],duk,.4)
for i in range(12):add(fx,415.3+i*.17,duk(),.38);add(fx,415.3+i*.17,mar(N(-9+i*2),.25),.10)
S_([421.6,421.75,423.95],lambda:buzz(.18),.12);add(fx,421.95,klik(),.3);add(fx,422.0,duk(),.35)
add(fx,432.4,slide(300,760,.9),.07);add(fx,433.5,ding(1568,.9),.10);W_([441.0],.3)
air(446.9,.8,.22,60,400);add(fx,447.62,P(240,.2),.5);add(fx,447.65,krek(.4),.3)
for i in range(16):add(fx,450.4+i*.3,plop(),.13)
S_([455.8,457.2],lambda:slide(200,520,.9),.05);add(fx,458.1,duk(),.3);add(fx,459.0,ding(1760,.9),.12);S_([462.97,464.02],stamp,.4)
for i in range(8):add(fx,465.6+i*1.02,beep(940,.08),.04)
air(465.4,8.3,.06,90,400);W_([474.1],.35);add(fx,474.7,klik(),.3);add(fx,476.6,ding(2093,1),.13);add(fx,476.7,ding(2637,1),.10)
# --- F
W_([482.3],.4,.6);W_([483.5],.3)
for q in(483.55,486.0,487.85,489.95,492.6,495.2):add(fx,q,P(560),.2)
S_([500.75,501.35,502.0],lambda:ding(1319,.6),.10);S_([508.2,508.35,508.5],lambda:buzz(.12),.14);add(fx,508.6,slide(500,60,1.1),.2);add(fx,508.95,stamp(),.4)
add(fx,510.05,ding(1568,.8),.10);add(fx,510.1,buzz(.2),.08);S_([513.0],lambda:ding(1976,.4),.07);add(fx,515.05,boing(300),.2);add(fx,517.0,turun(),.32)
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

add(fx,33.75,klik(),.35);add(fx,33.95,klik(),.4);add(fx,35.1,whoosh(.35),.25)
for i in range(6):add(fx,38.2+i*.13,P(480+i*60),.28)
add(fx,39.2,whoosh(.35),.25)
for i in range(6):add(fx,39.45+i*.1,P(560+i*60),.22)
add(fx,40.45,buzz(),.12);add(fx,40.67,buzz(),.12);add(fx,40.95,ding(1568,.7),.09)
add(fx,42.05,whoosh(.45),.42);add(fx,42.57,P(500),.32);add(fx,42.75,P(600),.32)
mus=mus[:n];fx=fx[:n];mus*=np.minimum(1,np.arange(n)/SR/.1);mus[-int(2.5*SR):]*=np.linspace(1,0,int(2.5*SR))
sf.write('music.wav',(mus*.75).astype(np.float32),SR);sf.write('fx.wav',np.clip(fx,-1,1).astype(np.float32),SR)
subprocess.run(['ffmpeg','-v','error','-y','-i','vo.wav','-i','music.wav','-i','fx.wav','-filter_complex','[0:a]asplit=3[v][k][k2];[1:a]volume=0.62[m];[m][k]sidechaincompress=threshold=0.03:ratio=5:attack=12:release=300[md];[2:a]volume=0.8[f0];[f0][k2]sidechaincompress=threshold=0.05:ratio=3:attack=5:release=180[f];[v]volume=1.25[v1];[v1][md][f]amix=inputs=3:normalize=0,highpass=f=50,acompressor=threshold=-13dB:ratio=2.5:attack=12:release=200,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo[a]','-map','[a]','-c:a','pcm_s16le','mix.wav'],check=True)
r=lambda f,a,b:20*np.log10(np.sqrt((sf.read(f)[0][int(a*SR):int(b*SR)]**2).mean())+1e-9)
print('vo',round(r('vo.wav',.4,8.5),1),'musik',round(r('music.wav',.4,8.5),1),'fx',round(r('fx.wav',12,16),1))
