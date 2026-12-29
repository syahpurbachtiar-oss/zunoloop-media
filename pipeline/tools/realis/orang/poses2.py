# pose tambahan Part 3-10: anak menunjuk, rombongan telapak kiri terbuka, satpam terbuka, satpam duduk memegang gagang telepon
from bake import *
import t5g
from t5g import *
which=sys.argv[1].split(',');T0=time.time()
rest=[np.eye(3) for _ in B.order]
def fresh(ch): ch.c.root=np.zeros(3);ch.c.L=[x.copy() for x in rest];return ch.cloths()
def buka(ch,c,s,La,out=.115,fw=.085):  # tangan kiri menggantung sedikit keluar, telapak ke depan, jari separuh melengkung (habis digandeng)
    r=c.arm('L',[s[0]+out,s[1]-La*.955,s[2]+fw],[.55,0,-1],[.10,-1,.16],[-.55,.12,.85],clav=-4)
    for f,a,sp_ in((2,(16,24,14),5),(3,(20,28,16),1),(4,(24,32,18),-3),(5,(28,34,20),-8)): c.finger('L',f,a,sp_)
    c.thumb('L',16,-12,10,12);return r
if 'Ktunjuk' in which:
    g,k=setup();S0k=cp(k.c);KL=KidLook(k,lvl=2);kc=k.c;s=k.sh;La=np.linalg.norm(kc.H[kc.i['wrist.L']]-kc.H[kc.i['lowerarm01.L']])+np.linalg.norm(kc.H[kc.i['lowerarm01.L']]-s)
    for q in 'LR': m=1 if q=='L' else -1;kc.arm(q,[m*(s[0]+.055),s[1]-La*.965,s[2]+.03],[m*.35,0,-1],[m*.02,-1,.08],[-m,0,-.25],clav=-5);kc.relax(q,.5)
    L0=cp(kc);cl=fresh(k);go(k,cl,L0,settle=40);out=[KL.snap(cl)];n=8
    for i in range(1,n):
        t=i/(n-1);keep=cp(kc);kc.L=[x.copy() for x in L0];a=np.radians(8+72*t);d=u(np.array([-.12-.10*t,-np.cos(a),np.sin(a)+.05]));w=[-s[0],s[1],s[2]]+d*La*(.965-.03*t);inf=kc.arm('R',w,(-.6,-1,-.3),u(d+np.array([.05*t,.06*t,0])),u(np.array([1-.55*t,-.95*t,-.25+.1*t])),clav=-5+8*t);e=np.clip((t-.25)/.6,0,1)
        for f,A,Q,sp_ in((2,(6,9,5),(4,5,3),1),(3,(8,11,6),(60,80,44),0),(4,(10,13,7),(66,84,46),-1),(5,(12,14,8),(68,84,46),-2)): kc.finger('R',f,[a0*(1-e)+b0*e for a0,b0 in zip(A,Q)],sp_*e)
        kc.thumb('R',7+29*e,-5+1*e,5+22*e,6+28*e);L=cp(kc);kc.L=keep;go(k,cl,L,n=9,settle=4);out.append(KL.snap(cl))
    print('tunjuk',inf);KL.pack('k_tunjuk',out)
if 'Gbuka' in which:
    g,k=setup();c=g.c;sh=g.sh;GL=GuardLook(g);La=np.linalg.norm(c.H[c.i['wrist.L']]-c.H[c.i['lowerarm01.L']])+np.linalg.norm(c.H[c.i['lowerarm01.L']]-sh)
    print('kiri',buka(g,c,sh,La));print('kanan',c.arm('R',[-sh[0]-.085,sh[1]-.497,sh[2]+.045],[-.35,0,-1],[-.03,-1,.10],[1,0,-.35],clav=-5));c.relax('R',.55)
    L=cp(c);cl=fresh(g);go(g,cl,L);GL.pack('g_buka',[GL.snap(cl)])
if 'Gsitcall' in which:
    g,k=setup();c=g.c;sh=g.sh;GL=GuardLook(g)
    for q in 'LR': m=1 if q=='L' else -1;c.rot('upperleg01.'+q,[1,0,0],-82);c.rot('upperleg01.'+q,[0,1,0],m*6);c.rot('lowerleg01.'+q,[1,0,0],80)
    for b,a in(('spine05',4),('spine04',4),('spine03',4),('neck01',-6)): c.rot(b,[1,0,0],a)
    c.fk();s2=c.pos('upperarm01.L');c.arm('L',[.17,s2[1]-.300,s2[2]+.30],[.7,-1,-.4],[-.25,-.05,1],[-.15,-1,0],clav=-2);[c.finger('L',f,(22,34,18)) for f in(2,3,4,5)];c.thumb('L',12,-6,8,10)
    def grip_bar(g,o,M,pole,th,clav=2,kx=0,ky=0,tilt=-.12,q='R',**_):
        # batang gagang 3 cm di belakang corong; tangan menggenggam batangnya
        c=g.c;X,Y,Z=M.T;ob=o-Y*.045-Z*.040;t5g.PH=(.0125,.075,.0125);th=max(th,np.radians(62));fd=u(-np.cos(th)*0*X+Y*.25-X*1.0*1+tilt*Z) if 0 else u(X*1.0+Y*.18-Z*.10);fd=-fd if fd@(X)<0 else fd
        best=None;base=[x.copy() for x in c.L]
        for sg in(1,-1):
            for ty in(.45,.8,1.2,1.7):
                for pole2 in([-.7,-1,.3],[-1,-.8,.1],[-.5,-1,.6],[-.9,-1,.5]):
                    fd=u(sg*X+ty*Y);side=u(np.cross(Z,fd));palm=u(np.cross(fd,side))
                    if palm@Z<0: palm=-palm
                    c.L=[x.copy() for x in base];i=c.arm(q,ob-Z*.030-fd*.080,pole2,fd,palm,clav=clav);k_=i['pergelangan']+max(0,abs(i['puntir'])-60)*.8+max(0,i['siku']-140)*2
                    if best is None or k_<best[0]: best=(k_,fd,palm,pole2)
        _,fd,palm,pole2=best;H=lambda n:c.H[c.i[n]];Lp=np.linalg.norm(H('finger3-1.R')-H('wrist.R'));s=sdf_box(M,ob,t5g.PH);fv=fingerverts(g,q);w=ob-Z*.028-fd*Lp*.86
        def put_(w): c.L=[x.copy() for x in base];r=c.arm(q,w,pole2,fd,palm,clav=clav);[c.finger(q,f,(8,8,4)) for f in(2,3,4,5)];return r
        for _i in range(20):
            inf=put_(w);d=s(skinpart(g,np.r_[fv['palm'],fv[2,1],fv[3,1],fv[4,1],fv[5,1]])).min()
            if abs(d-.0003)<.0005: break
            w=w+Z*np.clip(d-.0003,-.008,.008)
        g.fk_={};al=u(np.cross(fd,Z));goals={f:ob+(c.pos(f'finger{f}-1.R')-ob)@Y*Y*1.0+Z*.016-fd*.004 for f in(2,3,4,5)};t,r=fit_fingers(g,q,s,goals,spr={2:2,3:0,4:-1,5:-3},A=range(0,86,8),P=range(4,101,8),gw=20,tolmm=.4)
        thg=ob+Y*(((c.pos('finger2-1.R')-ob)@Y)*.9)+Z*.004+fd*.016*-1;tt=fit_thumb(g,q,s,thg)
        allv=np.concatenate([fv[f,k] for f in range(1,6) for k in(1,2,3)]+[fv['palm']]);inf['tembus_mm']=round(float(-s(skinpart(g,allv)).min()*1000),2);return inf,(r,tt)
    t5g.grip_phone=grip_bar;o,M,inf=t5g.grip_search(g,'ear');o=o-M[:,1]*.045-M[:,2]*.010;print("gagang",inf);L=cp(c);cl=fresh(g);go(g,cl,L,n=44)
    GL.pack('g_telp',[GL.snap(cl)],dict(gagang=[*M[:,0],0,*M[:,1],0,*M[:,2],0,*o,1],pinggul=c.pos('upperleg01.L').tolist()))
if 'Crowd' in which:
    from civil import *
    skin=dict(base=(.17,.135,.115),nail=(.2,.16,.14),lvl=2,dark=1)
    for n,P,h,seed,a,b,bow in(('c_pria',person(1,.60,.45,.45,.52),'s',5,(.050,.048,.046),(.022,.022,.024),34),('c_tua',person(1,.86,.35,.42,.47),'s',6,(.075,.068,.056),(.030,.027,.024),42),('c_wanita',person(0,.55,.42,.45,.45),'l',7,(.062,.060,.058),None,38)):
        ch=Civil(P) if h=='s' else Kid(P=P,hem=.14,arm=1.75,flare=.22);stand(ch,bow);cc_=ch.c;s=cc_.pos('upperarm01.L');La=np.linalg.norm(cc_.H[cc_.i['wrist.L']]-cc_.H[cc_.i['lowerarm01.L']])+np.linalg.norm(cc_.H[cc_.i['lowerarm01.L']]-cc_.H[cc_.i['upperarm01.L']]);print(n,buka(ch,cc_,s,La));Lp=[x.copy() for x in ch.c.L];lk=CivLook(ch,hem=.16 if h=='l' else .12,hair=shorthair(seed) if h=='s' else longhair,**skin);ch.c.L=Lp;L=[x.copy() for x in ch.c.L];ch.c.L=[np.eye(3) for _ in B.order];cl=ch.cloths();ch.drape(cl,L,n=26,settle=26,it=26,g=2.6,eps=.005);lk.packc(n+'_b',lk.snap(cl),a,b)
print('selesai',round(time.time()-T0),'dtk')
