from skin import *
S2_=None
def fingerverts(ch,q): # titik CC1 per ruas
    o={}
    for f in range(1,6):
        for k in(1,2,3): o[f,k]=np.where(ch.W1[:,ch.c.i[f'finger{f}-{k}.{q}']]>.45)[0]
    o['palm']=np.where(sum(ch.W1[:,ch.c.i[b+'.'+q]] for b in('metacarpal1','metacarpal2','metacarpal3','metacarpal4','wrist'))>.5)[0]
    return o
def skinpart(ch,idx):
    c=ch.c;V=ch.Vb[idx];W=ch.W1[idx];o=np.zeros_like(V)
    for b in np.nonzero(W.sum(0))[0]: w=W[:,b];o+=w[:,None]*((V-c.H[b])@c.R[b].T+c.P[b])
    return o
def close(ch,q,sdf,fingers=(2,3,4,5),start=(0,4,3),mx=(88,105,65),spread=None,tol=-.0008,step=2.5,thumb=None,rate=(1,1.25,.75)):
    """tutup jari sampai menyentuh benda (seperti genggaman sungguhan); sendi dibatasi rentang gerak manusia"""
    c=ch.c;fv=fingerverts(ch,q);spread=spread or {};res={}
    for f in fingers:
        a=list(start);sp_=spread.get(f,0);stop=[0,0,0];c.finger(q,f,a,sp_)
        pen=lambda ks:min(sdf(skinpart(ch,fv[f,k])).min() for k in ks)
        while not all(stop):
            for k in(0,1,2):
                if stop[k]: continue
                old=a[k];a[k]=min(mx[k],a[k]+step*rate[k]);c.finger(q,f,a,sp_);ks=range(k+1,4)
                if pen(ks)<tol or a[k]>=mx[k]:
                    if pen(ks)<tol: a[k]=old;c.finger(q,f,a,sp_)
                    for j in range(k+1): stop[j]=1 if j==k or a[j]>=0 else stop[j]
        res[f]=[round(x) for x in a]
    if thumb:
        best=None
        for opp in thumb['opp']:
            for ab in thumb['abd']:
                for m in thumb['mcp']:
                    for ip in thumb['ip']:
                        c.thumb(q,opp,ab,m,ip);d=sdf(skinpart(ch,np.r_[fv[1,3],fv[1,2]]));t=d[:len(fv[1,3])];p1=d.min();
                        cost=max(0,-p1-.001)*60+abs(t.min())*12+thumb.get('goal',lambda P:0)(c.pos('finger1-3.'+q,True));
                        if best is None or cost<best[0]: best=(cost,opp,ab,m,ip)
        c.thumb(q,*best[1:]);res['jempol']=best
    return res
def sdf_mesh(P,N,far=.05):
    k=cKDTree(P)
    def f(X): d,i=k.query(X);s_=((X-P[i])*N[i]).sum(1);return np.where(d>.012,d,s_)
    return f
def sdf_box(M,o,h,r=.004):
    h=np.array(h)-r
    def f(X): p=abs((X-o)@M)-h;return np.linalg.norm(np.maximum(p,0),axis=1)+np.minimum(p.max(1),0)-r
    return f
