import numpy as np,ctypes
from mh import *
from scipy.spatial.transform import Rotation as Rot
from scipy.spatial import cKDTree
u=lambda a:np.asarray(a,float)/np.linalg.norm(a)
aa=lambda ax,deg:Rot.from_rotvec(u(ax)*np.radians(deg)).as_matrix()
def frame(d,n): # kolom: d, n(tegak lurus d), d x n
    d=u(d);n=np.asarray(n,float);n=u(n-d*n.dot(d));return np.c_[d,n,np.cross(d,n)]
def body_faces(): return B.F[B.G=='body']
class Char:
    def __init__(s,V):
        s.V0=V;s.H,s.T=jpos(V);s.i=B.idx;s.reset()
        s.hand={}
        for q in 'LR':
            H=lambda n:s.H[s.i[n+'.'+q]];T=lambda n:s.T[s.i[n+'.'+q]]
            wr=H('wrist');mid=H('finger3-1');fd=u(mid-wr);side=u(H('finger2-1')-H('finger5-1'));side=u(side-fd*side.dot(fd));pn=np.cross(fd,side)*(1 if q=='L' else -1)
            # telapak: sisi tempat jari menekuk (jempol lebih ke sana)
            if (H('finger1-3')-wr).dot(pn)<0: pn=-pn
            s.hand[q]=dict(fd=fd,side=side,palm=pn)
    def reset(s): s.L=[np.eye(3) for _ in B.order];s.root=np.zeros(3)
    def fk(s):
        n=len(B.order);R=np.zeros((n,3,3));P=np.zeros((n,3))
        for b in range(n):
            p=B.par[b]
            if p<0: R[b]=s.L[b];P[b]=s.H[b]+s.root
            else: R[b]=R[p]@s.L[b];P[b]=P[p]+R[p]@(s.H[b]-s.H[p])
        s.R,s.P=R,P;return R,P
    def G(s,b): return s.R[s.i[b]]
    def setG(s,b,R): # tetapkan orientasi global tulang b
        s.fk();j=s.i[b];p=B.par[j];s.L[j]=(s.R[p].T if p>=0 else np.eye(3))@R;s.fk()
    def rot(s,b,ax,deg): # putar lokal terhadap sumbu global saat ini
        s.fk();s.setG(b,aa(ax,deg)@s.G(b))
    def skin(s,V=None,W=None):
        s.fk();V=s.V0 if V is None else V;W=B.W if W is None else W;o=np.zeros_like(V)
        for b in np.unique(np.nonzero(W)[1]):
            w=W[:,b];k=w>0;o[k]+=w[k,None]*((V[k]-s.H[b])@s.R[b].T+s.P[b])
        return o
    def pos(s,b,tail=False):
        s.fk();j=s.i[b];return s.P[j]+(s.R[j]@(s.T[j]-s.H[j]) if tail else 0)
    # lengan: IK dua ruas + orientasi tangan
    def arm(s,q,wrist,pole,fd,palm,clav=0,clavf=0):
        n=lambda b:b+'.'+q;sg=1 if q=='L' else -1
        if clav: s.rot(n('clavicle'),[0,0,1],sg*clav)
        if clavf: s.rot(n('clavicle'),[0,1,0],-sg*clavf)
        s.fk();S=s.pos(n('upperarm01'));h=s.H;e0=h[s.i[n('lowerarm01')]];w0=h[s.i[n('wrist')]];s0=h[s.i[n('upperarm01')]]
        a=np.linalg.norm(e0-s0);b=np.linalg.norm(w0-e0);wrist=np.asarray(wrist,float);d=wrist-S;D=np.linalg.norm(d)
        if D>(a+b)*.998: d*=(a+b)*.998/D;D=(a+b)*.998;print('  jangkauan mentok',q)
        x=(a*a-b*b+D*D)/(2*D);y=np.sqrt(max(a*a-x*x,0));dn=d/D;pl=np.asarray(pole,float);pl=u(pl-dn*pl.dot(dn));E=S+dn*x+pl*y;Wp=S+d
        # bidang siku saat istirahat: engsel dari geometri tangan
        hd=s.hand[q];hinge0=u(np.cross(e0-s0,w0-e0)) if np.linalg.norm(np.cross(u(e0-s0),u(w0-e0)))>.05 else hd['side'];hinge=u(np.cross(E-S,Wp-E))
        Ru=frame(E-S,hinge)@frame(e0-s0,hinge0).T;Rl=frame(Wp-E,hinge)@frame(w0-e0,hinge0).T
        for b_ in('upperarm01','upperarm02'): s.setG(n(b_),Ru)
        s.setG(n('lowerarm01'),Rl)
        Rh=frame(fd,palm)@frame(hd['fd'],hd['palm']).T
        # puntiran lengan bawah: selisih putaran tangan terhadap Rl sepanjang sumbu lengan bawah
        ax=u(Wp-E);rel=Rot.from_matrix(Rh@Rl.T).as_quat();v=rel[:3];tw=2*np.arctan2(v.dot(ax),rel[3]);tw=(tw+np.pi)%(2*np.pi)-np.pi
        s.setG(n('lowerarm01'),aa(ax,np.degrees(tw)*.35)@Rl);s.setG(n('lowerarm02'),aa(ax,np.degrees(tw)*.85)@Rl);s.setG(n('wrist'),Rh)
        bend=np.degrees(np.arccos(np.clip(u(fd).dot(ax),-1,1)));elb=180-np.degrees(np.arccos(np.clip(u(S-E).dot(u(Wp-E)),-1,1)))
        s.info=dict(puntir=round(np.degrees(tw)),pergelangan=round(bend),siku=round(elb));return s.info
    def finger(s,q,f,flex,spread=0):
        """flex: derajat (mcp,pip,dip); f=2..5"""
        n=lambda k:f'finger{f}-{k}.{q}';s.fk()
        for k in(1,2,3):
            R=s.G(f'wrist.{q}') if k==1 else s.G(n(k-1));d0=s.T[s.i[n(k)]]-s.H[s.i[n(k)]];pn=s.hand[q]['palm'];ax=np.cross(d0,pn);ax=u(ax)
            Rp=s.R[B.par[s.i[n(k)]]];s.L[s.i[n(k)]]=aa(ax,flex[k-1])@(aa(pn,spread) if k==1 else np.eye(3));s.fk()
    def thumb(s,q,opp=0,abd=0,mcp=0,ip=0):
        """opp: putar jempol ke depan telapak; abd: menjauh/mendekat telunjuk; mcp/ip tekuk"""
        h=s.hand[q];fd,side,pn=h['fd'],h['side'],h['palm'];n=lambda k:f'finger1-{k}.{q}';sg=1 if q=='L' else -1
        d0=s.T[s.i[n(1)]]-s.H[s.i[n(1)]]
        s.L[s.i[n(1)]]=aa(fd,-sg*opp)@aa(pn,sg*abd)
        fl=u(np.cross(s.T[s.i[n(2)]]-s.H[s.i[n(2)]],-side*.75+pn*.55))
        s.L[s.i[n(2)]]=aa(fl,mcp);s.L[s.i[n(3)]]=aa(fl,ip);s.fk()
    def relax(s,q,k=1.):
        for f,a in((2,(12,18,10)),(3,(16,22,12)),(4,(20,26,14)),(5,(24,28,15))): s.finger(q,f,[x*k for x in a],{2:-3,3:0,4:2,5:5}[f]*(1 if q=='L' else -1))
        s.thumb(q,14,-10,10,12)
_c=ctypes.CDLL('/home/claude/tubuh/cloth.so')
def fp(a,t=ctypes.c_float): return a.ctypes.data_as(ctypes.POINTER(t))
class Cloth:
    def __init__(s,V,F,pin,ease=1.03,bend=.12,scale=None):
        """V posisi awal (di luar badan), F quad; pin: massa-balik 0 utk titik yg ikut badan"""
        s.F=F;s.n=len(V);E=np.sort(np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,3]],F[:,[3,0]]]),1);E=np.unique(E[E[:,0]!=E[:,1]],axis=0)
        D=np.concatenate([F[:,[0,2]],F[:,[1,3]]]);A=sp.csr_matrix((np.ones(2*len(E)),(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),(s.n,s.n))
        # tekuk: pasangan tetangga-berseberangan lewat satu titik
        Bn=[];nb=np.split(A.indices,A.indptr[1:-1])
        fs=[set() for _ in range(s.n)]
        for f in F:
            for v in f: fs[v].update(f)
        for v in range(s.n):
            q=nb[v]
            for a in range(len(q)):
                for b in range(a+1,len(q)):
                    if len(q)==4 and not any((q[a] in g and q[b] in g) for g in ()):
                        pa,pb=V[q[a]]-V[v],V[q[b]]-V[v]
                        if pa.dot(pb)<-.6*np.linalg.norm(pa)*np.linalg.norm(pb): Bn.append((q[a],q[b]))
        Bn=np.array(Bn) if Bn else np.zeros((0,2),int);C=np.concatenate([E,D,Bn]);L=np.linalg.norm(V[C[:,0]]-V[C[:,1]],axis=1);e=ease if np.isscalar(ease) else .5*(ease[C[:,0]]+ease[C[:,1]])
        s.ci=C.astype(np.int32);s.cl=(L*e).astype(np.float32);s.ck=np.r_[np.full(len(E),.9),np.full(len(D),.45),np.full(len(Bn),bend)].astype(np.float32)
        r=np.random.default_rng(1).permutation(len(C));s.ci=np.ascontiguousarray(s.ci[r]);s.cl=s.cl[r];s.ck=s.ck[r];s.w=np.where(pin,0,1).astype(np.float32);s.x=np.ascontiguousarray(V.astype(np.float32));s.v=np.zeros_like(s.x);s.pin=pin
    def step(s,BV,BN,pinpos=None,sub=2,it=10,eps=.004,g=9.8,damp=.97,dt=1/120,fric=.5):
        if pinpos is not None: s.x[s.pin]=pinpos[s.pin]
        a=np.ascontiguousarray(BV.astype(np.float32));b=np.ascontiguousarray(BN.astype(np.float32));f=ctypes.c_float
        _c.step(fp(s.x),fp(s.v),fp(s.w),s.n,fp(s.ci,ctypes.c_int),fp(s.cl),fp(s.ck),len(s.cl),fp(a),fp(b),len(a),f(eps),f(g),f(damp),sub,it,f(dt),f(fric))
