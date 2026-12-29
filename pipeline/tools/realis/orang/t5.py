from grasp import *;from view import *
# HP: M kolom = X kanan, Y atas, Z layar; tangan KANAN memegang dari belakang
g=Guard();c=g.c;PH=(.0365,.0785,.0045)
def grip_phone(o,M,pole,th,clav=-3,kx=.018,ky=-.012,tilt=-.32,thumb=True,q='R'):
    X,Y,Z=M.T;fd=u(-np.cos(th)*X+np.sin(th)*Y+tilt*Z);side=u(np.cross(Z,fd));palm=u(np.cross(fd,side));H=lambda n:c.H[c.i[n]];Lp=np.linalg.norm(H('finger3-1.R')-H('wrist.R'));kn=o+X*kx+Y*ky-Z*.024;w=kn-fd*Lp;s=sdf_box(M,o,PH);fv=fingerverts(g,q);base=[x.copy() for x in c.L]
    def put_(w): c.L=[x.copy() for x in base];r=c.arm(q,w,pole,fd,palm,clav=clav);[c.finger(q,f,(-12,-6,-4),{2:3,3:1,4:-1,5:-4}[f]) for f in(2,3,4,5)];return r
    inf=put_(w)
    for _ in range(14):
        d=s(skinpart(g,np.r_[fv['palm'],fv[2,1],fv[3,1],fv[4,1],fv[5,1]])).min()
        if abs(d-.0003)<.0004: break
        w=w+Z*np.clip(d-.0003,-.008,.008);inf=put_(w)
    r=close(g,q,s,start=(-12,-6,-4),spread={2:3,3:1,4:-1,5:-4},thumb=dict(opp=range(-20,51,10),abd=range(-30,31,10),mcp=(0,15,30),ip=(0,15,30),goal=lambda P:abs((P-o)@X-.036)*6+abs((P-o)@Y-.018)*2+abs((P-o)@Z-.009)*6) if thumb else None)
    allv=np.concatenate([fv[f,k] for f in range(1,6) for k in(1,2,3)]+[fv['palm']]);inf['tembus_mm']=round(float(-s(skinpart(g,allv)).min()*1000),2);return inf,r
c.reset();
for k_,q in((1,'L'),(-1,'R')): c.rot(f'upperleg01.{q}',[0,0,1],-k_*5.5);c.rot(f'foot.{q}',[0,0,1],k_*4)
R0=[x.copy() for x in c.L];best=None
for o in ([-.10,1.20,.33],[-.12,1.27,.32],[-.16,1.22,.34]):
  for tl in(.25,.45):
    for yw in(0,.35):
      o=np.array(o);Z=u([yw,tl,-1]);X=u(np.cross([0,1,0],Z));Y=np.cross(Z,X);M=np.c_[X,Y,Z]
      for th in np.radians([35,50,65]):
        for pole in([-.5,-1,-.3],[-1,-.6,-.2]):
            c.L=[x.copy() for x in R0];X_,Y_,Z_=M.T;fd=u(-np.cos(th)*X_+np.sin(th)*Y_-.32*Z_);palm=u(np.cross(fd,u(np.cross(Z_,fd))));i=c.arm('R',o+X_*.018-Y_*.012-Z_*.024-fd*.095,pole,fd,palm,clav=-3);k=i['pergelangan']+abs(i['puntir'])*.35+abs(i['siku']-85)*.1
            if best is None or k<best[0]: best=(k,o,M,pole,th,i)
print(best[0],best[1],best[3],np.degrees(best[4]),best[5]);_,o,M,pole,th,_=best;c.L=R0
print(grip_phone(o,M,pole,th,kx=.002,ky=-.010))
c.relax('L',.55);P=g.S1@c.skin();S2,F2=cc(g.F1,len(P));P2=S2@P;col=S2@paint(c,g.Vb,[.50,.34,.25],g.V,g.S1,g.F1);nm=nailmask(c,S2@g.Vb,F2);col=col*(1-nm[:,None])+nm[:,None]*np.array([.68,.50,.43])
bx=trimesh.creation.box(np.array(PH)*2);it=[dict(f=put('b',P2,F2,col)),dict(f=put('hp',np.array(bx.vertices)@M.T+o,np.c_[bx.faces,bx.faces[:,2]],[.05,.07,.10]),r=.3)]
v=lambda d,r=.62:{'p':list(o+M@np.array(d)*r),'t':list(o+M@np.array([.0,-.02,0])),'fov':22}
shot(it,[dict(p=list(o+M@np.array([0,.1,.40])),t=list(o),fov=30),v([.8,.1,.5]),v([-.8,.1,.5]),v([.3,.1,-1]),v([-.5,.3,-.9])],'pv/a.jpg')
