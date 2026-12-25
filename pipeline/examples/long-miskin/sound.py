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

import re as _re,json as J
TT=d['T']
def w(k,q,i=0):return [x[1] for x in TT[k]['w'] if _re.sub(r'[^a-z0-9-]','',x[0].lower()).startswith(q)][i]
t_=lambda k:TT[k]['t'];e_=lambda k:TT[k]['e']
LG0=e_('A5')+.35;LG1=t_('A6')-.15
KT=[e_('A13')+.35,e_('B6')+.35,e_('B12')+.35,e_('C6')+.35,e_('C14')+.35];KE=[t_(k)-.1 for k in('B1','B7','C1','C7','D1')]
PAD=lambda a,b_,g,*r:pad(a,b_,g*.62,*r)
ceria(0,w('A1','tanggal',3)+1.6);ngendap(w('A1','tanggal',3)+1.7,t_('A3')-.2,.95);ngendap(t_('A3'),t_('A5')-.2,1,2);ceria(t_('A5')-.1,w('A5','tapi')-.2,.95,0,1);ngendap(w('A5','tapi')-.1,w('A5','jadi',1)-.2);drone(w('A5','jadi',1)-.1,LG0)
ngendap(LG1,t_('A7')-.2);ceria(t_('A7')-.1,t_('A8')-.2,1,0,2);ceria(t_('A8')-.1,t_('A9')-.2,.95,0,1);ceria(t_('A9')-.1,w('A9','kalau')-.2,1,0,0);ngendap(w('A9','kalau')-.1,t_('A10')-.2);ngendap(t_('A10')-.1,t_('A11')-.2,1,-2);PAD(t_('A11')-.1,w('A12','yang',1)-.2,1.0);ceria(w('A12','yang',1)-.1,KT[0]-.1,.95,0,3)
ceria(KE[0],t_('B3')-.2,1,2,1);ngendap(t_('B3')-.1,w('B3','tapi')-.2,1,2);ngendap(w('B3','tapi')-.1,t_('B5')-.2,1.1,4);ceria(t_('B5')-.1,t_('B6')-.2,.9,2,3);ceria(t_('B6')-.1,KT[1]-.1,1,2,2)
ngendap(KE[1],t_('B8')-.2,1,-2);ceria(t_('B8')-.1,t_('B10')-.2,1,-2,3);ngendap(t_('B10')-.1,t_('B11')-.2,1,-2);ngendap(t_('B11')-.1,t_('B12')-.2,1.1,0);ceria(t_('B12')-.1,KT[2]-.1,1,-2,0)
ceria(KE[2],t_('C3')-.2,1,3,0);ceria(t_('C3')-.1,t_('C4')-.2,1,3,1);ngendap(t_('C4')-.1,w('C5','yang',1)-.2,1,3);drone(w('C5','yang',1)-.1,w('C5','adanya')-.2);ceria(w('C5','adanya')-.1,KT[3]-.1,1,3,2)
ceria(KE[3],t_('C9')-.2,1,-3,1);ngendap(t_('C9')-.1,t_('C10')-.2,1.05,-3);drone(t_('C10')-.1,t_('C11')-.2);ngendap(t_('C11')-.1,t_('C12')-.2,1,-1);ceria(t_('C12')-.1,t_('C13')-.2,1,-3,3);ngendap(t_('C13')-.1,t_('C14')-.2,1,-3);ceria(t_('C14')-.1,KT[4]-.1,1,-3,2)
ngendap(KE[4],t_('D2')-.2);ngendap(t_('D2')-.1,t_('D3')-.2,1.1,2);ceria(t_('D3')-.1,w('D3','kalau',1)-.2,.9,0,2);ngendap(w('D3','kalau',1)-.1,t_('D4')-.2,.95);ngendap(t_('D4')-.1,t_('D5')-.35,1,-2);ceria(t_('D5')-.1,t_('D6')-.2,.95,0,3)
ngendap(t_('D6')-.1,t_('D7')-.2,1.15,2);PAD(t_('D7')-.1,t_('D8')-.2,1.0);PAD(t_('D8')-.1,t_('D9')-.2,1.0,-2);PAD(t_('D9')-.1,t_('E1')-.4,1.0)
PAD(t_('E1')-.2,t_('E2')-.2,.95,3,HARAP);ceria(t_('E2')-.1,t_('E3')-.2,.85,3,1);ceria(t_('E3')-.1,t_('E4')-.2,.9,3,0);PAD(t_('E4')-.1,t_('E7')-.35,1.0,3,HARAP)
ceria(t_('E7')-.2,t_('E9')-.2,1,2,0);ceria(t_('E9')-.1,t_('E10')-.2,.95,2,1);ngendap(t_('E10')-.1,t_('E11')-.2,1,2);ceria(t_('E11')-.05,T+.5,1,2,2)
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
def bor(t0,D=.85,g=.13):
    t=tt(D);f=np.concatenate([np.linspace(60,165,int(len(t)*.25)),np.full(len(t)-int(len(t)*.25),165)]);p=2*np.pi*np.cumsum(f)/SR;y=np.tanh(2.5*np.sin(p)+1.2*np.sin(3*p)+.5*np.sin(7*p));b_,a_=butter(2,2600/(SR/2));y=lfilter(b_,a_,y)+.35*noise(D,1500,6000)[:len(t)];add(fx,t0,env(y,.03,.08),g)
def tetes(t,g=.3):x=tt(.13);add(fx,t,np.sin(2*np.pi*(700+900*np.exp(-x*40))*x)*np.exp(-x*34),g)
def curah(t0,D,g=.10):air(t0,D,g,500,5200);air(t0,D,g*.8,160,700)
def koin(t,g=.08,f=2349):add(fx,t,ding(f,.5),g);add(fx,t+.045,ding(f*1.335,.45),g*.8)
def cetak(t0):
    add(fx,t0+.05,whoosh(.4),.3);bor(t0+.5);add(fx,t0+1.42,plop(),.55);curah(t0+1.42,1.7,.13)
    add(fx,t0+1.62,whoosh(.35),.35);add(fx,t0+2.02,stamp(),.45)
    for i in range(5):add(fx,t0+2.1+i*.42,krek(.10),.10*(1-i*.17))
def shim(t0,D=1.2):
    for i in range(int(D/.06)):add(fx,t0+i*.06,ding(1568*2**([0,4,7,12,16,19][i%6]/12),.5),.028)
def dunn(t0,g=.2):add(fx,t0,dun(),g)
S_=lambda ts,f,g:[add(fx,t,f(),g) for t in ts]
W_=lambda ts,g=.32,D=.45:[add(fx,t,whoosh(D),g) for t in ts]
for q in KT:cetak(q)
import json as J
EV,SHT,WP=J.load(open('ev.json'));last={}
for t,k,s_ in EV:
    if LG0<t<LG1:continue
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

rr=lambda a,n_,s_:[a+i*s_ for i in range(n_)]
gem=lambda t,g=.12,n_=16:[add(fx,t+i*.05,env(noise(.05,1800,7000),.004,.03),g) for i in range(n_)]   # butir gula/nasi jatuh
langkah=lambda a,b_,g=.12,s_=.27:[add(fx,q,plop(),g) for q in np.arange(a,b_,s_)]
kunciS=lambda t,g=.2:(add(fx,t,klik(),g*1.6),add(fx,t+.12,krek(.12),g*.7),add(fx,t+.26,klik(),g*1.8),add(fx,t+.28,ding(2349,.5),g*.45))
koi_=lambda:ding(2349,.3)
def motor_():t=tt(.22);return np.tanh(2*np.sin(2*np.pi*58*t))*(.6+.4*np.sin(2*np.pi*17*t))*np.exp(-t*7)
# --- pembuka
q=w('A1','gajian');add(fx,q-.05,ding(1568,.9),.10);[koin(q+i*.09,.05,2093*2**([0,2,4,7][i%4]/12)) for i in range(14)];sorak(q,.8,.06)
q=w('A1','checkout');add(fx,q,klik(),.5);add(fx,q+.03,ding(1175,.6),.09);S_([q+.35+i*.055 for i in range(11)],duk,.34)
S_([w('A1','nongkrong')+i*.2 for i in range(3)],lambda:ding(2637,.3),.05);sorak(w('A1','tanggal',2)+.1,1.8,.05)
q=w('A1','mi');add(fx,q-.2,slide(420,200,.3),.07);add(fx,q+.32,stamp(),.5);add(fx,q+.35,boing(150),.13)
S_([w('A2','masih')-.1+i*.042 for i in range(26)],klik,.13);add(fx,w('A2','hampir'),turun(),.18)
W_([w('A3','ada')-.2],.35,.9);[tetes(q) for q in np.arange(w('A3','airnya'),w('A5','cara')-.2,.62)];add(fx,w('A4','dompetmu'),dun(),.2)
sorak(t_('A5'),2.2,.06);S_([w('A5','ada'),w('A5','bukunya'),w('A5','webinarnya')],lambda:P(560),.28);S_([w('A5','ada')+.1,w('A5','bukunya')+.1,w('A5','webinarnya')+.1],lambda:ding(2093,.5),.06)
add(fx,w('A5','tapi'),turun(),.25);add(fx,w('A5','jatuh'),dun(),.24);curah(w('A5','jatuh'),LG0-w('A5','jatuh'),.16)
o_=LG0-29.6
add(fx,29.15+o_,whoosh(.45),.4)
for t,s in[(29.55,3),(29.8,7),(30.05,10),(30.35,15)]:add(mus,t+o_,pluck(N(s),.9,.5),.22);add(mus,t+o_,mar(N(s+12),.7),.16)
for s in(3,7,10,15):add(mus,30.95+o_,pluck(N(s),1.8,.45),.13)
add(mus,29.55+o_,pluck(N(-21),1.2),.35);add(mus,30.95+o_,pluck(N(-21),1.6),.4);add(mus,30.95+o_,kick(),.4)
for i in range(8):add(fx,30.2+o_+i*.06,ding(2093*2**(i*2/12),.35),.028)
# --- kenalan
add(fx,LG1+.2,klik(),.5);add(fx,w('A6','korban'),boing(180),.15);W_([w('A7','bayangin')-.1],.35,.6);gelembung(w('A7','uang'),1.4);koin(w('A7','airnya'),.09)
q=w('A7','gaji')-.1;curah(q,w('A7','cuma')-q,.15);[koin(q+i*.16,.035) for i in range(12)];add(fx,w('A7','cuma')+.2,krek(.4),.2);add(fx,w('A7','cuma')+.6,klik(),.5)
W_([t_('A8')-.1],.3,.7)
for k in('makan','tempat','listrik','sekolah'):add(fx,w('A8',k)-.05,krek(.12),.2);add(fx,w('A8',k),P(520),.22)
curah(w('A8','makan'),t_('A9')-w('A8','makan'),.07);curah(t_('A9')-.1,w('A9','tandonnya')-t_('A9'),.13);add(fx,w('A9','aman'),ding(1568,.9),.11)
add(fx,w('A9','kalau'),slide(520,170,1.8),.08);curah(w('A9','kalau'),1.6,.07);[tetes(q,.22) for q in np.arange(w('A9','nunggu'),t_('A10'),.5)]
add(fx,t_('A10')+.2,turun(),.13);add(fx,w('A10','tahun')+.35,stamp(),.4);[koin(w('A10','sekitar')-.1+i*.03,.028,1760*2**((i%12)/12)) for i in range(30)]
add(fx,w('A10','harian'),whoosh(.5),.35);koin(w('A10','harian')+.45,.12,1568);S_([w('A10','makan'),w('A10','tempat'),w('A10','semuanya')],lambda:P(480),.28)
add(fx,w('A11','dua'),dun(),.12);add(fx,w('A12','aman'),ding(1568,.8),.10)
bor(w('A13','kita'),1.3,.07);add(fx,w('A13','kita'),boing(240),.13)
# --- gengsi
curah(KE[0],w('B1','belinya')-KE[0],.10);S_([w('B1','belinya')+.2+i*.06 for i in range(11)],duk,.26);sorak(w('B1','tapi'),1.6,.12);[add(fx,q,klik(),.13) for q in np.arange(w('B1','tapi'),t_('B2')-.1,.125)]
add(fx,w('B2','hp')+.05,whoosh(.4),.35);shim(w('B2','baru'),.5);add(fx,w('B2','retak'),krek(.3),.32);add(fx,w('B2','kopi'),plop(),.4);gelembung(w('B2','diminum'),.35);S_([w('B2','difoto')-.15+i*.055 for i in range(12)],klik,.42)
S_([w('B3','dan')+.25+i*.26 for i in range(5)],lambda:P(620),.26);W_([w('B3','di')],.3,.7);q=w('B3','menang')-.2;[add(fx,q+i*.07,ding(1568*2**([0,4,7,12][i%4]/12),.4),.05) for i in range(12)];sorak(q,1.4,.12);add(fx,w('B3','tetangganya'),boing(170),.18)
[koin(w('B4','makin')+i*.045,.028,1568*2**((i%16)/12)) for i in range(44)];S_([w('B4','banyak')+i*.28+.12 for i in range(4)],stamp,.42)
S_([t_('B5')+.35*i+.3 for i in range(4)],klik,.35);S_([w('B5',k) for k in('rumah','mobil','motor')],lambda:P(480),.3);S_([w('B5',k)+.1 for k in('rumah','mobil','motor')],lambda:ding(2093,.5),.06)
S_(rr(w('B5','uang'),4,.16),lambda:koi_(),.10);add(fx,w('B5','nggak'),turun(),.2)
motor(t_('B6')-.1,2.6,.06);add(fx,w('B6','mobil')+.1,klakson(520,.18),.05);q=w('B6','ketabrak')+.35;motor(q-1.2,1.2,.07,70,120);add(fx,q-.35,env(noise(.35,1500,5000),.02,.05),.16);add(fx,q,duk(),1.1);add(fx,q+.01,stamp(),.6);add(fx,q+.05,boing(130),.3);add(fx,q+.9,duk(),.6);curah(q+.1,.9,.12)
# --- receh
[tetes(w('B7','tes',i),.5) for i in range(3)];[tetes(q,.16) for q in np.arange(KE[1]+.3,w('B7','tes')-.3,.9)]
S_([w('B8',k) for k in('biaya','ongkir','langganan')],lambda:ding(1319,.4),.10);S_([w('B8',k)+.12 for k in('biaya','ongkir','langganan')],lambda:ding(1760,.4),.07);add(fx,w('B8','lupa'),turun(),.16);koin(w('B8','dua'),.09)
koin(w('B9','coba')+.05,.10);[koin(w('B9','sebulan')+i*.04,.035) for i in range(12)];[koin(w('B9','setahun')+i*.025,.026,1760*2**((i%14)/12)) for i in range(34)];add(fx,w('B9','sembilan'),stamp(),.35);motor(w('B9','udah'),1.6,.05,58,72);add(fx,w('B9','motor'),klakson(660,.14),.05)
curah(t_('B10')-.1,w('B10','sampai')-t_('B10'),.18);add(fx,w('B10','sampai')+.1,env(noise(.3,900,6000),.02,.1),.2);add(fx,w('B10','sampai')+.3,duk(),.5);q=w('B10','beras')-.35;add(fx,q+.32,duk(),.9);gem(q+.35,.12,14)
for k,i in(('bukan',0),('bukan',1)):add(fx,w('B11',k,i)+.17,duk(),.5)
add(fx,w('B11','rokok')+.14,stamp(),.6);add(fx,w('B11','rokok')+.15,dun(),.16);add(fx,w('B11','rokok')+.4,env(noise(1.0,3000,9000),.1,.6),.06);add(fx,w('B11','nol'),buzz(.3),.07)
[tetes(q,.24) for q in np.arange(t_('B12'),w('B12','dia')-.1,.37)];add(fx,w('B12','bingung'),boing(260),.12);S_([w('B12','dia')+i*.24 for i in range(9)],lambda:env(noise(.1,2500,8000),.02,.05),.04)
# --- utang
add(fx,w('C1','kosong'),turun(),.2);q=w('C1','pinjam');add(fx,q-.1,whoosh(.4),.3);curah(q,t_('C2')-q,.10);[koin(q+i*.2,.04) for i in range(6)]
S_(rr(w('C2','kalau'),4,.55),lambda:ding(2349,.35),.05);[koin(w('C2','usaha')+i*.25,.05) for i in range(8)];add(fx,w('C2','ngisi'),ding(1568,.8),.10);add(fx,w('C2','bahaya'),buzz(.3),.08);add(fx,w('C2','bosen'),turun(),.16)
add(fx,w('C3','dibatasi')+.02,stamp(),.6);add(fx,w('C3','paling')+.05,duk(),.4);add(fx,w('C3','kecil'),slide(700,1500,.35),.05)
add(fx,w('C4','per'),stamp(),.65);add(fx,w('C4','per')+.05,dun(),.18);add(fx,w('C4','sebulan'),slide(200,300,.5),.07);add(fx,w('C4','setahun')-.55,slide(220,900,1.5),.09);S_([w('C4','setahun')-.55+i*.125 for i in range(12)],klik,.3);add(fx,w('C4','setahun')+1.0,stamp(),.4)
add(fx,w('C5','pagarnya')+.2,duk(),.8);add(fx,w('C5','pagarnya')+.25,krek(.2),.2);add(fx,w('C5','yang',1),slide(160,900,w('C5','adanya')-w('C5','yang',1)),.09);add(fx,w('C5','adanya')-.3,krek(.3),.3)
for i in range(3):[add(fx,w('C5','adanya')+i*.38+j*.09,beep(1050 if j%2 else 840,.08),.06) for j in range(5)]
S_(rr(w('C6','pinjam'),9,.182),lambda:ding(2093,.3),.045);q=w('C6','selamat');[add(fx,q+i*.09,ding(1568*2**([0,4,7,12][i%4]/12),.4),.05) for i in range(4)];curah(q,KT[3]-q,.16)
# --- cepat kaya
add(fx,w('C7','kepingin') if any(x[0].startswith('kepingin') for x in TT['C7']['w']) else w('C7','pengin'),slide(300,800,.4),.05);add(fx,w('C7','jatuh'),duk(),.7);add(fx,w('C7','jatuh')+.05,boing(170),.2)
S_(rr(w('C8','contohnya'),14,.07),lambda:beep(1300,.03),.04);[add(fx,w('C8','online')+.2+i*.08,ding(1760*2**([0,4,7][i%3]/12),.35),.05) for i in range(6)];[koin(w('C8','balikin')+i*.05,.05,1319) for i in range(5)]
for q in np.arange(w('C9','diputar'),w('C9','rata-rata')+.1,.13):add(fx,q,klik(),.22);add(fx,q+.05,ding(1175-300*(q-w('C9','diputar'))/4,.25),.03)
add(fx,w('C9','delapan'),turun(),.24);add(fx,w('C10','punya'),slide(200,130,.7),.08);q=w('C10','punya',1)-.1;add(fx,q,dun(),.26);[koin(q+.35+i*.07,.04) for i in range(16)]
S_([t_('C11')+i*.05+.2 for i in range(10)],plop,.2);S_([w('C11','tujuh')+i*.07 for i in range(7)],lambda:P(420),.18);q=w('C11','jadi');[koin(q+i*.14,.04) for i in range(int((t_('C12')-q)/.14))];curah(q,t_('C12')-q,.08)
shim(w('C12','investasi'),.9);[koin(w('C12','padahal')+i*.12,.035) for i in range(int((t_('C13')-w('C12','padahal'))/.12))]
q=w('C13','bubar')-.1;add(fx,q,krek(.4),.35);add(fx,q+.35,duk(),1.1);add(fx,q+.4,env(noise(.8,90,900),.01,.5),.35);add(fx,q+.6,duk(),.7);sorak(q,1.0,.14)
S_([w('C13','sejak')+i*.09 for i in range(9)],duk,.34);add(fx,w('C13','seratus'),dun(),.2);add(fx,w('C14','ngapain'),boing(200),.14)
# --- cadangan
curah(KE[4],w('D1','sekarang')-KE[4],.17);add(fx,w('D1','sekarang'),turun(),.16);add(fx,w('D1','nggak'),krek(.4),.14)
q=w('D2','motor');[add(fx,q+i*.3,motor_(),.10) for i in range(3)];[tetes(w('D2','atap')+i*.17,.42) for i in range(4)];S_([w('D2','masuk')+i*.4 for i in range(3)],lambda:beep(940,.09),.05);sirene(w('D2','masuk'),.9,.03);add(fx,w('D2','kena')+.1,duk(),.9);add(fx,w('D2','kena')+.12,dun(),.2)
koin(w('D3','cadangan'),.09);add(fx,w('D3','cuma'),slide(320,220,.4),.05);add(fx,w('D3','itu',1),whoosh(.4),.4);add(fx,w('D3','itu',1)+.35,ding(1319,.4),.09);add(fx,w('D3','awal'),dun(),.14)
S_([w('D4','empat')+i*.07 for i in range(4)],lambda:P(420),.24);add(fx,w('D4','satu',1),turun(),.2)
# --- digabung
S_(rr(t_('D5')+.0,5,.09),lambda:P(520),.24);add(fx,w('D6','digabung'),stamp(),.5)
for i,(k,j) in enumerate([('gengsi',0),('utang',0),('macet',0),('judol',0),('kalah',0),('utang',2),('sakit',0)]):q=w('D6',k,j)+.02;add(fx,q,whoosh(.2),.2);add(fx,q+.17,duk(),.65+.05*i);add(fx,q+.18,klik(),.3)
q=w('D6','habis')+.35;add(fx,q,duk(),1.3);add(fx,q+.01,stamp(),.7);add(fx,q+.05,env(noise(.7,90,900),.01,.5),.35);add(fx,q,dun(),.2)
W_([w('D7','kadang')-.2],.3,.7);add(fx,w('D7','kerannya'),krek(.4),.22);[tetes(q,.3) for q in np.arange(w('D7','kadang'),t_('D8')-.2,1.43)]
S_([w('D8','berkurang')+i*.13 for i in range(11)],lambda:slide(620,260,.3),.06);S_([w('D8','berkurang')+.45+i*.13 for i in range(11)],plop,.22);S_(rr(w('D8','kompak'),4,.17),lambda:ding(2637,.25),.05)
air(w('D9','di'),3.0,.06,400,3000);S_([t_('D10')-.0],klik,.0);add(fx,w('D9','sebelum',1),env(noise(.25,1500,6000),.02,.1),.2);add(fx,w('D9','sebelum',1)+.3,env(noise(.25,1500,6000),.02,.1),.2);add(fx,w('D9','rendah'),turun(),.12);S_([w('D10','kepakai')-.25+i*.12 for i in range(3)],lambda:P(480),.22)
# --- balik
add(fx,w('E1','bisa'),slide(260,420,.4),.06);q=w('E2','bisa');[add(fx,q+i*.08,ding(1568*2**([0,4,7,12][i]/12),.6),.08) for i in range(4)];q=w('E2','jangan');curah(q,w('E2','tambal')-q-.1,.2)
for i in range(5):q=w('E2','tambal')-.05+i*.42;add(fx,q,rip(.18),.2);add(fx,q+.05,duk(),.55)
add(fx,w('E2','deras'),ding(1568,.8),.08);S_(rr(w('E3','judol'),5,.07),lambda:beep(1300,.03),.04);add(fx,w('E3','berhenti'),slide(400,60,.6),.14);S_([w('E3','utang')+i*.28 for i in range(4)],klik,.35);add(fx,w('E3','paling'),stamp(),.3);add(fx,w('E3','keringanan'),ding(1319,.7),.08)
[koin(t_('E4')+.35+i*.13,.05,1760*2**((i%8)/12)) for i in range(20)]
W_([t_('E5')],.25,.8);koin(w('E5','tabungan'),.09);q=w('E5','udah');air(q,t_('E6')-q,.16,900,7000);add(fx,q+.5,env(noise(1.4,50,260),.05,1.0),.5);add(fx,w('E5','telat')+.1,stamp(),.35)
add(fx,w('E6','satu')+.1,plop(),.6);add(fx,w('E6','satu')+.12,ding(1568,.9),.10)
# --- penutup
W_([w('E7','tinggal')],.45,.7);add(fx,w('E7','dibalik')+.1,ding(1568,.8),.09)
CK=[w('E8','beli'),w('E8','receh')-.2,w('E8','utang'),w('E8','untungnya')-.2,w('E8','siapin')]
S_([q-.15 for q in CK],lambda:P(560),.22);S_([q+.45 for q in CK],lambda:ding(1568,.6),.09)
for k,f in(('satu',697),('lima',770),('tujuh',852)):add(fx,w('E9',k),beep(f,.14)+.6*beep(f*1.73,.14),.09)
[tetes(q,.2) for q in np.arange(t_('E10')+.2,w('E10','taunya')-.2,.71)];q=w('E10','taunya')-.1;air(q,w('E10','sampoan')-.55-q,.17,1200,8000);S_(rr(q+.1,4,.24),lambda:ding(1319,.15),.03);q=w('E10','sampoan')-.5;add(fx,q,krek(.3),.25);add(fx,q+.1,turun(),.24);tetes(q+.7,.4);tetes(q+1.2,.3)
add(fx,w('E11','cek'),P(700),.3);add(fx,w('E11','cek')+.1,ding(2093,.6),.07)
q=e_('E11')+.25;S_([q+.35,q+.65,q+.95],lambda:boing(230),.10);add(fx,q+1.55,klik(),.5);[add(fx,q+1.6+i*.08,ding(1568*2**([0,4,7,12][i]/12),.7),.08) for i in range(4)];add(fx,T-7.0,ding(2093,.8),.08)

mus=mus[:n];fx=fx[:n];mus*=np.minimum(1,np.arange(n)/SR/.1);mus[-int(2.5*SR):]*=np.linspace(1,0,int(2.5*SR))
sf.write('music.wav',(mus*.75).astype(np.float32),SR);sf.write('fx.wav',np.clip(fx,-1,1).astype(np.float32),SR)
subprocess.run(['ffmpeg','-v','error','-y','-i','vo.wav','-i','music.wav','-i','fx.wav','-filter_complex','[0:a]asplit=3[v][k][k2];[1:a]volume=0.62[m];[m][k]sidechaincompress=threshold=0.03:ratio=5:attack=12:release=300[md];[2:a]volume=0.8[f0];[f0][k2]sidechaincompress=threshold=0.05:ratio=3:attack=5:release=180[f];[v]volume=1.25[v1];[v1][md][f]amix=inputs=3:normalize=0,highpass=f=50,acompressor=threshold=-13dB:ratio=2.5:attack=12:release=200,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo[a]','-map','[a]','-c:a','pcm_s16le','mix.wav'],check=True)
r=lambda f,a,b:20*np.log10(np.sqrt((sf.read(f)[0][int(a*SR):int(b*SR)]**2).mean())+1e-9)
print('vo',round(r('vo.wav',.4,8.5),1),'musik',round(r('music.wav',.4,8.5),1),'fx',round(r('fx.wav',12,16),1))
