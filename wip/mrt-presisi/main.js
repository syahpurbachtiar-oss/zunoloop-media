
/* ================= SET: STASIUN MRT BAWAH TANAH + TEROWONGAN (skala nyata, meter) ================= */
// jalur sepanjang x, rel di z=±.53 (1067 mm), kereta melaju ke +x. Peron di sisi +z (tepi z=1.6, tinggi 1.1). Stasiun x 0..130.
const st=new THREE.Scene();st.background=new THREE.Color(0x0d1014);st.add(new THREE.HemisphereLight(0xffffff,0x7d838a,1.45));
AS.sun(st,[60,30,40],90,.9);
const XS=127.4/* titik henti: ujung depan kereta */,PZ=1.6,PH=1.1,CAR=20,NCAR=6,DOORS=[-7.2,-2.4,2.4,7.2];
const STL=MET({color:0xc9ced4,roughness:.28,metalness:.8}),DSTL=MET({color:0x5f656c,roughness:.45,metalness:.7}),BLUE=Ms({color:0x1d3f8a,roughness:.4}),
 WIN=Ms({color:0x141b24,roughness:.12,metalness:.6}),CONC=Ms({color:0x8d8f90,roughness:.95}),DARK=Ms({color:0x2a2d31,roughness:.8}),YEL=Ms({color:0xf2c21b,roughness:.5}),
 GLS=new THREE.MeshStandardMaterial({color:0xcfe9f2,roughness:.04,metalness:.1,transparent:true,opacity:.18,side:THREE.DoubleSide,depthWrite:false});
// ---- jalur & rel ----
mk(box(560,.25,3.2),CONC,st,[65,-.125,0]).castShadow=false;
for(const z of[-.53,.53]){mk(box(560,.16,.07),DSTL,st,[65,.08,z]);mk(box(560,.03,.12),DSTL,st,[65,.015,z])}
const SLP=new THREE.InstancedMesh(new THREE.BoxGeometry(m(.25),m(.08),m(2.0)),CONC,560/.6|0);{const o=new THREE.Object3D();for(let i=0;i<SLP.count;i++){o.position.set(m(-215+i*.6),m(.04-.08),0);o.updateMatrix();SLP.setMatrixAt(i,o.matrix)}}SLP.receiveShadow=true;st.add(SLP);
// ---- stasiun: peron, PSD, dinding, plafon ----
const GRAN=Ms({...PO,color:0xffffff,roughness:.5,map:ctex(256,256,(c,w,h)=>{c.fillStyle='#9a9c9f';c.fillRect(0,0,w,h);for(let i=0;i<3000;i++){c.fillStyle=['#8e9093','#a4a6a9','#888b8e'][i%3];c.fillRect(Math.floor(hash(i*1.3)*w),Math.floor(hash(i*2.1+.4)*h),2,2)}c.strokeStyle='#7f8285';c.lineWidth=2;c.strokeRect(0,0,w,h)},[130/.8,6.4/.8])});
const PLAT=mk(box(130,PH,6.4),CONC,st,[65,PH/2,PZ+3.2]);mk(new THREE.PlaneGeometry(m(130),m(6.4)).rotateX(-PI/2),GRAN,st,[65,PH+.001,PZ+3.2]).castShadow=false;COL.solid(PLAT,null,'peron');
mk(box(130,.004,.12),YEL,st,[65,PH+.003,PZ+.55]);/* garis kuning */
mk(box(130,7,.3),Ms({color:0xdcd6c8,roughness:.85}),st,[65,3.5,PZ+6.55]).castShadow=false;
mk(box(130,7,.3),Ms({color:0x8f949a,roughness:.85}),st,[65,2.5,-2.75]).castShadow=false;/* dinding seberang rel */
for(let x=4;x<130;x+=8)mk(box(3.2,.9,.05),Ms({color:0x274a8a}),st,[x,2.6,-2.58]);/* panel biru dinding seberang */
mk(box(130,.25,10),Ms({color:0xe9ebee,roughness:.9}),st,[65,PH+3.2,PZ+1.6]).castShadow=false;
for(let x=3;x<130;x+=6)mk(box(3.6,.04,.16),Ms({color:0xffffff,emissive:0xffffff,emissiveIntensity:1}),st,[x,PH+3.07,PZ+3]);
// PSD: tiang, kaca tetap, pintu geser selebar 2 m di depan tiap pintu kereta (saat berhenti di XS)
const PSDX=[];for(let c=0;c<NCAR;c++)for(const d of DOORS)PSDX.push(XS-CAR/2-c*CAR+d);
mk(box(126,.55,.25),DSTL,st,[XS-CAR*NCAR/2+.4,PH+2.75,PZ]);/* balok atas PSD */
mk(box(126,.05,.22),Ms({color:0x2c3138}),st,[XS-CAR*NCAR/2+.4,PH+.025,PZ]);
const PSDL=[];{let xs=[...PSDX].sort((a,b)=>a-b),x0=XS-CAR*NCAR+.6;const fix=(a,b)=>{if(b-a<.2)return;mk(new THREE.PlaneGeometry(m(b-a-.1),m(2.45)),GLS,st,[(a+b)/2,PH+1.25,PZ]);};
 for(const x of xs){fix(x0,x-1.05);for(const e of[x-1.05,x+1.05])mk(box(.1,2.5,.14),DSTL,st,[e,PH+1.25,PZ]);
  for(const sd of[-1,1]){const lf=new THREE.Group();lf.position.set(m(x+sd*.5),m(PH+1.25),m(PZ));st.add(lf);mk(new THREE.PlaneGeometry(m(.98),m(2.45)),GLS,lf,[0,0,0]);mk(box(.04,2.45,.06),DSTL,lf,[sd*.48,0,0]);mk(box(.98,.06,.06),DSTL,lf,[0,-1.2,0]);PSDL.push({g:lf,x0:x+sd*.5,sd})}
  const lamp=mk(box(.3,.06,.08),Ms({color:0x222,emissive:0x00ff66,emissiveIntensity:0}),st,[x,PH+2.55,PZ+.1]);lamp.userData.x=x;PSDL.push({lamp});x0=x+1.05}
 fix(x0,XS+.6)}
const LAMPS=PSDL.filter(q=>q.lamp).map(q=>q.lamp),LEAVES=PSDL.filter(q=>q.g);
// ---- terowongan (kedua sisi stasiun) ----
const TUNM=Ms({color:0x6a6d70,roughness:.95,side:THREE.BackSide,map:ctex(256,256,(c,w,h)=>{c.fillStyle='#6d7073';c.fillRect(0,0,w,h);c.strokeStyle='#5e6164';c.lineWidth=3;for(let y=0;y<h;y+=64){c.beginPath();c.moveTo(0,y);c.lineTo(w,y);c.stroke()}},[1,30])});
const TUNH=Ms({color:0x6a6d70,roughness:.95,side:THREE.DoubleSide});
const TUN=[],TUNC=[];for(const[x0,x1]of[[-215,0],[130,345]]){const L=x1-x0;
 const t=mk(new THREE.CylinderGeometry(m(2.85),m(2.85),m(L),40,1,true).rotateZ(PI/2),TUNM,st,[(x0+x1)/2,2.0,0]);t.castShadow=false;TUN.push(t);
 const h=mk(new THREE.CylinderGeometry(m(2.85),m(2.85),m(L),40,1,true,PI/2,PI).rotateZ(PI/2)/* separuh belakang (z<0): potongan terlihat dari sisi +z */,TUNH,st,[(x0+x1)/2,2.0,0]);h.castShadow=false;h.visible=false;TUNC.push(h);
 for(let x=x0+3;x<x1;x+=9)mk(box(.25,.08,.12),Ms({color:0xfff3d0,emissive:0xffe8b0,emissiveIntensity:1}),st,[x,3.6,-2.45])}
// dinding portal stasiun
for(const xp of[-.15,130.15]){const sh=new THREE.Shape();sh.moveTo(m(-7),m(-1));sh.lineTo(m(9),m(-1));sh.lineTo(m(9),m(7));sh.lineTo(m(-7),m(7));sh.lineTo(m(-7),m(-1));const hl=new THREE.Path();hl.absarc(0,m(2.0),m(2.85),0,2*PI,true);sh.holes.push(hl);const g=new THREE.ShapeGeometry(sh,32).rotateY(PI/2);mk(g,Ms({color:0x7d8083,roughness:.95,side:THREE.DoubleSide}),st,[xp,0,0]).castShadow=false}
// rel listrik atas (rigid) + penyangga
mk(box(560,.08,.1),DSTL,st,[65,4.6,0]);for(let x=-210;x<345;x+=10)mk(box(.08,.6,.08),DSTL,st,[x,4.95,0]);
// ---- transponder (penanda di tengah rel) ----
const BALX=[-62,-30,96,118];const BALS=BALX.map(x=>{const b=mk(box(.5,.05,.36,.02),Ms({color:0xf0a020,roughness:.5}),st,[x,.11,0]);return b});
// ---- antena radio di dinding terowongan ----
const ANT=new THREE.Group();st.add(ANT);ANT.position.set(m(-40),m(4.1),m(-1.9));ANT.rotation.x=-.75;mk(box(.5,.7,.18,.03),Ms({color:0xd9dde2,roughness:.5}),ANT,[0,0,.05]);mk(cyl(.02,.02,.5,8),DSTL,ANT,[0,.5,.12]);mk(box(.04,.04,6),Ms({color:0x30343a}),ANT,[0,-.4,-0.0],[0,PI/2,0]);
const WAVES=[0,1,2].map(i=>{const w=mk(new THREE.TorusGeometry(m(.6),m(.025),8,40),Ms({color:0x6fd3ff,emissive:0x6fd3ff,emissiveIntensity:1.2,transparent:true,opacity:0}),st);w.castShadow=false;return w});
/* ================= KERETA (6 kereta, depan di XF, melaju +x) ================= */
const TRAIN=new THREE.Group();st.add(TRAIN);const DLEAF=[],WHEELS=[];
for(let c=0;c<NCAR;c++){const g=new THREE.Group();g.position.set(m(-CAR/2-c*CAR),0,0);TRAIN.add(g);
 const body=mk(box(19.6,2.85,2.9,.22),STL,g,[0,2.425,0]);if(c===0)COL.item(g,[-m(9),m(2.1),0],[m(9),m(2.1),0],m(1.3),'kereta');
 for(const sz of[-1,1]){mk(box(19.62,.2,.02),BLUE,g,[0,1.62,sz*1.452]);mk(box(19.62,.08,.02),BLUE,g,[0,3.45,sz*1.452]);
  for(let i=0;i<5;i++){const xa=[-9.6,-4.8,0,4.8,9.6][i];const x0=i===0?-9.2:[-7.2,-2.4,2.4,7.2][i-1]+.75,x1=i===4?9.2:[-7.2,-2.4,2.4,7.2][i]-.75;if(x1-x0>.3)mk(box(x1-x0-.3,.75,.02),WIN,g,[(x0+x1)/2,2.65,sz*1.452])}
  for(const d of DOORS)for(const s of[-1,1]){const lf=mk(box(.64,1.95,.03),MET({color:0xb4bac1,roughness:.3,metalness:.8}),g,[d+s*.33,2.05,sz*1.46]);mk(box(.3,.55,.01),WIN,lf,[0,.45,sz*.02]);DLEAF.push({lf,x0:d+s*.33,s,sz,c})}}
 mk(box(10.4,.4,2.4),DARK,g,[0,.78,0]);/* peralatan bawah lantai (di antara bogie) */
 for(const bx of[-7,7]){const bg=new THREE.Group();bg.position.set(m(bx),m(.59),0);/* roda r .43 menapak rel (puncak rel y .16) */g.add(bg);mk(box(2.6,.18,.86),DARK,bg,[0,.12,0]);/* rangka bogie di dalam roda: roda & sensor terlihat */
  for(const wx of[-1.05,1.05])for(const sz of[-1,1]){const w=new THREE.Group();w.position.set(m(wx),0,m(sz*.53));bg.add(w);mk(cyl(.43,.43,.12,24).rotateX(PI/2),Ms({color:0x3a3e44,roughness:.5,metalness:.6}),w,[0,0,0]);mk(box(.6,.06,.13),Ms({color:0x8a9098}),w,[0,0,sz*.001]);WHEELS.push(w)}}
 if(c===0){mk(box(.05,2.0,2.5),WIN,g,[9.81,2.7,0]);for(const sz of[-.95,.95])mk(new THREE.CylinderGeometry(m(.09),m(.09),m(.04),16).rotateZ(PI/2),Ms({color:0xffffff,emissive:0xfff6d8,emissiveIntensity:1.5}),g,[9.83,1.35,sz]);
  mk(box(.05,.25,2.6),BLUE,g,[9.81,1.62,0]);
  // pembaca transponder (antena bawah) + antena radio atap
  mk(box(.4,.08,.3),Ms({color:0xf0a020}),g,[7.0,.18,0]);mk(box(.3,.18,.3),Ms({color:0xe0e4e8}),g,[8.6,3.95,0]);
  // sensor putaran roda di bogie depan
  mk(box(.18,.18,.12,.02),Ms({color:0x2a6fd0}),g,[8.05,.59,.69])}
 if(c===1){mk(box(1.6,.12,.9),DSTL,g,[0,4.0,0]);mk(box(1.4,.05,.05),DSTL,g,[0,4.55,0],[0,0,.1])}/* pantograf */}
/* ---- kereta kedua (blok bergerak) ---- */
const TRAIN2=new THREE.Group();st.add(TRAIN2);for(let c=0;c<2;c++){const g=new THREE.Group();g.position.set(m(-CAR/2-c*CAR),0,0);TRAIN2.add(g);mk(box(19.6,2.85,2.9,.22),STL,g,[0,2.425,0]);for(const sz of[-1,1])mk(box(19.62,.2,.02),BLUE,g,[0,1.62,sz*1.452]);if(c===0)mk(box(.05,2.0,2.5),WIN,g,[9.81,2.7,0])}TRAIN2.visible=false;
const BLOCK=mk(box(1,3.6,3.2),Ms({color:0xff5a3a,transparent:true,opacity:.28,depthWrite:false,emissive:0xff3a1a,emissiveIntensity:.4}),st);BLOCK.castShadow=false;BLOCK.visible=false;
// gerak kereta: datang & berhenti di titik henti (perlambatan tetap)
const DEC=1.0;
const arrive=(tl)=>{/* tl = detik sebelum berhenti (>=0 masih jalan) */const r=Math.max(0,tl);return{x:XS-.5*DEC*r*r,v:DEC*r}};
let TX=XS,TV=0;function setTrain(x,v){TX=x;TV=v;TRAIN.position.set(m(Math.round(x*1000)/1000),0,0);WHEELS.forEach(w=>w.rotation.z=-Math.round(x/.43*200)/200)}
function doors(open,ok=true){const e=cl(open,0,1);DLEAF.forEach(q=>{q.lf.position.x=m(q.x0+q.s*.62*e*(ok?1:0))});LEAVES.forEach(q=>{q.g.position.x=m(q.x0+q.sd*.95*e*(ok?1:0))});LAMPS.forEach(l=>l.material.emissiveIntensity=0)}
/* ---- panel info 3D (kanvas) ---- */
function panel(w,h){const cv=document.createElement('canvas');cv.width=w;cv.height=h;const t=new THREE.CanvasTexture(cv);t.colorSpace=THREE.SRGBColorSpace;return{cv,t,ctx:cv.getContext('2d'),key:''}}
const PN=panel(1024,576);const PNM=mk(new THREE.PlaneGeometry(m(6.4),m(3.6)),new THREE.MeshBasicMaterial({map:PN.t,toneMapped:false,depthTest:false,transparent:true}),st);PNM.renderOrder=10;PNM.castShadow=false;PNM.visible=false;
function drawPanel(mode,a,b){const k=mode+'|'+a+'|'+b;if(k===PN.key)return;PN.key=k;const x=PN.ctx,W_=1024,H_=576;x.fillStyle='#0b1220';x.fillRect(0,0,W_,H_);x.strokeStyle='#2b3a55';x.lineWidth=6;x.strokeRect(3,3,W_-6,H_-6);
 x.font='700 44px Inter, Arial';x.fillStyle='#9fb6d8';
 if(mode==='dist'){x.fillText('JARAK KE TITIK HENTI',48,90);x.font='900 190px Inter, Arial';x.fillStyle='#ffffff';x.fillText(a+' m',48,320);x.font='700 46px Inter, Arial';x.fillStyle='#7fe0a0';x.fillText('kecepatan '+b+' km/jam',48,450)}
 else{/* grafik kecepatan vs jarak: batas ATP (merah) & ATO (hijau) */x.fillText(mode==='atp'?'BATAS ATP vs KECEPATAN':'ATO: KURVA PENGEREMAN',48,80);
  const X0=80,X1=960,Y0=500,Y1=130;x.strokeStyle='#3a4a66';x.lineWidth=3;x.beginPath();x.moveTo(X0,Y1);x.lineTo(X0,Y0);x.lineTo(X1,Y0);x.stroke();
  const vx=s=>X0+(X1-X0)*s,vy=v=>Y0-(Y0-Y1)*v;
  x.strokeStyle='#ff5050';x.lineWidth=7;x.beginPath();for(let i=0;i<=60;i++){const s=i/60;const v=Math.min(1,Math.sqrt(Math.max(0,1-s))*1.12);i?x.lineTo(vx(s),vy(v)):x.moveTo(vx(s),vy(v))}x.stroke();
  x.strokeStyle='#5be08a';x.lineWidth=8;x.beginPath();const p=a/100;for(let i=0;i<=60*p;i++){const s=i/60;let v=Math.sqrt(Math.max(0,1-s))*.92;if(mode==='atp'&&b>0&&s>.38&&s<.5)v=Math.min(1.1,v+(s-.38)*2.2*b);i?x.lineTo(vx(s),vy(v)):x.moveTo(vx(s),vy(v))}x.stroke();
  x.font='700 34px Inter, Arial';x.fillStyle='#ff7070';x.fillText(mode==='atp'?'batas ATP':'batas',X1-190,Y1+20);x.fillStyle='#7fe0a0';x.fillText(mode==='atp'?'kereta':'kecepatan ATO',X0+20,Y0-30);
  x.fillStyle='#ffffff';x.font='700 30px Inter, Arial';x.fillText('titik henti',X1-150,Y0+45)}
 PN.t.needsUpdate=true}
/* ================= SET OCC ================= */
const occ=new THREE.Scene();occ.background=new THREE.Color(0x0c0f14);occ.add(new THREE.HemisphereLight(0xbcd2ff,0x202428,1.0));{const l=new THREE.DirectionalLight(0xffffff,.9);l.position.set(m(2),m(6),m(5));occ.add(l)}
mk(box(16,.1,12),Ms({color:0x30343a,roughness:.9}),occ,[0,0,0]);mk(box(16,6,.2),Ms({color:0x1b1f25}),occ,[0,3,-4]);
const OS=panel(2048,640);const OSM=mk(new THREE.PlaneGeometry(m(11),m(3.44)),new THREE.MeshBasicMaterial({map:OS.t,toneMapped:false}),occ,[0,3.1,-3.88]);OSM.castShadow=false;
for(const x of[-3.2,0,3.2]){mk(box(2.6,.08,1.0),Ms({color:0xd8dbe0}),occ,[x,.78,0]);mk(box(.1,.75,.9),DSTL,occ,[x-1.2,.39,0]);mk(box(.1,.75,.9),DSTL,occ,[x+1.2,.39,0]);for(const k of[-.6,.6])mk(box(1.0,.6,.04),Ms({color:0x0e1622,emissive:0x16324f,emissiveIntensity:.8}),occ,[x+k,1.15,-.3],[-.25,0,0])}
const STN=['Lebak Bulus','Fatmawati','Cipete Raya','H. Nawi','Blok A','Blok M','ASEAN','Senayan','Istora','Bendungan Hilir','Setiabudi','Dukuh Atas','Bundaran HI'];
function drawOCC(t){const p=Math.round(t*10)/10;if(OS.key===p)return;OS.key=p;const x=OS.ctx,W_=2048,H_=640;x.fillStyle='#0a1018';x.fillRect(0,0,W_,H_);
 x.fillStyle='#9fb6d8';x.font='700 44px Inter, Arial';x.fillText('DIAGRAM JALUR — POSISI KERETA REAL TIME',60,80);
 const X0=120,X1=1930,Y=330;x.strokeStyle='#3d82ff';x.lineWidth=14;x.beginPath();x.moveTo(X0,Y-40);x.lineTo(X1,Y-40);x.stroke();x.strokeStyle='#ff9a2a';x.beginPath();x.moveTo(X0,Y+40);x.lineTo(X1,Y+40);x.stroke();
 STN.forEach((n,i)=>{const sx=X0+(X1-X0)*i/12;x.fillStyle='#ffffff';x.beginPath();x.arc(sx,Y,16,0,2*PI);x.fill();x.save();x.translate(sx,Y+90);x.rotate(.6);x.font='600 28px Inter, Arial';x.fillStyle='#c8d4e6';x.fillText(n,0,0);x.restore()});
 [[.07,1],[.27,1],[.49,1],[.71,1],[.9,1],[.16,-1],[.38,-1],[.6,-1],[.83,-1]].forEach(([f,d],i)=>{let q=(f+d*p*.004)%1;q=(q+1)%1;const sx=X0+(X1-X0)*q;x.fillStyle=d>0?'#5be08a':'#ffd23a';x.fillRect(sx-26,Y-40*d-16,52,32);x.fillStyle='#0a1018';x.font='700 22px Inter, Arial';x.fillText(String(i+1).padStart(2,'0'),sx-14,Y-40*d+8)});
 OS.t.needsUpdate=true}
/* ================= SET KABIN ================= */
const cab=new THREE.Scene();cab.background=new THREE.Color(0x0d1014);cab.add(new THREE.HemisphereLight(0xffffff,0x5a6068,1.2));{const l=new THREE.DirectionalLight(0xffffff,1.1);l.position.set(m(-2),m(5),m(3));l.castShadow=true;cab.add(l)}
mk(box(3.2,.1,2.8),Ms({color:0x5a6068,roughness:.9}),cab,[0,0,0]);mk(box(3.2,.1,2.8),Ms({color:0xe9ecef}),cab,[0,2.25,0]);
for(const sz of[-1,1])mk(box(3.2,2.25,.08),Ms({color:0xe3e6ea}),cab,[0,1.12,sz*1.4]);mk(box(.08,2.25,2.8),Ms({color:0xe3e6ea}),cab,[-1.6,1.12,0]);
const TUNV=ctex(512,256,(c,w,h)=>{const g=c.createRadialGradient(w/2,h*.55,10,w/2,h*.55,w*.5);g.addColorStop(0,'#111418');g.addColorStop(.35,'#2c3035');g.addColorStop(1,'#4b4f54');c.fillStyle=g;c.fillRect(0,0,w,h);c.strokeStyle='#8a8f94';c.lineWidth=3;c.beginPath();c.moveTo(w*.42,h);c.lineTo(w*.495,h*.56);c.moveTo(w*.58,h);c.lineTo(w*.505,h*.56);c.stroke();for(let i=0;i<8;i++){c.fillStyle='#ffe8b0';c.fillRect(w*.2+i*8,h*.36+i*5,4,2)}});
mk(new THREE.PlaneGeometry(m(2.2),m(1.1)),new THREE.MeshBasicMaterial({map:TUNV,toneMapped:false}),cab,[1.58,1.75,0],[0,-PI/2,0]).castShadow=false;
mk(box(.06,.55,2.8),Ms({color:0xe3e6ea}),cab,[1.6,.95,0]);mk(box(.06,.1,2.8),Ms({color:0xe3e6ea}),cab,[1.6,2.33,0]);
const CON=mk(box(.9,.9,2.2,.05),Ms({color:0x3a4048,roughness:.6}),cab,[1.1,.45,0]);COL.solid(CON,null,'konsol');
mk(box(.7,.05,2.0),Ms({color:0x2a2e34}),cab,[1.05,.92,0],[0,0,-.25]);
for(const k of[-.5,.15])mk(box(.04,.32,.5),Ms({color:0x0d1622,emissive:0x1a4a7a,emissiveIntensity:1}),cab,[1.35,1.1,k],[0,0,-.3]);
const BTN=[];for(const[z,col]of[[.62,0x2fc06a],[.78,0xe03a3a]]){BTN.push(mk(cyl(.035,.035,.03,16),Ms({color:col,emissive:col,emissiveIntensity:.5}),cab,[.88,.97,z],[0,0,-.25]))}
/* ================= maskot ================= */
const MX=116.4,MZ=PZ+2.0;
const aK=()=>{A.root.position.set(m(MX),m(PH),m(MZ));A.root.rotation.y=PI*.78};/* di peron, di belakang garis kuning, menghadap PSD */
const aKF=()=>{A.root.position.set(m(MX),m(PH),m(MZ));A.root.rotation.y=PI*.25};
const aC=()=>{A.root.position.set(m(.15),m(.05),m(.35));A.root.rotation.y=PI/2};/* masinis di kabin, menghadap kaca depan */
const _q=V(0,0,0);
function pointArm(p,u,ex='happy',side=0,place=aK){place();A.gaze=p;A.act('idle',u+1,ex);A.root.updateMatrixWorld(true);
 const lp=A.root.worldToLocal(p.clone());const sd=side||(lp.x>=0?1:-1);const a=A.arms.find(q=>q.sd===sd);A.torso.updateMatrixWorld(true);
 const sp=a.sh.getWorldPosition(_q.set(0,0,0)).clone();const d=A.torso.worldToLocal(p.clone()).sub(A.torso.worldToLocal(sp)).normalize();
 const out=Math.asin(cl(sd*d.x,-.25,1)),fwd=cl(Math.atan2(d.z,-d.y),-.6,2.9);const e=eo(cl((u+1)/.45,0,1));
 a.sh.rotation.set(-lerp(.06,fwd,e),0,sd*lerp(.12,out,e));a.el.rotation.set(-lerp(.2,.06,e),0,0)}
const faceCU=()=>{const h=A.root.position.clone().add(V(0,m(1.62),0)),ry=A.root.rotation.y,f=V(Math.sin(ry),0,Math.cos(ry)),r=V(Math.cos(ry),0,-Math.sin(ry));return[h.clone().addScaledVector(f,m(3.2)).addScaledVector(r,m(.3)).add(V(0,-m(.25),0)),V(h.x,h.y-m(.35),h.z),39]};
const DOORP=()=>Cm(XS-CAR/2+2.4,PH+1.2,PZ);
/* ================= SAMPUL ================= */
const cov=new THREE.Scene();cov.add(new THREE.HemisphereLight(0xffffff,0x8a94a0,1.6));{const l=new THREE.DirectionalLight(0xffffff,2.2);l.position.set(m(4),m(6),m(8));cov.add(l)}
const CV=new THREE.Group();cov.add(CV);{const g=new THREE.Group();CV.add(g);mk(box(19.6,2.85,2.9,.22),STL,g,[0,2.425,0]);for(const sz of[-1,1]){mk(box(19.62,.2,.02),BLUE,g,[0,1.62,sz*1.452]);for(const d of DOORS)mk(box(1.28,1.95,.03),MET({color:0xb4bac1,roughness:.3,metalness:.8}),g,[d,2.05,sz*1.46]);mk(box(18,.75,.02),WIN,g,[0,2.65,sz*1.451])}
 mk(box(.05,2.0,2.5),WIN,g,[9.81,2.7,0]);mk(box(.05,.25,2.6),BLUE,g,[9.81,1.62,0]);for(const sz of[-.95,.95])mk(new THREE.CylinderGeometry(m(.09),m(.09),m(.04),16).rotateZ(PI/2),Ms({color:0xffffff,emissive:0xfff6d8,emissiveIntensity:1.5}),g,[9.83,1.35,sz]);
 mk(box(10.4,.4,2.4),DARK,g,[0,.78,0]);for(const bx of[-7,7]){mk(box(2.6,.25,1.9),DARK,g,[bx,.71,0]);for(const wx of[-1.05,1.05])mk(cyl(.43,.43,.12,24).rotateX(PI/2),Ms({color:0x3a3e44}),g,[bx+wx,.59,.53])}
 mk(box(22,.1,.5),YEL,CV,[1,0,2.2]);mk(box(.5,.05,.36),Ms({color:0xf0a020}),CV,[6,.05,0])}
CV.rotation.set(.16,-1.05,0);CV.position.set(m(-2),0,0);
function coverPose(){cam.position.copy(Cm(-1,5.5,44));cam.fov=30;cam.near=m(.05);cam.far=m(200);cam.updateProjectionMatrix();cam.lookAt(Cm(-1,1.6,0))}

/* ================= shot ================= */
const SETS={st,occ,cab};const GR={st:()=>m(PH),occ:()=>0,cab:()=>m(.05)};
function useSet(name,withA){const s=SETS[name];if(withA&&A.root.parent!==s)s.add(A.root);if(!withA&&A.root.parent)A.root.parent.remove(A.root);return s}
const SHL=[];const S=(i,f,o)=>SHL.push(Object.assign({i,f},o));
const camA=()=>[Cm(MX-4.5,PH+1.9,PZ+3.4),Cm(MX+5,PH+1.1,PZ-.4),52];
// K1 hook: kereta masuk & berhenti pas; pintu terbuka
S(0,0,{set:'st',a:1,tr:(u,T,t)=>arrive(4.2-t),dr:(u,T,t)=>cl((t-4.4)/1.2,0,1),cam:(u)=>{pointArm(DOORP(),u,'happy');return camA()}});
S(0,.55,{set:'st',tr:(u,T,t)=>arrive(4.2-t),dr:(u,T,t)=>cl((t-4.4)/1.2,0,1),cam:(u)=>[Cm(XS-CAR/2+2.4-1.6+u*.05,PH+1.5,PZ+2.6),Cm(XS-CAR/2+2.4,PH+1.2,PZ-.3),44],fx:(u)=>{FX.label('Pintu kereta',Cm(XS-CAR/2+2.4,PH+1.0,1.47),u-.4,-150,110);FX.label('Pintu peron',Cm(XS-CAR/2+2.4+.9,PH+2.3,PZ),u-1.0,150,-110)}});
// K2 6 kereta, CBTC — potongan terowongan, kereta melaju
S(1,0,{set:'st',cut:1,tr:(u)=>({x:-150+u*18,v:18}),cam:(u)=>{const x=-150+u*18;/* tetap di terowongan */return[Cm(x-20,5.5,22),Cm(x-48,1.8,0),44]},fx:(u)=>{FX.label('6 kereta',Cm(-150+u*18-60,4.0,1.4),u-.6,150,-110)}});
// K3 radio ke antena dinding
S(2,0,{set:'st',cut:1,radio:1,tr:(u)=>({x:-43+u*3,v:3}),cam:(u)=>[Cm(-47+u*.3,4.4,6.5),Cm(-41.5,2.9,-1.6),48],fx:(u)=>{FX.label('Antena radio',Cm(-40,4.2,-1.8),u-.4,-150,-110)}});
// K4 OCC
S(3,0,{set:'occ',occ:1,cam:(u)=>[Cm(-1.2+u*.12,2.2,5.4),Cm(0,2.8,-3.9),44],fx:(u)=>{FX.label('Pusat kendali (OCC)',Cm(-4.5,4.6,-3.85),u-.4,150,-110)}});
// K5 transponder: kereta lewat di atas
S(4,0,{set:'st',cut:1,bal:1,tr:(u)=>({x:-38+u*2,v:2}),cam:(u)=>[Cm(-25.5,.95,1.6),Cm(-31,.35,0),44],fx:(u)=>{FX.label('Transponder',Cm(-30,.14,0),u-.3,150,-110)}});
// K6 putaran roda: bogie depan close-up
S(5,0,{set:'st',cut:1,odo:1,tr:(u)=>({x:-100+u*3,v:3}),cam:(u)=>{const x=-100+u*3;return[Cm(x-4.2,1.5,3.4),Cm(x-1.8,.65,.6),42]},fx:(u,T)=>{const x=-100+u*3;FX.label('Sensor putaran roda',Cm(x-1.95,.59,.75),u-.4,150,-110);FX.chip(`+${(u*3).toFixed(1)} m`,Cm(x-1.95,1.6,.8),u-.8,'info')}});
// K7 jarak ke titik henti (panel)
S(6,0,{set:'st',pn:'dist',tr:(u,T)=>arrive(13-u),cam:(u)=>[Cm(XS-38,PH+3.0,PZ+4.5),Cm(XS-48,1.8,0),46]});
// K8 ATO: kurva pengereman
S(7,0,{set:'st',pn:'ato',tr:(u,T)=>arrive(Math.max(0,(T-u)*2.0-.1)),cam:(u)=>[Cm(XS-24,PH+2.6,PZ+5),Cm(XS-12,1.9,0),46]});
// K9 ATP
S(8,0,{set:'st',pn:'atp',tr:(u)=>arrive(9-u*.8),cam:(u)=>[Cm(XS-40,PH+2.8,PZ+5.5),Cm(XS-48,1.9,0),46]});
// K10 blok bergerak (dua kereta di terowongan, potongan, dari atas)
S(9,0,{set:'st',cut:1,blk:1,tr:(u)=>({x:-40+u*12,v:12}),cam:(u)=>{const x=-40+u*12,tail=x-CAR*NCAR;return[Cm(tail-92,30,9),Cm(tail-14,0,0),52]},fx:(u)=>{const x=-40+u*12;FX.label('Blok bergerak',Cm(x-120-15,3.7,0),u-.5,150,-110);FX.label('Kereta di belakang',Cm(x-120-38-5,3.9,0),u-1.4,-150,110)}});
// K11 pintu lurus
S(10,0,{set:'st',tr:(u)=>arrive(-1),dr:(u)=>cl((u-1.2)/1.4,0,1),cam:(u)=>[Cm(XS-CAR/2+2.4-3.2,PH+1.7,PZ+3.4),Cm(XS-CAR/2+2.4+.5,PH+1.1,PZ-.4),46]});
// K12 meleset → pintu terkunci, lampu merah
S(11,0,{set:'st',miss:1,tr:(u)=>{const a=arrive(1.0-u);return{x:a.x-1.4,v:a.v}},dr:()=>0,cam:(u)=>[Cm(XS-CAR/2+2.4-3.2,PH+1.7,PZ+3.4),Cm(XS-CAR/2+2.4+.5,PH+1.1,PZ-.4),46],fx:(u)=>{FX.chip('Pintu terkunci',Cm(XS-CAR/2+2.4,PH+2.9,PZ),u-1.0,'bad')}});
// K13 masinis mengawasi di kabin
S(12,0,{set:'cab',a:1,cam:(u)=>{pointArm(BTN[0].getWorldPosition(V(0,0,0)),u,'normal',0,aC);return[Cm(-1.3,1.9,1.15),Cm(1.25,1.0,-.15),60]},fx:(u)=>{FX.label('Tombol pintu',BTN[0].getWorldPosition(V(0,0,0)),u-1.2,-150,-110)}});
// K14 SELAMAT
S(13,0,{set:'st',a:1,tr:()=>arrive(-1),dr:()=>1,cam:(u)=>{aKF();A.gaze=null;A.act('celebrate',u,'happy');return faceCU()},fx:(u)=>{FX.confetti(u);FX.boom('SELAMAT!',{x:540,y:620},nsh(u-.2),'#2f6bff',2.76,140)}});
S(13,.5,{set:'st',a:1,tr:()=>arrive(-1),dr:()=>1,cam:(u)=>{aKF();A.gaze=null;A.act('celebrate',u+1.4,'happy');return[Cm(MX+3.8,PH+1.7,PZ+4.6),Cm(MX,PH+1.0,PZ+1.0),46]},fx:(u)=>{FX.confetti(u+1.4)}});
// K15 CTA (komposisi = pembuka)
S(14,0,{set:'st',a:1,loop:1,tr:(u)=>arrive(4.2-(u-.4)),dr:(u)=>cl((u-.4-4.4)/1.2,0,1),/* akhir = frame awal pembuka */cam:(u)=>{pointArm(DOORP(),u,'happy');return camA()}});

/* ================= render(t) ================= */
SHL.forEach(s=>{s.t0=s.f?ST[s.i]+s.f*DUR[s.i]:(s.i===0?0:ST[s.i])});SHL.forEach((s,k)=>{s.t1=k<SHL.length-1?SHL[k+1].t0:TOTAL});
const lineAt=t=>{for(let i=N-1;i>=0;i--)if(t>=ST[i]-.03)return i;return 0};
const nsh=v=>v<0?v:v+.36;
function render(t){t=cl(t,0,TOTAL-1e-3);
 let k=SHL.findIndex(s=>t>=s.t0&&t<s.t1);if(k<0)k=SHL.length-1;const sh_=SHL[k],T=sh_.t1-sh_.t0;let u=t-sh_.t0;if(sh_.loop)u=.4-(T-u);
 const sc=useSet(sh_.set,!!sh_.a);A.gaze=null;
 if(sh_.set==='st'){const tr=sh_.tr?sh_.tr(u,T,t):arrive(-1);setTrain(tr.x,tr.v);doors(sh_.dr?sh_.dr(u,T,t):0,!sh_.miss);
  LAMPS.forEach(l=>{l.material.emissive.set(sh_.miss?0xff2a2a:0x00ff66);l.material.emissiveIntensity=sh_.miss?Math.round((.6+.4*Math.sin(t*10))*20)/20*1.6:(sh_.dr&&sh_.dr(u,T,t)>0?1.2:0)});
  const cut=!!sh_.cut;TUN.forEach(o=>o.visible=!cut);TUNC.forEach(o=>o.visible=cut&&!sh_.blk);/* blok bergerak: tampak atas tanpa tabung */
  // radio: gelombang dari antena kereta ke antena dinding
  WAVES.forEach((w,i)=>{w.visible=!!sh_.radio;if(!sh_.radio)return;const f=((u*.9+i/3)%1);const a=Cm(TX-1.4,4.0,0),b=Cm(-40,4.1,-1.85);w.position.copy(a.clone().lerp(b,f));w.lookAt(b);w.scale.setScalar(.6+f*1.4);w.material.opacity=Math.round(Math.sin(f*PI)*.9*20)/20});
  // transponder menyala saat pembaca kereta lewat di atasnya
  BALS.forEach((b,i)=>{const d=Math.abs(TX-CAR/2+7.0-BALX[i]);b.material.emissive=b.material.emissive||new THREE.Color();b.material.emissive.set(0xffb000);b.material.emissiveIntensity=sh_.bal&&d<.6?1.4:0});
  // kereta kedua + blok bergerak
  TRAIN2.visible=!!sh_.blk;BLOCK.visible=!!sh_.blk;if(sh_.blk){const tail=TX-CAR*NCAR,L=30;BLOCK.position.set(m(tail-L/2),m(2.1),0);BLOCK.scale.x=L;const x2=tail-L-8;TRAIN2.position.set(m(x2),0,0)}
  // panel info
  PNM.visible=!!sh_.pn;if(sh_.pn){if(sh_.pn==='dist'){drawPanel('dist',Math.max(0,XS-TX).toFixed(0),Math.round(TV*3.6))/* meter bulat: angka tidak berkedip (R30) */}else{const p=sh_.pn==='ato'?Math.round(cl(u/T,0,1)*100):Math.round(cl(u/T,0,1)*100);drawPanel(sh_.pn,p,sh_.pn==='atp'?(u>T*.4?1:0):0)}}}
 if(sh_.set==='occ')drawOCC(t);
 let [pos,tg,fov]=sh_.cam(u,T);cam.position.copy(pos);cam.fov=fov||40;cam.near=m(.02);cam.far=m(900);cam.updateProjectionMatrix();cam.lookAt(tg);autoNear(cam,tg,U);
 if(sh_.pn){/* panel info melayang di depan kamera (HUD), di atas pita subtitle */const fw=V(0,0,-1).applyQuaternion(cam.quaternion),up=V(0,1,0).applyQuaternion(cam.quaternion);PNM.position.copy(cam.position).addScaledVector(fw,m(7)).addScaledVector(up,m(.35));PNM.quaternion.copy(cam.quaternion);PNM.scale.setScalar(.55)}
 sh_.cam(u,T);
 LQ.update(t);
 if(window.__cover){coverPose();R.setClearColor(0,0);R.render(cov,cam);FX.begin();FX.end();return}
 R.render(sc,cam);
 FX.begin();
 checkCast(THREE,C,sc,GR[sh_.set],{U,t,shot:k});
 COL.check(sc,cam,{t,shot:k,ground:(x,z)=>{const Z=z/U;if(sh_.set!=='st')return GR[sh_.set]();return Z>PZ?m(PH):m(-.05)}});
 if(A.root.parent===sc){const tp=[];for(const x_ of[-8,8])for(const y_ of[2,21])for(const z_ of[-5,5])tp.push(A.torso.localToWorld(V(x_,y_,z_)));FX.avoidPts(tp,6);
 const hc=A.H.head.localToWorld(V(0,0,0)),Rw=A.H.head.localToWorld(V(A.H.R,0,0)).distanceTo(hc),cr=V(1,0,0).applyQuaternion(cam.quaternion),cu=V(0,1,0).applyQuaternion(cam.quaternion);
 FX.avoidPts([hc.clone().addScaledVector(cr,-1.2*Rw),hc.clone().addScaledVector(cr,1.2*Rw),hc.clone().addScaledVector(cu,1.45*Rw),hc.clone().addScaledVector(cu,-1.3*Rw)],18,true);const ep=[];for(const x_ of[-7,-1.5])for(const y_ of[13,19])ep.push(A.torso.localToWorld(V(x_,y_,5)));FX.avoidPts(ep,8,true)}
 const li=lineAt(t),lu=t-ST[li];
 FX.stage(D.problems[li],li===0?D.hook:D.chips[li],li===0?'*':D.stageKeys[li],lu,DUR[li]+.3);
 FX.karaoke(L[li],D.keys[li],cl(lu/DUR[li],0,1));
 if(sh_.fx)sh_.fx(u,T,t);
 FX.flash(u,k>0?.18:0);FX.end()}
window.__dbg={A,C,U};window.__COL=COL;window.__C=C;window.__SH=SHL.map(s=>[s.t0,s.t1,s.i,s.set]);window.__render=render;window.__TOTAL=TOTAL;render(0);window.__ready=1;
</script></body></html>
