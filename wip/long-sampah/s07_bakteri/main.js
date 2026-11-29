
/* ---------- kapal riset (±60 m, lambung biru tua, bangunan putih, A-frame buritan), haluan +x, dek y=3,0 ---------- */
const WHT=Ms({color:0xf2f3f0,roughness:.45}),NAVY=Ms({color:0x1e3a5f,roughness:.5});
function rship(parent){const g=new THREE.Group();parent.add(g);
 mk(box(50,5,12,.6),NAVY,g,[-2,.5,0]);mk(new THREE.CylinderGeometry(m(6),m(6),m(5),24,1,false,0,PI).rotateY(PI),NAVY,g,[23,.5,0],null,[1.4,1,1]);
 mk(box(52,.2,12.2),Ms({color:0xb83a2a,roughness:.6}),g,[0,-1.6,0]);/* garis air merah */
 mk(box(48,.15,11.4),Ms({color:0x8a8f94,roughness:.8}),g,[-2,3.05,0]);/* dek */
 mk(box(14,4,9,.3),WHT,g,[10,5.1,0]);mk(box(9,3,8,.3),WHT,g,[11,8.6,0]);for(const sd of[-1,1])for(let i=0;i<5;i++)mk(box(1.2,1,.05),Ms({color:0x1f2a33,roughness:.2}),g,[7.5+i*1.4,8.9,sd*4.03]);
 mk(cyl(.25,.25,6,10),WHT,g,[12,13,0]);mk(box(3,.2,.2),WHT,g,[12,15,0]);
 for(const sd of[-1,1])mk(box(.5,7,.5),Ms({color:0xf0a020,roughness:.5}),g,[-25,6.5,sd*3]);mk(box(.5,.5,6.5),Ms({color:0xf0a020,roughness:.5}),g,[-25,10,0]);/* A-frame */
 for(let i=0;i<4;i++)for(const sd of[-1,1])mk(cyl(.05,.05,1.1,6),STEEL,g,[-20+i*6,3.6,sd*5.6]);for(const sd of[-1,1])mk(box(42,.06,.06),STEEL,g,[-5,4.15,sd*5.6]);
 COL.solid(g.children[0],null,'kapal-riset');return g}
// rosette CTD: rangka cincin + botol sampel abu-abu
function rosette(parent){const g=new THREE.Group();parent.add(g);mk(new THREE.TorusGeometry(m(.8),m(.04),8,24).rotateX(PI/2),STEEL,g,[0,.1,0]);mk(new THREE.TorusGeometry(m(.8),m(.04),8,24).rotateX(PI/2),STEEL,g,[0,1.5,0]);
 for(let i=0;i<12;i++){const a=i*PI/6;mk(cyl(.09,.09,1.1,10),Ms({color:0x9aa3ab,roughness:.4}),g,[Math.cos(a)*.65,.8,Math.sin(a)*.65])}for(let i=0;i<4;i++){const a=i*PI/2;mk(cyl(.03,.03,1.5,6),STEEL,g,[Math.cos(a)*.8,.8,Math.sin(a)*.8])}return g}
// rig semi-submersible terbakar
function rig(parent){const g=new THREE.Group();parent.add(g);const R_=Ms({color:0x6a6f74,roughness:.7,metalness:.3}),Rr=Ms({color:0xc8502a,roughness:.7});
 for(const sx of[-1,1])mk(box(110,8,14),Rr,g,[0,-4.6,sx*30]);for(const sx of[-1,1])for(const sz of[-1,1])mk(cyl(6,6,27,16),Rr,g,[sx*40,9.5,sz*30]);
 mk(box(110,8,78),R_,g,[0,26,0]);mk(box(20,60,20),R_,g,[0,60,0]);for(let i=0;i<6;i++)mk(box(22,.8,22),Ms({color:0x3a3f46}),g,[0,34+i*10,0]);return g}

/* ================= SET 1: PERMUKAAN TELUK MEKSIKO ================= */
const surf=outdoor('#8cb6dc','#d8e2ea',800,6000);AS.sun(surf,[300,400,200],120,2.4);AS.sea(surf,0,0,12000,12000,0);
const SHIP=rship(surf);SHIP.position.set(0,0,0);SHIP.rotation.y=.3;
const ROS=rosette(surf);COL.item(ROS,[0,m(.3),0],[0,m(1.3),0],m(.8),'rosette');const cable=mk(cyl(.03,.03,1,6),Ms({color:0x2a2a2a}),surf);
const RIG=rig(surf);RIG.position.set(m(-900),0,m(-1500));const fireS=puffs(surf,18,40,0xff7a1a,.9,true),smokeS=puffs(surf,22,80,0x2e2f33,.8);
// lapisan minyak di permukaan (gelap kecokelatan, mengilap) — lapisan tipis datar
const SLICK=new THREE.Group();surf.add(SLICK);{const sl=ctex(512,512,(c,w,h)=>{c.clearRect(0,0,w,h);c.filter='blur(5px)';for(let i=0;i<260;i++){const x=w*(.15+.7*hash(i+3)),y=h*(.1+.8*hash(i+4)),rx=w*(.04+.12*hash(i+5)),ry=rx*(.12+.2*hash(i+6));c.fillStyle=['rgba(20,14,8,.5)','rgba(45,30,15,.42)','rgba(30,20,10,.48)','rgba(70,48,24,.28)'][i%4];c.beginPath();c.ellipse(x,y,rx,ry,-.5+.3*(hash(i+7)-.5),0,PI*2);c.fill()}});sl.wrapS=sl.wrapT=THREE.ClampToEdgeWrapping;sl.repeat.set(1,1);
 const s=mk(new THREE.PlaneGeometry(m(1500),m(1500)).rotateX(-PI/2),Ms({...PO,color:0xffffff,map:sl,roughness:.12,metalness:.15,transparent:true,depthWrite:false}),SLICK,[-700,.08,-1250]);s.castShadow=false;s.renderOrder=2}
const aK=()=>aY(-6,2.8,1.9);

/* ================= SET 2: LAUT DALAM (±1.100 m) ================= */
const deep=new THREE.Scene();deep.background=new THREE.Color(0x0c2a3e);deep.fog=new THREE.Fog(0x0c2a3e,m(40),m(420));deep.add(new THREE.HemisphereLight(0x8cc4e0,0x14303e,1.7));
{const l=new THREE.DirectionalLight(0x9fd0ea,.9);l.position.set(m(40),m(120),m(60));deep.add(l)}
const mud=ctex(256,256,(c,w,h)=>{c.fillStyle='#4a4a3e';c.fillRect(0,0,w,h);for(let i=0;i<5000;i++){c.fillStyle=['#424236','#55554a','#3a3a30'][i%3];c.fillRect(hash(i*3+.3)*w,hash(i*3+.7)*h,2,2)}},[40,40]);
mk(new THREE.PlaneGeometry(m(4000),m(4000)).rotateX(-PI/2),Ms({...PO,color:0xffffff,map:mud,roughness:1}),deep,[0,0,0]).castShadow=false;
// kepala sumur + BOP di dasar (asal minyak)
const WH=new THREE.Group();deep.add(WH);mk(box(6,10,6,.3),Ms({color:0xd8b020,roughness:.6}),WH,[0,5,0]);mk(cyl(.8,.8,5,16),STEEL,WH,[0,12.5,0]);mk(box(8,.6,8),DSTEEL,WH,[0,.3,0]);
const leak=puffs(deep,16,3,0x3a2614,.85);
// gumpalan minyak terdispersi (tetesan halus) yang memanjang ke barat daya, di ketinggian ±400 m di atas dasar → diperkecil: dunia laut dalam disusun relatif (dasar y=0, gumpalan y 60–110)
/*butiran: tetesan minyak terdispersi (bukan air) sangat halus di gumpalan*/const plume=dots(deep,700,new THREE.SphereGeometry(m(1.1),8,6),Ms({color:0xc08a50,emissive:0x4a2a10,roughness:.6,transparent:true,opacity:.7}));
const PL=[];for(let q=0;q<700;q++){const f=hash(q+11);PL.push([-f*220+(hash(q+12)-.5)*20*(1+f*2),70+(hash(q+13)-.5)*25*(1+f),f*120+(hash(q+14)-.5)*20*(1+f*2)])}
// rembesan alami di dasar (gelembung minyak) + tiang ukur kedalaman
const seepP=puffs(deep,12,1.5,0x6a4a24,.7);const SEEP=V(m(60),0,m(-40));
const pole=new THREE.Group();pole.position.set(m(30),0,m(30));deep.add(pole);mk(cyl(.5,.5,110,10),Ms({color:0xd8dde2}),pole,[0,55,0]);for(let k=0;k<=11;k++)mk(box(3,.5,.5),Ms({color:k%2?0xe03a2a:0xf2f2ee}),pole,[1.4,k*10,0]);

/* ================= SET 3: MIKRO (bakteri & tetes minyak, diperbesar) ================= */
const micro=new THREE.Scene();micro.background=new THREE.Color(0x0b2a3a);micro.fog=new THREE.Fog(0x0b2a3a,m(4),m(14));micro.add(new THREE.HemisphereLight(0xbfe8ff,0x103040,1.6));{const l=new THREE.DirectionalLight(0xffffff,1.2);l.position.set(m(2),m(5),m(4));micro.add(l)}
const DROP=Ms({color:0x7a4a1e,roughness:.15,metalness:.1,transparent:true,opacity:.92});
const drops=[];for(let i=0;i<5;i++){drops.push(mk(new THREE.SphereGeometry(m(.45),32,20),DROP,micro,[-1.2+i*.6,(hash(i+20)-.5)*.6,-.6+hash(i+21)*1.2]))}
const BACM=Ms({color:0xe8964a,roughness:.5}),BACN=Ms({color:0x8aa0aa,roughness:.5});
/*butiran: bakteri (sel batang) padat*/const bacs=dots(micro,140,new THREE.CapsuleGeometry(m(.05),m(.16),4,8),BACM);
/*butiran: bakteri lain (abu) padat*/const bacO=dots(micro,14,new THREE.CapsuleGeometry(m(.05),m(.16),4,8),BACN);
// rantai hidrokarbon dipotong (C hitam, H putih)
const CH=new THREE.Group();CH.position.set(m(4.5),0,0);micro.add(CH);const cs=[];for(let i=0;i<12;i++){const c=mk(new THREE.SphereGeometry(m(.1),16,12),Ms({color:0x2a2a2a,roughness:.4}),CH);for(const sd of[-1,1])mk(new THREE.SphereGeometry(m(.06),12,8),Ms({color:0xf2f2ee,roughness:.4}),c,[0,sd*.13,0]);cs.push(c)}
// molekul CO₂ & H₂O
const MOL=new THREE.Group();MOL.position.set(m(8.5),0,0);micro.add(MOL);const mols=[];for(let i=0;i<10;i++){const g=new THREE.Group();MOL.add(g);if(i%2){mk(new THREE.SphereGeometry(m(.1),16,12),Ms({color:0x2a2a2a}),g);for(const sd of[-1,1])mk(new THREE.SphereGeometry(m(.09),16,12),Ms({color:0xd83a2a}),g,[sd*.17,0,0])}else{mk(new THREE.SphereGeometry(m(.11),16,12),Ms({color:0xd83a2a}),g);for(const sd of[-1,1])mk(new THREE.SphereGeometry(m(.065),12,8),Ms({color:0xf2f2ee}),g,[sd*.12,-.08,0])}mols.push(g)}
// 5 tong = seluruh tumpahan; 1 tong = gumpalan laut dalam (±20 %)
const BAR=new THREE.Group();BAR.position.set(m(13),0,0);micro.add(BAR);const bars=[];for(let i=0;i<5;i++){const b=mk(cyl(.3,.3,.9,24),Ms({color:i===2?0x9a5a24:0x7d8a96,roughness:.5,metalness:.3}),BAR,[-1.4+i*.7,-.45,0]);bars.push(b)}mk(box(4.2,.06,1.6),Ms({color:0x2f5468,roughness:.9}),BAR,[0,-.93,0]).castShadow=false;

/* ================= SAMPUL ================= */
const cov=new THREE.Scene();cov.add(new THREE.HemisphereLight(0xffffff,0x8a94a0,1.7));{const l=new THREE.DirectionalLight(0xffffff,2.4);l.position.set(m(2),m(4),m(5));cov.add(l)}
{mk(new THREE.SphereGeometry(m(.5),40,28),DROP,cov,[0,.5,0]);for(let i=0;i<16;i++){const a=i*PI/8,e=(hash(i+5)-.5)*1.2;const b=mk(new THREE.CapsuleGeometry(m(.06),m(.2),6,12),BACM,cov,[Math.cos(a)*Math.cos(e)*.58,.5+Math.sin(e)*.58,Math.sin(a)*Math.cos(e)*.58]);b.lookAt(Cm(0,.5,0));b.rotateX(PI/2)}}
function coverPose(){cam.position.copy(Cm(1.0,1.6,4.2));cam.fov=34;cam.near=m(.05);cam.far=m(20);cam.updateProjectionMatrix();cam.lookAt(Cm(0,.5,0))}

/* ================= SET aktif ================= */
const SETS={surf,deep,micro};
const GR={surf:()=>m(3.12),deep:()=>-1e9,micro:()=>-1e9};
function useSet(name,withA){const s=SETS[name];if(withA&&A.root.parent!==s)s.add(A.root);if(!withA&&A.root.parent)A.root.parent.remove(A.root);return s}
let curSet='surf';function aY(x,z,ry){/* ayah berdiri di dek kapal riset (koordinat lokal kapal) */SHIP.updateMatrixWorld(true);const p=SHIP.localToWorld(Cm(x,3.12,z));A.root.position.copy(p);A.root.rotation.y=ry+SHIP.rotation.y}
GR.surf=()=>{SHIP.updateMatrixWorld(true);return SHIP.localToWorld(Cm(0,3.12,0)).y};
const headW=()=>{A.root.updateMatrixWorld(true);return A.head.localToWorld(V(0,m(.32),0))};
const gw=(g,x,y,z)=>{g.updateMatrixWorld(true);return g.localToWorld(Cm(x,y,z))};
const sw=(x,y,z)=>gw(SHIP,x,y,z);
const camA=()=>[sw(-1.5,5.0,6.8),sw(-6,4.6,2.4),44];
const faceCU=()=>{const h=headW(),ry=A.root.rotation.y,f=V(Math.sin(ry),0,Math.cos(ry)),r=V(Math.cos(ry),0,-Math.sin(ry));return[h.clone().addScaledVector(f,m(3.8)).addScaledVector(r,m(.3)).add(V(0,-m(.2),0)),V(h.x,h.y-m(.3),h.z),39]};
const SH=[];const S=(i,f,o)=>SH.push(Object.assign({i,f},o));
// K1 hook: ayah di dek kapal riset → punch-in ke laut
S(0,0,{set:'surf',a:1,cam:(u)=>{aK();A.act('point',u+1,'happy');A.gaze=sw(-30,0,20);const [p1,t1,f1]=camA();return[p1.clone().lerp(t1,.12*e3(cl(u/2,0,1))),t1,f1]},fx:(u)=>{FX.label('Kapal riset',sw(10,11,0),u-.5,150,-110)}});
S(0,.6,{set:'micro',bac:1,cam:(u)=>[Cm(.3,.9,3.4-u*.1),Cm(0,0,0),42]});
// K2 rig meledak & terbakar
S(1,0,{set:'surf',fire:1,cam:(u)=>[Cm(-500+u*8,60,-900),Cm(-900,40,-1500),40],fx:(u)=>{FX.label('Deepwater Horizon',Cm(-900,100,-1500),u-.4,150,-110)}});
// K3 tumpahan terbesar (lapisan minyak)
S(2,0,{set:'surf',fire:1,cam:(u)=>[Cm(-250,520,-450+u*6),Cm(-700,0,-1250),44],fx:(u)=>{FX.label('Lapisan minyak',Cm(-500,0,-900),u-.4,-150,-110)}});
// K4 gumpalan di laut dalam ±1.100 m
S(3,0,{set:'deep',plume:1,cam:(u)=>[Cm(60,85-u,90),Cm(-40,70,40),46],fx:(u)=>{FX.label('Gumpalan minyak',Cm(-40,72,40),u-.4,-150,-110);FX.label('Tiang ukur',gw(pole,0,100,0),u-2.4,150,-110)}});
// K5 memanjang ±10 km dari sumur
S(4,0,{set:'deep',plume:1,leak:1,cam:(u)=>{const k=e3(cl((u-.8)/2.4,0,1));return[Cm(40,18,62).lerp(Cm(110,55,150),k),Cm(-8,17,0).lerp(Cm(-70,62,45),k),46]},fx:(u)=>{FX.label('Sumur',gw(WH,0,13,0),u-.3,150,-110)}});
// K6 dua kapal + rosette sampel
S(5,0,{set:'surf',cast:1,cam:(u)=>[sw(-34,9,24),sw(-27,2,6),42],fx:(u)=>{FX.label('Botol sampel',ROS.localToWorld(Cm(0,1.6,0)),u-.5,150,-110)}});
// K7 bakteri 2× di dalam gumpalan
S(6,0,{set:'micro',bac:1,cam:(u)=>[Cm(.2,1.0,3.8-u*.05),Cm(0,0,0),42],fx:(u)=>{FX.label('Bakteri',drops[2].position.clone().add(Cm(0,.55,0)),u-.4,150,-110);FX.label('Tetes minyak',drops[1].position.clone(),u-1.8,-150,-110)}});
// K8 siapa yang menaruh? (ayah berpikir di dek)
S(7,0,{set:'surf',a:1,cam:(u)=>{aK();A.act('think',u,'think');A.gaze=null;return camA()}});
// K9 rembesan alami di dasar
S(8,0,{set:'deep',seep:1,cam:(u)=>[SEEP.clone().add(Cm(14,10,22)),SEEP.clone().add(Cm(0,4,0)),42],fx:(u)=>{FX.label('Rembesan alami',SEEP.clone().add(Cm(0,3,0)),u-.4,150,-110)}});
// K10 makan & berkembang biak
S(9,0,{set:'micro',bac:1,grow:1,cam:(u)=>[Cm(.6,.8,3.0),Cm(0,0,0),42]});
// K11 90 % spesies baru
S(10,0,{set:'micro',bac:1,mix90:1,cam:(u)=>[Cm(-.4,1.1,3.4),Cm(0,0,0),42],fx:(u)=>{FX.label('Spesies baru (90%)',drops[2].position.clone().add(Cm(0,.6,0)),u-.6,150,-110)}});
// K12 rantai minyak dipecah
S(11,0,{set:'micro',chain:1,cam:(u)=>[Cm(4.5,.6,3.0),Cm(4.5,0,0),42],fx:(u)=>{FX.label('Rantai minyak',Cm(3.5,.3,0),u-.3,-150,-110)}});
// K13 → CO₂ + air
S(12,0,{set:'micro',mols:1,cam:(u)=>[Cm(8.5,.6,3.0),Cm(8.5,0,0),42],fx:(u)=>{FX.label('CO₂',mols[1].position.clone().add(Cm(8.5,.2,0)),u-.4,150,-110);FX.label('Air',mols[0].position.clone().add(Cm(8.5,.2,0)),u-1.2,-150,-110)}});
// K14 separuh tiap ±3 hari (tetes menyusut)
S(13,0,{set:'micro',bac:1,shrink:1,cam:(u)=>[Cm(.2,.8,3.2),Cm(0,0,0),42]});
// K15 gumpalan terurai sampai tak terdeteksi
S(14,0,{set:'deep',plume:1,fade:1,cam:(u)=>[Cm(60,85,90),Cm(-40,70,40),46]});
// K16 cuma ±20 % dari tumpahan
S(15,0,{set:'micro',cam:(u)=>[Cm(13,.6,3.4),Cm(13,-.3,0),40],fx:(u)=>{FX.label('Gumpalan laut dalam',bars[2].position.clone().add(Cm(13,.6,0)),u-.4,150,-110);FX.chip('SISANYA TETAP MASALAH',Cm(13,.9,0),u-2.6,'bad')}});
// K17 SELAMAT
// K18 CTA

/* ================= render(t) ================= */
SH.forEach(s=>{s.t0=s.f?ST[s.i]+s.f*DUR[s.i]:(s.i===0?0:ST[s.i])});SH.forEach((s,k)=>{s.t1=k<SH.length-1?SH[k+1].t0:TOTAL});
const lineAt=t=>{for(let i=N-1;i>=0;i--)if(t>=ST[i]-.03)return i;return 0};
const nsh=v=>v<0?v:v+.36;
const RT=r=>Math.max(1,Math.round(r*TOTAL))/TOTAL;
const FOVK=.72;/* 16:9: fov potret dipersempit supaya subjek tetap besar */
function render(t){t=cl(t,0,TOTAL-1e-3);
 let k=SH.findIndex(s=>t>=s.t0&&t<s.t1);if(k<0)k=SH.length-1;const sh=SH[k],u=t-sh.t0,T=sh.t1-sh.t0;
 curSet=sh.set;const sc=useSet(sh.set,!!sh.a);A.gaze=null;
 // api & asap rig
 fireS.forEach((s,i)=>{const ph=(t*.5+i/18)%1;s.visible=!!sh.fire;s.position.copy(Cm(-900+(hash(i+30)-.5)*70,40+ph*60,-1500+(hash(i+31)-.5)*50));s.scale.setScalar(m(30+ph*40));s.material.opacity=.9*(1-ph)});
 smokeS.forEach((s,i)=>{const ph=(t*.12+i/22)%1;s.visible=!!sh.fire;s.position.copy(Cm(-900+(hash(i+40)-.5)*60+ph*120,90+ph*260,-1500+(hash(i+41)-.5)*60));s.scale.setScalar(m(60+ph*140));s.material.opacity=.8*(1-ph)});
 RIG.visible=!!sh.fire;SLICK.visible=sh.i===2;
 // rosette diturunkan dari A-frame
 {const top=sw(-25,10,0),dn=sh.cast?cl(u/3,0,1)*6.8:0;ROS.position.copy(top.clone().add(Cm(-3.6,-2.5-dn,0)));ROS.visible=!!sh.cast;cable.visible=!!sh.cast;const a=top.clone().add(Cm(-3.6,0,0)),b=ROS.position.clone().add(Cm(0,1.5,0)),d=b.clone().sub(a);cable.position.copy(a.clone().add(b).multiplyScalar(.5));cable.scale.y=Math.max(1e-4,d.length()/U);cable.quaternion.setFromUnitVectors(V(0,1,0),d.normalize())}
 // laut dalam: gumpalan (memudar di K15), bocoran sumur, rembesan
 const fade=sh.fade?e3(cl(u/3.5,0,1)):0;plume.im.visible=!!sh.plume;if(sh.plume)plume.set(q=>{const P=PL[q];const p=Cm(P[0]+Math.sin(t*.2+q)*1.5,P[1]+Math.sin(t*.3+q*1.3),P[2]);p.s=Math.max(1e-4,(1-fade)*(.6+hash(q+15)*.8));return p});
 leak.forEach((s,i)=>{const ph=(t*.3+i/16)%1;s.visible=!!sh.leak;s.position.copy(Cm((hash(i+50)-.5)*3-ph*20,14+ph*50,(hash(i+51)-.5)*3+ph*10));s.scale.setScalar(m(3+ph*10));s.material.opacity=.85*(1-ph)});
 seepP.forEach((s,i)=>{const ph=(t*.35+i/12)%1;s.visible=!!sh.seep;s.position.copy(SEEP.clone().add(Cm((hash(i+60)-.5)*2,ph*10,(hash(i+61)-.5)*2)));s.scale.setScalar(m(.6+ph*1.2));s.material.opacity=.7*(1-ph)});
 // mikro: bakteri mengerubungi tetes minyak, berkembang biak (K10), 90 % oranye (K11), tetes menyusut (K14)
 const nB=sh.grow?Math.floor(30+110*e3(cl(u/3,0,1))):sh.bac?140:0;const sh_=sh.shrink?1-.5*e3(cl(u/2.6,0,1)):1;
 drops.forEach((d,i)=>{d.scale.setScalar(sh_);d.visible=sh.i!==11&&sh.i!==12&&sh.i!==15});
 bacs.im.visible=!!sh.bac;if(sh.bac)bacs.set(q=>{const d=drops[q%5],a=hash(q+70)*PI*2,e=(hash(q+71)-.5)*2.6,r=.45*sh_+.08;const p=d.position.clone().add(Cm(Math.cos(a)*Math.cos(e)*r,Math.sin(e)*r,Math.sin(a)*Math.cos(e)*r));p.s=q<nB?1:1e-4;p.r=t*.6+q;return p});
 bacO.im.visible=!!sh.mix90;if(sh.mix90)bacO.set(q=>{const d=drops[q%5],a=hash(q+90)*PI*2+1,e=(hash(q+91)-.5)*2.4,r=.53;const p=d.position.clone().add(Cm(Math.cos(a)*Math.cos(e)*r,Math.sin(e)*r,Math.sin(a)*Math.cos(e)*r));p.r=q;return p});
 {const br=sh.chain?e3(cl((u-.6)/1.6,0,1)):0;cs.forEach((c,i)=>{const g_=Math.floor(i/3);c.position.set(m(-1.1+i*.2+(g_-1.5)*.25*br),m(.06*Math.sin(i*1.3)+(g_%2?.15:-.15)*br),0)})}
 mols.forEach((g,i)=>{g.position.set(m(-1.4+(i%5)*.7+.05*Math.sin(t+i)),m((Math.floor(i/5)-.5)*.6+.05*Math.cos(t*1.3+i)),m((hash(i+95)-.5)*.6));g.rotation.set(t*.4+i,t*.3,0);g.scale.setScalar(sh.mols?e3(cl((u-i*.1)/.8,0,1))+1e-4:1)});
 let [pos,tg,fov]=sh.cam(u,T);cam.position.copy(pos);cam.fov=(fov||40)*FOVK;cam.updateProjectionMatrix();cam.lookAt(tg);autoNear(cam,tg,U);
 sh.cam(u,T);
 LQ.update(t);
 if(window.__cover){coverPose();R.setClearColor(0,0);R.render(cov,cam);FX.begin();FX.end();return}
 R.render(sc,cam);
 FX.begin();
 const gr_=sh.cast?(()=>0):GR[sh.set];checkCast(THREE,C,sc,gr_,{U,t,shot:k});
 COL.check(sc,cam,{t,shot:k,ground:gr_});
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
