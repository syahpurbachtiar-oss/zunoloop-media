# penampang tengah kepala anjing (bidang z=0): warna + relief, dari bentuk pahatan yang sama
import numpy as np, json, os
from scipy.ndimage import gaussian_filter as gf, map_coordinates, binary_dilation, distance_transform_edt as edt
from scipy.interpolate import PchipInterpolator as PI_
from PIL import Image
import dog as Q
from dog import H,HX,HN,PO
v,f,n,F,org=Q.build(.0019)
px=.00016;S0,S1,N0,N1=-.170,.262,-.260,.040;ns=int((S1-S0)/px);nn=int((N1-N0)/px);s=S0+(np.arange(ns)+.5)*px;t=N1-(np.arange(nn)+.5)*px
S,T=np.meshgrid(s,t);X=PO[0]+HX[0]*S+HN[0]*T;Y=PO[1]+HX[1]*S+HN[1]*T;h=.0019;iz=(0-org[2])/h
sd=map_coordinates(F[:,:,int(round(iz))],[(X-org[0])/h,(Y-org[1])/h],order=1,mode='nearest')*1.0
ins=sd<0;d=edt(ins)*px # jarak ke kulit
c=lambda q:np.array([int(q[i:i+2],16)/255 for i in(0,2,4)])
rng=np.random.default_rng(4)
def ns2(sc,seed):
    r=np.random.default_rng(seed);g=r.random((int(nn*px/sc)+6,int(ns*px/sc)+6));return map_coordinates(g,[(N1-T)/sc+1,(S-S0)/sc+1],order=3)
n1=ns2(.0040,1);n2=ns2(.0014,2);n3=ns2(.012,3)
img=np.ones((nn,ns,3))*c('b0584c');hgt=np.zeros((nn,ns));ss=lambda a,b,x:(lambda k:k*k*(3-2*k))(np.clip((x-a)/(b-a),0,1))
def put(m,col,hh=None):
    global img,hgt
    m=np.clip(m,0,1);img=img*(1-m[...,None])+np.asarray(col)*m[...,None]
    if hh is not None:hgt=hgt*(1-m)+hh*m
# otot: serat miring
fib=.5+.5*np.sin((S*.55+T*.9)/.0011+n1*7);put(np.ones_like(S),c('a34d44'));img*=(.82+.20*fib+.18*(n1-.5))[...,None]
def curve(P):P=np.array(P);return PI_(P[:,0],P[:,1])
def band(lo,hi,x0,x1,e=.0008):  # daerah di antara dua kurva
    x=np.clip(S,x0,x1);return ss(0,e,T-lo(x))*ss(0,e,hi(x)-T)*ss(x0-e,x0+e,S)*ss(x1+e,x1-e,S)
roof=curve([(.098,-.0060),(.115,-.0130),(.130,-.0215),(.150,-.0275),(.175,-.0295),(.205,-.0305),(.232,-.0300),(.250,-.0305)])
floor_=curve([(.098,-.0400),(.112,-.0465),(.150,-.0480),(.158,-.0530),(.175,-.0555),(.205,-.0545),(.232,-.0480),(.250,-.0385)])
bone=c('e9dcc0');marrow=c('c98a6e');spg=.5+.5*np.sin(n2*22)
def tulang(m,mm=None):
    put(m,bone);
    if mm is not None:put(mm*(.55+.45*ss(.35,.6,n2)),marrow)
# tengkorak + tulang hidung
sk=curve([(-.020,-.022),(-.005,-.0085),(.020,.0035),(.050,.0075),(.080,.0080),(.100,.0035),(.115,-.0060),(.130,-.0150),(.150,-.0225),(.175,-.0255),(.205,-.0265),(.228,-.0268)])
tulang(band(lambda x:sk(x)-.0052,sk,-.020,.228),band(lambda x:sk(x)-.0038,lambda x:sk(x)-.0014,-.015,.215))
# sinus dahi
fsm=ss(1.05,.95,np.hypot((S-.1010)/.0150,(T+.0035-(S-.101)*-.55)/.0042));put(ss(1.35,1.2,np.hypot((S-.1010)/.0150,(T+.0035-(S-.101)*-.55)/.0042)),bone);put(fsm,c('5a2a26'),-.0050)
# rongga otak + otak
bx,by=.045,-.0205;eb=np.hypot((S-bx)/.0520,(T-by)/.0255);put(ss(1.10,1.05,eb),bone);put(ss(1.0,.97,eb),c('7a3030'),-.002)
ng=ns2(.0085,7);gy=np.sin((ng*1.5+.35*n1+np.hypot((S-bx)*.8,(T-by)*1.5)/.0165)*6.283);brain=ss(.955,.93,eb);put(brain,c('e6b3a4'),.0018*np.abs(gy)**.6-.0006);img*=(1-brain[...,None]*(.46*np.exp(-(gy/.20)**2)+.10*(1-np.abs(gy)))[...,None]*np.array([.75,1,1]))
cb=np.hypot((S+.0015)/.0150,(T+.0310)/.0130);put(ss(1.03,.99,cb),c('7a3030'),-.001);cbm=ss(.97,.93,cb);tr=np.sin(np.arctan2(T+.031,S+.0015)*13+n1*2);put(cbm,c('dda08f'),.0012*np.abs(tr));img*=(1-.35*cbm*np.exp(-(tr/.3)**2))[...,None]
put(ss(1,.9,np.hypot((S-.012-(T+.05)*-.5)/.0100,(T+.050)/.0170)),c('ecc9b2'),.0006) # batang otak
# gumpalan penciuman (bulbus) di depan otak
ob=np.hypot((S-.0930)/.0072,(T+.0235)/.0095);put(ss(1.05,.95,ob),c('f0c79a'),.0022*np.sqrt(np.clip(1-ob**2,0,1)))
# rongga hidung
cav=band(floor_,roof,.100,.2495,.0010);put(band(lambda x:floor_(x)-.0015,lambda x:roof(x)+.0014,.099,.2495),c('c9645c'));put(cav,c('4a1518'),-.0085)
rec=ss(.168,.150,S)*cav                # ruang bau
put(rec*.85,c('7a3a2c'),-.0068)
# konka depan (maxilloturbinate): lamela memanjang
lam=np.sin((T-(-.0425)+.0016*np.sin(S/.0075)+.0018*(n1-.5))/.00145*1.0+np.sin(S/.012)*.8);mx=cav*ss(.160,.170,S)*ss(.224,.214,S)*ss(roof(np.clip(S,.1,.249))-.0045,roof(np.clip(S,.1,.249))-.0062,T)*ss(.0,.0022,T-floor_(np.clip(S,.1,.249))-.0014)
put(mx*ss(-.25,.35,lam),c('dd7d74'),-.0022+.0014*np.clip(lam,0,1))
# konka penciuman (ethmoturbinate): gulungan
E_=np.zeros_like(S);EH=np.zeros_like(S)
for (a,b,r,k,q,el) in((.1430,-.0425,.0052,1,.4,2.5),(.1405,-.0325,.0050,-1,1.,2.4),(.1250,-.0405,.0052,1,2.2,2.2),(.1255,-.0245,.0058,-1,.2,2.0),(.1130,-.0320,.0056,1,3.,1.9),(.1120,-.0190,.0052,-1,1.6,1.8),(.1060,-.0400,.0040,1,.7,1.6),(.1350,-.0375,.0028,-1,.6,3.),(.1180,-.0365,.0026,1,.9,3.),(.1210,-.0290,.0026,-1,.1,2.6)):
    uu=(S-a)*.94-(T-b)*.33;vv=(S-a)*.33+(T-b)*.94;uu=uu/el+.0006*(n1-.5);rr=np.hypot(uu,vv);an=np.arctan2(vv,uu);sp=np.sin((rr/r*2.6-k*an/6.283+q)*6.283+.8*(n1-.5));m=ss(1.02,.92,rr/r)*ss(-.35,.25,sp);kk=m>E_;E_=np.maximum(E_,m);EH=np.where(kk,sp,EH)
put(rec*E_,c('e2a068'),-.0018+.0016*np.clip(EH,0,1))
# lamina transversa (sekat tulang di bawah ruang bau) + langit-langit
tulang(band(lambda x:floor_(x)-.0022,lambda x:floor_(x)-.0003,.104,.153,.0004))
pal=curve([(.112,-.0605),(.150,-.0595),(.175,-.0590),(.205,-.0580),(.228,-.0535)]);tulang(band(lambda x:pal(x)-.0024,lambda x:pal(x)+.0012,.112,.228),band(lambda x:pal(x)-.0014,lambda x:pal(x)+.0004,.12,.222))
# saluran napas belakang -> tenggorokan
np_t=curve([(-.170,-.1900),(-.110,-.1320),(-.075,-.1010),(-.040,-.0880),(-.005,-.0755),(.030,-.0665),(.070,-.0585),(.110,-.0500),(.150,-.0490),(.160,-.0490)]);np_b=curve([(-.170,-.2200),(-.110,-.1580),(-.075,-.1260),(-.040,-.1080),(-.005,-.0900),(.030,-.0775),(.070,-.0680),(.110,-.0588),(.150,-.0572),(.160,-.0560)])
put(band(lambda x:np_b(x)-.0014,lambda x:np_t(x)+.0014,-.170,.160),c('d98a80'));nph=band(np_b,np_t,-.170,.163);put(nph,c('4a1518'),-.0075)
# mulut + lidah + rahang bawah
mo=curve([(.030,-.0830),(.060,-.0720),(.100,-.0650),(.150,-.0635),(.200,-.0625),(.232,-.0590)]);mb=curve([(.030,-.0850),(.060,-.0770),(.100,-.0700),(.150,-.0700),(.200,-.0710),(.232,-.0720)]);put(band(mb,mo,.045,.236),c('3c1214'),-.0070)
tt=curve([(.030,-.0860),(.060,-.0755),(.100,-.0672),(.150,-.0662),(.195,-.0668),(.2130,-.0705)]);tb=curve([(.030,-.0990),(.060,-.0960),(.100,-.0890),(.150,-.0835),(.195,-.0785),(.2130,-.0735)]);tg=band(tb,tt,.032,.213,.0010);put(tg,c('cf6a6c'),.0006);img*=(1+tg*.10*np.sin(S/.0010+n1*5))[...,None]
jaw=ss(1.04,.96,np.hypot((S-.2060-(T+.0840)*-.6)/.0145,(T+.0840)/.0062));tulang(jaw,ss(.8,.6,np.hypot((S-.206-(T+.084)*-.6)/.0145,(T+.084)/.0062)))
for a,b,l,w,up in((.2240,-.0600,.0085,.0028,-1),(.2235,-.0755,-.0075,.0026,1)): # gigi seri
    y=(T-b)/(-l);put(ss(0,.06,y)*ss(1,.94,y)*ss(w,w*.72,np.abs(S-a)/(1.05-.65*np.clip(y,0,1))),c('f4efe0'),.0015)
# ruas leher
for i in range(7):
    a=-.030-i*.0225;b=-.052-i*.0185;an=.72;u=(S-a)*np.cos(an)+(T-b)*np.sin(an);w=-(S-a)*np.sin(an)+(T-b)*np.cos(an);q=(np.abs(u)/.0098)**4+(np.abs(w)/.0088)**4;tulang(ss(1.05,.95,q),ss(.75,.6,q))
# jaringan bawah kulit, kulit, bulu
put(ss(.0052,.0038,d),c('d99a80'));put(ss(.0030,.0022,d),c('e6c3a6'));put(ss(.0013,.0009,d),c('6b4327'))
nose=ss(.2300,.2330,S)*ss(-.055,-.050,T);put(nose*ss(.0065,.0048,d),c('231818'));put(nose*ss(.0050,.0062,d)*(1-cav),c('8a5a55'))
# lubang hidung menembus ke luar
nos=band(lambda x:-.0385-0*x,lambda x:-.0305+0*x,.236,.2620,.0010);put(nos,c('2a0f10'),-.0080)
img*=(.92+.16*n2*.6+.10*(n3-.5))[...,None];hgt=gf(hgt,1.6)+(gf(n2,1.0)-.5)*.0004
img[~ins]=c('5a3820');img=np.clip(img,0,1);A=(ins|(nos>.5));out=(img*255).astype(np.uint8)
B=binary_dilation(ins,iterations=3);Image.fromarray(np.dstack([out,(B*255).astype(np.uint8)])).save('/tmp/potong.png')
OUT=os.environ.get('OUT','.');Image.fromarray(out).save(OUT+'/potong.jpg',quality=93)
st=6;hh=hgt[::st,::st];ii=binary_dilation(ins,iterations=22)[::st,::st];hh=np.where(ins[::st,::st],hh,-.0004);q=(np.clip(hh/.010,-1,1)*127).astype(np.int8);q[~ii]=-128
open(OUT+'/potong.bin','wb').write(q.tobytes());json.dump(dict(n=[int(q.shape[1]),int(q.shape[0])],S0=S0,N1=N1,h=px*st,w=ns,t=nn,px=px,max=.010),open(OUT+'/potong.json','w'));print(q.shape,out.shape)

al=np.clip(.5-(gf(sd,2.0)-.0007)/.0007,0,1);al=np.maximum(al,nos);Image.fromarray((al*255).astype(np.uint8)).resize((ns//2,nn//2),Image.LANCZOS).save(OUT+'/potong_a.jpg',quality=92)
