
/* ================= bahan umum ================= */
const fibTex=(base,cols,n=900)=>ctex(256,256,(c,w,h)=>{c.fillStyle=base;c.fillRect(0,0,w,h);for(let i=0;i<n;i++){c.strokeStyle=cols[i%cols.length];c.lineWidth=1+hash(i+.5)*1.5;const x=hash(i+.1)*w,y=hash(i+.2)*h,a=hash(i+.3)*PI*2,l=6+hash(i+.4)*16;c.beginPath();c.moveTo(x,y);c.lineTo(x+Math.cos(a)*l,y+Math.sin(a)*l);c.stroke()}});
const FRESH=Ms({color:0xffffff,map:fibTex('#5f5a2c',['#7a6e34','#4a4422','#8a7a40']),roughness:.85});
const DRY=Ms({color:0xffffff,map:fibTex('#6e4f2e',['#8a6a40','#5a3e22','#a08050']),roughness:.95});
const PAPER=Ms({color:0xffffff,map:fibTex('#d6c29e',['#c2a87e','#cbb48c','#b0966e','#9a8060'],520),roughness:.9,side:THREE.DoubleSide});
const WOOD=Ms({color:0x8a6a48,roughness:.8}),CONC=Ms({color:0xb9b4aa,roughness:.9});
const SKIN=Ms({color:0xffffff,map:ctex(128,128,(c,w,h)=>{c.fillStyle='#7a716b';c.fillRect(0,0,w,h);for(let i=0;i<500;i++){c.fillStyle=['#6e655f','#857c75','#736a64'][i%3];c.fillRect(hash(i+.6)*w,hash(i+.9)*h,6,1)}},[3,3]),roughness:.95});
// gajah Asia (telinga kecil, tanpa gading); kepala menghadap +x; tinggi bahu ±2,5 m
function elephant(parent,{x=0,z=0,ry=0,k=1}={}){const g=new THREE.Group();g.position.set(m(x),0,m(z));g.rotation.y=ry;g.scale.setScalar(k);parent.add(g);
 const body=mk(new THREE.SphereGeometry(m(1),32,24),SKIN,g,[0,1.78,0],null,[1.5,1.0,.95]);
 const legs=[];for(const sx of[-1,1])for(const sz of[-1,1]){const L=new THREE.Group();L.position.set(m(sx*.88),m(1.25),m(sz*.5));g.add(L);mk(cyl(.3,.27,1.25,16),SKIN,L,[0,-.6,0]);mk(cyl(.31,.33,.1,16),Ms({color:0x8e857e,roughness:.9}),L,[0,-1.2,0]);legs.push(L)}
 const head=new THREE.Group();head.position.set(m(1.55),m(2.2),0);g.add(head);mk(new THREE.SphereGeometry(m(.72),28,20),SKIN,head,[.15,.05,0],null,[.95,1.0,.9]);
 for(const sz of[-1,1]){mk(new THREE.SphereGeometry(m(.5),18,14),SKIN,head,[-.12,.05,sz*.62],[0,sz*.35,0],[.18,1.0,.8]);mk(new THREE.SphereGeometry(m(.06),12,8),Ms({color:0x1a1412,roughness:.3}),head,[.52,.12,sz*.48])}
 const trunk=new THREE.Group();trunk.position.set(m(.68),m(-.1),0);head.add(trunk);const segs=[];let par=trunk;for(let i=0;i<7;i++){const r=.17-i*.016;const s=new THREE.Group();s.position.set(0,i?m(-.24):0,0);par.add(s);mk(cyl(r,r-.012,.26,14),SKIN,s,[0,-.12,0]);segs.push(s);par=s}
 const tail=new THREE.Group();tail.position.set(m(-1.45),m(2.0),0);g.add(tail);mk(cyl(.035,.03,.9,8),SKIN,tail,[0,-.45,0]);mk(new THREE.SphereGeometry(m(.06),8,6),Ms({color:0x2a2420}),tail,[0,-.92,0],null,[1,1.6,1]);
 COL.solid(body,null,'badan-gajah');g.userData={legs,segs,head,tail};return g}
// lengkungan belalai: curl>0 menggulung ke mulut, sway berayun
function trunkPose(e,curl,sway){e.userData.segs.forEach((s,i)=>{s.rotation.z=-(curl*(.18+i*.05))+(i===0?.15:0);s.rotation.x=sway*.05*Math.sin(i)})}
// pohon kelapa: batang melengkung + pelepah
function palm(parent,x,z,h=9,lean=.15,seed=1){const g=new THREE.Group();g.position.set(m(x),0,m(z));parent.add(g);let p=new THREE.Vector3(),n=6;for(let i=0;i<n;i++){const y0=i*h/n;const s=mk(cyl(.16,.2,h/n+.05,10),Ms({color:0x8a7a62,roughness:.9}),g,[lean*y0*y0/h,y0+h/n/2,0],[0,0,-lean*2*y0/h])}
 const top=new THREE.Group();top.position.set(m(lean*h),m(h),0);g.add(top);for(let i=0;i<9;i++){const a=i*PI*2/9+seed,f=new THREE.Group();f.rotation.set(0,a,0);top.add(f);const b=mk(box(3.2,.04,.5),Ms({color:[0x3f7a34,0x4a8a3a,0x356a2c][i%3],roughness:.85,side:THREE.DoubleSide}),f,[1.5,-.35,0],[0,0,-.38-hash(i+seed)*.2])}
 for(let i=0;i<4;i++)mk(new THREE.SphereGeometry(m(.14),10,8),Ms({color:0x6a7a2a}),top,[Math.cos(i*1.6)*.25,-.25,Math.sin(i*1.6)*.25]);return g}

/* ================= SET 1: HALAMAN (penangkaran + pabrik) ================= */
const yard=outdoor('#86c3ea','#e8f0e6',300,1600);AS.sun(yard,[-80,140,90],90,2.5);AS.ground(yard,2000,'grass');
mk(new THREE.PlaneGeometry(m(40),m(30)).rotateX(-PI/2),Ms({...PO,color:0xffffff,map:ctex(128,128,(c,w,h)=>{c.fillStyle='#9a7f58';c.fillRect(0,0,w,h);for(let i=0;i<1500;i++){c.fillStyle=['#8c7250','#a88c64','#7e6646'][i%3];c.fillRect(hash(i+.2)*w,hash(i+.4)*h,3,2)}},[6,5]),roughness:1}),yard,[-20,.02,0]).castShadow=false;
const E1=elephant(yard,{x:-20,z:-3,ry:.25}),E2=elephant(yard,{x:-29,z:4,ry:-.6,k:.92}),E3=elephant(yard,{x:-12,z:7,ry:2.6,k:.85});
// tumpukan daun/rumput makanan gajah
/*butiran: daun & rumput makanan gajah padat*/const fodder=dots(yard,160,new THREE.BoxGeometry(m(.9),m(.02),m(.12)),Ms({color:0x5f8a3a,roughness:.8}));fodder.set(q=>{const a=hash(q+1)*PI*2,r=Math.sqrt(hash(q+2))*.9;const p=Cm(-16.6+Math.cos(a)*r,.03+(.9-r)*.35*hash(q+3),-2.6+Math.sin(a)*r*.8);p.r=hash(q+4)*3;return p});
// kotoran segar (bola berserat) di belakang gajah + baris 16
const BALLG=new THREE.SphereGeometry(m(.17),18,14);
const drops=[];for(let i=0;i<5;i++){const b=mk(BALLG,FRESH,yard,[-22.2+(hash(i+7)-.5)*.6,.15,-3.6+(i-2)*.32],[hash(i)*3,hash(i+1)*3,0],[1,.85,1]);drops.push(b)}
const row16=[];for(let i=0;i<16;i++){const b=mk(BALLG,FRESH,yard,[-14+(i%8)*.55,.15,3.2+Math.floor(i/8)*.6],[hash(i+20)*3,0,hash(i+21)*3],[1,.85,1]);row16.push(b)}
for(let i=0;i<14;i++)palm(yard,-48+i*7+(hash(i+30)-.5)*3,-16-hash(i+31)*8,8+hash(i+32)*3,.12+hash(i+33)*.1,i);
for(let i=0;i<10;i++)palm(yard,-46+i*9,22+hash(i+40)*6,8+hash(i+41)*3,-.12,i+3);
AS.houseRow(yard,{x0:20,z:-26,n:6,w:7,d:7,palette:['#f1e3c6','#e8d0a0','#f4f0e6']});
// pabrik: los beratap terbuka (tiang + atap genteng)
const SHED=new THREE.Group();yard.add(SHED);SHED.position.set(m(12),0,0);
mk(new THREE.PlaneGeometry(m(22),m(14)).rotateX(-PI/2),Ms({...PO,color:0xffffff,map:ctex(128,128,(c,w,h)=>{c.fillStyle='#bdb8ae';c.fillRect(0,0,w,h);for(let i=0;i<1200;i++){c.fillStyle=['#b2ada3','#c8c3b9'][i%2];c.fillRect(hash(i+.3)*w,hash(i+.7)*h,2,2)}},[4,3]),roughness:.95}),SHED,[0,.03,0]).castShadow=false;
for(let x=-10;x<=10;x+=5)for(const z of[-6.5,6.5])mk(cyl(.12,.12,4.2,10),WOOD,SHED,[x,2.1,z]);
for(const sz of[-1,1])mk(box(23,.12,7.6),Ms({color:0xa8492e,roughness:.8}),SHED,[0,4.55,sz*3.4],[sz*.18,0,0]);mk(box(23,.25,.25),WOOD,SHED,[0,5.15,0]);
// halaman jemur: tikar + kotoran
const DRYG=new THREE.Group();yard.add(DRYG);DRYG.position.set(m(-2),0,m(-9));
for(let i=0;i<3;i++)mk(box(3,.04,2),Ms({color:0xc8a868,roughness:.9,map:ctex(64,64,(c,w,h)=>{c.fillStyle='#c8a868';c.fillRect(0,0,w,h);c.strokeStyle='#a88848';for(let k=0;k<64;k+=4){c.beginPath();c.moveTo(k,0);c.lineTo(k,h);c.stroke()}})}),DRYG,[(i-1)*3.3,.02,0]).castShadow=false;
const dryBalls=[];for(let i=0;i<36;i++){const b=mk(BALLG,FRESH,DRYG,[(Math.floor(i/12)-1)*3.3-1.2+(i%4)*.8,.15,-.7+Math.floor((i%12)/4)*.7],[hash(i+50)*3,0,hash(i+51)*3],[1,.8,1]);dryBalls.push(b)}
const stink=puffs(DRYG,10,1.2,0x9ab04a,.35);
// perebusan: 3 tong di atas tungku bata + api + uap
const BOIL=new THREE.Group();SHED.add(BOIL);BOIL.position.set(m(-7),0,m(-3.5));
mk(box(5.2,.7,1.4),Ms({color:0x9a4a32,roughness:.9}),BOIL,[0,.35,0]);const drums=[];for(let i=0;i<3;i++){const d=new THREE.Group();d.position.set(m((i-1)*1.65),m(.7),0);BOIL.add(d);mk(cyl(.58,.58,.95,24,true),MET({color:0x8a9096,roughness:.45,metalness:.7,side:THREE.DoubleSide}),d,[0,.475,0]);mk(cyl(.58,.58,.04,24),DSTEEL,d,[0,.02,0]);mk(new THREE.CircleGeometry(m(.56),24).rotateX(-PI/2),Ms({color:0x4a3520,roughness:.3}),d,[0,.82,0]);drums.push(d)}
const fireB=puffs(BOIL,10,.5,0xff7a1a,.9,true),steamB=puffs(BOIL,14,1,0xf4f4f4,.5);
COL.solid(BOIL.children[0],null,'tungku');
// penghalus: bak bundar + bubur berputar
const BEAT=new THREE.Group();SHED.add(BEAT);BEAT.position.set(m(-1.5),0,m(-3.6));mk(cyl(1.0,1.0,.95,32,true),Ms({color:0x5a7f9a,roughness:.5,side:THREE.DoubleSide}),BEAT,[0,.475,0]);mk(cyl(1.0,1.0,.05,32),Ms({color:0x5a7f9a}),BEAT,[0,.03,0]);
const pulpS=mk(new THREE.CircleGeometry(m(.97),32).rotateX(-PI/2),Ms({color:0xffffff,map:fibTex('#b0906a',['#a0805a','#bc9c74','#94785a'],700),roughness:.6}),BEAT,[0,.78,0]);
const PADDLE=new THREE.Group();PADDLE.position.set(0,m(.8),0);BEAT.add(PADDLE);mk(cyl(.05,.05,.9,10),STEEL,PADDLE,[0,.3,0]);mk(box(1.5,.12,.06),STEEL,PADDLE,[0,-.02,0]);mk(box(.4,.35,.4,.05),Ms({color:0x2f6bb0}),BEAT,[0,1.4,0]);mk(box(.1,.6,2.3),DSTEEL,BEAT,[0,1.2,0]);
/*butiran: potongan kertas bekas padat dituang ke bak*/const scraps=dots(BEAT,70,new THREE.BoxGeometry(m(.09),m(.006),m(.07)),Ms({color:0xf4f2ea,roughness:.7}));
COL.solid(BEAT.children[1],null,'dasar-bak');COL.solid(BEAT.children[0],{t:'shell',r0:m(1),r1:m(1),y0:m(-.475),y1:m(.475),w:m(.05)},'bak-penghalus');COL.intake(BEAT,{min:[m(-.9),m(.05),m(-.9)],max:[m(.9),m(.85),m(.9)]},'bak-penghalus');
// bak cetak + cetakan (bingkai saring) + mesin press ulir
const VAT=new THREE.Group();SHED.add(VAT);VAT.position.set(m(3.5),0,m(-3.4));mk(box(2.2,.9,1.4),CONC,VAT,[0,.45,0]);mk(new THREE.PlaneGeometry(m(2.0),m(1.2)).rotateX(-PI/2),Ms({color:0x9a8460,roughness:.3}),VAT,[0,.86,0]);
const MOULD=new THREE.Group();VAT.add(MOULD);MOULD.position.set(m(.2),m(.93),0);for(const [w,d,x,z] of[[.66,.04,0,-.24],[.66,.04,0,.24],[.04,.52,-.31,0],[.04,.52,.31,0]])mk(box(w,.05,d),WOOD,MOULD,[x,0,z]);const fresh=mk(new THREE.PlaneGeometry(m(.6),m(.46)).rotateX(-PI/2),PAPER,MOULD,[0,.012,0]);
const PRESS=new THREE.Group();SHED.add(PRESS);PRESS.position.set(m(7.2),0,m(-3.4));for(const sx of[-1,1])mk(box(.14,2.1,.14),DSTEEL,PRESS,[sx*.55,1.05,0]);mk(box(1.3,.18,.3),DSTEEL,PRESS,[0,2.1,0]);mk(box(1.0,.5,.7),WOOD,PRESS,[0,.25,0]);
const STACK=mk(box(.62,.3,.48),Ms({color:0xffffff,map:fibTex('#cdb894',['#bba27c','#d6c4a2'],400),roughness:.9}),PRESS,[0,.65,0]);const PLATE=new THREE.Group();PRESS.add(PLATE);mk(box(.8,.08,.6),DSTEEL,PLATE);mk(cyl(.05,.05,1.2,10),STEEL,PLATE,[0,.64,0]);
/*butiran: tetes air diperas (bukan cairan menyatu)*/const sq=dots(PRESS,30,new THREE.SphereGeometry(m(.02),8,6),Ms({color:0xbfe4ff,roughness:.1,transparent:true,opacity:.7}));
COL.solid(PRESS.children[4],null,'press');
// tali jemur + lembaran tergantung
const LINES=new THREE.Group();SHED.add(LINES);LINES.position.set(m(1),0,m(3.2));for(const x of[-5.5,5.5])mk(cyl(.06,.06,2.4,8),WOOD,LINES,[x,1.2,0]);const sheets=[];for(let r=0;r<2;r++){mk(cyl(.008,.008,11,4).rotateZ(PI/2),Ms({color:0xdddddd}),LINES,[0,2.1-r*.0,r*.9-.45]);for(let i=0;i<14;i++){const s=new THREE.Group();s.position.set(m(-4.8+i*.72),m(2.1),m(r*.9-.45));LINES.add(s);mk(new THREE.PlaneGeometry(m(.59),m(.42)),PAPER,s,[0,-.22,0]);mk(box(.04,.05,.02),Ms({color:0xe0b020}),s,[0,0,0]);sheets.push(s)}}
for(let r=0;r<2;r++)for(const x of[-5.5,5.5])mk(cyl(.04,.04,2.2,6),WOOD,LINES,[x,1.1,r*.9-.45]);
// timbangan + tumpukan kertas (10 kg → ±100 lembar)
const SCALE=new THREE.Group();SHED.add(SCALE);SCALE.position.set(m(8.0),0,m(.6));mk(box(.7,.12,.6),DSTEEL,SCALE,[0,.06,0]);mk(cyl(.05,.05,.8,8),STEEL,SCALE,[-.3,.5,-.25]);mk(cyl(.15,.15,.05,24).rotateX(PI/2),Ms({color:0xf4f4f0}),SCALE,[-.3,.95,-.22]);
/*butiran: kotoran kering 10 kg di timbangan*/const kg10=dots(SCALE,22,BALLG,DRY);kg10.set(q=>{const p=Cm((q%5-2)*.12,.27+Math.floor(q/10)*.22,(Math.floor(q/5)%2-.5)*.24);p.s=.8;p.r=q;return p});
const PSTACK=mk(box(.594,1,.42),Ms({color:0xffffff,map:fibTex('#d2be9a',['#c0a880','#dccaa8'],400),roughness:.9}),SHED,[9.1,.5,.6]);
// meja potong: lembar besar (A2) → 4 A4
const CUTT=new THREE.Group();SHED.add(CUTT);CUTT.position.set(m(-6),0,m(2.6));mk(box(1.6,.06,1.0,.02),WOOD,CUTT,[0,.8,0]);for(const sx of[-1,1])for(const sz of[-1,1])mk(cyl(.03,.03,.78,8),DSTEEL,CUTT,[sx*.7,.39,sz*.42]);
const quads=[];for(let i=0;i<4;i++){const q=mk(new THREE.PlaneGeometry(m(.295),m(.21)).rotateX(-PI/2),PAPER,CUTT,[(i%2-.5)*.297,.835,(Math.floor(i/2)-.5)*.212]);quads.push(q)}
COL.solid(CUTT.children[0],null,'meja-potong');
// pohon tetap berdiri + tumpukan kertas jadi
const TREEG=new THREE.Group();yard.add(TREEG);TREEG.position.set(m(24),0,m(10));AS.tree(TREEG,-1,0,2.2);for(let i=0;i<4;i++)mk(box(.594,.12,.42),Ms({color:0xffffff,map:fibTex('#d2be9a',['#c0a880','#dccaa8'],400),roughness:.9}),TREEG,[1.2+(i%2)*.7,.06+Math.floor(i/2)*.12,.3*(i%2)],[0,.2*i,0]);
// gerobak kotoran (didorong ayah di halaman)
const wb=AS.wheelbarrow(yard,{color:0x2f6bb0});wb.userData.load.material=FRESH;const WB=AS.attachBarrow(A,wb);
COL.item(drops[0],[0,0,0],[0,0,0],m(.17),'kotoran');
const INT=new THREE.Group();yard.add(INT);COL.intake(INT,{min:[m(-22.9),m(.9),m(-4.7)],max:[m(-21.5),m(1.8),m(-2.5)]},'belakang-gajah');

/* ================= SET 2: MIKRO (penampang kotoran berserat) ================= */
const micro=new THREE.Scene();micro.background=new THREE.Color(0x26323a);micro.add(new THREE.HemisphereLight(0xffffff,0x3a3a30,1.5));{const l=new THREE.DirectionalLight(0xffffff,1.4);l.position.set(m(2),m(4),m(5));micro.add(l)}
const CUTB=new THREE.Group();micro.add(CUTB);mk(new THREE.SphereGeometry(m(1),40,28,0,PI),FRESH,CUTB,null,[0,-PI/2,0]);mk(new THREE.CircleGeometry(m(1),40),Ms({color:0xffffff,map:fibTex('#6a6030',['#c8b060','#e0c878','#8a7a3a','#4a4420'],2600),roughness:.9,side:THREE.DoubleSide}),CUTB,null,[0,PI/2,0]);
/*butiran: serat tanaman padat keluar dari penampang*/const fib=dots(CUTB,90,new THREE.CylinderGeometry(m(.012),m(.012),m(.35),5),Ms({color:0xd8c070,roughness:.8}));fib.set(q=>{const a=hash(q+3)*PI*2,r=Math.sqrt(hash(q+4))*.85;const p=Cm(.05+hash(q+5)*.12,Math.sin(a)*r,Math.cos(a)*r);p.r=hash(q+6)*4;return p});

/* ================= SAMPUL ================= */
const cov=new THREE.Scene();cov.add(new THREE.HemisphereLight(0xffffff,0x8a94a0,1.7));{const l=new THREE.DirectionalLight(0xffffff,2.4);l.position.set(m(2),m(4),m(5));cov.add(l)}
{for(let i=0;i<3;i++){const s=mk(new THREE.PlaneGeometry(m(.59),m(.42)),PAPER,cov,[-.25+i*.25,.45+i*.04,-.1+i*.08],[-.35,.25-i*.12,.05*i]);}for(let i=0;i<3;i++)mk(BALLG,DRY,cov,[-.35+i*.32,.16,.45],[i,i*2,0],[1,.85,1])}
function coverPose(){cam.position.copy(Cm(.3,2.0,3.8));cam.fov=36;cam.near=m(.05);cam.far=m(20);cam.updateProjectionMatrix();cam.lookAt(Cm(0,.35,0))}

/* ================= SET aktif ================= */
const SETS={yard,micro};
const GR={yard:()=>0,micro:()=>-1e9};
const CAST={ayah:A,orang:C.orang};
function useSet(name,who){const s=SETS[name];for(const [k,c] of Object.entries(CAST)){if(who.includes(k)){if(c.root.parent!==s)s.add(c.root)}else if(c.root.parent)c.root.parent.remove(c.root)}return s}
const gw=(g,x,y,z)=>{g.updateMatrixWorld(true);return g.localToWorld(Cm(x,y,z))};
const aK=()=>{A.root.position.set(m(-13.2),0,m(-6.2));A.root.rotation.y=2.05};
const headW=()=>{A.root.updateMatrixWorld(true);return A.head.localToWorld(V(0,m(.32),0))};
const camA=()=>[Cm(-8.2,2.3,-9.6),Cm(-16.5,1.8,-4.6),44];
const faceCU=()=>{const h=headW(),ry=A.root.rotation.y,f=V(Math.sin(ry),0,Math.cos(ry)),r=V(Math.cos(ry),0,-Math.sin(ry));return[h.clone().addScaledVector(f,m(3.8)).addScaledVector(r,m(.3)).add(V(0,-m(.2),0)),V(h.x,h.y-m(.3),h.z),39]};
const oB=()=>{const O=C.orang;O.root.position.copy(gw(BOIL,1.65,0,1.25));O.root.rotation.y=PI};
const SH=[];const S=(i,f,o)=>SH.push(Object.assign({i,f},o));
// K1 hook: ayah di penangkaran → lembar kertas kotoran gajah dijemur
S(0,0,{set:'yard',who:['ayah'],cam:(u)=>{aK();A.gaze=gw(E1,1,2,0);A.act('point',u+1,'happy');const [p,t,f]=camA();return[p.clone().lerp(t,.1*e3(cl(u/2,0,1))),t,f]}});
S(0,.5,{set:'yard',who:[],cam:(u)=>[gw(LINES,-2.2+u*.15,1.85,-2.4),gw(LINES,-1.2,1.8,-.45),38],fx:(u)=>{FX.label('Kertas kotoran gajah',gw(sheets[6],0,-.2,0),u-.3,150,-110)}});
// K2 pabrik Eco Maximus (los di desa tropis)
S(1,0,{set:'yard',who:['orang'],boil:1,cam:(u)=>[gw(SHED,-7-u*.3,6.5,24),gw(SHED,0,2,0),44],fx:(u)=>{FX.label('Pabrik kertas',gw(SHED,0,4.8,0),u-.4,150,-110)}});
// K3 gajah makan 150–200 kg
S(2,0,{set:'yard',who:[],eat:1,cam:(u)=>[gw(E1,5.5,2.4,7.2),gw(E1,.9,1.5,0),44],fx:(u)=>{FX.label('Daun & rumput',Cm(-16.6,.3,-2.6),u-.4,150,-110)}});
// K4 separuh keluar tak tercerna
S(3,0,{set:'yard',who:[],poop:1,cam:(u)=>[gw(E1,-5.2,1.6,4.2),gw(E1,-2.0,.6,-.4),42],fx:(u)=>{FX.label('Kotoran gajah',drops[2].position.clone().add(Cm(0,.15,0)),u-.8,150,-110)}});
// K5 penampang: penuh serat
S(4,0,{set:'micro',who:[],cam:(u)=>[Cm(3.2,.6,.6-u*.1),Cm(0,0,0),40],fx:(u)=>{FX.label('Serat tanaman',Cm(.1,.3,-.3),u-.3,150,-110)}});
// K6 16× sehari
S(5,0,{set:'yard',who:[],row:1,cam:(u)=>[Cm(-12,3.0,-.2),Cm(-12,.15,3.5),44]});
// K7 dikumpulkan & dijemur (ayah mendorong gerobak maju)
const wbP=u=>Cm(-9+u*.75,0,-11.6);
S(6,0,{set:'yard',who:['ayah'],wb:1,cam:(u)=>{const p=wbP(u);A.root.position.copy(p);A.root.rotation.y=PI/2;A.act('push',u,'normal');return[p.clone().add(Cm(2.6,1.6,3.9)),p.clone().add(Cm(.5,.8,0)),42]}});
// K8 kering: bau hilang, jadi cokelat
S(7,0,{set:'yard',who:[],dry:1,cam:(u)=>[gw(DRYG,1.2,2.2,3.6),gw(DRYG,0,.1,0),42]});
// K9 direbus
S(8,0,{set:'yard',who:['orang'],boil:1,cam:(u)=>[gw(BOIL,3.4,3.0,5.2),gw(BOIL,.2,1.0,.4),42],fx:(u)=>{FX.label('Tong rebus',gw(drums[2],0,1.0,0),u-.4,150,-110)}});
// K10 dihaluskan jadi bubur
S(9,0,{set:'yard',who:[],beat:1,cam:(u)=>[gw(BEAT,2.0,2.6,3.0),gw(BEAT,0,.7,0),40],fx:(u)=>{FX.label('Bubur serat',gw(BEAT,-.4,.8,.2),u-.4,-150,-110)}});
// K11 + kertas bekas
S(10,0,{set:'yard',who:[],beat:1,scrap:1,cam:(u)=>[gw(BEAT,-2.0,2.6,2.8),gw(BEAT,0,.9,0),40],fx:(u)=>{FX.label('Kertas bekas',gw(BEAT,.1,1.4,.1),u-.6,150,-110)}});
// K12 dicetak & ditekan
S(11,0,{set:'yard',who:[],mould:1,cam:(u)=>{const k=e3(cl((u-1.8)/1.2,0,1));return[gw(VAT,1.2+k*3.4,1.9,2.2),gw(VAT,.1+k*3.6,.9+k*.1,0),40]},fx:(u)=>{if(u<1.9)FX.label('Cetakan',gw(MOULD,.3,.05,0),u-.3,150,-110);else FX.label('Mesin press',gw(PRESS,0,2.1,0),u-2.2,150,-110)}});
// K13 digantung sampai kering
S(12,0,{set:'yard',who:[],cam:(u)=>[gw(LINES,-5.2+u*.4,1.6,-3.2),gw(LINES,0,1.9,0),42]});
// K14 10 kg → ±100 lembar
S(13,0,{set:'yard',who:[],stack:1,cam:(u)=>[gw(SCALE,.42,1.7,3.4),gw(SCALE,.42,.25,0),44],fx:(u)=>{FX.label('10 kg kotoran kering',gw(SCALE,0,.6,0),u-.4,-150,-110);FX.label('±100 lembar',gw(PSTACK,0,.55,0),u-1.8,150,-110)}});
// K15 1 lembar besar = 4 A4
S(14,0,{set:'yard',who:[],cut:1,cam:(u)=>[gw(CUTT,0,2.0,1.1),gw(CUTT,0,.82,0),40]});
// K16 tanpa tebang pohon
S(15,0,{set:'yard',who:[],cam:(u)=>[gw(TREEG,7-u*.2,2.6,11),gw(TREEG,-.3,3.6,0),44],fx:(u)=>{FX.label('Pohon tetap berdiri',gw(TREEG,-1,5,0),u-.4,150,-110)}});
// K17 SELAMAT
// K18 CTA

/* ================= render(t) ================= */
SH.forEach(s=>{s.t0=s.f?ST[s.i]+s.f*DUR[s.i]:(s.i===0?0:ST[s.i])});SH.forEach((s,k)=>{s.t1=k<SH.length-1?SH[k+1].t0:TOTAL});
const lineAt=t=>{for(let i=N-1;i>=0;i--)if(t>=ST[i]-.03)return i;return 0};
const nsh=v=>v<0?v:v+.36;
const FOVK=.72;/* 16:9: fov potret dipersempit supaya subjek tetap besar */
function render(t){t=cl(t,0,TOTAL-1e-3);
 let k=SH.findIndex(s=>t>=s.t0&&t<s.t1);if(k<0)k=SH.length-1;const sh=SH[k],u=t-sh.t0,T=sh.t1-sh.t0;
 const sc=useSet(sh.set,sh.who);A.gaze=null;
 if(sh.who.includes('orang')){oB();C.orang.gaze=gw(drums[1],0,.9,0);C.orang.act('work',u+2,'normal')}
 // gajah: belalai berayun / menyuap makanan; ekor bergoyang
 [E1,E2,E3].forEach((e,i)=>{const eat=sh.eat&&i===0;trunkPose(e,eat?.5+.5*Math.sin(t*2.2):.15+.08*Math.sin(t*.9+i),Math.sin(t*.7+i));e.userData.tail.rotation.x=.15*Math.sin(t*1.6+i);e.userData.head.rotation.z=eat?.08*Math.sin(t*2.2):0});
 // kotoran jatuh (K4), baris 16 muncul (K6)
 drops.forEach((d,i)=>{const p=sh.poop?cl((u-.6-i*.35)/.35,0,1):(sh.i>=3?1:0);d.visible=p>0;d.position.y=m(.15+(1-p)*1.3)});
 row16.forEach((b,i)=>{b.visible=sh.row?u>.15*i:sh.i>5});
 // jemur: hijau → cokelat, bau hilang
 const dk=sh.dry?e3(cl((u-.4)/2.4,0,1)):(sh.i>7?1:0);dryBalls.forEach(b=>b.material=dk>.5?DRY:FRESH);stink.forEach((s,i)=>{const ph=(t*.3+i/10)%1;s.visible=sh.set==='yard'&&dk<.99;s.position.copy(Cm(-3+(i%5)*1.5,.3+ph*1.5,(Math.floor(i/5)-.5)*1.2));s.material.opacity=.35*(1-ph)*(1-dk)});
 // rebus: api & uap
 fireB.forEach((s,i)=>{const ph=(t*.9+i/10)%1;s.visible=!!sh.boil;s.position.copy(Cm((i%3-1)*1.65+(hash(i)-.5)*.4,.15+ph*.4,.72));s.scale.setScalar(m(.45*(1-ph)+.1));s.material.opacity=.9*(1-ph)});
 steamB.forEach((s,i)=>{const ph=(t*.25+i/14)%1;s.visible=!!sh.boil;s.position.copy(Cm((i%3-1)*1.65+(hash(i+3)-.5)*.3,1.7+ph*2,0));s.scale.setScalar(m(.5+ph*1.2));s.material.opacity=.45*(1-ph)});
 // penghalus berputar + kertas bekas dituang
 PADDLE.rotation.y=t*3;pulpS.rotation.y=t*.8;scraps.im.visible=!!sh.scrap;if(sh.scrap)scraps.set(q=>{const f=cl((u-hash(q+9)*1.6)/.8,0,1);const p=Cm(.1+(hash(q+10)-.5)*.5,2.0-1.2*f,.1+(hash(q+11)-.5)*.5);p.s=f>=1?1e-4:1;p.r=t*2+q;return p});
 // cetak & tekan
 {const lift=sh.mould?e3(cl(u/1.2,0,1)):0;MOULD.position.y=m(.86+.07*lift);const pr=sh.mould?e3(cl((u-2.4)/1.2,0,1)):0;PLATE.position.set(0,m(1.32-.44*pr),0);STACK.scale.y=1-.25*pr;STACK.position.y=m(.5+.15*(1-.25*pr));
  sq.im.visible=pr>.3;if(pr>.3)sq.set(q=>{const ph=(t*1.2+hash(q+30))%1;const p=Cm((hash(q+31)-.5)*.62,.62-ph*.12,(hash(q+32)>.5?1:-1)*.25);p.s=1;return p})}
 // lembaran bergoyang di tali
 sheets.forEach((s,i)=>{s.rotation.x=.08*Math.sin(t*1.3+i*.7)});
 // tumpukan kertas tumbuh (K14), lembar dipotong 4 (K15)
 {const g_=sh.stack?e3(cl((u-1.2)/2,0,1)):1;PSTACK.scale.y=Math.max(.004,.05*g_);PSTACK.position.y=m(.5*.05*g_)}
 {const c_=sh.cut?e3(cl((u-.8)/1.4,0,1)):0;quads.forEach((q,i)=>{q.position.set(m((i%2-.5)*(.297+.12*c_)),m(.835),m((Math.floor(i/2)-.5)*(.212+.1*c_)))})}
 wb.visible=!!sh.wb;
 let [pos,tg,fov]=sh.cam(u,T);cam.position.copy(pos);cam.fov=(fov||40)*FOVK;cam.near=m(.05);cam.updateProjectionMatrix();cam.lookAt(tg);autoNear(cam,tg,U);
 sh.cam(u,T);if(sh.wb)WB.update(u*4);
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
