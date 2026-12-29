import numpy as np, json, sys, os
OUT_=os.environ.get('OUT','.')
from scipy.ndimage import map_coordinates
import fast_simplification as fs
import horse as Q
from horse import H,HX,HN,PO,an
rng=np.random.default_rng(7);ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1));nz=lambda v:v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-12)
h=.0030;v,f,_,F,org=Q.build(h);print('penuh',len(v))
def S(p,o=1):return map_coordinates(F,((p-org)/h).T,order=o,mode='nearest')
def grad(p,e=.004):return nz(np.stack([S(p+np.eye(3)[i]*e)-S(p-np.eye(3)[i]*e) for i in range(3)],1))
def ao(p,n,R=.34,nd=40):
    i=np.arange(nd)+.5;ph=np.arccos(1-i/nd);th=np.pi*(1+5**.5)*i;D=np.stack([np.cos(th)*np.sin(ph),np.sin(th)*np.sin(ph),np.cos(ph)],1);occ=np.zeros(len(p));W=0
    a=np.where(np.abs(n[:,1:2])<.9,[[0,1.,0]],[[1.,0,0]]);t=nz(np.cross(a,n));b=np.cross(n,t)
    for d in D:
        w=d[2];dr=t*d[0]+b*d[1]+n*d[2];hit=np.ones(len(p));
        for s in (.008,.018,.035,.06,.10,.16,.24,R):hit=np.minimum(hit,np.clip(S(p+n*.003+dr*s)/(.35*s)+.35,0,1))
        gy=np.clip((p[:,1]+dr[:,1]*.5)/.12+.5,.25,1)*.35+.65 # pantulan/okulasi tanah
        occ+=w*hit*gy;W+=w
    return occ/W
HC=np.array(Q.H(.27,-.075,0));R0=np.array([0,.30,.46,3.]);R1=np.array([0,.30*2.6,.30*2.6+.16*1.5,.30*2.6+.16*1.5+2.54])
def warp(p,A,B):d=p-HC;r=np.linalg.norm(d,axis=1,keepdims=True);return HC+d*np.interp(r,A,B)/np.maximum(r,1e-9)
def deco(v,f,target,w=None):
    vv,ff=fs.simplify(warp(v,R0,R1).astype(np.float32),f.astype(np.int32),target_count=target,agg=2);vv=warp(vv.astype(float),R1,R0)
    for _ in range(3):vv=vv-S(vv)[:,None]*grad(vv,.002)*.8   # tempel balik ke permukaan asli
    g=np.cross(vv[ff[:,1]]-vv[ff[:,0]],vv[ff[:,2]]-vv[ff[:,0]]);return vv,(ff[:,::-1] if (g*grad(vv[ff].mean(1))).sum()<0 else ff)
    vv,ff=fs.simplify(v.astype(np.float32),f.astype(np.int32),target_count=target,agg=3);vv=vv.astype(float);g=np.cross(vv[ff[:,1]]-vv[ff[:,0]],vv[ff[:,2]]-vv[ff[:,0]]);return vv,(ff[:,::-1] if (g*grad(vv[ff].mean(1))).sum()<0 else ff)
TX=np.linspace(.25,.86,62);TY=np.array([(lambda ys:ys[np.argmax(S(np.stack([np.full_like(ys,q),ys,ys*0],1))<0)])(np.arange(1.76,.9,-.002)) for q in TX])
def coat(p,n):
    x,y,z=p.T;c=lambda s:np.array([int(s[i:i+2],16)/255 for i in(0,2,4)])**2.2
    base=np.tile(c('7d4627'),(len(p),1));mix=lambda A,B,w:A*(1-w[:,None])+B*w[:,None]
    base=mix(base,c('552e19'),ss(1.10,1.34,y)*.65*(x<.7));base=mix(base,c('9a653c'),ss(.92,.74,y)*(x>-.40)*(x<.34)*.75)
    base=mix(base,c('a06a40'),ss(.26,.18,np.hypot(x+.30,y-.86))*.35)
    base=mix(base,c('17110f'),ss(.60,.44,y)*np.ones(len(p)))   # kaki hitam
    s=(x-PO[0])*HX[0]+(y-PO[1])*HX[1];nn=(x-PO[0])*HN[0]+(y-PO[1])*HN[1];hd=(x>.80)&(s>.0)&(nn>-.24)&(y>1.12)
    base=np.where(hd[:,None],mix(base,c('241a18'),ss(.36,.47,s)),base)
    e=np.hypot(np.hypot(s-.163,(nn+.061)*1.2),(np.abs(z)-.085));base=np.where(hd[:,None],mix(base,c('1e1513'),ss(.045,.022,e)*.85),base)
    st=np.hypot((s-.15)/1.7,z*1.0+.004*np.sin(s*60));base=np.where((hd&(nn>-.04))[:,None],mix(base,c('d9d2c8'),ss(.021,.013,st)),base) # bintang putih di dahi
    # kulit di bawah surai digelapkan agar sela rambut tidak bergaris
    Lc=np.interp((x-.30)/.5,[0,.12,.5,.9,1],[.05,.12,.17,.155,.13]);tp=np.interp(x,TX,TY);nb=.018*np.sin(x*210+z*30)+.012*np.sin(x*470);base=mix(base,c('120c0a'),ss(.0,-.035,(tp-y)-Lc+nb)*ss(.29,.33,x)*ss(.83,.79,x)*ss(-.012,.004,-z))
    base=mix(base,c('2a1712'),ss(.03,.0,np.abs(z))*ss(1.16,1.20,y)*(x<.45)*.45)  # garis punggung
    return base
def flow(p,n):
    x,y,z=p.T;d=np.tile([-1.,-.30,0],(len(p),1));L=lambda A,B,w:A*(1-w[:,None])+np.array(B)*w[:,None]
    d=L(d,[-.45,-.9,0],ss(.25,.55,x)*ss(.8,1.0,y));d=L(d,[-.25,-1,0],ss(.80,.62,y));d=L(d,[-.55,-.85,0],ss(-.35,-.55,x))
    s=(x-PO[0])*HX[0]+(y-PO[1])*HX[1];d=L(d,[HX[0],HX[1],0],ss(.80,.90,x)*ss(1.10,1.2,y));d=nz(d);return nz(d-n*(d*n).sum(1,keepdims=True))
BN=['root','neck1','neck2','head','earL','earR','tail1','tail2','tail3','rib']
BP=[[0,0,0],[.50,1.20,0],[.665,1.44,0],[.80,1.62,0],[*H(.020,-.004)[:2],.052],[*H(.020,-.004)[:2],-.052],[-.70,1.12,0],[-.78,.93,0],[-.80,.66,0],[0,.98,0]];BPAR=[-1,0,1,2,3,3,0,6,7,0]
def weights(p):
    x,y,z=p.T;t=((x-.50)*.6+(y-1.20)*.8)/.5;W=np.zeros((len(p),10));hd=ss(.755,.90,x)*ss(1.12,1.30,y);n2=ss(.34,.80,t)*(1-hd);n1=ss(-.12,.34,t)*(1-hd)-n2;n1=np.clip(n1,0,1)
    W[:,3]=hd;W[:,2]=n2;W[:,1]=n1;rib=np.exp(-((x-.02)/.26)**2)*ss(.62,.8,y)*ss(1.28,1.12,y);W[:,9]=rib*(1-hd-n1-n2).clip(0);W[:,0]=(1-W.sum(1)).clip(0);return W
out={}
def pack(name,p,n,c,fl,W,fi,extra):
    k=np.argsort(-W,1)[:,:4];w=np.take_along_axis(W,k,1);w/=w.sum(1,keepdims=True)
    out[name]=dict(position=p,normal=n,color=c,flow=fl,ao=extra[0],thin=extra[1],skinIndex=k,skinWeight=w,index=fi)
# --- telinga: daun mangkuk berujung lancip ---
def ear(sd):
    nu,nv=26,20;P=[];U=np.linspace(0,1,nu)
    for lay in(0,1):
        for u in U:
            r=np.interp(u,[0,.12,.35,.6,.82,.95,1],[.0190,.0255,.0325,.0290,.0175,.0070,.0008])-lay*.0024;op=np.interp(u,[0,.15,.4,.8,1],[2.95,2.5,2.0,1.55,1.3]);
            for j in range(nv):
                a=(j/(nv-1)*2-1)*op;X=-np.cos(a)*r*.80+ .010*u*u+.0*lay;Z=np.sin(a)*r;Y=u*.122-lay*.0012
                P.append([X+.012*np.sin(u*2.6),Y,Z*(1-.12*u)])
    P=np.array(P);fi=[]
    for lay in(0,1):
        for i in range(nu-1):
            for j in range(nv-1):
                a=lay*nu*nv+i*nv+j;q=[a,a+1,a+nv,a+1,a+nv+1,a+nv];q=q if lay==0 else q[::-1];fi+= [q[:3],q[3:]]
    for i in range(nu-1):
        for j in(0,nv-1):
            a=i*nv+j;b=a+nu*nv;q=[[a,a+nv,b],[a+nv,b+nv,b]];fi+= q if j==0 else [t[::-1] for t in q]
    fi=np.array(fi);R=Q.rot(0,sd*-.50,0);P=P@R.T;P=P@Q.rot(sd*.20,0,-.30).T;P=P+np.array(BP[4 if sd>0 else 5])-np.array([0,.010,0])
    n=np.zeros_like(P);T=P[fi];N=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);[np.add.at(n,fi[:,i],N) for i in range(3)];n=nz(n)
    cen=P.mean(0)
    return P,n,fi,np.r_[np.zeros(nu*nv),np.ones(nu*nv)],np.tile(np.repeat(U,nv),2)
def build(tag,target):
    vv,ff=deco(v,f,target);n=grad(vv,.0022);a=ao(vv,n);C=coat(vv,n);fl=flow(vv,n);W=weights(vv);P,N,CC,FL,WW,FI,AO,TH=[vv],[n],[C],[fl],[W],[ff],[a],[np.zeros(len(vv))];off=len(vv)
    for sd in(1,-1):
        p,en,ef,inn,u=ear(sd)
        # pastikan muka menghadap luar
        c1=np.array([int(x,16)/255 for x in('6e','3d','22')])**2.2;c2=np.array([int(x,16)/255 for x in('8d','62','4c')])**2.2;dk=np.array([.012,.008,.007]);col=np.where(inn[:,None]>0,c2*(.55+.45*u[:,None]),c1);col=col*(1-ss(.72,1,u)[:,None]*.85)+dk*ss(.72,1,u)[:,None]*.85
        w=np.zeros((len(p),10));k=ss(0,.18,u);w[:,4 if sd>0 else 5]=k;w[:,3]=1-k
        P.append(p);N.append(en);CC.append(col);FL.append(np.tile([.1,1,0.],(len(p),1)));WW.append(w);FI.append(ef+off);AO.append(np.where(inn>0,.35+.6*u,.75+.25*u));TH.append(.55+.45*u);off+=len(p)
    pack('coat'+tag,*map(np.concatenate,(P,N,CC,FL,WW,FI)),(np.concatenate(AO),np.concatenate(TH)))
    print(tag,off,sum(map(len,FI)))
build('',104000);build('_lo',16000)
# --- kuku ---
P=[];FI=[];C=[];A=[]
for (x0,z0,hind) in((.468,.127,0),(-.538,.128,1)):
    for sd in(1,-1):
        o=sum(map(len,P));M=44;rows=[];lv=[(.090,.0345,.0325,0),(.084,.0385,.0365,.001),(.074,.0400,.0380,.004),(.045,.0465,.0440,.0165),(.018,.0525,.0495,.0275),(.001,.0560,.0525,.0345),(.0,.050,.047,.0345)]
        for y,rx,rz,dx in lv:
            for j in range(M):
                q=j/M*2*np.pi;c,s=np.cos(q),np.sin(q);xx=rx*np.sign(c)*abs(c)**(.95) if c>0 else rx*.86*np.sign(c)*abs(c)**.75;rows.append([x0+dx+xx,y,sd*z0+rz*s*(1-.10*(c>0)*c*c*(1 if hind else .3))])
                t=(.090-y)/.09;cc=np.array([.060,.046,.038])*(1+.9*t);C.append(cc);A.append(.45+.5*min(1,y/.05))
        for i in range(len(lv)-1):
            for j in range(M):a=o+i*M+j;b=o+i*M+(j+1)%M;FI+=[[a,b,a+M],[b,b+M,a+M]]
        P.append(np.array(rows))
P=np.concatenate(P);FI=np.array(FI);T=P[FI];N=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);n=np.zeros_like(P);[np.add.at(n,FI[:,i],N) for i in range(3)];n=nz(n)
if (n[:44,0]*(P[:44,0]-P[:44,0].mean())).sum()<0:FI=FI[:,::-1];n=-n
W=np.zeros((len(P),10));W[:,0]=1;pack('hoof',P,n,np.array(C),np.tile([0,-1.,0],(len(P),1)),W,FI,(np.array(A),np.zeros(len(P))))
# --- mata ---
P=[];N=[];FI=[];C=[];th,ph=np.linspace(0,np.pi,25),np.linspace(0,2*np.pi,37)
for sd in(1,-1):
    o=sum(map(len,P));c=np.array(H(.163,-.0610,sd*.0800));d=nz(np.array([.30,.06,sd*1.0]));up=nz(np.array([HN[0],HN[1],0])-d*(HN[0]*d[0]+HN[1]*d[1]));rt=np.cross(up,d);R_=.0212
    for a in th:
        for b in ph:
            l=np.array([np.sin(a)*np.cos(b),np.sin(a)*np.sin(b),np.cos(a)]);q=rt*l[0]+up*l[1]+d*l[2];P.append((c+q*R_)[None]);N.append(q[None])
            r=np.hypot(l[0],l[1]) if l[2]>0 else 2;pu=np.hypot(l[0]/.42,l[1]/.24);iris=np.array([.055,.022,.008])*(1+.6*np.sin(b*23)*.3);C.append(np.array([.002,.002,.003]) if pu<1 else iris if r<.74 else np.array([.030,.018,.014]) if r<.86 else np.array([.16,.12,.10]))
    for i in range(24):
        for j in range(36):a=o+i*37+j;FI+=[[a,a+37,a+1],[a+1,a+37,a+38]]
P=np.concatenate(P);N=np.concatenate(N);FI=np.array(FI);t=P[FI[600]];
g=np.cross(t[1]-t[0],t[2]-t[0]);
W=np.zeros((len(P),10));W[:,3]=1;pack('eye',P,N,np.array(C),N*0+[0,1,0],W,FI,(np.ones(len(P)),np.zeros(len(P))))
# --- rambut ---
def tubes(strands,rad,cols,wf,sides=3):
    P=[];N=[];C=[];W=[];FI=[];FL=[];A=[];o=0
    for s,r0,c in zip(strands,rad,cols):
        k=len(s);T=nz(np.gradient(s,axis=0));a=nz(np.cross(T,np.array([.3,.2,1.])));b=np.cross(T,a);t=np.linspace(0,1,k);r=r0*np.where(t<.7,1,1-(t-.7)/.3*.85)
        for j in range(sides):
            q=j/sides*2*np.pi;d=a*np.cos(q)+b*np.sin(q);P.append(s+d*r[:,None]);N.append(d);C.append(np.tile(c,(k,1))*(.75+.45*t[:,None]));FL.append(T);A.append(.45+.55*ss(0,.35,t))
        for j in range(sides):
            for i in range(k-1):p=o+j*k+i;q=o+((j+1)%sides)*k+i;FI+=[[p,q,p+1],[q,q+1,p+1]]
        o+=sides*k;W.append(np.tile(wf(s),(sides,1)))
    return map(np.concatenate,(P,N,C,FL,W)),np.array(FI),np.concatenate(A)
def fall(root,d0,L,k,side,gap,stiff=.55,wave=0,phase=0,surf=True):
    p=[root];d=nz(np.array(d0,float));st=L/(k-1)
    for i in range(k-1):
        g=np.array([-.10,-1.,side*.10]);d=nz(d*stiff+g*(1-stiff));q=p[-1]+d*st
        if wave:q=q+np.array([np.sin(i*.9+phase),0,np.cos(i*.7+phase)])*wave*st
        if surf:
            for _ in range(3):
                e=S(q[None])[0]
                if e<gap:q=q+grad(q[None])[0]*(gap-e)
        p.append(q)
    return np.array(p)
def top(x,z=0): # puncak permukaan di (x,z)
    ys=np.arange(1.76,.9,-.002);q=np.stack([np.full_like(ys,x),ys,np.full_like(ys,z)],1);i=np.argmax(S(q)<0);return np.array([x,ys[i],z])
st=[];rd=[];cl=[];black=np.array([.0105,.0075,.0065])
ncl=150
for i in range(ncl):
    u=(i+.5)/ncl;x=.300+(.800-.300)*u;Lc=np.interp(u,[0,.12,.5,.9,1],[.09,.15,.205,.19,.16])*rng.uniform(.72,1.16);ph=rng.uniform(0,6);cz=rng.uniform(-.004,.006);dirx=rng.uniform(-.55,.22)
    tip=None
    for j in range(16):
        r=top(x+rng.normal(0,.0035),cz+rng.normal(0,.004))-np.array([0,.003,0]);s=fall(r,[dirx+rng.normal(0,.1),.55+rng.normal(0,.1),-.75+rng.normal(0,.12)],Lc*rng.uniform(.8,1.05),11,-1,.0045+.012*rng.random(),.60,.10,ph)
        if tip is None:tip=s
        kk=np.linspace(0,1,11)[:,None]**1.5*.62;s=s*(1-kk)+(tip+(s-s.mean(0)-(tip-tip.mean(0)))*.35)*kk
        st.append(s);rd.append(rng.uniform(.0007,.0013));cl.append(black*rng.uniform(.8,2.0)+np.array([.010,.004,.001])*rng.random()**3)
for j in range(150): # jambul dahi
    r=np.array(H(rng.uniform(.0,.030),.004,rng.normal(0,.013)));r=top(r[0],r[2])-np.array([0,.003,0]);p=[r];d=nz(np.array([.9,.35,rng.normal(0,.22)]));L=rng.uniform(.10,.17)
    for i in range(9):
        d=nz(d*.6+np.array([HX[0],HX[1],rng.normal(0,.05)])*.4);q=p[-1]+d*L/9;e=S(q[None])[0];g=.004+.008*(j/150)
        if e<g:q=q+grad(q[None])[0]*(g-e)
        p.append(q)
    st.append(np.array(p));rd.append(.0012);cl.append(black*rng.uniform(.8,2.2))
(a,FI,A)=tubes(st,rd,cl,weights);a=list(a);pack('mane',*a,FI,(A,np.full(len(A),.4)));print('surai',len(st),len(FI))
st=[];rd=[];cl=[]
for i in range(96):
    u=i/95;a0=rng.uniform(0,2*np.pi);dk=rng.random();c0=np.array([-.705-.050*dk,1.150-.17*dk,0])+np.array([-.022*abs(np.cos(a0)),0,.024*np.sin(a0)]);ph=rng.uniform(0,6);L=rng.uniform(.62,.80)*(1-.10*dk);tp=np.array([-.80+rng.normal(0,.030),0,rng.normal(0,.045)])
    for j in range(13):
        r=c0+rng.normal(0,.004,3);k=14;t=np.linspace(0,1,k);yb=max(.20,r[1]-L*rng.uniform(.88,1.04));y=r[1]+(yb-r[1])*t**.92+.018*np.sin(t*3.1)*(1-t);x=r[0]+(tp[0]-r[0])*ss(0,.65,t)-.045*np.sin(t*np.pi)**1.2+.010*np.sin(t*6+ph)*t+rng.normal(0,.007)*t;z=r[2]+(tp[2]-r[2])*t**1.2+.016*np.sin(np.pi*t)*np.sin(a0)*1.6+.010*np.sin(t*5+ph*1.3)*t+rng.normal(0,.007)*t
        st.append(np.stack([x,y,z],1));rd.append(rng.uniform(.0011,.0019));cl.append(black*rng.uniform(.8,2.0)+np.array([.012,.005,.001])*rng.random()**3)
def wt(p):
    y=p[:,1];W=np.zeros((len(p),10));a=ss(1.17,1.05,y);b=ss(1.0,.72,y);c=ss(.78,.42,y);W[:,8]=c;W[:,7]=b*(1-c);W[:,6]=a*(1-b)*(1-c);W[:,0]=(1-W.sum(1)).clip(0);return W
(a,FI,A)=tubes(st,rd,cl,wt);a=list(a);pack('tail',*a,FI,(A*.85+.15,np.full(len(A),.4)));print('ekor',len(st),len(FI))
st=[];rd=[];cl=[]
for sd in(1,-1): # bulu mata + rambut kaki belakang fetlock
    for j in range(26):
        u=j/25;b=np.array(H(.138+u*.050,-.0465-.018*abs(u-.5)**1.3*2,sd*(.0960-.008*abs(u-.35))));d=nz(np.array([.25,-.25,sd*1.])+rng.normal(0,.08,3));st.append(np.stack([b+d*t*.011+np.array([0,-.006*t*t,0]) for t in np.linspace(0,1,5)]));rd.append(.00045);cl.append(black)
nl=len(st)
for x0,z0 in((.383,.127),(-.628,.128)):
    for sd in(1,-1):
        for j in range(60):
            b=np.array([x0+rng.uniform(0,.012),rng.uniform(.140,.180),sd*z0+rng.normal(0,.010)]);d=nz(np.array([-.55,-.9,rng.normal(0,.15)]));L=rng.uniform(.022,.040);st.append(np.stack([b+d*t*L+np.array([.010*t*t,-.006*t*t,0]) for t in np.linspace(0,1,5)]));rd.append(.0009);cl.append(black*1.3)
def wl(p):W=np.zeros((len(p),10));W[:,3 if p[0,1]>1 else 0]=1;return W
(a,FI,A)=tubes(st,rd,cl,wl);a=list(a);pack('lash',*a,FI,(A,np.zeros(len(A))))
# --- biner ---
import struct
meta={'bones':[{'name':b,'pos':[float(q) for q in p],'parent':pa} for b,p,pa in zip(BN,BP,BPAR)],'parts':{}};buf=b''
def add(arr,ty):
    global buf;b=arr.astype(ty).tobytes();o=len(buf);buf+=b+b'\0'*((4-len(b)%4)%4);return [o,int(arr.size)]
for k,d in out.items():
    m={'n':len(d['position'])};m['position']=add(d['position'].ravel(),'<f4')
    for q in('normal','flow'):m[q]=add(np.clip(np.round(d[q].ravel()*127),-127,127),'i1')
    m['color']=add(np.clip(np.round(np.sqrt(np.clip(d['color'],0,1)).ravel()*65535),0,65535),'<u2');m['ao']=add(np.round(np.clip(d['ao'],0,1)*255),'u1');m['thin']=add(np.round(np.clip(d['thin'],0,1)*255),'u1')
    m['skinIndex']=add(d['skinIndex'].ravel(),'u1');q_=np.round(d['skinWeight']*255);q_[:,0]+=255-q_.sum(1);m['skinWeight']=add(q_.ravel(),'u1');m['index']=add(d['index'].ravel(),'<u4');meta['parts'][k]=m
open(OUT_+'/horse.bin','wb').write(buf);json.dump(meta,open(OUT_+'/horse.json','w'));print(round(len(buf)/1e6,1),'MB')
# bidang jarak kasar untuk pemeriksa tabrakan (2 cm)
g=.02;st_=max(1,int(round(g/h)));C_=np.clip(F[::st_,::st_,::st_],-.12,.12);np.round(C_/.12*127).astype('i1').tofile(OUT_+'/horse_sdf.bin');json.dump({'org':[float(q) for q in org],'h':h*st_,'n':list(C_.shape),'max':.12},open(OUT_+'/horse_sdf.json','w'));print('sdf',C_.shape)
