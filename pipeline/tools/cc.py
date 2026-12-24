import numpy as np,scipy.sparse as sp
def cc(F,n):
    """Catmull-Clark (muka segi empat; tepi terbuka dihaluskan sebagai kurva)"""
    F=np.asarray(F);nf=len(F);E=np.sort(np.concatenate([F[:,[k,(k+1)%4]] for k in range(4)]),1);ue,inv=np.unique(E,axis=0,return_inverse=True);inv=inv.ravel();ne=len(ue);E4=inv.reshape(4,nf).T
    FP=sp.csr_matrix((np.full(4*nf,.25),(np.repeat(np.arange(nf),4),F.ravel())),(nf,n));inc=sp.csr_matrix((np.ones(4*nf),(inv,np.tile(np.arange(nf),4))),(ne,nf));inn=np.asarray(inc.sum(1)).ravel()==2
    mid=sp.csr_matrix((np.full(2*ne,.5),(np.tile(np.arange(ne),2),ue.T.ravel())),(ne,n));EP=sp.diags(np.where(inn,.5,1.))@mid+sp.diags(np.where(inn,.25,0.))@(inc@FP)
    ev=sp.csr_matrix((np.ones(2*ne),(ue.T.ravel(),np.tile(np.arange(ne),2))),(n,ne));N=np.maximum(np.asarray(ev.sum(1)).ravel(),1);bev=ev@sp.diags((~inn).astype(float));bc=np.asarray(bev.sum(1)).ravel();vf=sp.csr_matrix((np.ones(4*nf),(F.ravel(),np.repeat(np.arange(nf),4))),(n,nf));vc=np.maximum(np.asarray(vf.sum(1)).ravel(),1);I=sp.identity(n,format='csr');a=(bc==0)*1.;b=1-a
    VP=sp.diags(a*(N-3)/N)@I+sp.diags(a/N/vc)@(vf@FP)+sp.diags(a*2/N/N)@(ev@mid)+sp.diags(b*.5)@I+sp.diags(b*.5/np.maximum(bc,1))@(bev@mid)
    return sp.vstack([VP,EP,FP]).tocsr(),np.concatenate([np.c_[F[:,k],n+E4[:,k],n+ne+np.arange(nf),n+E4[:,(k+3)%4]] for k in range(4)])
def normals(V,F):
    n=np.zeros_like(V);c=np.cross(V[F[:,2]]-V[F[:,0]],V[F[:,3]]-V[F[:,1]]);[np.add.at(n,F[:,k],c) for k in range(4)];return n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-12)
