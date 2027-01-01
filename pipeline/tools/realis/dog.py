import numpy as np, ctypes, sys
from scipy.interpolate import PchipInterpolator, CubicSpline
from scipy.ndimage import gaussian_filter
from skimage.measure import marching_cubes
lib=ctypes.CDLL(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'sdf.so'))
class Op(ctypes.Structure): _fields_=[('type',ctypes.c_int),('mode',ctypes.c_int),('n',ctypes.c_int),('off',ctypes.c_int),('k',ctypes.c_float),('lo',ctypes.c_float*3),('hi',ctypes.c_float*3)]
OPS=[];DATA=[]
def rot(ax,ay,az):
    cx,sx,cy,sy,cz,sz=np.cos(ax),np.sin(ax),np.cos(ay),np.sin(ay),np.cos(az),np.sin(az)
    return np.array([[cz,-sz,0],[sz,cz,0],[0,0,1]])@np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]])@np.array([[1,0,0],[0,cx,-sx],[0,sx,cx]])
def E(c,r,k=.04,rz=0,rx=0,ry=0,cut=0,both=True):
    for s in ([1,-1] if both and abs(c[2])>1e-6 else [1]):
        R=rot(rx*s,ry*s,rz).T;o=Op(0,cut,0,len(DATA),k);m=max(r)*1.02
        for i in range(3):o.lo[i]=[c[0],c[1],c[2]*s][i]-m;o.hi[i]=[c[0],c[1],c[2]*s][i]+m
        DATA.extend([c[0],c[1],c[2]*s,*r,*R.flatten()]);OPS.append(o)
def G(st,k=.04,cut=0,lat=(0,0,1),n=7,both=True):
    S=np.array([list(s)+[0]*(6-len(s)) for s in st],float)
    t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(S[:,:3],axis=0),axis=1))];tt=np.concatenate([np.linspace(t[i],t[i+1],n,endpoint=False) for i in range(len(t)-1)]+[[t[-1]]])
    P=np.zeros((len(tt),6))
    for c in range(6):P[:,c]=(CubicSpline(t,S[:,c]) if c<3 and len(t)>2 else PchipInterpolator(t,S[:,c]) if len(t)>2 else (lambda q,c=c:np.interp(q,t,S[:,c])))(tt)
    for s in ([1,-1] if both and np.abs(S[:,2]).max()>1e-6 else [1]):
        Q=P.copy();Q[:,2]*=s;o=Op(1,cut,len(Q),len(DATA),k);m=np.maximum(Q[:,3],Q[:,4])*1.35
        for i in range(3):o.lo[i]=(Q[:,i]-m).min();o.hi[i]=(Q[:,i]+m).max()
        DATA.extend([*lat]);DATA.extend(Q.flatten());OPS.append(o)
def prof(rows):  # x, atas, bawah, setengah-lebar, egg
    return [(x,(a+b)/2,0,(a-b)/2,w,e) for x,a,b,w,e in rows]

# LABRADOR betina: pundak 0,56 m, menghadap +x, kaki y=0
# ---------- batang tubuh ----------
G(prof([(-.338,.468,.405,.028,0),(-.315,.507,.365,.062,0),(-.255,.546,.345,.088,.05),(-.175,.556,.350,.092,.05),(-.09,.550,.335,.095,.05),(-.02,.547,.303,.104,.08),(.05,.551,.272,.112,.12),(.115,.562,.256,.110,.18),(.170,.560,.258,.098,.22),(.222,.520,.290,.082,.15),(.258,.465,.330,.058,.05),(.281,.420,.368,.030,0)]),k=.02)
# leher (kuat, sedikit melengkung)
G([(.125,.462,0,.106,.082,.2),(.192,.522,0,.097,.075,.2),(.250,.584,0,.095,.076,.15),(.298,.640,0,.085,.069,.1),(.332,.682,0,.070,.061,.05)],k=.035)
G([(.262,.545,.030,.018,.018),(.235,.485,.045,.022,.020),(.215,.430,.055,.022,.018)],k=.03)   # otot leher samping
# ---------- bahu & dada ----------
G([(.110,.540,.050,.030,.020),(.160,.470,.076,.048,.026),(.214,.392,.082,.040,.030)],k=.045)
E((.120,.372,.086),(.060,.052,.028),k=.035,rz=.5)       # trisep
E((.232,.385,.036),(.030,.052,.036),k=.045);G([(.292,.590,0,.040,.040),(.268,.510,0,.050,.052),(.240,.440,0,.055,.060)],k=.05)             # dada depan
E((.075,.330,.060),(.085,.045,.040),k=.035)             # rusuk bawah
# ---------- pinggul & paha ----------
E((-.245,.475,.058),(.085,.075,.045),k=.035,rz=-.3)
G([(-.215,.450,.066,.072,.034),(-.185,.375,.078,.062,.034),(-.165,.305,.080,.042,.028)],k=.035)
G([(-.300,.440,.055,.046,.030),(-.285,.365,.068,.044,.028),(-.262,.300,.074,.034,.024)],k=.035)
E((-.285,.400,0),(.052,.075,.050),k=.03);E((-.318,.425,0),(.030,.055,.040),k=.035);E((-.300,.360,0),(.035,.050,.035),k=.035)
E((-.250,.345,.030),(.050,.050,.030),k=.03)
# ---------- kaki depan ----------
G([(.196,.392,.080,.038,.028),(.150,.330,.086,.033,.026),(.130,.300,.086,.0310,.0265),(.138,.255,.084,.0285,.0235),(.146,.200,.081,.0240,.0208),(.151,.150,.079,.0208,.0192),(.154,.118,.078,.0212,.0212),(.158,.095,.078,.0200,.0208),(.168,.062,.078,.0196,.0218),(.177,.036,.078,.0205,.0240)],k=.022)
E((.116,.312,.086),(.016,.014,.012),k=.018)             # siku
E((.139,.092,.077),(.0085,.010,.009),k=.010)            # bantalan pergelangan
# ---------- kaki belakang ----------
G([(-.190,.350,.080,.058,.032),(-.182,.290,.081,.044,.028),(-.225,.240,.080,.038,.0255),(-.272,.196,.078,.0290,.0215),(-.303,.160,.077,.0250,.0200),(-.306,.128,.077,.0205,.0190),(-.300,.090,.077,.0188,.0190),(-.292,.058,.077,.0190,.0212),(-.284,.036,.077,.0205,.0235)],k=.022)
G([(-.250,.285,.075,.018,.012),(-.290,.228,.076,.0125,.0095),(-.322,.178,.077,.0110,.0110)],k=.026)  # tendon Achilles
E((-.322,.172,.077),(.0115,.016,.0115),k=.012)         # tumit
E((-.170,.300,.080),(.024,.028,.020),k=.03)            # lutut
E((-.235,.375,.060),(.070,.075,.034),k=.03)
E((-.225,.310,.074),(.050,.050,.024),k=.03)
# ---------- telapak + jari + cakar ----------
CLAW=[]
for x0,sc in((.184,1.16),(-.277,1.08)):
    E((x0+.004,.021,.078),(.032*sc,.019*sc,.0275*sc),k=.012)
    for dz,dx in((-.0195,.012),(-.0072,.024),(.0072,.024),(.0195,.012)):
        z=.078+dz*sc;xx=x0+dx*sc
        G([(xx-.022,.030*sc,z*1+.0,.0115*sc,.0085*sc),(xx,.0275*sc,z,.0125*sc,.0088*sc),(xx+.0125*sc,.0135*sc,z,.0125*sc,.0085*sc)],k=.0055)
        CLAW.append((xx+.0215*sc,.0145*sc,z,sc))
    for zz in(-.0135,0,.0135):E((x0+.022*sc,.056*sc*.62,.078+zz*sc),(.028*sc,.012,.0016),k=.007,cut=1)
# ---------- ekor berang-berang ----------
TAIL=[(-.318,.488),(-.375,.468),(-.440,.430),(-.505,.388),(-.565,.352),(-.612,.335)]
G([(*TAIL[0],0,.034,.030),(*TAIL[1],0,.029,.026),(*TAIL[2],0,.0255,.0235),(*TAIL[3],0,.0215,.020),(*TAIL[4],0,.0155,.0145),(*TAIL[5],0,.007,.007)],k=.028)
# ---------- cekungan ----------
E((-.120,.400,.118),(.055,.040,.016),k=.045,cut=1)      # legok pinggang
G([(.300,.330,0,.008,.012),(.262,.292,0,.008,.012),(.20,.268,0,.008,.010)],k=.02,cut=1)
# ---------- kepala: s sepanjang ubun->hidung, n ke arah dahi ----------
PO=np.array([.312,.722]);an=np.radians(-13);HX=np.array([np.cos(an),np.sin(an)]);HN=np.array([-np.sin(an),np.cos(an)])
def H(s,n,z=0):p=PO+HX*s+HN*n;return (p[0],p[1],z)
def HG(rows,**k):G([(*H(s,(a+b)/2),(a-b)/2,w,e) for s,a,b,w,e in rows],**k)
def HE(s,n,z,r,k=.01,ds=0,**q):E(H(s,n,z),r,k=k,rz=an+ds,**q)
HG([(-.018,-.018,-.072,.032,0),(.010,.000,-.092,.052,0),(.045,.011,-.103,.0625,0),(.080,.013,-.106,.0625,-.05),(.106,.007,-.104,.0555,-.1),(.126,-.007,-.100,.0465,-.05),(.148,-.0180,-.096,.0405,0),(.175,-.0210,-.092,.0385,.0),(.202,-.0225,-.088,.0375,.0),(.220,-.0250,-.082,.0325,0),(.231,-.0330,-.074,.0230,0)],k=.016)
HE(.062,-.062,.046,(.040,.034,.0165),k=.018)            # otot rahang
HE(.030,-.006,.034,(.036,.018,.020),k=.018)             # otot pelipis
HE(.102,.0010,.0250,(.018,.0090,.0150),k=.022)          # tulang alis
HE(.119,-.0180,.0445,(.0150,.0105,.0100),k=.007,cut=1)  # rongga mata
EYE=(.1185,-.0185,.0365)
G([H(.1040,-.0205,.0440)+(.0026,.0026),H(.1110,-.0095,.0455)+(.0032,.0030),H(.1200,-.0075,.0440)+(.0032,.0030),H(.1290,-.0125,.0405)+(.0028,.0028),H(.1345,-.0215,.0360)+(.0022,.0022)],k=.005)
G([H(.1040,-.0205,.0440)+(.0024,.0024),H(.1110,-.0275,.0455)+(.0028,.0026),H(.1205,-.0290,.0435)+(.0028,.0026),H(.1290,-.0265,.0395)+(.0024,.0024),H(.1345,-.0215,.0360)+(.0022,.0022)],k=.005)
G([H(.118,-.078,.041)+(.014,.009),H(.150,-.0800,.0350)+(.0185,.0095),H(.185,-.0770,.0315)+(.0190,.0095),H(.210,-.0690,.0245)+(.0165,.0095),H(.224,-.0620,.0110)+(.0120,.0080)],k=.012)  # bibir atas (flews)
HG([(.095,-.085,-.112,.036,0),(.140,-.086,-.1085,.0275,0),(.175,-.084,-.1035,.0240,0),(.203,-.080,-.0970,.0195,0),(.219,-.078,-.0900,.0120,0)],k=.004) # rahang bawah
G([H(.096,-.0860,.0520)+(.0014,.006),H(.128,-.0935,.0455)+(.0016,.008),H(.162,-.0955,.0390)+(.0016,.009),H(.195,-.0915,.0330)+(.0016,.010),H(.221,-.0810,.0200)+(.0016,.010),H(.238,-.0735,.0)+(.0015,.010)],k=.003,cut=1)  # garis mulut
# cermin hidung (hitam)
HE(.2370,-.0320,0,(.0150,.0150,.0205),k=.005)
HE(.2385,-.0345,.0115,(.0130,.0125,.0105),k=.004)
HE(.2520,-.0330,.0085,(.0085,.0052,.0044),k=.0025,cut=1)       # lubang hidung
HE(.2425,-.0350,.0185,(.0105,.0016,.0060),k=.002,ds=-.35,cut=1) # celah samping
HE(.2520,-.0435,0,(.0050,.0100,.0009),k=.002,cut=1)            # alur tengah
def build(h,sig=.7,org=(-.64,-.006,-.150),hi=(.60,.78,.150)):
    org=np.array(org,np.float32);hi=np.array(hi);n=np.ceil((hi-org)/h).astype(int)+1
    out=np.zeros(n,np.float32);A=(Op*len(OPS))(*OPS);D=np.array(DATA,np.float32)
    lib.field(A,len(OPS),D.ctypes.data_as(ctypes.POINTER(ctypes.c_float)),org.ctypes.data_as(ctypes.POINTER(ctypes.c_float)),ctypes.c_float(h),*map(int,n),out.ctypes.data_as(ctypes.POINTER(ctypes.c_float)))
    hi_=gaussian_filter(out,.6);lo_=gaussian_filter(out,.0045/h);X=org[0]+np.arange(n[0])*h;Y=org[1]+np.arange(n[1])*h
    head=np.clip((X[:,None]-.365)/.03,0,1)*np.clip((Y[None,:]-.56)/.03,0,1);leg=np.clip((.115-Y[None,:])/.04,0,1)*np.ones((n[0],1));w=np.maximum(head,leg)[:,:,None].astype(np.float32);out=lo_*(1-w)+hi_*w;del hi_,lo_
    v,f,nn,_=marching_cubes(out,0.0,spacing=(h,)*3,gradient_direction='ascent');return v+org,f,-nn if False else nn,out,org
if __name__=='__main__':
    import time;t=time.time();kw=dict(org=(.28,.55,-.09),hi=(.60,.78,.09)) if len(sys.argv)>2 else {};v,f,n,F,org=build(float(sys.argv[1]) if len(sys.argv)>1 else .003,**kw);print(v.shape,f.shape,round(time.time()-t,1),'dtk');np.savez('/tmp/horse.npz',v=v,f=f,F=F,org=org)
