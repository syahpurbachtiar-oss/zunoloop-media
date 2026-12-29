# pratinjau cepat bentuk: raster ortografis tanpa GPU
import numpy as np,sys,cv2
d=np.load('/tmp/horse.npz');v,f=d['v'],d['f'];from numpy.linalg import norm
def view(yaw,pitch,c,span,W=900,H=900):
    cy,sy,cp,sp=np.cos(yaw),np.sin(yaw),np.cos(pitch),np.sin(pitch)
    R=np.array([[1,0,0],[0,cp,-sp],[0,sp,cp]])@np.array([[cy,0,-sy],[0,1,0],[sy,0,cy]]);p=(v-np.array(c))@R.T;s=W/span
    x=W/2+p[:,0]*s;y=H/2-p[:,1]*s;z=p[:,2];T=p[f];N=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);N/=norm(N,axis=1)[:,None]+1e-12
    if (N[:,2]*(T[:,:,2].mean(1)>np.median(z))).sum()<0:N=-N
    L=np.array([-.45,.65,.6]);L/=norm(L);sh=.16+.72*np.clip(N@L,0,1)+.18*np.clip(N@np.array([.8,.1,.4]),0,1)
    img=np.zeros((H,W),np.float32);k=N[:,2]>-.05;o=np.argsort(T[k][:,:,2].mean(1));P=np.stack([x,y],1)[f[k]][o];S=sh[k][o]
    img=np.full((H,W),30,np.uint8)
    for q,c_ in zip((P*8).astype(np.int32),S):cv2.fillConvexPoly(img,q,int(min(255,c_*240)),8,3)
    return img
if __name__=='__main__':
    if len(sys.argv)>1:
        cc=(.98,1.46,0);cv2.imwrite('/tmp/look.jpg',np.hstack([view(0,0,cc,.72),view(-.7,.1,cc,.72),view(-1.35,.1,cc,.55)]))
    else:
        C=(.22,.86,0);cv2.imwrite('/tmp/look.jpg',np.hstack([view(0,0,C,2.15),view(-.75,.12,C,2.15),view(-2.3,.1,C,2.15)]))
