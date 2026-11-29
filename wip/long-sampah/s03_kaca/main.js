
/* ---------- botol kaca (hijau/cokelat/bening) & pecahan ---------- */
const BOTG=new THREE.LatheGeometry([[0,0],[.036,0],[.038,.01],[.038,.19],[.03,.22],[.014,.25],[.013,.3],[.015,.305],[0,.305]].map(([x,y])=>new THREE.Vector2(m(x),m(y))),14);
const GCOL=[0x2f7a3a,0x7a4a1e,0xd8e8e0,0x3e8a4a,0x6a3a14];
const GLM=Ms({color:0xffffff,roughness:.12,metalness:.1,transparent:true,opacity:.85,side:THREE.DoubleSide});
const CHIPG=new THREE.DodecahedronGeometry(m(.022),0);
// bak beton terbuka berisi gunungan botol (tampak berkilau)
function bottlePile(parent,x,z,w,d,h,n,seed){const g=new THREE.Group();g.position.set(m(x),0,m(z));parent.add(g);const C_=Ms({color:0xb9b6ae,roughness:.95});
 mk(box(w,1.4,.3),C_,g,[0,.7,-d/2]);for(const sd of[-1,1])mk(box(.3,1.4,d),C_,g,[sd*w/2,.7,0]);
 const core=mk(new THREE.SphereGeometry(m(1),24,14,0,PI*2,0,PI/2),Ms({color:0x4a5a44,roughness:.6}),g,[0,0,-d*.1],null,[w*.42,h*.92,d*.42]);
 const im=new THREE.InstancedMesh(BOTG,GLM,n);im.castShadow=true;g.add(im);const o=new THREE.Object3D();
 for(let i=0;i<n;i++){const a=hash(i+seed)*PI*2,r=Math.sqrt(hash(i+seed+1));const px=Math.cos(a)*r*w*.42,pz=Math.sin(a)*r*d*.42-d*.1,py=h*Math.sqrt(Math.max(0,1-r*r))*.95;
  o.position.set(m(px),m(py),m(pz));o.rotation.set(hash(i+seed+2)*6,hash(i+seed+3)*6,hash(i+seed+4)*6);o.updateMatrix();im.setMatrixAt(i,o.matrix);im.setColorAt(i,new THREE.Color(GCOL[i%5]))}
 return g}
// pemuat beroda (skid loader) kuning, haluan +x; bucket digerakkan lewat userData.set(lift 0..1, tilt)
function loader(parent){const g=new THREE.Group();parent.add(g);const Y=Ms({color:0xf0b020,roughness:.5});
 mk(box(2.6,1.2,1.6,.1),Y,g,[0,1.0,0]);mk(box(1.2,1.2,1.4,.08),Ms({color:0x2a2f36,roughness:.4}),g,[-.2,2.1,0]);mk(box(1.0,.9,.04),DARKW,g,[.42,2.15,0],[0,PI/2,0]);
 for(const [x,sd] of[[.8,1],[.8,-1],[-.8,1],[-.8,-1]])mk(cyl(.42,.42,.35,22),AS.MAT.rubber,g,[x,.42,sd*.95],[PI/2,0,0]);
 const arm=new THREE.Group();arm.position.set(m(-.9),m(2.0),0);g.add(arm);for(const sd of[-1,1])mk(box(2.6,.18,.14),Y,arm,[1.3,0,sd*.85]);
 const bk=new THREE.Group();bk.position.set(m(2.6),0,0);arm.add(bk);const BK=Ms({color:0x3a3f46,roughness:.5,metalness:.4,side:THREE.DoubleSide});mk(box(.06,.7,1.9),BK,bk,[.05,0,0]);mk(box(.6,.06,1.9),BK,bk,[.35,-.35,0]);for(const sd of[-1,1])mk(box(.6,.7,.05),BK,bk,[.35,0,sd*.95]);
 g.userData.set=(lift,tilt)=>{arm.rotation.z=lerp(-.62,.42,lift);bk.rotation.z=-arm.rotation.z+tilt};g.userData.bk=bk;g.userData.set(0,0);return g}
const DARKW=Ms({color:0x1f2a33,roughness:.15,metalness:.4});

/* ================= SET 1: FASILITAS GLASS HALF FULL (halaman beton + atap terbuka) ================= */
const fac=outdoor('#8fbfe6','#e6ecef',120,900);AS.sun(fac,[-40,60,40],45,2.4);AS.ground(fac,1500,'dirt');
mk(new THREE.PlaneGeometry(m(60),m(40)).rotateX(-PI/2),Ms({...PO,color:0xffffff,roughness:.95,map:AS.MAT.concrete.map}),fac,[0,.02,0]).castShadow=false;
// atap baja terbuka (gudang) di belakang
{const sh=new THREE.Group();sh.position.set(m(4),0,m(-9));fac.add(sh);for(const x of[-10,-5,0,5,10])for(const z of[-4,4])mk(box(.3,7,.3),STEEL,sh,[x,3.5,z]);mk(box(21,.3,9),Ms({color:0x8a949c,roughness:.5,metalness:.4}),sh,[0,7.1,0]);mk(box(21,5,.2),Ms({color:0xd9dcd8,roughness:.8}),sh,[0,2.5,-4.4])}
const pile1=bottlePile(fac,-9,-3,7,6,2.6,420,11),pile2=bottlePile(fac,-1.5,-6.5,6,5,2.2,320,77);
// titik antar: tong biru berisi botol + truk bak terbuka
const bins=[];for(let i=0;i<4;i++){const b=new THREE.Group();b.position.set(m(-12+i*1.1),0,m(4.5));fac.add(b);mk(box(.8,1.0,.9,.05),Ms({color:0x2f6bd6,roughness:.5}),b,[0,.52,0]);
 const im=new THREE.InstancedMesh(BOTG,GLM,9);b.add(im);const o=new THREE.Object3D();for(let k=0;k<9;k++){o.position.set(m((k%3-1)*.2),m(.78+hash(k+i*9)*.1),m((Math.floor(k/3)-1)*.22));o.rotation.set(1.2+hash(k+3)*.6,hash(k)*6,hash(k+1));o.updateMatrix();im.setMatrixAt(k,o.matrix);im.setColorAt(k,new THREE.Color(GCOL[(k+i)%5]))}bins.push(b);
 COL.solid(b.children[0],null,'tong-antar')}
const TRK=new THREE.Group();TRK.position.set(m(-15.5),0,m(1.6));TRK.rotation.y=-.2;fac.add(TRK);{const W=Ms({color:0xe9ecee,roughness:.4});mk(box(2.2,1.4,2.0,.15),W,TRK,[1.6,1.3,0]);mk(box(2.8,.5,2.0),W,TRK,[-.9,.9,0]);for(const sd of[-1,1])mk(box(2.8,.5,.06),W,TRK,[-.9,1.4,sd*.98]);mk(box(.9,.7,1.9),DARKW,TRK,[2.5,1.6,0],[0,0,-.4]);
 for(const [x,sd] of[[1.6,1],[1.6,-1],[-1.4,1],[-1.4,-1]])mk(cyl(.4,.4,.28,22),AS.MAT.rubber,TRK,[x,.4,sd*.95],[PI/2,0,0])}
// tempat sampah kota (sebelum ada daur ulang): botol ikut sampah biasa (K2)
const DUMP=new THREE.Group();DUMP.position.set(m(10),0,m(6));fac.add(DUMP);mk(box(2.0,1.3,1.4,.06),Ms({color:0x2a5a3a,roughness:.6}),DUMP,[0,.7,0]);{const im=new THREE.InstancedMesh(BOTG,GLM,14);DUMP.add(im);const o=new THREE.Object3D();for(let k=0;k<14;k++){o.position.set(m((k%7-3)*.24),m(1.33+hash(k+50)*.08),m((Math.floor(k/7)-.5)*.5));o.rotation.set(1.4,hash(k)*6,hash(k+2)*.6);o.updateMatrix();im.setMatrixAt(k,o.matrix);im.setColorAt(k,new THREE.Color(GCOL[k%5]))}}
mk(box(1.9,.12,1.3),Ms({color:0x4a4e44,roughness:.9}),DUMP,[0,1.3,0]);/* kantong sampah di atas */
// corong penghancur (mesin cacah kaca) + konveyor ke ayakan getar
const GX=3,GZ=0,gran=granulator(fac,GX,GZ);
const cv=conveyor(fac,[GX-.2,.55,GZ],[GX+6.5,2.4,GZ],{w:.6,cleat:.5,legs:[1.5,3.5,5.5],name:'konveyor-kaca'});
// ayakan getar 3 tingkat (miring) di atas 3 tumpukan: cullet (gerbong), pasir kasar, serbuk halus
const SCR=new THREE.Group();SCR.position.set(m(GX+8.2),0,m(GZ));fac.add(SCR);const SF=Ms({color:0x2f6bd6,roughness:.45,metalness:.3}),MESH=Ms({color:0x9aa3ab,roughness:.4,metalness:.6,transparent:true,opacity:.7,side:THREE.DoubleSide});
for(const x of[-1.4,1.4])for(const z of[-.8,.8])mk(box(.15,2.2,.15),SF,SCR,[x,1.1,z]);
const decks=[];for(let k=0;k<3;k++){const dk=new THREE.Group();dk.position.set(0,m(2.3-k*.45),0);dk.rotation.z=-.12;SCR.add(dk);mk(box(2.8,.03,1.4),MESH,dk);for(const sd of[-1,1])mk(box(2.8,.25,.05),SF,dk,[0,.1,sd*.72]);decks.push(dk)}
const PILES=[{x:GX+12.5,c:0x5f8a62,s:.03,name:'Kerikil kaca'},{x:GX+8.2,c:0xdad8cc,s:.012,name:'Pasir kasar'},{x:GX+5.6,c:0xf2f1ea,s:.006,name:'Serbuk halus'}];
PILES.forEach((p,i)=>{const z=GZ+3.2;p.z=z;if(i===0)return;const g=mk(new THREE.ConeGeometry(m(1.4),m(1.0),28),Ms({color:p.c,roughness:.9}),fac,[p.x,.52,z]);p.mesh=g});
// gerbong kereta terbuka untuk cullet + rel
const RC=new THREE.Group();RC.position.set(m(GX+12.5),0,m(GZ+3.2));RC.rotation.y=PI/2;fac.add(RC);{const RM=Ms({color:0x6e7378,roughness:.6,metalness:.4,side:THREE.DoubleSide});mk(box(12,.2,3),RM,RC,[0,.9,0]);for(const sd of[-1,1]){mk(box(12,1.9,.08),RM,RC,[0,1.85,sd*1.46]);mk(box(.08,1.9,3),RM,RC,[sd*5.96,1.85,0])}}mk(box(11.8,.1,2.8),Ms({color:0x5f8a62,roughness:.9}),RC,[0,2.2,0]);for(const x of[-4,4])for(const sd of[-1,1])mk(cyl(.45,.45,.2,20),DSTEEL,RC,[x,.45,sd*1.2],[PI/2,0,0]);
for(const sd of[-1,1])mk(box(.1,.12,60),STEEL,fac,[GX+12.5+sd*1.2,.08,GZ+3.2]);
// pemuat
const LD=loader(fac);
/*butiran: pecahan kaca padat di konveyor & jatuh dari ayakan*/const chips=dots(fac,140,CHIPG,Ms({color:0xffffff,roughness:.2,metalness:.1}));
/*butiran: botol yang dituang dari bucket (padat)*/const fall=dots(fac,10,BOTG,GLM);

/* ================= SET 2: PENAMPANG PANTAI LOUISIANA (studio) ================= */
const sec=new THREE.Scene();sec.background=new THREE.Color(0xcfd9e0);sec.add(new THREE.HemisphereLight(0xffffff,0x8a95a0,1.6));AS.sun(sec,[-6,12,10],16,2.0);
mk(new THREE.PlaneGeometry(m(60),m(30)).rotateX(-PI/2),Ms({...PO,color:0x9aa5b0,roughness:.9}),sec,[0,0,0]).castShadow=false;
// diorama: dasar lumpur, air keruh cokelat, rawa (tepi tergerus), tanggul pasir kaca + tanaman
const DIO=new THREE.Group();sec.add(DIO);mk(box(10,.8,4),Ms({color:0x6a5a44,roughness:.95}),DIO,[0,.4,0]);
const marsh=mk(box(4,.6,4),Ms({color:0x5f7a3a,roughness:.9}),DIO,[-3,1.1,0]);
const MUD=LQ.body(m(6),m(.55),m(3.96),{color:0x6a5a3a,opacity:.55});MUD.mesh.position.set(m(2),m(.8),0);DIO.add(MUD.mesh);
const chunks=[];for(let i=0;i<5;i++)chunks.push(mk(box(.5,.4,.7),Ms({color:0x5f7a3a,roughness:.9}),DIO,[-.8,1.2,-1.4+i*.7]));
const berm=mk(new THREE.CylinderGeometry(m(.25),m(1.1),m(.7),4,1).rotateY(PI/4),Ms({color:0xdad8cc,roughness:.9}),DIO,[1.6,1.15,0],null,[1,1,2.6]);
const plants=[];for(let i=0;i<14;i++){const p=new THREE.Group();p.position.set(m(1.3+hash(i+5)*.6),m(1.5),m(-1.2+hash(i+6)*2.4));DIO.add(p);for(let k=0;k<5;k++)mk(new THREE.ConeGeometry(m(.02),m(.35),4),Ms({color:0x5a9a3a,roughness:.7}),p,[Math.cos(k)*.03,.17,Math.sin(k)*.03],[Math.sin(k)*.25,0,Math.cos(k)*.25]);plants.push(p)}
// uji butiran: kasar (diam) vs halus (hanyut) di arus
/*butiran: butir pasir kaca kasar (padat)*/const coarse=dots(sec,60,new THREE.DodecahedronGeometry(m(.05),0),Ms({color:0xdad8cc,roughness:.6}));
/*butiran: serbuk kaca halus (padat) terbawa arus*/const fine=dots(sec,90,new THREE.DodecahedronGeometry(m(.015),0),Ms({color:0xf6f5ee,roughness:.6}));
const TANK=new THREE.Group();TANK.position.set(m(9),0,0);sec.add(TANK);mk(box(4,1.0,1.2),GLASS({opacity:.25}),TANK,[0,.6,0]);const tw=LQ.body(m(3.9),m(.7),m(1.1),{color:0x8aa0a8,opacity:.35});tw.mesh.position.y=m(.12);TANK.add(tw.mesh);mk(box(4,.08,1.2),Ms({color:0x3a3f46}),TANK,[0,.04,0]);
// karung pasir 25 pon ditumpuk
const SB=new THREE.Group();SB.position.set(m(-9),0,0);sec.add(SB);const SBM=Ms({color:0xeeeee6,roughness:.95});const sbs=[];for(let i=0;i<10;i++){const r=i<4?0:i<7?1:i<9?2:3,k=i<4?i:i<7?i-4:i<9?i-7:0,n=[4,3,2,1][r];const s=mk(new RBG(m(.55),m(.18),m(.32),3,m(.07)),SBM,SB,[(k-(n-1)/2)*.57,.09+r*.18,0]);sbs.push(s);COL.item(s,[-m(.2),0,0],[m(.2),0,0],m(.08),'karung-pasir')}
// pasir (silika) → kaca: butir pasir & botol
const SIL=new THREE.Group();SIL.position.set(m(15),0,0);sec.add(SIL);/*butiran: pasir silika padat*/const silica=dots(SIL,160,new THREE.DodecahedronGeometry(m(.03),0),Ms({color:0xe6d9b0,roughness:.8}));
silica.set(q=>{const a=hash(q+200)*PI*2,r=Math.sqrt(hash(q+201))*.7;const p=Cm(-.55+Math.cos(a)*r*.6,.03+(1-r/.7)*.3*hash(q+202),Math.sin(a)*r*.5);return p});
const bigBot=mk(BOTG,Ms({color:0x3e8a4a,roughness:.1,transparent:true,opacity:.85,side:THREE.DoubleSide}),SIL,[.45,0,0],null,[3,3,3]);

/* ================= SAMPUL ================= */
const cov=new THREE.Scene();cov.add(new THREE.HemisphereLight(0xffffff,0x8a94a0,1.7));{const l=new THREE.DirectionalLight(0xffffff,2.4);l.position.set(m(3),m(6),m(5));cov.add(l)}
{const b=mk(BOTG,Ms({color:0x3e8a4a,roughness:.1,transparent:true,opacity:.95,side:THREE.DoubleSide}),cov,[-.15,.12,0],[0,0,-.5],[2.4,2.4,2.4]);mk(new THREE.ConeGeometry(m(.45),m(.28),40),Ms({color:0xdad8cc,roughness:.9}),cov,[.15,.14,.05])}
function coverPose(){cam.position.copy(Cm(.4,1.1,4.8));cam.fov=30;cam.near=m(.05);cam.far=m(20);cam.updateProjectionMatrix();cam.lookAt(Cm(.08,.32,0))}

/* ================= SET aktif ================= */
const SETS={fac,sec};
const GR={fac:()=>m(.02),sec:()=>m(0)};
function useSet(name,withA){const s=SETS[name];if(withA&&A.root.parent!==s)s.add(A.root);if(!withA&&A.root.parent)A.root.parent.remove(A.root);return s}
let curSet='fac';const aY=(x,z,ry,y)=>{const yy=y??GR[curSet](m(x),m(z))/U;A.root.position.set(m(x),m(yy),m(z));A.root.rotation.y=ry};
const headW=()=>{A.root.updateMatrixWorld(true);return A.head.localToWorld(V(0,m(.32),0))};
const gw=(g,x,y,z)=>{g.updateMatrixWorld(true);return g.localToWorld(Cm(x,y,z))};
const aK=()=>aY(-10.2,6.2,-.52);
const camA=()=>[Cm(-12.6,1.75,10.4),Cm(-10,1.6,4.6),44];
const faceCU=()=>{const h=headW(),ry=A.root.rotation.y,f=V(Math.sin(ry),0,Math.cos(ry)),r=V(Math.cos(ry),0,-Math.sin(ry));return[h.clone().addScaledVector(f,m(3.4)).addScaledVector(r,m(.3)).add(V(0,-m(.2),0)),V(h.x,h.y-m(.25),h.z),39]};
const SH=[];const S=(i,f,o)=>SH.push(Object.assign({i,f},o));
// K1 hook: ayah di titik antar botol, gunungan botol di belakang → punch-in ke pasir kasar
S(0,0,{set:'fac',a:1,cam:(u)=>{aK();A.act('present',u+1,'happy');A.gaze=null;const [p1,t1,f1]=camA(),k=e3(cl((u-1.2)/1.8,0,1)),pp=V(m(PILES[1].x),m(.6),m(PILES[1].z));return[p1.clone().lerp(pp.clone().add(Cm(0,2.0,4.2)),k),t1.clone().lerp(pp,k),lerp(f1,40,k)]},fx:(u)=>{FX.label('Botol bekas',gw(pile1,0,2.7,0),u-.6,150,-110);FX.label('Pasir kaca',V(m(PILES[1].x),m(1.0),m(PILES[1].z)),u-3.0,150,-110)}});
// K2 dulu: botol ke tempat sampah
S(1,0,{set:'fac',cam:(u)=>[gw(DUMP,2.6,2.4,3.6-u*.05),gw(DUMP,0,1.1,0),40],fx:(u)=>{FX.label('Tempat sampah',gw(DUMP,0,1.5,0),u-.4,150,-110)}});
// K3 fasilitas Glass Half Full (wide)
S(2,0,{set:'fac',cam:(u)=>[Cm(14-u*.3,11,18),Cm(0,1.5,-2),44],fx:(u)=>{FX.label('Glass Half Full',Cm(4,7.4,-9),u-.4,-150,-110)}});
// K4 dikumpulkan (tong biru + truk)
S(3,0,{set:'fac',cam:(u)=>[Cm(-9.6+u*.1,2.6,8.2),Cm(-12.5,.9,4.2),42],fx:(u)=>{FX.label('Tong botol',gw(bins[1],0,1.1,0),u-.4,150,-110);FX.label('Truk pengumpul',gw(TRK,0,2.2,0),u-1.8,-150,-110)}});
// K5 alat berat → corong penghancur
S(4,0,{set:'fac',load:1,cam:(u)=>[Cm(GX-3.6,4.8,7.6),Cm(GX-1.4,2.6,0),44],fx:(u)=>{FX.label('Corong penghancur',gw(gran,0,3.6,0),u-.8,150,-110)}});
// K6 dihancurkan → konveyor
S(5,0,{set:'fac',run:1,cam:(u)=>[cv.at(3.6,0).multiplyScalar(U).add(Cm(.6,1.4,2.6)),cv.at(3.2,0).multiplyScalar(U),40],fx:(u)=>{FX.label('Pecahan kaca',cv.at(3.2,0).multiplyScalar(U).add(Cm(0,.06,0)),u-.4,150,-110)}});
// K7 ±3.000 pon/jam (wide mesin)
S(6,0,{set:'fac',run:1,load:1,cam:(u)=>[Cm(GX+3,6.5,11-u*.1),Cm(GX+4,1.5,0),44]});
// K8 disaring (ayakan 3 tingkat)
S(7,0,{set:'fac',run:1,cam:(u)=>[gw(SCR,2.6,4.0,6.4),gw(SCR,0,1.6,.6),42],fx:(u)=>{FX.label('Ayakan',gw(SCR,0,2.6,0),u-.3,150,-110)}});
// K9 paling besar → kereta → botol baru
S(8,0,{set:'fac',run:1,cam:(u)=>[Cm(GX+18.5,6.5,9.5-u*.1),Cm(GX+12.5,2,2.5),42],fx:(u)=>{FX.label('Gerbong kereta',gw(RC,0,3.2,0),u-.4,150,-110);FX.label('Kerikil kaca',V(m(PILES[0].x),m(2.3),m(PILES[0].z)),u-1.4,-150,-110)}});
// K10 serbuk halus
S(9,0,{set:'fac',run:1,cam:(u)=>[V(m(PILES[2].x-.6),m(2.0),m(PILES[2].z+3.6)),V(m(PILES[2].x),m(.5),m(PILES[2].z)),40],fx:(u)=>{FX.label('Serbuk halus',V(m(PILES[2].x),m(1.05),m(PILES[2].z)),u-.4,150,-110)}});
// K11 pasir kasar paling dicari
S(10,0,{set:'fac',run:1,cam:(u)=>[V(m(PILES[1].x+1.2),m(1.8),m(PILES[1].z+2.6)),V(m(PILES[1].x),m(.6),m(PILES[1].z)),38],fx:(u)=>{FX.label('Pasir kasar',V(m(PILES[1].x),m(1.05),m(PILES[1].z)),u-.3,150,-110)}});
// K12 kasar tahan di tempat, halus hanyut (tangki arus)
S(11,0,{set:'sec',flow:1,cam:(u)=>[Cm(9.4,1.9,3.2),Cm(9,.4,0),40],fx:(u)=>{FX.label('Butir kasar',Cm(8.2,.25,.2),u-.6,-150,-110);FX.label('Serbuk hanyut',Cm(10,.5,.2),u-1.8,150,-110)}});
// K13 pantai Louisiana tergerus
S(12,0,{set:'sec',erode:1,cam:(u)=>[Cm(.4,3.2,6.2),Cm(-1,1,0),42],fx:(u)=>{FX.label('Rawa tergerus',Cm(-1,1.4,0),u-.3,-150,-110)}});
// K14 tanggul pasir kaca
S(13,0,{set:'sec',erode:1,berm:1,cam:(u)=>[Cm(3.6,3.0,6),Cm(1.4,1.1,0),42],fx:(u)=>{FX.label('Tanggul pasir kaca',Cm(1.6,1.55,.6),u-.4,150,-110)}});
// K15 tanaman asli tumbuh
S(14,0,{set:'sec',erode:1,berm:1,grow:1,cam:(u)=>[Cm(2.8,2.2,3.0-u*.05),Cm(1.6,1.5,0),38],fx:(u)=>{FX.label('Tanaman asli',plants[3].localToWorld(V(0,m(.35),0)),u-.8,150,-110)}});
// K16 karung pasir 25 pon
S(15,0,{set:'sec',cam:(u)=>[gw(SB,1.4,1.4,2.6-u*.05),gw(SB,0,.35,0),38],fx:(u)=>{FX.label('Karung pasir',gw(SB,0,.75,0),u-.4,150,-110)}});
// K17 kaca dibuat dari pasir
S(16,0,{set:'sec',cam:(u)=>[gw(SIL,0,1.3,4.4-u*.05),gw(SIL,0,.45,0),40],fx:(u)=>{FX.label('Pasir silika',gw(SIL,-.55,.3,0),u-.4,-150,-110);FX.label('Botol kaca',gw(SIL,.45,.95,0),u-1.8,150,-110)}});
// K18 SELAMAT
// K19 CTA

/* ================= render(t) ================= */
SH.forEach(s=>{s.t0=s.f?ST[s.i]+s.f*DUR[s.i]:(s.i===0?0:ST[s.i])});SH.forEach((s,k)=>{s.t1=k<SH.length-1?SH[k+1].t0:TOTAL});
const lineAt=t=>{for(let i=N-1;i>=0;i--)if(t>=ST[i]-.03)return i;return 0};
const nsh=v=>v<0?v:v+.36;
const RT=r=>Math.max(1,Math.round(r*TOTAL))/TOTAL;
const HOP=V(m(GX),m(3.5),m(GZ));
const FOVK=.72;/* 16:9: fov potret dipersempit supaya subjek tetap besar */
function render(t){t=cl(t,0,TOTAL-1e-3);
 let k=SH.findIndex(s=>t>=s.t0&&t<s.t1);if(k<0)k=SH.length-1;const sh=SH[k],u=t-sh.t0,T=sh.t1-sh.t0;
 curSet=sh.set;const sc=useSet(sh.set,!!sh.a);A.gaze=null;
 // pemuat: siklus 6 detik — ambil di tumpukan, mundur, angkat, tuang ke corong (posisi fungsi waktu → kontinu)
 {const cyc=6,ph=sh.load?((t-ST[4])%cyc+cyc)%cyc/cyc:0;const P0=V(GX-6.2,0,GZ+.0),P1=V(GX-2.25,0,GZ);const drive=ph<.35?e3(ph/.35):ph<.7?1:1-e3((ph-.7)/.3);
  LD.position.set(m(lerp(P0.x,P1.x,drive)),m(.02),m(P0.z));LD.rotation.y=0;const lift=ph<.35?e3(ph/.35):ph<.7?1:1-e3((ph-.7)/.3);const tilt=ph>.45&&ph<.65?-1.1*Math.sin((ph-.45)/.2*PI):0;LD.userData.set(lift,tilt);
  fall.set(q=>{const fp=(ph-.48-q*.012)/.15;const bk=gw(LD.userData.bk,.45,0,(hash(q+300)-.5)*1.4);const p=bk.clone().lerp(HOP.clone().add(Cm((hash(q+301)-.5)*1.0,-.6,(hash(q+302)-.5)*1.0)),cl(fp,0,1));p.y-=m(1.5)*cl(fp,0,1)**2*0;const inside=fp>.85;p.s=(fp>0&&!inside&&sh.load)?1:1e-4;p.r=fp*4;return p})}
 // pecahan kaca: keluar di bawah mesin → konveyor bersekat → jatuh ke ayakan → ke 3 tumpukan
 cv.setCleats(t*1.2);const run=!!sh.run;
 chips.set(q=>{const L=cv.L,s=((t*1.2+hash(q+400)*(L+4))%(L+4));let p;const typ=q%3;
  if(s<L)p=cv.at(s,(hash(q+401)-.5)*.4).multiplyScalar(U).add(V(0,m(.03),0));else{const f=(s-L)/4;const dst=PILES[typ];const top=V(m(GX+6.7),m(2.4),m(GZ));const end=V(m(dst.x+(hash(q+402)-.5)*.6),m(typ===0?2.3:.9),m(dst.z+(hash(q+403)-.5)*.6));p=top.clone().lerp(end,f);p.y+=m(.6)*Math.sin(f*PI)}
  p.s=run?[1.6,.9,.45][typ]:1e-4;p.c=new THREE.Color([0x5f8a62,0xdad8cc,0xf6f5ee][typ]);p.r=t+q;return p});
 decks.forEach((d,i)=>{d.position.x=m(.02*Math.sin(t*40+i))});
 // diorama: rawa tergerus (bongkah lepas), tanggul muncul, tanaman tumbuh
 chunks.forEach((c,i)=>{const e=sh.erode?cl((t-ST[12]-i*.3)/1.5,0,1):0;c.position.set(m(-.8+e*.9),m(1.2-e*.55),m(-1.4+i*.7));c.rotation.z=-e*.6});
 berm.visible=!!sh.berm;berm.scale.set(1,sh.berm&&sh.i===13?Math.max(.05,e3(cl(u/2,0,1))):1,2.6);
 plants.forEach((p,i)=>{p.visible=!!sh.grow;p.scale.setScalar(sh.grow?Math.max(.01,e3(cl((u-i*.12)/1.6,0,1))):1)});
 coarse.im.visible=fine.im.visible=!!sh.flow;if(sh.flow){coarse.set(q=>{const p=gw(TANK,-1.6+hash(q+500)*1.2,.16,(hash(q+501)-.5)*.9);p.r=q;return p});
  fine.set(q=>{const ph=((t*.25+hash(q+510))%1);const p=gw(TANK,-1.4+ph*3.0,.18+ph*.4*hash(q+511)+.05*Math.sin(t*3+q),(hash(q+512)-.5)*.9);return p})}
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
window.__dbg={A,C,U,LD,bigBot,SIL};window.__COL=COL;window.__C=C;window.__SH=SH.map(s=>[s.t0,s.t1,s.i,s.set]);window.__render=render;window.__TOTAL=TOTAL;render(0);window.__ready=1;
</script></body></html>
