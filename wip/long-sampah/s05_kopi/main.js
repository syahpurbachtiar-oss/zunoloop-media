
/* ---------- BUS TINGKAT MERAH LONDON (11 × 2,55 × 4,4 m), haluan +x, ban di y=0 ---------- */
const RED=Ms({color:0xd42a22,roughness:.4,metalness:.1}),DARKG=Ms({color:0x3a4a58,roughness:.1,metalness:.5}),BLK=Ms({color:0x16181b,roughness:.6});
function bus(parent){const g=new THREE.Group();parent.add(g);
 mk(box(11,3.9,2.55,.25),RED,g,[0,2.35,0]);mk(box(10.9,.35,2.4,.1),BLK,g,[0,.45,0]);
 for(const sd of[-1,1]){for(let i=0;i<6;i++){mk(box(1.35,.8,.04),DARKG,g,[-4.1+i*1.55,2.0,sd*1.28]);mk(box(1.45,.8,.04),DARKG,g,[-4.25+i*1.7,3.45,sd*1.28])}mk(box(10.6,.08,.05),Ms({color:0xe8e8e2}),g,[0,2.65,sd*1.285])}
 mk(box(.04,1.5,2.2),DARKG,g,[5.5,1.95,0]);mk(box(.04,.95,2.2),DARKG,g,[5.5,3.4,0]);mk(box(.04,.95,2.2),DARKG,g,[-5.5,3.4,0]);
 mk(box(.05,.28,1.4),Ms({color:0x111,emissive:0xffb020,emissiveIntensity:.5}),g,[5.51,3.98,0]);/* papan tujuan (oranye, polos) */
 mk(box(.05,1.9,.9),DARKG,g,[4.6,1.4,1.29]);mk(box(1.0,1.9,.05),DARKG,g,[.3,1.4,1.29]);/* pintu depan & tengah (sisi kiri jalan = +z) */
 for(const [x,sd] of[[3.6,1],[3.6,-1],[-3.4,1],[-3.4,-1]]){mk(cyl(.5,.5,.32,28),AS.MAT.rubber,g,[x,.5,sd*1.1],[PI/2,0,0]);mk(cyl(.3,.3,.33,20),STEEL,g,[x,.5,sd*1.1],[PI/2,0,0])}
 for(const sd of[-1,1]){mk(box(.06,.18,.4),Ms({color:0xfff4d8,emissive:0xfff4d8,emissiveIntensity:.5}),g,[5.52,.9,sd*.9]);mk(box(.06,.25,.25),Ms({color:0xc81e1e,emissive:0x7a0d0d,emissiveIntensity:.5}),g,[-5.52,1.0,sd*1.05])}
 const tank=new THREE.Group();tank.position.set(m(1.2),m(.75),m(1.05));g.add(tank);mk(box(1.2,.5,.5,.06),BLK,tank);mk(cyl(.06,.06,.08,12),STEEL,tank,[.3,.3,.12]);/* tangki solar sisi trotoar, tutup pengisian */
 g.userData.fill=()=>tank.localToWorld(Cm(.3,.35,.16));
 COL.solid(g.children[0],null,'bus');return g}
// mobil boks putih pengumpul ampas (5,5 × 2,1 × 2,3 m), haluan +x
function van(parent){const g=new THREE.Group();parent.add(g);const W=Ms({color:0xf2f3f0,roughness:.4});mk(box(3.6,2.1,2.1,.1),W,g,[-.9,1.45,0]);mk(box(1.8,1.5,2.0,.25),W,g,[1.75,1.15,0]);mk(box(.6,.6,1.9),DARKG,g,[2.4,1.6,0],[0,0,-.5]);
 mk(box(3.62,.25,2.12),Ms({color:0x3a7a3a,roughness:.5}),g,[-.9,1.0,0]);/* garis hijau polos */
 for(const [x,sd] of[[1.8,1],[1.8,-1],[-1.9,1],[-1.9,-1]]){mk(cyl(.38,.38,.26,24),AS.MAT.rubber,g,[x,.38,sd*.95],[PI/2,0,0]);mk(cyl(.22,.22,.27,16),STEEL,g,[x,.38,sd*.95],[PI/2,0,0])}
 return g}
// karung ampas (karung cokelat ±25 kg)
const SACKM=Ms({color:0x7a5a3a,roughness:.95});function sack(parent){const s=mk(new RBG(m(.55),m(.32),m(.38),3,m(.1)),SACKM,parent);return s}
const GROUNDS=Ms({color:0x3b2416,roughness:.95});

/* ================= SET 1: JALAN LONDON (mendung) ================= */
const city=outdoor('#b7c3cf','#e3e7ea',90,700);AS.sun(city,[-60,90,70],80,1.6);AS.ground(city,1500,'dirt');
AS.road(city,-150,0,150,0,8);AS.paving(city,0,7,300,6,'#c9c6bf');AS.paving(city,0,-7,300,6,'#c9c6bf');
for(const sd of[-1,1])mk(box(300,.15,.25),Ms({color:0xbdb9b0,roughness:.9}),city,[0,.075,sd*4.1]);/* kerb */
AS.houseRow(city,{x0:-60,z:15,n:14,w:8.6,d:10,palette:['#b5654a','#c98a5a','#e8dccb','#a65440','#d9c9b0','#8a5a44']});
AS.houseRow(city,{x0:-60,z:-15,n:14,w:8.6,d:10,palette:['#d9c9b0','#a65440','#c98a5a','#e8dccb','#b5654a']});
// kedai kopi di lantai dasar (etalase kaca + kanopi hijau + meja luar)
const CAFE=new THREE.Group();CAFE.position.set(m(-4.3),0,m(9.95));city.add(CAFE);
mk(box(7,3.0,.1),DARKG,CAFE,[0,1.6,0]);mk(box(7.4,.6,.15),Ms({color:0x1f4a33,roughness:.6}),CAFE,[0,3.4,.05]);
const sign=ctex(512,64,(c,w,h)=>{c.fillStyle='#1f4a33';c.fillRect(0,0,w,h);c.fillStyle='#f2e6c8';c.font='bold 40px sans-serif';c.textAlign='center';c.fillText('KOPI',w/2,46)});mk(new THREE.PlaneGeometry(m(4),m(.5)),Ms({map:sign}),CAFE,[0,3.4,.13]);
{const aw=mk(box(7.2,.06,1.4),Ms({color:0x2a6b45,roughness:.6}),CAFE,[0,3.0,-.7]);aw.rotation.x=.25}
const tables=[];for(const x of[-2.2,0,2.2]){const t_=new THREE.Group();t_.position.set(m(x),0,m(-1.6));CAFE.add(t_);mk(cyl(.35,.35,.03,24),Ms({color:0x2a2a2a}),t_,[0,.74,0]);mk(cyl(.03,.03,.72,8),STEEL,t_,[0,.37,0]);mk(cyl(.2,.2,.02,16),STEEL,t_,[0,.01,0]);
 for(const a of[0,2.1,4.2]){const c=mk(new THREE.CylinderGeometry(m(.045),m(.035),m(.09),16,1,true),Ms({color:0xf6f3ee,roughness:.5,side:THREE.DoubleSide}),t_,[Math.cos(a)*.18,.8,Math.sin(a)*.18]);mk(new THREE.CircleGeometry(m(.043),16).rotateX(-PI/2),Ms({color:0x3b2416}),t_,[Math.cos(a)*.18,.83,Math.sin(a)*.18])}tables.push(t_)}
// tempat sampah ampas di depan kedai + karung
const binG=new THREE.Group();binG.position.set(m(1.4),0,m(8.6));city.add(binG);mk(box(.6,1.0,.7,.05),Ms({color:0x5a3a24,roughness:.7}),binG,[0,.55,0]);mk(box(.64,.06,.74),Ms({color:0x3a2416}),binG,[0,1.08,0]);for(const x of[-.2,.2])mk(cyl(.08,.08,.05,12),AS.MAT.rubber,binG,[x,.08,-.3],[0,0,PI/2]);
const sacks=[];for(let i=0;i<4;i++){const s=sack(city);s.position.set(m(2.4+i*.6),m(.19),m(4.8));COL.item(s,[-m(.12),0,0],[m(.12),0,0],m(.14),'karung-ampas');sacks.push(s)}
const bv=van(city);bv.position.set(m(4.6),m(.05),m(2.0));
const gt=AS.garbageTruck(city);gt.position.set(m(-22),m(.05),m(2));gt.rotation.y=PI/2;
const B1=bus(city);B1.position.set(m(-9),m(.05),m(2.0));/* bus berhenti di halte (lajur dekat) */
const B2=bus(city);B2.position.set(m(30),m(.05),m(-2.0));B2.rotation.y=PI;
// halte
{const h=new THREE.Group();h.position.set(m(-8),0,m(5.2));city.add(h);for(const x of[-1.4,1.4])mk(cyl(.04,.04,2.5,8),STEEL,h,[x,1.25,.5]);mk(box(3.2,.06,1.2),GLASS({opacity:.45}),h,[0,2.5,0]);mk(box(3.0,1.8,.03),GLASS({opacity:.25}),h,[0,1.3,1.0])}
// depo bus: pompa solar B20 (K12)
const PUMP=new THREE.Group();PUMP.position.set(m(-7.8),0,m(4.6));city.add(PUMP);mk(box(.7,1.7,.5,.05),Ms({color:0x2f6b3a,roughness:.5}),PUMP,[0,.85+.05,0]);mk(box(.5,.3,.02),Ms({color:0x112,emissive:0x2aff8a,emissiveIntensity:.4}),PUMP,[0,1.35,.26]);
const nozzle=new THREE.Group();city.add(nozzle);mk(box(.08,.2,.06),BLK,nozzle,[0,0,0]);mk(cyl(.015,.015,.18,8),STEEL,nozzle,[0,-.05,.1],[PI/2.4,0,0]);const hoseM=mk(cyl(.02,.02,1,8),BLK,city);

/* ================= SET 2: DALAM KEDAI (meja bar, mesin espresso, knock box ampas) ================= */
const cafe=hall(8,6,3.2,0xefe4d4,false);
const bar=new THREE.Group();bar.position.set(0,0,m(-1));cafe.add(bar);COL.solid(mk(box(3.2,1.0,.7,.02),Ms({color:0x5a3a24,roughness:.7}),bar,[0,.52,0]),null,'meja-bar');mk(box(3.3,.05,.75),Ms({color:0x2a2a2a,roughness:.4}),bar,[0,1.045,0]);
const ESP=new THREE.Group();ESP.position.set(m(-.6),m(1.07),m(-.1));bar.add(ESP);mk(box(.8,.45,.5,.03),STEEL,ESP,[0,.225,0]);for(const x of[-.2,.2]){mk(cyl(.04,.04,.06,12),DSTEEL,ESP,[x,.12,.27]);mk(box(.1,.03,.16),BLK,ESP,[x,.09,.34])}mk(box(.78,.03,.2),DSTEEL,ESP,[0,.02,.36]);
const KB=new THREE.Group();KB.position.set(m(.4),m(1.07),m(.05));bar.add(KB);mk(box(.22,.16,.22,.01),Ms({color:0x4a4e54,roughness:.5}),KB,[0,.08,0]);mk(box(.19,.005,.19),GROUNDS,KB,[0,.15,0]);
for(let i=0;i<6;i++)mk(cyl(.035,.035,.012,16),GROUNDS,KB,[(i%3-1)*.06,.16,(Math.floor(i/3)-.5)*.07]);/* bongkah ampas dari portafilter */
const BUK=new THREE.Group();BUK.position.set(m(1.1),0,m(-.2));cafe.add(BUK);mk(cyl(.25,.22,.5,24,true),Ms({color:0x3a7a3a,roughness:.6,side:THREE.DoubleSide}),BUK,[0,.27,0]);mk(new THREE.CircleGeometry(m(.235),24).rotateX(-PI/2),GROUNDS,BUK,[0,.45,0]);mk(new THREE.CircleGeometry(m(.22),24).rotateX(-PI/2),Ms({color:0x2a5a2a}),BUK,[0,.025,0]);
for(let i=0;i<8;i++)mk(new THREE.CylinderGeometry(m(.045),m(.035),m(.1),16),Ms({color:0xf6f3ee}),bar,[.9+(i%4)*.1,1.12+Math.floor(i/4)*.1,.1]);

/* ================= SET 3: PABRIK/PENAMPANG (studio) ================= */
const sec=new THREE.Scene();sec.background=new THREE.Color(0xd2d8de);sec.add(new THREE.HemisphereLight(0xffffff,0x8a95a0,1.6));AS.sun(sec,[-6,12,10],14,2.0);
mk(new THREE.PlaneGeometry(m(60),m(30)).rotateX(-PI/2),Ms({...PO,color:0x9aa5b0,roughness:.9}),sec,[8,0,0]).castShadow=false;
// pengering sabuk (belt dryer) 6 m: konveyor + terowongan berdinding depan kaca, ampas bergerak & uap air keluar
const DRY=new THREE.Group();DRY.position.set(m(-6),0,0);sec.add(DRY);const belt=conveyor(DRY,[-3,1.0,0],[3,1.0,0],{w:.9,legs:[.6,3,5.4],name:'sabuk-pengering'});
{const SH_=Ms({color:0xb8c0c6,roughness:.4,metalness:.5});mk(box(5,.06,1.3),SH_,DRY,[0,1.9,0]);mk(box(5,.9,.05),SH_,DRY,[0,1.45,-.63]);mk(box(5,.9,.04),GLASS({opacity:.18}),DRY,[0,1.45,.63]);for(const x of[-2,0,2])mk(cyl(.14,.14,.5,16),SH_,DRY,[x,2.15,0])}
/*butiran: ampas kopi padat di sabuk*/const beltG=dots(DRY,160,new THREE.DodecahedronGeometry(m(.03),0),GROUNDS);
const steam=puffs(sec,12,.35,0xffffff,.5);
// butir ampas diperbesar (penampang) berisi tetes minyak 15–20 %
const GR1=new THREE.Group();GR1.position.set(m(0),m(1.2),0);sec.add(GR1);mk(new THREE.SphereGeometry(m(.5),40,28,0,PI*1.5),Ms({color:0x4a2e1c,roughness:.95,side:THREE.DoubleSide}),GR1,null,null,[1,.85,1]);
mk(new THREE.CircleGeometry(m(.5),40,0,PI/2).rotateY(0),Ms({color:0x6a4a32,roughness:.9,side:THREE.DoubleSide}),GR1,null,null,[1,.85,1]);mk(new THREE.CircleGeometry(m(.5),40,PI/2,PI/2).rotateY(PI/2),Ms({color:0x6a4a32,roughness:.9,side:THREE.DoubleSide}),GR1,null,null,[1,.85,1]);
const OILM=Ms({color:0xd89a28,roughness:.15,transparent:true,opacity:.85});const drops=[];for(let i=0;i<14;i++){const a=hash(i+70)*PI*.5,r=.15+hash(i+71)*.28,y=(hash(i+72)-.5)*.6;drops.push(mk(new THREE.SphereGeometry(m(.035+hash(i+73)*.03),14,10),OILM,GR1,[Math.cos(a)*r*.98+.02,y*.85,Math.sin(a)*r*.98+.02]))}
// bejana ekstraksi (kaca): ampas + pelarut; uap pelarut ke kondensor; minyak ke labu
const EXT=new THREE.Group();EXT.position.set(m(5),0,0);sec.add(EXT);mk(cyl(.5,.5,1.6,32,true),GLASS({opacity:.25}),EXT,[0,1.3,0]);mk(cyl(.5,.5,.04,32),STEEL,EXT,[0,.5,0]);mk(cyl(.52,.52,.06,32),STEEL,EXT,[0,2.12,0]);for(const a of[0,2.1,4.2])mk(cyl(.04,.04,.5,8),STEEL,EXT,[Math.cos(a)*.45,.25,Math.sin(a)*.45]);
const solv=LQ.body(m(.96),m(1.2),m(.96),{color:0xe8f0d8,opacity:.35,shape:'cyl'});solv.mesh.position.y=m(.53);EXT.add(solv.mesh);
/*butiran: ampas kopi padat terendam pelarut*/const extG=dots(EXT,90,new THREE.DodecahedronGeometry(m(.03),0),GROUNDS);extG.set(q=>{const a=hash(q+80)*PI*2,r=Math.sqrt(hash(q+81))*.4;const p=Cm(Math.cos(a)*r,.56+hash(q+82)*.4,Math.sin(a)*r);return p});
AS.pipe(EXT,[[0,2.15,0],[0,2.6,0],[1.5,2.6,0],[1.5,2.2,0]],.05,STEEL);const cond=mk(cyl(.18,.18,.8,24),Ms({color:0x9fc4d8,roughness:.3,metalness:.3}),EXT,[1.5,1.8,0]);
const vap=puffs(sec,10,.18,0xe8f4ff,.5);
const FLASK=new THREE.Group();FLASK.position.set(m(7.2),0,m(.6));sec.add(FLASK);mk(cyl(.3,.3,.02,24),STEEL,FLASK,[0,.86,0]);mk(box(.8,.04,.8),STEEL,FLASK,[0,.84,0]);for(const sx of[-1,1])for(const sz of[-1,1])mk(cyl(.025,.025,.84,8),STEEL,FLASK,[sx*.35,.42,sz*.35]);
mk(new THREE.SphereGeometry(m(.22),28,20),GLASS({opacity:.3}),FLASK,[0,1.1,0]);mk(cyl(.05,.05,.25,16,true),GLASS({opacity:.3}),FLASK,[0,1.4,0]);
const oilF=LQ.body(m(.34),m(.22),m(.34),{color:0x5a2e10,opacity:.92,shape:'cyl'});oilF.mesh.position.y=m(.9);FLASK.add(oilF.mesh);AS.pipe(EXT,[[0,.55,.0],[0,.3,0],[1.5,.3,0],[1.9,.3,.6],[1.9,1.75,.6],[2.2,1.75,.6],[2.2,1.55,.6]],.03,STEEL,false);
// tabung campuran B20 (80 % solar kuning muda + 20 % komponen bio cokelat keemasan)
const B20=new THREE.Group();B20.position.set(m(10.5),0,0);sec.add(B20);mk(cyl(.4,.4,2.0,32,true),GLASS({opacity:.22}),B20,[0,1.1,0]);mk(cyl(.42,.42,.08,32),STEEL,B20,[0,.06,0]);mk(cyl(.42,.42,.06,32),STEEL,B20,[0,2.12,0]);
const dsl=LQ.body(m(.78),m(1.5),m(.78),{color:0xf2e28a,opacity:.7,shape:'cyl'});dsl.mesh.position.y=m(.11);B20.add(dsl.mesh);const bio=LQ.body(m(.78),m(.38),m(.78),{color:0xb86a1a,opacity:.8,shape:'cyl'});bio.mesh.position.y=m(1.62);B20.add(bio.mesh);
for(let k=1;k<10;k++)mk(box(.06,.008,.01),BLK,B20,[.4,.1+k*.19,0]);
// 6 tangki IBC 1.000 L (6.000 L minyak kopi)
const IBC=[];for(let i=0;i<6;i++){const g=new THREE.Group();g.position.set(m(14+(i%3)*1.3),0,m(Math.floor(i/3)*1.4-.7));sec.add(g);mk(box(1.2,.15,1.0),Ms({color:0x2a2f36}),g,[0,.075,0]);mk(box(1.1,1.0,.95,.06),Ms({color:0xf4f4ef,roughness:.3,transparent:true,opacity:.75}),g,[0,.66,0]);
 const o=LQ.body(m(1.0),m(.85),m(.85),{color:0x5a2e10,opacity:.85});o.mesh.position.y=m(.2);g.add(o.mesh);for(const sd of[-1,1]){for(let k=0;k<4;k++)mk(box(.02,1.05,.02),STEEL,g,[-.54+k*.36,.66,sd*.49]);mk(box(1.12,.02,.02),STEEL,g,[0,1.17,sd*.49]);mk(box(1.12,.02,.02),STEEL,g,[0,.66,sd*.49])}IBC.push({g,o})}
// Coffee Logs: briket silinder cokelat gelap (Ø6 × 20 cm) ditumpuk
const LOGS=new THREE.Group();LOGS.position.set(m(19.5),0,0);sec.add(LOGS);mk(box(1.2,.14,1.0),Ms({color:0xb08a5a,roughness:.9}),LOGS,[0,.07,0]);
const logG=new THREE.CylinderGeometry(m(.03),m(.03),m(.2),16).rotateZ(PI/2);const logs=[];for(let i=0;i<60;i++){const l=mk(logG,Ms({color:0x3a2618,roughness:.95}),LOGS,[-.4+(i%5)*.21,.17+Math.floor(i/15)*.062,-.42+Math.floor(i/5)%3*.062+Math.floor(i/15)*0]);logs.push(l)}
logs.forEach((l,i)=>{const row=Math.floor(i/15),k=i%15;l.position.set(m(-.42+(k%5)*.21),m(.17+row*.062),m(-.36+Math.floor(k/5)*.062*1.0+0))});
/*butiran: tumpukan sisa ampas kering (padat)*/const heap=dots(sec,900,new THREE.DodecahedronGeometry(m(.018),0),Ms({color:0x5a3a26,roughness:.95}));heap.set(q=>{const a=hash(q+90)*PI*2,r=Math.sqrt(hash(q+91))*.7;const p=Cm(17.6+Math.cos(a)*r,.03+(1-r/.7)*.45*hash(q+92),Math.sin(a)*r);return p});

/* ================= SAMPUL ================= */
const cov=new THREE.Scene();cov.add(new THREE.HemisphereLight(0xffffff,0x8a94a0,1.7));{const l=new THREE.DirectionalLight(0xffffff,2.4);l.position.set(m(10),m(14),m(12));cov.add(l)}
{const b=bus(cov);b.rotation.y=-.5}
function coverPose(){cam.position.copy(Cm(11,4.5,15));cam.fov=34;cam.near=m(.5);cam.far=m(200);cam.updateProjectionMatrix();cam.lookAt(Cm(0,2.2,0))}

/* ================= SET aktif ================= */
const SETS={city,cafe,sec};
const GR={city:()=>m(.03),cafe:()=>m(.02),sec:()=>m(0)};
function useSet(name,withA){const s=SETS[name];if(withA&&A.root.parent!==s)s.add(A.root);if(!withA&&A.root.parent)A.root.parent.remove(A.root);return s}
let curSet='city';const aY=(x,z,ry,y)=>{const yy=y??GR[curSet](m(x),m(z))/U;A.root.position.set(m(x),m(yy),m(z));A.root.rotation.y=ry};
const headW=()=>{A.root.updateMatrixWorld(true);return A.head.localToWorld(V(0,m(.32),0))};
const gw=(g,x,y,z)=>{g.updateMatrixWorld(true);return g.localToWorld(Cm(x,y,z))};
const aK=()=>aY(-4.2,6.6,1.15);
const camA=()=>[Cm(.4,1.75,8.6),Cm(-4.6,1.25,6.0),44];
const faceCU=()=>{const h=headW(),ry=A.root.rotation.y,f=V(Math.sin(ry),0,Math.cos(ry)),r=V(Math.cos(ry),0,-Math.sin(ry));return[h.clone().addScaledVector(f,m(3.2)).addScaledVector(r,m(.3)).add(V(0,-m(.2),0)),V(h.x,h.y-m(.3),h.z),39]};
const SH=[];const S=(i,f,o)=>SH.push(Object.assign({i,f},o));
// K1 hook: ayah di trotoar, bus merah di halte → punch-in ke bus
S(0,0,{set:'city',a:1,cam:(u)=>{aK();A.act('point',u+1,'happy');A.gaze=gw(B1,0,2,0);const [p1,t1,f1]=camA(),k=e3(cl((u-.8)/1.5,0,1));return[p1.clone().lerp(gw(B1,7,2.6,6.2),k),t1.clone().lerp(gw(B1,0,2.2,0),k),lerp(f1,42,k)]},fx:(u)=>{FX.label('Bus London',gw(B1,2,4.4,0),u-1.6,150,-110)}});
// K2 2,3 cangkir/hari (meja luar kedai)
S(1,0,{set:'city',cam:(u)=>[gw(tables[1],.7+u*.03,1.45,-.95),gw(tables[1],0,.78,0),40],fx:(u)=>{FX.label('Kopi',gw(tables[1],.18,.86,0),u-.4,150,-110)}});
// K3 200.000 ton/tahun → truk sampah (TPA)
S(2,0,{set:'city',cam:(u)=>[Cm(-38+u*.2,5,9.2),Cm(-21,1.6,1.5),44],fx:(u)=>{FX.label('Truk sampah',gw(gt,0,3.5,0),u-.4,150,-110)}});
// K4 2017: jalan London wide
S(3,0,{set:'city',cam:(u)=>[Cm(18-u*.5,8,8.5),Cm(-4,2,-1),44],fx:(u)=>{FX.label('London',Cm(-20,10,15),u-.4,-150,-110)}});
// K5 dikumpulkan dari kedai: knock box ampas → karung → mobil boks
S(4,0,{set:'cafe',cam:(u)=>[gw(KB,.25,1.0,1.7),gw(KB,-.4,0,-.1),44],fx:(u)=>{FX.label('Ampas kopi',gw(KB,0,.16,0),u-.4,150,-110)}});
S(4,.5,{set:'city',sacks:1,cam:(u)=>[Cm(-.6,1.7,3.6),Cm(3.4,.5,4.6),42],fx:(u)=>{FX.label('Karung ampas',gw(sacks[0],0,.3,0),u-.3,150,-110)}});
// K6 dikeringkan (pengering sabuk)
S(5,0,{set:'sec',dry:1,cam:(u)=>[Cm(-4.5+u*.2,2.4,4.2),Cm(-6,1.3,0),40],fx:(u)=>{FX.label('Pengering',Cm(-6,2.0,.6),u-.3,150,-110)}});
// K7 15–20 % minyak (butir ampas diperbesar)
S(6,0,{set:'sec',cam:(u)=>[Cm(1.0+u*.03,1.6,1.6),Cm(0,1.15,0),38],fx:(u)=>{FX.label('Butir ampas (diperbesar)',Cm(-.3,1.55,.2),u-.4,-150,-110);FX.label('Minyak',drops[3].localToWorld(V(0,0,0)),u-2.0,150,-110)}});
// K8 ekstraksi pelarut + penguapan
S(7,0,{set:'sec',ext:1,cam:(u)=>[Cm(7.0,2.2,4.2-u*.05),Cm(5.6,1.4,0),42],fx:(u)=>{FX.label('Pelarut',gw(EXT,.2,1.2,.45),u-.4,-150,-110);FX.label('Uap pelarut',gw(EXT,1.5,2.4,0),u-2.4,150,-110)}});
// K9 minyak kopi (labu)
S(8,0,{set:'sec',cam:(u)=>[gw(FLASK,.7,1.5,1.5),gw(FLASK,0,1.05,0),36],fx:(u)=>{FX.label('Minyak kopi',gw(FLASK,0,1.0,.15),u-.3,150,-110)}});
// K10 diolah jadi komponen biodiesel (minyak kopi + minyak lain → tangki)
S(9,0,{set:'sec',mix:1,cam:(u)=>[Cm(12.5,2.6,4.4),Cm(10.2,1.2,0),42],fx:(u)=>{FX.label('Komponen bio',gw(B20,0,1.8,.4),u-.6,-150,-110)}});
// K11 B20
S(10,0,{set:'sec',mix:1,cam:(u)=>[Cm(12.4,1.7,3.6),Cm(10.5,1.15,0),40],fx:(u)=>{FX.label('20% bio',gw(B20,.3,1.8,.35),u-1.0,150,-110);FX.label('80% solar',gw(B20,.3,.8,.35),u-2.2,150,-110)}});
// K12 tanpa modifikasi: bus diisi di pompa
S(11,0,{set:'city',fuel:1,cam:(u)=>[Cm(-4.6,2.0,6.8),Cm(-7.6,1.1,3.4),40],fx:(u)=>{FX.label('Tangki solar bus',B1.userData.fill(),u-.6,150,-110)}});
// K13 6.000 liter (6 IBC)
S(12,0,{set:'sec',cam:(u)=>[Cm(17.6-u*.1,3.0,4.6),Cm(15.3,.8,0),42],fx:(u)=>{FX.label('6 × 1.000 L',Cm(15.3,1.5,-.7),u-.6,150,-110)}});
// K14 1 bus setahun: bus lewat
S(13,0,{set:'city',drive:1,cam:(u)=>[Cm(4,2.2,6.5),Cm(-2,2,1),44]});
// K15 sisa ampas ±80 % tidak dibuang
S(14,0,{set:'sec',cam:(u)=>[Cm(18.6,2.0,3.2-u*.05),Cm(17.6,.3,0),40],fx:(u)=>{FX.label('Sisa ampas kering',Cm(17.6,.5,0),u-.4,-150,-110)}});
// K16 Coffee Logs
S(15,0,{set:'sec',cam:(u)=>[gw(LOGS,.9,1.1,1.4-u*.04),gw(LOGS,0,.3,0),38],fx:(u)=>{FX.label('Coffee Logs',gw(LOGS,0,.42,-.2),u-.4,150,-110)}});
// K17 ingat: tetap 80 % solar
S(16,0,{set:'sec',mix:1,cam:(u)=>[Cm(11.2,1.8,2.9),Cm(10.5,1.0,0),40],fx:(u)=>{FX.label('80% solar',gw(B20,.3,.8,.35),u-.8,150,-110);FX.chip('SEBAGIAN BUS',gw(B20,0,2.4,0),u-2.4,'info')}});
// K18 SELAMAT
// K19 CTA

/* ================= render(t) ================= */
SH.forEach(s=>{s.t0=s.f?ST[s.i]+s.f*DUR[s.i]:(s.i===0?0:ST[s.i])});SH.forEach((s,k)=>{s.t1=k<SH.length-1?SH[k+1].t0:TOTAL});
const lineAt=t=>{for(let i=N-1;i>=0;i--)if(t>=ST[i]-.03)return i;return 0};
const nsh=v=>v<0?v:v+.36;
const RT=r=>Math.max(1,Math.round(r*TOTAL))/TOTAL;
const FOVK=.72;/* 16:9: fov potret dipersempit supaya subjek tetap besar */
function render(t){t=cl(t,0,TOTAL-1e-3);
 let k=SH.findIndex(s=>t>=s.t0&&t<s.t1);if(k<0)k=SH.length-1;const sh=SH[k],u=t-sh.t0,T=sh.t1-sh.t0;
 curSet=sh.set;const sc=useSet(sh.set,!!sh.a);A.gaze=null;
 // bus kedua melaju di lajur seberang (K14 bus lewat lajur dekat)
 B2.position.x=m(30-((t*6)%80));PUMP.visible=!!sh.fuel;
 B1.position.set(m(sh.drive?-14+u*3.2:-9),m(.05),m(2.0));B1.position.x=sh.fuel?m(-8.6):B1.position.x;
 // karung dimuat ke mobil boks (K5b): satu-satu masuk lewat pintu belakang
 // nosel pompa di lubang tangki bus (K12)
 {const f=B1.userData.fill();nozzle.visible=hoseM.visible=!!sh.fuel;nozzle.position.copy(f).add(Cm(0,.05,.08));const a=gw(PUMP,0,1.0,-.26),d=nozzle.position.clone().sub(a);hoseM.position.copy(a.clone().add(nozzle.position).multiplyScalar(.5));hoseM.scale.y=d.length()/U;hoseM.quaternion.setFromUnitVectors(V(0,1,0),d.normalize())}
 // pengering: ampas bergerak di sabuk, uap air keluar cerobong
 beltG.set(q=>{const s=((t*.35+hash(q+100)*6)%6),lat=(hash(q+101)-.5)*.8;const p=Cm(-3+s,1.0+.03,lat);p.s=.8+hash(q+102)*.6;return p});
 steam.forEach((s,i)=>{const ph=(t*.4+i/12)%1;s.visible=!!sh.dry;s.position.copy(Cm(-6+(i%3-1)*2,2.4+ph*1.2,(hash(i+110)-.5)*.3));s.scale.setScalar(m(.3+ph*.6));s.material.opacity=.5*(1-ph)});
 vap.forEach((s,i)=>{const ph=(t*.5+i/10)%1;s.visible=!!sh.ext;s.position.copy(gw(EXT,0,2.3+ph*.3,0).lerp(gw(EXT,1.5,2.6,0),ph));s.scale.setScalar(m(.12+ph*.12));s.material.opacity=.5*(1-ph*.7)});
 // butir: tetes minyak berdenyut pelan
 drops.forEach((d,i)=>d.scale.setScalar(1+.06*Math.sin(t*3+i)));
 // tabung B20: lapisan bio turun mengaduk (K10–K11)
 {const mx=sh.mix&&sh.i===9?e3(cl(u/3,0,1)):1;bio.mesh.position.y=m(1.62);bio.setLevel(mx)}
 let [pos,tg,fov]=sh.cam(u,T);cam.position.copy(pos);cam.fov=(fov||40)*FOVK;cam.updateProjectionMatrix();cam.lookAt(tg);autoNear(cam,tg,U);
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
window.__dbg={A,C,U,B1};window.__COL=COL;window.__C=C;window.__SH=SH.map(s=>[s.t0,s.t1,s.i,s.set]);window.__render=render;window.__TOTAL=TOTAL;render(0);window.__ready=1;
</script></body></html>
