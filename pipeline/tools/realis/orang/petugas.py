# petugas kandang & perawat realistis untuk ZunoLoop (badan MakeHuman CC0). Semua angka meter; tokoh menghadap +z, kaki di y=0
from civil import *
from mh import tgt
muka=lambda ch,d:setattr(ch,'Vb',ch.Vb+ch.S1@sum(.1*k*tgt('expression/units/asian/'+n) for n,k in d.items()))
SENYUM={'mouth-corner-puller':.8,'eye-left-slit':.25,'eye-right-slit':.25}
import bake
TK=dict(OUT=os.environ.get('OUT','./orang/'));bake.OUT=TK['OUT'];os.makedirs(bake.OUT,exist_ok=True)
which=sys.argv[1].split(',');rest=[np.eye(3) for _ in B.order]
def fresh(ch): ch.c.root=np.zeros(3);ch.c.L=[x.copy() for x in rest];return ch.cloths()
SENDI=['root','spine03','neck01','head','upperarm01.L','lowerarm01.L','wrist.L','upperarm01.R','lowerarm01.R','wrist.R','upperleg01.L','lowerleg01.L','foot.L','upperleg01.R','lowerleg01.R','foot.R','finger1-2.R','finger2-1.R','finger3-1.R','finger1-3.R','finger2-3.R']
def sendi(c): return {b:c.pos(b).tolist() for b in SENDI}
def kapsul(a,b,r):
    a,b=np.array(a,float),np.array(b,float);d=b-a;L=d@d
    return lambda X:np.linalg.norm(X-a-np.clip(((X-a)@d)/L,0,1)[:,None]*d,axis=1)-r
class Petugas(Guard):
    def _decal(s):
        s.st={};me=s
        def patch(name,c,ux,uy,w,h,nu,nv,off):
            U=np.linspace(-.5,.5,nu);Vv=np.linspace(-.5,.5,nv);P=np.array([np.array(c)+np.array(ux)*w*a+np.array(uy)*h*b for a in U for b in Vv]);uv=np.array([[a+.5,b+.5] for a in U for b in Vv]);k=(s.sW[s.sF][:,:,ARM].sum(2)<.5).all(1);n_=np.cross(ux,uy);T_=tri(s.sF[k]);m_=trimesh.Trimesh(s.sX,T_,process=False);l_,ir,_=m_.ray.intersects_location(P+n_*.5,np.tile(-n_.astype(float),(len(P),1)));dd=np.full(len(P),9.);Pq=P.copy()
            for a_,j_ in zip(l_,ir):
                q_=np.linalg.norm(a_-P[j_]-n_*.5)
                if q_<dd[j_]: dd[j_]=q_;Pq[j_]=a_
            s.st[name]=(Stick(s.sX,s.sF[k],Pq,off),grid(nu,nv),uv)
        patch('emblem',[.085,1.265,.16],[1,0,0],[0,1,0],.066,.066,14,14,.0020)
        for n_,x in(('saku1',.085),('saku2',-.085)): patch(n_,[x,1.170,.17],[1,0,0],[0,1,0],.105,.10,16,14,.0016)
        patch('tutup1',[.085,1.210,.17],[1,0,0],[0,1,0],.110,.030,16,7,.0032);patch('tutup2',[-.085,1.210,.17],[1,0,0],[0,1,0],.110,.030,16,7,.0032)
        patch('kancing',[0,1.20,.18],[1,0,0],[0,1,0],.032,.40,6,60,.0020)
def kaki(ch,a=5.5,b=4):
    for q in 'LR': m=1 if q=='L' else -1;ch.c.rot(f'upperleg01.{q}',[0,0,1],-m*a);ch.c.rot(f'foot.{q}',[0,0,1],m*b)
def santai(c,q,sh,k=.55): m=1 if q=='L' else -1;r=c.arm(q,[m*(sh[0]+.090),sh[1]-.495,sh[2]+.045],[m*.35,0,-1],[m*.03,-1,.10],[-m,0,-.35],clav=-5);c.relax(q,k);return r
NAVY_=[.030,.085,.235]
if any(w[0]=='P' for w in which):
    g=Petugas();c=g.c;sh=g.sh;kaki(g);S0=cp(c);bake.NAVY=NAVY_;GL=GuardLook(g);GL.look.col=np.clip(GL.look.col*1.22,0,1);print('bahu',sh)
def warna():
    pass
def kemas(name,cl,meta):
    p=GL.pack(name,cl if isinstance(cl,list) else [cl],meta)
def cubit(c,g,base,mid,d,r,s,pole=(-.6,-1,-.30),ntry=90,clav=2,fxs=(36,46,56)):
    """jepit tiga jari (ibu jari lawan telunjuk+tengah) pada batang berjari-jari r, sumbu d (menjauhi telapak), titik jepit mid; s = jarak ke batang"""
    best=None;ti=lambda f:c.pos(f'finger{f}-3.R',True);h0=c.hand['R'];pose=[];fv=fingerverts(g,'R')
    for fx in fxs:
        c.L=[x.copy() for x in rest]
        for f,a_ in((2,(fx,fx*.75,fx*.30)),(3,(fx+4,fx*.80,fx*.32)),(4,(fx+6,fx*.8,fx*.4)),(5,(fx+8,fx*.8,fx*.4))): c.finger('R',f,a_,{2:2,3:0,4:-2,5:-4}[f])
        c.fk();t23=.5*(ti(2)+ti(3));bb=None
        for op in range(-10,76,8):
            for ab in range(-34,43,8):
                for mc in(0,14,28,42):
                    for ip in(0,16,32,50):
                        c.thumb('R',op,ab,mc,ip);t1=ti(1);q=t1-t23;D=np.linalg.norm(q);e=abs(D-(2*r+.017))*100+abs(q@u(ti(2)-ti(3)))*60+mc*.004+ip*.004
                        if bb is None or e<bb[0]: bb=(e,op,ab,mc,ip)
        c.thumb('R',*bb[1:]);t1=ti(1);n=u(np.cross(t1-t23,ti(2)-ti(3)));n=n if n@h0['palm']>0 else -n;pose.append((fx,bb,n,u(t1-t23),.5*(t1+t23)-c.pos('wrist.R'),[(b_,c.L[c.i[b_]].copy()) for b_ in B.order if b_.endswith('.R') and b_.startswith('finger')]))
    e1=u(np.cross(d,[0,1,0])) if abs(d[1])<.98 else np.array([1.,0,0]);e2=u(np.cross(e1,d))
    def ori(k0,ps,tg,tg2): fx,bb,n,tq,off,FG=pose[k0];tw=u(np.cos(ps)*e2+np.sin(ps)*e1);return frame(u(aa(e2,tg2)@aa(e1,tg)@d),tw)@frame(n,tq).T
    def coba(k0,ps,tg,tg2,full=False):
        fx,bb,n,tq,off,FG=pose[k0];Rh=ori(k0,ps,tg,tg2);c.L=[x.copy() for x in base];i=c.arm('R',mid-Rh@off,pole,Rh@h0['fd'],Rh@h0['palm'],clav=clav)
        for b_,R in FG: c.L[c.i[b_]]=R.copy()
        c.fk()
        def kel(P,k=.0060): q=P-mid;q=q-d*(q@d);return mid+d*((P-mid)@d*.7)+u(q)*max(np.linalg.norm(q) if k<0 else 0,r+abs(k))
        g.fk_={};gl={2:kel(ti(2)),3:kel(ti(3)),4:kel(ti(4),-.011),5:kel(ti(5),-.013)};gt=kel(ti(1));Ar,Pr=(range(16,81,12),range(16,81,12)) if not full else (range(6,84,5),range(6,96,5))
        t,res=fit_fingers(g,'R',s,gl,spr={2:2,3:0,4:-2,5:-4},A=Ar,P=Pr,D=(.3,.5),gw=40,tolmm=.3);tt=fit_thumb(g,'R',s,gt);bag={(f,j):float(-s(skinpart(g,fv[f,j])).min()*1000) for f in range(1,6) for j in(1,2,3)};bag['telapak']=float(-s(skinpart(g,fv['palm'])).min()*1000);pen=max(bag.values());pad=max(abs(s(skinpart(g,fv[f,3]))).min() for f in(1,2,3))*1000
        k=t+tt[0]+max(0,pen-1)*2+pad*.8+max(0,i['pergelangan']-35)*.08+max(0,abs(i['puntir'])-60)*.05+max(0,i['siku']-140)*.02
        return k,i,round(pen,1),round(pad,1),{a_:round(v,1) for a_,v in bag.items() if v>1}
    C_=[]
    for k0 in range(len(pose)):
        for ps in np.radians(range(0,360,20)):
            for tg in(-32,-16,0,16,32):
                for tg2 in(-32,-16,0,16,32):
                    off=pose[k0][4];Rh=ori(k0,ps,tg,tg2);c.L=[x.copy() for x in base];i=c.arm('R',mid-Rh@off,pole,Rh@h0['fd'],Rh@h0['palm'],clav=clav);C_.append((i['pergelangan']+.7*abs(i['puntir'])+max(0,i['siku']-135)*2,k0,ps,tg,tg2))
    C_.sort(key=lambda x:x[0])
    for q in C_[:ntry]:
        r_=coba(*q[1:]);
        if best is None or r_[0]<best[0]: best=(r_[0],*q[1:]);print(round(r_[0],2),[round(float(x),2) for x in q[1:]],r_[1:],flush=True)
    r_=coba(*best[1:],full=True);print('genggam',r_);return r_
if 'Psuntik' in which:
    T=np.array([-.13,1.27,.545]);d=u([.06,-.16,1]);LB,NE,HUB=.115,.038,.016;r=.0115
    for b,a in(('spine05',2),('spine03',3),('neck01',6),('neck02',7),('head',8)): c.rot(b,[1,0,0],a)
    c.fk();santai(c,'L',sh);hub=T-d*(NE-.010);cen=hub-d*(HUB+LB/2);end=hub-d*(HUB+LB);s=kapsul(end-d*.012,hub-d*HUB,r)
    cubit(c,g,cp(c),cen+d*.004,d,r,s)
    L=cp(c);cl=fresh(g);go(g,cl,L);GL.pack('p_suntik',[GL.snap(cl)],dict(jarum=T.tolist(),arah=d.tolist(),tengah=cen.tolist(),sendi=sendi(c)))
if 'Pperah' in which:
    # memegang leher ular di atas gelas perah: titik jepit & arah kepala ular di kerangka orang
    c.L=[x.copy() for x in S0]
    for b,a in(('spine05',5),('spine04',4),('spine03',5),('neck01',8),('neck02',9),('head',10)): c.rot(b,[1,0,0],a)
    c.fk();santai(c,'L',sh);mid=np.array([-.13,1.075,.475]);d=u([.05,-.80,.60]);r=.0105;s=kapsul(mid-d*.068,mid+d*.05,r)
    cubit(c,g,cp(c),mid,d,r,s,clav=0);L=cp(c);cl=fresh(g);go(g,cl,L);GL.pack('p_perah',[GL.snap(cl)],dict(tengah=mid.tolist(),arah=d.tolist(),sendi=sendi(c)))
if 'Pdiri' in which:
    muka(g,SENYUM)
    c.L=[x.copy() for x in S0]
    for q in 'LR': santai(c,q,sh)
    L=cp(c);cl=fresh(g);go(g,cl,L);GL.pack('p_diri',[GL.snap(cl)],dict(sendi=sendi(c)))
if 'Plambai' in which:
    if 'Pdiri' not in which: muka(g,SENYUM)
    out=[];cl=None;n=7
    for k in range(n):
        t=k/(n-1)*2-1;c.L=[x.copy() for x in S0];santai(c,'L',sh);a=np.radians(16*t);fd=u([-.05-np.sin(a)*1.0,np.cos(a),.10]);w=np.array([-sh[0]-.17-.055*np.sin(a),sh[1]+.075,sh[2]+.20]);i=c.arm('R',w,[-.55,-1,-.05],fd,[.10,.05,1],clav=6);[c.finger('R',f,(4+2*f,6,4),{2:7,3:2,4:-3,5:-9}[f]) for f in(2,3,4,5)];c.thumb('R',4,-22,4,6);L=cp(c)
        if cl is None: cl=fresh(g);go(g,cl,L)
        else: cur=cp(c);go(g,cl,L,n=6,settle=4)
        out.append(GL.snap(cl));print(k,i)
    GL.pack('p_lambai',out,dict(sendi=sendi(c)))
def bob(k,sc,scalp): # rambut sebahu rapi, poni pendek, tidak menutup muka
    def stop(p,r): a=abs(np.arctan2(p[:,0],p[:,2]+.012*sc));return np.where(a<.70,-.062*sc,np.where(a<1.12,-.085*sc-.09*sc*np.clip((a-.70)/.42,0,1),-.225*sc))+r.normal(0,.0035,len(p))
    return Hair(k.V,15000,lambda p,r:np.full(len(p),.33*sc),front=lambda p:np.c_[np.sign(p[:,0]+1e-9)*.55,0*p[:,0],np.clip(p[:,2]/.05,0,1)*.5],stop=stop,scalp=scalp,seg=18,puff=.013,wid=.0009,seed=4)
def cepak(k,sc,scalp): return Hair(k.V,9000,lambda p,r:np.full(len(p),.020*sc),front=lambda p:np.c_[0*p[:,0],0*p[:,0]+.15,np.clip(p[:,2]/.05,0,1)*.4],scalp=lambda p,n:(p[:,1]>-.150*sc+.105*sc*np.clip((p[:,2]+.02*sc)/(.05*sc),0,1))&~((abs(p[:,0])>.066*sc)&(p[:,1]<-.105*sc)&(p[:,2]>-.02*sc)),seg=4,puff=.006,wid=.0008,seed=5)
def sipil(nama,P,rambut,kulit,kuku,a,b,yh=.50,bow=6,n=30,lengan=None):
    w=Civil(P,yh=yh);stand(w,bow)
    if nama=='m_baring': muka(w,{'eye-left-closure':.95,'eye-right-closure':.95})
    if lengan: lengan(w)
    Lp=cp(w.c);lk=CivLook(w,hem=.10,hair=rambut,base=kulit,nail=kuku,lvl=2,dark=0)
    w.c.L=[np.eye(3) for _ in B.order];cl=w.cloths();w.drape(cl,Lp,n=26,settle=n,it=26,g=2.6,eps=.005);sn=lk.snap(cl);w.c.fk();sd=sendi(w.c);k0=lk.packc;import bake as bk;o_=bk.Pack.save
    def sv(p): p.meta['sendi']=sd;o_(p)
    bk.Pack.save=sv;k0(nama,sn,a,b);bk.Pack.save=o_
if 'Wdiri' in which: sipil('w_diri',person(0,.53,.45,.44,.47),bob,(.45,.295,.215),(.55,.38,.32),(.055,.30,.31),(.050,.27,.28))
if 'Mbaring' in which: sipil('m_baring',person(1,.58,.48,.47,.50),cepak,(.40,.255,.18),(.50,.34,.28),(.42,.52,.60),(.40,.49,.57),bow=0)
# ---- duduk: paha mendatar, betis turun, telapak kaki di y=0 (kursi tinggi dudukan +-0,43 m)
def duduk(ch,a=84,b=82,buka=7,sandar=-6):
    c=ch.c;c.root=np.zeros(3)
    for q in 'LR':
        m=1 if q=='L' else -1;c.rot(f'upperleg01.{q}',[0,1,0],m*buka);c.rot(f'upperleg01.{q}',[1,0,0],-a);c.rot(f'lowerleg01.{q}',[1,0,0],b)
    c.rot('root',[1,0,0],0)
    for b_ in('spine05','spine04','spine03'): c.rot(b_,[1,0,0],sandar/3)
    c.fk();y=min(c.pos(f'foot.{q}')[1] for q in 'LR');y0=c.H[c.i['foot.L']][1];r=np.array([0,y0-y,0.]);c.root=r;c.fk();return r
if 'Pmasinis' in which:
    if not any(w in which for w in('Pdiri','Plambai')): pass
    c.L=[np.eye(3) for _ in B.order];r=duduk(g,sandar=4);S=c.pos('upperarm01.L');th=c.pos('lowerleg01.L');print('bahu duduk',S,'lutut',th,'root',r)
    c.rot('neck01',[1,0,0],4);c.rot('head',[1,0,0],3)
    c.arm('L',[.16,th[1]+.135,th[2]-.13],[.6,-.4,-.6],[-.10,-.25,1],[.05,-1,-.25],clav=-3);c.relax('L',.45)
    mid=np.array([-.17,th[1]+.34,th[2]+.02]);d=u([.0,-.92,.38]);rr_=.012;s=kapsul(mid-d*.055,mid+d*.12,rr_)
    cubit(c,g,cp(c),mid,d,rr_,s,clav=0);L=cp(c);cl=fresh(g);go(g,cl,L,root=r);GL.pack('p_masinis',[GL.snap(cl)],dict(tengah=mid.tolist(),arah=d.tolist(),sendi=sendi(c)))
if 'Mduduk' in which:
    w=Civil(person(1,.52,.46,.47,.50),yh=.50);rt=duduk(w,sandar=-9);c=w.c
    c.rot('neck01',[1,0,0],5);c.rot('head',[1,0,0],4);th=c.pos('lowerleg01.L')
    for q in 'LR': m=1 if q=='L' else -1;c.arm(q,[m*.135,th[1]+.125,th[2]-.16],[m*.7,-.3,-.6],[-m*.18,-.22,1],[m*.05,-1,-.2],clav=-3);c.relax(q,.5)
    Lp=cp(c);c.L=[np.eye(3) for _ in B.order];c.root=np.zeros(3);c.fk();lk=CivLook(w,hem=.10,hair=cepak,base=(.42,.27,.19),nail=(.52,.35,.29),lvl=2,dark=0)
    c.L=[np.eye(3) for _ in B.order];c.root=np.zeros(3);cl=w.cloths();go(w,cl,Lp,root=rt,n=34,settle=30,it=26,g=2.6);sn=lk.snap(cl);c.fk();sd=sendi(c);k0=lk.packc;import bake as bk;o_=bk.Pack.save
    def sv(p): p.meta['sendi']=sd;o_(p)
    bk.Pack.save=sv;k0('m_duduk',sn,(.62,.60,.55),(.10,.11,.14));bk.Pack.save=o_
if 'Pklik' in which: # berdiri, clicker latihan anjing di tangan kanan setinggi perut; kepala menunduk sedikit
    muka(g,SENYUM);c.L=[x.copy() for x in S0]
    for b,a in(('neck01',4),('neck02',4),('head',5)): c.rot(b,[1,0,0],a)
    c.fk();santai(c,'L',sh);mid=np.array([-.155,1.12,.375]);d=u([.30,.22,1]);r=.0105;s=kapsul(mid-d*.024,mid+d*.024,r)
    cubit(c,g,cp(c),mid,d,r,s,clav=0);L=cp(c);cl=fresh(g);go(g,cl,L);GL.pack('p_klik',[GL.snap(cl)],dict(tengah=mid.tolist(),arah=d.tolist(),sendi=sendi(c)))
if 'Pcium' in which: # mencium botol kecil kencing di depan hidung, muka meringis
    muka(g,{'mouth-depression':.6,'nose-compression':.7,'eye-left-slit':.6,'eye-right-slit':.6,'eyebrows-left-down':.7,'eyebrows-right-down':.7});c.L=[x.copy() for x in S0]
    for b,a in(('neck01',5),('neck02',4),('head',4)): c.rot(b,[1,0,0],a)
    c.fk();santai(c,'L',sh);hd=c.pos('head');print('kepala',hd);mid=np.array([-.012,hd[1]+.006,hd[2]+.152]);d=u([.05,1,.10]);r=.0112;s=kapsul(mid-d*.020,mid+d*.020,r)
    cubit(c,g,cp(c),mid,d,r,s,clav=6);L=cp(c);cl=fresh(g);go(g,cl,L);GL.pack('p_cium',[GL.snap(cl)],dict(tengah=mid.tolist(),arah=d.tolist(),sendi=sendi(c)))
if 'Wdokter' in which: sipil('w_dokter',person(0,.53,.45,.44,.47),bob,(.45,.295,.215),(.55,.38,.32),(.80,.82,.83),(.050,.075,.14))
if 'Mdokter' in which: sipil('m_dokter',person(1,.55,.47,.48,.50),cepak,(.45,.29,.205),(.55,.38,.32),(.80,.82,.83),(.050,.075,.14))
