from rig import *
def sub(F,W,n,k):
    S=sp.identity(n,format='csr')
    for _ in range(k): s,F=cc(F,S.shape[0]);S=s@S
    return S,F
def compact(F):
    v,i=np.unique(F,return_inverse=True);return v,i.reshape(F.shape)
def loops(F): # simpul tepi terurut
    E=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,3]],F[:,[3,0]]]);k=np.sort(E,1);u_,ix,c=np.unique(k,axis=0,return_index=True,return_counts=True);be=E[ix[c==1]];nx={a:b for a,b in be};o=[]
    while nx:
        a=next(iter(nx));l=[a];b=nx.pop(a)
        while b!=a and b in nx: l.append(b);b=nx.pop(b)
        o.append(np.array(l))
    return o
BF=body_faces()
def snap(X,F): # ratakan tepi (keliman) ke satu bidang
    X=X.copy()
    for l in loops(F):
        P=X[l];c=P.mean(0);n=np.linalg.svd(P-c)[2][2];d=(P-c)@n;X[l]=P-np.outer(d,n)
    return X
class Dress:
    """Badan (CC1) + pakaian dari 'tights' yang ikut tulang"""
    def __init__(s,V):
        s.c=Char(V);s.S1,s.F1=cc(BF,len(V));s.W1=s.S1@B.W;s.Vb=s.S1@V;s.V=V
        k=np.zeros(len(V),bool);k[np.unique(BF)]=1;s.used=np.unique(s.F1)
    def garment(s,keep,k=2,off=.010,hem=True):
        F=B.F[B.G=='helper-tights'];F=F[keep(s.V[F].mean(1),s.V[F],F)];v,F=compact(F);X0=s.V[v].copy();X0=snap(X0,F) if hem else X0;S,F=sub(F,None,len(v),k);X=S@X0;W=S@B.W[v];N=normals(X,F);return X+N*(off if np.isscalar(off) else off(X)[:,None]),F,W,X
    def pose_path(s,target,n):
        a=[Rot.from_matrix(x) for x in s.c.L];b=[Rot.from_matrix(x) for x in target];d=[(x.inv()*y).as_rotvec() for x,y in zip(a,b)]
        for t in np.linspace(0,1,n)[1:]:
            t=t*t*(3-2*t);s.c.L=[(x*Rot.from_rotvec(v*t)).as_matrix() for x,v in zip(a,d)];yield
    def body(s): X=s.c.skin(s.Vb,s.W1);return X,normals(X,s.F1)
    def drape(s,gs,target,n=36,settle=40,sub=3,it=12,eps=.0045,g=9.8,fr=.5):
        """gs: list (Cloth, X0, W) disimulasikan sepanjang gerak dari pose sekarang ke target"""
        def one(k):
            X,N=s.body();X=X[s.used];N=N[s.used]
            for C,X0,W in gs: C.step(X,N,s.c.skin(X0,W),sub=sub,it=it,eps=eps,g=g,fric=fr)
        for _ in s.pose_path(target,n): one(0)
        for _ in range(settle): one(1)
def edgepin(F,n,which,V,ring=1):
    p=np.zeros(n,bool)
    for l in loops(F):
        if which(V[l].mean(0)): p[l]=1
    for _ in range(ring-1):
        q=p[F].any(1);p[np.unique(F[q])]=1
    return p
