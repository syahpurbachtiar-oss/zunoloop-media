# boneka uji tabrak (gaya Hybrid III): kepala vinil halus, leher karet bercincin, kaus + celana pendek ketat, tanda bidik kuning-hitam. python3 boneka.py [nama]
import sys;sys.argv=['x','tak-ada']
import sopir as SP
from sopir import *
from scipy.sparse import coo_matrix
P=SP.ORG_P;W_=Civil(P,yh=.50);SP.W_=W_;c=W_.c
muka(W_,{'eye-left-closure':1.,'eye-right-closure':1.})
V=W_.Vb.copy();F=W_.F1;n=len(V);bi=lambda k:c.i[k];H=c.H
Wn=W_.W1;wh=Wn[:,bi('head')]+sum(Wn[:,bi(b)] for b in B.order if any(k in b for k in('jaw','eye','oris','tongue','orbicularis','levator','temporalis','oculi','risorius','special')))
E_=np.concatenate([F[:,[i,(i+1)%4]] for i in range(4)]);A=coo_matrix((np.ones(len(E_)*2),(np.r_[E_[:,0],E_[:,1]],np.r_[E_[:,1],E_[:,0]])),(n,n)).tocsr();dg=np.maximum(np.asarray(A.sum(1)).ravel(),1)
def lap(V,w,k):
    for _ in range(k):V=V+(A@V/dg[:,None]-V)*.62*w;V=V-(A@V/dg[:,None]-V)*.60*w
    return V
yc=H[bi('head')][1];hw=np.clip((V[:,1]-(yc-.03))/.04,0,1)[:,None]*(wh[:,None]>.3)
# pecah telinga dan detail mata-bibir: haluskan kuat, lalu tarik hidung kembali separuh
V0=V.copy();ek=np.exp(-((abs(V[:,0])-.072)/.018)**2)*(abs(V[:,2]-H[bi('head')][2]-.01)<.05)*(V[:,1]<yc+.12)
V=lap(V,hw,60);V=V+(A@V/dg[:,None]-V)*.6*hw
for _ in range(26):V=V+(A@V/dg[:,None]-V)*.5*hw*(ek[:,None]>.15)
eyY=H[bi('eye.L')][1];em=np.exp(-((V[:,1]-eyY)/.022)**2)*(V[:,2]>H[bi('head')][2]+.03)
mm=np.exp(-((V[:,1]-c.pos('oris05')[1])/.016)**2)*(V[:,2]>H[bi('head')][2]+.04)
for _ in range(60):V=V+(A@V/dg[:,None]-V)*.5*hw*((em+mm).clip(0,1)[:,None])
m=hw[:,0]>.95;print('kepala verteks',m.sum(),V0[m].min(0).round(3),V0[m].max(0).round(3),V[m].min(0).round(3),V[m].max(0).round(3))
# badan: haluskan otot, tambah tebal baju
tor=np.clip(sum(Wn[:,bi(b)] for b in B.order if b.startswith(('spine','root','breast','pelvis','clav','shoulder'))),0,1)[:,None];V=lap(V,tor*(1-hw),25)
def clip(Q,T,fs):
    """Q = n x k atribut, T segitiga, fs = kolom skalar di Q (>=0 dipertahankan); potong tepat di f=0 supaya tepi licin"""
    for col in fs:
        f=Q[:,col];ins=f>=0;k=ins[T].sum(1);new=[];add=[];cache={};nq=len(Q)
        def ed(a,b):
            key=(min(a,b),max(a,b))
            if key not in cache: t=f[a]/(f[a]-f[b]);add.append(Q[a]*(1-t)+Q[b]*t);cache[key]=nq+len(add)-1
            return cache[key]
        for tr in T[(k>0)&(k<3)]:
            p=[]
            for i in range(3):
                a,b=int(tr[i]),int(tr[(i+1)%3])
                if ins[a]: p.append(a)
                if ins[a]!=ins[b]: p.append(ed(a,b))
            for i in range(1,len(p)-1): new.append([p[0],p[i],p[i+1]])
        if add: Q=np.concatenate([Q,np.array(add)])
        T=np.concatenate([T[k==3],np.array(new,int).reshape(-1,3)])
    v=np.unique(T);r=np.full(len(Q),-1);r[v]=np.arange(len(v));return Q[v],r[T]

bw=lambda *p:sum(Wn[:,bi(b)] for b in B.order if b.startswith(p))
uaL=H[bi('upperarm01.L')];eL=H[bi('lowerarm01.L')];Vm=V*np.c_[np.sign(V[:,0])+(V[:,0]==0),np.ones(n),np.ones(n)];s_=((Vm-uaL)@(eL-uaL))/((eL-uaL)@(eL-uaL))
lg=H[bi('upperleg01.L')];kn=H[bi('lowerleg01.L')];an=H[bi('foot.L')];wa=bw('upperarm','lowerarm','wrist','meta','finger')
isA=(abs(V[:,0])>abs(uaL[0])-.02)&(V[:,1]>lg[1]-.5)&(wa>.05)
lenganf=np.where(isA,s_-.56,-1.);zz=V[:,2]-H[bi('neck01')][2];zh=V[:,2]-hd0[2] if 0 else V[:,2]-H[bi('head')][2]
kerah=(H[bi('neck01')][1]+.028-.42*zz)-V[:,1]
kepala=np.where(isA,-1.,V[:,1]-(yc-.030-.80*zh))
ypha=kn[1]+(lg[1]-kn[1])*.45
# sepatu: haluskan jari kaki
fw_=np.clip((an[1]+.05-V[:,1])/.03,0,1)[:,None]*(~isA)[:,None];V=V+(lap(V,fw_,1)-V)
for _ in range(90):V=V+(A@V/dg[:,None]-V)*.6*fw_*(V[:,2:3]>an[2]+.03)
W_.Vb=V;T0=np.concatenate([F[:,[0,1,2]],F[:,[0,2,3]]]);K=Wn.shape[1]
Q0=np.concatenate([V,Wn,kepala[:,None],-lenganf[:,None],lenganf[:,None],kerah[:,None],(V[:,1]-(lg[1]+.005))[:,None],((lg[1]+.035)-V[:,1])[:,None],(V[:,1]-ypha)[:,None],((ypha+.03)-V[:,1])[:,None],(V[:,1]-(an[1]+.050))[:,None],((an[1]+.060)-V[:,1])[:,None]],1);c0=3+K
k_=dict(kepala=c0,bukanlengan=c0+1,lengan=c0+2,kerah=c0+3,ataspinggul=c0+4,bawahpinggang=c0+5,ataspaha=c0+6,bawahpaha=c0+7,atasmata=c0+8,bawahmata=c0+9)
bukan=(~isA);T_ba=T0[bukan[T0].all(1)];T_a=T0[(wa[T0]>.02).all(1)]
VIN=(.66,.43,.24)
parts=[('kepala',T0,['kepala'],0,'kulit',VIN),('lengan',T_a,['lengan'],0,'kulit',VIN),('kaki',T_ba,['bawahpaha','atasmata'],0,'kulit',VIN),('kaus',T0,['kerah','ataspinggul'],.0055,'kain',(.16,.30,.52)),('celana',T_ba,['bawahpinggang','ataspaha'],.0078,'kain',(.035,.040,.052))]
PT=[]
for nm,T,fs,off,mat,col in parts:
    if nm=='kaus': # badan + lengan pendek: lengan dipotong di tengah lengan atas
        qk=Q0.copy();qk[:,k_['ataspinggul']]=np.where(isA,1,qk[:,k_['ataspinggul']]);qk[:,k_['bukanlengan']]=np.where(isA,.60-s_,1);q,t=clip(qk,T,[k_['kerah'],k_['ataspinggul'],k_['bukanlengan']])
    else: q,t=clip(Q0,T,[k_[x] for x in fs])
    print(nm,len(q),len(t));PT.append((nm,q,t,off,mat,col))
# tanda bidik
def bidik(bone,o,dirx,r):
    """cakram kuning-hitam 4 kuadran menempel di kulit istirahat; o=(y,z) pusat, dirx=sisi"""
    k=(V[:,0]*dirx>0)&(np.hypot(V[:,1]-o[0],V[:,2]-o[1])<r*1.9);Q=V[k];P_=[];C_=[];I=[]
    from scipy.interpolate import RBFInterpolator as RB
    q_=np.argsort(-Q[:,0]*dirx);Q=Q[Q[:,0]*dirx>np.percentile(Q[:,0]*dirx,35)];g=RB(Q[:,1:],Q[:,0],smoothing=1e-5,neighbors=40)
    for q in range(4):
        b0=len(P_);NR,NA=8,10
        for i in range(NR+1):
            for j in range(NA+1):
                a=(q+j/NA)*np.pi/2;rr=r*i/NR;y,z=o[0]+rr*np.sin(a),o[1]+rr*np.cos(a);P_.append([float(g([[y,z]])[0])+dirx*.0030,y,z]);C_.append((.82,.56,.02) if q%2==0 else (.012,.012,.013))
        for i in range(NR):
            for j in range(NA):
                a_=b0+i*(NA+1)+j;t=[a_,a_+1,a_+NA+2,a_+NA+1];I.append(t if dirx<0 else t[::-1])
    return np.array(P_),np.array(I),np.array(C_),bone
hd=H[bi('head')];BD=[];
for s in(1,-1): BD.append(bidik('head',(hd[1]+.084,hd[2]-.004),s,.027))
# leher karet
def leher():
    a=c.pos('neck01')+c.G('neck01')@np.array([0,-.035,-.004]);b=c.pos('neck02');d=c.pos('head')+c.G('head')@np.array([0,.045,.012]);NT,NA=96,40;P_=[]
    Ra,Rb=c.G('neck01'),c.G('head')
    for i in range(NT+1):
        t=i/NT;p=(1-t)**2*a+2*t*(1-t)*(2*b-.5*(a+d))+t*t*d;tg=u(2*(1-t)*((2*b-.5*(a+d))-a)+2*t*(d-(2*b-.5*(a+d))));x=u(np.cross(Ra@np.array([0,0,1]),tg)*-1) if 0 else u(Ra[:,0]-tg*(Ra[:,0]@tg));z=np.cross(x,tg);f=(t*5.5)%1;rr=.0485 if f<.68 else .0395;e=.06;rr=.0395+.009*np.clip(min(f/e,(.68-f)/e),0,1) if f<.68 else .0395
        for j in range(NA): q=j/NA*2*np.pi;P_.append(p+rr*(np.cos(q)*x+np.sin(q)*z))
    return np.array(P_)
NT,NA=96,40;LF=np.array([[i*NA+j,(i)*NA+(j+1)%NA,(i+1)*NA+(j+1)%NA,(i+1)*NA+j] for i in range(NT) for j in range(NA)])[:,::-1]
pose=SP.POSE;out=[];met=[]
badan(c,0,0,4);S=c.pos('upperarm01.L');C=np.array([0,S[1]-.180,S[2]+.515]);print('setir',C)
for j,(th,mj,lh,lp) in enumerate(pose):
    badan(c,th,mj,lh);base=cp(c)
    if j==0: pegang(c,C,base)
    else:
        S_=c.pos('upperarm01.L');g0=C+RS*(.97*np.array([1.,0,0])+.24*US)+NS*.02;tj=np.array([.36,S_[1]-.17,C[2]+.10]);w=g0*(1-lp)+tj*lp;w=w+np.array([.05*np.sin(np.pi*lp),0,-.06*(1-lp)])
        c.arm('L',w,[.9,-.8,-.2],u([-.15*(1-lp)+.05,.05-.35*lp,1]),u([-.9+.5*lp,-.5*lp-.1,0.05]),clav=0);c.relax('L',1.5-.7*lp);cermin(c)
    fr={}
    for nm,q,t,off,mat,col in PT: X=c.skin(q[:,:3],q[:,3:3+K]);N=normals(X,np.c_[t,t[:,2]]);fr[nm]=X+N*off;fr['n_'+nm]=N
    SPT=SPT if j else Sepatu(c);SPT.snap(c,fr);fr['leher']=leher();fr['bidik']=np.concatenate([(q-c.H[c.i[b]])@c.G(b).T+c.pos(b) for q,_,_,b in BD]);out.append(fr);met.append({**sendi(c),'Rk':c.G('head').round(5).tolist()});print(j,c.pos('head').round(3),flush=True)
p=bake.Pack('m_boneka');g=lambda k:[q[k] for q in out]
for nm,q,t,off,mat,col in PT: p.add(nm,g(nm),t,np.tile(col,(len(q),1)),np.ones(len(q)),N=g('n_'+nm),mat=mat)
SPT.add(p,g)
p.add('leher',g('leher'),LF,np.tile((.020,.020,.021),(len(out[0]['leher']),1)),np.ones(len(out[0]['leher'])),mat='karet')
I=[];o=0
for q,f,_,_ in BD: I.append(f+o);o+=len(q)
p.add('bidik',g('bidik'),np.concatenate(I),np.concatenate([q[2] for q in BD]),np.ones(o),mat='kulithitam')
p.meta=dict(leher=met[0]['neck01'],kepala=met[0]['head'],sendi={k:v for k,v in met[0].items() if k!='Rk'},sendiK=met,setir=dict(c=C.tolist(),n=NS.tolist(),u=US.tolist(),R=RS,r=rS));p.save()
