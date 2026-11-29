
/* ================= bahan umum ================= */
const netTex=(base,line)=>ctex(64,64,(c,w,h)=>{c.fillStyle=base;c.fillRect(0,0,w,h);for(let i=0;i<220;i++){c.fillStyle=['rgba(120,90,40,.5)','rgba(210,180,110,.5)','rgba(90,70,30,.45)'][i%3];c.fillRect(hash(i+.3)*w,hash(i+.7)*h,9,2)}c.strokeStyle=line;c.lineWidth=2;for(let k=0;k<=64;k+=16){c.beginPath();c.moveTo(k,0);c.lineTo(k,h);c.stroke();c.beginPath();c.moveTo(0,k);c.lineTo(w,k);c.stroke()}},[6,2]);
const CANE=Ms({color:0xffffff,map:netTex('#c9a45a','#3a3428'),roughness:.9});
const STOCK=Ms({color:0xd2ab84,roughness:.7,transparent:true,opacity:.55,depthWrite:false});
const HAIRM=Ms({color:0x3a2516,roughness:.75});
const BOT=Ms({color:0xcfe8f4,roughness:.1,transparent:true,opacity:.5,depthWrite:false});
const OILM=Ms({color:0x1c140c,roughness:.1,metalness:.2});
// tabung boom: badan daun tebu dalam jaring (cane) atau rambut dalam stoking nilon (hair); sumbu X, panjang L
function boomTube(parent,L,kind,bottles=true){const g=new THREE.Group();parent.add(g);
 if(kind==='hair'){g.userData.core=mk(new THREE.CapsuleGeometry(m(.11),m(L-.22),6,14).rotateZ(PI/2),HAIRM,g);mk(new THREE.CapsuleGeometry(m(.125),m(L-.25),6,14).rotateZ(PI/2),STOCK,g);for(const sx of[-1,1])mk(cyl(.02,.02,.06,8).rotateZ(PI/2),Ms({color:0xc09a74}),g,[sx*(L/2-.01),0,0])}
 else{g.userData.core=mk(new THREE.CapsuleGeometry(m(.15),m(L-.3),6,14).rotateZ(PI/2),CANE,g);if(bottles)for(let i=0;i<3;i++){const b=new THREE.Group();g.add(b);b.position.set(m(-L/3+i*L/3),m(.17),0);mk(cyl(.045,.045,.24,14).rotateZ(PI/2),BOT,b);mk(cyl(.015,.015,.03,8).rotateZ(PI/2),Ms({color:0x2a6fd0}),b,[.135,0,0]);mk(new THREE.TorusGeometry(m(.06),m(.006),6,16).rotateY(PI/2),Ms({color:0x2b2b2b}),b,[0,-.02,0])}}
 return g}

/* ================= SET 1: LAGUNA MAHÉBOURG ================= */
const lag=outdoor('#7fbde8','#e2eef5',600,2400);AS.sun(lag,[-260,380,260],260,2.4);AS.sea(lag,0,-900,9000,4000,-.3);
const lagT=ctex(256,256,(c,w,h)=>{c.fillStyle='#3cbcb8';c.fillRect(0,0,w,h);for(let i=0;i<4000;i++){c.fillStyle=['#36b2ae','#46c6c0','#55cfc6','#2fa8a8'][i%4];c.fillRect(hash(i*3+.1)*w,hash(i*3+.2)*h,3,2)}},[60,20]);
mk(new THREE.PlaneGeometry(m(3000),m(740)).rotateX(-PI/2),Ms({color:0xffffff,map:lagT,roughness:.12,metalness:.15}),lag,[0,0,15]).receiveShadow=true;
// garis terumbu: buih putih
for(let i=0;i<70;i++)mk(new THREE.PlaneGeometry(m(30+hash(i)*30),m(3+hash(i+1)*4)).rotateX(-PI/2),Ms({...PO,color:0xf4fbff,roughness:.6,transparent:true,opacity:.85,depthWrite:false}),lag,[-1100+i*32+(hash(i+2)-.5)*10,.06,-352+(hash(i+3)-.5)*6]).castShadow=false;
// tanggul pantai + darat
const QUAY=mk(box(1600,3.2,20),Ms({color:0xbab4a8,roughness:.9}),lag,[0,-.4,390]);
mk(new THREE.PlaneGeometry(m(1600),m(20)).rotateX(-PI/2),Ms({...PO,color:0xffffff,map:ctex(128,128,(c,w,h)=>{c.fillStyle='#cfc8ba';c.fillRect(0,0,w,h);for(let i=0;i<1500;i++){c.fillStyle=['#c2bbac','#d9d2c4'][i%2];c.fillRect(hash(i+.4)*w,hash(i+.8)*h,2,2)}},[160,2]),roughness:.9}),lag,[0,1.21,390]);
mk(new THREE.PlaneGeometry(m(1600),m(400)).rotateX(-PI/2),Ms({color:0x7f9e5c,roughness:.95}),lag,[0,1.2,600]);
AS.houseRow(lag,{x0:-140,z:470,n:24,palette:['#f1e3c6','#e8b4a0','#a9d6d0','#f4d58d','#f7f1e3','#c9d7a5']});
for(let i=0;i<26;i++)AS.tree(lag,-260+i*22+(hash(i+9)-.5)*8,440+hash(i+10)*14,1.3+hash(i+11)*.5);
// hutan bakau di air dekat pantai (akar penyangga + tajuk hijau tua)
const MANG=new THREE.Group();lag.add(MANG);for(let i=0;i<40;i++){const x=40+hash(i+20)*300,z=338+hash(i+21)*36,k=.8+hash(i+22)*.6;for(let r=0;r<5;r++){const a=r*1.25+i;mk(cyl(.06,.08,2.2*k,6),Ms({color:0x5a4a3a,roughness:.9}),MANG,[x+Math.cos(a)*.7*k,.8*k,z+Math.sin(a)*.7*k],[Math.sin(a)*.4,0,-Math.cos(a)*.4])}for(let j=0;j<3;j++)mk(new THREE.IcosahedronGeometry(m((2+hash(i*3+j)*1.2)*k),1),Ms({color:0x2f5e34,roughness:.85}),MANG,[x+(hash(i+j+30)-.5)*2.5,(2.8+hash(i+j+31))*k,z+(hash(i+j+32)-.5)*2.5])}
// MV Wakashio kandas di terumbu (kapal curah ±300 m, lambung hitam, bawah merah, anjungan putih di buritan)
function bulker(parent){const g=new THREE.Group();parent.add(g);const sh=new THREE.Shape();sh.moveTo(-150,-25);sh.lineTo(122,-25);sh.quadraticCurveTo(150,-18,152,0);sh.quadraticCurveTo(150,18,122,25);sh.lineTo(-150,25);sh.lineTo(-150,-25);
 const ex=(h)=>{const e=new THREE.ExtrudeGeometry(sh,{depth:h,bevelEnabled:false});e.rotateX(-PI/2);e.scale(U,U,U);return e};
 mk(ex(10),Ms({color:0x9c2a22,roughness:.7}),g,[0,-12,0]);mk(ex(24),Ms({color:0x1b1d21,roughness:.6}),g,[0,-2,0]);
 for(let i=0;i<9;i++)mk(box(22,1.6,32),Ms({color:0x7a2e24,roughness:.7}),g,[-95+i*25,22.8,0]);
 mk(box(26,24,44,.4),Ms({color:0xf1f1ec,roughness:.5}),g,[-132,34,0]);mk(box(12,3,54),Ms({color:0xf1f1ec,roughness:.5}),g,[-126,44,0]);for(const sd of[-1,1])for(let i=0;i<6;i++)mk(box(.2,1.6,2.4),Ms({color:0x1f2a33,roughness:.2}),g,[-118.85,43.6,(i-2.5)*4]);
 mk(box(7,12,10),Ms({color:0x1b1d21}),g,[-143,50,0]);mk(box(7.2,2.4,10.2),Ms({color:0xd03a2a}),g,[-143,52,0]);
 COL.solid(g.children[1],null,'lambung-wakashio');return g}
const SHIPW=bulker(lag);SHIPW.position.set(m(-320),0,m(-420));SHIPW.rotation.set(0,.45,.035);
// lapisan minyak: dari kapal ke laguna (tumbuh dalam K3), dan kantong minyak di dalam lengkung boom
const slTex=ctex(512,512,(c,w,h)=>{c.clearRect(0,0,w,h);c.filter='blur(9px)';for(let i=0;i<520;i++){const x=w*(.1+.8*hash(i+3)),y=h*(.05+.9*hash(i+4)),rx=w*(.02+.06*hash(i+5)),ry=rx*(.12+.2*hash(i+6));c.fillStyle=['rgba(25,18,10,.6)','rgba(60,38,18,.45)','rgba(35,24,12,.55)','rgba(90,60,30,.35)'][i%4];c.beginPath();c.ellipse(x,y,rx,ry,.6+.4*(hash(i+7)-.5),0,PI*2);c.fill()}});
const SLICK=mk(new THREE.PlaneGeometry(m(520),m(560)).translate(0,m(-280),0).rotateX(-PI/2),Ms({...PO,color:0xffffff,map:slTex,roughness:.1,metalness:.2,transparent:true,depthWrite:false}),lag,[-300,.08,-380]);SLICK.renderOrder=2;SLICK.castShadow=false;SLICK.rotation.y=-.35;
const pkTex=ctex(256,256,(c,w,h)=>{c.clearRect(0,0,w,h);const g=c.createRadialGradient(w/2,h/2,10,w/2,h/2,w/2);g.addColorStop(0,'rgba(22,16,9,.82)');g.addColorStop(.7,'rgba(35,24,12,.66)');g.addColorStop(1,'rgba(35,24,12,0)');c.fillStyle=g;c.fillRect(0,0,w,h);for(let i=0;i<60;i++){c.fillStyle='rgba(90,60,30,.35)';c.beginPath();c.ellipse(hash(i+.1)*w,hash(i+.2)*h,8+hash(i+.3)*20,3+hash(i+.4)*6,hash(i)*3,0,PI*2);c.fill()}});
const PK=new THREE.Group();lag.add(PK);PK.position.set(m(120),m(.07),m(284));const pocket=mk(new THREE.PlaneGeometry(m(100),m(50)).rotateX(-PI/2),Ms({...PO,color:0xffffff,map:pkTex,roughness:.08,metalness:.2,transparent:true,depthWrite:false}),PK);pocket.renderOrder=3;pocket.castShadow=false;
const up=mk(new THREE.PlaneGeometry(m(240),m(160)).rotateX(-PI/2),Ms({...PO,color:0xffffff,map:slTex,roughness:.1,metalness:.2,transparent:true,opacity:.8,depthWrite:false}),lag,[110,.065,150]);up.renderOrder=2;up.castShadow=false;
// pagar boom terapung: lengkung U menghadap laut (kantong minyak di dalam)
const BOOMS=[];{const n=62,R0=60;for(let i=0;i<n;i++){const a=(i+.5)/n*PI,x=120+R0*Math.cos(a),z=250+R0*Math.sin(a),tx=-Math.sin(a),tz=Math.cos(a);const b=boomTube(lag,2.95,i%4===1?'hair':'cane',i%4!==1);b.position.set(m(x),m(-.02),m(z));b.rotation.y=Math.atan2(-tz,tx);BOOMS.push(b)}
 // tali penyambung antar-tabung + jangkar pelampung di ujung
 for(const sx of[-1,1])mk(new THREE.SphereGeometry(m(.5),16,12),Ms({color:0xf07a1a,roughness:.5}),lag,[120+sx*61.5,.15,250])}
// perahu pompa + selang ke kantong minyak
const SKIM=new THREE.Group();lag.add(SKIM);SKIM.position.set(m(118),0,m(236));SKIM.rotation.y=.15;
mk(box(7,1.4,2.6,.3),Ms({color:0xf2f2ee,roughness:.5}),SKIM,[0,.3,0]);mk(box(6.6,.1,2.2),Ms({color:0x8a8f94,roughness:.8}),SKIM,[0,1.0,0]);mk(cyl(.55,.55,1.3,18),Ms({color:0x2f6bb0,roughness:.5}),SKIM,[-1.6,1.7,0]);mk(box(1,.8,.8,.08),Ms({color:0xd8b020,roughness:.6}),SKIM,[.8,1.45,0]);
COL.solid(SKIM.children[0],null,'perahu');
const hoseC=new THREE.CatmullRomCurve3([Cm(.8,1.9,0),Cm(1.1,1.95,1.0),Cm(1.4,1.1,1.45),Cm(1.9,.08,2.4),Cm(1.6,.08,10),Cm(0,.08,22),Cm(-2.5,.08,36)]);const HOSE=mk(new THREE.TubeGeometry(hoseC,90,m(.07),10),Ms({color:0x1d1f22,roughness:.6}),SKIM);
// bengkel relawan di tanggul: meja, tumpukan daun tebu, karung rambut, tabung jadi
const WS=new THREE.Group();lag.add(WS);WS.position.set(m(-10),m(1.2),m(402));
function table(parent,x,z,ry=0){const t=new THREE.Group();parent.add(t);t.position.set(m(x),0,m(z));t.rotation.y=ry;mk(box(2.4,.06,1,.02),Ms({color:0x9a7a55,roughness:.8}),t,[0,.78,0]);for(const sx of[-1,1])for(const sz of[-1,1])mk(cyl(.03,.03,.75,8),DSTEEL,t,[sx*1.1,.375,sz*.42]);COL.solid(t.children[0],null,'meja');return t}
const T1=table(WS,0,0),T2=table(WS,-2.9,1.3,.2),T3=table(WS,2.9,1.9,-.15);
/*butiran: daun tebu kering padat (tumpukan)*/const leaves=dots(WS,260,new THREE.BoxGeometry(m(.7),m(.012),m(.05)),Ms({color:0xc9a45a,roughness:.9}));
leaves.set(q=>{const a=hash(q+1)*PI*2,r=Math.sqrt(hash(q+2))*1.1;const p=Cm(-.2+Math.cos(a)*r*.8,.03+(1.1-r)*.45*hash(q+3),-2.3+Math.sin(a)*r*.5);p.r=hash(q+4)*3;return p});
const caneB=boomTube(T1,2.0,'cane');caneB.position.set(0,m(.96),0);COL.item(caneB,[m(-.85),0,0],[m(.85),0,0],m(.15),'boom-tebu');
const stockB=boomTube(T3,1.6,'hair',false);stockB.position.set(m(-.2),m(.93),m(.1));COL.item(stockB,[m(-.65),0,0],[m(.65),0,0],m(.125),'boom-rambut');
/*butiran: potongan rambut padat di atas meja*/const tHair=dots(T3,160,new THREE.CylinderGeometry(m(.004),m(.004),m(.09),4),HAIRM);tHair.set(q=>{const a=hash(q+40)*PI*2,r=Math.sqrt(hash(q+41))*.28;const p=Cm(.75+Math.cos(a)*r,.82+hash(q+42)*.08,-.1+Math.sin(a)*r*.6);p.r=hash(q+43)*4;return p});
// tabung jadi ditumpuk di tanah (disusun, tidak saling tembus)
for(let i=0;i<5;i++){const b=boomTube(WS,2.95,i%2?'hair':'cane',false);b.position.set(m(5.0+(i%3)*.36),m(i>2?.42:.15),m(-.6));b.rotation.y=PI/2;if(i>2)b.position.x=m(5.0+.18+(i-3)*.36)}
// karung rambut dari salon
for(let i=0;i<3;i++){const s=new THREE.Group();WS.add(s);s.position.set(m(-5.4+i*.8),0,m(-.4));mk(box(.6,.55,.45,.12),Ms({color:0xeeeeea,roughness:.85}),s,[0,.28,0]);mk(new THREE.SphereGeometry(m(.24),14,10),HAIRM,s,[0,.52,0],null,[1,.35,.8])}
const aW=()=>{A.root.position.copy(gw(T1,0,0,-.75));A.root.rotation.y=0};
const iW=()=>{const I=C.ibu;I.root.position.copy(gw(T2,0,0,-.75));I.root.rotation.y=.2};
const oW=()=>{const O=C.orang;O.root.position.copy(gw(T3,0,0,-.75));O.root.rotation.y=-.15};
// salon di tepi jalan (eksterior) + papan tulisan
const SALON=AS.house(lag,{x:40,z:450,w:7,d:8,h:4.2,wall:'#f4c9d6'});
const signT=ctex(512,384,(c,w,h)=>{c.fillStyle='#1d2a35';c.fillRect(0,0,w,h);c.strokeStyle='#e8e2d0';c.lineWidth=10;c.strokeRect(10,10,w-20,h-20);c.fillStyle='#f6f1e4';c.textAlign='center';c.font='bold 64px sans-serif';c.fillText('POTONG',w/2,110);c.fillText('GRATIS',w/2,190);c.font='bold 38px sans-serif';c.fillStyle='#ffd24a';c.fillText('sumbangkan rambutmu',w/2,268);c.fillText('untuk laut',w/2,322)});
const SIGN=new THREE.Group();lag.add(SIGN);SIGN.position.set(m(38),m(1.2),m(444.6));SIGN.rotation.y=PI+.25;
for(const sx of[-1,1])mk(box(.06,1.3,.06),Ms({color:0x6b4f3a}),SIGN,[sx*.42,.62,.1],[-.18,0,0]);mk(box(1,.75,.04),Ms({color:0xffffff,map:signT,roughness:.6}),SIGN,[0,1.05,-.12],[-.18,PI,0]);
// tiang tukang cukur di pintu
const POLE=mk(cyl(.09,.09,.9,16),Ms({color:0xffffff,map:ctex(64,128,(c,w,h)=>{c.fillStyle='#fff';c.fillRect(0,0,w,h);for(let k=-2;k<6;k++){c.fillStyle=k%2?'#d33':'#2a5bd0';c.beginPath();c.moveTo(0,k*32);c.lineTo(w,k*32+32);c.lineTo(w,k*32+48);c.lineTo(0,k*32+16);c.fill()}}),roughness:.4}),lag,[37.2,3.1,445.6]);

/* ================= SET 2: DALAM SALON ================= */
const salon=hall(8,7,3.2,0xf6e9e2,false);
mk(box(3.2,.9,.5),Ms({color:0xffffff,roughness:.5}),salon,[0,.45,-3.2]);mk(box(2.2,1.1,.04),MET({color:0xdfeef6,roughness:.05,metalness:.9}),salon,[0,1.75,-3.46]);mk(box(2.3,1.2,.03),Ms({color:0x2b2b2b}),salon,[0,1.75,-3.48]);
const CHAIR=new THREE.Group();salon.add(CHAIR);CHAIR.position.set(0,0,m(-1.9));mk(cyl(.3,.34,.05,24),STEEL,CHAIR,[0,.03,0]);mk(cyl(.05,.05,.4,12),STEEL,CHAIR,[0,.25,0]);mk(box(.6,.12,.55,.05),Ms({color:0x1c1c1e,roughness:.5}),CHAIR,[0,.5,0]);mk(box(.56,.7,.1,.05),Ms({color:0x1c1c1e,roughness:.5}),CHAIR,[0,.9,-.26]);for(const sx of[-1,1])mk(box(.08,.08,.45,.03),Ms({color:0x1c1c1e}),CHAIR,[sx*.32,.7,0]);
COL.solid(CHAIR.children[2],null,'kursi');
/*butiran: potongan rambut padat di lantai salon*/const fHair=dots(salon,1400,new THREE.CylinderGeometry(m(.0025),m(.0025),m(.07),3),Ms({color:0xffffff,roughness:.8}));
fHair.set(q=>{const a=hash(q+60)*PI*2,r=.2+Math.pow(hash(q+61),1.6)*.75;const p=Cm(Math.cos(a)*r,.025+hash(q+62)*.01,-1.9+Math.sin(a)*r);p.r=hash(q+63)*5;p.c=new THREE.Color([0x1c120b,0x3a2516,0x5a3a20,0x14100c][q%4]);return p});
// sapu bersandar di dinding
mk(cyl(.015,.015,1.3,8),Ms({color:0x9a7a55}),salon,[3.6,.68,-2.6],[0,0,.28]);mk(box(.32,.12,.06),Ms({color:0x2a6fd0}),salon,[3.78,.08,-2.6],[0,0,.28]);
// kantong plastik berisi rambut (titik genggam di origin, kantong menggantung -Y)
const BAG=new THREE.Group();mk(new THREE.TorusGeometry(m(.05),m(.01),6,14),Ms({color:0xeeeeee}),BAG,[0,0,0]);mk(new THREE.SphereGeometry(m(.16),18,14),Ms({color:0xf6f6f2,roughness:.3,transparent:true,opacity:.45,depthWrite:false}),BAG,[0,-.2,0],null,[1,1.15,.85]);mk(new THREE.SphereGeometry(m(.13),14,10),HAIRM,BAG,[0,-.24,0],null,[1,.9,.75]);
const oS=()=>{const O=C.orang;O.root.position.set(m(-.7),0,m(-.5));O.root.rotation.y=.45};

/* ================= SET 3: MIKRO (helai rambut, minyak, air) ================= */
const micro=new THREE.Scene();micro.background=new THREE.Color(0x0e3346);micro.fog=new THREE.Fog(0x0e3346,m(6),m(22));micro.add(new THREE.HemisphereLight(0xcfeaff,0x12303e,1.6));{const l=new THREE.DirectionalLight(0xffffff,1.3);l.position.set(m(2),m(5),m(4));micro.add(l)}
const CUT=Ms({color:0x8a5a34,roughness:.4,side:THREE.DoubleSide});
const STR=[];for(let s=0;s<3;s++){const g=new THREE.Group();micro.add(g);g.position.set(0,m(-.45+s*.45),m(-.5+s*.5));g.rotation.set(0,(s-1)*.18,(s-1)*.12);for(let i=0;i<30;i++)mk(cyl(.25,.29,.3,28,true).rotateZ(PI/2),CUT,g,[-4.4+i*.29,0,0]);mk(cyl(.245,.245,8.8,28).rotateZ(PI/2),CUT,g);STR.push(g)}
const ODR=[];for(let i=0;i<16;i++){const s=STR[i%3],x=-3+((i*7)%16)*.38,a=hash(i+80)*PI*2;const d=mk(new THREE.SphereGeometry(m(.2+hash(i+81)*.08),24,16),Ms({color:0x3a220e,roughness:.08,metalness:.15}),s,[x,Math.cos(a)*.3,Math.sin(a)*.3],null,[1.2,.75,1.2]);d.lookAt(s.localToWorld(Cm(x,0,0)));ODR.push(d)}
/*butiran: tetes air laut (bukan cairan menempel) bergerak lewat sela rambut*/const water=dots(micro,40,new THREE.SphereGeometry(m(.09),12,8),Ms({color:0x9ad8ff,roughness:.05,transparent:true,opacity:.55}));
// timbangan: 1 g rambut vs ±0,8 g minyak
const BAL=new THREE.Group();BAL.position.set(m(20),0,0);micro.add(BAL);mk(box(1.6,.1,.8,.03),DSTEEL,BAL,[0,-1.2,0]);mk(cyl(.05,.05,1.5,12),STEEL,BAL,[0,-.45,0]);const BEAM=new THREE.Group();BEAM.position.set(0,m(.3),0);BAL.add(BEAM);mk(box(2.4,.05,.06),STEEL,BEAM);
const pans=[];for(const sx of[-1,1]){const p=new THREE.Group();BAL.add(p);for(let k=0;k<3;k++){const a=k*PI*2/3;mk(cyl(.006,.006,.8,4),STEEL,p,[Math.cos(a)*.2,.4,Math.sin(a)*.2],[Math.sin(a)*.25,0,-Math.cos(a)*.25])}mk(cyl(.3,.24,.05,24),STEEL,p,[0,0,0]);pans.push(p)}
/*butiran: segumpal rambut padat di piring kiri*/const tuft=dots(pans[0],120,new THREE.CylinderGeometry(m(.006),m(.006),m(.22),4),HAIRM);tuft.set(q=>{const a=hash(q+90)*PI*2,r=Math.sqrt(hash(q+91))*.2;const p=Cm(Math.cos(a)*r,.06+hash(q+92)*.12,Math.sin(a)*r);p.r=hash(q+93)*6;return p});
const blob=mk(new THREE.SphereGeometry(m(.17),24,16),Ms({color:0x2a1a0c,roughness:.08,metalness:.15}),pans[1],[0,.1,0],null,[1.1,.55,1.1]);

/* ================= SAMPUL ================= */
const cov=new THREE.Scene();cov.add(new THREE.HemisphereLight(0xffffff,0x8a94a0,1.7));{const l=new THREE.DirectionalLight(0xffffff,2.4);l.position.set(m(2),m(4),m(5));cov.add(l)}
{const b=boomTube(cov,1.6,'hair',false);b.position.set(0,m(.35),0);b.rotation.set(0,.5,0);for(let i=0;i<7;i++)mk(new THREE.SphereGeometry(m(.06+hash(i+3)*.03),18,12),Ms({color:0x24160a,roughness:.08,metalness:.15}),b,[-.6+i*.2,.12*Math.cos(i*1.7),.12*Math.sin(i*1.7)],null,[1.2,.7,1.2]);
 /*butiran: helai rambut keluar dari ujung stoking*/const ct=dots(b,40,new THREE.CylinderGeometry(m(.004),m(.004),m(.12),4),HAIRM);ct.set(q=>{const p=Cm(.82+hash(q+5)*.06,(hash(q+6)-.5)*.12,(hash(q+7)-.5)*.12);p.r=hash(q+8)*4;return p})}
function coverPose(){cam.position.copy(Cm(.6,1.9,4.8));cam.fov=34;cam.near=m(.05);cam.far=m(20);cam.updateProjectionMatrix();cam.lookAt(Cm(0,.35,0))}

/* ================= SET aktif ================= */
const SETS={lag,salon,micro};
const GR={lag:(x,z)=>z>=m(380)?m(1.2):m(-3),salon:()=>0,micro:()=>-1e9};
const CAST={ayah:A,ibu:C.ibu,orang:C.orang};
function useSet(name,who){const s=SETS[name];for(const [k,c] of Object.entries(CAST)){if(who.includes(k)){if(c.root.parent!==s)s.add(c.root)}else if(c.root.parent)c.root.parent.remove(c.root)}return s}
const aK=()=>{A.root.position.set(0,m(1.2),m(388.5));A.root.rotation.y=.46};
const headW=()=>{A.root.updateMatrixWorld(true);return A.head.localToWorld(V(0,m(.32),0))};
const gw=(g,x,y,z)=>{g.updateMatrixWorld(true);return g.localToWorld(Cm(x,y,z))};
const camA=()=>[Cm(2.3,2.75,393.4),Cm(-.2,2.15,388.2),44];
const faceCU=()=>{const h=headW(),ry=A.root.rotation.y,f=V(Math.sin(ry),0,Math.cos(ry)),r=V(Math.cos(ry),0,-Math.sin(ry));return[h.clone().addScaledVector(f,m(3.8)).addScaledVector(r,m(.3)).add(V(0,-m(.2),0)),V(h.x,h.y-m(.3),h.z),39]};
const SH=[];const S=(i,f,o)=>SH.push(Object.assign({i,f},o));
const BP=k=>BOOMS[k].position.clone();
// K1 hook: ayah di tanggul Mahébourg → tabung terapung menahan minyak
S(0,0,{set:'lag',who:['ayah'],cam:(u)=>{aK();A.act('point',u+1,'happy');A.gaze=Cm(60,0,300);const [p,t,f]=camA();return[p.clone().lerp(t,.1*e3(cl(u/2,0,1))),t,f]}});
S(0,.5,{set:'lag',who:[],cam:(u)=>[Cm(127-u*.4,3.4,293),Cm(120,0,309),40],fx:(u)=>{FX.label('Tabung rambut',BOOMS[29].position.clone().add(Cm(0,.2,0)),u-.3,150,-110)}});
// K2 Wakashio kandas di terumbu
S(1,0,{set:'lag',who:[],cam:(u)=>[Cm(60-u*4,150,-40),Cm(-320,10,-420),44],fx:(u)=>{FX.label('MV Wakashio',gw(SHIPW,-130,50,0),u-.4,150,-110);FX.label('Terumbu karang',Cm(-120,0,-352),u-1.8,-150,-110)}});
// K3 bocor: minyak menyebar ke laguna
S(2,0,{set:'lag',who:[],slick:1,cam:(u)=>[Cm(-60,260,120),Cm(-260,0,-260),44],fx:(u)=>{FX.label('Minyak',Cm(-250,0,-200),u-1.4,150,-110)}});
// K4 relawan bikin penghalang di tanggul
S(3,0,{set:'lag',who:['ayah','ibu','orang'],noKY:1,cam:(u)=>[gw(WS,6.2-u*.2,3.0,5.4),gw(WS,-1.2,.8,.4),46],work:1});
// K5 daun tebu dalam jaring + botol pelampung
S(4,0,{set:'lag',who:['ayah','ibu','orang'],fill:1,cam:(u)=>[gw(T1,1.2,1.75,2.3),gw(T1,0,.98,-.1),40],work:1,fx:(u)=>{FX.label('Daun tebu',gw(caneB,-.5,.1,0),u-.4,-150,-110);FX.label('Botol pelampung',gw(caneB,.66,.2,0),u-2.0,150,-110)}});
// K6 penata rambut mengumpulkan rambut di salon
S(5,0,{set:'salon',who:['orang'],cam:(u)=>[Cm(1.5,1.55,2.2-u*.1),Cm(-.4,.85,-1.1),42],fx:(u)=>{FX.label('Potongan rambut',Cm(.5,.03,-1.4),u-.4,150,-110)}});
// K7 papan "potong gratis" di depan salon
S(6,0,{set:'lag',who:[],cam:(u)=>[gw(SIGN,-.9-u*.05,1.6,-3.6),gw(SIGN,.1,1.1,0),40]});
// K8 rambut dijejalkan ke stoking nilon
S(7,0,{set:'lag',who:['ayah','ibu','orang'],stuff:1,work:1,cam:(u)=>[gw(T3,1.9,1.6,1.3),gw(T3,-.15,.95,0),42],fx:(u)=>{FX.label('Stoking nilon',gw(stockB,-.4,.15,0),u-.4,-150,-110)}});
// K9 kenapa rambut? → helai bersisik
S(8,0,{set:'lag',who:['ayah'],cam:(u)=>{aK();A.act('think',u,'think');A.gaze=null;return camA()}});
S(8,.4,{set:'micro',who:[],cam:(u)=>[Cm(.6,.9,4.4-u*.2),Cm(0,0,0),42],fx:(u)=>{FX.label('Sisik rambut',STR[1].localToWorld(Cm(.8,.3,0)),u-.3,150,-110)}});
// K10 minyak menempel, air lewat
S(9,0,{set:'micro',who:[],oil:1,cam:(u)=>[Cm(-.6,.7,3.6),Cm(0,0,0),42],fx:(u)=>{FX.label('Minyak',ODR[4].getWorldPosition(V(0,0,0)),u-.4,150,-110);FX.label('Air laut',Cm(-1.5,.9,.6),u-1.4,-150,-110)}});
// K11 timbangan 1 g : ±0,8 g
S(10,0,{set:'micro',who:[],bal:1,cam:(u)=>[Cm(20,.1,6.6),Cm(20,-.35,0),40],fx:(u)=>{FX.label('1 g rambut',pans[0].localToWorld(Cm(0,.3,0)),u-.4,-150,-110);FX.label('±0,8 g minyak',pans[1].localToWorld(Cm(0,.25,0)),u-1.6,150,-110)}});
// K12 pagar terapung berkilo-kilometer
S(11,0,{set:'lag',who:[],cam:(u)=>[Cm(44+u*3,7,258),Cm(112,0,306),42]});
// K13 tapi nggak nyedot semua → minyak masih tertahan di depan tabung
S(12,0,{set:'lag',who:[],cam:(u)=>[Cm(113+u*.4,2.6,296),Cm(119,0,309.5),38]});
// K14 menggiring minyak, pantai & bakau aman
S(13,0,{set:'lag',who:[],cam:(u)=>[Cm(176-u*3,38,214),Cm(118,0,300),44],fx:(u)=>{FX.label('Hutan bakau',Cm(170,4,355),u-.6,150,-110);FX.label('Kantong minyak',Cm(120,0,282),u-1.8,-150,-110)}});
// K15 disedot pakai selang
S(14,0,{set:'lag',who:[],suck:1,cam:(u)=>[gw(SKIM,-3,6.5,-9),gw(SKIM,-.5,0,20),44],fx:(u)=>{FX.label('Selang',gw(SKIM,1.6,.1,10),u-.3,150,-110)}});
// K16 SELAMAT
// K17 CTA

/* ================= render(t) ================= */
SH.forEach(s=>{s.t0=s.f?ST[s.i]+s.f*DUR[s.i]:(s.i===0?0:ST[s.i])});SH.forEach((s,k)=>{s.t1=k<SH.length-1?SH[k+1].t0:TOTAL});
const lineAt=t=>{for(let i=N-1;i>=0;i--)if(t>=ST[i]-.03)return i;return 0};
const nsh=v=>v<0?v:v+.36;
const FOVK=.72;/* 16:9: fov potret dipersempit supaya subjek tetap besar */
function render(t){t=cl(t,0,TOTAL-1e-3);
 let k=SH.findIndex(s=>t>=s.t0&&t<s.t1);if(k<0)k=SH.length-1;const sh=SH[k],u=t-sh.t0,T=sh.t1-sh.t0;
 const sc=useSet(sh.set,sh.who);A.gaze=null;
 // relawan bekerja di meja
 if(sh.work){aW();A.act('work',u+3,'normal');iW();C.ibu.act('work',u+1,'normal');oW();C.orang.act('work',u+2,'normal')}
 if(sh.set==='salon'){oS();C.orang.gaze=Cm(1.5,1.55,2.1);C.orang.act('show',u+1.7,'normal');C.orang.hold(1,BAG);C.orang.aim(1,V(0,-1,0),V(0,-1,0))}else C.orang.hold(1,null);
 // minyak menyebar (K3), kantong minyak menyusut saat disedot (K15)
 SLICK.scale.set(1,1,sh.slick?.35+.65*e3(cl(u/4,0,1)):1);SLICK.visible=sh.i>=2;up.visible=sh.i>=2;
 {const s_=sh.suck?1-.55*e3(cl((u-.3)/1.8,0,1)):1;PK.scale.set(s_,1,s_)}
 // tabung bergoyang pelan di air
 BOOMS.forEach((b,i)=>{b.position.y=m(-.02+.03*Math.sin(t*1.3+i*.6));b.rotation.x=.04*Math.sin(t*1.1+i)});
 // isi tabung (daun tebu / rambut) bertambah saat dikerjakan
 caneB.userData.core.scale.set(sh.fill?.35+.65*e3(cl(u/3.2,0,1)):1,1,1);stockB.userData.core.scale.set(sh.stuff?.3+.7*e3(cl(u/2.6,0,1)):1,1,1);
 // mikro: minyak menempel (muncul), tetes air lewat
 ODR.forEach((d,i)=>{const g_=sh.oil?e3(cl((u-.2-i*.08)/.9,0,1)):(sh.set==='micro'&&!sh.bal&&sh.i>8?1:0);d.scale.set(1.2*g_+1e-4,.75*g_+1e-4,1.2*g_+1e-4)});
 water.im.visible=!!sh.oil;if(sh.oil)water.set(q=>{const ph=(t*.35+hash(q+100))%1;const p=Cm(3-ph*6,-.7+((q*5)%8)*.2+.1*Math.sin(t+q),-.25+((q*3)%5)*.25);return p});
 BEAM.rotation.z=sh.bal?.06*e3(cl((u-.4)/1.2,0,1))*(1-0)+.02*Math.sin(t*2)*cl(1-u/2,0,1):0;pans.forEach((p,i)=>{const sx=i?1:-1;BEAM.updateMatrixWorld(true);const e=BEAM.localToWorld(Cm(sx*1.1,0,0));p.position.copy(BAL.worldToLocal(e.clone())).add(Cm(0,-.82,0))});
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
