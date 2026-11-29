
/* ---------- bahan: busa polistirena (butiran putih menyatu), ulat hongkong, kumbang ---------- */
const beadTex=ctex(256,256,(c,w,h)=>{c.fillStyle='#f3f2ec';c.fillRect(0,0,w,h);for(let i=0;i<420;i++){const x=hash(i+11)*w,y=hash(i+12)*h,r=7+hash(i+13)*7;c.beginPath();c.arc(x,y,r,0,7);c.fillStyle=`rgba(255,255,255,${.5+hash(i+14)*.4})`;c.fill();c.lineWidth=1.2;c.strokeStyle='rgba(120,118,105,.16)';c.stroke()}},[1,1]);
const FOAM=o=>Ms({color:0xffffff,map:beadTex,roughness:.85,...o});
const INV=new THREE.MeshBasicMaterial({visible:false});
// blok styrofoam w×h×d (m), alas y=0; atas = medan tinggi dengan lubang gigitan (pits: [x,z,r,depth])
function foamBlock(parent,w,h,d,pits,rep=[5,3]){const g=new THREE.Group();parent.add(g);const tx=beadTex.clone();tx.repeat.set(...rep);tx.needsUpdate=true;
 const side=FOAM({map:tx});mk(new THREE.BoxGeometry(m(w),m(h),m(d)),[side,side,INV,side,side,side],g,[0,h/2,0]);
 const top=new THREE.PlaneGeometry(m(w),m(d),Math.min(110,Math.round(w*900)),Math.min(110,Math.round(d*900))).rotateX(-PI/2);const col=[];const P=top.attributes.position;
 g.userData.top=mk(top,Ms({color:0xffffff,map:tx,roughness:.85,vertexColors:true}),g,[0,h,0]);g.userData.pits=pits;g.userData.w=w;g.userData.d=d;
 for(let i=0;i<P.count;i++)col.push(1,1,1);top.setAttribute('color',new THREE.Float32BufferAttribute(col,3));g.userData.dig=(k=1)=>{for(let i=0;i<P.count;i++){const x=P.getX(i)/U,z=P.getZ(i)/U;let y=0;
  for(const [px,pz,pr,pd,grow] of pits){const dd=Math.hypot(x-px,z-pz),q=cl(1-dd/pr,0,1),s=q*q*(3-2*q);y=Math.min(y,-pd*(grow?k:1)*s)}
  if(Math.abs(x)>w/2-.001||Math.abs(z)>d/2-.001)y=0;P.setY(i,m(y));const sh=1-.22*cl(-y/.012,0,1);top.attributes.color.setXYZ(i,sh,sh,sh*.97)}P.needsUpdate=true;top.attributes.color.needsUpdate=true;top.computeVertexNormals()};
 g.userData.dig(1);return g}
const yTop=(b,x,z)=>{const h=b.userData.top.position.y/U;let y=0;for(const [px,pz,pr,pd] of b.userData.pits){const dd=Math.hypot(x-px,z-pz),q=cl(1-dd/pr,0,1);y=Math.min(y,-pd*q*q*(3-2*q))}return h+y};
// ulat hongkong (Tenebrio molitor) ±2,5 cm × 0,3 cm: kuning-cokelat mengilap, garis ruas gelap, kepala cokelat tua, 3 pasang kaki depan; kepala ke +x, perut di y=0
const WORM=Ms({color:0xcf9548,roughness:.28}),RING=Ms({color:0x8e5a24,roughness:.35}),WHEAD=Ms({color:0x4e2c0e,roughness:.28});
function worm(parent,o={}){const g=new THREE.Group();if(parent)parent.add(g);const L=.023,n=11,r=.0015,xr=o.xray;
 const mats=xr?[WORM,RING,WHEAD].map(q=>{const c=q.clone();c.transparent=true;c.opacity=.22;c.depthWrite=false;return c}):[WORM,RING,WHEAD];
 const segs=[];for(let i=0;i<n;i++){const rr=i===n-1?r*.62:i===n-2?r*.85:i===0?r*.93:r,rr2=i===n-1?r*.3:i===n-2?r*.62:rr;
  const s=new THREE.Group();g.add(s);const c=mk(new THREE.CapsuleGeometry(m((rr+rr2)/2),m(L/n*.85),4,14).rotateZ(PI/2),mats[0],s);
  if(i<n-1)mk(new THREE.TorusGeometry(m(Math.min(rr,rr2)*.985),m(r*.045),5,20).rotateY(PI/2),mats[1],s,[-L/n/2,0,0]);
  if(i<3&&!xr)for(const sd of[-1,1]){const l=mk(cyl(.00018,.00013,.0016,5),mats[1],s,[0,-.0009,sd*.0012],[sd*.55,0,0]);l.castShadow=false}
  s.userData.x=L/2-(i+.5)*L/n;segs.push(s)}
 const head=mk(new THREE.SphereGeometry(m(r*.9),16,12),mats[2],g,null,null,[1.05,.92,1]);
 const tail=mk(new THREE.ConeGeometry(m(r*.3),m(.0012),10).rotateZ(PI/2),mats[0],g);
 g.userData.L=L;g.userData.r=r;
 g.userData.pose=(t,amp=.0007,sp=2.4,ph=0,chew=0)=>{let px=0,pz=0;for(const s of segs){const x=s.userData.x,k=2*PI*.85/L,z=amp*Math.sin(k*x-sp*t+ph)*(.4+.6*(L/2-x)/L),dz=amp*k*Math.cos(k*x-sp*t+ph)*(.4+.6*(L/2-x)/L);
   s.position.set(m(x),m(r),m(z));s.rotation.y=-Math.atan(dz)}
  const s0=segs[0];head.position.set(m(L/2+r*.35),m(r*.95+(chew?.00025*Math.sin(t*22+ph):0)),s0.position.z);head.rotation.z=chew?.12*Math.sin(t*22+ph):0;
  const sl=segs[n-1];tail.position.set(m(-L/2-.0004),m(r*.75),sl.position.z)};
 g.userData.pose(0);return g}
// kumbang dewasa ±1,6 cm, hitam mengilap
const BTL=Ms({color:0x15110e,roughness:.22,metalness:.15});
function beetle(parent){const g=new THREE.Group();parent.add(g);
 mk(new THREE.SphereGeometry(m(.0035),24,16),BTL,g,[-.0022,.0033,0],null,[2.05,.82,1.12]);mk(new THREE.SphereGeometry(m(.0027),20,14),BTL,g,[.0048,.0031,0],null,[.95,.7,1.12]);mk(new THREE.SphereGeometry(m(.0017),16,12),BTL,g,[.0077,.0026,0],null,[1,.8,1]);
 mk(box(.0125,.00012,.00012),Ms({color:0x2a2420}),g,[-.0022,.0062,0]);/* garis elitra */
 for(const [x,sd,a] of[[.004,1,.5],[.004,-1,.5],[.0005,1,0],[.0005,-1,0],[-.003,1,-.5],[-.003,-1,-.5]]){const l=new THREE.Group();l.position.set(m(x),m(.0026),m(sd*.0028));g.add(l);l.rotation.y=sd*a;
  mk(cyl(.00028,.00022,.0032,6),BTL,l,[0,-.0006,sd*.0014],[sd*1.05,0,0]);mk(cyl(.0002,.00016,.003,6),BTL,l,[0,-.0018,sd*.0036],[-sd*.35,0,0])}
 for(const sd of[-1,1])mk(cyl(.00015,.00012,.004,5),BTL,g,[.0098,.0032,sd*.0012],[sd*.4,0,-1.2]);
 return g}

/* ================= SET 1: LAB UNIVERSITAS STANFORD (California) ================= */
const lab=hall(12,9,3.4,0xedefea,false);
// meja lab putih di tengah ruangan (atas di y=0,92)
const bench=new THREE.Group();bench.position.set(0,0,m(-1.0));lab.add(bench);COL.solid(mk(box(1.8,.04,.8,.01),WHITE,bench,[0,.9,0]),null,'meja-lab');
for(const sx of[-1,1])for(const sz of[-1,1])mk(cyl(.025,.025,.88,10),STEEL,bench,[sx*.84,.44,sz*.36]);mk(box(1.7,.02,.7),Ms({color:0xd9dcd8,roughness:.7}),bench,[0,.2,0]);
// meja dinding belakang + botol & rak tabung (konteks lab)
mk(box(6,.9,.6,.02),Ms({color:0xdfe3e6,roughness:.6}),lab,[0,.45,-4.1]);mk(box(6,.03,.62),Ms({color:0x3a3f44,roughness:.5}),lab,[0,.915,-4.1]);
for(let i=0;i<9;i++){const x=-2.6+i*.62;mk(cyl(.045,.045,.2,20),GLASS({opacity:.35}),lab,[x,1.03,-4.15]);mk(cyl(.02,.02,.04,12),Ms({color:[0x2f6bd6,0xe0a020,0x3a3f44][i%3]}),lab,[x,1.15,-4.15])}
mk(box(1.6,1.0,.4),Ms({color:0xf4f5f3,roughness:.5}),lab,[0,2.2,-4.28]);/* lemari dinding */
// kotak plastik bening dangkal (20 × 15 × 6 cm), alas dalam di y lokal F
const F=.003;
function tray(x,z){const g=new THREE.Group();g.position.set(m(x),m(.921),m(z));bench.parent.add(g);g.position.z+=0;
 COL.solid(mk(box(.2,.003,.15),Ms({color:0xeef3f6,roughness:.2,transparent:true,opacity:.7}),g,[0,.0015,0]),null,'kotak-ulat');
 for(const sd of[-1,1]){mk(box(.2,.06,.002),GLASS({opacity:.22}),g,[0,.03,sd*.074]);mk(box(.002,.06,.146),GLASS({opacity:.22}),g,[sd*.099,.03,0])}
 return g}
const tr1=tray(-.4,-1.0),tr2=tray(-.15,-1.0);
const PITS=[[-.03,-.014,.012,.009,1],[.011,.017,.011,.007],[.034,-.004,.009,.011],[-.004,-.02,.008,.005]];
const blk=foamBlock(tr1,.1,.03,.06,PITS);blk.position.y=m(F+.0005);
// ulat di kotak 1: [x,z,ry,di atas blok?,mengunyah?]
const W1=[[-.075,.052,.3],[-.07,-.05,-.4],[.074,.046,2.6],[.072,-.052,-2.8],[.0,.056,.1],[.0,-.056,PI],[-.083,0,PI/2],[.083,.004,-PI/2],[-.019,.012,.5,1],[.022,-.014,-2.2,1],[-.0085,.024,0,1,1],[-.045,-.012,-.15,1,1]];
const worms1=W1.map(([x,z,ry,top,chew],i)=>{const w=worm(tr1);w.position.set(m(x),m(F+(top?.0305:0)),m(z));w.rotation.y=ry;w.userData.chew=!!chew;w.userData.ph=i*1.7;return w});
// ulat ke-12 kepala di tepi lubang 1 (mengunyah); kepala ulat ke-11 di tepi lubang 2
/*butiran: remah styrofoam hasil gigitan (padat)*/const crumbs=dots(tr1,46,new THREE.DodecahedronGeometry(m(.0006),0),FOAM());
crumbs.set(q=>{const a=hash(q+3)*PI*2,r=.006+hash(q+4)*.01,pp=PITS[q%2],x=cl(pp[0]+Math.cos(a)*r*.8,-.048,.048),z=cl(pp[1]+Math.sin(a)*r*.8,-.028,.028);const p=Cm(x,F+.0005+yTop(blk,x,z)+.0005,z);p.s=.6+hash(q+5)*.9;return p});
/*butiran: kotoran ulat (frass) — butir padat ±1 mm*/const frass=dots(tr1,60,new THREE.SphereGeometry(m(.0005),8,6),Ms({color:0x8a6a48,roughness:.8}));
frass.set(q=>{const cx=q%2?.077:-.078,cz=q%3?-.058:.06;const p=Cm(cx+(hash(q+7)-.5)*.03,F+.00035,cz+(hash(q+8)-.5)*.02);p.s=.8+hash(q+9)*.5;return p});
// kotak 2: dedak (kontrol) + ulat
/*butiran: serpih dedak (padat)*/const bran=dots(tr2,260,box(.0025,.0004,.0018),Ms({color:0xc9a26a,roughness:.85}));bran.set(q=>{const p=Cm((hash(q+20)-.5)*.18,F+.0004+hash(q+21)*.002,(hash(q+22)-.5)*.13);p.r=0;return p});
const worms2=[[-.05,.03,.4],[.04,-.03,2.5],[.0,.0,-1.2],[-.06,-.04,-.3],[.06,.04,1.9],[.02,.05,.2]].map(([x,z,ry],i)=>{const w=worm(tr2);w.position.set(m(x),m(F+.0026),m(z));w.rotation.y=ry;w.userData.ph=i*2.3;return w});
// gelas styrofoam (Ø8 cm atas, 9 cm tinggi) di meja
const CUPG=new THREE.LatheGeometry([[.026,0],[.0275,0],[.0405,.09],[.0395,.09],[.0255,.003],[0,.003]].map(([x,y])=>new THREE.Vector2(m(x),m(y))),40);
const cupTex=beadTex.clone();cupTex.repeat.set(12,5);cupTex.needsUpdate=true;const cup=mk(CUPG,FOAM({map:cupTex,side:THREE.DoubleSide}),lab,[.12,.921,-.8]);mk(new THREE.TorusGeometry(m(.04),m(.0018),8,40).rotateX(PI/2),FOAM(),cup,[0,.0905,0]);
COL.item(cup,[0,m(.04),0],[0,m(.05),0],m(.034),'gelas-styrofoam');
// penggaris + kertas + 1 ulat + 1 kumbang dewasa (K4)
const RU=new THREE.Group();RU.position.set(m(.4),m(.921),m(-.85));lab.add(RU);mk(box(.2,.0004,.12),Ms({color:0xfbfbf7,roughness:.9}),RU,[0,.0002,0]);
const rulTex=ctex(512,64,(c,w,h)=>{c.fillStyle='#f2f0e6';c.fillRect(0,0,w,h);c.fillStyle='#222';for(let i=0;i<=150;i++){const x=6+i*(w-12)/150;c.fillRect(x,0,1.5,i%10?(i%5?12:18):26)}c.font='bold 14px sans-serif';for(let k=0;k<=15;k++)c.fillText(String(k),6+k*(w-12)/15-4,44)});
mk(box(.1536,.0015,.025),[Ms({color:0xf2f0e6}),Ms({color:0xf2f0e6}),Ms({color:0xffffff,map:rulTex,roughness:.6}),Ms({color:0xf2f0e6}),Ms({color:0xf2f0e6}),Ms({color:0xf2f0e6})],RU,[0,.0015,.035]);
const wR=worm(RU);wR.position.set(m(-.075+.0125),m(.0004),m(.012));wR.userData.ph=.7;/* ekor di angka 0 cm, kepala di 2,5 cm */
const btl=beetle(RU);btl.position.set(m(-.035),m(.0004),m(-.008));btl.rotation.y=.25;
// timbangan analitik + tutup kaca + remah styrofoam di piring timbang (K16) + cawan dengan pil kecil (K17)
const SC=new THREE.Group();SC.position.set(m(-.74),m(.921),m(-1.1));lab.add(SC);mk(box(.2,.07,.28,.012),Ms({color:0xeceeed,roughness:.4}),SC,[0,.035,0]);
mk(box(.17,.17,.17,.006),GLASS({opacity:.18}),SC,[0,.157,-.02]);mk(cyl(.04,.04,.004,32),STEEL,SC,[0,.074,-.02]);mk(cyl(.004,.004,.004,8),STEEL,SC,[0,.0705,-.02]);
const dispTex=ctex(256,64,(c,w,h)=>{c.fillStyle='#10251a';c.fillRect(0,0,w,h);c.fillStyle='#6dff9a';c.font='bold 44px monospace';c.textAlign='right';c.fillText('0,037 g',w-14,48)});
const disp=mk(box(.12,.03,.004),[Ms({color:0x333}),Ms({color:0x333}),Ms({color:0x333}),Ms({color:0x333}),Ms({color:0xffffff,map:dispTex,emissive:0xffffff,emissiveMap:dispTex,emissiveIntensity:.5}),Ms({color:0x333})],SC,[0,.045,.141],[-.3,0,0]);
/*butiran: remah styrofoam 37 mg di piring timbang (padat)*/const pile=dots(SC,30,new THREE.DodecahedronGeometry(m(.0011),0),FOAM());pile.set(q=>{const a=hash(q+40)*PI*2,r=Math.sqrt(hash(q+41))*.007;const p=Cm(Math.cos(a)*r,.0768+(1-r/.007)*.0012*hash(q+42),-.02+Math.sin(a)*r);p.s=.8+hash(q+43)*.6;return p});
const dish=new THREE.Group();dish.position.set(m(-.56),m(.921),m(-.84));lab.add(dish);mk(cyl(.035,.03,.006,32),Ms({color:0xf6f6f4,roughness:.3}),dish,[0,.003,0]);
const pill=mk(new THREE.SphereGeometry(m(.0045),24,12),Ms({color:0xfbfbf8,roughness:.45}),dish,[0,.0075,0],null,[1,.42,1]);COL.item(pill,[0,-m(.002),0],[0,m(.002),0],m(.0045),'pil');
// pot tanaman: tanah + taburan kotoran ulat (K14)
const POT=new THREE.Group();POT.position.set(m(.14),m(.921),m(-1.22));lab.add(POT);mk(cyl(.06,.045,.075,32,true),Ms({color:0xb5603a,roughness:.8,side:THREE.DoubleSide}),POT,[0,.0375,0]);mk(new THREE.TorusGeometry(m(.06),m(.004),8,32).rotateX(PI/2),Ms({color:0xb5603a,roughness:.8}),POT,[0,.075,0]);
mk(new THREE.CircleGeometry(m(.057),32).rotateX(-PI/2),Ms({color:0x3b2a1c,roughness:.95}),POT,[0,.066,0]);mk(new THREE.CircleGeometry(m(.045),32).rotateX(-PI/2),Ms({color:0x3b2a1c}),POT,[0,.002,0]);
for(let i=0;i<6;i++){const a=i*1.05;const st=mk(cyl(.002,.0025,.07,6),Ms({color:0x4f7a2e}),POT,[Math.cos(a)*.008,.1,Math.sin(a)*.008],[Math.sin(a)*.25,0,-Math.cos(a)*.25]);
 mk(new THREE.SphereGeometry(m(.018),14,10),Ms({color:0x5f9a36,roughness:.6}),POT,[Math.cos(a)*.03,.14+hash(i)*.02,Math.sin(a)*.03],[0,a,.4],[1.4,.3,.8])}
/*butiran: kotoran ulat ditabur di tanah (padat)*/const soilF=dots(POT,70,new THREE.SphereGeometry(m(.0006),8,6),Ms({color:0xb08a62,roughness:.8}));soilF.set(q=>{const a=hash(q+50)*PI*2,r=.012+Math.sqrt(hash(q+51))*.04;const p=Cm(Math.cos(a)*r,.0665,Math.sin(a)*r);return p});
// mikroskop (K19)
const MIC=new THREE.Group();MIC.position.set(m(.72),m(.921),m(-.86));lab.add(MIC);const MW=Ms({color:0xf0f1ef,roughness:.35}),MB=Ms({color:0x202326,roughness:.4});
mk(box(.14,.03,.2,.01),MW,MIC,[0,.015,-.01]);mk(box(.04,.26,.05,.01),MW,MIC,[0,.15,-.09],[-.12,0,0]);mk(box(.11,.008,.1),MB,MIC,[0,.12,.02]);
mk(cyl(.018,.018,.12,20),MW,MIC,[0,.25,.0],[.5,0,0]);mk(cyl(.012,.012,.06,16),MB,MIC,[0,.31,-.05],[.5,0,0]);mk(cyl(.024,.024,.02,20),MB,MIC,[0,.195,.02]);
for(const a of[0,2.1,4.2])mk(cyl(.006,.005,.03,10),STEEL,MIC,[Math.cos(a)*.012,.175,.02+Math.sin(a)*.012]);for(const sd of[-1,1])mk(xcyl(.016,.016,.012,20),MB,MIC,[sd*.03,.1,-.08]);
mk(box(.05,.002,.02),GLASS({opacity:.5}),MIC,[0,.1255,.02]);

/* ================= SET 2: PENAMPANG (studio terang) ================= */
const sec=new THREE.Scene();sec.background=new THREE.Color(0xcdd6de);sec.add(new THREE.HemisphereLight(0xffffff,0x8a95a0,1.6));AS.sun(sec,[-4,8,8],14,2.0);
mk(new THREE.PlaneGeometry(m(34),m(14)).rotateX(-PI/2),Ms({...PO,color:0x9aa5b0,roughness:.9}),sec,[1,0,0]).castShadow=false;
// ulat tembus pandang diperbesar 36× (panjang 0,9 m): usus = tabung, potongan styrofoam lewat, bakteri di dinding usus
const XS=60;const xw=worm(sec,{xray:1});xw.scale.setScalar(XS);xw.position.set(0,0,0);
const gutC=new THREE.CatmullRomCurve3([[.0104,.0015],[.005,.0014],[0,.0015],[-.005,.0014],[-.0105,.0009]].map(([x,y])=>Cm(x*XS,y*XS,0)));
mk(new THREE.TubeGeometry(gutC,64,m(.028),14),Ms({color:0xe39a86,transparent:true,opacity:.38,roughness:.4,depthWrite:false}),sec);
/*butiran: potongan styrofoam padat di usus*/const gutP=dots(sec,26,new THREE.DodecahedronGeometry(m(.015),0),Ms({color:0xffffff,roughness:.8}));
/*butiran: bakteri (sel batang) di dinding usus*/const bact=dots(sec,60,new THREE.CapsuleGeometry(m(.006),m(.018),4,8),Ms({color:0xe8964a,roughness:.5}));
const co2=puffs(sec,16,.08,0xf4fbff,.9);
// jam dinding berputar cepat (K11 < 24 jam)
const CLK=new THREE.Group();CLK.position.set(m(-.15),m(.62),m(-.45));sec.add(CLK);mk(zcyl(.17,.17,.02,40),Ms({color:0xfafaf7,roughness:.4}),CLK);mk(new THREE.TorusGeometry(m(.17),m(.014),10,40),Ms({color:0x2f6bd6,roughness:.4}),CLK);
for(let i=0;i<12;i++)mk(box(.008,.025,.004),Ms({color:0x222}),CLK,[Math.sin(i*PI/6)*.14,Math.cos(i*PI/6)*.14,.012]);
const hH=new THREE.Group();hH.position.z=m(.014);CLK.add(hH);mk(box(.012,.09,.004),Ms({color:0x222}),hH,[0,.04,0]);const hM=new THREE.Group();hM.position.z=m(.019);CLK.add(hM);mk(box(.008,.13,.004),Ms({color:0x222}),hM,[0,.06,0]);
// rantai polistirena (K10): 24 unit stirena, dipotong bakteri jadi 4 potongan
const CH=new THREE.Group();CH.position.set(m(3.2),0,0);sec.add(CH);const unitM=Ms({color:0xf4f4f0,roughness:.4}),bondM=Ms({color:0x9aa3ab,roughness:.4});
const units=[],bonds=[];for(let i=0;i<24;i++){const u_=mk(new THREE.SphereGeometry(m(.03),20,14),unitM,CH);units.push(u_);mk(new THREE.TorusGeometry(m(.02),m(.006),6,12),Ms({color:0xcfd6dc}),u_,[(i%2?1:-1)*.047,0,0],[0,0,0]);if(i<23){const b=mk(cyl(.008,.008,1,8),bondM,CH);bonds.push(b)}}
const bigB=mk(new THREE.CapsuleGeometry(m(.05),m(.2),6,16),Ms({color:0xe8964a,roughness:.5}),sec);
// bakteri di permukaan busa (K8), dilihat dekat
const FB=new THREE.Group();FB.position.set(m(6),0,0);sec.add(FB);const fbk=foamBlock(FB,.6,.3,.4,[[-.1,.05,.12,.06],[.15,-.08,.1,.05]],[1.2,.8]);
/*butiran: bakteri (sel batang) menempel di busa*/const fbB=dots(FB,70,new THREE.CapsuleGeometry(m(.007),m(.022),4,8),Ms({color:0xe8964a,roughness:.5}));
fbB.set(q=>{const x=(hash(q+70)-.5)*.5,z=(hash(q+71)-.5)*.32;const p=Cm(x,yTop(fbk,x,z)+.007,z);return p});
// tumpukan gelas styrofoam (K18) + kotak ulat kecil di kaki tumpukan sebagai pembanding
/*butiran: gelas styrofoam utuh (padat) bertumpuk*/const cups=dots(sec,520,CUPG,FOAM({side:THREE.DoubleSide}));
cups.set(q=>{const a=hash(q+80)*PI*2,rr=Math.sqrt(hash(q+81)),r=rr*1.5;const p=Cm(-4.6+Math.cos(a)*r,Math.max(0,(1-rr)*1.05)*(.75+.25*hash(q+82))+.01,Math.sin(a)*r*.8);return p});
const tr3=new THREE.Group();tr3.position.set(m(-2.75),0,m(.6));sec.add(tr3);mk(box(.2,.003,.15),Ms({color:0xeef3f6,roughness:.2,transparent:true,opacity:.7}),tr3,[0,.0015,0]);for(const sd of[-1,1]){mk(box(.2,.06,.002),GLASS({opacity:.22}),tr3,[0,.03,sd*.074]);mk(box(.002,.06,.146),GLASS({opacity:.22}),tr3,[sd*.099,.03,0])}
const w3=[[-.04,.02,.3],[.03,-.03,2.4],[.05,.04,-1]].map(([x,z,ry])=>{const w=worm(tr3);w.position.set(m(x),m(F),m(z));w.rotation.y=ry;return w});

/* ================= SAMPUL ================= */
const cov=new THREE.Scene();cov.add(new THREE.HemisphereLight(0xffffff,0x8a94a0,1.7));{const l=new THREE.DirectionalLight(0xffffff,2.4);l.position.set(m(-1),m(3),m(2));cov.add(l)}
const cB=foamBlock(cov,.1,.03,.06,PITS);const cW=[[-.0085,.024,0,1],[-.045,-.012,-.15,1],[.022,-.014,-2.2,0],[-.019,.012,.5,0]].map(([x,z,ry,ch],i)=>{const w=worm(cB);w.position.set(m(x),m(.0302),m(z));w.rotation.y=ry;w.userData.pose(.3,.0007,2.4,i,ch);return w});
function coverPose(){cam.position.copy(Cm(.19,.185,-.014));cam.fov=34;cam.near=m(.004);cam.far=m(3);cam.updateProjectionMatrix();cam.lookAt(Cm(-.004,.018,0))}

/* ================= SET aktif ================= */
const SETS={lab,sec};
const GR={lab:()=>m(.02),sec:()=>-1e9};
function useSet(name,withA){const s=SETS[name];if(withA&&A.root.parent!==s)s.add(A.root);if(!withA&&A.root.parent)A.root.parent.remove(A.root);return s}
let curSet='lab';const aY=(x,z,ry,y)=>{const yy=y??GR[curSet](m(x),m(z))/U;A.root.position.set(m(x),m(yy),m(z));A.root.rotation.y=ry};
const headW=()=>{A.root.updateMatrixWorld(true);return A.head.localToWorld(V(0,m(.32),0))};
const gw=(g,x,y,z)=>{g.updateMatrixWorld(true);return g.localToWorld(Cm(x,y,z))};
const b1=(x,y,z)=>gw(tr1,x,y,z),b2=(x,y,z)=>gw(tr2,x,y,z);
const aK=()=>aY(-.36,-.3,PI);
const camA=()=>[Cm(.75,1.42,-2.55),Cm(-.25,1.0,-.75),44];
const faceCU=()=>{const h=headW(),ry=A.root.rotation.y,f=V(Math.sin(ry),0,Math.cos(ry)),r=V(Math.cos(ry),0,-Math.sin(ry));return[h.clone().addScaledVector(f,m(3.2)).addScaledVector(r,m(.3)).add(V(0,-m(.2),0)),V(h.x,h.y-m(.32),h.z),39]};
const xg=(x,y,z)=>Cm(x,y,z);
const SH=[];const S=(i,f,o)=>SH.push(Object.assign({i,f},o));
// K1 hook: ayah menunjuk kotak ulat → punch-in ke ulat di atas styrofoam
S(0,0,{set:'lab',a:1,cam:(u)=>{aK();A.act('point',u+1,'happy');A.gaze=b1(0,.03,0);const [p1,t1,f1]=camA();if(u<.95)return[p1,t1,f1];/* 16:9: potong langsung (dorongan kamera melewati badan maskot) */const k=e3(cl((u-.95)/1.2,0,1));return[b1(.09,.16,-.34).lerp(b1(.03,.075,-.13),k),b1(-.01,.028,.01),40]},fx:(u)=>{FX.label('Ulat hongkong',b1(-.0085,.034,.024),u-2.0,150,-110)}});
// K2 styrofoam = polistirena
S(1,0,{set:'lab',cam:(u)=>[gw(cup,.12,.14,.2-u*.01),gw(cup,0,.05,0),38],fx:(u)=>{FX.label('Gelas styrofoam',gw(cup,0,.08,.03),u-.3,150,-110)}});
S(1,.5,{set:'lab',cam:(u)=>[gw(cup,.03,.075,.075-u*.004),gw(cup,0,.055,.035),34],fx:(u)=>{FX.label('Butiran polistirena',gw(cup,0,.05,.036),u-.3,-150,-110)}});
// K3 lab Universitas Stanford
S(2,0,{set:'lab',a:1,cam:(u)=>{aK();A.act('work',u,'normal');A.gaze=b1(0,.03,0);return[Cm(3.3-u*.12,2.1,1.6),Cm(-.1,1.0,-1.1),46]},fx:(u)=>{FX.label('Lab Universitas Stanford',Cm(-1.6,2.3,-4.2),u-.4,-150,-110)}});
// K4 larva ±2,5 cm vs kumbang dewasa
S(3,0,{set:'lab',ruler:1,cam:(u)=>[gw(RU,-.052,.095-u*.002,.125),gw(RU,-.052,.0,.006),38],fx:(u)=>{FX.label('Larva ±2,5 cm',gw(wR,0,.004,0),u-.4,-150,-110);FX.label('Kumbang dewasa',gw(btl,0,.007,0),u-2.2,150,-110)}});
// K5 mengunyah sampai bolong
S(4,0,{set:'lab',dig:1,cam:(u)=>[b1(-.04,.085,.085+u*.002),b1(-.012,.03,.008),36],fx:(u)=>{FX.label('Bolong',b1(-.03,.03,-.014),u-.6,-150,-110)}});
// K6 siapa yang mencerna? → ulat tembus pandang
S(5,0,{set:'lab',cam:(u)=>[b1(.025,.085,.06-u*.003),b1(-.006,.031,.022),34]});
S(5,.5,{set:'sec',cam:(u)=>[xg(1.7-u*.04,.95,1.9),xg(.25,.08,0),38],fx:(u)=>{FX.label('Usus',gutC.getPointAt(.35),u-.3,150,-110)}});
// K7 bakteri di dalam usus
S(6,0,{set:'sec',bac:1,cam:(u)=>[xg(.5-u*.02,.3,.42),xg(.22,.09,0),38],fx:(u)=>{FX.label('Bakteri',gutC.getPointAt(.35).add(Cm(0,.02,.026)),u-.4,150,-110)}});
// K8 Exiguobacterium di permukaan busa
S(7,0,{set:'sec',cam:(u)=>[Cm(6.15-u*.03,.62,.62),Cm(6.0,.3,0),40],fx:(u)=>{FX.label('Exiguobacterium',Cm(6.05,yTop(fbk,.05,.05)+.02,.05),u-.4,150,-110)}});
// K9 antibiotik: bakteri tertekan, styrofoam lewat tanpa terurai
S(8,0,{set:'sec',bac:1,anti:1,cam:(u)=>[xg(.95,.6,1.05),xg(-.05,.09,0),40],fx:(u)=>{FX.label('Antibiotik',gutC.getPointAt(.2).add(Cm(0,.03,0)),u-.4,150,-110);FX.chip('BERHENTI TERURAI',gutC.getPointAt(.7).add(Cm(0,.16,0)),u-3.2,'bad')}});
// K10 rantai panjang polistirena dipotong
S(9,0,{set:'sec',chain:1,cam:(u)=>[Cm(3.4,.95,3.1-u*.05),Cm(3.2,.9,0),42],fx:(u)=>{FX.label('Rantai polistirena',Cm(3.16,1.2,0),u-.3,-150,-110);FX.label('Bakteri',bigB.position.clone(),u-1.0,150,-110)}});
// K11 kurang dari sehari lewat seluruh usus
S(10,0,{set:'sec',bac:1,clock:1,cam:(u)=>[xg(.75,.55,1.5-u*.04),xg(-.05,.32,-.15),42],fx:(u)=>{FX.label('Usus',gutC.getPointAt(.6),u-.6,-150,-110)}});
// K12 ±50% jadi CO₂, dihembuskan
S(11,0,{set:'sec',bac:1,co2:1,cam:(u)=>[xg(.7,.6,1.3-u*.03),xg(0,.3,0),40],fx:(u)=>{FX.label('CO₂',xg(.1,.4,.06),u-.8,150,-110)}});
// K13 ±50% jadi kotoran mungil
S(12,0,{set:'lab',cam:(u)=>[b1(.045,.075,-.02+u*.002),b1(.075,.003,-.057),36],fx:(u)=>{FX.label('Kotoran',b1(.078,.002,-.058),u-.4,-150,-110)}});
// K14 aman untuk tanah tanaman
S(13,0,{set:'lab',cam:(u)=>[gw(POT,.12-u*.01,.22,.2),gw(POT,0,.08,0),38],fx:(u)=>{FX.label('Tanah tanaman',gw(POT,-.02,.067,.02),u-.4,150,-110)}});
// K15 sebulan styrofoam vs dedak, sama sehat
S(14,0,{set:'lab',cam:(u)=>[Cm(.12+u*.004,1.28,-.97),Cm(-.29,.93,-1.0),40],fx:(u)=>{FX.label('Styrofoam',b1(.0,.035,.0),u-.3,-150,-110);FX.label('Dedak',b2(0,.005,0),u-1.4,150,-110)}});
// K16 100 ulat cuma 34–39 mg/hari
S(15,0,{set:'lab',cam:(u)=>[gw(SC,.15,.3,.42-u*.01),gw(SC,0,.1,0),38],fx:(u)=>{FX.label('Timbangan',gw(SC,0,.2,.06),u-.4,150,-110)}});
S(15,.5,{set:'lab',cam:(u)=>[gw(SC,.02,.15,.2),gw(SC,0,.07,0),32],fx:(u)=>{FX.label('Remah styrofoam',gw(SC,0,.08,-.02),u-.3,-150,-110)}});
// K17 seberat satu pil kecil
S(16,0,{set:'lab',cam:(u)=>[gw(dish,.02,.06,.075),gw(dish,0,.008,0),34],fx:(u)=>{FX.label('Pil kecil',gw(dish,0,.012,0),u-.3,150,-110)}});
// K18 2,5 miliar gelas/tahun (tumpukan) vs kotak ulat
S(17,0,{set:'sec',cam:(u)=>[Cm(-1.4+u*.05,1.1,3.4),Cm(-3.7,.55,0),44],fx:(u)=>{FX.label('Gelas styrofoam',Cm(-4.6,1.0,0),u-.4,-150,-110);FX.label('Ulat',gw(tr3,0,.03,0),u-1.6,150,-110)}});
// K19 cari enzim (ayah di mikroskop)
S(18,0,{set:'lab',a:1,mic:1,cam:(u)=>[Cm(2.9-u*.04,2.05,-3.9),Cm(.4,1.25,-.62),38],fx:(u)=>{FX.label('Mikroskop',gw(MIC,0,.3,0),u-.6,150,-110)}});
// K20 SELAMAT
// K21 CTA

/* ================= render(t) ================= */
SH.forEach(s=>{s.t0=s.f?ST[s.i]+s.f*DUR[s.i]:(s.i===0?0:ST[s.i])});SH.forEach((s,k)=>{s.t1=k<SH.length-1?SH[k+1].t0:TOTAL});
const lineAt=t=>{for(let i=N-1;i>=0;i--)if(t>=ST[i]-.03)return i;return 0};
const nsh=v=>v<0?v:v+.36;
const RT=r=>Math.max(1,Math.round(r*TOTAL))/TOTAL;
const FOVK=.72;/* 16:9: fov potret dipersempit supaya subjek tetap besar */
function render(t){t=cl(t,0,TOTAL-1e-3);
 let k=SH.findIndex(s=>t>=s.t0&&t<s.t1);if(k<0)k=SH.length-1;const sh=SH[k],u=t-sh.t0,T=sh.t1-sh.t0;
 curSet=sh.set;const sc=useSet(sh.set,!!sh.a);A.gaze=null;
 // ulat menggeliat pelan (siklus pas durasi → loop mulus); yang di tepi lubang mengunyah
 const wt=2*PI*RT(.5)*t;
 worms1.forEach(w=>w.userData.pose(wt/2.4,.0007,2.4,w.userData.ph,w.userData.chew?1:0));worms2.forEach(w=>w.userData.pose(wt/2.4,.0007,2.4,w.userData.ph));wR.userData.pose(wt/2.4,.0004,2.4,.7);w3.forEach((w,i)=>w.userData.pose(wt/2.4,.0006,2.4,i));
 // lubang 1 makin dalam selama K5 (digigit)
 {const kk=.55+.45*cl((t-ST[4])/DUR[4],0,1);if(blk.userData.k!==kk){blk.userData.k=kk;blk.userData.dig(kk)}}
 let [pos,tg,fov]=sh.cam(u,T);cam.position.copy(pos);cam.fov=(fov||40)*FOVK;cam.updateProjectionMatrix();cam.lookAt(tg);autoNear(cam,tg,U);
 sh.cam(u,T);
 if(sh.a&&sh.mic){aY(.72,-.36,PI);A.act('work',u,'normal');A.gaze=gw(MIC,0,.31,-.05)}
 // penampang usus: potongan styrofoam lewat (makin kecil & kecokelatan bila bakteri aktif), bakteri di dinding
 const anti=sh.anti?e3(cl((u-1.0)/1.5,0,1)):0;
 gutP.set(q=>{const s=((t*.07+hash(q+90))%1);const p=gutC.getPointAt(s).add(Cm(0,(hash(q+91)-.5)*.024,(hash(q+92)-.5)*.024));const dg=(1-anti)*s;p.s=1-.6*dg;p.c=new THREE.Color(0xffffff).lerp(new THREE.Color(0xb08a5a),dg*.8);p.r=t*.5;return p});
 bact.set(q=>{const s=.08+.84*hash(q+93),a=hash(q+94)*PI*2;const p=gutC.getPointAt(s).add(Cm(0,Math.cos(a)*.024,Math.sin(a)*.024));p.s=(1-anti)*(.9+.2*Math.sin(t*3+q));p.r=t*.4+q;return p});
 co2.forEach((s,i)=>{const ph=(t*.5+i/14)%1;s.visible=!!sh.co2;const x=.5-1.0*hash(i+95);s.position.copy(Cm(x,.12+ph*.45,(hash(i+96)-.5)*.1+ph*.08));s.scale.setScalar(m(.05+ph*.12));s.material.opacity=.9*(1-ph)});
 // jam: berputar cepat (satu putaran jam = 2 detik)
 hH.rotation.z=-t*PI*RT(.5)*2/12*12;hM.rotation.z=-t*2*PI*RT(.5)*6;CLK.visible=!!sh.clock;
 // rantai polistirena dipotong jadi 4 bagian
 {const sep=sh.chain?e3(cl((u-1.2)/1.6,0,1)):0;for(let i=0;i<24;i++){const g_=Math.floor(i/6);units[i].position.set(m(.04*Math.sin(i*.9)+.05*sep*Math.sin(g_*2.1)),m(.25+i*.055+(g_-1.5)*.12*sep),0)}
  bonds.forEach((b,i)=>{const a=units[i].position,c=units[i+1].position,d=c.clone().sub(a);b.position.copy(a.clone().add(c).multiplyScalar(.5));b.scale.y=Math.max(1e-4,d.length()/U);b.quaternion.setFromUnitVectors(V(0,1,0),d.normalize());b.visible=!(i%6===5&&sep>.05)});
  bigB.position.copy(Cm(3.2+.2,1.55-1.3*cl(u/3.5,0,1),.0))}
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
window.__dbg={A,C,U,tr1,blk};window.__COL=COL;window.__C=C;window.__SH=SH.map(s=>[s.t0,s.t1,s.i,s.set]);window.__render=render;window.__TOTAL=TOTAL;render(0);window.__ready=1;
</script></body></html>
