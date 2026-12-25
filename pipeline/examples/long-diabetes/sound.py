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
KT=[e_('A13')+.35,e_('B6')+.35,e_('B11')+.35,e_('C6')+.35,e_('C12')+.35];KE=[t_(k)-.1 for k in('B1','B7','C1','C7','D1')]
PAD=lambda a,b_,g,*r:pad(a,b_,g*.62,*r)
g0=.1
ceria(0,t_('A2')-.2);ngendap(t_('A2')-.1,t_('A3')-.2,.9);ngendap(t_('A3'),t_('A4')-.2,1,2);ceria(t_('A4')-.1,w('A5','tapi')-.2,.95,0,1);ngendap(w('A5','tapi')-.1,w('A5','jadi')-.2);drone(w('A5','jadi')-.1,LG0)
ngendap(LG1,t_('A7')-.2);ceria(t_('A7')-.1,t_('A8')-.2,1,0,2);ngendap(t_('A8')-.1,t_('A9')-.2);ceria(t_('A9')-.1,w('A10','di')-.2,1,0,0);ngendap(w('A10','di')-.1,w('A11','gula')-.2);drone(w('A11','gula')-.1,t_('A12')-.2);ngendap(t_('A12')-.1,t_('A13')-.2,.85);ceria(t_('A13')-.1,KT[0]-.1,1,0,1)
ceria(KE[0],w('B2','itu')-.2,1,2,1);ngendap(w('B2','itu')-.1,t_('B3')-.2,1,2);ngendap(t_('B3')-.1,t_('B4')-.2,1.1,4);ceria(t_('B4')-.1,t_('B5')-.2,.9,2,3);ngendap(t_('B5')-.1,t_('B6')-.2,1,2);ceria(t_('B6')-.1,KT[1]-.1,1,2,2)
ceria(KE[1],t_('B8')-.2,1,-2,3);ngendap(t_('B8')-.1,t_('B9')-.2,1,-2);ceria(t_('B9')-.1,t_('B10')-.4,1,-2,0);ngendap(t_('B10')-.3,t_('B11')-.2,1,-2);ceria(t_('B11')-.1,KT[2]-.1,1,-2,3)
ceria(KE[2],t_('C2')-.2,1,3,0);ceria(t_('C2')-.1,t_('C4')-.2,1,3,1);ngendap(t_('C4')-.1,t_('C6')-.2,1,3);ceria(t_('C6')-.1,w('C6','pankreasmu')-.2,1,3,2);ngendap(w('C6','pankreasmu')-.1,KT[3]-.1,1.05,3)
ceria(KE[3],t_('C8')-.2,1,-3,1);ceria(t_('C8')-.1,w('C8','kalau')-.2,.9,-3,2);ngendap(w('C8','kalau')-.1,t_('C10')-.2,1,-3);ngendap(t_('C10')-.1,w('C10','sampai')-.2,1.1,-1);drone(w('C10','sampai')-.1,t_('C11')-.2);ceria(t_('C11')-.1,KT[4]-.1,1,-3,3)
ngendap(KE[4],t_('D2')-.2);PAD(t_('D2')-.1,t_('D3')-.2,1.0);ceria(t_('D3')-.1,t_('D4')-.2,.95,0,2);ngendap(t_('D4')-.1,t_('D5')-.2,.95);PAD(t_('D5')-.1,t_('D6')-.2,.95,-2);ceria(t_('D6')-.1,t_('D7')-.35,.95,0,3)
ceria(t_('D7')-.2,t_('D9')-.2,.9,0,2);PAD(t_('D9')-.1,t_('E1')-.35,1.05)
PAD(t_('E1')-.2,t_('E5')-.2,.95,3,HARAP);PAD(t_('E5')-.1,t_('E7')-.2,.95,3,HARAP);ceria(t_('E7')-.1,t_('E8')-.4,.75,0,1)
ceria(t_('E8')-.25,t_('E11')-.2,1,2,0);ngendap(t_('E11')-.1,t_('E12')-.2,.95,2);ceria(t_('E12')-.1,t_('E13')-.2,.95,2,1);ceria(t_('E13')-.05,T+.5,1,2,2)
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
# --- pembuka
add(fx,.87,plop(),.45);gem(1.0,.10,8)
q=w('A1','siang');add(fx,q+.36,stamp(),.3);q=w('A1','nasinya')+.35;add(fx,q,duk(),.55);gem(q,.12,12)
add(fx,w('A1','sore')+.36,plop(),.45);add(fx,w('A1','malam')+.36,stamp(),.32);sorak(w('A1','martabak'),.7,.05)
add(fx,t_('A2')+.0,slide(700,200,.3),.09);add(fx,t_('A2')+.25,duk(),.75);add(fx,t_('A2')+.27,boing(150),.18);add(fx,w('A2','kan'),slide(300,180,.8),.05)
for i in range(3):add(fx,t_('A3')+.4+i*1.3,perut(.6,55),.13)
W_([w('A3','ada')-.1],.4,.7)
for q in np.arange(w('A3','satu'),w('A3','panjangnya')-.2,.70):add(fx,q,ding(1500,.35),.10);add(fx,q,duk(),.25)
add(fx,w('A3','panjangnya'),slide(300,620,1.0),.06);S_([w('A3','lima')],lambda:ding(1760,.5),.09)
add(fx,t_('A4'),ding(1568,.9),.10);add(fx,t_('A4')+.1,ding(2093,.9),.08)
for i in range(20):add(fx,t_('A5')+i*.055,P(420+i*22,.07),.14)
add(fx,w('A5','tapi'),turun(),.25);add(fx,w('A5','kena'),dun(),.24);detak(w('A5','kena'),LG0,2.6,.3)
o_=LG0-29.6
add(fx,29.15+o_,whoosh(.45),.4)
for t,s in[(29.55,3),(29.8,7),(30.05,10),(30.35,15)]:add(mus,t+o_,pluck(N(s),.9,.5),.22);add(mus,t+o_,mar(N(s+12),.7),.16)
for s in(3,7,10,15):add(mus,30.95+o_,pluck(N(s),1.8,.45),.13)
add(mus,29.55+o_,pluck(N(-21),1.2),.35);add(mus,30.95+o_,pluck(N(-21),1.6),.4);add(mus,30.95+o_,kick(),.4)
for i in range(8):add(fx,30.2+o_+i*.06,ding(2093*2**(i*2/12),.35),.028)
# --- kenalan
add(fx,LG1+.2,klik(),.5);W_([w('A7','itu')-.2],.4,.5);langkah(w('A7','kota'),t_('A8')-.2,.10,.21)
S_([w('A7','sel')+i*.25 for i in range(4)],lambda:boing(260),.07)
S_(rr(t_('A8')+.1,4,.2),duk,.5);add(fx,w('A8','dikunci'),krek(.2),.16);add(fx,w('A8','dikunci'),klik(),.4)
q=w('A8','paketnya')-.1;add(fx,q+.35,duk(),1.0);add(fx,q+.36,boing(140),.25)
add(fx,t_('A9')+.2,stamp(),.5);S_([t_('A9')+.25,t_('A9')+.4],lambda:ding(1568,.6),.09);add(fx,w('A9','namanya'),ding(2093,.6),.08)
q=w('A9','dia')-.05;langkah(q,q+.55,.2,.14);kunciS(q+.75);add(fx,w('A9','pintu')-.05,slide(180,420,.35),.08);add(fx,w('A9','gulanya')+.6,P(500),.3);S_(rr(w('A9','semua'),6,.26),lambda:boing(300),.08)
for q in np.arange(t_('A10'),w('A10','dan'),.45):add(fx,q,env(noise(.3,3000,9000),.02,.1),.05)
S_(rr(w('A10','kerjanya'),4,.28),klik,.16);gem(w('A10','cuma')-.2,.14,24);add(fx,w('A10','empat'),ding(1568,.6),.09)
S_(rr(t_('A11')+.2,3,.3),lambda:klakson(520,.12),.03);S_(rr(w('A11','atau')+.1,6,.2),lambda:krek(.1),.16)
langkah(w('A11','gula'),t_('A12')-.2,.2,.07)
S_(rr(w('A12','tipe',1)+.2,6,.4),duk,.45);add(fx,w('A12','tipe',1)+.1,krek(.3),.2)
add(fx,w('A13','ayo'),whoosh(.3),.3);add(fx,w('A13','tebus'),ding(2093,.6),.09)
# --- resep 1
gem(KE[0]+.1,.10,10);q=w('B1','diminum')-.1;add(fx,q,slide(300,900,.3),.08);add(fx,q+.5,plop(),.6);gelembung(q+.55,.7)
W_([w('B2','es')-.1],.3);gem(w('B2','dua')+.1,.18,16);gem(w('B2','sendok')+.35,.18,16)
S_([w('B2','enam')-.05+i*.11 for i in range(6)],lambda:duk(),.4);add(fx,w('B2','kali'),stamp(),.35)
q=w('B2','dan')-.1
for i in range(3):add(fx,q+.27+i*.4,perut(.24,90-8*i),.28)
add(fx,q+1.4,slide(260,120,.3),.10)
langkah(t_('B3')-.1,w('B3','bengkel')-.1,.24,.055);air(t_('B3')-.1,2.0,.22,120,900)
sirene(w('B3','bengkel')-.1,1.1,.07);S_(rr(w('B3','semua'),3,.33),lambda:peluit(.2),.05);langkah(w('B3','semua')-.1,t_('B4')-.1,.2,.09)
add(fx,t_('B4')+.3,slide(420,220,.6),.07);sorak(w('B4','tapi'),3.6,.05)
for i in range(18):add(fx,w('B4','minum')-.2+i*.05,plop(),.09)
S_([w('B5','delapan')+.2+i*.07 for i in range(8)],lambda:duk(),.28);S_([w('B5','yang')+.3,w('B5','dua')+.2],duk,.5)
def grafik(t0,naik=True):add(fx,t0+.1,slide(180,420,.6),.06);add(fx,t0+.65,slide(420,760 if naik else 230,1.0),.08)
grafik(w('B5','risiko')-.1);add(fx,w('B5','puluh'),stamp(),.4)
add(fx,w('B6','tetap'),buzz(.25),.06);q=w('B6','bajunya');add(fx,q,rip(.4),.28);add(fx,q+.05,whoosh(.4),.4);add(fx,q+.45,ding(2093,.5),.08)
# --- resep 2
add(fx,w('B7','nggak'),slide(300,220,.6),.06);add(fx,w('B7','aman'),ding(2637,.8),.08)
S_([w('B7','nasinya')-.02+i*.13 for i in range(5)],duk,.5);gem(w('B7','nasinya'),.14,16)
langkah(t_('B8')+.2,w('B8','begitu')-.2,.16,.14)
q=w('B8','begitu')-.1
for i in range(4):add(fx,q+.05+i*.683,klik(),.5);add(fx,q+.05+i*.683,krek(.18),.24)
add(fx,w('B8','putus'),krek(.3),.35);S_(rr(w('B8','putus'),7,.05),lambda:P(700),.12);langkah(w('B8','jadi'),t_('B9')-.2,.14,.12)
for k,i in(('nasi',0),('mi',0),('kentang',0),('nasi',1)):q=w('B9',k,i)+.21;add(fx,q,duk(),.55);gem(q,.10,6)
add(fx,w('B9','lagi'),boing(300),.14)
for i in range(21):add(fx,w('B10','di')+i*.05,P(700+15*i,.05),.08)
S_([w('B10','yang')+.1,w('B10','tiga',1),w('B10','tiga',1)+.3],duk,.5);grafik(w('B10','risiko')-.1);add(fx,w('B10','puluh',2),stamp(),.35)
add(fx,w('B11','piringnya'),slide(160,420,.4),.09);gem(w('B11','piringnya'),.12,12);add(fx,w('B11','lauknya')+.2,plop(),.5);add(fx,w('B11','lauknya')+.25,ding(2637,.5),.08)
# --- resep 3
add(fx,w('C1','rebahan')-.1,slide(700,180,.3),.10);add(fx,w('C1','rebahan')+.22,duk(),.95);add(fx,w('C1','rebahan')+.24,boing(140),.22)
S_(rr(t_('C2')+.3,3,1.25),lambda:slide(140,240,.4),.09);add(fx,w('C2','otot'),stamp(),.5);langkah(w('C2','waktu'),t_('C3')-.2,.14,.16)
add(fx,t_('C3')+.2,ding(2093,.7),.08);langkah(w('C3','pas'),t_('C4')-.2,.34,.349)
q=w('C3','kebuka')-.25;kunciS(q-.1,.16);add(fx,q,slide(180,460,.35),.09);S_([q+.4+i*.22 for i in range(4)],whoosh,.16);S_([q+.95+i*.22 for i in range(4)],lambda:P(520),.26)
add(fx,w('C3','tanpa')+.2,slide(420,260,.4),.07)
S_(rr(w('C4','pintunya')+.1,2,1.3),lambda:env(noise(.8,150,500),.3,.4),.12);S_([w('C4','paketnya')-.55+i*.07 for i in range(24)],duk,.2)
S_(rr(t_('C5')+.0,14,.085),lambda:beep(1300,.03),.04)
for i in range(16):add(fx,w('C5','dua')+i*.07,klik(),.2)
S_(rr(w('C5','nonton')+.6,4,.12),lambda:ding(1760,.16),.07);grafik(w('C5','risiko')-.1);add(fx,w('C5','sekitar'),stamp(),.3)
add(fx,w('C6','pencet'),klik(),.7);add(fx,w('C6','pencet')+.05,ding(1175,.6),.10);add(fx,w('C6','episode'),dun(),.12)
for q in np.arange(w('C6','pankreasmu'),w('C6','bedanya')-.2,.24):add(fx,q,ding(1500,.2),.07);add(fx,q,duk(),.2)
add(fx,w('C6','bedanya'),turun(),.13)
# --- resep 4
S_([t_('C7')+.4,t_('C7')+1.2],lambda:perut(.5,55),.13);add(fx,t_('C7')+.5,ding(2637,.4),.05)
for i in range(3):add(fx,w('C8','diubah')+i*.18,slide(300,900,.4),.07);add(fx,w('C8','diubah')+.3+i*.18,P(420),.32)
S_([w('C8','awalnya')+.0+i*.094 for i in range(16)],plop,.16);S_([w('C8','kalau')+.55+i*.12 for i in range(16)],plop,.26);add(fx,w('C8','penuh'),stamp(),.3)
for k in('perut','hati','pankreasnya'):
    q=w('C8',k)+(.2 if k=='pankreasnya' else 0);S_([q,q+.12,q+.24],plop,.4);add(fx,q+.05,boing(200),.10)
for q in np.arange(t_('C9')-.1,w('C9','tukang')-.1,.349):add(fx,q,duk(),.62);add(fx,q+.17,hat(),.05)
for q in rr(t_('C9')+.0,6,.7):add(fx,q,env(np.tanh(3*np.sin(2*np.pi*110*tt(.18))),.01,.08),.06)
add(fx,w('C9','lubang')-.2,krek(.35),.2);S_([w('C9','lubang')-.2,w('C9','lubang')+.05],plop,.5)
S_(rr(w('C9','datang'),9,.2),lambda:krek(.1),.15);add(fx,w('C9','kebuka'),buzz(.3),.07)
langkah(w('C10','bengkel')-.1,w('C10','sampai')-.2,.22,.075);add(fx,w('C10','makin',1),slide(300,700,.6),.07)
q=w('C10','tumbang')-.1;add(fx,q-.6,slide(420,120,.7),.10);add(fx,q+.4,duk(),1.0);add(fx,q+.42,env(noise(.7,90,900),.01,.5),.35);add(fx,q+.45,krek(.3),.25);add(fx,q+.6,dun(),.18)
add(fx,t_('C11')+.3,ding(2093,.6),.07);add(fx,w('C11','kena'),buzz(.35),.08);S_([w('C11','orang')+.1],klik,.3)
add(fx,w('C11','ukur')-.2,rip(.35),.12);S_([w('C11','sembilan'),w('C11','delapan')],lambda:ding(1319,.6),.09)
add(fx,t_('C12')-.05,env(noise(.7,900,5000),.4,.1),.14);S_(rr(t_('C12')+.7,3,.22),lambda:beep(700,.06),.03)
q=w('C12','nggak')-.1;add(fx,q,boing(120),.35);add(fx,q+.02,duk(),.6);add(fx,q+.12,rip(.4),.2);add(fx,q+.15,whoosh(.5),.4)
# --- resep 5
langkah(KE[4],w('D1','tinggal')-.2,.2,.06);W_([w('D1','tinggal')-.05],.4,.5);add(fx,w('D1','tinggal')+.5,dun(),.16)
q=w('D1','pura')-.1;add(fx,q+.05,env(noise(.5,700,4000),.1,.15),.16)
for i,f in enumerate([1319,1568,1760,1568,1319,1175]):add(fx,q+.55+i*.2,env(np.sin(2*np.pi*(f+14*np.sin(2*np.pi*6*tt(.2)))*tt(.2)),.03,.05),.05)
langkah(t_('D2')-.1,t_('D2')+.7,.12,.2);add(fx,t_('D2')+.62,env(noise(.8,3500,9000),.05,.4),.10)
S_([w('D2','bertahun')-.1+i*.192 for i in range(9)],lambda:env(noise(.12,1200,6000),.01,.06),.22)
S_([t_('D3')+.25+i*.35 for i in range(3)],lambda:P(640),.2);gelembung(w('D3','haus'),2.2);add(fx,w('D3','ah'),slide(300,200,.4),.05)
langkah(w('D3','kencing')-.05,w('D3','kencing')+.7,.32,.15);add(fx,w('D3','kan'),slide(200,340,.35),.07);air(w('D3','kan')+.25,.9,.08,1500,7000)
add(fx,w('D3','gampang',1),turun(),.18)
for i in range(14):add(fx,w('D4','dua')-.4+i*.06,klik(),.12)
S_([w('D4','kelima')-.0+i*.16 for i in range(5)],duk,.45);add(fx,w('D4','dunia'),ding(1175,.7),.08)
add(fx,w('D4','tujuh'),turun(),.2);S_([w('D4','tujuh')-.2+i*.05 for i in range(16)],plop,.08)
S_([w('D5','sampai'),w('D5','sampai')+.25],lambda:ding(2793,.4),.05);gelembung(w('D5','nyicipin'),.9);add(fx,w('D5','nyicipin')+.5,perut(.2,95),.18)
add(fx,t_('D6')+.45,P(700),.3);S_(rr(t_('D6')+.6,4,.25),lambda:beep(900,.05),.05);add(fx,w('D6','darah'),ding(1760,.6),.12)
# --- digabung
S_(rr(t_('D7')+.1,5,.14),klik,.2);add(fx,w('D8','digabung')-.25,whoosh(.45),.45);add(fx,w('D8','digabung')+.35,stamp(),.6);add(fx,w('D8','persis'),slide(300,760,.3),.07)
add(fx,w('D8','teh')+.2,plop(),.5);add(fx,w('D8','nasi')+.2,duk(),.5);add(fx,w('D8','rebahan'),boing(150),.2);add(fx,w('D8','terus')+.1,klik(),.4)
for q in np.arange(t_('D9'),w('D9','yang',1)-.2,.31):add(fx,q,krek(.16),.10+.04*(q-t_('D9'))/4)
air(t_('D9')-.1,4.4,.10,120,700);W_([w('D9','paling')-.3],.35,.6)
S_([w('D9',k)-.1 for k in('mata','ginjal','saraf')],lambda:ding(988,.7),.09);add(fx,w('D10','tahu')-.2,slide(700,220,1.0),.07)
S_([w('D10','luka')+i*.277 for i in range(7)],lambda:env(noise(.12,1200,6000),.01,.06),.18);detak(w('D10','atau'),t_('E1')-.4,1.1,.2)
# --- sembuh
S_(np.arange(t_('E1'),t_('E2')-.3,.9),lambda:beep(940,.08),.035);add(fx,w('E2','bukan'),env(noise(.35,1500,6000),.02,.1),.2);add(fx,w('E2','remisi'),stamp(),.4);add(fx,w('E2','remisi'),ding(1568,.9),.09)
langkah(t_('E3'),t_('E3')+1.0,.16,.13);S_([w('E3','lewat')+.0],klik,.3)
for i in range(23):add(fx,w('E3','hampir')-.2+i*.044,plop(),.10)
add(fx,w('E4','lima')-.2,slide(620,280,.9),.08);add(fx,w('E4','kilo')+.2,ding(1568,.8),.10);S_([w('E4','hampir')+.02+i*.09 for i in range(9)],lambda:P(560),.18)
for i in range(6):add(fx,w('E5','lemak')+(i%3)*.35+(i//3)*.35,whoosh(.35),.2)
add(fx,w('E5','buka'),ding(2093,.8),.09);add(fx,w('E5','tapi'),turun(),.16);S_(rr(w('E5','tapi')+.2,4,.5),krek,.10)
add(fx,w('E6','obat'),buzz(.25),.06);add(fx,w('E6','harus'),ding(1319,.8),.09)
add(fx,w('E7','naik')-.2,slide(260,480,1.0),.07);W_([w('E7','di')],.3,.8);langkah(w('E7','target'),w('E7','motong')-.1,.24,.30)
grafik(w('E7','risiko')-.6,False);add(fx,w('E7','lebih',1),ding(1568,.9),.11)
# --- penutup
W_([w('E8','tinggal')],.45,.7)
for k,i in(('jangan',0),('nasi',0),('habis',0),('perut',0)):add(fx,w('E9',k,i)-.2,P(560),.2)
S_([w('E9','ditahan'),w('E9','dulu')-.1],lambda:ding(1568,.7),.10);langkah(w('E9','habis')+.1,w('E9','dan')-.3,.25,.3)
S_([t_('E10')+.1],lambda:ding(1175,.6),.07);langkah(w('E10','bisa'),w('E10','bisa')+2.0,.2,.27)
S_([w('E11','sering'),w('E11','sering',1),w('E11','gampang'),w('E11','berat')],lambda:ding(1319,.6),.09);add(fx,w('E11','langsung'),stamp(),.35)
for q in np.arange(t_('E12')+.2,w('E12','dan')-.2,.5):add(fx,q,ding(1500,.3),.05)
add(fx,w('E12','tagihan'),ding(2637,.6),.07);add(fx,w('E12','tagihan'),klik(),.3)
q=w('E13','es');add(fx,q+.22,plop(),.5);add(fx,w('E13','tawar'),ding(2093,.6),.08)
q=e_('E13')+.25;add(fx,q+.3,slide(420,230,.7),.08);langkah(q+1.7,q+3.4,.26,.2);add(fx,q+3.45,ding(1760,.6),.07);add(fx,T-7.0,ding(2093,.8),.08)

mus=mus[:n];fx=fx[:n];mus*=np.minimum(1,np.arange(n)/SR/.1);mus[-int(2.5*SR):]*=np.linspace(1,0,int(2.5*SR))
sf.write('music.wav',(mus*.75).astype(np.float32),SR);sf.write('fx.wav',np.clip(fx,-1,1).astype(np.float32),SR)
subprocess.run(['ffmpeg','-v','error','-y','-i','vo.wav','-i','music.wav','-i','fx.wav','-filter_complex','[0:a]asplit=3[v][k][k2];[1:a]volume=0.62[m];[m][k]sidechaincompress=threshold=0.03:ratio=5:attack=12:release=300[md];[2:a]volume=0.8[f0];[f0][k2]sidechaincompress=threshold=0.05:ratio=3:attack=5:release=180[f];[v]volume=1.25[v1];[v1][md][f]amix=inputs=3:normalize=0,highpass=f=50,acompressor=threshold=-13dB:ratio=2.5:attack=12:release=200,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo[a]','-map','[a]','-c:a','pcm_s16le','mix.wav'],check=True)
r=lambda f,a,b:20*np.log10(np.sqrt((sf.read(f)[0][int(a*SR):int(b*SR)]**2).mean())+1e-9)
print('vo',round(r('vo.wav',.4,8.5),1),'musik',round(r('music.wav',.4,8.5),1),'fx',round(r('fx.wav',12,16),1))
