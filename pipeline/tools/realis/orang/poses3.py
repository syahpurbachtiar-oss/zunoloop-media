# cerita 2 (TITIPAN): kurir naik motor, ibu, bapak tua, tukang kopi, pocong
from bake import *
from civil import *
import t5g
from t5g import grip_phone
from mh import tgt,person
which=sys.argv[1].split(',');T0=time.time();rest=[np.eye(3) for _ in B.order]
def fresh(ch): ch.c.root=np.zeros(3);ch.c.L=[x.copy() for x in rest];return ch.cloths()
def pm(o,M,k='hp'): return {k:[*M[:,0],0,*M[:,1],0,*M[:,2],0,*o,1]}
def panjang(c): return np.linalg.norm(c.H[c.i['wrist.L']]-c.H[c.i['lowerarm01.L']])+np.linalg.norm(c.H[c.i['lowerarm01.L']]-c.H[c.i['upperarm01.L']])
def kapsul(a,b,r):
    a,b=np.array(a,float),np.array(b,float);d=b-a;L=d@d
    return lambda X:np.linalg.norm(X-a-np.clip(((X-a)@d)/L,0,1)[:,None]*d,axis=1)-r
def duduk(c,up=-82,lo=80,sp_=6,sway=((('spine05',4),('spine04',4),('spine03',4),('neck01',-6)))):
    for q in 'LR': m=1 if q=='L' else -1;c.rot('upperleg01.'+q,[1,0,0],up);c.rot('upperleg01.'+q,[0,1,0],m*sp_);c.rot('lowerleg01.'+q,[1,0,0],lo)
    for b,a in sway: c.rot(b,[1,0,0],a)
    c.fk()
if 'Gmotor' in which:
    g,k=setup();c=g.c;GL=GuardLook(g);duduk(c,-80,84,9,(('spine05',5),('spine04',5),('spine03',4),('neck01',-8)));hip=c.pos('upperleg01.L');by,bz=hip[1]+.235,hip[2]+.455;r=.0165
    for q in 'LR':
        m=1 if q=='L' else -1;bar=np.array([m*.315,by,bz]);dr=u([m*1,.02,-.12]);s=kapsul(bar-dr*.075,bar+dr*.075,r);fv=fingerverts(g,q);H=lambda n:c.H[c.i[n]];Lp=np.linalg.norm(H('finger3-1.'+q)-H('wrist.'+q));fd=u(np.array([0,-.10,1])-dr*(dr@np.array([0,-.10,1])));pn=u(np.cross(dr,fd))*1.
        if pn[1]>0: pn=-pn
        w=bar-fd*(Lp*.78)-pn*.030;base=cp(c)
        for _ in range(20):
            c.L=[x.copy() for x in base];i=c.arm(q,w,[m*.75,-1,-.35],fd,pn,clav=2);[c.finger(q,f,(20,20,10)) for f in(2,3,4,5)];d=s(skinpart(g,np.r_[fv['palm'],fv[2,1],fv[3,1],fv[4,1],fv[5,1]])).min()
            if abs(d-.0003)<.0005: break
            w=w-pn*np.clip(-(d-.0003),-.008,.008)
        g.fk_={};goals={f:bar+dr*((c.pos(f'finger{f}-1.{q}')-bar)@dr)+pn*.024-fd*.006 for f in(2,3,4,5)};t,res=fit_fingers(g,q,s,goals,spr={2:2,3:0,4:-1,5:-3},A=range(0,86,8),P=range(4,101,8),gw=20,tolmm=.4);tt=fit_thumb(g,q,s,bar-dr*.042+pn*.020+fd*.008);allv=np.concatenate([fv[f,k_] for f in range(1,6) for k_ in(1,2,3)]+[fv['palm']]);print('stang',q,i,res,tt,'tembus mm',round(float(-s(skinpart(g,allv)).min()*1000),2))
    L=cp(c);foot=c.pos('foot.L').tolist();cl=fresh(g);go(g,cl,L,n=44);GL.pack('g_motor',[GL.snap(cl)],dict(pinggul=hip.tolist(),stang=[.315,by,bz],kaki=foot,lutut=c.pos('lowerleg01.L').tolist()))
# ---------- kain bungkus: jari-jari selubung cembung tiap irisan tinggi
from scipy.spatial import ConvexHull
from scipy.ndimage import gaussian_filter1d as gf,gaussian_filter
def selubung(X,ys,nt=160,off=.012,dy=.022):
    th=np.linspace(0,2*np.pi,nt,endpoint=False);D=np.c_[np.sin(th),np.cos(th)];R=np.zeros((len(ys),nt));C=np.zeros((len(ys),2))
    for i,y in enumerate(ys):
        P=X[abs(X[:,1]-y)<dy][:,[0,2]]
        if len(P)<8: R[i]=R[i-1]*.0+.004 if i else .004;C[i]=C[i-1];continue
        h=P[ConvexHull(P).vertices];c0=.5*(h.max(0)+h.min(0));C[i]=c0;Q=h-c0;E=np.roll(Q,-1,0)-Q;n=np.c_[E[:,1],-E[:,0]];n/=np.linalg.norm(n,axis=1)[:,None]+1e-12;d=(n*Q).sum(1);t=D@n.T;R[i]=np.where(t>1e-6,d/np.maximum(t,1e-6),1e9).min(1)+off
    return th,R,C
def kulitkain(th,ys,R,C):
    n,m=R.shape;X=np.stack([C[:,0:1]+R*np.sin(th),np.repeat(ys[:,None],m,1),C[:,1:2]+R*np.cos(th)],2).reshape(-1,3);i=np.arange(n-1)[:,None]*m;j=np.arange(m)[None];F=np.stack([i+j,i+(j+1)%m,i+m+(j+1)%m,i+m+j],2).reshape(-1,4);return X,F
def tali(th,y,R0,C0,r=.0055,ekor=True):
    # tali melingkar + simpul + dua ekor
    m=len(th);a=np.linspace(0,2*np.pi,9)[:-1];P=[];rr=R0+r*.7
    for t,q in zip(th,rr):
        o=np.array([C0[0]+q*np.sin(t),y+.004*np.sin(3*t),C0[1]+q*np.cos(t)]);n=np.array([np.sin(t),0,np.cos(t)]);P.append(o+np.outer(np.cos(a),n)*r+np.outer(np.sin(a),[0,1,0])*r*1.25)
    P=np.concatenate(P);k=len(a);F=[[i*k+j,((i+1)%m)*k+j,((i+1)%m)*k+(j+1)%k,i*k+(j+1)%k] for i in range(m) for j in range(k)]
    if ekor:
        f=np.array([C0[0],y,C0[1]+rr[0]])
        for sg in(-1,1):
            q=[f+np.array([sg*x,yy,z]) for x,yy,z in((0,0,.004),(.012,.006,.012),(.022,-.010,.013),(.028,-.040,.008),(.030,-.075,.006))];o=len(P);N=len(q)
            for e in q: P=np.concatenate([P,e+np.c_[np.cos(a),0*a,np.sin(a)]*r*.9])
            F+=[[o+i*k+j,o+(i+1)*k+j,o+(i+1)*k+(j+1)%k,o+i*k+(j+1)%k] for i in range(N-1) for j in range(k)]
    return P,np.array(F)
def bolong(P,F,q,dalam=.020,ke=None,r=.0042):
    # potong daerah q<1 rapi, bibir ke dalam (normal sendiri), keliman bulat di tepi. kembali: titik, muka, normal, jumlah titik kain
    N0=normals(P,F);I=tri(F);n0=len(P);P=[np.array(x) for x in P];N=[np.array(x) for x in N0];V=q-1;ed={};seg=[]
    def cut(a,b):
        k=(min(a,b),max(a,b))
        if k not in ed: t=V[k[0]]/(V[k[0]]-V[k[1]]);P.append(P[k[0]]*(1-t)+P[k[1]]*t);n=N[k[0]]*(1-t)+N[k[1]]*t;N.append(n/(np.linalg.norm(n)+1e-9));ed[k]=len(P)-1
        return ed[k]
    S=(V[I]>=0);n=S.sum(1);out=[list(x) for x in I[n==3]]
    for t,m in zip(I[(n==1)|(n==2)],S[(n==1)|(n==2)]):
        k=int(m.sum());a0=int(np.argmax(m)) if k==1 else int(np.argmin(m));a,b,c_=t[a0],t[(a0+1)%3],t[(a0+2)%3];x,y=cut(a,b),cut(a,c_)
        if k==1: out.append([a,x,y])
        else: out+=[[x,b,c_],[x,c_,y]]
    E=np.array([P[i] for i in ed.values()]);an=np.arctan2((E[:,1]-ke[1])/1.45,E[:,0]-ke[0]);o=np.argsort(an);an=an[o];E=E[o];g=np.linspace(-np.pi,np.pi,140,endpoint=False);R=np.stack([np.interp(g,np.r_[an-2*np.pi,an,an+2*np.pi],np.tile(E[:,k],3)) for k in range(3)],1);R=gf(R,1.6,axis=0,mode='wrap')
    m=len(g);T=np.roll(R,-1,0)-np.roll(R,1,0);T/=np.linalg.norm(T,axis=1)[:,None];U=np.array([ke[0],ke[1],0])-R;U[:,2]=0;U-=T*(U*T).sum(1)[:,None];U/=np.linalg.norm(U,axis=1)[:,None];W=np.cross(T,U);b0=len(P);na=10
    for i in range(m):
        for k in range(na): a=k/na*2*np.pi;d=U[i]*np.cos(a)+W[i]*np.sin(a);P.append(R[i]+d*r);N.append(d)
    out=[list(map(int,x)) for x in out]
    for i in range(m):
        for k in range(na): a,b,c_,d=b0+i*na+k,b0+((i+1)%m)*na+k,b0+((i+1)%m)*na+(k+1)%na,b0+i*na+(k+1)%na;out+=[[a,b,c_],[a,c_,d]]
    b1=len(P)
    for z in(0,1):
        for i in range(m): P.append(R[i]+np.array([0,0,-dalam*z])+U[i]*.001);N.append(U[i])
    for i in range(m): j=(i+1)%m;out+=[[b1+i,b1+j,b1+m+j],[b1+i,b1+m+j,b1+m+i]]
    P=np.array(P);N=np.array(N);out=np.array(out);g_=np.cross(P[out[:,1]]-P[out[:,0]],P[out[:,2]]-P[out[:,0]]);b=(g_*N[out].mean(1)).sum(1)<0;out[b]=out[b][:,[0,2,1]];return P,out,N
if 'Pocong' in which:
    g,k=setup();c=g.c;s=g.sh
    for q in 'LR': m=1 if q=='L' else -1;c.rot(f'upperleg01.{q}',[0,0,1],-m*3.0);c.arm(q,[m*.045,s[1]-.44,s[2]+.17],[m*1,-.35,-.2],[-m*1,-.25,.25],[0,-.2,-1],clav=-6);c.finger(q,3,(10,10,5))
    for q in 'LR': c.rot(f'foot.{q}',[1,0,0],28)
    c.fk();g.Vb=g.Vb+g.S1@(.1*.98*(tgt('expression/units/asian/eye-left-closure')+tgt('expression/units/asian/eye-right-closure')));X,_=g.body();X=X[g.used] if hasattr(g,'used') else X;top=X[:,1].max();bot=X[:,1].min();print('tinggi',bot,top)
    ys=np.r_[np.linspace(bot-.10,top+.17,420)];th,R,C=selubung(X,ys);C=gf(C,14,axis=0,mode='nearest')
    ka,kk=top+.030,bot-.030;R=np.where((ys>top-.004)[:,None],.05,R);R=np.where((ys<bot+.01)[:,None],.05,R);R=gaussian_filter(R,[5,2.2],mode=['nearest','wrap']);r=np.random.default_rng(4);T=np.array([ka,c.pos('neck02')[1]-.012,c.pos('lowerarm01.L')[1]-.02,c.pos('lowerleg01.L')[1]+.02,bot+.12])
    # ujung kepala & kaki: menguncup ke tali lalu mekar
    yy=ys[:,None];w=np.clip((yy-(top-.030))/(ka-top+.030),0,1);w=w*w*(3-2*w);R=R*(1-w)+.021*w;b=np.clip((yy-ka)/(.105),0,1);R=np.where(yy>ka,.021+.046*np.sin(b*np.pi*.62)*1.0,R);yb=kk;w=np.clip(((bot+.035)-yy)/(.055),0,1);w=w*w*(3-2*w);R=R*(1-.35*w)
    lip=np.zeros_like(R)
    for kt,y in enumerate(T):
        d=ys-y;am=.0 if kt==0 else 1;R=R*(1-am*.13*np.exp(-(d/.022)**2))[:,None]
        for n_,a_,f_ in((11,.0060,.085),(17,.0042,.060),(23,.0028,.045)): lip+=a_*np.cos(n_*th+r.uniform(0,6)+1.1*np.sin(2*th+kt))[None]*np.exp(-np.abs(d)/f_)[:,None]*(1.0 if kt else 1.6)
    nn=np.random.default_rng(8).standard_normal((len(ys),len(th)));N1=gaussian_filter(nn,[7,16],mode=['nearest','wrap']);N1/=N1.std();N2=gaussian_filter(nn[::-1],[26,4],mode=['nearest','wrap']);N2/=N2.std();R=R+lip+.0022*N1+.0022*N2;sp=.004*np.tanh(6*np.sin(th[None]*1+ (ys[:,None]-bot)*5.2));R=R+sp
    R=np.maximum(R,.006);X2,F=kulitkain(th,ys,R,C);noda=np.clip(.5+.5*gaussian_filter(nn,[30,14],mode=['nearest','wrap'])/gaussian_filter(nn,[30,14],mode=['nearest','wrap']).std()*.5,0,1).reshape(-1);h=np.clip((X2[:,1]-bot)/.45,0,1);col=np.array([.50,.475,.42])*(1-.30*noda[:,None]*.6)*(.62+.38*h**.7)[:,None]
    look=Look(g,[.30,.215,.165],[.4,.3,.25],lambda V,W:headw(W)>.35,lips=(.72,.62,.62));fx=look.posed();e=.5*(look.S@c.skin(g.Vb[look.v],g.W1[look.v])).mean(0)
    eL,eR=c.pos('eye.L'),c.pos('eye.R');mo=.5*(c.pos('oris05')+c.pos('oris01'));cen=.5*(.5*(eL+eR)+mo);cen=.5*(eL+eR)*.62+mo*.38
    for nama,buka in(('pocong',False),('p_muka',True)):
        p=Pack(nama);X3,F3=X2,F
        if buka:
            sx,sy=.066,.098;q=np.hypot((X2[:,0]-cen[0])/sx,(X2[:,1]-cen[1])/sy);fr=(X2[:,2]>cen[2]-.13);ring=np.exp(-((q-1.10)/.16)**2)*fr;X3=X2+normals(X2,F)*(ring*.007)[:,None];X3,F3,NK=bolong(X3,F,np.where(fr,q,9.),.022,cen);colB=np.r_[col,np.tile(col.mean(0)*.8,(len(X3)-len(col),1))];p.add('muka',[fx],look.F,look.col,mat='kulit')
        p.add('kafan',[X3],F3,colB if buka else col,N=[NK] if buka else None,mat='kain')
        for kt,y in enumerate(T):
            i=np.abs(ys-y).argmin();P_,F_=tali(th,y,gf(R[i],2,mode='wrap'),C[i]);p.add(f'tali{kt}',[P_],F_,np.tile([.47,.44,.38],(len(P_),1)),mat='kain')
        p.meta=dict(leher=c.pos('neck02').tolist(),kepala=c.pos('head').tolist(),bawah=float(ys[0]),atas=float(ys[-1]),tali=T.tolist(),muka=cen.tolist());p.save()
# ---------- warga hidup: bapak tua & tukang kopi
KUL=dict(lvl=2,dark=0)
def pendek(seed,L=.016):
    return lambda k,sc,scalp:Hair(k.V,7000,lambda p,r:np.full(len(p),L*sc),front=lambda p:np.c_[0*p[:,0],0*p[:,0],np.clip(p[:,2]/.05,0,1)*.5],scalp=lambda p,n:(p[:,1]>-.150*sc+.116*sc*np.clip((p[:,2]+.015*sc)/(.055*sc),0,1))&~((abs(p[:,0])>.066*sc)&(p[:,1]<-.105*sc)&(p[:,2]>-.02*sc)),seg=3,puff=.004,wid=.0007,seed=seed)
if 'Bapak' in which:
    ch=Civil(person(1,.88,.38,.42,.46));stand(ch,10);lk=CivLook(ch,hem=.12,hair=pendek(6),base=(.27,.165,.110),nail=(.36,.24,.19),**KUL);L=cp(ch.c);cl=fresh(ch);ch.drape(cl,L,n=26,settle=26,it=26,g=2.6,eps=.005);lk.packc('b_tua',lk.snap(cl),(.20,.19,.165),(.035,.032,.030))
if 'Kopi' in which:
    ch=Civil(person(1,.60,.48,.60,.50));stand(ch,6);c=ch.c;s=c.pos('upperarm01.L');La=panjang(c);lk=CivLook(ch,hem=.12,hair=pendek(5,.020),base=(.29,.18,.118),nail=(.40,.27,.21),**KUL);d=u(np.array([-.16,-.30,1]));w=np.array([-s[0],s[1],s[2]])+d*La*.90;L0=cp(c);print('tunjuk',c.arm('R',w,(-.7,-1,-.2),u(d+np.array([0,.22,0])),u(np.array([.45,-.9,0])),clav=3))
    for f,a,q in((2,(4,5,3),1),(3,(60,80,44),0),(4,(66,84,46),-1),(5,(68,84,46),-2)): c.finger('R',f,a,q)
    c.thumb('R',36,-4,27,34);L=cp(c);cl=fresh(ch);ch.drape(cl,L,n=30,settle=26,it=26,g=2.6,eps=.005);lk.packc('b_kopi',lk.snap(cl),(.12,.17,.22),(.050,.046,.040));c.L=L0
# ---------- ibu: daster panjang + kerudung longgar
def kerudung(ch,yb,cen,cl,sx=.057,sy=.080):
    c=ch.c;X,_=ch.body();LA=[B.idx[b] for b in B.order if b.startswith(('upperarm02','lowerarm','wrist','finger','meta'))];hd=headw(ch.W1)>.5;G=np.concatenate(cl);aw=np.tile(ch.gW[:,LA].sum(1),len(cl));X=np.concatenate([X[hd],G[aw<.35]]);top=X[:,1].max();m=np.abs(X[:,0])<.30;ys=np.linspace(yb,top+.010,260);th,R,C=selubung(X[m],ys,nt=200,off=.017,dy=.016);R-=.008*np.clip((ys-c.pos('head')[1]+.04)/.05,0,1)[:,None];C=gf(C,7,axis=0,mode='nearest');nk=c.pos('neck01')[1]
    for i in range(len(ys)-2,-1,-1): R[i]=np.maximum(R[i],R[i+1]*(1.0 if ys[i]<c.pos('head')[1]+.06 else 0))
    R=gaussian_filter(R,[6,2.5],mode=['nearest','wrap']);ys0=top-.062;i0=np.abs(ys-ys0).argmin();e=np.sqrt(np.clip(1-((ys[i0:]-ys0)/(ys[-1]-ys0))**2,0,1));R[i0:]=R[i0]*e[:,None];C[i0:]=C[i0];h=np.clip((nk+.06-ys)/(.28),0,1)[:,None];rr=np.random.default_rng(3);nn=gaussian_filter(rr.standard_normal(R.shape),[30,3.2],mode=['nearest','wrap']);nn/=nn.std();R=R+h*(.0075*nn+.007*np.cos(9*th+1.5*np.sin(2*th))[None])+.0016*nn
    P,F=kulitkain(th,ys,np.maximum(R,.002),C);q=np.hypot((P[:,0]-cen[0])/sx,(P[:,1]-cen[1])/sy);fr=P[:,2]>cen[2]-.14;P=P+normals(P,F)*(np.exp(-((q-1.10)/.13)**2)*fr*.005)[:,None];P,F,NK=bolong(P,F,np.where(fr,q,9.),.030,cen);hw=np.clip((P[:,1]-(nk-.02))/.10,0,1);return P,F,hw,NK
class IbuLook(CivLook):
    def _scalp(s): pass
def muka(c): e=.5*(c.pos('eye.L')+c.pos('eye.R'));m=.5*(c.pos('oris05')+c.pos('oris01'));return e*.60+m*.40-np.array([0,.006,0])
def paket(ch,lk,name,cl,ker,meta=None,seri=None):
    q=lk.snap(cl);k=ch;p=Pack(name);snaps=seri or [q];p.add('badan',[a['badan'] for a in snaps],lk.look.F,lk.look.col,lk.look.hw,mat='kulit');n=nz3(k.gX,18,4)[:,None];p.add('gaun',[a['gaun'] for a in snaps],k.gF,np.tile((.115,.070,.085),(len(k.gX),1))*(1+.10*n),mat='kain');P,F,hw,NK=ker;p.add('kerudung',[P]*len(snaps),F,np.tile((.155,.135,.120),(len(P),1)),hw,N=[NK]*len(snaps),mat='kain');one=lambda z:np.ones(len(z))
    for i,z in enumerate(('mataL','mataR')): p.add(z,[a[z] for a in snaps],lk.look.eyes[i][1],lk.look.eyes[i][2],one(q[z]),mat='mata')
    c=ch.c;p.meta=dict(leher=c.pos('neck02').tolist(),kepala=c.pos('head').tolist(),**(meta or {}));p.save()
IBU=dict(base=(.300,.190,.130),nail=(.40,.27,.21),**KUL)
def buat_ibu(): return Kid(P=person(0,.74,.30,.62,.44,extra={'expression/units/asian/eyebrows-left-inner-up':.9,'expression/units/asian/eyebrows-right-inner-up':.9,'expression/units/asian/mouth-corner-puller':.0}),hem=.085,arm=1.80,flare=.26)
if 'Ibu' in which:
    ch=buat_ibu();stand(ch,14);c=ch.c;La=panjang(c);s=c.pos('upperarm01.L');lk=IbuLook(ch,hem=.12,hair=pendek(5,.020),**IBU);S0=cp(c)
    L=cp(c);cl=fresh(ch);ch.drape(cl,L,n=26,settle=26,it=26,g=2.6,eps=.005);out=[lk.snap(cl)];n=8;ker=kerudung(ch,s[1]-.13,muka(c),[out[0]['gaun']]);paket(ch,lk,'i_diri',cl,ker)
    for i in range(1,n):
        t=i/(n-1);t=t*t*(3-2*t);keep=cp(c);c.L=[x.copy() for x in S0];d=u(np.array([-.10-.06*t,-1+.30*t,.16+.62*t]));w=np.array([-s[0],s[1],s[2]])+d*La*(.97-.03*t);inf=c.arm('R',w,(-.6,-1,-.5),u(d+np.array([.03,.10*t,.05])),u(np.array([1-.6*t,-.75*t,-.3])),clav=-4+4*t)
        for f,A_,Q,q in((2,(6,9,5),(5,6,3),1),(3,(8,11,6),(56,76,42),0),(4,(10,13,7),(62,82,44),-1),(5,(12,14,8),(64,82,44),-2)): c.finger('R',f,[a*(1-t)+b*t for a,b in zip(A_,Q)],q*t)
        c.thumb('R',8+26*t,-5,6+20*t,8+24*t);L=cp(c);c.L=keep;go(ch,cl,L,n=9,settle=4);out.append(lk.snap(cl))
    print('ibu menunjuk',inf);tip=c.pos('finger2-3.R',True);ker=kerudung(ch,s[1]-.13,muka(c),[a['gaun'] for a in out[::3]]);paket(ch,lk,'i_tunjuk',cl,ker,dict(ujung=tip.tolist()),out)
if 'Iduduk' in which:
    ch=buat_ibu();c=ch.c;duduk(c,-84,82,5,(('spine05',7),('spine04',7),('spine03',7),('neck01',10),('neck02',10),('head',8)));H=c.pos('upperleg01.L');s=c.pos('upperarm01.L');lk=IbuLook(ch,hem=.12,hair=pendek(5,.020),**IBU);base=cp(c);best=None
    for o in([-.05,s[1]-.27,s[2]+.20],[-.08,s[1]-.23,s[2]+.21]):
        for tl in(.55,.75):
            for yw in(.15,.35):
                Z=u([yw,tl,-1]);X=u(np.cross([0,1,0],Z));M=np.c_[X,np.cross(Z,X),Z]
                for pole in([-.6,-1,-.3],[-.9,-1,-.1]):
                    for th_ in(.35,.7):
                        c.L=[x.copy() for x in base];inf,r=grip_phone(ch,np.array(o),M,pole,th_);k_=inf['pergelangan']+max(0,abs(inf['puntir'])-60)*.8+inf['tembus_mm']*20
                        if best is None or k_<best[0]: best=(k_,np.array(o),M,pole,th_,inf,cp(c))
    _,o,M,_,_,inf,L=best;print('ibu HP',inf);c.L=L;m=1;print('kiri',c.arm('L',[.115,H[1]+.095,H[2]+.27],[.8,-.6,-.5],[-.12,-.10,1],[0,-1,-.05],clav=-2));[c.finger('L',f,(8,16,8),{2:4,3:1,4:-2,5:-6}[f]) for f in(2,3,4,5)];c.thumb('L',8,8,6,8);L=cp(c)
    pt=dict(pinggul=H.tolist(),kaki=c.pos('foot.L').tolist(),pungL=c.pos('wrist.L').tolist(),bukuL=c.pos('finger3-1.L').tolist());cl=fresh(ch);ch.drape(cl,L,n=44,settle=40,it=26,g=2.6,eps=.005);paket(ch,lk,'i_duduk',cl,kerudung(ch,s[1]-.13,muka(c),[lk.snap(cl)['gaun']]),{**pm(o,M),**pt})
print('selesai',which,round(time.time()-T0),'dtk')
# ---------- cerita 3 (BELUM PULANG): Fajar, warga baru
if 'Fajar' in which:
    ch=Civil(person(1,.52,.50,.48,.52));stand(ch,3);lk=CivLook(ch,hem=.12,hair=shorthair(9),base=(.30,.19,.125),nail=(.40,.27,.21),**KUL);L=cp(ch.c);cl=fresh(ch);ch.drape(cl,L,n=26,settle=26,it=26,g=2.6,eps=.005);lk.packc('b_fajar',lk.snap(cl),(.155,.150,.060),(.035,.042,.070))
