from hold import *
import itertools
class FK:
    """kinematika cepat satu jari: hanya bergantung orientasi telapak"""
    def __init__(s,ch,q,f):
        s.c=ch.c;s.q=q;s.f=f;c=s.c;n=[f'finger{f}-{k}.{q}' for k in(1,2,3)];s.j=[c.i[x] for x in n];s.par=B.par[s.j[0]];v=np.where(sum(ch.W1[:,j] for j in s.j)>.3)[0];s.v=v;W=ch.W1[v];s.w=[W[:,j] for j in s.j];s.w0=1-sum(s.w);s.X=[ch.Vb[v]-c.H[j] for j in s.j];s.Xp=ch.Vb[v]-c.H[s.par];s.pn=c.hand[q]['palm'];s.ax=[u(np.cross(c.T[j]-c.H[j],s.pn)) for j in s.j];s.o=[c.H[s.j[0]]-c.H[s.par],c.H[s.j[1]]-c.H[s.j[0]],c.H[s.j[2]]-c.H[s.j[1]]];s.tail=c.T[s.j[2]]-c.H[s.j[2]];N=normals(ch.Vb,ch.F1)[v];s.pad=((N@s.pn)>.25)&(s.w[2]+s.w[1]>.5)
    def __call__(s,a,spread,Rp,Pp):
        R0=Rp@aa(s.ax[0],a[0])@aa(s.pn,spread);p0=Pp+Rp@s.o[0];R1=R0@aa(s.ax[1],a[1]);p1=p0+R0@s.o[1];R2=R1@aa(s.ax[2],a[2]);p2=p1+R1@s.o[2]
        X=s.w0[:,None]*(s.Xp@Rp.T+Pp)+s.w[0][:,None]*(s.X[0]@R0.T+p0)+s.w[1][:,None]*(s.X[1]@R1.T+p1)+s.w[2][:,None]*(s.X[2]@R2.T+p2);return X,p2+R2@s.tail
def fit_fingers(ch,q,sdf,goals,fingers=(2,3,4,5),spr=None,tolmm=.6,A=range(-20,76,8),P=range(4,101,8),D=(.35,.65),gw=14):
    c=ch.c;c.fk();tot=0;res={};spr=spr or {2:3,3:1,4:-1,5:-3}
    for f in fingers:
        k=ch.fk_[q,f] if hasattr(ch,'fk_') and (q,f) in ch.fk_ else FK(ch,q,f)
        if not hasattr(ch,'fk_'): ch.fk_={}
        ch.fk_[q,f]=k;Rp,Pp=c.R[k.par],c.P[k.par];best=(1e9,)
        def cost(a):
            X,t=k(a,spr[f],Rp,Pp);d=sdf(X);pen=np.maximum(-d-tolmm/1000,0);return pen.max()*400+pen.sum()*6+np.abs(d[k.pad]).mean()*35+np.linalg.norm(t-goals[f])*gw+max(0,a[0]-70)*.01+max(0,a[1]-72)*.03
        for a in A:
            for p in P:
                for dd in D:
                    x=cost((a,p,p*dd))
                    if x<best[0]: best=(x,a,p,p*dd)
        x,a,p,d_=best
        for st in(4,2,1):
            imp=True
            while imp:
                imp=False
                for da,dp,ddx in((st,0,0),(-st,0,0),(0,st,0),(0,-st,0),(0,0,st),(0,0,-st)):
                    n=(np.clip(a+da,-25,85),np.clip(p+dp,0,105),np.clip(d_+ddx,0,70));y=cost(n)
                    if y<x-1e-5: x=y;a,p,d_=n;imp=True
        c.finger(q,f,(a,p,d_),spr[f]);tot+=x;res[f]=(round(x,2),round(a),round(p),round(d_))
    return tot,res
def fit_thumb(ch,q,sdf,goal,tolmm=.6):
    c=ch.c;fv=fingerverts(ch,q);ix=np.r_[fv[1,1],fv[1,2],fv[1,3]];best=(1e9,)
    def cost(p): c.thumb(q,*p);d=sdf(skinpart(ch,ix));pen=np.maximum(-d-tolmm/1000,0);return pen.max()*400+pen.sum()*6+np.linalg.norm(c.pos('finger1-3.'+q,True)-goal)*20+abs(p[0])*.002+abs(p[1])*.002+p[3]*.001
    for p in itertools.product(range(-10,71,20),range(-30,41,14),(0,25,50),(0,30,60)):
        x=cost(p)
        if x<best[0]: best=(x,*p)
    x,*p=best
    for st in(8,4,2):
        imp=True
        while imp:
            imp=False
            for i in range(4):
                for s_ in(st,-st):
                    n=list(p);n[i]+=s_;lo,hi=((-15,75),(-35,45),(-10,60),(-10,75))[i]
                    if not lo<=n[i]<=hi: continue
                    y=cost(n)
                    if y<x-1e-4: x=y;p=n;imp=True
    c.thumb(q,*p);return round(x,2),p
def arm_adult(g,na=(-.50,0,-.87),wr=(.095,-.478,.045)):
    sh=g.sh;return g.c.arm('L',[sh[0]+wr[0],sh[1]+wr[1],sh[2]+wr[2]],[.35,0,-1],(0,-1,.02),na,clav=-5)
def hold(g,k,verbose=1):
    c=g.c;ia=arm_adult(g);na=u(c.G('wrist.L')@c.hand['L']['palm']);[c.finger('L',f,(2,4,2)) for f in(2,3,4,5)];c.thumb('L',-8,26,4,6)
    X,N=g.body();fvA=fingerverts(g,'L');ix=np.unique(np.r_[handmesh(g,'L')]);sA=sdf_mesh(X[ix],N[ix]);tips=np.concatenate([fvA[f,j] for f in(2,3,4,5) for j in(2,3)]);ip=np.setdiff1d(ix,tips);sP=sdf_mesh(X[ip],N[ip])
    M=(c.pos('finger3-1.L')+c.pos('finger4-1.L')+c.pos('finger2-1.L')+c.pos('finger5-1.L'))/4;kc=k.c;H=lambda n:kc.H[kc.i[n]];fv=fingerverts(k,'R');base=[x.copy() for x in kc.L];cen=.5*(H('finger3-1.R')+H('finger4-1.R'))*.62+H('wrist.R')*.38;lp=np.linalg.norm(cen-H('wrist.R'));best=None
    av=np.concatenate([fv['palm']]+[fv[f,j] for f in(2,3,4,5) for j in(1,)]);av2=np.concatenate([fv[f,j] for f in(2,3,4,5) for j in(2,3)]);lat=u(np.cross(na,[0,1,0]));lat=lat if lat[0]>0 else -lat
    FL={2:(-2,3,2),3:(-2,3,2),4:(-1,3,2),5:(0,4,2)}
    def put_(dy,dl,up,pit,it=10):
        fd=u(-lat+np.array([0,up,0]));pn=u(-na+np.array([0,pit,0]));T=M+np.array([0,dy,0])+lat*dl+na*.034;w=T-u(fd)*lp
        kc.root=np.array([w[0],0,w[2]])+lat*.0+np.array([.215,0,-.035])
        for _ in range(it):
            kc.L=[x.copy() for x in base];ii=kc.arm('R',w,(.15,-1,-.45),fd,pn,clav=4);[kc.finger('R',f,FL[f],{2:2,3:0,4:-1,5:-3}[f]) for f in FL];q=sP(skinpart(k,av)).min()
            if -.0006<q<.0004: break
            w=w-na*np.clip(q,-.006,.006)*1.
        return ii,w
    for dy in(.012,.018,.026):
        for dl in(-.004,.010):
            for up in(-.12,.02,.16):
                for pit in(-.15,.1):
                    ii,w=put_(dy,dl,up,pit);d=sP(skinpart(k,av));low=skinpart(k,av)[:,1].min();d2=sP(skinpart(k,av2));q=max(0,-d2.min()-.001)*60+max(0,(M[1]-.012)-low)*60+max(0,low-(M[1]-.002))*40+np.sort(d)[:60].mean()*20+max(0,ii['pergelangan']-20)*.02+max(0,abs(ii['puntir'])-60)*.02+max(0,-d.min()-.0008)*300
                    if best is None or q<best[0]: best=(q,dy,dl,up,pit)
    ii,w=put_(*best[1:],it=18)
    # jari anak melipat di tepi telapak satpam (sisi telunjuk)
    X,N=g.body();sA=sdf_mesh(X[ix],N[ix]);e2=c.pos('finger2-1.L')*.62+c.pos('wrist.L')*.38;hh=kc.pos('finger3-1.R')[1];gk={f:np.array([e2[0],0,e2[2]])-lat*.020-na*.004+np.array([0,kc.pos(f'finger{f}-1.R')[1]+.004,0]) for f in(2,3,4,5)};tk,rk=fit_fingers(k,'R',sA,gk,spr={2:2,3:0,4:-1,5:-3},A=range(-6,27,8),P=range(4,53,8),tolmm=.6);print('jari anak',rk)
    # jari satpam menutup punggung tangan anak
    KX,KN=k.body();kv=handmesh(k,'R');sK=sdf_mesh(KX[kv],KN[kv]);wk=kc.pos('wrist.R');mk=.5*(kc.pos('finger3-1.R')+kc.pos('finger4-1.R'));Rk=kc.G('wrist.R');dk=-(Rk@kc.hand['R']['palm']);ck=.5*(wk+mk)+dk*.013
    al=u(c.pos('finger5-1.L')-c.pos('finger2-1.L'));goals={f:ck+al*((f-3.5)*.0195)+np.array([0,.002,0])+dk*.006 for f in(2,3,4,5)};t,r=fit_fingers(g,'L',sK,goals,spr={2:-3,3:-1,4:1,5:4},A=range(0,86,8),P=range(4,101,8),tolmm=.5)
    for _ in range(3): # rapatkan tangan anak ke telapak lalu tutup lagi
        X,N=g.body();sQ=sdf_mesh(X[ix],N[ix]);n_=0
        while sQ(skinpart(k,av)).min()>-.0003 and n_<14: kc.root=kc.root-na*.0015;n_+=1
        kc.root=kc.root+na*.0015*(n_>0);KX,KN=k.body();sK=sdf_mesh(KX[kv],KN[kv]);sh_=-na*.0015*max(n_-1,0);goals={f:v+sh_ for f,v in goals.items()};t,r=fit_fingers(g,'L',sK,goals,spr={2:-3,3:-1,4:1,5:4},A=range(0,86,8),P=range(4,101,8),tolmm=.5)
        if n_<2: break
    X,N=g.body();sA=sdf_mesh(X[ix],N[ix]);edge=c.pos('finger5-1.L')*.55+c.pos('wrist.L')*.45;fk=fingerverts(k,'R');KX,KN=k.body();iv=np.r_[fk[2,1],fk[2,2],fk[2,3]];sO=sdf_mesh(KX[iv],KN[iv]);b1,b2=kc.pos('finger2-1.R'),kc.pos('finger2-2.R');th=fit_thumb(k,'R',lambda P:np.minimum(sA(P),sO(P)),b1*.30+b2*.70+np.array([0,.012,0])+dk*.002);KX,KN=k.body();sK=sdf_mesh(KX[kv],KN[kv]);t2=fit_thumb(g,'L',sK,.5*(kc.pos('finger2-3.R',True)+kc.pos('finger3-3.R',True))+dk*.018+np.array([0,.012,0]))
    X,N=g.body();KX,KN=k.body();p=-sdf_mesh(X[ix],N[ix])(KX[kv]).min()*1000
    if verbose: print('dewasa',ia,'\nanak',ii,'\n',[round(float(x),3) for x in best],r,'\njempol anak',th,'jempol satpam',t2,'\ntembus terdalam mm',round(p,2))
    return .5*(M+w)
if __name__=='__main__':
    g,k=setup();G=hold(g,k);S2,F2=cc(g.F1,g.S1.shape[0]);it=[]
    for n,ch,b,nl in(('g',g,[.50,.34,.25],[.68,.50,.43]),('k',k,[.60,.52,.47],[.70,.60,.55])):
        X=S2@(ch.S1@ch.c.skin());col=S2@paint(ch.c,ch.Vb,b,ch.V,ch.S1,ch.F1);m=nailmask(ch.c,S2@ch.Vb,F2)[:,None];W2=S2@ch.W1;keep=W2[:,[B.idx[b_] for b_ in B.order if b_.startswith(('lowerarm','wrist','finger','meta'))]].sum(1)>.6;F=F2[keep[F2].all(1)];it.append(dict(f=put(n,X,F,col*(1-m)+m*np.array(nl))))
    v=lambda d,r=.62,f=22:{'p':list(G+u(d)*r),'t':list(G+[.01,.01,0]),'fov':f}
    G=c0=.5*(g.c.pos('finger3-1.L')+k.c.pos('finger3-1.R'));shot(it,[v(d,.62,30) for d in([.35,.35,-1],[-.4,.2,-1],[.3,.2,1],[-1,.1,.5],[.1,-1,-.3],[.9,.5,-.6])],'pv/a.jpg')
