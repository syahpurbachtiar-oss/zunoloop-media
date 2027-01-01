from scipy.interpolate import PchipInterpolator
import numpy as np, json, sys, os
OUT_=os.environ.get('OUT','.')
from scipy.ndimage import map_coordinates
import fast_simplification as fs
import dog as Q
from dog import H,HX,HN,PO,an,CLAW
rng=np.random.default_rng(7);ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1));nz=lambda v:v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-12)
h=float(os.environ.get("HH",".0019"));v,f,_,F,org=Q.build(h);print('penuh',len(v))
def S(p,o=1):return map_coordinates(F,((p-org)/h).T,order=o,mode='nearest')
def grad(p,e=.004):return nz(np.stack([S(p+np.eye(3)[i]*e)-S(p-np.eye(3)[i]*e) for i in range(3)],1))
def ao(p,n,R=.17,nd=40):
    i=np.arange(nd)+.5;ph=np.arccos(1-i/nd);th=np.pi*(1+5**.5)*i;D=np.stack([np.cos(th)*np.sin(ph),np.sin(th)*np.sin(ph),np.cos(ph)],1);occ=np.zeros(len(p));W=0
    a=np.where(np.abs(n[:,1:2])<.9,[[0,1.,0]],[[1.,0,0]]);t=nz(np.cross(a,n));b=np.cross(n,t)
    for d in D:
        w=d[2];dr=t*d[0]+b*d[1]+n*d[2];hit=np.ones(len(p));
        for s in (.004,.009,.018,.03,.05,.08,.12,R):hit=np.minimum(hit,np.clip(S(p+n*.0016+dr*s)/(.35*s)+.35,0,1))
        gy=np.clip((p[:,1]+dr[:,1]*.25)/.06+.5,.25,1)*.35+.65 # pantulan/okulasi tanah
        occ+=w*hit*gy;W+=w
    return occ/W
HC=np.array(Q.H(.16,-.045,0));R0=np.array([0,.13,.20,2.]);R1=np.array([0,.13*2.7,.13*2.7+.07*1.6,.13*2.7+.07*1.6+1.80])
def warp(p,A,B):d=p-HC;r=np.linalg.norm(d,axis=1,keepdims=True);return HC+d*np.interp(r,A,B)/np.maximum(r,1e-9)
def deco(v,f,target,w=None):
    vv,ff=fs.simplify(warp(v,R0,R1).astype(np.float32),f.astype(np.int32),target_count=target,agg=2);vv=warp(vv.astype(float),R1,R0)
    for _ in range(3):vv=vv-S(vv)[:,None]*grad(vv,.002)*.8   # tempel balik ke permukaan asli
    g=np.cross(vv[ff[:,1]]-vv[ff[:,0]],vv[ff[:,2]]-vv[ff[:,0]]);return vv,(ff[:,::-1] if (g*grad(vv[ff].mean(1))).sum()<0 else ff)
    vv,ff=fs.simplify(v.astype(np.float32),f.astype(np.int32),target_count=target,agg=3);vv=vv.astype(float);g=np.cross(vv[ff[:,1]]-vv[ff[:,0]],vv[ff[:,2]]-vv[ff[:,0]]);return vv,(ff[:,::-1] if (g*grad(vv[ff].mean(1))).sum()<0 else ff)

def loc(p):
    x,y,z=p.T;return (x-PO[0])*HX[0]+(y-PO[1])*HX[1],(x-PO[0])*HN[0]+(y-PO[1])*HN[1],np.abs(z)
def kepala(p):
    x,y,z=p.T;return ss(.285,.345,x*.9+(y-.66)*.3+.03)*ss(.565,.62,y)
def nosem(p):  # cermin hidung
    s,n,z=loc(p);return ss(.2215,.2265,s+np.maximum(0,z-.012)*.1)*ss(-.0500,-.0460,n)*ss(0,-.0025,z-.0245+.011*ss(-.036,-.047,n))
def nosew(p):s,n,z=loc(p);return ss(.2185,.2215,s+np.maximum(0,z-.012)*.1)*ss(-.0525,-.0490,n)*ss(0,-.0025,z-.0265+.011*ss(-.036,-.047,n))
def coat(p,n):
    x,y,z=p.T;c=lambda s:np.array([int(s[i:i+2],16)/255 for i in(0,2,4)])**2.2
    mix=lambda A,B,w:A*(1-w[:,None])+B*w[:,None]
    nb=.5+.5*np.sin(x*31+z*17+1)*np.sin(y*27+x*9);base=np.tile(c('8c5f40'),(len(p),1))
    base=mix(base,c('70472e'),ss(.40,.56,y)*(.55+.25*nb)*(1-kepala(p)))         # punggung lebih tua
    base=mix(base,c('b08c66'),ss(.36,.27,y)*ss(.10,.02,np.abs(z))*.8)            # dada bawah & perut terang
    base=mix(base,c('ac8660'),ss(-.20,-.30,x)*ss(.46,.36,y)*ss(.05,.02,np.abs(z))*.8)
    base=mix(base,c('996843'),ss(.24,.10,y)*.6)                                   # kaki
    base=mix(base,c('b28d68'),ss(.05,.02,y)*.45)
    tl=ss(-.33,-.36,x);base=mix(base,c('a3754d'),tl*ss(.0,-.6,n[:,1])*.7)
    s,nn,az=loc(p);hd=kepala(p)
    base=mix(base,c('804b2b'),hd*ss(-.05,.0,nn)*.6);base=mix(base,c('a67b54'),hd*ss(.13,.17,s)*ss(-.03,-.06,nn)*.75);base=mix(base,c('a3754e'),hd*ss(-.085,-.105,nn)*.7)
    lip=np.exp(-((nn+.0935-.000*s)/.0045)**2)*ss(.09,.11,s)*ss(.252,.235,s)*ss(.0,.012,az+.004);base=mix(base,c('2a1712'),hd*np.clip(lip,0,1)*.8)
    e=np.hypot((s-.1195)*.92,(nn+.0185)*1.25);base=mix(base,c('140c0a'),hd*ss(.0165,.0125,e)*ss(.030,.036,az))
    base=mix(base,c('6b3a1d'),hd*ss(.026,.0165,e)*ss(.028,.036,az)*.55)
    base=mix(base,c('0c0909'),nosew(p));return base
def flow(p,n):
    x,y,z=p.T;d=np.tile([-1.,-.22,0],(len(p),1));L=lambda A,B,w:A*(1-w[:,None])+np.array(B)*w[:,None]
    d=L(d,[-.35,-1.,0],ss(.10,.22,x)*ss(.33,.45,y));d=L(d,[-.12,-1,0],ss(.33,.25,y));d=L(d,[-.35,-1,0],ss(-.18,-.27,x)*ss(.52,.44,y)*(x>-.33));d=L(d,[-.8,-.5,0],ss(-.335,-.36,x))
    s,nn,az=loc(p);d=L(d,[-HX[0],-HX[1],0],kepala(p));d=nz(d);return nz(d-n*(d*n).sum(1,keepdims=True))
def par(x,y):  # sumbu kaki depan / belakang pada tinggi y
    f=np.interp(y,[.02,.036,.095,.15,.2,.255,.3,.36,.45],[.19,.177,.158,.151,.146,.138,.13,.165,.165]);b=np.interp(y,[.02,.036,.09,.128,.16,.196,.24,.29,.35,.45],[-.275,-.284,-.30,-.306,-.303,-.272,-.225,-.20,-.21,-.235]);return f,b
BN=['root','neck1','neck2','head','earL','earR','tail1','tail2','tail3','rib'];EL=(*H(.030,-.004)[:2],.056)
BP=[[0,.45,0],[.17,.49,0],[.255,.60,0],[.325,.685,0],[*EL],[EL[0],EL[1],-EL[2]],[-.325,.485,0],[-.42,.44,0],[-.51,.387,0],[0,.42,0]];BPAR=[-1,0,1,2,3,3,0,6,7,0]
KK=[('fu',(.165,.470)),('fe',(.130,.305)),('fw',(.155,.115)),('fp',(.172,.048)),('hu',(-.235,.455)),('hk',(-.170,.300)),('hh',(-.310,.165)),('hp',(-.290,.048))]
for sd,nm in((1,'L'),(-1,'R')):
    for i,(k,(bx,by)) in enumerate(KK):BPAR.append(0 if i%4==0 else len(BN)-1);BN.append(k+nm);BP.append([bx,by,sd*.079])
NB=len(BN)
def leher(p):
    x,y,z=p.T;t=((x-.19)*.66+(y-.50)*.75)/.28;hd=kepala(p);n2=ss(.40,.85,t)*(1-hd);n1=np.clip(ss(-.05,.45,t)*(1-hd)-n2,0,1);return hd,n2,n1
def weights(p):
    x,y,z=p.T;W=np.zeros((len(p),NB));hd,n2,n1=leher(p);W[:,3]=hd;W[:,2]=n2;W[:,1]=n1;f,b=par(x,y)
    # ekor
    tl=ss(-.315,-.345,x+.0*y)*ss(.30,.33,y+(-.33-x)*.25);W[:,8]=tl*ss(-.475,-.545,x);W[:,7]=tl*ss(-.385,-.455,x)-W[:,8];W[:,6]=tl-W[:,7]-W[:,8]
    bebas=(1-W.sum(1)).clip(0)
    df=np.hypot(x-f,(np.abs(z)-.080)*1.0);db=np.hypot(x-b,(np.abs(z)-.077)*1.0)
    fm=ss(.090,.050,np.abs(x-f))*ss(.030,.062,np.abs(z))*ss(.480,.330,y);fm=np.where(y<.29,np.maximum(fm*ss(.24,.28,y),ss(.062,.042,df)),fm)
    hm=ss(-.085,-.175,x)*ss(.012,.055,np.abs(z))*ss(.520,.350,y);hm=np.where(y<.26,ss(-.05,-.10,x),hm)
    fm=np.where((y<.21)&(x>-.03),1,fm);fm=np.where(x<-.03,0,fm)*bebas;hm=np.where(x>-.05,0,hm)*bebas
    def rantai(m,lv,o):
        a=[m]+[m*ss(hi,lo,y) for hi,lo in lv]
        for i in range(4):
            v=(a[i]-(a[i+1] if i<3 else 0)).clip(0)
            for q,sd in((0,1),(8,-1)):W[:,o+i+q]+=np.where(z*sd>0,v,0)
    rantai(fm,[(.330,.280),(.132,.100),(.058,.040)],10);rantai(hm,[(.330,.262),(.185,.145),(.058,.040)],14)
    rib=np.exp(-((x-.02)/.13)**2)*ss(.25,.33,y)*ss(.55,.47,y)*.8;sisa=(1-W.sum(1)).clip(0);W[:,9]=rib*sisa;W[:,0]=sisa*(1-rib);return W
out={}
def pack(name,p,n,c,fl,W,fi,extra):
    k=np.argsort(-W,1)[:,:4];w=np.take_along_axis(W,k,1);w/=w.sum(1,keepdims=True)
    out[name]=dict(position=p,normal=n,color=c,flow=fl,ao=extra[0],thin=extra[1],skinIndex=k,skinWeight=w,index=fi)

def ear(sd):
    nu,nv=40,24;U=np.linspace(0,1,nu);V_=np.linspace(-1,1,nv);LR=[]
    dn=nz(np.array([-HN[0]*.96+HX[0]*.30,-HN[1]*.96+HX[1]*.30,0]));P=[];uk=[0,.10,.20,.32,.50,.70,.88,1]
    for u in U:
        w=np.interp(u,[0,.10,.25,.45,.62,.78,.89,.96,1],[.0190,.0240,.0300,.0335,.0325,.0265,.0180,.0100,.0040]);zz=PchipInterpolator(uk,[.030,.050,.0605,.0655,.0675,.0665,.0635,.0610])(u);nn=PchipInterpolator(uk,[.000,.0045,-.001,-.014,-.036,-.060,-.082,-.096])(u);ss_=PchipInterpolator(uk,[.026,.027,.028,.030,.034,.039,.043,.045])(u)
        for v in V_:
            P.append(H(ss_+v*w,nn+.004*v*(1-u)-.010*v*v*(u>.0)*max(0,u-.6),zz-(.0085*v*v+.0035*max(0,v)**2)*min(1,u*3)+.002*np.sin(v*3+1)*u))
    P=np.array(P)
    for _ in range(4):
        d=S(P);uu=np.repeat(U,nv);gap=.0040+.003*uu;k=(gap-d).clip(0)*ss(.14,.30,uu);P=P+grad(P,.002)*k[:,None]
    G_=P.reshape(nu,nv,3)
    from scipy.ndimage import gaussian_filter as gf
    G_=np.stack([gf(G_[...,i],(1.1,1.1),mode='nearest') for i in range(3)],-1)
    N=np.cross(np.gradient(G_,axis=0),np.gradient(G_,axis=1));N=nz(N);N*=np.sign(N[nu//2,nv//2,2])
    th=(.0019+.0016*(1-U[:,None,None])**2)*(1-.7*np.abs(V_)[None,:,None]**4)*(1-.6*U[:,None,None]**8);A=(G_+N*th).reshape(-1,3);Bk=(G_-N*th).reshape(-1,3);P=np.r_[A,Bk];fi=[]
    for lay in(0,1):
        for i in range(nu-1):
            for j in range(nv-1):
                a=lay*nu*nv+i*nv+j;q=[a,a+1,a+nv,a+1,a+nv+1,a+nv];q=q if lay else q[::-1];fi+=[q[:3],q[3:]]
    for i in range(nu-1):
        for j in(0,nv-1):
            a=i*nv+j;b=a+nu*nv;q=[[a,a+nv,b],[a+nv,b+nv,b]];fi+=q if j==0 else [t[::-1] for t in q]
    for j in range(nv-1):a=(nu-1)*nv+j;b=a+nu*nv;fi+=[[a,a+1,b],[a+1,b+1,b]]
    fi=np.array(fi);T=P[fi];g=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0])
    if (g[:200]*N.reshape(-1,3)[fi[:200,0]]).sum()<0:fi=fi[:,::-1];g=-g
    n=np.zeros_like(P);[np.add.at(n,fi[:,i],np.cross(P[fi][:,1]-P[fi][:,0],P[fi][:,2]-P[fi][:,0])) for i in range(3)];n=nz(n)
    if sd<0:P=P*[1,1,-1];n=n*[1,1,-1];fi=fi[:,::-1]
    return P,n,fi,np.r_[np.zeros(nu*nv),np.ones(nu*nv)],np.tile(np.repeat(U,nv),2),np.tile(dn,(len(P),1))
def build(tag,target):
    vv,ff=deco(v,f,target);n=grad(vv,.0022);a=ao(vv,n);C=coat(vv,n);fl=flow(vv,n);W=weights(vv);P,N,CC,FL,WW,FI,AO,TH=[vv],[n],[C],[fl],[W],[ff],[a],[np.zeros(len(vv))];off=len(vv)
    for sd in(1,-1):
        p,en,ef,inn,u,fw=ear(sd)
        c1=np.array([int(x,16)/255 for x in('70','40','24')])**2.2;c2=np.array([int(x,16)/255 for x in('b8','80','60')])**2.2;col=np.where(inn[:,None]>0,c2*(.6+.4*u[:,None]),c1*(1.12-.22*u[:,None]))
        w=np.zeros((len(p),NB));k=ss(0,.16,u);w[:,4 if sd>0 else 5]=k;w[:,3]=1-k
        P.append(p);N.append(en);CC.append(col);FL.append(fw);WW.append(w);FI.append(ef+off);AO.append(np.where(inn>0,.45+.3*u,.80+.2*u));TH.append(.35+.45*u);off+=len(p)
    P,N,CC,FL,WW,FI,AO,TH=map(np.concatenate,(P,N,CC,FL,WW,FI,AO,TH))
    # pisahkan cermin hidung supaya bahannya basah, bukan bulu
    nm=nosem(P)[FI].mean(1)>.55
    if tag=='':
        q=FI[nm];ix,inv=np.unique(q,return_inverse=True);pack('nose',P[ix],N[ix],np.tile([.012,.009,.009],(len(ix),1)),FL[ix],WW[ix],inv.reshape(-1,3),(AO[ix],TH[ix]))
        FI=FI[~nm]
    pack('coat'+tag,P,N,CC,FL,WW,FI,(AO,TH))
    print(tag,off,len(FI));return
    pack('coat'+tag,*map(np.concatenate,(P,N,CC,FL,WW,FI)),(np.concatenate(AO),np.concatenate(TH)))
    print(tag,off,sum(map(len,FI)))
build('',120000);build('_lo',18000)
# --- cakar ---
P=[];N=[];FI=[]
for (cx,cy,cz,sc) in CLAW:
    for sd in(1,-1):
        o=sum(map(len,P));K,M=9,12;pts=[]
        for i in range(K):
            t=i/(K-1);c=np.array([cx-.004+.0135*sc*t,cy+.0035-.0085*t*t-.001*t,cz*sd]);r=.0036*sc*(1-t**1.6)*1.0+.0002
            for j in range(M):q=j/M*2*np.pi;pts.append(c+np.array([.35*r*np.sin(q),r*np.sin(q)*1.25,r*np.cos(q)*.8]))
        for i in range(K-1):
            for j in range(M):a_=o+i*M+j;b_=o+i*M+(j+1)%M;FI+=[[a_,b_,a_+M],[b_,b_+M,a_+M]]
        P.append(np.array(pts))
P=np.concatenate(P);P[:,1]=P[:,1].clip(.0004);FI=np.array(FI);T=P[FI];g=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);n=np.zeros_like(P);[np.add.at(n,FI[:,i],g) for i in range(3)];n=nz(n)
if ((P[12:24]-P[12:24].mean(0))*n[12:24]).sum()<0:FI=FI[:,::-1];n=-n
W=np.zeros((len(P),NB))
for i,p in enumerate(P):W[i,(13 if p[0]>0 else 17)+(0 if p[2]>0 else 8)]=1
pack('claw',P,n,np.tile([.020,.014,.011],(len(P),1)),np.tile([1.,0,0],(len(P),1)),W,FI,(np.full(len(P),.8),np.zeros(len(P))))
# --- mata ---
P=[];N=[];FI=[];C=[];th,ph=np.linspace(0,np.pi,25),np.linspace(0,2*np.pi,37)
for sd in(1,-1):
    o=sum(map(len,P));c=np.array(H(.1155,-.0183,sd*.0372));d=nz(np.array([.70,.05,sd*.72]));up=nz(np.array([HN[0],HN[1],0])-d*(HN[0]*d[0]+HN[1]*d[1]));rt=np.cross(up,d);R_=.0134
    for a in th:
        for b in ph:
            l=np.array([np.sin(a)*np.cos(b),np.sin(a)*np.sin(b),np.cos(a)]);q=rt*l[0]+up*l[1]+d*l[2];P.append((c+q*R_)[None]);N.append(q[None])
            r=np.hypot(l[0],l[1]) if l[2]>0 else 2;pu=np.hypot(l[0]/.34,l[1]/.34);iris=np.array([.105,.045,.014])*(1+.6*np.sin(b*23)*.3);C.append(np.array([.002,.002,.003]) if pu<1 else iris if r<.80 else np.array([.030,.018,.014]) if r<.90 else np.array([.16,.12,.10]))
    for i in range(24):
        for j in range(36):a=o+i*37+j;FI+=[[a,a+37,a+1],[a+1,a+37,a+38]]
P=np.concatenate(P);N=np.concatenate(N);FI=np.array(FI);t=P[FI[600]];
g=np.cross(t[1]-t[0],t[2]-t[0]);
W=np.zeros((len(P),NB));W[:,3]=1;pack('eye',P,N,np.array(C),N*0+[0,1,0],W,FI,(np.ones(len(P)),np.zeros(len(P))))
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
for sd in(1,-1):
    for j in range(13):
        s0=rng.uniform(.165,.212);n0=rng.uniform(-.084,-.055);b=np.array(H(s0,n0,sd*.030));
        for _ in range(4):b=b-S(b[None])[0]*grad(b[None])[0]
        d=nz(np.array([.10,-.25+rng.normal(0,.15),sd*1.]));L=rng.uniform(.025,.048);st.append(np.stack([b+d*t*L+np.array([-.010*t*t,-.008*t*t,0]) for t in np.linspace(0,1,7)]));rd.append(.00028);cl.append(black*2.2)
    for j in range(22):
        u=j/21;b=np.array(H(.107+u*.024,-.0085-.010*abs(u-.45)**1.5*2.2,sd*(.0475-.010*u)));d=nz(np.array([.45,-.1,sd*1.])+rng.normal(0,.08,3));st.append(np.stack([b+d*t*.0055+np.array([0,-.002*t*t,0]) for t in np.linspace(0,1,4)]));rd.append(.00022);cl.append(black)
def wl(p):W=np.zeros((len(p),NB));W[:,3]=1;return W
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
open(OUT_+'/dog.bin','wb').write(buf);json.dump(meta,open(OUT_+'/dog.json','w'));print(round(len(buf)/1e6,1),'MB')
# bidang jarak kasar untuk pemeriksa tabrakan (2 cm)
g=.0095;st_=max(1,int(round(g/h)));C_=np.clip(F[::st_,::st_,::st_],-.06,.06);np.round(C_/.06*127).astype('i1').tofile(OUT_+'/dog_sdf.bin');json.dump({'org':[float(q) for q in org],'h':h*st_,'n':list(C_.shape),'max':.06},open(OUT_+'/dog_sdf.json','w'));print('sdf',C_.shape)
