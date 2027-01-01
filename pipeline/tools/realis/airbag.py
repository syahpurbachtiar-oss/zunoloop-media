# simulasi kantong udara pengemudi 67 L: 0-30 ms mengembang, lalu kepala+dada boneka masuk dan gas keluar lewat dua lubang belakang
import numpy as np,json,ctypes,sys
from scipy.spatial import Delaunay,cKDTree
L=ctypes.CDLL('./airbag.so');L.volume.restype=ctypes.c_float
fp=lambda a:a.ctypes.data_as(ctypes.POINTER(ctypes.c_float));ip=lambda a:a.ctypes.data_as(ctypes.POINTER(ctypes.c_int));cf=ctypes.c_float
K='/home/claude/zl/airbag/kit/';J=json.load(open(K+'orang/m_boneka.json'));BB=open(K+'orang/m_boneka.bin','rb').read()
st=J['setir'];C=np.array(st['c']);NS=np.array(st['n']);US=np.array(st['u']);RS,rS=st['R'],st['r'];XS=np.cross(US,NS);M=np.stack([XS,US,NS],1) # kolom = sumbu lokal
print('sumbu',XS.round(3))
# badan boneka per pose -> lokal setir
PB=[]
for pq in J['parts']:
    if pq['name'] in('sepatu','bidik','kaki','leher') or pq['nf']<2: continue
    P=np.frombuffer(BB,np.float32,pq['nv']*3*pq['nf'],pq['p']).reshape(pq['nf'],-1,3);N=np.frombuffer(BB,np.int8,pq['nv']*4*pq['nf'],pq['n']).reshape(pq['nf'],-1,4)[:,:,:3]/127.
    k=np.arange(0,pq['nv'],2);PB.append(((P[:,k]-C)@M,N[:,k]@M))
BP=np.concatenate([a for a,_ in PB],1).astype(np.float32);BN=np.concatenate([b for _,b in PB],1).astype(np.float32);BN/=np.linalg.norm(BN,axis=2,keepdims=True)+1e-9;print('titik badan',BP.shape)
cr=lambda a,b:a[...,0]*b[...,1]-a[...,1]*b[...,0]
R0,RM,h=.405,.048,.0140
def panel(hole):
    P=[(0,0)] if not hole else [];nr=int(round(2*np.pi*R0/h));P=[];a=np.arange(nr)/nr*2*np.pi;rim=np.c_[np.cos(a),np.sin(a)]*R0
    ii=np.arange(-44,45);X,Y=np.meshgrid(ii,ii);Q=np.c_[(X+.5*(Y%2)).ravel()*h,Y.ravel()*h*.866];r=np.hypot(Q[:,0],Q[:,1]);Q=Q[(r<R0-h*.6)&(r>(RM+h*.6 if hole else -1))]
    S=[rim,Q]
    if hole: b=np.arange(22)/22*2*np.pi;S.append(np.c_[np.cos(b),np.sin(b)]*RM)
    P=np.concatenate(S);T=Delaunay(P).simplices
    if hole: T=T[np.hypot(*P[T].mean(1).T)>RM*.98]
    a_=P[T];s=cr(a_[:,1]-a_[:,0],a_[:,2]-a_[:,0]);T[s<0]=T[s<0][:,::-1];return P,T,nr
Pf,Tf,nr=panel(False);Pb,Tb,_=panel(True)
mp=np.r_[np.arange(nr),np.arange(len(Pb)-nr)+len(Pf)];F=np.concatenate([Tf,mp[Tb][:,::-1]]).astype(np.int32);FL=np.concatenate([Pf,Pb[nr:]]);side=np.r_[np.ones(len(Pf)),-np.ones(len(Pb)-nr)];n=len(FL);print('verteks',n,'segitiga',len(F))
r=np.hypot(*FL.T);th=np.arctan2(FL[:,1],FL[:,0])
E=np.unique(np.sort(np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]),1),axis=0);rest=np.linalg.norm(FL[E[:,0]]-FL[E[:,1]],axis=1);ck=np.zeros(len(E))
# tekuk: pasangan diagonal antar segitiga
from collections import defaultdict
ed=defaultdict(list)
for t,f in enumerate(F):
    for i in range(3): ed[tuple(sorted((f[i],f[(i+1)%3])))].append(f[(i+2)%3])
Bq=np.array([v for v in ed.values() if len(v)==2]);bl=np.linalg.norm(FL[Bq[:,0]]-FL[Bq[:,1]],axis=1);ok=(side[Bq[:,0]]*side[Bq[:,1]]>0);Bq=Bq[ok];bl=bl[ok]
# tali penahan: pusat depan -> cincin mulut
iM=np.where((side<0)&(abs(r-RM)<1e-6))[0];iT=[];tl=[]
for k in range(16):
    a=k/16*2*np.pi;j=np.argmin(np.hypot(FL[:,0]-.085*np.cos(a),FL[:,1]-.085*np.sin(a))+(side<0)*9);q=iM[np.argmin(np.hypot(FL[iM,0]-RM*np.cos(a),FL[iM,1]-RM*np.sin(a)))];iT.append((j,q));tl.append(.335)
ci=np.concatenate([E,Bq,np.array(iT)]).astype(np.int32);cl=np.r_[rest,bl,tl].astype(np.float32);c_k=np.r_[np.zeros(len(E)),np.full(len(Bq),.25),np.zeros(len(iT))].astype(np.float32)
# acak urutan kendala supaya tidak condong
rng=np.random.default_rng(3);q=rng.permutation(len(ci));ci=ci[q].copy();cl=cl[q].copy();c_k=c_k[q].copy()
w=np.ones(n,np.float32);w[iM]=0
ZM,ZH,HUB=-.045,-.006,.064
tri=lambda u:abs(((u*2)%2)-1)
rf=.014+.044*tri(r/.062);x=np.c_[rf*np.cos(th),rf*np.sin(th),np.where(side>0,ZM+.014+.018*(1-r/R0),ZM+.002+.010*(r/R0))]+rng.normal(0,.0006,(n,3));x[iM]=np.c_[FL[iM],np.full(len(iM),ZM)]
x=x.astype(np.float32);v=np.zeros((n,3),np.float32)
area=np.abs(cr(FL[F[:,1]]-FL[F[:,0]],FL[F[:,2]]-FL[F[:,0]])).sum()/2;mass=area*.24/n;print('luas',area,'massa',mass*n)
gl=(M.T@np.array([0,-9.8,0])).astype(np.float32)
pose_t=lambda t:np.interp(t,[0,26,40,55,72,90,100,125,160,260,440],[0,0,.5,1.9,3.9,5.3,5.5,4.9,3.8,2.6,2.2])
BEBAS='bebas' in sys.argv;NM='airbag_b' if BEBAS else 'airbag'
frames=[];tm=list(range(0,41))+list(range(43,101,3))+list(range(104,201,6))+list(range(212,441,12));tm=tm[:55] if BEBAS else tm;Vg=0.;Vf=.067;p=0;pr=0.;t=0.;dt=1e-4;log=[]
for k,T in enumerate(tm):
    while t<T-1e-6:
        pp=pose_t(t);i=int(min(6,pp));a=pp-i;B=np.ascontiguousarray(BP[i]*(1-a)+BP[i+1]*a).astype(np.float32);Nn=np.ascontiguousarray(BN[i]*(1-a)+BN[i+1]*a).astype(np.float32)
        V=max(float(L.volume(fp(x),ip(F),len(F))),.0006);
        if t<30: Vg+=Vf*1.22/28.*(dt*1000*5) if t<28 else 0
        pr=float(np.clip(36e3*(Vg/V-1),0,34e3))
        if t>34: Vg-=(.00016*np.sqrt(pr/1000.)+.00003)*(dt*1000*5)
        if t>120 and V>.016: pr=-min(1,(t-120)/80)*420.
        L.sim(fp(x),fp(v),fp(w),n,ip(ci),fp(cl),fp(c_k),len(ci),ip(F),len(F),cf(pr),cf(mass),fp(B),fp(Nn),0 if BEBAS else len(B),fp(gl),cf(dt),5,14,cf(.985),cf(75.),cf(RS),cf(rS),cf(HUB),cf(ZH),cf(ZM),cf(.005),cf(.35));t+=dt*1000*5
    frames.append(x.copy());V=float(L.volume(fp(x),ip(F),len(F)))
    if T%5==0 or T>40: print(T,'V=%.1f L'%(V*1000),'p=%.1f kPa'%(pr/1000),'z',x[:,2].min().round(3),x[:,2].max().round(3),'r',np.hypot(x[:,0],x[:,1]).max().round(3),'pose',round(float(pose_t(T)),2),flush=True)
X=np.stack(frames)
def nor(x):
    a=np.cross(x[F[:,1]]-x[F[:,0]],x[F[:,2]]-x[F[:,0]]);N=np.zeros_like(x)
    for j in range(3): np.add.at(N,F[:,j],a)
    return N/(np.linalg.norm(N,axis=1,keepdims=True)+1e-12)
NN=np.stack([nor(f) for f in X]);lo,hi=X.min((0,1)),X.max((0,1));Q=np.round((X-lo)/(hi-lo)*65535).astype(np.uint16)
buf=F.astype(np.uint16).tobytes()+(b'\0\0' if F.size%2 else b'');o=dict(n=n,nf=len(X),ni=int(F.size),i=0,p=len(buf));buf+=Q.tobytes();buf+=b'\0'*((4-len(buf)%4)%4);o['nr']=len(buf);buf+=np.round(NN*127).astype(np.int8).tobytes();buf+=b'\0'*((4-len(buf)%4)%4);o['uv']=len(buf);buf+=np.c_[FL,side].astype(np.float32).tobytes()
o.update(lo=lo.tolist(),hi=hi.tolist(),t=tm,pose=[float(pose_t(T)) for T in tm],c=C.tolist(),n3=NS.tolist(),u=US.tolist(),x=XS.tolist(),R0=R0,hub=HUB,zmulut=ZM)
open(K+NM+'.bin','wb').write(buf);json.dump(o,open(K+NM+'.json','w'));print('simpan',round(len(buf)/1e6,2),'MB')
