
/* ================= SET 1: PUENTE HILLS (bukit TPA, sumur gas, pembangkit, perumahan) ================= */
const hill=outdoor('#8ec2ea','#e6ecee',700,2400);AS.sun(hill,[-300,420,260],420,2.5);AS.ground(hill,6000,'dirt');
// profil bukit bertingkat (meter): [jari-jari, tinggi]
const PROF=[[540,0],[455,38],[432,40],[350,78],[328,80],[245,113],[224,115],[135,140],[60,149],[0,150]];
const HX=1.45;
const hillY=(x,z)=>{const r=Math.hypot(x/HX,z);for(let i=0;i<PROF.length-1;i++){const [r0,y0]=PROF[i],[r1,y1]=PROF[i+1];if(r<=r0&&r>=r1)return y0+(y1-y0)*(r0-r)/(r0-r1)}return r<0?150:0};
const grassT=ctex(256,256,(c,w,h)=>{c.fillStyle='#9a9a62';c.fillRect(0,0,w,h);for(let i=0;i<6000;i++){c.fillStyle=['#8a8c56','#a8a46c','#7f8450','#b0a874','#94965e'][i%5];c.fillRect(hash(i*2+.1)*w,hash(i*2+.3)*h,2,2)}},[40,40]);
const HILL=mk(new THREE.LatheGeometry(PROF.map(([r,y])=>new THREE.Vector2(m(r),m(y))),96),Ms({color:0xffffff,map:grassT,roughness:1,side:THREE.DoubleSide}),hill,[0,0,0],null,[HX,1,1]);HILL.receiveShadow=true;
// jalan tanah di teras
for(const [r,y] of[[443,40],[339,80],[234,115]])mk(new THREE.TorusGeometry(m(r),m(4),4,96).rotateX(PI/2),Ms({color:0xb9a27a,roughness:1}),hill,[0,y+.05,0],null,[HX,1,1]).castShadow=false;
COL.solid(HILL,{t:'box',min:[m(-300),0,m(-200)],max:[m(300),m(100),m(200)]},'bukit-tpa');
// sumur gas: pipa tegak + kepala katup, tersebar di lereng & teras
const WELLS=[];const wellG=new THREE.Group();hill.add(wellG);
for(let i=0;i<90;i++){const a=hash(i+1)*PI*2,rr=60+hash(i+2)*440,x=Math.cos(a)*rr*HX,z=Math.sin(a)*rr,y=hillY(x,z);const w=new THREE.Group();w.position.set(m(x),m(y),m(z));wellG.add(w);mk(cyl(.15,.15,1.4,10),Ms({color:0x2a2c30,roughness:.6}),w,[0,.7,0]);mk(box(.36,.22,.36),Ms({color:0xd8dde2,roughness:.4}),w,[0,1.45,0]);mk(cyl(.05,.05,.3,8).rotateZ(PI/2),Ms({color:0xe0302a}),w,[.28,1.45,0]);WELLS.push([x,y,z])}
// pipa pengumpul (HDPE hitam) menuruni lereng ke stasiun blower
const HW=[];
const BLW=[820,0,120];
for(let k=0;k<5;k++){const a0=-.5+k*.32,pts=[];for(let s=0;s<=24;s++){const rr=80+s*19,a=a0+s*.01*(k-2),x=Math.cos(a)*rr*HX,z=Math.sin(a)*rr;pts.push(V(m(x),m(hillY(x,z)+.25),m(z)))}for(let s2=2;s2<24;s2+=3){const q=pts[s2];const w=new THREE.Group();w.position.set(q.x+m(1.2),q.y-m(.25),q.z);wellG.add(w);mk(cyl(.15,.15,1.4,10),Ms({color:0x2a2c30,roughness:.6}),w,[0,.7,0]);mk(box(.36,.22,.36),Ms({color:0xd8dde2,roughness:.4}),w,[0,1.45,0]);mk(cyl(.05,.05,.3,8).rotateZ(PI/2),Ms({color:0xe0302a}),w,[.28,1.45,0]);mk(cyl(.06,.06,1.3,8).rotateZ(PI/2),Ms({color:0x1c1d20}),w,[-.6,.3,0]);if(k===2&&s2===11)HW.push(w)}pts.push(Cm(BLW[0]-10,.3,BLW[2]+(k-2)*3));mk(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts),120,m(.3),8),Ms({color:0x1c1d20,roughness:.55}),hill)}
// stasiun blower + suar
const STN=new THREE.Group();hill.add(STN);STN.position.set(m(BLW[0]),0,m(BLW[2]));mk(box(16,6,10),Ms({color:0xd9d6cc,roughness:.8}),STN,[0,3,0]);for(let i=0;i<3;i++){mk(cyl(1.2,1.2,2.4,20).rotateZ(PI/2),Ms({color:0x2f6bb0,roughness:.5}),STN,[-4+i*4,1.4,7.5]);mk(new THREE.TorusGeometry(m(.9),m(.15),8,20).rotateY(PI/2),DSTEEL,STN,[-4+i*4+1.25,1.4,7.5])}
mk(cyl(1.6,1.6,14,20),Ms({color:0xbfc4c8,roughness:.4,metalness:.4}),STN,[14,7,0]);const FLARE=puffs(STN,8,2.5,0xff8a2a,.8,true);
COL.solid(STN.children[0],null,'stasiun-blower');
// pembangkit: gedung + cerobong + trafo + jaringan listrik
const PLANT=new THREE.Group();hill.add(PLANT);PLANT.position.set(m(BLW[0]+70),0,m(BLW[2]+60));mk(box(44,20,26),Ms({color:0xe6e2d8,roughness:.7}),PLANT,[0,10,0]);mk(box(44.4,1.2,26.4),Ms({color:0x6d7f8f}),PLANT,[0,20.4,0]);for(let i=0;i<8;i++)mk(box(3.2,2,.1),Ms({color:0x2b3a46,roughness:.2}),PLANT,[-17+i*4.8,14,13.05]);
mk(cyl(2.2,2.6,48,20),Ms({color:0xbab6ae,roughness:.7}),PLANT,[-14,24,-6]);for(let i=0;i<3;i++)mk(box(4,4,3,.2),Ms({color:0x6b7a5a,roughness:.6}),PLANT,[28+i*5,2,6]);
const PST=puffs(PLANT,10,6,0xf2f2f2,.45);
COL.solid(PLANT.children[0],null,'pembangkit');
// pipa gas induk stasiun → pembangkit
AS.pipe(hill,[[BLW[0]+8,1.5,BLW[2]],[BLW[0]+30,1.5,BLW[2]],[BLW[0]+30,1.5,BLW[2]+50],[BLW[0]+48,1.5,BLW[2]+50]],.5,Ms({color:0xd8b020,roughness:.5}));
// instalasi pengolahan air limbah (bak bundar)
const WWT=new THREE.Group();hill.add(WWT);WWT.position.set(m(BLW[0]+180),0,m(BLW[2]+40));for(let i=0;i<4;i++){const x=(i%2)*46,z=Math.floor(i/2)*46;mk(cyl(18,18,3,40,true),Ms({color:0xc8c4ba,roughness:.8,side:THREE.DoubleSide}),WWT,[x,1.5,z]);mk(new THREE.CircleGeometry(m(17.6),40).rotateX(-PI/2),Ms({color:0x5a7a6a,roughness:.2}),WWT,[x,2.6,z])}
const tops=AS.pylons(hill,[[BLW[0]+100,BLW[2]+60],[BLW[0]+170,BLW[2]+110],[BLW[0]+240,BLW[2]+240],[BLW[0]+260,BLW[2]+420]]);
// perumahan pinggiran LA + gedung kota di kejauhan
for(let r=0;r<4;r++)AS.houseRow(hill,{x0:BLW[0]+120,z:BLW[2]+300+r*26,n:16,w:10,d:9,palette:['#f1e3c6','#e8c8a0','#f4f0e6','#d8dcc8','#e6d2b8']});
for(let i=0;i<30;i++){const h=40+hash(i+60)*160;mk(box(30+hash(i+61)*20,h,30),Ms({color:[0xa9b3bd,0xc0c6cc,0x8f9aa6][i%3],roughness:.5}),hill,[-1600+i*38,h/2,-1900-hash(i+62)*200])}
for(let i=0;i<40;i++)AS.tree(hill,BLW[0]+110+hash(i+70)*420,BLW[2]+270+hash(i+71)*140,1.2);
// truk sampah di puncak (masa operasi)
const TRK=[];for(let i=0;i<2;i++){const t=AS.garbageTruck(hill,{color:0x2f8a52});t.position.set(m(-30+i*24),m(150),m(10+i*6));t.rotation.y=.4+i*.5;TRK.push(t)}
/*butiran: sampah segar padat di puncak*/const trash=dots(hill,260,new THREE.BoxGeometry(m(.9),m(.6),m(.7)),Ms({color:0xffffff,roughness:.8}));
trash.set(q=>{const a=hash(q+80)*PI*2,r=Math.sqrt(hash(q+81))*26;const p=Cm(-10+Math.cos(a)*r,150.3+hash(q+82)*.4,-8+Math.sin(a)*r*.6);p.r=q;p.c=new THREE.Color([0x5a7a8a,0xd8d2c0,0x6a5a4a,0x2a2a2a,0xb04a3a,0x3a6a3a][q%6]);return p});
// metana lepas ke udara (garis panas)
const ESC=puffs(hill,20,40,0xb4c28a,.5);
const aK=()=>{A.root.position.set(m(BLW[0]+128),0,m(BLW[2]+282));A.root.rotation.y=1.17};
const AH=()=>V(m(BLW[0]+128),0,m(BLW[2]+282));

/* ================= SET 2: PENAMPANG (lapisan sampah, sumur berlubang, gelembung gas) + molekul + kompor ================= */
const sec=new THREE.Scene();sec.background=new THREE.Color(0xdfe4e8);sec.add(new THREE.HemisphereLight(0xffffff,0x9aa3ab,1.4));{const l=new THREE.DirectionalLight(0xffffff,1.6);l.position.set(m(4),m(8),m(6));l.castShadow=true;sec.add(l)}
const CUT=new THREE.Group();sec.add(CUT);
mk(box(7,.6,3),Ms({color:0x8a7a52,roughness:1}),CUT,[0,3.7,0]);mk(box(7,.08,3),Ms({color:0x8a9a56,roughness:1}),CUT,[0,4.04,0]);
const LAY=[0x6a5a4a,0x5a6a72,0x7a6a52,0x5c5248];for(let i=0;i<4;i++)mk(box(7,.85,3),Ms({color:LAY[i],roughness:1}),CUT,[0,2.975-i*.85,0]);
/*butiran: potongan sampah padat di penampang*/const bits=dots(CUT,420,new THREE.BoxGeometry(m(.16),m(.08),m(.12)),Ms({color:0xffffff,roughness:.8}));
bits.set(q=>{const p=Cm(-3.4+hash(q+1)*6.8,.05+hash(q+2)*3.3,1.42+hash(q+3)*.06);p.r=q;p.c=new THREE.Color([0x9ab0c0,0xe8e0cc,0x4a3a2a,0x2a2a2a,0xc05a3a,0x4a7a4a,0xd8c060][q%7]);return p});
const WP=mk(cyl(.16,.16,4.6,16),Ms({color:0x1c1d20,roughness:.5}),CUT,[1.2,2.3,1.4]);const WH=mk(box(.4,.3,.4),Ms({color:0xd8dde2}),CUT,[1.2,4.6,1.4]);
for(let i=0;i<10;i++)mk(cyl(.035,.035,.02,8).rotateX(PI/2),Ms({color:0x0a0a0a}),CUT,[1.2+(i%2?.08:-.08),.5+i*.3,1.56]);
/*butiran: gelembung gas (bukan cairan) bergerak ke sumur*/const bub=dots(CUT,60,new THREE.SphereGeometry(m(.06),10,8),Ms({color:0xd8f0c0,roughness:.1,transparent:true,opacity:.75}));
COL.solid(CUT.children[0],null,'tanah-penutup');COL.item(WH,[0,0,0],[0,0,0],m(.15),'kepala-sumur');
// molekul CH₄ & CO₂
const MOLG=new THREE.Group();MOLG.position.set(m(12),m(2),0);sec.add(MOLG);const mols=[];
for(let i=0;i<8;i++){const g=new THREE.Group();MOLG.add(g);if(i%2===0){mk(new THREE.SphereGeometry(m(.16),18,14),Ms({color:0x2a2a2a,roughness:.4}),g);for(const d of[[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])mk(new THREE.SphereGeometry(m(.1),14,10),Ms({color:0xf2f2ee,roughness:.4}),g,d.map(v=>v*.13))}else{mk(new THREE.SphereGeometry(m(.16),18,14),Ms({color:0x2a2a2a,roughness:.4}),g);for(const sx of[-1,1])mk(new THREE.SphereGeometry(m(.14),18,14),Ms({color:0xd83a2a,roughness:.4}),g,[sx*.28,0,0])}mols.push(g)}
// dapur kecil: kompor gas biru
const KIT=new THREE.Group();KIT.position.set(m(24),0,0);sec.add(KIT);mk(box(1.6,.9,.6,.03),Ms({color:0xe8e4dc,roughness:.6}),KIT,[0,.45,0]);const STOVE=AS.stove(KIT,{x:0,y:.9,z:0});
COL.solid(KIT.children[0],null,'meja-dapur');

/* ================= SET 3: DALAM PEMBANGKIT (boiler → turbin uap → generator) ================= */
const plant=hall(30,16,12,0xdfe2e4,true);
const BOIL=new THREE.Group();plant.add(BOIL);BOIL.position.set(m(-8),0,m(-2));mk(box(4,7,3.4,.2),Ms({color:0x9aa4ac,roughness:.5,metalness:.3}),BOIL,[0,3.5,0]);const WIN=mk(box(1.0,.8,.1),Ms({color:0xff8a2a,emissive:0xff6a10,emissiveIntensity:1.2}),BOIL,[0,1.4,1.75]);mk(cyl(.3,.3,.9,14).rotateX(PI/2),DSTEEL,BOIL,[1.3,1.4,2.1]);for(let i=0;i<5;i++)mk(cyl(.08,.08,6.6,8),Ms({color:0xc8cdd2,metalness:.5,roughness:.4}),BOIL,[-1.6+i*.8,3.5,1.78]);
COL.solid(BOIL.children[0],null,'boiler');
AS.pipe(plant,[[-7,7,-2],[-7,9,-2],[2,9,-2],[2,3.2,-2]],.35,Ms({color:0xc8cdd2,roughness:.4,metalness:.5}));
const TURB=new THREE.Group();plant.add(TURB);TURB.position.set(m(4),m(2.2),m(-2));const tc=mk(new THREE.CylinderGeometry(m(1.0),m(1.6),m(4),28).rotateZ(PI/2),Ms({color:0x3f6f9a,roughness:.4,metalness:.4}),TURB);mk(box(5,.6,2.6),DSTEEL,TURB,[0,-1.9,0]);
const SHAFT=new THREE.Group();SHAFT.position.set(m(2.6),0,0);TURB.add(SHAFT);mk(cyl(.18,.18,2.4,12).rotateZ(PI/2),STEEL,SHAFT,[.8,0,0]);for(let i=0;i<4;i++)mk(box(.06,.5,.12),Ms({color:0xd8b020}),SHAFT,[.8,0,0],[i*PI/4,0,0]);
const GEN=new THREE.Group();plant.add(GEN);GEN.position.set(m(10),m(2.2),m(-2));mk(cyl(1.4,1.4,3.6,28).rotateZ(PI/2),Ms({color:0x2f8a52,roughness:.4,metalness:.3}),GEN);mk(box(4,.6,2.6),DSTEEL,GEN,[0,-1.7,0]);
COL.solid(TURB.children[1],null,'dudukan-turbin');
const STEAMP=puffs(plant,10,1.2,0xffffff,.45);

/* ================= SAMPUL ================= */
const cov=new THREE.Scene();cov.add(new THREE.HemisphereLight(0xffffff,0x8a94a0,1.7));{const l=new THREE.DirectionalLight(0xffffff,2.4);l.position.set(m(3),m(6),m(5));cov.add(l)}
{const pr=[];for(let k=0;k<=14;k++){const r=1.7*(1-k/14);pr.push(new THREE.Vector2(m(r),m(.95*(1-Math.pow(r/1.7,2.2)))))}mk(new THREE.LatheGeometry(pr,48),Ms({color:0x7f9a55,roughness:1}),cov);
 const TC=[0xd8483a,0x2f6bd6,0xf2c230,0x3a3f45,0xe8e8e0,0x4a8a3a];for(let i=0;i<26;i++){const a=-.2+i*.11,r=1.05+hash(i+3)*.55;const y=.95*(1-Math.pow(r/1.7,2.2));mk(box(.1+hash(i)*.08,.07,.09),Ms({color:TC[i%6],roughness:.8}),cov,[Math.cos(a)*r,y+.02,Math.sin(a)*r],[hash(i+9),a,hash(i+5)*.5])}
 const PIPE=Ms({color:0xe08a2a,roughness:.5});const WP=[];for(let i=0;i<4;i++){const a=.15+i*.45,r=.45+i*.18;const x=Math.cos(a)*r,z=Math.sin(a)*r,y=.95*(1-Math.pow(r/1.7,2.2));const w=new THREE.Group();w.position.set(m(x),m(y),m(z));cov.add(w);mk(cyl(.045,.045,.3,10),Ms({color:0x2a2c30}),w,[0,.15,0]);mk(cyl(.07,.07,.06,12),Ms({color:0xd8dde2}),w,[0,.32,0]);WP.push(Cm(x,y+.32,z))}
 const BL=Cm(2.25,.0,1.1);WP.push(Cm(2.25,.32,1.1));mk(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(WP),60,m(.035),10),PIPE,cov);
 const b=new THREE.Group();b.position.copy(BL);cov.add(b);mk(box(.36,.32,.36,.03),Ms({color:0x5a6470}),b,[0,.16,0]);mk(cyl(.06,.06,.5,10),Ms({color:0x9aa2aa}),b,[0,.55,0]);mk(cyl(.13,.1,.16,20),Ms({color:0xb8bec6,metalness:.6,roughness:.3}),b,[0,.86,0]);mk(new THREE.SphereGeometry(m(.32),28,20),Ms({color:0xfff2b0,emissive:0xffd040,emissiveIntensity:1.4}),b,[0,1.18,0]);
 const g_=new THREE.Sprite(new THREE.SpriteMaterial({map:smokeTex,color:0xffe070,transparent:true,opacity:.55,depthWrite:false,blending:THREE.AdditiveBlending}));g_.scale.setScalar(m(1.3));g_.position.set(0,m(1.18),0);b.add(g_)}
function coverPose(){cam.position.copy(Cm(3.2,4.6,13.5));cam.fov=34;cam.near=m(.05);cam.far=m(30);cam.updateProjectionMatrix();cam.lookAt(Cm(.5,.5,.3))}

/* ================= SET aktif ================= */
const SETS={hill,sec,plant};
const GR={hill:(x,z)=>m(hillY(x/U,z/U)),sec:()=>0,plant:()=>0};
function useSet(name,withA){const s=SETS[name];if(withA&&A.root.parent!==s)s.add(A.root);if(!withA&&A.root.parent)A.root.parent.remove(A.root);return s}
const headW=()=>{A.root.updateMatrixWorld(true);return A.head.localToWorld(V(0,m(.32),0))};
const gw=(g,x,y,z)=>{g.updateMatrixWorld(true);return g.localToWorld(Cm(x,y,z))};
const camA=()=>{const a=AH();return[a.clone().add(Cm(4.4,1.6,1.1)),a.clone().add(Cm(.1,1.3,-.2)),44]};
const faceCU=()=>{const h=headW(),ry=A.root.rotation.y,f=V(Math.sin(ry),0,Math.cos(ry)),r=V(Math.cos(ry),0,-Math.sin(ry));return[h.clone().addScaledVector(f,m(3.8)).addScaledVector(r,m(.3)).add(V(0,-m(.2),0)),V(h.x,h.y-m(.3),h.z),39]};
const SH=[];const S=(i,f,o)=>SH.push(Object.assign({i,f},o));
// K1 hook: ayah di perumahan, bukit TPA di belakang → pembangkit & jaringan listrik
S(0,0,{set:'hill',a:1,cam:(u)=>{aK();A.gaze=null;A.act('present',u+1,'happy');const [p,t,f]=camA();return[p,t,f]}});
S(0,.5,{set:'hill',cam:(u)=>[gw(PLANT,-60-u*2,30,90),gw(PLANT,20,12,0),44],fx:(u)=>{FX.label('Pembangkit listrik',gw(PLANT,0,21,0),u-.3,150,-110)}});
// K2 Puente Hills, TPA terbesar di AS
S(1,0,{set:'hill',cam:(u)=>[Cm(900-u*10,330,900),Cm(0,60,0),44],fx:(u)=>{FX.label('TPA Puente Hills',Cm(0,150,0),u-.4,150,-110);FX.label('Los Angeles',Cm(-1100,120,-1950),u-1.8,-150,-110)}});
// K3 130 juta ton: truk membuang sampah di puncak
S(2,0,{set:'hill',trucks:1,cam:(u)=>[Cm(30+u*2,166,60),Cm(-12,150,0),42]});
// K4 ±150 m
S(3,0,{set:'hill',cam:(u)=>[Cm(560*HX+200,40,520),Cm(0,70,0),40],fx:(u)=>{FX.label('±150 m',Cm(0,150,0),u-.4,150,-110)}});
// K5 penampang: sampah membusuk → gas
S(4,0,{set:'sec',bubble:1,cam:(u)=>[Cm(.4,2.4,9.2-u*.2),Cm(0,2,0),40],fx:(u)=>{FX.label('Gas',Cm(-.6,2.2,1.5),u-.8,-150,-110)}});
// K6 separuh metana separuh CO₂
S(5,0,{set:'sec',mol:1,cam:(u)=>[Cm(12,2.3,4.2),Cm(12,2,0),40],fx:(u)=>{FX.label('Metana (CH₄)',mols[0].getWorldPosition(V(0,0,0)),u-.3,-150,-110);FX.label('CO₂',mols[1].getWorldPosition(V(0,0,0)),u-1.3,150,-110)}});
// K7 metana = bahan bakar, seperti gas kompor
S(6,0,{set:'sec',stove:1,cam:(u)=>[gw(KIT,.4,1.6,1.4),gw(KIT,0,1.0,0),38]});
// K8 lepas ke udara → bumi makin panas
S(7,0,{set:'hill',esc:1,cam:(u)=>[Cm(700,220,700),Cm(0,140,0),44]});
// K9 sumur-sumur pipa
S(8,0,{set:'hill',cam:(u)=>[gw(HW[0],8-u*.3,4.5,9),gw(HW[0],-6,0,-4),44],fx:(u)=>{FX.label('Sumur gas',gw(HW[0],0,1.6,0),u-.4,150,-110)}});
// K10 disedot vakum lewat pipa → stasiun blower
S(9,0,{set:'hill',cam:(u)=>[gw(STN,-30,14,46),gw(STN,-4,3,0),42],fx:(u)=>{FX.label('Blower vakum',gw(STN,-4,2.8,7.5),u-.4,150,-110)}});
// K11 dibakar di boiler
S(10,0,{set:'plant',cam:(u)=>[gw(BOIL,5.5,3.4,8.8),gw(BOIL,.6,3.0,0),52],fx:(u)=>{FX.label('Boiler',gw(BOIL,0,7.2,0),u-.3,150,-110)}});
// K12 uap memutar turbin → generator
S(11,0,{set:'plant',cam:(u)=>[gw(TURB,3,3.2,9.4),gw(TURB,3,0,0),50],fx:(u)=>{FX.label('Turbin uap',gw(TURB,0,1.6,0),u-.3,-150,-110);FX.label('Generator',gw(GEN,0,1.5,0),u-1.4,150,-110)}});
// K13 ±40 MW
S(12,0,{set:'hill',cam:(u)=>[gw(PLANT,70,24,70),gw(PLANT,30,14,0),42]});
// K14 1 MW ≈ 1.000 rumah
S(13,0,{set:'hill',cam:(u)=>[Cm(BLW[0]+180+u*3,40,BLW[2]+240),Cm(BLW[0]+220,6,BLW[2]+330),44]});
// K15 air limbah + dijual
S(14,0,{set:'hill',cam:(u)=>[gw(WWT,-60,50,-40),gw(WWT,23,0,23),44],fx:(u)=>{FX.label('Pengolahan air limbah',gw(WWT,23,4,23),u-.4,150,-110)}});
// K16 tutup 2013
S(15,0,{set:'hill',cam:(u)=>[Cm(820,160,-620),Cm(0,90,0),44]});
// K17 sampah masih membusuk → gas masih keluar
S(16,0,{set:'sec',bubble:1,cam:(u)=>[Cm(-1.0,2.7,8.6),Cm(0,2.2,0),33]});
// K18 SELAMAT
// K19 CTA

/* ================= render(t) ================= */
SH.forEach(s=>{s.t0=s.f?ST[s.i]+s.f*DUR[s.i]:(s.i===0?0:ST[s.i])});SH.forEach((s,k)=>{s.t1=k<SH.length-1?SH[k+1].t0:TOTAL});
const lineAt=t=>{for(let i=N-1;i>=0;i--)if(t>=ST[i]-.03)return i;return 0};
const nsh=v=>v<0?v:v+.36;
const FOVK=.72;/* 16:9: fov potret dipersempit supaya subjek tetap besar */
function render(t){t=cl(t,0,TOTAL-1e-3);
 let k=SH.findIndex(s=>t>=s.t0&&t<s.t1);if(k<0)k=SH.length-1;const sh=SH[k],u=t-sh.t0,T=sh.t1-sh.t0;
 const sc=useSet(sh.set,!!sh.a);A.gaze=null;
 // truk & sampah segar hanya saat masa operasi
 TRK.forEach((tr,i)=>{tr.visible=!!sh.trucks;tr.userData.body.rotation.x=sh.trucks?-.5*e3(cl((u-.5-i*.8)/1.2,0,1)):0});trash.im.visible=!!sh.trucks;
 // suar & asap pembangkit
 FLARE.forEach((s,i)=>{const ph=(t*.8+i/8)%1;s.position.copy(Cm(14+(hash(i)-.5)*.8,14.5+ph*4,(hash(i+1)-.5)*.8));s.scale.setScalar(m(2.4*(1-ph)+.5));s.material.opacity=.8*(1-ph)});
 PST.forEach((s,i)=>{const ph=(t*.15+i/10)%1;s.position.copy(Cm(-14+ph*10,48+ph*30,-6));s.scale.setScalar(m(6+ph*14));s.material.opacity=.4*(1-ph)});
 // metana lepas (K8)
 ESC.forEach((s,i)=>{const ph=(t*.2+i/16)%1;s.visible=!!sh.esc;const a=hash(i+5)*PI*2,r=hash(i+6)*300;s.position.copy(Cm(Math.cos(a)*r*HX,hillY(Math.cos(a)*r*HX,Math.sin(a)*r)+ph*120,Math.sin(a)*r));s.scale.setScalar(m(30+ph*60));s.material.opacity=.5*(1-ph)*Math.min(1,ph*4)});
 // gelembung gas naik menuju lubang sumur
 bub.im.visible=!!sh.bubble;if(sh.bubble)bub.set(q=>{const ph=(t*.25+hash(q+40))%1,x0=-3.2+hash(q+41)*6.4,y0=.2+hash(q+42)*1.2;const x=lerp(x0,1.2+(hash(q+43)-.5)*.2,e3(ph)),y=lerp(y0,.5+hash(q+44)*2.8,ph);const p=Cm(x,y,1.5);p.s=ph>.95?1e-4:1;return p});
 // molekul berputar
 mols.forEach((g,i)=>{g.position.set(m(-1.5+(i%4)*1.0),m((Math.floor(i/4)-.5)*1.0+.05*Math.sin(t+i)),m(.1*Math.cos(t+i)));g.rotation.set(t*.5+i,t*.4,0);g.scale.setScalar(sh.mol?e3(cl((u-i*.1)/.6,0,1))+1e-4:1)});
 STOVE.userData.setFlame(sh.stove?e3(cl(u/.6,0,1)):0,t);
 // turbin & generator berputar, uap
 SHAFT.rotation.x=t*2.2;STEAMP.forEach((s,i)=>{const ph=(t*.4+i/10)%1;s.position.copy(Cm(2+(hash(i)-.5)*.6,9.5+ph*1.5,-2));s.scale.setScalar(m(.8+ph*1.5));s.material.opacity=.4*(1-ph)});WIN.material.emissiveIntensity=1+.3*Math.sin(t*9);
 let [pos,tg,fov]=sh.cam(u,T);cam.position.copy(pos);cam.fov=(fov||40)*FOVK;cam.near=m(.05);cam.updateProjectionMatrix();cam.lookAt(tg);autoNear(cam,tg,U);
 sh.cam(u,T);
 LQ.update(t);
 if(window.__cover){coverPose();R.setClearColor(0,0);R.render(cov,cam);FX.begin();FX.end();return}
 R.render(sc,cam);
 FX.begin();
 checkCast(THREE,C,sc,GR[sh.set],{U,t,shot:k});
 COL.check(sc,cam,{t,shot:k,ground:GR[sh.set]});
 if(A.root.parent===sc){const tp=[];for(const x_ of[-8,8])for(const y_ of[2,21])for(const z_ of[-5,5])tp.push(A.torso.localToWorld(V(x_,y_,z_)));FX.avoidPts(tp,6);
 const hc=A.H.head.localToWorld(V(0,0,0)),Rw=A.H.head.localToWorld(V(A.H.R,0,0)).distanceTo(hc),cr=V(1,0,0).applyQuaternion(cam.quaternion),cu=V(0,1,0).applyQuaternion(cam.quaternion);
 FX.avoidPts([hc.clone().addScaledVector(cr,-1.2*Rw),hc.clone().addScaledVector(cr,1.2*Rw),hc.clone().addScaledVector(cu,1.45*Rw),hc.clone().addScaledVector(cu,-1.3*Rw)],18,true);const ep=[];for(const x_ of[-7,-1.5])for(const y_ of[13,19])ep.push(A.torso.localToWorld(V(x_,y_,5)));FX.avoidPts(ep,8,true)}
 const li=lineAt(t),lu=t-ST[li];
 FX.stage(D.problems[li],li===0?D.hook:D.chips[li],li===0?'*':D.stageKeys[li],lu,DUR[li]+.3);
 let kY;if(A.root.parent===sc){const hc=A.H.head.localToWorld(V(0,0,0)),Rw=A.H.head.localToWorld(V(A.H.R,0,0)).distanceTo(hc),cu=V(0,1,0).applyQuaternion(cam.quaternion);
  const top=FX.project(hc.clone().addScaledVector(cu,1.6*Rw)).y,bot=FX.project(hc.clone().addScaledVector(cu,-1.4*Rw)).y;/*16:9: subtitle tetap di bawah*/void top,bot}
 FX.karaoke(L[li],D.keys[li],cl(lu/DUR[li],0,1),kY);
 if(sh.fx)sh.fx(u,T);
 FX.flash(u,k>0?.18:0);FX.end()}
window.__dbg={A,C,U};window.__COL=COL;window.__C=C;window.__SH=SH.map(s=>[s.t0,s.t1,s.i,s.set]);window.__render=render;window.__TOTAL=TOTAL;render(0);window.__ready=1;
</script></body></html>
