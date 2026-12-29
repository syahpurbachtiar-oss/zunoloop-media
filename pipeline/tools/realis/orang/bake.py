from scipy.spatial import cKDTree
import sys,json,struct,os,time
from hold2 import *
OUT='/home/claude/tubuh/aset/';os.makedirs(OUT,exist_ok=True)
FACE=[b for b in B.order if b=='head' or b.startswith(('jaw','levator','oculi','orbicularis','oris','risorius','special','temporalis','tongue','eye'))]
def headw(W): return np.clip(W[:,[B.idx[b] for b in FACE]].sum(1)+.72*W[:,B.idx['neck03']]+.45*W[:,B.idx['neck02']]+.2*W[:,B.idx['neck01']],0,1)
class Pack:
    def __init__(s,name): s.name=name;s.parts=[];s.buf=bytearray();s.meta={}
    def add(s,name,frames,F,color=None,hw=None,uv=None,N=None,mat='kain'):
        """frames: daftar posisi (topologi sama)"""
        F=np.asarray(F);I=tri(F) if F.shape[1]==4 else F;n=len(frames[0]);d=dict(name=name,mat=mat,nv=n,nf=len(frames),ni=int(I.size))
        def w(a): 
            while len(s.buf)%4: s.buf.append(0)
            o=len(s.buf);s.buf.extend(a.tobytes());return o
        d['i']=w(I.astype(np.uint32));P=np.stack(frames).astype(np.float32);d['p']=w(P);Q=np.stack([normals(p.astype(float),F if F.shape[1]==4 else np.c_[F,F[:,2]]) for p in frames] if N is None else N);d['n']=w(np.clip(np.concatenate([Q,np.zeros(Q.shape[:2]+(1,))],2)*127,-127,127).astype(np.int8))
        if color is not None: d['c']=w(np.clip(color*255,0,255).astype(np.uint8) if color.shape[1]==4 else np.clip(np.c_[color,np.ones(len(color))]*255,0,255).astype(np.uint8))
        if hw is not None: d['h']=w(np.clip(hw*255,0,255).astype(np.uint8))
        if uv is not None: d['u']=w(uv.astype(np.float32))
        s.parts.append(d)
    def only(s,rule): # sisakan sebagian muka saja
        for d in s.parts:
            I=np.frombuffer(bytes(s.buf[d['i']:d['i']+4*d['ni']]),np.uint32).reshape(-1,3);r=rule(d['name'])
            if r is False: d['drop']=1;continue
            if r is True: continue
            P=np.frombuffer(bytes(s.buf[d['p']:d['p']+12*d['nv']]),np.float32).reshape(-1,3);J=I[r(P)[I].all(1)];
            while len(s.buf)%4: s.buf.append(0)
            d['i']=len(s.buf);d['ni']=int(J.size);s.buf.extend(J.astype(np.uint32).tobytes())
        s.parts=[d for d in s.parts if 'drop' not in d]
    def save(s): open(OUT+s.name+'.bin','wb').write(s.buf);json.dump(dict(parts=s.parts,**s.meta),open(OUT+s.name+'.json','w'));print('simpan',s.name,round(len(s.buf)/1e6,1),'MB',flush=True)
lin=lambda c:np.array(c)**1.0
class Look:
    """bagian tubuh yang tampak + warna, dihitung sekali per tokoh"""
    def __init__(s,ch,base,nail,vis,lvl=2,brow=True,lips=(1.08,.80,.76),dark=0):
        s.ch=ch;c=ch.c;n=ch.S1.shape[0];F=ch.F1[vis(ch.Vb,ch.W1)[ch.F1].all(1)];v,F=compact(F);s.v=v
        if lvl==2: S,F=cc(F,len(v))
        else: S=sp.identity(len(v),format='csr')
        s.S=S;s.F=F;X=S@ch.Vb[v];s.X=X;s.W=S@ch.W1[v];col=S@paint(c,ch.Vb,base,ch.V,ch.S1,ch.F1)[v]
        S2=sp.csr_matrix(S);nm=nailmask_part(c,ch,v,S,F);col=col*(1-nm[:,None])+nm[:,None]*np.array(nail);e=c.H[c.i['eye.L']];er=c.H[c.i['eye.R']];hd=headw(s.W)>.8;h=ch.V[np.unique(BF)][:,1].max();sc=h/1.70 if h>1.3 else .80
        def m(w,k): col[:]=col*(1+(np.array(k)-1)*np.clip(w,0,1)[:,None])
        for E_ in(e,er):
            sg=np.sign(E_[0]);x=(X[:,0]-E_[0])*sg;y=X[:,1]-E_[1];z=X[:,2]-E_[2];r=np.hypot(x/1.5,y);m(hd*(z>0)*np.exp(-(r/(.012*sc))**2),[.80,.72,.72] if not dark else [.30,.27,.28]);
            if brow: yb=.0205*sc+.004*sc*np.sin(np.clip((x/sc+.018)/.042,0,1)*np.pi)-.003*sc*(x>.012*sc);t=nz3(X*[1,.35,1],900,5);m(hd*(z>0)*np.clip((.0040*sc*(1-.45*np.clip((x/sc-.004)/.020,0,1))-abs(y-yb))/(.0016*sc),0,1)*(x>-.017*sc)*(x<.026*sc)*np.clip(.85+.35*t,0,1),[.10,.09,.09])
        mo=.5*(c.H[c.i['oris05']]+c.H[c.i['oris01']]);r=np.hypot((X[:,0]-mo[0])/(.024*sc),(X[:,1]-mo[1])/(.0085*sc));m(hd*(X[:,2]>mo[2]-.02*sc)*np.clip((1.0-r)*4,0,1),lips);s.col=col;s.hw=headw(s.W)
        s.eyes=[]
        for g,j in(('helper-l-eye','eye.L'),('helper-r-eye','eye.R')):
            f=B.F[B.G==g];vv,f=compact(f);S,f=sub(f,None,len(vv),2);P=S@ch.V[vv];c0=P.mean(0);d=u2(P-c0);a=np.degrees(np.arccos(np.clip(d[:,2],-1,1)));cc_=np.tile([.70,.66,.61],(len(P),1));cc_[a>16.5]*=np.array([1,.96,.93]);ir=a<21;cc_[ir]=[.075,.042,.026];cc_[(a>17.5)&ir]=[.03,.02,.015];cc_[a<9]=[.004,.004,.004];cc_*=np.where(dark,.35,1);s.eyes.append((P,f,cc_,j))
    def posed(s): return s.S@s.ch.c.skin(s.ch.Vb[s.v],s.ch.W1[s.v])
def nailmask_part(c,ch,v,S,F):
    Vf=ch.Vb;m=np.zeros(len(Vf));X=S@Vf[v];return nailmask(c,X,F)
def rigid(c,b): c.fk();j=c.i[b];return lambda P:(P-c.H[j])@c.R[j].T+c.P[j]
def push(P,F,S,N,gap,it=16,near=.05):
    """geser halus titik P ke luar permukaan S sampai berjarak gap"""
    t=cKDTree(S);D=np.zeros_like(P);cn=np.zeros(len(P));[np.add.at(cn,F[:,k],1) for k in range(F.shape[1])];cn=np.maximum(cn,1)[:,None]
    def sm(D): q=D[F].mean(1);A=np.zeros_like(D);[np.add.at(A,F[:,k],q) for k in range(F.shape[1])];return A/cn
    for i in range(it):
        d,j=t.query(P+D,k=4);w=1/(d+1e-4);w/=w.sum(1)[:,None];n=u2((N[j]*w[:,:,None]).sum(1));o=(S[j]*w[:,:,None]).sum(1);h=((P+D-o)*n).sum(1);D=D+np.where((d[:,0]<near)&(h<gap),gap-h,0)[:,None]*n*.8
        if i<it-2: D=sm(D)
    return P+D
def collar(g,P,S,N):
    m=9;n=len(P)//m;Q=push(P,g.colF,S,N,.0075,it=22).reshape(n,m,3);O=P.reshape(n,m,3);D=Q-O;D[:,:4]=0;D[:,4]*=.3
    for _ in range(3): D[1:-1]=.5*D[1:-1]+.25*(D[2:]+D[:-2])
    D[:,8]=D[:,7];return (O+D).reshape(-1,3)
NAVY=[.034,.043,.070]
class GuardLook:
    def __init__(s,g):
        s.g=g;s.look=Look(g,[.34,.205,.138],[.46,.31,.25],lambda V,W:(headw(W)>.02)|((W[:,[B.idx[b] for b in B.order if b.startswith(('lowerarm02','wrist','finger','meta'))]].sum(1)>.25)))
        top=g.V[np.unique(BF)][:,1].max();sc=1
        s.hair=Hair(g.V,7000,lambda p,r:np.full(len(p),.013),scalp=lambda p,n:(p[:,1]<-.045)&(p[:,1]>-.150-.020*(p[:,2]<-.03))&(p[:,2]<.028+.0*p[:,1])&~((abs(p[:,0])>.062)&(p[:,1]<-.108)&(p[:,2]>-.028)),seg=3,puff=.004,wid=.0006,seed=8)
        # tint kulit kepala di bawah rambut
        X=s.look.X;p=X-[0,s.hair.top,s.hair.cz];w=((p[:,1]>-.155-.020*(p[:,2]<-.03))&(p[:,2]<.030)&(headw(s.look.W)>.7)&~((abs(p[:,0])>.066)&(p[:,1]<-.100)&(p[:,2]>-.030))).astype(float)
        FF=s.look.F;A=np.zeros(len(X))
        for _ in range(4): q=w[FF].mean(1);A[:]=0;cn=np.zeros(len(X));[(np.add.at(A,FF[:,k],q),np.add.at(cn,FF[:,k],1)) for k in range(4)];w=A/np.maximum(cn,1)
        s.look.col=s.look.col*(1-w[:,None]*.90)
    def snap(s,cl):
        g=s.g;c=g.c;S=cl[0][0].x.astype(float);N=normals(S,g.sF);cu=np.clip((.050-g.cuffd)/.0018,0,1);S=S+N*(cu*.0020)[:,None];N=normals(S,g.sF);h=rigid(c,'head');o=dict(badan=s.look.posed(),kemeja=S,celana=cl[1][0].x.astype(float),kerah=collar(g,c.skin(g.colX,g.colW),S,N),sabuk=c.skin(g.beX,g.beW),gesper=c.skin(g.bkX,g.bkW),topi=h(g.capX),lidah=h(g.brX),rambut=h(s.hair.X),mataL=h(s.look.eyes[0][0]),mataR=h(s.look.eyes[1][0]))
        for q,P,F,SP,SF in g.shoe: r=rigid(c,'foot.'+q);o['sepatu'+q]=r(P);o['sol'+q]=r(SP)
        for n,(st,F,uv) in g.st.items(): o['t_'+n]=st.at(S,N)
        o['_rn']=(s.hair.N)@c.G('head').T;return o
    def pack(s,name,snaps,meta=None,rule=None):
        g=s.g;p=Pack(name);k=lambda n:[q[n] for q in snaps];one=lambda n:np.ones(len(snaps[0][n]))
        keep=(g.sX[g.sF][:,:,1].min(1)>g.yb-.004)|(abs(g.sX[g.sF][:,:,0]).max(1)>.26);p.add('badan',k('badan'),s.look.F,s.look.col,s.look.hw,mat='kulit');v,f=compact(g.sF[keep]);sc=np.ones(len(v));cu=np.exp(-((g.cuffd[v]-.050)/.0022)**2);p.add('kemeja',[q['kemeja'][v] for q in snaps],f,np.tile(NAVY,(len(v),1))*(1-.35*cu[:,None]),mat='kain')
        p.add('celana',k('celana'),g.pF,np.tile([.016,.018,.026],(len(g.pX),1)),mat='kain');p.add('kerah',k('kerah'),g.colF,np.tile(NAVY,(len(g.colX),1)),mat='kain');p.add('sabuk',k('sabuk'),g.beF,np.tile([.010,.010,.011],(len(g.beX),1)),mat='kulithitam');p.add('gesper',k('gesper'),g.bkF[:,:3],np.tile([.42,.37,.26],(8,1)),mat='logam')
        for n,F,col in(('topi',g.capF,[x*.8 for x in NAVY]),('lidah',g.brF,[x*.7 for x in NAVY])): p.add(n,k(n),F,np.tile(col,(len(snaps[0][n]),1)),one(n),mat='kain')
        p.add('rambut',k('rambut'),s.hair.F,s.hair.C[:,None]*np.array([.010,.009,.008]),one('rambut'),N=k('_rn'),mat='rambut')
        for i,n in enumerate(('mataL','mataR')): p.add(n,k(n),s.look.eyes[i][1],s.look.eyes[i][2],one(n),mat='mata')
        for q,P,F,SP,SF in g.shoe: p.add('sepatu'+q,k('sepatu'+q),F,np.tile([.012,.012,.013],(len(P),1)),mat='kulithitam');p.add('sol'+q,k('sol'+q),SF,np.tile([.010,.010,.010],(len(SP),1)),mat='karet')
        for n,(st,F,uv) in g.st.items(): p.add('t_'+n,k('t_'+n),F,None,uv=uv,mat='t_'+n)
        c=g.c;p.meta=dict(leher=c.pos('neck02').tolist(),kepala=c.pos('head').tolist(),**(meta or {}));p.only(rule) if rule else None;p.save()
class KidLook:
    def __init__(s,k,base=(.37,.315,.295),nail=(.44,.36,.335),n=9000,hem=None,dress=(.44,.43,.395),hair=None,dark=1,lvl=1):
        s.k=k;top=k.V[np.unique(BF)][:,1].max();sc=top/1.03;s.dress=dress;legy=k.H*.36+.0
        s.look=Look(k,base,nail,lambda V,W:(headw(W)>.02)|(W[:,[B.idx[b] for b in B.order if b.startswith(('upperarm02','lowerarm','wrist','finger','meta'))]].sum(1)>.2)|(V[:,1]<(hem or .40)*k.H+.03)&(W[:,ARM].sum(1)<.1),lvl=lvl,dark=dark,brow=not dark,lips=(.92,.70,.70))
        scalp=lambda p,n:(p[:,1]>-.055*sc-.055*sc*np.clip(-p[:,2]/.04,-1,1)-.028*sc*(abs(p[:,0])>.055*sc)*(p[:,2]<.02*sc))
        def stop(p,r): a=abs(np.arctan2(p[:,0],p[:,2]+.012*sc));return np.where(a<.80,-.103*sc,np.where(a<1.05,-.135*sc,-.182*sc+.016*sc*np.clip((a-1.6)/1.5,0,1)))+r.normal(0,.0045,len(p))
        s.hair=hair(k,sc,scalp) if hair else Hair(k.V,n,lambda p,r:np.full(len(p),.33*sc),front=lambda p:np.c_[0*p[:,0],0*p[:,0],np.clip(p[:,2]/.05,0,1)*.8],stop=stop,scalp=scalp,seg=20,puff=.011,wid=.0009)
        s.sc=sc;s._scalp()
    def _scalp(s):
        X=s.look.X;p=X-[0,s.hair.top,s.hair.cz];w=np.clip((p[:,1]+.075*s.sc)/(.02*s.sc),0,1)*(headw(s.look.W)>.8);s.look.col=s.look.col*(1-w[:,None]*.95)
    def snap(s,cl):
        c=s.k.c;h=rigid(c,'head');return dict(badan=s.look.posed(),gaun=cl[0][0].x.astype(float).copy(),rambut=h(s.hair.X),mataL=h(s.look.eyes[0][0]),mataR=h(s.look.eyes[1][0]),_rn=s.hair.N@c.G('head').T)
    def pack(s,name,snaps,meta=None,rule=None):
        k=s.k;p=Pack(name);g=lambda n:[q[n] for q in snaps];one=lambda n:np.ones(len(snaps[0][n]));p.add('badan',g('badan'),s.look.F,s.look.col,s.look.hw,mat='kulit');d=np.tile(s.dress,(len(k.gX),1))*(1-.30*np.clip((.52*k.H-k.gX[:,1])/(.25*k.H),0,1)[:,None]*np.clip(.6+.6*nz3(k.gX,14,4),0,1)[:,None]);p.add('gaun',g('gaun'),k.gF,d,mat='kain')
        p.add('rambut',g('rambut'),s.hair.F,s.hair.C[:,None]*np.array([.012,.010,.009]),one('rambut'),N=g('_rn'),mat='rambut')
        for i,n in enumerate(('mataL','mataR')): p.add(n,g(n),s.look.eyes[i][1],s.look.eyes[i][2],one(n),mat='mata')
        c=k.c;p.meta=dict(leher=c.pos('neck02').tolist(),kepala=c.pos('head').tolist(),mL=c.pos('eye.L').tolist(),mR=c.pos('eye.R').tolist(),**(meta or {}));p.only(rule) if rule else None;p.save()
def go(ch,cl,L,root=None,n=26,settle=26,**kw):
    r0=ch.c.root.copy();r1=r0 if root is None else np.array(root,float);a=dict(it=30,g=2.2,eps=.005) if isinstance(ch,Guard) else dict(it=24,g=3.,eps=.005);a.update(kw)
    if np.linalg.norm(r1-r0)>1e-6: # pindah tempat: geser kain sekalian
        for C,_,_ in cl: C.x+=(r1-r0).astype(np.float32)
        ch.c.root=r1
    ch.drape(cl,L,n=n,settle=settle,**a)
cp=lambda c:[x.copy() for x in c.L]
