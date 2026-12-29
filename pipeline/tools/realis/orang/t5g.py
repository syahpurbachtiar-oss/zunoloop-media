from grasp import *
PH=(.0365,.0785,.0045)
def grip_phone(g,o,M,pole,th,clav=-3,kx=.018,ky=-.012,tilt=-.32,thumb=True,q='R'):
    c=g.c;X,Y,Z=M.T;fd=u(-np.cos(th)*X+np.sin(th)*Y+tilt*Z);side=u(np.cross(Z,fd));palm=u(np.cross(fd,side));H=lambda n:c.H[c.i[n]];Lp=np.linalg.norm(H('finger3-1.R')-H('wrist.R'));kn=o+X*kx+Y*ky-Z*.024;w=kn-fd*Lp;s=sdf_box(M,o,PH);fv=fingerverts(g,q);base=[x.copy() for x in c.L]
    def put_(w): c.L=[x.copy() for x in base];r=c.arm(q,w,pole,fd,palm,clav=clav);[c.finger(q,f,(-12,-6,-4),{2:3,3:1,4:-1,5:-4}[f]) for f in(2,3,4,5)];return r
    inf=put_(w)
    for _ in range(14):
        d=s(skinpart(g,np.r_[fv['palm'],fv[2,1],fv[3,1],fv[4,1],fv[5,1]])).min()
        if abs(d-.0003)<.0004: break
        w=w+Z*np.clip(d-.0003,-.008,.008);inf=put_(w)
    r=close(g,q,s,start=(-12,-6,-4),spread={2:3,3:1,4:-1,5:-4},thumb=dict(opp=range(-20,51,10),abd=range(-30,31,10),mcp=(0,15,30),ip=(0,15,30),goal=lambda P:abs((P-o)@X-.036)*6+abs((P-o)@Y-.018)*2+abs((P-o)@Z-.009)*6) if thumb else None)
    allv=np.concatenate([fv[f,k] for f in range(1,6) for k in(1,2,3)]+[fv['palm']]);inf['tembus_mm']=round(float(-s(skinpart(g,allv)).min()*1000),2);return inf,r

def grip_search(g,mode):
    c=g.c;R0=[x.copy() for x in c.L];C=[]
    if mode=='torch':
        for o in ([-.10,1.20,.33],[-.12,1.25,.33],[-.15,1.20,.35]):
            for tl in(.20,.38):
                for yw in(0,.3): Z=u([yw,tl,-1]);X=u(np.cross([0,1,0],Z));C.append((np.array(o),np.c_[X,np.cross(Z,X),Z]))
        poles=([-.5,-1,-.3],[-.8,-1,-.1])
    else:
        X_,_=g.body();e=c.pos('head');v=X_[g.used];v=v[(v[:,0]<-.06)&(v[:,1]>e[1]-.02)&(v[:,1]<e[1]+.12)];ear=v[v[:,0].argmin()];s.ear=ear if False else None
        for yb in(-.45,-.62):
            for zy in(-.10,.12):
                for out in(.012,.017): Y=u([-.06,.85,yb]);Z=u([1,.05,zy]);Z=u(Z-Y*Z.dot(Y));X=np.cross(Y,Z);C.append((ear-Y*.040-Z*out,np.c_[X,Y,Z]))
        poles=([-.7,-1,.3],[-1,-.8,.1],[-.5,-1,.6])
    best=None;hd=g.used
    X_,N_=g.body();m=(X_[:,1]>c.pos('neck02')[1])&np.isin(np.arange(len(X_)),g.used);sH=sdf_mesh(X_[m],N_[m])
    for o,M in C:
        X,Y,Z=M.T
        if mode=='ear':
            gx,gy=np.meshgrid(np.linspace(-.034,.034,9),np.linspace(-.076,.076,17));P=o+gx.ravel()[:,None]*X+gy.ravel()[:,None]*Y+Z*.0045;d=sH(P).min()
            o=o+Z*np.clip(d-.0005,-.03,.03)
        for th in np.radians([20,35,50,65,80]):
            for pole in poles:
                c.L=[x.copy() for x in R0];fd=u(-np.cos(th)*X+np.sin(th)*Y-.32*Z);palm=u(np.cross(fd,u(np.cross(Z,fd))));i=c.arm('R',o+X*.002-Y*.010-Z*.024-fd*.095,pole,fd,palm,clav=-3 if mode=='torch' else 2);k=i['pergelangan']+max(0,abs(i['puntir'])-45)*.6+(max(0,i['siku']-140)*2)
                if best is None or k<best[0]: best=(k,o,M,pole,th)
    _,o,M,pole,th=best;c.L=[x.copy() for x in R0];inf=grip_phone(g,o,M,pole,th,clav=-3 if mode=='torch' else 2,kx=.002,ky=-.010);return o,M,inf
class s: ear=None
