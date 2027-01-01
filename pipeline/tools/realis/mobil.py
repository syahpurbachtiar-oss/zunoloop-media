# mobil hatchback + kursi + dasbor dipahat SDF lalu dipotong tepat di garis celah. Kerangka mobil: +z depan, y=0 tanah, sopir di x=-.36, lantai kabin y=.27
import numpy as np,json
from skimage.measure import marching_cubes
from scipy.ndimage import map_coordinates,gaussian_filter
from scipy.spatial import cKDTree
K='/home/claude/zl/airbag/kit/'
def poly(P,r=0):
    P=np.array(P,float)
    def f(a,b):
        sh=a.shape;q=np.stack([a.ravel(),b.ravel()],1);d=np.full(len(q),1e9);s=np.ones(len(q));n=len(P);j=n-1
        for i in range(n):
            e=P[j]-P[i];w=q-P[i];t=np.clip((w@e)/(e@e),0,1);z=w-t[:,None]*e;d=np.minimum(d,(z*z).sum(1));c=np.stack([q[:,1]>=P[i,1],q[:,1]<P[j,1],e[0]*w[:,1]>e[1]*w[:,0]]);s[c.all(0)|(~c).all(0)]*=-1;j=i
        return (s*np.sqrt(d)-r).reshape(sh)
    return f
def smax(a,b,k): h=np.clip(.5-.5*(b-a)/k,0,1);return b*(1-h)+a*h+k*h*(1-h)
smin=lambda a,b,k:-smax(-a,-b,k)
sst=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
G_=lambda x,c,s:np.exp(-((x-c)/s)**2)
def grid(lo,hi,h): a=[np.arange(l,u+h,h) for l,u in zip(lo,hi)];return a,np.meshgrid(*a,indexing='ij')
def mc(f,lo,hi,h,lev=0):
    a,X=grid(lo,hi,h);D=f(*X).astype(np.float32);v,t,_,_=marching_cubes(D,lev);v=v*h+np.array([q[0] for q in a]);return v,t[:,::-1].copy()
def gnorm(f,v,e=.0035):
    g=np.stack([f(*(v+np.eye(3)[k]*e).T)-f(*(v-np.eye(3)[k]*e).T) for k in range(3)],1);return g/(np.linalg.norm(g,axis=1,keepdims=True)+1e-12)
def orient(v,t,n):
    c=np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]]);m=(c*n[t].sum(1)).sum(1)<0;t[m]=t[m][:,::-1];return t
def clip(Q,T,f):
    """pertahankan f>=0; f sudah kolom per verteks"""
    ins=f>=0;k=ins[T].sum(1);M=T[(k>0)&(k<3)]
    if not len(M): return Q,T[k==3],f
    E=np.concatenate([M[:,[0,1]],M[:,[1,2]],M[:,[2,0]]]);E=np.sort(E,1);E=np.unique(E[ins[E[:,0]]!=ins[E[:,1]]],axis=0);t=(f[E[:,0]]/(f[E[:,0]]-f[E[:,1]]))[:,None];add=Q[E[:,0]]*(1-t)+Q[E[:,1]]*t;key={(a,b):len(Q)+i for i,(a,b) in enumerate(map(tuple,E.tolist()))};new=[]
    for tr in M.tolist():
        p=[]
        for i in range(3):
            a,b=tr[i],tr[(i+1)%3]
            if ins[a]:p.append(a)
            if ins[a]!=ins[b]:p.append(key[(min(a,b),max(a,b))])
        for i in range(1,len(p)-1):new.append([p[0],p[i],p[i+1]])
    return np.concatenate([Q,add]),np.concatenate([T[k==3],np.array(new)]),None
OUT=[]
def simpan(nm,v,t,n,mat):
    u=np.unique(t);r=np.full(len(v),-1);r[u]=np.arange(len(u));OUT.append((nm,v[u],r[t],n[u],mat));print(nm,len(u),len(t),mat)
# ================= badan mobil =================
def halus(P,it=3):
    P=np.array(P,float)
    for _ in range(it): P=np.concatenate([[.78*a+.22*b,.22*a+.78*b] for a,b in zip(P,np.roll(P,-1,0))])
    return P
PR=halus([(2.02,.235),(2.15,.33),(2.185,.50),(2.155,.66),(2.03,.775),(1.72,.885),(1.16,.985),(1.00,1.05),(.30,1.425),(-.08,1.490),(-.62,1.495),(-1.14,1.445),(-1.50,1.350),(-1.74,1.02),(-1.83,.90),(-1.86,.62),(-1.84,.36),(-1.72,.235)]);prof=poly(PR,.012)
ZA,ZB,YA,RA=1.42,-1.13,.315,.345
def W(y,z):
    w=.872*np.ones_like(y);tf=np.clip((z-1.02)/1.16,0,1.1);tb=np.clip((-.85-z)/1.0,0,1.1);w=w*(1-.215*tf**2.5)*(1-.125*tb**2.3)
    w=w-.050*np.clip((y-.62)/.32,-1.4,1)**2*(y<.94)-.050*(y>=.94);up=.025*np.log1p(np.exp(np.clip((y-.955)/.025,-30,30)));w=w-up*.43
    w=w+.013*G_(y,.862,.026)-.016*G_(y,.50,.075)*sst(1.05,.85,z)*sst(-.82,-.62,z)
    for zc in(ZA,ZB): r=np.hypot(z-zc,y-YA);w=w+.017*G_(r,RA+.026,.020)*(y>.16)+.010*G_(r,RA+.05,.09)
    return w
def E(x,y,z,sm=.055):
    s=abs(x)/.80;p=prof(z+.085*s**2.6*sst(.6,1.6,z)+.050*s*s*sst(1.2,.2,z)*sst(-.2,.4,z)-.055*s**2.6*sst(-.9,-1.6,z),y+.042*s**2*sst(.7,.95,y));q=(abs(x)-W(y,z))*.94
    return smax(p,q,sm)
lo,hi=(-.98,.14,-1.98),(.98,1.60,2.28)
def body(h,lev):
    # setengah kanan saja, cermin
    v,t=mc(lambda x,y,z:E(x,y,z),(-h*2,lo[1],lo[2]),hi,h,lev);return v,t
def cerminkan(v,t,n):
    return np.concatenate([v,v*[-1,1,1]]),np.concatenate([t,t[:,::-1]+len(v)]),np.concatenate([n,n*[-1,1,1]])
DLO=poly(halus([(.905,1.000),(.865,1.018),(.300,1.352),(.02,1.392),(-.62,1.398),(-1.08,1.360),(-1.36,1.262),(-1.475,1.085),(-1.43,1.022),(-.60,1.004)],2))
DP=poly(halus([(.985,.400),(.985,.900),(.945,.985),(.290,1.402),(.02,1.433),(-.200,1.438),(-.232,1.00),(-.215,.345),(.90,.345)],1))
BL=poly(halus([(-.240,1.438),(-.255,1.00),(-.238,.345),(-.66,.345),(-.745,.50),(-.84,.64),(-.985,.755),(-1.075,.95),(-1.125,1.20),(-1.08,1.403),(-.62,1.440)],1))
KAP=poly(halus([(.690,1.110),(.690,1.50),(.625,1.90),(.44,2.035),(.0,2.085),(-.44,2.035),(-.625,1.90),(-.690,1.50),(-.690,1.110)],1))
WS=poly(halus([(.695,1.055),(.560,1.418),(-.560,1.418),(-.695,1.055)],1));RG=poly(halus([(.585,1.060),(.500,1.350),(-.500,1.350),(-.585,1.060)],1))
LP=poly(halus([(.400,.668),(.455,.742),(.640,.796),(.820,.845),(.800,.770),(.640,.680)],2));GR=poly(halus([(.47,.335),(.53,.545),(-.53,.545),(-.47,.335)],2));TL=poly(halus([(.545,.895),(.560,1.010),(.900,1.040),(.900,.900)],1));BK=poly(halus([(.61,.66),(.61,1.03),(.535,1.385),(-.535,1.385),(-.61,1.03),(-.61,.66)],1))
def medan(v):
    x,y,z=v.T;ax=abs(x);sisi=ax>.52;o={}
    o['kacas']=np.where(sisi&(z>-1.6)&(z<1.0),-DLO(z,y),-1.);o['tiang']=np.minimum(abs(z+.228)-.042,abs(z+1.062+.22*(y-1.2))-.018)
    o['kacad']=np.where((z>.15)&(y>1.0),-WS(x,y),-1.);o['kacab']=np.where(z<-1.2,-RG(x,y),-1.)
    o['lengkung']=np.minimum(np.hypot(z-ZA,y-YA),np.hypot(z-ZB,y-YA))-RA;o['lengkung']=np.where(ax>.50,o['lengkung'],1.)
    o['pintu']=np.where(sisi,DP(z,y),1.);o['pintub']=np.where(sisi,BL(z,y),1.);o['kap']=np.where((y>.70)&(z>.95),KAP(x,z),1.);o['bumper']=np.where((z>1.0),np.hypot(1e-9,1)*(y-(.628+.03*np.clip((z-1.6)/.4,0,1))),1.);o['lampu']=np.where(z>1.55,-LP(ax,y),-1.);o['gril']=np.where(z>1.7,-GR(x,y),-1.);o['ekor']=np.where(z<-1.35,-TL(ax,y),-1.);o['pintublk']=np.where(z<-1.35,BK(x,y),1.)
    return o
v,t=body(.0150,0);n=gnorm(E,v);t=orient(v,t,n);Q0=np.c_[v,n];T0=t
Q0,T0,_=clip(Q0,T0,Q0[:,0]+0.)
def potong(Q,T,*fs):
    for f in fs:
        Q,T,_=clip(Q,T,f(Q))
        u=np.unique(T);r=np.full(len(Q),-1);r[u]=np.arange(len(u));Q=Q[u];T=r[T]
    return Q,T
F=lambda k,s=1,o=0.:(lambda Q:s*medan(Q[:,:3])[k]+o)
def tulis(nm,Q,T,mat):
    if not len(T): print('kosong',nm);return
    v,t,n=cerminkan(Q[:,:3],T,Q[:,3:6]/np.linalg.norm(Q[:,3:6],axis=1,keepdims=True));simpan(nm,v,t,n,mat)
# kaca + bingkai hitam
Kc,Kt=potong(Q0,T0,F('lengkung'));FR=.016
def turun(Q,d): Q=Q.copy();Q[:,:3]-=Q[:,3:6]*d;return Q
for k,nm in(('kacas','kaca_sisi'),('kacad','kaca_depan'),('kacab','kaca_belakang')):
    q,tt=potong(Kc,Kt,F(k,1,-FR)) if k!='kacas' else potong(Kc,Kt,F(k,1,-FR),F('tiang'));tulis(nm,turun(q,.004),tt,'kaca')
    q,tt=potong(Kc,Kt,F(k),F(k,-1,FR));tulis('bingkai_'+nm,turun(q,.002),tt,'hitam')
q,tt=potong(Kc,Kt,F('kacas',1,-FR),F('tiang',-1));tulis('tiang',turun(q,.003),tt,'hitam')
C0=[F('kacas',-1),F('kacad',-1),F('kacab',-1)];g=.0026
q,tt=potong(Kc,Kt,*C0);SISA=(q,tt)
def luar(*ks): return [F(k,1,-g) for k in ks]
def dalam(k): return F(k,-1,-g)
q,tt=potong(*SISA,dalam('pintu'));tulis('pintu',q,tt,'cat')
q,tt=potong(*SISA,F('pintu',1,-g),dalam('pintub'));tulis('pintub',q,tt,'cat')
q,tt=potong(*SISA,dalam('kap'),F('lampu',-1,-g));tulis('kap',q,tt,'cat')
rest=potong(*SISA,*luar('pintu','pintub','kap'),F('lampu',-1,-g),F('gril',-1),F('ekor',-1,-g))
q,tt=potong(*rest,F('bumper',1,-g),F('pintublk',1,-g));tulis('bodi',q,tt,'cat')
q,tt=potong(*rest,F('bumper',-1,-g));tulis('bumper',q,tt,'cat')
q,tt=potong(*rest,F('pintublk',-1,-g));tulis('pintublk',q,tt,'cat')
q,tt=potong(Kc,Kt,F('lampu'));tulis('lampu',turun(q,.002),tt,'lensa');tulis('rumahlampu',turun(q,.045),tt,'krom')
q,tt=potong(Kc,Kt,F('gril'));tulis('gril',turun(q,.022),tt,'hitam')
q,tt=potong(Kc,Kt,F('ekor'));tulis('ekor',turun(q,.001),tt,'merah')
# kulit dalam (trim kabin)
v,t=body(.026,-.040);n=gnorm(E,v);t=orient(v,t,n);Q1=np.c_[v,n];q,tt=potong(Q1,t,lambda Q:Q[:,0]+0.,F('lengkung'),F('kacas',-1,.004),F('kacad',-1,.004),F('kacab',-1,.004));q=q.copy();tulis('dalam',q,tt,'trim')
# ================= kursi (kerangka sopir) =================
J=json.load(open(K+'orang/m_boneka.json'));BB=open(K+'orang/m_boneka.bin','rb').read();P=[];Nn=[]
for nm in('m_boneka','m_sopir'):
    J=json.load(open(K+f'orang/{nm}.json'));BB=open(K+f'orang/{nm}.bin','rb').read()
    for p in J['parts']:
        if 'rambut' in p['name'] or 'mata' in p['name']:continue
        P.append(np.frombuffer(BB,np.float32,p['nv']*3*p['nf'],p['p']).reshape(p['nf'],-1,3)[0]);Nn.append(np.frombuffer(BB,np.int8,p['nv']*4*p['nf'],p['n']).reshape(p['nf'],-1,4)[0,:,:3]/127.)
P=np.concatenate(P);Nn=np.concatenate(Nn);kd=cKDTree(P)
def badanS(X,Y,Z):
    q=np.stack([X.ravel(),Y.ravel(),Z.ravel()],1);d,i=kd.query(q,k=6,distance_upper_bound=.09,workers=-1);i2=np.where(i<len(P),i,0);s=((q[:,None]-P[i2])*Nn[i2]).sum(2);s=np.where(np.isfinite(d),s,.09);w=np.where(np.isfinite(d),1/(d+.004)**2,0);r=np.where(w.sum(1)>0,(s*w).sum(1)/(w.sum(1)+1e-9),.09);return r.reshape(X.shape)
def rbox(p,h,r): q=[abs(a)-b+r for a,b in zip(p,h)];return np.sqrt(sum(np.maximum(a,0)**2 for a in q))+np.minimum(np.maximum(np.maximum(q[0],q[1]),q[2]),0)-r
def rot(y,z,o,a): c,s=np.cos(a),np.sin(a);y=y-o[0];z=z-o[1];return y*c+z*s,-y*s+z*c
def kursi0(x,y,z):
    Y,Z_=rot(y,z,(.205,.085),-.16) # bantalan: naik ke depan
    bant=rbox((x,Y,Z_),(.262,.078,.285),.055);bant=smin(bant,rbox((abs(x)-.232,Y-.052,Z_+.02),(.050,.060,.250),.045),.05)
    Y2,Z2=rot(y,z,(.215,-.175),-.205) # sandaran: rebah ke belakang
    wd=.245-.045*sst(.35,.60,Y2);sand=rbox((x,Y2-.32,Z2+.030+.02*sst(.2,.55,Y2)),(wd,.335,.072),.055);sand=smin(sand,rbox((abs(x)-.222+.02*sst(.1,.5,Y2),Y2-.27,Z2-.035),(.040,.23,.070),.036),.05)
    kep=rbox((x,Y2-.820,Z2+.012),(.135,.105,.050),.045)
    return smin(smin(bant,sand,.03),kep,.006)
def kursi(x,y,z): return smax(kursi0(x,y,z),-(badanS(x,y,z)-.005),.018)
def dua(nm,f,lo,hi,h,mat,strip=()):
    v,t=mc(f,lo,hi,h);n=gnorm(f,v,.006);t=orient(v,t,n);simpan(nm,v,t,n,mat)
v,t=mc(kursi,(-.32,.05,-.50),(.32,1.20,.46),.0095);
# normal dihaluskan dari medan
n=gnorm(kursi,v,.009);t=orient(v,t,n)
# panel tengah (kain terang) vs tepi (gelap): garis jahitan
xx=v[:,0];yy=v[:,1];zz=v[:,2];fp_=.150-abs(xx)-.0*yy;dep=np.where((n[:,1]>.15)|(n[:,2]>.35)|(yy>.905),fp_+.02*(yy>.905),-1.);q=np.c_[v,n]
a_,b_=potong(np.c_[q,dep],t,lambda Q:Q[:,6]-.0018);simpan('kursi_tengah',a_[:,:3],b_,a_[:,3:6],'kainA')
a_,b_=potong(np.c_[q,dep],t,lambda Q:-Q[:,6]-.0018);simpan('kursi_tepi',a_[:,:3],b_,a_[:,3:6],'kainB')
v,t=mc(kursi0,(-.32,.05,-.50),(.32,1.20,.46),.0095);
# normal dihaluskan dari medan
n=gnorm(kursi0,v,.009);t=orient(v,t,n)
# panel tengah (kain terang) vs tepi (gelap): garis jahitan
xx=v[:,0];yy=v[:,1];zz=v[:,2];fp_=.150-abs(xx)-.0*yy;dep=np.where((n[:,1]>.15)|(n[:,2]>.35)|(yy>.905),fp_+.02*(yy>.905),-1.);q=np.c_[v,n]
a_,b_=potong(np.c_[q,dep],t,lambda Q:Q[:,6]-.0018);simpan('kosong_tengah',a_[:,:3],b_,a_[:,3:6],'kainA')
a_,b_=potong(np.c_[q,dep],t,lambda Q:-Q[:,6]-.0018);simpan('kosong_tepi',a_[:,:3],b_,a_[:,3:6],'kainB')
v2,t2=mc(lambda x,y,z:kursi(x,y,z)+.004,(-.32,.05,-.50),(.32,1.20,.46),.016);n2=gnorm(kursi,v2,.01);t2=orient(v2,t2,n2);simpan('kursi_dalam',v2,t2,n2,'benang')
# ================= dasbor (kerangka mobil) =================
DS=poly(halus([(.640,.905),(.72,.950),(.90,.985),(1.06,.985),(1.06,.56),(.84,.56),(.745,.63),(.690,.72),(.628,.825)],2),.004)
def dasbor(x,y,z):
    s=abs(x)/.78;d=smax(DS(z-.05*s**3,y+.02*s*s),abs(x)-.775,.03);k=rbox((x+.36,*rot(y,z,(.945,.700),.25)),(.185,.050,.095),.045);d=smin(d,k,.05);g=rbox((x+.36,*rot(y,z,(.915,.610),.25)),(.155,.050,.045),.035);d=smax(d,-g,.012)
    d=smax(d,-rbox((x-.42,y-.775,z-.635),(.235,.004,.07),.003),.004);return d
dua('dasbor',dasbor,(-.82,.50,.55),(.82,1.06,1.12),.0100,'dasbor')
buf=b'';M=[]
for nm,v,t,n,mat in OUT:
    d=dict(name=nm,mat=mat,nv=len(v),ni=int(t.size),p=len(buf));buf+=v.astype(np.float32).tobytes();d['n']=len(buf);buf+=np.c_[np.round(n*127),np.zeros(len(n))].astype(np.int8).tobytes();d['i']=len(buf);buf+=t.astype(np.uint32).tobytes();M.append(d)
open(K+'mobil.bin','wb').write(buf);json.dump(dict(parts=M,roda=dict(z=[ZA,ZB],y=YA,r=.315,lengkung=RA)),open(K+'mobil.json','w'));print(round(len(buf)/1e6,1),'MB',sum(len(o[2]) for o in OUT),'segitiga')
