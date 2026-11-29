
/* ---------- bahan ---------- */
const PLC=[0xe23a3a,0x2f8ad6,0xf2c230,0x3aa05a,0xf2f2ee,0xe07a2a];
const ASPH=Ms({color:0x1c1d20,roughness:.55,metalness:.05});
const STONE=Ms({color:0x8a8a86,roughness:.9});
const flakeG=new THREE.BoxGeometry(m(.012),m(.0015),m(.009));
// tong/kantong sampah plastik (kantong warna-warni + gelas)
function trashHeap(parent,x,z,n,seed){const g=new THREE.Group();g.position.set(m(x),0,m(z));parent.add(g);
 const bag=new THREE.SphereGeometry(m(.22),12,8),cupG=new THREE.CylinderGeometry(m(.045),m(.035),m(.1),12,1,true);
 for(let i=0;i<n;i++){const a=hash(i+seed)*PI*2,r=Math.sqrt(hash(i+seed+1))*1.1,h=(1-r/1.1)*.7;const b=mk(bag,Ms({color:PLC[i%6],roughness:.5,transparent:true,opacity:.9}),g,[Math.cos(a)*r,.15+h*hash(i+seed+2),Math.sin(a)*r],[hash(i)*3,hash(i+1)*3,0],[1,.6+hash(i+seed+3)*.4,1.2])}
 for(let i=0;i<14;i++){const a=hash(i+seed+40)*PI*2,r=.3+hash(i+seed+41)*.8;mk(cupG,Ms({color:0xf2f4f6,roughness:.3,side:THREE.DoubleSide}),g,[Math.cos(a)*r,.12+hash(i+seed+42)*.3,Math.sin(a)*r],[1.3,hash(i)*3,0])}
 return g}

/* ================= SET 1: KAMPUS THIAGARAJAR COLLEGE OF ENGINEERING, MADURAI ================= */
const camp=outdoor('#86bce8','#eaeef0',140,900);AS.sun(camp,[-50,80,40],60,2.6);AS.ground(camp,1500,'dirt');
AS.road(camp,-60,0,60,0,7);/* jalan kampus lama */
// jalan uji 18 m (aspal baru) bercabang dari jalan kampus
const TR=new THREE.Group();TR.position.set(m(6),0,0);camp.add(TR);
mk(new THREE.PlaneGeometry(m(3.5),m(18)).rotateX(-PI/2),Ms({...PO,color:0x8a7a5a,roughness:1}),TR,[0,.03,-12.5]).castShadow=false;/* badan jalan tanah */
const newAsph=mk(new THREE.BoxGeometry(m(3.5),m(.06),m(1)),ASPH,TR,[0,.06,-4]);/* skala z = panjang terhampar */
// gedung kampus krem + pohon
for(const [x,z,w,d,h] of[[-22,-16,24,12,12],[22,-18,20,12,10],[-24,16,20,12,10],[20,15,22,12,13]]){const b=new THREE.Group();b.position.set(m(x),0,m(z));camp.add(b);
 mk(box(w,h,d),Ms({color:0xe6d3b0,roughness:.85}),b,[0,h/2,0]);mk(box(w+.6,.4,d+.6),Ms({color:0xb96a4a,roughness:.8}),b,[0,h+.2,0]);
 const sd=z<0?1:-1;for(let fl=0;fl<Math.floor(h/3.2);fl++)for(let i=0;i<Math.floor(w/2.6);i++)mk(box(1.4,1.4,.06),Ms({color:0x2f3f4f,roughness:.2}),b,[-w/2+1.6+i*2.6,1.8+fl*3.2,sd*(d/2+.03)])}
for(const [x,z] of[[-10,-8],[-4,-9],[28,-5],[24,7],[-14,9],[-6,10],[34,-6],[-34,7]])AS.tree(camp,x,z,1.1);
// stasiun kerja di samping jalan uji: tumpukan sampah plastik, mesin cacah, drum pemanas batu, ketel aspal, mesin gilas
const heap=trashHeap(camp,12.5,-6.5,46,7);
const SHR=new THREE.Group();SHR.position.set(m(12.5),0,m(-10));camp.add(SHR);{const B=Ms({color:0x2f6bd6,roughness:.45,metalness:.3}),FR=Ms({color:0x3a3f46,roughness:.5,metalness:.4}),GR_=Ms({color:0x9aa3ab,roughness:.4,metalness:.5,side:THREE.DoubleSide});
 for(const sx of[-1,1])for(const sz of[-1,1])mk(box(.08,.7,.08),FR,SHR,[sx*.4,.35,sz*.35]);COL.solid(mk(box(.9,.6,.8),B,SHR,[0,1.0,0]),null,'mesin-cacah');mk(frustum(.4,.35,.6,.55,1.3,1.9),GR_,SHR);
 COL.solid(SHR,{t:'rshell',x0:m(.4),z0:m(.35),x1:m(.6),z1:m(.55),y0:m(1.3),y1:m(1.9),w:m(.03)},'corong-cacah');COL.intake(SHR,{min:[m(-.55),m(1.1),m(-.5)],max:[m(.55),m(1.85),m(.5)]},'corong-cacah');
 mk(cyl(.2,.2,.45,20),Ms({color:0x4a6b8a,roughness:.45}),SHR,[.75,1.0,0],[0,0,PI/2]);mk(box(.5,.04,.5),FR,SHR,[0,.62,.6],[.5,0,0]);
 mk(box(.6,.25,.45,.03),Ms({color:0x2a2f36,roughness:.6}),SHR,[0,.13,.75])}/* bak tampung cacahan */
const DRUM=new THREE.Group();DRUM.position.set(m(10.2),0,m(-13.5));camp.add(DRUM);{const FR=Ms({color:0x3a3f46,roughness:.5,metalness:.4});for(const sx of[-1,1])for(const sz of[-1,1])mk(box(.1,1.0,.1),FR,DRUM,[sx*.9,.5,sz*.5]);
 const dr=new THREE.Group();dr.position.set(0,m(1.25),0);DRUM.add(dr);mk(cyl(.55,.55,2.0,28,true),Ms({color:0x5a5f66,roughness:.5,metalness:.5,side:THREE.DoubleSide}),dr,[0,0,0],[0,0,PI/2]);for(const x of[-.9,.9])mk(new THREE.TorusGeometry(m(.56),m(.04),8,28).rotateY(PI/2),FR,dr,[x,0,0]);
 DRUM.userData.dr=dr;mk(box(1.6,.5,.9),Ms({color:0x2a2f36,roughness:.7}),DRUM,[0,.25,0])}
const fire=puffs(camp,8,.35,0xff8a2a,.8,true);
const KET=new THREE.Group();KET.position.set(m(10.2),0,m(-17));camp.add(KET);mk(cyl(.5,.5,1.0,24),Ms({color:0x1c1d20,roughness:.5,metalness:.4}),KET,[0,.9,0]);mk(box(1.2,.4,1.2),Ms({color:0x2a2f36}),KET,[0,.2,0]);
const steam=puffs(camp,10,.4,0xd8dde2,.5);
// mesin gilas (roller) kuning
const ROL=new THREE.Group();camp.add(ROL);{const Y=Ms({color:0xf0b020,roughness:.5});mk(cyl(.55,.55,1.6,28),Ms({color:0x9aa3ab,metalness:.6,roughness:.4}),ROL,[0,.55,0],[0,0,PI/2]);mk(cyl(.55,.55,1.6,28),Ms({color:0x9aa3ab,metalness:.6,roughness:.4}),ROL,[0,.55,-2.4],[0,0,PI/2]);
 mk(box(1.4,.8,2.2,.1),Y,ROL,[0,1.25,-1.2]);mk(box(1.0,1.0,1.0,.05),Ms({color:0x2a2f36}),ROL,[0,2.1,-1.6]);for(const sd of[-1,1])mk(box(.08,.7,.1),Y,ROL,[sd*.85,.9,0])}
// karung cacahan plastik 1 ton (K14) di samping jalan
const BALE=new THREE.Group();BALE.position.set(m(3.2),0,m(-14));camp.add(BALE);mk(box(1.1,1.1,1.1,.12),Ms({color:0xf2f2ec,roughness:.9}),BALE,[0,.56,0]);for(const sd of[-1,1])mk(box(.06,.06,1.2),Ms({color:0x2f6bd6}),BALE,[sd*.45,1.12,0]);
COL.item(BALE,[0,m(.52),0],[0,m(.62),0],m(.45),'karung-1-ton');


/* ================= SET 2: PENAMPANG (studio) ================= */
const sec=new THREE.Scene();sec.background=new THREE.Color(0xd2d8de);sec.add(new THREE.HemisphereLight(0xffffff,0x8a95a0,1.6));AS.sun(sec,[-6,12,10],14,2.0);
mk(new THREE.PlaneGeometry(m(60),m(30)).rotateX(-PI/2),Ms({...PO,color:0x9aa5b0,roughness:.9}),sec,[8,0,0]).castShadow=false;
// minyak bumi → plastik & aspal (drum minyak, botol plastik, ember aspal)
const OIL=new THREE.Group();sec.add(OIL);mk(cyl(.3,.3,.9,28),Ms({color:0x2a3a4a,roughness:.5,metalness:.4}),OIL,[0,.45,0]);for(const y of[.25,.65])mk(new THREE.TorusGeometry(m(.305),m(.015),8,28).rotateX(PI/2),Ms({color:0x1a2a3a}),OIL,[0,y,0]);
const bagS=mk(new THREE.SphereGeometry(m(.25),16,12),Ms({color:0x2f8ad6,roughness:.5,transparent:true,opacity:.9}),OIL,[-1.0,.25,.3],null,[1,.7,1.2]);
const bitB=new THREE.Group();bitB.position.set(m(1.0),0,m(.3));OIL.add(bitB);mk(cyl(.22,.18,.4,20,true),Ms({color:0x5a5f66,metalness:.5,side:THREE.DoubleSide}),bitB,[0,.2,0]);mk(new THREE.CircleGeometry(m(.21),20).rotateX(-PI/2),ASPH,bitB,[0,.36,0]);
// batu panas + taburan plastik meleleh + aspal (makro: batu Ø ±2 cm diperbesar)
const MAC=new THREE.Group();MAC.position.set(m(6),0,0);sec.add(MAC);mk(box(2.6,.1,1.8),Ms({color:0x3a3f46,metalness:.4,roughness:.5}),MAC,[0,.05,0]);
const stones=[],coats=[],tars=[];for(let i=0;i<14;i++){const x=-1.0+(i%5)*.5,z=-.6+Math.floor(i/5)*.6,r=.17+hash(i+5)*.06;const s=mk(new THREE.DodecahedronGeometry(m(r),0),Ms({color:0x8a8a86,roughness:.9,emissive:0xff5a1a,emissiveIntensity:0,flatShading:true}),MAC,[x,.1+r*.8,z],[hash(i)*3,hash(i+1)*3,0],[1.15,.72,.95]);stones.push(s);
 coats.push(mk(new THREE.DodecahedronGeometry(m(r*1.07),0),Ms({color:0xf6f2e4,roughness:.15,transparent:true,opacity:.28,depthWrite:false,flatShading:true}),MAC,[x,.1+r*.8,z],[hash(i)*3,hash(i+1)*3,0],[1.15,.72,.95]));
 tars.push(mk(new THREE.DodecahedronGeometry(m(r*1.13),0),Ms({color:0x16171a,roughness:.35,flatShading:true}),MAC,[x,.1+r*.8,z],[hash(i)*3,hash(i+1)*3,0],[1.15,.72,.95]))}
/*butiran: cacahan plastik padat ditabur di atas batu*/const flakes=dots(MAC,120,new THREE.BoxGeometry(m(.05),m(.008),m(.035)),Ms({color:0xffffff,roughness:.5}));
// pipa PVC (tidak dipakai)
const PVC=new THREE.Group();PVC.position.set(m(12),0,0);sec.add(PVC);mk(cyl(.08,.08,1.4,20,true),Ms({color:0xe9ecee,roughness:.4,side:THREE.DoubleSide}),PVC,[0,.1,0],[0,0,PI/2]);mk(cyl(.08,.08,1.0,20,true),Ms({color:0xe9ecee,roughness:.4,side:THREE.DoubleSide}),PVC,[0,.1,.4],[0,.6,PI/2]);
// penampang jalan: batu + lapisan plastik + aspal (5–10 %)
const XS=new THREE.Group();XS.position.set(m(17),0,0);sec.add(XS);mk(box(3,.4,1.4),Ms({color:0x8a7a5a,roughness:1}),XS,[0,.2,0]);mk(box(3,.25,1.4),ASPH,XS,[0,.53,0]);
/*butiran: batu agregat padat di penampang aspal*/const agg=dots(XS,110,new THREE.DodecahedronGeometry(m(.045),0),Ms({color:0x8a8a86,roughness:.9}));agg.set(q=>{const p=Cm(-1.45+hash(q+90)*2.9,.43+hash(q+91)*.18,.701);p.r=q;return p});

/* ================= SAMPUL ================= */
const cov=new THREE.Scene();cov.add(new THREE.HemisphereLight(0xffffff,0x8a94a0,1.7));{const l=new THREE.DirectionalLight(0xffffff,2.4);l.position.set(m(3),m(6),m(5));cov.add(l)}
{const g=new THREE.Group();cov.add(g);mk(box(1.8,.25,1.0),ASPH,g,[0,.125,0]);const h=trashHeap(g,.4,-.1,14,3);h.scale.setScalar(.45);h.position.y=m(.25)}
function coverPose(){cam.position.copy(Cm(2.0,2.6,5.6));cam.fov=44;cam.near=m(.05);cam.far=m(30);cam.updateProjectionMatrix();cam.lookAt(Cm(0,.3,0))}

/* ================= SET aktif ================= */
const SETS={camp,sec};
const GR={camp:()=>m(0),sec:()=>m(0)};
function useSet(name,withA){const s=SETS[name];if(withA&&A.root.parent!==s)s.add(A.root);if(!withA&&A.root.parent)A.root.parent.remove(A.root);return s}
let curSet='camp';const aY=(x,z,ry,y)=>{const yy=y??GR[curSet](m(x),m(z))/U;A.root.position.set(m(x),m(yy),m(z));A.root.rotation.y=ry};
const headW=()=>{A.root.updateMatrixWorld(true);return A.head.localToWorld(V(0,m(.32),0))};
const gw=(g,x,y,z)=>{g.updateMatrixWorld(true);return g.localToWorld(Cm(x,y,z))};
const aK=()=>aY(3.4,-5.0,.7);
const camA=()=>[Cm(7.4,1.8,-1.0),Cm(3.6,1.45,-5.4),44];
const faceCU=()=>{const h=headW(),ry=A.root.rotation.y,f=V(Math.sin(ry),0,Math.cos(ry)),r=V(Math.cos(ry),0,-Math.sin(ry));return[h.clone().addScaledVector(f,m(3.2)).addScaledVector(r,m(.3)).add(V(0,-m(.2),0)),V(h.x,h.y-m(.3),h.z),39]};
const SH=[];const S=(i,f,o)=>SH.push(Object.assign({i,f},o));
// K1 hook: ayah di samping jalan uji → punch-in ke aspal
S(0,0,{set:'camp',a:1,cam:(u)=>{aK();A.act('point',u+1,'happy');A.gaze=gw(TR,0,0,-8);const [p1,t1,f1]=camA(),k=e3(cl((u-.7)/1.5,0,1));return[p1.clone().lerp(gw(TR,1.4,1.4,-1.5),k),t1.clone().lerp(gw(TR,0,0,-6),k),lerp(f1,42,k)]},fx:(u)=>{FX.label('Jalan aspal plastik',gw(TR,0,.1,-6),u-1.6,150,-110)}});
// K2 sampah plastik menumpuk
S(1,0,{set:'camp',cam:(u)=>[gw(heap,2.6,1.8,3.2-u*.05),gw(heap,0,.4,0),40],fx:(u)=>{FX.label('Sampah plastik',gw(heap,0,.9,0),u-.4,150,-110)}});
// K3 profesor kimia di Madurai (kampus wide)
S(2,0,{set:'camp',cam:(u)=>[Cm(34-u*.5,14,2),Cm(2,2,-8),44],fx:(u)=>{FX.label('Madurai, India',Cm(-22,12.5,-16),u-.4,-150,-110)}});
// K4 plastik & aspal dari minyak bumi
S(3,0,{set:'sec',cam:(u)=>[Cm(0,1.5,3.4-u*.05),Cm(0,.4,0),40],fx:(u)=>{FX.label('Minyak bumi',gw(OIL,0,.95,0),u-.3,150,-110);FX.label('Plastik',bagS.position.clone().add(Cm(0,.25,0)),u-1.4,-150,-110);FX.label('Aspal',gw(bitB,0,.4,0),u-2.4,150,-110)}});
// K5 jalan uji 18 m di kampus (2002)
S(4,0,{set:'camp',cam:(u)=>[gw(TR,6,6,2-u*.2),gw(TR,0,0,-11),44],fx:(u)=>{FX.label('Jalan uji ±18 m',gw(TR,0,.1,-12),u-.4,150,-110);FX.label('Thiagarajar College of Engineering',Cm(-22,12.5,-16),u-2.4,-150,-110)}});
// K6 dikumpulkan & dibersihkan
S(5,0,{set:'camp',cam:(u)=>[gw(heap,-2.2,1.7,2.6),gw(heap,0,.4,0),40],fx:(u)=>{FX.label('Kantong & gelas plastik',gw(heap,-.3,.8,.2),u-.4,-150,-110)}});
// K7 dicacah (mesin cacah)
S(6,0,{set:'camp',shred:1,cam:(u)=>[gw(SHR,1.6,2.2,2.4),gw(SHR,0,1.1,0),40],fx:(u)=>{FX.label('Pencacah',gw(SHR,0,1.95,0),u-.3,150,-110)}});
// K8 batu dipanaskan 165 °C (drum pemanas)
S(7,0,{set:'camp',heat:1,cam:(u)=>[gw(DRUM,2.2,2.2,3.2),gw(DRUM,0,1.1,0),40],fx:(u)=>{FX.label('Pemanas batu',gw(DRUM,0,1.85,0),u-.3,150,-110)}});
// K9 plastik ditabur, meleleh, melapisi batu (makro)
S(8,0,{set:'sec',coat:1,cam:(u)=>[Cm(6.4,1.3,2.0),Cm(6,.25,0),38],fx:(u)=>{FX.label('Batu panas',gw(stones[6],0,0,0),u-.3,-150,-110);FX.label('Lapisan plastik',gw(stones[7],0,.05,0),u-2.6,150,-110)}});
// K10 + aspal panas 160 °C
S(9,0,{set:'sec',coat:1,tar:1,cam:(u)=>[Cm(6.6,1.2,1.8),Cm(6,.25,0),38],fx:(u)=>{FX.label('Aspal',gw(stones[8],0,.05,0),u-.6,150,-110)}});
// K11 dihampar & dipadatkan (mesin gilas)
S(10,0,{set:'camp',pave:1,cam:(u)=>[gw(TR,4.5,3.0,-4),gw(TR,0,.5,-10),42],fx:(u)=>{FX.label('Mesin gilas',ROL.position.clone().add(Cm(0,2.8,-1)),u-.4,150,-110)}});
// K12 PVC tidak dipakai
S(11,0,{set:'sec',cam:(u)=>[Cm(12.6,1.2,2.2),Cm(12,.15,.2),38],fx:(u)=>{FX.label('PVC',gw(PVC,0,.2,0),u-.3,150,-110);FX.chip('TIDAK DIPAKAI',gw(PVC,0,.55,0),u-1.2,'bad')}});
// K13 hemat aspal ±10 %
S(12,0,{set:'camp',cam:(u)=>[gw(KET,2.0,2.0,2.6),gw(KET,0,.9,0),40],fx:(u)=>{FX.label('Ketel aspal',gw(KET,0,1.5,0),u-.3,150,-110)}});
// K14 1 km ≈ 1 ton plastik
S(13,0,{set:'camp',cam:(u)=>[gw(BALE,2.4,1.8,2.6),gw(BALE,0,.6,0),40],fx:(u)=>{FX.label('±1 ton cacahan plastik',gw(BALE,0,1.2,0),u-.4,150,-110)}});
// K15 tahan musim hujan
S(14,0,{set:'camp',rain:1,cam:(u)=>[gw(TR,2.6,2.4,-2),gw(TR,0,0,-9),42]});
// K16 wajib sejak 2015 (jalan raya panjang)
S(15,0,{set:'camp',cam:(u)=>[Cm(-8+u*1.2,10,4),Cm(6,0,-10),44]});
// K17 bukan plastik murni: penampang aspal
S(16,0,{set:'sec',cam:(u)=>[Cm(17.4,1.2,2.6),Cm(17,.45,0),40],fx:(u)=>{FX.label('Batu + aspal',gw(XS,-.6,.6,.7),u-.4,-150,-110);FX.chip('PLASTIK 5–10% DARI ASPAL',gw(XS,0,1.0,0),u-2.4,'info')}});
// K18 SELAMAT
// K19 CTA

/* ================= render(t) ================= */
SH.forEach(s=>{s.t0=s.f?ST[s.i]+s.f*DUR[s.i]:(s.i===0?0:ST[s.i])});SH.forEach((s,k)=>{s.t1=k<SH.length-1?SH[k+1].t0:TOTAL});
const lineAt=t=>{for(let i=N-1;i>=0;i--)if(t>=ST[i]-.03)return i;return 0};
const nsh=v=>v<0?v:v+.36;
const RT=r=>Math.max(1,Math.round(r*TOTAL))/TOTAL;
const rainD=puffs(camp,30,.05,0xdfe8f0,.6);
const FOVK=.72;/* 16:9: fov potret dipersempit supaya subjek tetap besar */
function render(t){t=cl(t,0,TOTAL-1e-3);
 let k=SH.findIndex(s=>t>=s.t0&&t<s.t1);if(k<0)k=SH.length-1;const sh=SH[k],u=t-sh.t0,T=sh.t1-sh.t0;
 curSet=sh.set;const sc=useSet(sh.set,!!sh.a);A.gaze=null;
 // aspal baru terhampar mengikuti gilasan (K11); di luar K11 jalan sudah jadi 18 m
 {const L_=sh.pave?2+16*e3(cl(u/2.6,0,1)):18;newAsph.scale.z=L_;newAsph.position.z=m(-3.5-L_/2);ROL.position.copy(gw(TR,0,0,-3.5-L_+1.2));ROL.rotation.y=0;ROL.visible=!!sh.pave||sh.i<10}
 // drum pemanas berputar + api; ketel mengepul
 DRUM.userData.dr.rotation.x=t*2*PI*RT(.4);fire.forEach((s,i)=>{const ph=(t*1.2+i/8)%1;s.visible=!!sh.heat;s.position.copy(gw(DRUM,(hash(i+60)-.5)*1.2,.45+ph*.4,(hash(i+61)-.5)*.5));s.scale.setScalar(m(.25+ph*.2));s.material.opacity=.8*(1-ph)});
 steam.forEach((s,i)=>{const ph=(t*.4+i/10)%1;s.position.copy(gw(KET,(hash(i+70)-.5)*.3,1.45+ph*1.2,(hash(i+71)-.5)*.3));s.scale.setScalar(m(.25+ph*.5));s.material.opacity=.45*(1-ph)});
 rainD.forEach((s,i)=>{const ph=(t*1.5+hash(i+80))%1;s.visible=!!sh.rain;s.position.copy(gw(TR,(hash(i+81)-.5)*5,4-ph*4,-2-hash(i+82)*14));s.scale.set(m(.02),m(.35),1);s.material.opacity=.6});
 // makro: batu memerah (panas), cacahan jatuh & meleleh jadi lapisan, lalu aspal
 const hot=sh.coat?1:0,mel=sh.coat?(sh.i===8?e3(cl((u-.8)/2.5,0,1)):1):0,tr=sh.tar?e3(cl((u-.4)/2.2,0,1)):0;
 stones.forEach(s=>s.material.emissiveIntensity=hot*.08*(1-tr));coats.forEach(c=>{c.visible=mel>.02&&tr<.98;c.material.opacity=.4*mel});tars.forEach(c=>{c.visible=tr>.02;c.scale.setScalar(1);c.material.transparent=tr<.99;c.material.opacity=tr});
 flakes.im.visible=!!sh.coat&&sh.i===8&&mel<.98;if(flakes.im.visible)flakes.set(q=>{const f=cl((u-hash(q+100)*.8)/.9,0,1),x=-1.1+hash(q+101)*2.2,z=-.75+hash(q+102)*1.5;const p=Cm(x,.75-.5*f,z);p.s=Math.max(1e-4,(1-mel)*(.8+hash(q+103)*.5));p.c=new THREE.Color(PLC[q%6]);p.r=q+f;return p});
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
window.__dbg={A,C,U};window.__COL=COL;window.__C=C;window.__SH=SH.map(s=>[s.t0,s.t1,s.i,s.set]);window.__render=render;window.__TOTAL=TOTAL;render(0);window.__ready=1;
</script></body></html>
