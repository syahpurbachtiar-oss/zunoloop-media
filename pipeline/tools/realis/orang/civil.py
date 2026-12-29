from bake import *
class Civil(Dress):
    def __init__(s,P,yh=.52):
        super().__init__(P);V=s.V;h=V[np.unique(BF)][:,1].max();s.h=s.H=h;yb=yh*h
        s.sX,s.sF,s.sW,_=s.garment(lambda m,v,F:((v[:,:,1].min(1)>yb-.05)|isarm(F))&(m[:,1]<.855*h-.30*m[:,2]),1,.016);s.pX,s.pF,s.pW,_=s.garment(lambda m,v,F:(v[:,:,1].max(1)<yb+.16)&~isarm(F)&(v[:,:,1].min(1)>.05),1,.010)
        s.sp=edgepin(s.sF,len(s.sX),lambda m:m[1]>.8*h,s.sX,1);s.pp=edgepin(s.pF,len(s.pX),lambda m:m[1]>.4*h,s.pX,2)
    def cloths(s): return [(Cloth(s.sX,s.sF,s.sp,1.04,.15),s.sX,s.sW),(Cloth(s.pX,s.pF,s.pp,1.03,.2),s.pX,s.pW)]
def stand(ch,bow):
    c=ch.c
    for q in 'LR': m=1 if q=='L' else -1;c.rot(f'upperleg01.{q}',[0,0,1],-m*5.5);c.rot(f'foot.{q}',[0,0,1],m*4)
    for b,a in(('spine02',4),('spine01',5),('neck01',.28*bow),('neck02',.30*bow),('neck03',.24*bow),('head',.18*bow)): c.rot(b,[1,0,0],a)
    c.fk();s=c.pos('upperarm01.L');La=np.linalg.norm(c.H[c.i['wrist.L']]-c.H[c.i['lowerarm01.L']])+np.linalg.norm(c.H[c.i['lowerarm01.L']]-c.H[c.i['upperarm01.L']])
    for q in 'LR': m=1 if q=='L' else -1;c.arm(q,[m*(s[0]+.05),s[1]-La*.975,s[2]+.045],[m*.35,0,-1],[m*.02,-1,.08],[-m,0,-.4],clav=-5);c.relax(q,.6)
def shorthair(seed):
    return lambda k,sc,scalp:Hair(k.V,5000,lambda p,r:np.full(len(p),.045*sc),front=lambda p:np.c_[0*p[:,0],0*p[:,0],np.clip(p[:,2]/.05,0,1)*.8],scalp=lambda p,n:(p[:,1]>-.150*sc+.09*sc*np.clip((p[:,2]+.02*sc)/(.05*sc),0,1))&~((abs(p[:,0])>.066*sc)&(p[:,1]<-.105*sc)&(p[:,2]>-.02*sc)),seg=5,puff=.009,wid=.0011,seed=seed)
def longhair(k,sc,scalp):
    c=k.c;c.fk();R=c.G('head');h=rigid(c,'head')
    def stop(p,r): a=abs(np.arctan2(p[:,0],p[:,2]+.012*sc));return np.where(a<.5,-.30*sc,-.50*sc)+r.normal(0,.018,len(p))
    return Hair(k.V,8000,lambda p,r:np.full(len(p),.70*sc),front=lambda p:np.c_[np.sign(p[:,0])*.15,0*p[:,0]-.4,np.clip(p[:,2]/.05,0,1)*.8],stop=stop,scalp=scalp,seg=34,puff=.026,wid=.0013,seed=9,pose=dict(skin=c.skin,R=R,h=h))
class CivLook(KidLook):
    def snap(s,cl):
        o=super().snap(cl) if len(cl)==1 else None;o and o.update(rambut=s.hair.X,_rn=s.hair.N)
        if o is None: c=s.k.c;h=rigid(c,'head');S=cl[0][0].x.astype(float);T=cl[1][0].x.astype(float);TN=normals(T,s.k.pF);S=push(S,s.k.sF,T,TN,.006,it=20,near=.035);o=dict(badan=s.look.posed(),kemeja=S,celana=cl[1][0].x.astype(float).copy(),rambut=h(s.hair.X),mataL=h(s.look.eyes[0][0]),mataR=h(s.look.eyes[1][0]),_rn=s.hair.N@c.G('head').T)
        return o
    def packc(s,name,q,a,b):
        k=s.k;p=Pack(name);p.add('badan',[q['badan']],s.look.F,s.look.col,s.look.hw,mat='kulit');one=lambda n:np.ones(len(q[n]))
        if 'gaun' in q: p.add('gaun',[q['gaun']],k.gF,np.tile(a,(len(k.gX),1)),mat='kain')
        else: p.add('kemeja',[q['kemeja']],k.sF,np.tile(a,(len(k.sX),1)),mat='kain');p.add('celana',[q['celana']],k.pF,np.tile(b,(len(k.pX),1)),mat='kain')
        p.add('rambut',[q['rambut']],s.hair.F,s.hair.C[:,None]*np.array([.012,.011,.010]),one('rambut'),N=[q['_rn']],mat='rambut');[p.add(n,[q[n]],s.look.eyes[i][1],s.look.eyes[i][2],one(n),mat='mata') for i,n in enumerate(('mataL','mataR')) if not getattr(s,'tanpamata',0) and n in q];p.meta=dict(leher=k.c.pos('neck02').tolist(),kepala=k.c.pos('head').tolist());p.save()
def crowd_all():
    skin=dict(base=(.17,.135,.115),nail=(.2,.16,.14),lvl=1,dark=1)
    for n,P,h,seed,a,b,bow in(('c_pria',person(1,.60,.45,.45,.52),'s',5,(.050,.048,.046),(.022,.022,.024),34),('c_tua',person(1,.86,.35,.42,.47),'s',6,(.075,.068,.056),(.030,.027,.024),42),('c_wanita',person(0,.55,.42,.45,.45),'l',7,(.062,.060,.058),None,38)):
        ch=Civil(P) if h=='s' else Kid(P=P,hem=.14,arm=1.75,flare=.22);stand(ch,bow);Lp=[x.copy() for x in ch.c.L];lk=CivLook(ch,hem=.16 if h=='l' else .12,hair=shorthair(seed) if h=='s' else longhair,**skin);ch.c.L=Lp;L=[x.copy() for x in ch.c.L];ch.c.L=[np.eye(3) for _ in B.order];cl=ch.cloths();ch.drape(cl,L,n=26,settle=26,it=26,g=2.6,eps=.005);lk.packc(n,lk.snap(cl),a,b)
if __name__=='__main__': crowd_all()
