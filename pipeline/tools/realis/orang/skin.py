from outfit import *
def nz3(P,f,seed=0):
    r=np.random.default_rng(seed);t=np.zeros(len(P))
    for k in range(4): a=r.standard_normal((6,3));ph=r.random(6)*6.28;t+=np.sin(P@a.T*f*(1.9**k)+ph).sum(1)/6/(1.5**k)
    return t/2
def paint(c,V0,base,V,S,F,pale=0):
    """warna kulit per titik di pose istirahat; V0 = titik CC, S = matriks dari dasar"""
    base=np.array(base);C=np.tile(base,(len(V0),1));N=normals(V0,F);red=np.array([1.16,.86,.80]);H=lambda n:c.H[c.i[n]];T=lambda n:c.T[c.i[n]]
    def mul(m,k): C[:]=C*(1+(np.array(k)-1)*np.clip(m,0,1)[:,None])
    mul(.5+.5*nz3(V0,38),[.94,.93,.92]);mul(np.clip(nz3(V0,160,2)-.25,0,1),[.86,.82,.80])
    for q in 'LR':
        pn=c.hand[q]['palm'];wr=H('wrist.'+q);d=np.linalg.norm(V0-H('finger3-1.'+q),axis=1);hand=np.clip((.13-d)/.03,0,1);mul(hand*np.clip(N@pn*1.6,0,1),[1.16,1.10,1.06])
        for f in range(1,6):
            for k in(2,3) if f>1 else (2,3):
                p=H(f'finger{f}-{k}.{q}');r=np.linalg.norm(V0-p,axis=1);mul(np.exp(-(r/.0085)**2)*np.clip(-(N@pn)+.2,0,1),[.88,.74,.70])
            if f>1: p=H(f'finger{f}-1.{q}');r=np.linalg.norm(V0-p,axis=1);mul(np.exp(-(r/.012)**2)*np.clip(-(N@pn),0,1),[.95,.82,.78])
            tp=T(f'finger{f}-3.{q}');h=H(f'finger{f}-3.{q}');ax=u(tp-h);L=np.linalg.norm(tp-h);r=np.linalg.norm(V0-tp,axis=1);mul(np.exp(-(r/.010)**2),[1.12,.93,.90])
    return C
def nailmask(c,V0,F):
    """kuku: sisi punggung ruas ujung, diambil dari arah normal"""
    m=np.zeros(len(V0));N=normals(V0,F)
    for q in 'LR':
        for f in range(1,6):
            h=c.H[c.i[f'finger{f}-3.{q}']];t=c.T[c.i[f'finger{f}-3.{q}']];ax=u(t-h);L=np.linalg.norm(t-h);pn=c.hand[q]['palm'] if f>1 else u(c.hand[q]['palm']*.45-c.hand[q]['side']*.8);bk=-u(pn-ax*pn.dot(ax));sd=np.cross(ax,bk);P=V0-h;a=P@ax/L;w=P@sd;rad=np.linalg.norm(V0-(h+t)/2,axis=1)<L*1.2;hw=np.percentile(abs(w[rad&(a>.3)&(a<.9)]),92) if (rad&(a>.3)&(a<.9)).any() else .006
            x=np.clip((N@bk-.35)*5,0,1)*np.clip((a-.42)*14,0,1)*np.clip((1.12-a)*14,0,1)*np.clip((.80-abs(w)/hw)*9,0,1)*rad;m=np.maximum(m,x)
    return m
