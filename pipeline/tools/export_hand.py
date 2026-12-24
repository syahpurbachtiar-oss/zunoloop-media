"""Ekspor tangan anatomis MakeHuman (CC0) -> kit/hand_data.js. Bingkai: pergelangan di (0,0,0), jari ke -y, telapak ke -z, tangan KIRI (jempol ke -x).
Satuan: panjang tangan (pergelangan -> ujung jari tengah) = 1."""
import json,os,sys,base64,numpy as np,scipy.sparse as sp
from scipy.spatial.transform import Rotation as Rot
D='/home/claude/aset/makehuman/makehuman/data/'
V=[];F=[];G=[];g=None
for l in open(D+'3dobjs/base.obj'):
    p=l.split()
    if not p: continue
    if p[0]=='v': V.append([float(x) for x in p[1:4]])
    elif p[0]=='g': g=p[1]
    elif p[0]=='f':
        f=[int(q.split('/')[0])-1 for q in p[1:]]
        if len(f)==3: f.append(f[2])
        F.append(f);G.append(g)
V=np.array(V);F=np.array(F);G=np.array(G);rig=json.load(open(D+'rigs/default.mhskel'));bones,joints=rig['bones'],rig['joints']
WJ=json.load(open(D+'rigs/default_weights.mhw'))['weights']
def tgt(p):
    f=D+'targets/'+p+'.target';o=np.zeros_like(V)
    if not os.path.exists(f): print('TIDAK ADA',p);return o
    for l in open(f):
        q=l.split()
        if len(q)==4 and q[0][0]!='#': o[int(q[0])]=[float(x) for x in q[1:]]
    return o
def person(gender,age,muscle=.5,race='asian'):
    if age<.5: A={'child':(.5-age)/.3125,'young':1-(.5-age)/.3125}
    else: A={'young':1-(age-.5)*2,'old':(age-.5)*2}
    X=V.copy()
    for g,x in(('male',gender),('female',1-gender)):
        for a,y in A.items():
            if x*y<1e-6: continue
            X+=x*y*tgt(f'macrodetails/{race}-{g}-{a}')
            for m,z in(('averagemuscle',1-abs(2*muscle-1)),('maxmuscle',max(0,2*muscle-1)),('minmuscle',max(0,1-2*muscle))):
                if z>1e-6: X+=x*y*z*tgt(f'macrodetails/universal-{g}-{a}-{m}-averageweight')
    return X*.1
sys.path.insert(0,'.');from cc import cc,normals
u=lambda a:np.asarray(a,float)/np.linalg.norm(a)
BN=['w']+[f'{f}{k}' for f in range(1,6) for k in(1,2,3)] # 0 pergelangan, 1..15 ruas jari
def hand(X,top=.42):
    H=lambda b:X[joints[bones[b+'.L']['head']]].mean(0);T=lambda b:X[joints[bones[b+'.L']['tail']]].mean(0)
    W=np.zeros((len(X),16));arm=np.zeros(len(X))
    for b,l in WJ.items():
        if not b.endswith('.L'): continue
        n=b[:-2];j=None
        if n.startswith('finger'): f,k=n[6:].split('-');j=1+(int(f)-1)*3+int(k)-1
        elif n=='wrist' or n.startswith('metacarpal'): j=0
        elif n.startswith('lowerarm'): j=0;[arm.__setitem__(v,arm[v]+x) for v,x in l]
        if j is not None:
            for v,x in l: W[v,j]+=x
    t=W.sum(1);wr=H('wrist');L=np.linalg.norm(H('finger3-1')-wr)+sum(np.linalg.norm(T(f'finger3-{k}')-H(f'finger3-{k}')) for k in(1,2,3))
    fd=u(H('finger3-1')-wr);side=u(H('finger2-1')-H('finger5-1'));side=u(side-fd*side.dot(fd));pn=np.cross(fd,side);pn=pn if (H('finger1-3')-wr).dot(pn)>0 else -pn
    R=np.c_[np.cross(fd,pn),-fd,-pn];print('det',round(np.linalg.det(R),3),'jempol x',((H('finger1-3')-wr)@R)[0]>0)
    q=lambda P:((P-wr)@R)/L
    b=(G=='body');f=F[b];P=q(X);keep=((W[f].sum(2)>.5).all(1))&(P[f][:,:,1].max(1)<top);f=f[keep];v,i=np.unique(f,return_inverse=True);f=i.reshape(f.shape)
    w=W[v]/W[v].sum(1,keepdims=True);S=sp.identity(len(v),format='csr')
    for _ in range(1): s,f=cc(f,S.shape[0]);S=s@S
    p=S@P[v];w=S@w
    J=np.array([[0,0,0]]+[q(H(f'finger{a}-{k}')) for a in range(1,6) for k in(1,2,3)]);E=np.array([q(T(f'finger{a}-3')) for a in range(1,6)])
    N=normals(p,f);col=np.ones((len(p),3))
    def mul(m,k): col[:]=col*(1+(np.array(k)-1)*np.clip(m,0,1)[:,None])
    palm=-N[:,2];h=np.clip((.12-p[:,1])/.12,0,1);mul(h*np.clip(palm*1.6,0,1),[1.10,1.05,1.03]);s=1/.185 # meter -> satuan tangan
    nail=np.zeros(len(p))
    for a in range(5):
        for k in(1,2):
            c=J[1+a*3+k];r=np.linalg.norm(p-c,axis=1);mul(np.exp(-(r/(.0085*s))**2)*np.clip(-palm+.2,0,1),[.93,.84,.80])
        if a: c=J[1+a*3];r=np.linalg.norm(p-c,axis=1);mul(np.exp(-(r/(.012*s))**2)*np.clip(-palm,0,1),[.97,.90,.87])
        r=np.linalg.norm(p-E[a],axis=1);mul(np.exp(-(r/(.010*s))**2),[1.05,.95,.93])
        h0=J[3+a*3];ax=u(E[a]-h0);ln=np.linalg.norm(E[a]-h0);z=np.array([0,0,-1.]);sx=np.array([-1.,0,0]);pp=z if a else u(z*.45-sx*.8);bk=-u(pp-ax*pp.dot(ax));sd=np.cross(ax,bk);Q=p-h0;t_=Q@ax/ln;x_=Q@sd;rad=np.linalg.norm(p-(h0+E[a])/2,axis=1)<ln*1.2;m=rad&(t_>.3)&(t_<.9);hw=np.percentile(abs(x_[m]),92)
        nail=np.maximum(nail,np.clip((N@bk-.35)*5,0,1)*np.clip((t_-.42)*14,0,1)*np.clip((1.12-t_)*14,0,1)*np.clip((.80-abs(x_)/hw)*9,0,1)*rad)
    # radius ruas (untuk uji sentuh)
    rad=[]
    for a in range(5):
        for k in range(3):
            A=J[1+a*3+k];Bq=J[2+a*3+k] if k<2 else E[a];d=u(Bq-A);m=w[:,1+a*3+k]>.7;Q=p[m]-A;t_=Q@d;o=Q-np.outer(t_,d);rad.append(float(np.median(np.linalg.norm(o,axis=1))))
    return dict(p=p,f=f,w=w,J=J,E=E,c=col,n=nail,r=rad,L=L)
def pack(h):
    o={};n=len(h['p']);b=lambda a:base64.b64encode(a.tobytes()).decode()
    s=np.abs(h['p']).max();o['s']=float(s/32767);o['p']=b(np.round(h['p']/o['s']).astype('<i2'));o['n']=n
    f=h['f'];t=np.concatenate([f[:,[0,1,2]],f[:,[0,2,3]]]);o['i']=b(t.astype('<u2'))
    ix=np.argsort(-h['w'],1)[:,:4];w=np.take_along_axis(h['w'],ix,1);w/=w.sum(1,keepdims=True);o['wi']=b(ix.astype('u1'));o['wv']=b(np.round(w*255).astype('u1'))
    o['c']=b(np.clip(h['c']*180,0,255).astype('u1'));o['k']=b(np.round(h['n']*255).astype('u1'));o['J']=np.round(h['J'],5).tolist();o['E']=np.round(h['E'],5).tolist();o['r']=[round(x,5) for x in h['r']];return o
out={}
for n,(g_,a_,m_) in dict(pria=(1,.5,.55),wanita=(0,.5,.45),anak=(.5,.22,.45)).items():
    h=hand(person(g_,a_,m_),.42);out[n]=pack(h);p=h['p'];mid=p[(p[:,1]<-.30)&(p[:,1]>-.42)];print(n,len(p),'panjang m',round(h['L'],3),'lebar telapak/panjang',round(np.ptp(mid[:,0]),2),'ruas tengah',[round(float(np.linalg.norm(q)),3) for q in(h['J'][8]-h['J'][7],h['J'][9]-h['J'][8],h['E'][2]-h['J'][9])],'jari r',[round(x,3) for x in h['r'][6:9]])
open(sys.argv[1],'w').write('// Tangan anatomis dari MakeHuman (CC0), dibuat oleh pipeline/tools/export_hand.py. Jangan diedit tangan.\nexport const HAND='+json.dumps(out,separators=(',',':'))+';\n');print(os.path.getsize(sys.argv[1])//1024,'KB')
