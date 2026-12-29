from bake import *
from t5g import grip_search
T0=time.time();g,k=setup();S0g=cp(g.c);S0k=cp(k.c);sh=g.sh;c=g.c
def left_relax(): r=c.arm('L',[sh[0]+.085,sh[1]-.497,sh[2]+.045],[.35,0,-1],[.03,-1,.10],[-1,0,-.35],clav=-5);c.relax('L',.55);return r
which=sys.argv[1].split(',')
GL=GuardLook(g) if any(w[0]=='G' for w in which) else None;KL=KidLook(k,lvl=2) if any(w[0]=='K' for w in which) else None
rest=[np.eye(3) for _ in B.order]
def fresh(ch): ch.c.root=np.zeros(3);ch.c.L=[x.copy() for x in rest];return ch.cloths()
def phone_meta(o,M): return dict(hp=[*M[:,0],0,*M[:,1],0,*M[:,2],0,*o,1])
if 'Gtorch' in which:
    c.L=[x.copy() for x in S0g];print('kiri',left_relax());o,M,inf=grip_search(g,'torch');print('senter',inf);L=cp(c);cl=fresh(g);go(g,cl,L);GL.pack('g_torch',[GL.snap(cl)],phone_meta(o,M));json.dump(dict(o=o.tolist(),M=M.tolist(),L=[x.tolist() for x in L]),open('aset/grip.json','w'))
if 'Gfree' in which:
    c.L=[x.copy() for x in S0g];left_relax();o,M,inf=grip_search(g,'ear');print('telinga',inf);L=cp(c);cl=fresh(g);go(g,cl,L);GL.pack('g_call',[GL.snap(cl)],phone_meta(o,M))
if 'Gstand' in which:
    q=json.load(open('aset/grip.json'));Lg=[np.array(x) for x in q['L']];c.L=Lg;c.fk();Rw=c.G('wrist.R').copy();Pw=c.pos('wrist.R').copy();Mr=Rw.T@np.array(q['M']);orl=Rw.T@(np.array(q['o'])-Pw);fing=[(b,Lg[B.idx[b]].copy()) for b in B.order if b.endswith('.R') and b.startswith('finger')]
    c.L=[x.copy() for x in S0g];left_relax();print('kanan',c.arm('R',[-sh[0]-.10,sh[1]-.49,sh[2]+.05],[-.35,0,-1],[-.03,-1,.12],[1,0,-.25],clav=-5))
    for b,R in fing: c.L[B.idx[b]]=R
    c.fk();M=c.G('wrist.R')@Mr;o=c.pos('wrist.R')+c.G('wrist.R')@orl;L=cp(c);cl=fresh(g);go(g,cl,L);GL.pack('g_stand',[GL.snap(cl)],phone_meta(o,M))
if 'Gsit' in which:
    c.L=[x.copy() for x in S0g]
    for q in 'LR':
        m=1 if q=='L' else -1;c.rot('upperleg01.'+q,[1,0,0],-82);c.rot('upperleg01.'+q,[0,1,0],m*6);c.rot('lowerleg01.'+q,[1,0,0],80)
    for b,a in(('spine05',4),('spine04',4),('spine03',4),('neck01',-6)): c.rot(b,[1,0,0],a)
    c.fk();s2=c.pos('upperarm01.L')
    for q in 'LR': m=1 if q=='L' else -1;print('duduk',c.arm(q,[m*.17,s2[1]-.300,s2[2]+.30],[m*.7,-1,-.4],[-m*.25,-.05,1],[-m*.15,-1,0],clav=-2));[c.finger(q,f,(22,34,18)) for f in(2,3,4,5)];c.thumb(q,12,-6,8,10)
    L=cp(c);cl=fresh(g);go(g,cl,L,n=44);GL.pack('g_sit',[GL.snap(cl)],dict(pinggul=c.pos('upperleg01.L').tolist()))
def kid_arms(rel=1.):
    kc=k.c;s=k.sh;La=np.linalg.norm(kc.H[kc.i['wrist.L']]-kc.H[kc.i['lowerarm01.L']])+np.linalg.norm(kc.H[kc.i['lowerarm01.L']]-s);k.La=La
    for q in 'LR': m=1 if q=='L' else -1;r=kc.arm(q,[m*(s[0]+.055),s[1]-La*.965,s[2]+.03],[m*.35,0,-1],[m*.02,-1,.08],[-m,0,-.25],clav=-5);kc.relax(q,.5)
    return r
if 'Kstand' in which:
    kc=k.c;kc.L=[x.copy() for x in S0k];print('anak berdiri',kid_arms());L=cp(kc);cl=fresh(k);go(k,cl,L,settle=40);A=KL.snap(cl);KL.pack('k_stand',[A]);save=(cp(kc),[C.x.copy() for C,_,_ in cl])
    # angkat tangan kanan ke samping (minta digandeng) dan ulurkan ke depan
    s=k.sh;La=k.La
    def clip(name,fr,to,n,arc):
        kc.L=[x.copy() for x in save[0]];cl=fresh(k);kc.L=[x.copy() for x in save[0]]
        for (C,_,_),x in zip(cl,save[1]): C.x=np.ascontiguousarray(x.copy());C.v=np.zeros_like(C.x)
        out=[KL.snap(cl)];inf=[]
        for i in range(1,n):
            t=i/(n-1);keep=cp(kc);kc.L=[x.copy() for x in save[0]];w,pole,fd,pn,cv=arc(t);inf.append(kc.arm('R',w,pole,fd,pn,clav=cv));kf=1-t*.55;[kc.finger('R',f,[a*kf for a in q],sp_*t) for f,q,sp_ in((2,(6,9,5),6),(3,(8,11,6),1),(4,(10,13,7),-3),(5,(12,14,8),-8))];kc.thumb('R',7+8*t,-5-14*t,5,6);L=cp(kc);kc.L=keep;go(k,cl,L,n=9,settle=3);out.append(KL.snap(cl))
        print(name,inf[len(inf)//2],inf[-1]);KL.pack(name,out)
    def side(t): a=np.radians(8+58*t);d=np.array([-np.sin(a),-np.cos(a),.10+.12*t]);d=u(d);return [-s[0],s[1],s[2]]+d*La*(.965-.03*t),(-.2,-.5,-1),u(d+np.array([0,.25*t,0])),u(np.array([1-.9*t,-.25*t,.0+.9*t])),-5+9*t
    def front(t): a=np.radians(6+66*t);d=u(np.array([-.12-.20*t,-np.cos(a),np.sin(a)+.05]));return [-s[0],s[1],s[2]]+d*La*(.965-.045*t),(-.45,-1,-.3),u(d+np.array([.05*t,.18*t,0])),u(np.array([1-.25*t,-.75*t,-.25+.1*t])),-5+7*t
    clip('k_side',0,1,9,side);clip('k_front',0,1,9,front)
if 'KGhold' in which:
    GL=GL or GuardLook(g);kc=k.c;kc.L=[x.copy() for x in S0k];kid_arms();c.L=[x.copy() for x in S0g];o,M,inf=grip_search(g,'ear');print('telinga',inf);Lr=[(b,c.L[B.idx[b]].copy()) for b in B.order if b.endswith('.R') and b.startswith(('clav','shoul','upperarm','lowerarm','wrist','finger','meta'))];hold(g,k)
    Lg,Lk=cp(c),cp(kc);root=kc.root.copy();print('akar anak',root);json.dump(dict(g=[x.tolist() for x in Lg],k=[x.tolist() for x in Lk],root=root.tolist()),open('aset/hold.json','w'))
    cg=fresh(g);go(g,cg,Lg);ck=fresh(k);go(k,ck,Lk,root=root,settle=40);GL.pack('g_hold',[GL.snap(cg)],phone_meta(o,M));KL.pack('k_hold',[KL.snap(ck)])
    sv=[C.x.copy() for C,_,_ in ck]
    # menoleh ke belakang lewat bahu kanan: badan ikut memutar, dalam batas manusia
    out=[KL.snap(ck)];hd=[]
    n=9;W0=kc.pos('wrist.R').copy();Rw0=kc.G('wrist.R').copy();fg=[(b,kc.L[kc.i[b]].copy()) for b in B.order if b.endswith('.R') and b.startswith('finger')]
    for i in range(1,n):
        t=i/(n-1);keep=cp(kc);kc.L=[x.copy() for x in Lk];y=-1
        for b,a in(('spine05',7),('spine04',9),('spine03',9),('spine02',10),('spine01',10),('neck01',12),('neck02',14),('neck03',14),('head',20)): kc.rot(b,[0,1,0],y*a*t)
        kc.rot('head',[0,0,1],4*t);h=kc.hand['R'];kc.arm('R',W0,(.15,-1,-.45),Rw0@h['fd'],Rw0@h['palm'],clav=4)
        for b,R in fg: kc.L[kc.i[b]]=R
        L=cp(kc);kc.L=keep;go(k,ck,L,n=9,settle=3);out.append(KL.snap(ck));kc.fk();hd.append((kc.G('head')@np.array([0,0,1])).round(2).tolist())
    print('arah muka akhir',hd[-1]);ex=[];
    p0=dict(mL2=kc.pos('eye.L').tolist(),mR2=kc.pos('eye.R').tolist(),muka2=hd[-1]);KL.pack('k_turn',out,p0)
    # melepas: jari satpam membuka sedikit, tangan anak turun-keluar
    kc.L=[x.copy() for x in Lk];kc.root=root.copy()
    for (C,_,_),x in zip(ck,sv): C.x=np.ascontiguousarray(x.copy());C.v[:]=0
    oG,oK=[GL.snap(cg)],[KL.snap(ck)];n=15;fgA={b:Lg[B.idx[b]].copy() for b in B.order if b.endswith('.L') and b.startswith('finger')};tmp=cp(c);left_relax();rl={b:c.L[B.idx[b]].copy() for b in fgA};c.L=tmp;s=k.sh
    kid_l=cp(kc);kc.L=[x.copy() for x in S0k];kid_arms();rk={b:kc.L[kc.i[b]].copy() for b in B.order if b.endswith('.R') and b.startswith('finger')};kc.L=kid_l;kc.root=root.copy();sl=lambda A,Q,x:(Rot.from_matrix(A)*Rot.from_rotvec((Rot.from_matrix(A).inv()*Rot.from_matrix(Q)).as_rotvec()*x)).as_matrix()
    end=np.array([root[0]-s[0]-.055,s[1]-k.La*.965,root[2]+.03])
    for i in range(1,n):
        t=i/(n-1);op=np.clip(t/.35,0,1);op=op*op*(3-2*op);mv=np.clip((t-.22)/.78,0,1);mv=mv*mv*(3-2*mv);keep=cp(kc);kg=cp(c)
        for b in fgA: c.L[B.idx[b]]=(Rot.from_matrix(fgA[b])*Rot.from_rotvec((Rot.from_matrix(fgA[b]).inv()*Rot.from_matrix(rl[b])).as_rotvec()*(.75*op+.25*mv))).as_matrix()
        L=cp(c);c.L=kg;go(g,cg,L,n=4,settle=1);
        w=W0+np.array([.055*np.sin(np.pi*min(mv*1.4,1)/2)*1.0,-.075*np.sin(np.pi*min(mv*1.6,1)/2),-.050*np.sin(np.pi*min(mv*1.8,1)/2)]);w=w*(1-mv**1.5)+end*mv**1.5;a=Rot.from_matrix(Rw0)
        kc.L=[x.copy() for x in Lk];h=kc.hand['R'];fd=u((Rw0@h['fd'])*(1-mv)+np.array([-.02,-1,.08])*mv);pn=u((Rw0@h['palm'])*(1-mv)+np.array([1,0,-.1])*mv);kc.arm('R',w,(.10*(1-mv)-.10*mv,-1*(1-mv)-.15*mv,-.45-.55*mv),fd,pn,clav=4*(1-mv)-5*mv);[kc.L.__setitem__(kc.i[b],sl(Lk[kc.i[b]],rk[b],np.clip(mv*1.3,0,1))) for b in rk]
        L=cp(kc);kc.L=keep;go(k,ck,L,n=7,settle=2);oG.append(GL.snap(cg));oK.append(KL.snap(ck))
    GL.pack('g_lepas',oG,phone_meta(o,M));KL.pack('k_lepas',oK)
HANDR=lambda P,x=-.0:P
if 'Gpress' in which:
    c.L=[x.copy() for x in S0g];left_relax();tgt=np.array([-.30,1.24,.47]);fd=(.03,.16,1);pn=(.35,-1,.16);w=tgt-np.array([0,.0,.19])
    for _ in range(14):
        i=c.arm('R',w,[-.6,-1,-.2],fd,pn,clav=2);c.finger('R',2,(10,7,4));c.finger('R',3,(58,78,42));c.finger('R',4,(64,82,44));c.finger('R',5,(66,82,44));c.thumb('R',38,-4,28,36);w=w+(tgt-c.pos('finger2-3.R',True))
    fv=fingerverts(g,'R');X,_=g.body();print('tekan',i,'ujung jari z',X[fv[2,3]][:,2].max());L=cp(c);cl=fresh(g);go(g,cl,L);tip=X[fv[2,3]][X[fv[2,3]][:,2].argmax()]
    GL.pack('g_press',[GL.snap(cl)],dict(ujung=tip.tolist()),rule=lambda n:(lambda P:(P[:,2]>.10)&(P[:,0]<-.05)) if n in('badan','kemeja') else False)
if 'Kdoor' in which:
    kc=k.c;kc.L=[x.copy() for x in S0k];kid_arms();xe,zf,y0=-.43,.125,.90;sB=sdf_box(np.eye(3),np.array([xe+.3,y0,zf+.018]),(.3,.6,.018),.003);base=cp(kc);w=np.array([xe+.075,y0-.01,zf-.030]);fd=u((-1,.10,.05));pn=(0,0,1);fv=fingerverts(k,'R')
    for _ in range(14):
        kc.L=[x.copy() for x in base];i=kc.arm('R',w,(-.3,-1,-.5),fd,pn,clav=5);[kc.finger('R',f,(0,4,2),{2:3,3:1,4:-1,5:-4}[f]) for f in(2,3,4,5)];q=sB(skinpart(k,np.r_[fv['palm'],fv[2,1],fv[3,1],fv[4,1],fv[5,1]])).min();kn=kc.pos('finger3-1.R')
        if abs(q-.0002)<.0005: break
        w=w+np.array([0,0,1])*np.clip(q-.0002,-.006,.006)
    w=w+np.array([xe+.006-kc.pos('finger3-1.R')[0],0,0]);kc.L=[x.copy() for x in base];i=kc.arm('R',w,(-.3,-1,-.5),fd,pn,clav=5);goals={f:np.array([xe-.0065,kc.pos(f'finger{f}-1.R')[1]+.004,zf+.024]) for f in(2,3,4,5)};t,r=fit_fingers(k,'R',sB,goals,A=range(-10,61,8),P=range(4,85,8),D=(.3,.6),gw=70);th=fit_thumb(k,'R',sB,np.array([xe+.004,y0+.048,zf-.006]))
    print('pintu',i,r,'jempol',th,'tembus mm',-sB(skinpart(k,handmesh(k,'R'))).min()*1000);L=cp(kc);cl=fresh(k);go(k,cl,L,settle=30)
    KL.pack('k_door',[KL.snap(cl)],dict(tepi=[xe,y0,zf]),rule=lambda n:(lambda P:P[:,0]<-.12) if n in('badan','gaun') else False)
if 'Crowd' in which:
    from civil import *;crowd_all()
print('selesai',round(time.time()-T0),'dtk')
