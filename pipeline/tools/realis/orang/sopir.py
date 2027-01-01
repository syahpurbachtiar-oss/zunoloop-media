# sopir mobil (duduk, dua tangan di setir) + boneka uji tabrak (9 pose badan terlempar ke depan). python3 sopir.py sopir,boneka,tes
import sys;ARG=sys.argv[1].split(',');sys.argv=['x','X']
from petugas import *
from grasp import close,fingerverts,skinpart
def torus(C,n,R,r):
    def f(X): p=X-C;h=p@n;q=p-h[:,None]*n;return np.hypot(np.linalg.norm(q,axis=1)-R,h)-r
    return f
class Sepatu: # sepatu pantofel dari kit penjaga, kaku mengikuti tulang foot
    def __init__(s,c):
        g=Petugas();s.S=[]
        for q,P,F,SP,SF in g.shoe:
            h=g.c.H[g.c.i['foot.'+q]];o=c.H[c.i['foot.'+q]];s.S.append((q,(P-h)*1.03+o,F,(SP-h)*1.03+o,SF))
    def snap(s,c,o):
        for q,P,F,SP,SF in s.S: r=rigid(c,'foot.'+q);o['sepatu'+q]=r(P);o['sol'+q]=r(SP)
    def add(s,p,g):
        for q,P,F,SP,SF in s.S: p.add('sepatu'+q,g('sepatu'+q),F,np.tile([.030,.030,.033],(len(P),1)),np.ones(len(P)),mat='kulithitam');p.add('sol'+q,g('sol'+q),SF,np.tile([.06,.055,.05],(len(SP),1)),np.ones(len(SP)),mat='karet')
D_=np.diag([-1.,1,1])
def cermin(c): # salin lengan kiri ke kanan
    for b in B.order:
        if b.endswith('.L') and b.startswith(('clav','shoulder','upperarm','lowerarm','wrist','metacarpal','finger')): c.L[c.i[b[:-2]+'.R']]=D_@c.L[c.i[b]]@D_
    c.fk()
RAPI=lambda k,sc,scalp: Hair(k.V,24000,lambda p,r:(.013+.015*np.clip((p[:,1]+.075*sc)/(.06*sc),0,1))*sc*(.8+.4*r.random(len(p))),front=lambda p:np.c_[0*p[:,0]+.25,0*p[:,0]+.25,np.clip(p[:,2]/.05,0,1)*.5],scalp=lambda p,n:(p[:,1]>-.140*sc+.100*sc*np.clip((p[:,2]+.030*sc)/(.045*sc),0,1))&~((abs(p[:,0])>.055*sc)&(p[:,1]<-.092*sc)&(p[:,2]>-.030*sc)),seg=4,puff=.006,wid=.0010,seed=5)
NS=u([0,.38,-.925]);US=u(np.cross(NS,[-1,0,0]));US=US if US[1]>0 else -US;RS,rS=.182,.0155
def badan(c,th,maju,leher,angkat=0):
    """pose duduk sopir; th = condong badan (derajat), maju = pinggul bergeser (m), leher = tunduk kepala"""
    c.L=[np.eye(3) for _ in B.order];r=duduk(W_,a=97,b=58,buka=9,sandar=-17+th)
    c.root=r+np.array([0,0,maju]);c.fk()
    for b,k in(('neck01',.35),('neck02',.35),('head',.45)): c.rot(b,[1,0,0],k*leher)
    c.fk()
def pegang(c,C,base):
    """tangan kiri menggenggam lingkar setir jam 9, lalu dicerminkan"""
    ph=np.radians(14);ex=np.array([1.,0,0]);rad=np.cos(ph)*ex+np.sin(ph)*US;t=-np.sin(ph)*ex+np.cos(ph)*US;G=C+RS*rad;s=torus(C,NS,RS,rS);best=None
    fv=fingerverts(W_,'L')
    for al in(10,25,40):
        for ti in(-.1,.15,.35):
            a=np.radians(al);palm=u(-rad*np.cos(a)-NS*np.sin(a));fd=u(-NS*np.cos(a)+rad*np.sin(a)+t*ti);palm=u(palm-fd*(palm@fd))
            for o1 in(.026,.031,.036):
                for o2 in(.072,.084):
                    c.L=[x.copy() for x in base];i=c.arm('L',G-palm*o1-fd*o2,[.75,-1,-.25],fd,palm,clav=0);c.fk();d=s(skinpart(W_,fv['palm'])).min();k=abs(d)*900+i['pergelangan']*.09+max(0,abs(i['puntir'])-50)*.06
                    if best is None or k<best[0]:best=(k,palm,fd,o1,o2,round(d*1000,1),dict(i))
    k,palm,fd,o1,o2,d,i=best;print('genggam setir',round(k,2),o1,o2,d,i);c.L=[x.copy() for x in base];c.arm('L',G-palm*o1-fd*o2,[.75,-1,-.25],fd,palm,clav=0)
    q=close(W_,'L',s,start=(0,4,3),spread={2:3,3:1,4:-1,5:-3},thumb=dict(opp=range(0,61,10),abd=range(-30,31,10),mcp=(0,15,30),ip=(0,15,30),goal=lambda P:np.linalg.norm(P-(G+t*.045+NS*.014-rad*.004))*6));print(q);cermin(c)
def buat(P,rambut,kulit,kuku,a,b,nama,pose,wajah=None,licin=0,**kw):
    global W_
    W_=Civil(P,yh=.50);c=W_.c;W_.cloths=(lambda s=W_:[(Cloth(s.sX,s.sF,s.sp,1.03,.15),s.sX,s.sW),(Cloth(s.pX,s.pF,s.pp,.97,.2),s.pX,s.pW)])
    if wajah: muka(W_,wajah)
    if licin: # haluskan muka: kepala boneka
        from scipy.sparse import coo_matrix
        F=W_.F1 if hasattr(W_,'F1') else None;V=W_.Vb;E_=np.concatenate([F[:,[i,(i+1)%F.shape[1]]] for i in range(F.shape[1])]);n=len(V);A=coo_matrix((np.ones(len(E_)*2),(np.r_[E_[:,0],E_[:,1]],np.r_[E_[:,1],E_[:,0]])),(n,n)).tocsr();dg=np.maximum(np.asarray(A.sum(1)).ravel(),1);hw=np.clip((W_.W1[:,c.i['head']]-.3)/.5,0,1)[:,None];V0=V.copy()
        for _ in range(licin):V=V+(A@V/dg[:,None]-V)*.6*hw;V=V-(A@V/dg[:,None]-V)*.0
        # kembalikan ukuran kepala
        m=hw[:,0]>.9;s0=V0[m].std(0);s1=V[m].std(0);mu=V[m].mean(0);V=V+(mu+(V-mu)*(s0/s1)-V)*hw+(V0[m].mean(0)-mu)*hw;W_.Vb=V
    badan(c,0,0,4);S=c.pos('upperarm01.L');C=np.array([0,S[1]-.180,S[2]+.515]);print('bahu',S,'setir',C)
    lk=None;out=[];cl=None;metas=[]
    c0=None
    for j,(th,mj,lh,lepas) in enumerate(pose):
        badan(c,th,mj,lh);rt=c.root.copy();base=cp(c)
        if j==0: pegang(c,C,base);Lg=cp(c)
        else:
            S_=c.pos('upperarm01.L');g0=C+RS*(.97*np.array([1.,0,0])+.24*US)+NS*.02;tj=np.array([.40,S_[1]-.20,C[2]+.10]);w=g0*(1-lepas)+tj*lepas;w=w+np.array([.05*np.sin(np.pi*lepas),0,-.06*(1-lepas)])
            c.arm('L',w,[.9,-.8,-.2],u([-.15*(1-lepas)+.05,.05-.35*lepas,1]),u([-.9+.5*lepas,-.5*lepas-.1,0.05]),clav=0);c.relax('L',1.5-.7*lepas);cermin(c)
        Lp=cp(c)
        if lk is None:
            c.L=[np.eye(3) for _ in B.order];c.root=np.zeros(3);c.fk();lk=CivLook(W_,hem=.10,hair=rambut,base=kulit,nail=kuku,lvl=2,dark=0);c.L=[np.eye(3) for _ in B.order];c.root=np.zeros(3);cl=W_.cloths();go(W_,cl,Lp,root=rt,n=34,settle=26,it=26,g=2.6)
        else: go(W_,cl,Lp,root=rt,n=10,settle=5,it=26,g=2.6)
        out.append(lk.snap(cl));SPT=SPT if j else Sepatu(c);SPT.snap(c,out[-1]);c.fk();metas.append(sendi(c));print(j,'kepala',c.pos('head').round(3),flush=True)
    k=W_;p=bake.Pack(nama);g=lambda n:[q[n] for q in out];one=lambda n:np.ones(len(out[0][n]))
    p.add('badan',g('badan'),lk.look.F,lk.look.col,lk.look.hw,mat='kulit');p.add('kemeja',g('kemeja'),k.sF,np.tile(a,(len(k.sX),1)),mat='kain');p.add('celana',g('celana'),k.pF,np.tile(b,(len(k.pX),1)),mat='kain')
    SPT.add(p,g)
    if not licin:
        p.add('rambut',g('rambut'),lk.hair.F,lk.hair.C[:,None]*np.array([.012,.011,.010]),one('rambut'),N=g('_rn'),mat='rambut')
        for i,n in enumerate(('mataL','mataR')): p.add(n,g(n),lk.look.eyes[i][1],lk.look.eyes[i][2],one(n),mat='mata')
    c.fk();p.meta=dict(leher=metas[0]['neck01'],kepala=metas[0]['head'],sendi=metas[0],sendiK=metas,setir=dict(c=C.tolist(),n=NS.tolist(),u=US.tolist(),R=RS,r=rS),pose=[list(x) for x in pose]);p.save()
ORG_P=person(1,.55,.50,.47,.50)
if 'sopir' in ARG: buat(ORG_P,RAPI,(.42,.27,.19),(.52,.35,.29),(.62,.20,.13),(.045,.05,.065),'m_sopir',[(0,0,4,0)],wajah={'mouth-corner-puller':.35})
POSE=[(0,0,4,0),(4,.015,3,.10),(9,.03,3,.25),(14,.045,6,.42),(19,.055,13,.60),(24,.06,22,.76),(28,.065,32,.90),(31,.065,42,1.0)]
if 'tes' in ARG: POSE=POSE[::4]
if 'boneka' in ARG: buat(ORG_P,cepak,(.62,.44,.27),(.62,.44,.27),(.72,.42,.10),(.72,.42,.10),'m_boneka',POSE,wajah={'eye-left-closure':.95,'eye-right-closure':.95},licin=14)
