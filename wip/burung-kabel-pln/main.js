
/* ================= SET: JALAN PERUMAHAN + SUTM 20 kV (skala nyata, meter) ================= */
const jl=outdoor('#9cc4e6','#e4ecf0',90,600);AS.sun(jl,[-50,90,40],80,2.4);
mk(new THREE.PlaneGeometry(m(500),m(400)).rotateX(-PI/2),Ms({color:0xffffff,roughness:1,map:ctex(256,256,(c,w,h)=>{c.fillStyle='#86a062';c.fillRect(0,0,w,h);const cs=['#7a9458','#91ab6c','#748e55'];for(let i=0;i<9000;i++){c.fillStyle=cs[i%3];c.fillRect(Math.floor(hash(i*1.7)*w),Math.floor(hash(i*2.3+.5)*h),3,3)}},[80,60])}),jl).castShadow=false;
AS.road(jl,-200,0,200,0,7,true);AS.paving(jl,0,-4.6,400,1.6);AS.paving(jl,0,4.6,400,1.6);
const HR1=new THREE.Group();jl.add(HR1);HR1.position.set(0,0,m(-15));AS.houseRow(HR1,{x0:-90,z:0,n:22,w:8.6,d:10});
const HR2=new THREE.Group();jl.add(HR2);HR2.position.set(0,0,m(15));HR2.rotation.y=PI;AS.houseRow(HR2,{x0:-90,z:0,n:22,w:8.6,d:10});
for(let i=0;i<9;i++)AS.tree(jl,-70+i*17,6.8,.75);
// tiang beton SUTM tiap 50 m di trotoar selatan (z=-4.6), cross arm 2 m di 11 m, 3 isolator tumpu, 3 kawat AAAC melendut
const POLE_X=[-75,-25,25,75],ARM_Y=11.0,PZ_=[-.9,0,.9],PZC=-4.6;
const CONC=Ms({color:0xa7a8a3,roughness:.85}),STEELK=MET({color:0x6b7078,roughness:.5,metalness:.6}),POR=Ms({color:0x9aa3ab,roughness:.4});
const POLES=[];
POLE_X.forEach(x=>{const g=new THREE.Group();g.position.set(m(x),0,m(PZC));jl.add(g);
 const p=mk(cyl(.11,.19,12,20),CONC,g,[0,6,0]);COL.solid(p,null,'tiang');
 mk(box(.1,.1,2.2),STEELK,g,[0,ARM_Y,0]);mk(box(.06,.6,.06),STEELK,g,[0,ARM_Y-.33,.55],[.8,0,0]);mk(box(.06,.6,.06),STEELK,g,[0,ARM_Y-.33,-.55],[-.8,0,0]);
 PZ_.forEach(z=>{for(let k=0;k<3;k++)mk(cyl(.06-k*.008,.06-k*.008,.025,16),POR,g,[0,ARM_Y+.08+k*.045,z]);mk(cyl(.025,.03,.14,10),POR,g,[0,ARM_Y+.07,z])});
 POLES.push(g)});
const WY=ARM_Y+.22,SAG=.65,WR=.0065;
const wireY=x=>{const xs=((x%50)+50)%50,u=xs/50;return WY-SAG*4*u*(1-u)}; /* lendutan parabola per gawang 50 m (tiang di kelipatan 25±50) */
const wy=x=>{const u=(((x+25)%50)+50)%50/50;return WY-SAG*4*u*(1-u)};
const ALU=MET({color:0xc5cad0,roughness:.35,metalness:.85});
PZ_.forEach(z=>{const pts=[];for(let x=-75;x<=75;x+=1)pts.push(Cm(x,wy(x),PZC+z));mk(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts),300,m(WR),8),ALU,jl)});
// ---- burung kecil (layang-layang ±15 cm): badan, kepala, paruh, ekor bercabang, kaki mencengkeram kawat ----
const BODY=Ms({color:0x1f2a44,roughness:.6}),BELLY=Ms({color:0xf0e8dc,roughness:.7}),FACE=Ms({color:0xb5462e,roughness:.6}),LEG=Ms({color:0x2a2420,roughness:.6});
function smallBird(x,zi,ry=0,s=1){const g=new THREE.Group();const z=PZC+PZ_[zi];g.position.set(m(x),m(wy(x)+WR),m(z));g.rotation.y=ry;g.scale.setScalar(s);jl.add(g);
 const b=new THREE.Group();b.position.y=m(.045);g.add(b);
 mk(new THREE.SphereGeometry(m(.032),16,12),BODY,b,[0,.012,0],null,[1,.95,1.55]);mk(new THREE.SphereGeometry(m(.027),14,10),BELLY,b,[0,-.002,.012],null,[.95,.9,1.25]);
 mk(new THREE.SphereGeometry(m(.021),14,10),BODY,b,[0,.042,.03]);mk(new THREE.SphereGeometry(m(.012),10,8),FACE,b,[0,.036,.046]);
 mk(new THREE.ConeGeometry(m(.005),m(.014),8).rotateX(PI/2),LEG,b,[0,.04,.057]);
 for(const sx of[-1,1]){mk(new THREE.SphereGeometry(m(.004),8,6),Ms({color:0x0a0a0a}),b,[sx*.014,.048,.042]);
  mk(new THREE.SphereGeometry(m(.03),12,8),BODY,b,[sx*.026,.022,-.014],[.12,0,sx*.1],[.32,.38,1.55]);/* sayap terlipat */
  mk(new THREE.ConeGeometry(m(.006),m(.05),6).rotateX(-PI/2),BODY,b,[sx*.007,.008,-.07],[-.35,sx*.18,0]);/* ekor bercabang */}
 for(const sx of[-1,1]){mk(cyl(.0025,.0025,.03,6),LEG,g,[sx*.012,.022,.004]);mk(new THREE.TorusGeometry(m(WR+.002),m(.0018),6,12,PI).rotateY(PI/2),LEG,g,[sx*.012,-.0,.0])}
 return g}
const BIRDS=[];[[ -6,0,0],[-5.7,0,.2],[-5.2,0,-.1],[-4.6,1,.1],[-4.1,1,0],[-3.3,0,.15],[ 2,2,-.1],[2.4,2,.1],[3.1,1,0],[9,1,.2],[9.5,1,-.2],[14,0,0]].forEach(([x,zi,r])=>BIRDS.push(smallBird(x,zi,r+PI/2)));
const HERO=smallBird(.6,1,PI/2,1);
// ---- elang bondol (rentang sayap ±1,2 m) ----
const EL=new THREE.Group();jl.add(EL);{const br=Ms({color:0x8a3f1e,roughness:.7}),wh=Ms({color:0xf4f1ea,roughness:.7}),yl=Ms({color:0xe8b830,roughness:.5});
 mk(new THREE.SphereGeometry(m(.11),18,14),br,EL,[0,0,0],null,[1,.9,1.8]);mk(new THREE.SphereGeometry(m(.085),16,12),wh,EL,[0,.07,.16]);mk(new THREE.SphereGeometry(m(.06),14,10),wh,EL,[0,.11,.24]);
 mk(new THREE.ConeGeometry(m(.02),m(.05),10).rotateX(PI/2),yl,EL,[0,.1,.3]);mk(box(.12,.02,.16),br,EL,[0,-.01,-.26],[.2,0,0]);
 for(const sx of[-1,1]){const w=new THREE.Group();w.position.set(m(sx*.08),m(.03),0);EL.add(w);mk(box(.55,.02,.24,.01),br,w,[sx*.29,0,0]);for(let f=0;f<5;f++)mk(box(.12,.012,.05),br,w,[sx*(.6+f*.002),0,-.08+f*.04],[0,sx*(f-2)*.12,0]);EL.userData['w'+sx]=w;}
 for(const sx of[-1,1])mk(cyl(.012,.012,.12,6),yl,EL,[sx*.05,-.12,.02]);}
COL.item(EL,[0,0,-m(.2)],[0,0,m(.25)],m(.09),'elang');
// pelindung isolator (selubung oranye-abu) di tiang ke-3 untuk adegan pengaman
const COVERS=new THREE.Group();POLES[2].add(COVERS);PZ_.forEach(z=>{mk(new THREE.SphereGeometry(m(.13),16,10,0,2*PI,0,PI/2),Ms({color:0xe8892a,roughness:.6}),COVERS,[0,ARM_Y+.13,z],null,[1,1.2,1.6]);mk(cyl(.035,.035,1.2,10).rotateX(PI/2),Ms({color:0xe8892a,roughness:.6}),COVERS,[.6,ARM_Y+.2,z],[0,0,PI/2])});mk(box(1.9,.06,.07),Ms({color:0x5c6670}),COVERS,[0,ARM_Y+.62,0],[0,PI/2,0]);mk(box(.06,.5,.06),Ms({color:0x5c6670}),COVERS,[0,ARM_Y+.37,0]);
// percikan (sprite aditif, R15)
const SPARK=new THREE.Sprite(new THREE.SpriteMaterial({map:softTex(1,.5),color:0xbfe2ff,transparent:true,opacity:0,depthWrite:false,blending:THREE.AdditiveBlending}));jl.add(SPARK);
/*butiran: elektron/arus padat — titik kecil bergerak di dalam kawat*/const EV=dots(jl,80,new THREE.SphereGeometry(m(.004),6,4),new THREE.MeshBasicMaterial({color:0x8fe3ff,toneMapped:false}));
const aKF=()=>{A.root.position.set(m(2.6),m(.05),m(-4.4));A.root.rotation.y=.35};/* menghadap kamera (Selamat) */
const aK=()=>{A.root.position.set(m(2.6),m(.05),m(-4.4));A.root.rotation.y=-1.67};/* di trotoar, tepat di bawah kawat */
/* tunjuk benda di atas: lengan sisi benda diarahkan tepat ke titik dunia p */
const _q=V(0,0,0);
function pointArm(p,u,ex='happy',side=0){aK();A.gaze=p;A.act('idle',u+1,ex);A.root.updateMatrixWorld(true);
 const lp=A.root.worldToLocal(p.clone());const sd=side||(lp.x>=0?1:-1);const a=A.arms.find(q=>q.sd===sd);A.torso.updateMatrixWorld(true);
 const sp=a.sh.getWorldPosition(_q.set(0,0,0)).clone();const d=A.torso.worldToLocal(p.clone()).sub(A.torso.worldToLocal(sp)).normalize();
 const out=Math.asin(cl(sd*d.x,-.25,1)),fwd=cl(Math.atan2(d.z,-d.y),-.6,2.9);const e=eo(cl((u+1)/.45,0,1));
 a.sh.rotation.set(-lerp(.06,fwd,e),0,sd*lerp(.12,out,e));a.el.rotation.set(-lerp(.2,.06,e),0,0)}
const HW=()=>gwL(HERO,0,.06,0);
const camA=()=>[Cm(3.9,.55,.6),Cm(1.9,4.0,-4.6),70];

/* ================= SAMPUL ================= */
const cov=new THREE.Scene();cov.add(new THREE.HemisphereLight(0xffffff,0x8a94a0,1.6));{const l=new THREE.DirectionalLight(0xffffff,2.3);l.position.set(m(2),m(4),m(5));cov.add(l)}
{const g=new THREE.Group();cov.add(g);mk(new THREE.CylinderGeometry(m(.02),m(.02),m(3.2),16).rotateZ(PI/2),ALU,g,[0,0,0]);
 const bb=new THREE.Group();g.add(bb);bb.scale.setScalar(8);bb.position.set(0,m(-.036),0);/* kaki tepat di atas kawat */
 mk(new THREE.SphereGeometry(m(.032),16,12),BODY,bb,[0,.057,0],null,[1,.95,1.55]);mk(new THREE.SphereGeometry(m(.027),14,10),BELLY,bb,[0,.043,.012],null,[.95,.9,1.25]);mk(new THREE.SphereGeometry(m(.021),14,10),BODY,bb,[0,.087,.03]);mk(new THREE.SphereGeometry(m(.012),10,8),FACE,bb,[0,.081,.046]);mk(new THREE.ConeGeometry(m(.005),m(.014),8).rotateX(PI/2),LEG,bb,[0,.085,.057]);
 for(const sx of[-1,1]){mk(new THREE.SphereGeometry(m(.004),8,6),Ms({color:0x0a0a0a}),bb,[sx*.014,.093,.042]);mk(new THREE.SphereGeometry(m(.03),12,8),BODY,bb,[sx*.026,.067,-.014],[.12,0,sx*.1],[.32,.38,1.55]);mk(new THREE.ConeGeometry(m(.006),m(.05),6).rotateX(-PI/2),BODY,bb,[sx*.007,.053,-.07],[-.35,sx*.18,0]);mk(cyl(.0025,.0025,.03,6),LEG,bb,[sx*.012,.022,.004]);mk(new THREE.TorusGeometry(m(.0045),m(.0018),6,12,PI).rotateY(PI/2),LEG,bb,[sx*.012,.0065,0])}
 bb.rotation.y=.5;
 for(const x of[-1.05,1.05]){const s=new THREE.Sprite(new THREE.SpriteMaterial({map:softTex(1,.4),color:0x9fe0ff,transparent:true,opacity:.9,depthWrite:false,blending:THREE.AdditiveBlending}));s.position.set(m(x),0,0);s.scale.setScalar(m(.22));g.add(s)}}
function coverPose(){cam.position.copy(Cm(0,.55,3.6));cam.fov=34;cam.near=m(.05);cam.far=m(30);cam.updateProjectionMatrix();cam.lookAt(Cm(0,.42,0))}

/* ================= shot ================= */
const SETS={jl};const GR={jl:()=>m(.05)};
function useSet(name,withA){const s=SETS[name];if(withA&&A.root.parent!==s)s.add(A.root);if(!withA&&A.root.parent)A.root.parent.remove(A.root);return s}
const headW=()=>{A.root.updateMatrixWorld(true);return A.head.localToWorld(V(0,m(.32),0))};
const faceCU=()=>{const h=A.root.position.clone().add(V(0,m(1.62),0))/* tetap: tidak ikut lompatan badan (anti kedip rumput) */,ry=A.root.rotation.y,f=V(Math.sin(ry),0,Math.cos(ry)),r=V(Math.cos(ry),0,-Math.sin(ry));return[h.clone().addScaledVector(f,m(3.4)).addScaledVector(r,m(.3)).add(V(0,-m(.25),0)),V(h.x,h.y-m(.35),h.z),39]};
const gwL=(g,x,y,z)=>{g.updateMatrixWorld(true);return g.localToWorld(Cm(x,y,z))};
const SHL=[];const S=(i,f,o)=>SHL.push(Object.assign({i,f},o));
const birdCU=(u,d=.55)=>{const h=HW();return[h.clone().add(Cm(-.12+u*.01,-.3*d/.55,d)),h.clone().add(Cm(0,-.01,0)),36]};/* dari bawah: latar langit */
// K1 hook (pembuka = penutup)
S(0,0,{a:1,cam:(u)=>{pointArm(HW(),u,'happy',1);return camA()}});
S(0,.5,{cam:(u)=>birdCU(u,.7)});
// K2 SUTM
S(1,0,{cam:(u)=>[Cm(-12+u*.4,7.5,6),Cm(6,9.5,-4.6),44],fx:(u)=>{FX.label('Tiang beton',Cm(-25,7,PZC),u-.4,-150,-110);FX.label('Kawat 20 kV',Cm(-6,wy(-6),PZC+.9),u-1.2,150,-110)}});
// K3 kawat telanjang di isolator
S(2,0,{cam:(u)=>{const p=gwL(POLES[2],0,ARM_Y+.1,0);return[p.clone().add(Cm(1.6-u*.05,.7,2.4)),p,36]},fx:(u)=>{FX.label('Isolator',gwL(POLES[2],0,ARM_Y+.15,.9),u-.4,150,-110);FX.label('Kawat aluminium',Cm(27,wy(27),PZC+.9),u-1.2,-150,-110)}});
// K4 beda tegangan
S(3,0,{flow:1,cam:(u)=>{const h=HW();return[h.clone().add(Cm(-1.1+u*.03,-.45,1.2)),h.clone().add(Cm(-.3,0,0)),38]}});
// K5 dua kaki satu kawat
S(4,0,{flow:1,cam:(u)=>birdCU(u,.38),fx:(u)=>{FX.chip('Tegangan sama',gwL(HERO,0,-.02,0),u-.6,'info')}});
// K6 ±0,01 V
S(5,0,{flow:1,cam:(u)=>{const h=HW();return[h.clone().add(Cm(.32,-.02,.22)),h.clone().add(Cm(0,-.05,0)),34]},fx:(u)=>{FX.chip('±0,01 volt',gwL(HERO,0,-.05,0),u-.5,'good')}});
// K7 arus tetap di kawat
S(6,0,{flow:2,cam:(u)=>[Cm(-.6+u*.08,WY-.05,PZC+.9+.7),Cm(.6,wy(.6)-.02,PZC+.9),36]});
// K8 dua kawat → bahaya (elang mendekat ke crossarm dengan sayap terbentang)
S(7,0,{eagle:1,cam:(u)=>{const p=gwL(POLES[1],0,ARM_Y,0);return[p.clone().add(Cm(3.6,1.4,3.2)),p.clone().add(Cm(0,.3,0)),40]},fx:(u)=>{FX.chip('Dua kawat = bahaya',gwL(POLES[1],0,ARM_Y+.9,0),u-1.6,'bad')}});
// K9 kawat + tiang
S(8,0,{eagle:2,cam:(u)=>{const p=gwL(POLES[1],0,ARM_Y,0);return[p.clone().add(Cm(-2.6,.9,3.6)),p.clone().add(Cm(0,.1,0)),38]},fx:(u)=>{FX.label('Tiang → tanah',gwL(POLES[1],0,8,0),u-.4,150,-110)}});
// K10 elang paling rawan
S(9,0,{eagle:3,cam:(u)=>{const p=gwL(POLES[1],0,ARM_Y+.5,0);return[p.clone().add(Cm(1.8,.4,2.4-u*.05)),p.clone().add(Cm(-.2,.1,0)),40]},fx:(u)=>{FX.label('Elang bondol',EL.position.clone(),u-.4,150,-110)}});
// K11 statistik
S(10,0,{cam:(u)=>[Cm(-40+u*1.2,24,30),Cm(0,8,-4.6),46]});
// K12 pelindung isolator
S(11,0,{cam:(u)=>{const p=gwL(POLES[2],0,ARM_Y+.3,0);return[p.clone().add(Cm(-2.2+u*.08,.9,2.6)),p,38]},fx:(u)=>{FX.label('Pelindung isolator',gwL(POLES[2],.6,ARM_Y+.2,.9),u-.4,150,-110);FX.label('Tempat hinggap',gwL(POLES[2],0,ARM_Y+.62,-.6),u-1.4,-150,-110)}});
// K13 jangan dekati
S(12,0,{a:1,cam:(u)=>{pointArm(Cm(.6,wy(.6),PZC),u,'normal',1);return[Cm(4.4,.45,1.8),Cm(1.8,3.8,-4.6),68]},fx:(u)=>{FX.chip('Jangan didekati!',Cm(.6,8.6,PZC),u-.4,'bad')}});
// K14 SELAMAT
S(13,0,{a:1,cam:(u)=>{aKF();A.gaze=null;A.act('celebrate',u,'happy');return faceCU()},fx:(u)=>{FX.confetti(u);FX.boom('SELAMAT!',{x:540,y:620},nsh(u-.2),'#2f6bff',2.76,140)}});
S(13,.5,{a:1,cam:(u)=>{aKF();A.gaze=null;A.act('celebrate',u+1.4,'happy');return[Cm(4.2,1.4,-.4),Cm(2.6,1.1,-4.4),50]},fx:(u)=>{FX.confetti(u+1.4)}});
// K15 CTA (komposisi = pembuka)
S(14,0,{a:1,loop:1,cam:(u)=>{pointArm(HW(),u,'happy',1);return camA()}});

/* ================= render(t) ================= */
SHL.forEach(s=>{s.t0=s.f?ST[s.i]+s.f*DUR[s.i]:(s.i===0?0:ST[s.i])});SHL.forEach((s,k)=>{s.t1=k<SHL.length-1?SHL[k+1].t0:TOTAL});
const lineAt=t=>{for(let i=N-1;i>=0;i--)if(t>=ST[i]-.03)return i;return 0};
const nsh=v=>v<0?v:v+.36;
function render(t){t=cl(t,0,TOTAL-1e-3);
 let k=SHL.findIndex(s=>t>=s.t0&&t<s.t1);if(k<0)k=SHL.length-1;const sh_=SHL[k],T=sh_.t1-sh_.t0;let u=t-sh_.t0;if(sh_.loop)u=.4-(T-u);
 const sc=useSet('jl',!!sh_.a);A.gaze=null;
 // burung kecil bergoyang kepala pelan (sudut terkuantisasi)
 BIRDS.concat([HERO]).forEach((b,i)=>{b.children[0].rotation.y=Math.round(Math.sin(t*1.3+i*1.7)*.35*20)/20});
 // arus: titik mengalir di dalam kawat tengah (melewati kaki burung, tidak masuk tubuh)
 EV.im.visible=!!sh_.flow;EV.set(q=>{const x=-3+((q/80*6+t*.6)%6);const v=Cm(x,wy(x),PZC+.9);v.s=sh_.flow?1:1e-4;return v});
 // elang: 1 = turun ke cross arm dgn sayap terbentang, 2/3 = bertengger, sayap menyentuh kawat & besi
 EL.visible=!!sh_.eagle;SPARK.material.opacity=0;
 if(sh_.eagle){const p0=gwL(POLES[1],0,ARM_Y,0);const e=sh_.eagle===1?e3(cl(u/(T*.7),0,1)):1;
  EL.position.copy(p0.clone().add(Cm(lerp(-2.2,0,e),lerp(2.2,.28,e),lerp(.6,.35,e))));EL.rotation.set(0,PI/2,0);
  const sp=sh_.eagle===1?lerp(.2,0,e):0;EL.userData.w1.rotation.z=sp+Math.round(Math.sin(t*9)*(1-e)*.5*20)/20;EL.userData['w-1'].rotation.z=-sp-Math.round(Math.sin(t*9)*(1-e)*.5*20)/20;
  if(sh_.eagle>=2&&u>.8){const f=((u-.8)*6)%1;SPARK.position.copy(p0.clone().add(Cm(0,.3,.9)));SPARK.scale.setScalar(m(.25+.25*f));SPARK.material.opacity=Math.round((1-f)*.9*20)/20}}
 COVERS.visible=k>=SHL.findIndex(s=>s.i===11)&&k<SHL.findIndex(s=>s.i===12);
 let [pos,tg,fov]=sh_.cam(u,T);cam.position.copy(pos);cam.fov=fov||40;cam.near=m(.02);cam.far=m(900);cam.updateProjectionMatrix();cam.lookAt(tg);autoNear(cam,tg,U);
 sh_.cam(u,T);
 LQ.update(t);
 if(window.__cover){coverPose();R.setClearColor(0,0);R.render(cov,cam);FX.begin();FX.end();return}
 R.render(sc,cam);
 FX.begin();
 checkCast(THREE,C,sc,GR.jl,{U,t,shot:k});
 COL.check(sc,cam,{t,shot:k,ground:GR.jl});
 if(A.root.parent===sc){const tp=[];for(const x_ of[-8,8])for(const y_ of[2,21])for(const z_ of[-5,5])tp.push(A.torso.localToWorld(V(x_,y_,z_)));FX.avoidPts(tp,6);
 const hc=A.H.head.localToWorld(V(0,0,0)),Rw=A.H.head.localToWorld(V(A.H.R,0,0)).distanceTo(hc),cr=V(1,0,0).applyQuaternion(cam.quaternion),cu=V(0,1,0).applyQuaternion(cam.quaternion);
 FX.avoidPts([hc.clone().addScaledVector(cr,-1.2*Rw),hc.clone().addScaledVector(cr,1.2*Rw),hc.clone().addScaledVector(cu,1.45*Rw),hc.clone().addScaledVector(cu,-1.3*Rw)],18,true);const ep=[];for(const x_ of[-7,-1.5])for(const y_ of[13,19])ep.push(A.torso.localToWorld(V(x_,y_,5)));FX.avoidPts(ep,8,true)}
 const li=lineAt(t),lu=t-ST[li];
 FX.stage(D.problems[li],li===0?D.hook:D.chips[li],li===0?'*':D.stageKeys[li],lu,DUR[li]+.3);
 let kY;if(A.root.parent===sc){const hc=A.H.head.localToWorld(V(0,0,0)),Rw=A.H.head.localToWorld(V(A.H.R,0,0)).distanceTo(hc),cu=V(0,1,0).applyQuaternion(cam.quaternion);
  const top=FX.project(hc.clone().addScaledVector(cu,1.6*Rw)).y,bot=FX.project(hc.clone().addScaledVector(cu,-1.4*Rw)).y;if(top>680||(bot>1150&&top<1550))kY=560}
 FX.karaoke(L[li],D.keys[li],cl(lu/DUR[li],0,1),kY);
 if(sh_.fx)sh_.fx(u,T);
 FX.flash(u,k>0?.18:0);FX.end()}
window.__dbg={A,C,U};window.__COL=COL;window.__C=C;window.__SH=SHL.map(s=>[s.t0,s.t1,s.i,'jl']);window.__render=render;window.__TOTAL=TOTAL;render(0);window.__ready=1;
</script></body></html>
