from wear import *
import trimesh
def tri(F): I=np.concatenate([F[:,[0,1,2]],F[:,[0,2,3]]]);return I[(I[:,0]!=I[:,2])&(I[:,1]!=I[:,2])&(I[:,0]!=I[:,1])]
def grid(nu,nv,wrap=False):
    f=[]
    for i in range(nu if wrap else nu-1):
        for j in range(nv-1): a=i*nv+j;b=((i+1)%nu)*nv+j;f.append([a,b,b+1,a+1])
    return np.array(f)
class Stick:
    """titik yang menempel ke permukaan kain (barisentrik) + jarak keluar"""
    def __init__(s,V,F,P,off):
        s.T=tri(F);m=trimesh.Trimesh(V,s.T,process=False);q,_,t=trimesh.proximity.closest_point(m,P);s.t=t;s.b=trimesh.triangles.points_to_barycentric(m.triangles[t],q);s.off=np.broadcast_to(off,len(P));s.F=F
    def at(s,V,N): I=s.T[s.t];return (V[I]*s.b[:,:,None]).sum(1)+u2((N[I]*s.b[:,:,None]).sum(1))*s.off[:,None]
def u2(a): return a/np.maximum(np.linalg.norm(a,axis=1,keepdims=True),1e-9)
class Rays:
    def __init__(s,V,F): s.m=trimesh.Trimesh(V,tri(F),process=False)
    def r(s,o,d,far=True):
        o=np.broadcast_to(o,d.shape);l,i,_=s.m.ray.intersects_location(o,d);R=np.full(len(d),np.nan)
        for p,k in zip(l,i):
            q=np.linalg.norm(p-o[k]);R[k]=q if np.isnan(R[k]) else (max(R[k],q) if far else min(R[k],q))
        return R
ARM=[B.idx[b] for b in B.order if any(b.startswith(x) for x in('upperarm','lowerarm','wrist','finger','metacarpal'))]
isarm=lambda F,th=.5:(B.W[F][:,:,ARM].sum(2)>th).any(1)
LEG=[B.idx[b] for b in B.order if any(b.startswith(x) for x in('upperleg','lowerleg','foot','toe'))]
def smooth(V,F,k,lam=.5,fix=None):
    n=len(V);E=np.unique(np.sort(np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,3]],F[:,[3,0]]]),1),axis=0);A=sp.csr_matrix((np.ones(2*len(E)),(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),(n,n));d=np.maximum(np.asarray(A.sum(1)).ravel(),1)
    for _ in range(k):
        L=(A@V)/d[:,None];q=V+lam*(L-V);V=q if fix is None else np.where(fix[:,None],V,q)
    return V
def loopmask(F,n):
    m=np.zeros(n,bool)
    for l in loops(F): m[l]=1
    return m
def barrel(V,m,tp,ref=None):
    """dada-perut anak dijadikan tabung halus (untuk jatuhnya gaun longgar), bentuk badan tidak terlihat"""
    R=V[m] if ref is None else ref;ys=np.linspace(.48*tp,.84*tp,14);A=[];
    for y in ys: q=R[abs(R[:,1]-y)<.018*tp];A.append([np.percentile(abs(q[:,0]),97),q[:,2].max(),q[:,2].min()])
    A=np.array(A)
    for _ in range(6): A[1:-1]=.5*A[1:-1]+.25*(A[2:]+A[:-2])
    ax,zf,zb=[np.interp(V[:,1],ys,A[:,k]) for k in range(3)];zc=(zf+zb)/2;az=(zf-zb)/2;x,z=V[:,0],V[:,2]-zc;t=np.arctan2(z/az,x/ax);c,s=np.cos(t),np.sin(t);e=.80;X=ax*np.sign(c)*abs(c)**e;Z=az*np.sign(s)*abs(s)**e;w=m*np.clip((V[:,1]/tp-.47)/.05,0,1)*np.clip((.815-V[:,1]/tp)/.04,0,1)
    o=V.copy();o[:,0]=V[:,0]*(1-w)+X*w;o[:,2]=V[:,2]*(1-w)+(Z+zc)*w;return o
class Guard(Dress):
    def __init__(s):
        super().__init__(person(1,.62,.60,.56,.555));c=s.c;V=s.V;s.sh=c.pos('upperarm01.L').copy();s.yb=yb=.985
        s.sX,s.sF,s.sW,_=s.garment(lambda m,v,F:((v[:,:,1].min(1)>yb-.04)|isarm(F))&(m[:,1]<1.455-.30*m[:,2]),2,lambda X:np.where((X[:,1]<yb+.045)&(abs(X[:,0])<.25),.0025,.010-.0065*np.clip((X[:,1]-1.385)/.03,0,1)*(np.hypot(X[:,0],X[:,2])<.12)))
        s.pX,s.pF,s.pW,_=s.garment(lambda m,v,F:(v[:,:,1].max(1)<yb+.055)&~isarm(F)&(v[:,:,1].min(1)>.055),2,.0115)
        s.sp=edgepin(s.sF,len(s.sX),lambda m:True,s.sX,1)|((s.sX[:,1]<yb+.018)&(abs(s.sX[:,0])<.25));s.pp=edgepin(s.pF,len(s.pX),lambda m:m[1]>.6,s.pX,2)
        # manset: jarak rest ke tepi lengan
        s.cuff={}
        lo=loops(s.sF);wr=[l for l in lo if abs(s.sX[l][:,0].mean())>.3];s.cuffd=np.min([np.linalg.norm(s.sX[:,None]-s.sX[l][None],axis=2).min(1) for l in wr],axis=0)
        nk=[l for l in lo if s.sX[l][:,1].mean()>1.3][0];s.neck=nk
        s._collar();s._belt();s._shoes();s._cap();s._decal()
    def _collar(s):
        # kerah lipat: berdiri memeluk leher lalu jatuh ke luar
        V=s.V;R=Rays(V,BF);L=s.sX[s.neck];c=L.mean(0);n=72;gap=np.radians(9);a=np.linspace(gap,2*np.pi-gap,n);d=np.c_[np.sin(a),0*a,np.cos(a)];c=np.array([0,1.43,L[:,2].mean()])
        la=np.arctan2(L[:,0]-c[0],L[:,2]-c[2])%(2*np.pi);o=np.argsort(la);per=lambda y:np.interp(a,np.r_[la[o]-2*np.pi,la[o],la[o]+2*np.pi],np.tile(y[o],3))
        base=np.c_[0*a,1.428-.024*np.cos(a),0*a];rows=[];front=np.exp(-(np.minimum(a,2*np.pi-a)/.55)**2)
        def ring(h,off):
            y=base[:,1]+h;o_=np.c_[0*a+c[0],y,0*a+c[2]];r=R.r(o_,d);r=np.where(np.isnan(r)|(r>.10),np.nanmedian(r),r);r=.5*r+.25*(np.roll(r,1)+np.roll(r,-1));return o_+d*(r+off)[:,None]
        st=.030;rows=[ring(-.006,.0062),ring(st*.5,.0085),ring(st,.0080),ring(st+.0035,.0100),ring(st+.002,.0140)];top=rows[-1];ln=.040+.022*front
        for t in(.33,.66,1.): p=top.copy();p[:,1]-=ln*t;p+=d*(.006+.020*t+.004*t*front)[:,None];rows.append(p)
        e=rows[-1]-d*.0022;rows.append(e);P=np.stack(rows,1).reshape(-1,3);k=cKDTree(V[np.unique(BF)]);W=B.W[np.unique(BF)][k.query(P)[1]]
        # kerah ikut dada/leher bawah, bukan kepala
        q=np.zeros_like(W);q[:,B.idx['spine01']]=1;s.colX,s.colF,s.colW=P,grid(n,len(rows)),q
    def _belt(s):
        yb=s.yb;R=Rays(s.V,BF);n=96;a=np.linspace(0,2*np.pi,n,endpoint=False);d=np.c_[np.sin(a),0*a,np.cos(a)];o=np.array([0,yb+.012,.0]);r=[]
        T=B.F[B.G=='helper-tights'];R=Rays(s.V,T[~isarm(T)]);r=[R.r(o+[0,h,0],d) for h in(-.02,0,.02)];r=np.nanmax(r,0);
        for _ in range(6): r=.5*r+.25*(np.roll(r,1)+np.roll(r,-1))
        P=[]
        for h,of in((-.021,.012),(-.021,.0185),(-.017,.0205),(.017,.0205),(.021,.0185),(.021,.012)): P.append(o+[0,h,0]+d*(r+of)[:,None])
        P=np.stack(P,1).reshape(-1,3);v=np.unique(T);W=B.W[v][cKDTree(s.V[v]).query(P)[1]];W[:,ARM]=0;s.beX,s.beF,s.beW=P,grid(n,6,True),W/W.sum(1,keepdims=True)
        # gesper
        fz=(o+d*(r+.0215)[:,None])[0];bx=trimesh.creation.box([.050,.038,.006]);bx.apply_translation(fz+[0,0,0]);s.bkX=np.array(bx.vertices);s.bkF=np.c_[bx.faces,bx.faces[:,2]];W=np.zeros((8,len(B.order)));W[:,B.idx['spine05']]=1;s.bkW=W
    def _shoes(s):
        s.shoe=[]
        for q in 'LR':
            f=[B.idx[b] for b in B.order if b.endswith('.'+q) and (b.startswith('foot') or b.startswith('toe'))];v=np.unique(BF);v=v[B.W[v][:,f].sum(1)>.5];X=s.V[v];toe=X[X[:,2].argmax()];hl=X[X[:,2].argmin()];ax=u([toe[0]-hl[0],0,toe[2]-hl[2]]);sd=np.cross([0,1,0],ax);o=np.array([hl[0],0,hl[2]]);t=(X-o)@ax;w=(X-o)@sd;L=t.max()+.020;nu,nv=46,40;U=np.linspace(0,1,nu);P=[]
            def wid(tt,sg):
                m=(abs(t-tt)<.02);return (max((w[m]*sg).max(),.012) if m.any() else .012)
            zz=np.linspace(-.010,L-.010,nu);wl=np.array([wid(np.clip(z,.012,t.max()-.03),1) for z in zz]);wr=np.array([wid(np.clip(z,.012,t.max()-.03),-1) for z in zz])
            for _ in range(5):
                for A in(wl,wr): A[1:-1]=.5*A[1:-1]+.25*(A[2:]+A[:-2])
            cap=np.sqrt(np.clip(1-np.clip((zz-(L-.010-.062))/.062,0,1)**2,0,1));he=np.sqrt(np.clip(1-np.clip((.026-zz-.0)/.036,0,1)**2,0,1));sh=np.minimum(cap,he)
            top=np.interp(zz,[-.01,.0,.03,.085,.115,.15,.19,.225,L-.01],[.10,.118,.128,.128,.105,.080,.064,.055,.050])*np.where(cap<1,.35+.65*cap,1)
            for i,z in enumerate(zz):
                for j in range(nv):
                    a=2*np.pi*j/nv;ca,sa=np.cos(a),np.sin(a);W_=((wl[i] if ca>0 else wr[i])+.007)*max(sh[i],.02);
                    x=np.sign(ca)*abs(ca)**.72*W_;y=(max(sa,-1)*.5+.5);y=(np.sign(sa)*abs(sa)**.8*.5+.5)*top[i];nar=1-.42*np.clip((y-.055)/.06,0,1)*(zz[i]<.12)
                    P.append(o+ax*z+sd*x*nar+[0,y-.004,0])
            P=np.array(P);F=grid(nu,nv);F=np.concatenate([F,np.c_[np.arange(nu-1)*nv+nv-1,(np.arange(nu-1)+1)*nv+nv-1,(np.arange(nu-1)+1)*nv,np.arange(nu-1)*nv]])
            # sol: garis luar diekstrusi
            n2=2*nu;ol=[o+ax*z+sd*(wl[i]+.0105)*max(sh[i],.05) for i,z in enumerate(zz)]+[o+ax*z-sd*(wr[i]+.0105)*max(sh[i],.05) for i,z in reversed(list(enumerate(zz)))];ol=np.array(ol);hs=np.array([.0]*nu*2);z2=np.r_[zz,zz[::-1]]
            ctr=ctr0=ol.mean(0);rows=[ctr0+(ol-ctr0)*.90+[0,.016,0],ol+[0,.013,0],ol+[0,-.018,0]];rows.append(ctr+(ol-ctr)*.02+[0,-.018,0]);SP=np.stack(rows,1).reshape(-1,3);SF=grid(n2,4,True)
            s.shoe.append((q,P,F,SP,SF))
    def _cap(s):
        V=s.V;v=np.unique(BF);hd=v[B.W[v][:,B.idx['head']]>.5] if (B.W[v][:,B.idx['head']]>.5).any() else v;X=V[v];top=X[:,1].max();sk=X[(X[:,1]>top-.10)];cz=(sk[:,2].max()+sk[:,2].min())/2;yr=top-.098;C=np.array([0,yr,cz]);R=Rays(V,BF);s.capC=C;nu,nv=96,26;a=np.linspace(0,2*np.pi,nu,endpoint=False);P=[]
        for t in a:
            for j in range(nv):
                ph=np.pi/2*j/(nv-1);P.append([np.sin(t)*np.cos(ph),np.sin(ph),np.cos(t)*np.cos(ph)])
        D=np.array(P);tilt=-.10;st=np.c_[0*D[:,0],-.012+D[:,2]*.20*(.5)*(np.cos(np.arcsin(D[:,1])))*.35,0*D[:,0]];o=C+st*0
        # bidang tepi: depan sedikit lebih tinggi dari belakang
        o=np.broadcast_to(C,D.shape)+np.c_[0*D[:,0],.018*D[:,2]*(1-D[:,1]),0*D[:,0]];r=R.r(o,D)
        r=np.where(np.isnan(r),np.nanmean(r),r);r=r.reshape(nu,nv);
        for _ in range(10): r=.4*r+.15*(np.roll(r,1,0)+np.roll(r,-1,0))+.15*(np.c_[r[:,1:],r[:,-1:]]+np.c_[r[:,:1],r[:,:-1]])
        ph=np.linspace(0,1,nv)[None];fr=np.clip(np.cos(a),0,1)[:,None];r=r+.0095+.012*np.sin(np.pi*ph*.9)*(.35+.65*fr)+.004*ph;r-=.0011*np.exp(-((((a[:,None]+np.pi/6)%(np.pi/3))-np.pi/6)/.018)**2)*(ph>.05)
        P=o+D*r.reshape(-1)[:,None];inn=P.reshape(nu,nv,3)[:,:1]-D.reshape(nu,nv,3)[:,:1]*.004+[0,.004,0];Q=np.concatenate([inn,P.reshape(nu,nv,3)],1);s.capX=Q.reshape(-1,3);s.capF=grid(nu,nv+1,True)
        rim=P.reshape(nu,nv,3)[:,0];m=44;b=np.linspace(-.98,.98,m);rx=np.array([[np.interp(t%(2*np.pi),np.r_[a,2*np.pi],np.r_[rim[:,k],rim[:1,k]]) for k in range(3)] for t in b]);k=9;rows=[];w=np.clip(1-(b/.985)**2,0,1)**.42
        for j in range(k):
            t=j/(k-1);p=rx+np.c_[np.sin(b)*.10*t*.35,0*b,np.full(m,1.)]*(np.c_[w*0+1,w,.070*w*t])*1.0;p[:,1]+=.004-.010*t-.010*t*(np.abs(b)/.98)**2-.9*(rx[:,0]**2)*t;rows.append(p)
        T_=np.stack(rows,1);U_=T_-[0,.0032,0];s.brX=np.concatenate([T_.reshape(-1,3),U_.reshape(-1,3)]);g=grid(m,k);n_=m*k;ed=[[i*k+k-1,(i+1)*k+k-1,(i+1)*k+k-1+n_,i*k+k-1+n_] for i in range(m-1)];s.brF=np.concatenate([g,g[:,::-1]+n_,ed])
    def _decal(s):
        s.st={}
        def patch(name,c,ux,uy,w,h,nu,nv,off,keep=None):
            U=np.linspace(-.5,.5,nu);Vv=np.linspace(-.5,.5,nv);P=np.array([np.array(c)+np.array(ux)*w*a+np.array(uy)*h*b for a in U for b in Vv]);uv=np.array([[a+.5,b+.5] for a in U for b in Vv]);k=(s.sW[s.sF][:,:,ARM].sum(2)<.5).all(1) if keep is None else keep;n_=np.cross(ux,uy);T_=tri(s.sF[k]);m_=trimesh.Trimesh(s.sX,T_,process=False);l_,ir,_=m_.ray.intersects_location(P+n_*.5,np.tile(-n_.astype(float),(len(P),1)));dd=np.full(len(P),9.);Pq=P.copy()
            for a_,j_ in zip(l_,ir):
                q_=np.linalg.norm(a_-P[j_]-n_*.5)
                if q_<dd[j_]: dd[j_]=q_;Pq[j_]=a_
            s.st[name]=(Stick(s.sX,s.sF[k],Pq,off),grid(nu,nv),uv)
        patch('teks',[0,1.255,-.16],[-1,0,0],[0,1,0],.225,.056,40,12,.0014)
        patch('dada',[.085,1.245,.16],[1,0,0],[0,1,0],.075,.018,12,5,.0022);patch('dada2',[-.085,1.245,.16],[1,0,0],[0,1,0],.075,.018,12,5,.0022)
        for n_,x in(('saku1',.085),('saku2',-.085)): patch(n_,[x,1.185,.17],[1,0,0],[0,1,0],.105,.10,16,14,.0018)
        patch('tutup1',[.085,1.224,.17],[1,0,0],[0,1,0],.110,.034,16,7,.0034);patch('tutup2',[-.085,1.224,.17],[1,0,0],[0,1,0],.110,.034,16,7,.0034)
        patch('kancing',[0,1.20,.18],[1,0,0],[0,1,0],.032,.40,6,60,.0022);patch('punggung',[0,1.335,-.16],[-1,0,0],[0,1,0],.33,.0022,50,2,.0009)
    def cloths(s): return [(Cloth(s.sX,s.sF,s.sp,1.035,.18),s.sX,s.sW),(Cloth(s.pX,s.pF,s.pp,1.02,.2),s.pX,s.pW)]
class Kid(Dress):
    def __init__(s,age=.132,gender=.35,P=None,hem=.335,arm=.56,flare=.42):
        V=person(gender,age,.45,.47,.5) if P is None else P;w_=np.isin(np.arange(len(V)),np.unique(BF));tp=V[np.unique(BF)][:,1].max();V0_=V.copy();V=barrel(V,w_&(B.W[:,ARM].sum(1)<.45),tp);super().__init__(V);c=s.c;s.H=V[np.unique(BF)][:,1].max();s.sh=c.pos('upperarm01.L').copy();hip=c.pos('upperleg01.L')[1];s.hip=hip
        T=B.F[B.G=='helper-tights'];el=c.pos('lowerarm01.L');s.el=el;ax=u(el-s.sh);sL=arm*np.linalg.norm(el-s.sh);nk=c.pos('neck01')[1]
        def keep(m,v,F):
            a=isarm(F);t=np.abs(m-[0,0,0]);d=np.c_[abs(m[:,0]),m[:,1],m[:,2]]-s.sh;return np.where(a,(d@ax<sL),(v[:,:,1].min(1)>hip+.005))&(m[:,1]<nk+.012-.30*np.maximum(m[:,2],0)-.0*m[:,2])
        F=T[keep(V[T].mean(1),V[T],T)];v,F=compact(F);W=B.W[v];X=snap(V[v],F);bx=~loopmask(F,len(X));X=barrel(X,W[:,ARM].sum(1)<.45,tp,ref=V0_[w_&(B.W[:,ARM].sum(1)<.45)]);X=np.where(bx[:,None],smooth(X,F,5,.5,~bx),X);X=X+normals(X,F)*(.010+.012*bx)[:,None]
        lo=loops(F);l=min(lo,key=lambda q:X[q][:,1].mean());P=X[l];cen=P.mean(0);a=np.arctan2(P[:,0]-cen[0],P[:,2]-cen[2]);n0=len(X);k=9;yh=s.H*hem;new=[];NW=[];hipW=np.zeros(len(B.order));hipW[B.idx['root']]=1
        for j in range(1,k+1):
            t=j/k;Q=P.copy();rad=np.hypot(P[:,0]-cen[0],P[:,2]-cen[2]);g=1+flare*t;Q[:,0]=cen[0]+(P[:,0]-cen[0])*g;Q[:,2]=cen[2]+(P[:,2]-cen[2])*(1+flare*1.47*t);Q[:,1]=P[:,1]*(1-t)+yh*t;new.append(Q);NW.append(np.tile(hipW,(len(l),1)))
        X=np.concatenate([X]+new);W=np.concatenate([W]+NW);m=len(l);f=[]
        for j in range(k):
            A=l if j==0 else n0+(j-1)*m+np.arange(m);Bb=n0+j*m+np.arange(m)
            for i in range(m): f.append([A[(i+1)%m],A[i],Bb[i],Bb[(i+1)%m]])
        F=np.concatenate([F,np.array(f)]);S,F2=sub(F,None,len(X),2);s.gX,s.gF,s.gW=S@X,F2,S@W;s.gp=edgepin(F2,len(s.gX),lambda m:m[1]>nk-.06 and abs(m[0])<.05,s.gX,2)
    def cloths(s): return [(Cloth(s.gX,s.gF,s.gp,1.02,.10),s.gX,s.gW)]

class Hair:
    """helai pita: akar di kulit kepala, turun mengikuti gravitasi, tidak menembus kepala"""
    def __init__(s,V,n,length,front=None,part=0,seed=3,wid=.0011,seg=11,puff=.010,stop=None,scalp=None,pose=None):
        r=np.random.default_rng(seed);v=np.unique(BF);S,F1=cc(BF,len(V));X=S@V;N=normals(X,F1);W=S@B.W;hd=W[:,B.idx['head']];used=np.zeros(len(X),bool);used[np.unique(F1)]=1
        top=X[used][:,1].max();h=used&(X[:,1]>top-.35*(top*.15+.1)-.12);cz=X[h&(X[:,1]>top-.05)][:,2].mean();s.top,s.cz=top,cz
        f=F1[(used[F1].all(1))&(X[F1][:,:,1].min(1)>top-.22)];fc=X[f].mean(1);fn=N[f].mean(1);ok=scalp(fc-[0,top,cz],fn);f=f[ok];ar=np.linalg.norm(np.cross(X[f[:,2]]-X[f[:,0]],X[f[:,3]]-X[f[:,1]]),axis=1);p=r.choice(len(f),n,p=ar/ar.sum());a,b=r.random(n),r.random(n);w=np.c_[(1-a)*(1-b),a*(1-b),a*b,(1-a)*b];P=(X[f[p]]*w[:,:,None]).sum(1);Nn=u2((N[f[p]]*w[:,:,None]).sum(1))
        body=X[used&(X[:,1]>top-.5)];bn=N[used&(X[:,1]>top-.5)];R_=np.eye(3);C_=lambda q:q
        if pose is not None: Xp=pose['skin'](X,W);Np=normals(Xp,F1);sel=used&(Xp[:,1]>Xp[used][:,1].max()-.85);body=Xp[sel];bn=Np[sel];R_=pose['R'];C_=pose['h']
        kt=cKDTree(body);L=length(P-[0,top,cz],r);stop_y=stop(P-[0,top,cz],r) if stop is not None else None;dl=L/seg;cr=np.array([part,top,cz-.012]);d=P-cr;d[:,1]*=.4
        if front is not None: d=u2(d)+front(P-[0,top,cz])
        d=u2(d-Nn*(d*Nn).sum(1)[:,None]);d=d@R_.T;P=C_(P);Nn=Nn@R_.T;Q=[P-Nn*.001];jit=r.standard_normal((n,3))*.05;lay=puff*(.15+.95*r.random(n));ld=np.ones(n,bool)
        for k in range(seg):
            _,i=kt.query(Q[-1]);nn=bn[i];h0=((Q[-1]-body[i])*nn).sum(1);nr=(h0<.02)
            d=u2(d+np.array([0,-1.,0])*(.30+.05*k)+jit*.35);dn=(d*nn).sum(1);d=np.where((nr&((dn>0)|(nn[:,1]>-.1)))[:,None],d-nn*(dn*.92)[:,None],d);d=u2(d);q=Q[-1]+d*dl[:,None]
            for _ in range(3):
                dd,i=kt.query(q);h_=((q-body[i])*bn[i]).sum(1);tgt=lay*min(1,(k+1)/2.5);push=(h_<tgt)&(dd<.05);pull=(h_>tgt)&(h_<.030)&(bn[i][:,1]>-.05);q=q+bn[i]*np.where(push,tgt-h_,np.where(pull,(tgt-h_)*.6,0))[:,None]
            d=u2(q-Q[-1]);
            if stop is not None: lim=(top if pose is None else body[:,1].max())+stop_y;dead=(Q[-1][:,1]<=lim);q=np.where(dead[:,None],Q[-1]+np.array([0,-1e-5,0]),q);ov=(q[:,1]<lim)&~dead;f_=((Q[-1][:,1]-lim)/np.maximum(Q[-1][:,1]-q[:,1],1e-6))[:,None];q=np.where(ov[:,None],Q[-1]+(q-Q[-1])*np.clip(f_,0,1),q)
            Q.append(q)
        Q=np.stack(Q,1);t=np.gradient(Q,axis=1);t/=np.maximum(np.linalg.norm(t,axis=2,keepdims=True),1e-9);out=Q-C_(np.array([[0,top-.09,cz]]))[0];out[:,:,1]*=.3;out/=np.linalg.norm(out,axis=2,keepdims=True);sd=np.cross(t,out);sd/=np.maximum(np.linalg.norm(sd,axis=2,keepdims=True),1e-9);tw=r.uniform(-.7,.7,n)[:,None,None];sd=sd*np.cos(tw)+out*np.sin(tw);wd=wid*(1-.75*np.linspace(0,1,seg+1)**3)[None,:,None]*r.uniform(.7,1.4,n)[:,None,None]
        s.X=np.stack([Q-sd*wd,Q+sd*wd],2).reshape(-1,3);m=seg+1;b=np.arange(n)[:,None]*2*m+2*np.arange(seg)[None];b=b.ravel();s.F=np.c_[b,b+1,b+3,b+2];nn=u2((out+.35*sd*0).reshape(-1,3));s.N=np.repeat(nn,2,0)+np.tile(np.array([[-.45],[.45]]),(len(nn),1))*np.repeat(sd.reshape(-1,3),2,0);s.N=u2(s.N);c=r.uniform(.5,1.35,n);s.C=np.repeat(c,2*m)
