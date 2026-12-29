import json,os,numpy as np,scipy.sparse as sp
D='/home/claude/aset/makehuman/makehuman/data/'
class Base:
    def __init__(s):
        V=[];VT=[];F=[];FT=[];G=[];g=None
        for l in open(D+'3dobjs/base.obj'):
            p=l.split()
            if not p: continue
            if p[0]=='v': V.append([float(x) for x in p[1:4]])
            elif p[0]=='vt': VT.append([float(x) for x in p[1:3]])
            elif p[0]=='g': g=p[1]
            elif p[0]=='f':
                a=[q.split('/') for q in p[1:]];f=[int(q[0])-1 for q in a];t=[int(q[1])-1 if len(q)>1 and q[1] else 0 for q in a]
                if len(f)==3: f.append(f[2]);t.append(t[2])
                F.append(f);FT.append(t);G.append(g)
        s.V=np.array(V);s.VT=np.array(VT);s.F=np.array(F);s.FT=np.array(FT);s.G=np.array(G)
        r=json.load(open(D+'rigs/default.mhskel'));s.bones=r['bones'];s.joints=r['joints'];s.planes=r['planes']
        s.order=[];todo=list(s.bones)
        while todo:
            for b in list(todo):
                p=s.bones[b]['parent']
                if not p or p in s.order: s.order.append(b);todo.remove(b)
        s.idx={b:i for i,b in enumerate(s.order)};s.par=np.array([s.idx[s.bones[b]['parent']] if s.bones[b]['parent'] else -1 for b in s.order])
        w=json.load(open(D+'rigs/default_weights.mhw'))['weights'];W=np.zeros((len(s.V),len(s.order)))
        for b,l in w.items():
            for v,x in l: W[v,s.idx[b]]=x
        t=W.sum(1);W[t==0,s.idx['root']]=1;s.W=W/W.sum(1,keepdims=True)
B=Base()
def tgt(p):
    f=D+'targets/'+p+'.target';o=np.zeros_like(B.V)
    if not os.path.exists(f): print('TIDAK ADA',p);return o
    for l in open(f):
        q=l.split()
        if len(q)==4 and q[0][0]!='#': o[int(q[0])]=[float(x) for x in q[1:]]
    return o
def lerp3(x,names): # 0..1 -> bobot tiga tingkat
    a,b,c=names;return {a:max(0,1-2*x),b:1-abs(2*x-1),c:max(0,2*x-1)}
def person(gender=1.,age=.5,muscle=.5,weight=.5,height=.5,prop=.5,race='asian',extra={}):
    A={'baby':0,'child':0,'young':0,'old':0}
    if age<.1875: A['baby']=1-age/.1875;A['child']=age/.1875
    elif age<.5: A['child']=(.5-age)/.3125;A['young']=1-A['child']
    else: A['old']=(age-.5)*2;A['young']=1-A['old']
    G={'male':gender,'female':1-gender};M=lerp3(muscle,['minmuscle','averagemuscle','maxmuscle']);Wt=lerp3(weight,['minweight','averageweight','maxweight']);Hh=lerp3(height,['minheight','','maxheight']);V=B.V.copy()
    for g,x in G.items():
        for a,y in A.items():
            if x*y<=1e-6: continue
            V+=x*y*tgt(f'macrodetails/{race}-{g}-{a}')
            for m,z in M.items():
                for w,u in Wt.items():
                    k=x*y*z*u
                    if k<=1e-6: continue
                    V+=k*tgt(f'macrodetails/universal-{g}-{a}-{m}-{w}')
                    for h,q in Hh.items():
                        if h and q>1e-6: V+=k*q*tgt(f'macrodetails/height/{g}-{a}-{m}-{w}-{h}')
    for p,k in extra.items(): V+=k*tgt(p)
    V=V*.1;V[:,1]-=V[B.joints['ground____head'] if 'ground____head' in B.joints else np.unique(B.F[B.G=='joint-ground'])].mean(0)[1]
    return V
def jpos(V):
    H=np.array([V[B.joints[B.bones[b]['head']]].mean(0) for b in B.order]);T=np.array([V[B.joints[B.bones[b]['tail']]].mean(0) for b in B.order]);return H,T
# ---- subdivisi Catmull-Clark; mengembalikan matriks S (sparse) & muka baru
def cc(F,n):
    F=np.asarray(F);tri=F[:,2]==F[:,3];E=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,3]],F[:,[3,0]]]);Es=np.sort(E,1);ok=Es[:,0]!=Es[:,1]
    key=Es[:,0].astype(np.int64)*n+Es[:,1];u,inv=np.unique(key[ok],return_inverse=True);eid=np.full(len(E),-1);eid[ok]=inv;ne=len(u);nf=len(F);e0=(u//n).astype(int);e1=(u%n).astype(int)
    m=np.where(tri,3,4);rows=[];cols=[];vals=[]
    fr=np.repeat(np.arange(nf),4);fc=F.ravel();fv=np.repeat(1/m,4);fv=np.where((np.tile(np.arange(4),nf)==3)&np.repeat(tri,4),0,fv);FP=sp.csr_matrix((fv,(fr,fc)),(nf,n))
    fe=np.tile(np.arange(nf),4);inc=sp.csr_matrix((np.ones(ok.sum()),(eid[ok],fe[ok])),(ne,nf));cnt=np.asarray(inc.sum(1)).ravel();inn=cnt==2
    mid=sp.csr_matrix((np.full(2*ne,.5),(np.r_[np.arange(ne),np.arange(ne)],np.r_[e0,e1])),(ne,n))
    EP=sp.diags(np.where(inn,.5,1.))@mid+sp.diags(np.where(inn,.25,0.))@(inc@FP)
    ev=sp.csr_matrix((np.ones(2*ne),(np.r_[e0,e1],np.r_[np.arange(ne),np.arange(ne)])),(n,ne));val=np.asarray(ev.sum(1)).ravel();be=sp.diags((~inn).astype(float));bev=ev@be;bc=np.asarray(bev.sum(1)).ravel()
    vf=sp.csr_matrix((np.where(fv>0,1.,0.),(fc,fr)),(n,nf));vfc=np.asarray(vf.sum(1)).ravel();N=np.maximum(val,1)
    I=sp.identity(n,format='csr');inside=(bc==0)&(val>0);a=np.where(inside,1.,0)
    VP=sp.diags(a*(N-3)/N)@I+sp.diags(a/N/np.maximum(vfc,1))@(vf@FP)+sp.diags(a*2/N/N)@(ev@mid)
    b=np.where(~inside&(bc>0),1.,0);VP=VP+sp.diags(b*.5)@I+sp.diags(b*.5/np.maximum(bc,1))@(bev@mid);VP=VP+sp.diags(np.where(val==0,1.,0))@I
    S=sp.vstack([VP,EP,FP]).tocsr();E4=eid.reshape(4,nf).T;nF=[]
    for k in range(4):
        q=(k+3)%4;v=F[:,k];ea=E4[:,k];eb=E4[:,q]
        if k==3: g=~tri
        else: g=np.ones(nf,bool)
        ea2=ea.copy();eb2=eb.copy()
        if k==0: eb2=np.where(tri,E4[:,2]*0+E4[:,3],eb)
        if k==2: pass
        if k==0: eb2=np.where(tri,E4[:,3],eb)
        if k==2: ea2=np.where(tri,E4[:,3],ea)
        nF.append(np.c_[v,n+ea2,n+ne+np.arange(nf),n+eb2][g])
    return S,np.concatenate(nF)
def normals(V,F):
    n=np.zeros_like(V);a=V[F[:,2]]-V[F[:,0]];b=V[F[:,3]]-V[F[:,1]];c=np.cross(a,b)
    for k in range(4): np.add.at(n,F[:,k],c)
    return n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-12)
