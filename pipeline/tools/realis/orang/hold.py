from grasp import *;from view import *
def adult_left(g,palm=(-.42,0,-.9),fd=(0,-1,.05),wr=(.092,-.503,.035),gap=8):
    c=g.c;sh=g.sh;i=c.arm('L',[sh[0]+wr[0],sh[1]+wr[1],sh[2]+wr[2]],[.35,0,-1],fd,palm,clav=-5);c.relax('L',.35)
    c.finger('L',2,(16,24,14),-gap*.9);c.finger('L',3,(12,20,12),-gap*.5);c.finger('L',4,(6,12,8),1);c.finger('L',5,(8,13,9),2);return i
def handmesh(ch,q):
    v=np.where(sum(ch.W1[:,ch.c.i[b]] for b in B.order if b.endswith('.'+q) and b.startswith(('finger','metacarpal','wrist','lowerarm02')))>.5)[0];return v
def place_kid(k,G,N3,info=None,dx=.275,dz=-.015,fd=(-1,.10,.14),palm=(.10,.05,1),kx=.016,kz=-.0215,ky=.002,pole=(.55,-1,-.35),cl=True,tol=-.0008,start=(-8,-4,-4),thumb=True):
    c=k.c;q='R';c.root=np.array([G[0]+dx,0,G[2]+dz]);fd=u(fd);palm=np.array(palm,float);H=lambda n:c.H[c.i[n]];Lp=np.linalg.norm(.5*(H('finger3-1.R')+H('finger4-1.R'))-H('wrist.R'));base=[x.copy() for x in c.L];fv=fingerverts(k,q);s=N3
    def put_(w):
        c.L=[x.copy() for x in base];r=c.arm(q,w,pole,fd,palm,clav=6);[c.finger(q,f,start,{2:3,3:1,4:-1,5:-3}[f]) for f in(2,3,4,5)];return r
    kn=G+np.array([kx,ky,kz]);w=kn-fd*Lp;i=put_(w);pn=u(palm-fd*palm.dot(fd))
    for _ in range(16):
        d=s(skinpart(k,np.r_[fv['palm'],*[fv[f,1] for f in(2,3,4,5)]])).min()
        if abs(d-.0002)<.0004: break
        w=w+pn*np.clip(d-.0002,-.006,.006);i=put_(w)
    if not cl: return i,None
    r=close(k,q,s,start=start,mx=(80,100,60),spread={2:3,3:1,4:-1,5:-3},tol=tol,thumb=dict(opp=range(0,61,10),abd=range(-30,31,10),mcp=(0,15,30,45),ip=(0,15,30,45),goal=lambda P:np.linalg.norm(P-(G+np.array([.004,.012,.014])))*5) if thumb else None)
    allv=np.concatenate([fv[f,j] for f in range(1,6) for j in(1,2,3)]+[fv['palm']]);i['tembus_mm']=round(float(-s(skinpart(k,allv)).min()*1000),2);return i,r
def setup():
    g=Guard();k=Kid()
    for ch,a,b in((g,5.5,4),(k,4,3)):
        for q in 'LR': m=1 if q=='L' else -1;ch.c.rot(f'upperleg01.{q}',[0,0,1],-m*a);ch.c.rot(f'foot.{q}',[0,0,1],m*b)
    return g,k
def target(g):
    X,N=g.body();v=handmesh(g,'L');nm=lambda f:sum(g.W1[v][:,g.c.i[f'finger{f}-{j}.L']] for j in(1,2,3))
    away=(nm(2)+nm(3)+nm(1))>.5;P,Nn=X[v][~away],N[v][~away];G=.25*(g.c.pos('finger4-2.L')+g.c.pos('finger5-2.L')+g.c.pos('finger4-3.L')+g.c.pos('finger5-3.L'));return G,sdf_mesh(P,Nn),sdf_mesh(X[v],N[v])
if __name__=='__main__':
    g,k=setup();print('dewasa',adult_left(g));G,s,sall=target(g);print('sasaran',G);i,r=place_kid(k,G,s);print(i,r)
    fv=fingerverts(k,'R');print('vs semua jari dewasa mm',-sall(skinpart(k,np.concatenate([fv[f,j] for f in range(1,6) for j in(1,2,3)]))).min()*1000)
    S2,F2=cc(g.F1,g.S1.shape[0]);it=[]
    for n,ch,b,nl in(('g',g,[.50,.34,.25],[.68,.50,.43]),('k',k,[.60,.52,.47],[.70,.60,.55])):
        X=S2@(ch.S1@ch.c.skin());col=S2@paint(ch.c,ch.Vb,b,ch.V,ch.S1,ch.F1);m=nailmask(ch.c,S2@ch.Vb,F2)[:,None];W2=S2@ch.W1;keep=W2[:,ARM].sum(1)>.6;F=F2[keep[F2].all(1)];it.append(dict(f=put(n,X,F,col*(1-m)+m*np.array(nl))))
    v=lambda d,r=.55,f=22:{'p':list(G+u(d)*r),'t':list(G+[.01,.01,0]),'fov':f}
    shot(it,[v([.35,.35,-1]),v([1,.25,-.1]),v([.3,.2,1]),v([-1,.1,.1]),v([.1,-1,-.3]),v([.9,.5,-1.6],1.3,30)],'pv/a.jpg')
