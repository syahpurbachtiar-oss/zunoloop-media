/* ================= SET lab Bio Farma ================= */
const TOPY=.925;
function ruang(w,d,h,col){const s=new THREE.Scene();const wl=mk(box(w,h,d),rm('plaster',{color:col,roughness:.72,side:THREE.BackSide,k:[0,0,.25,0]}),s,[0,h/2,0]);wl.castShadow=false;
 mk(new THREE.PlaneGeometry(m(w),m(d)).rotateX(-PI/2),rm('tile',{color:0xb9bfbf,roughness:.35,k:[.6,0,0,0]}),s,[0,.004,0]).castShadow=false;
 for(const [ww,dd,x,z] of[[w,.03,0,-d/2+.015],[.03,d,-w/2+.015,0],[.03,d,w/2-.015,0]])mk(box(ww,.10,dd),rm('plastic',{color:0x59636a,roughness:.5}),s,[x,.05,z]);return s}
/* pemandangan luar jendela: foto langit pagi asli (peta HDRI), bukan gambar */
const LUAR=(x,y,w,h)=>{const t=E_PAGI.userData.eq.clone();t.mapping=THREE.UVMapping;t.wrapS=THREE.RepeatWrapping;t.repeat.set(w,h);t.offset.set(x,y);t.needsUpdate=true;return new THREE.MeshBasicMaterial({map:t,color:new THREE.Color(5,5,5.2)})};
const lab=ruang(7.4,6.4,2.9,0xdfe5e4);
const LAMP=new THREE.MeshBasicMaterial({color:new THREE.Color(5.5,5.7,6)});
{for(const x of[-2.2,0,2.2])for(const z of[-1.7,.6]){const o=mk(box(1.2,.02,.30),LAMP,lab,[x,2.885,z]);o.castShadow=o.receiveShadow=false;mk(box(1.26,.035,.36),rm('plastic',{color:0xe8ecec,roughness:.5}),lab,[x,2.892,z])}
RL.look(lab,{env:E_HALL,envI:.50,sun:[-2.4,3.0,1.5],sunCol:0xffedd4,sunI:3.4,sky:0xdfe8f2,shadow:{r:1.7,at:[0,.95,0],size:2048,soft:3.4,dist:8},refl:{y:TOPY+.0005},exp:1.0,bloom:.42,thr:1.5,ao:1,aoR:.12,sat:1.05,vig:.20,dof:.85,focus:.6})}
function bench(p,x,z,w,d){const g=grp(p,x,0,z);const top=mk(box(w,.04,d,.006),z===0?rm('polish',{color:0x23282c,roughness:.30,k:[.62,0,0,0]}):rm('polish',{color:0x23282c,roughness:.34,k:[0,0,0,0]}),g,[0,TOPY-.02,0]);if(z===0)lab.userData.real.refl.hide=[top];mk(box(w-.08,.77,d-.1,.006),WHT,g,[0,.505,-.02]);const n=Math.round(w/.6);
 for(let i=0;i<n;i++){const W0=(w-.1)/n,xx=-w/2+.05+(i+.5)*W0;mk(box(W0-.012,.17,.02,.004),Ms({color:0xdfe6e9,roughness:.5}),g,[xx,.79,d/2-.064]);mk(box(W0-.012,.55,.02,.004),Ms({color:0xdfe6e9,roughness:.5}),g,[xx,.415,d/2-.064]);for(const y of[.79,.65])mk(box(.13,.012,.018,.005),ALU,g,[xx,y,d/2-.046])}
 mk(box(w-.12,.1,d-.2),DGREY,g,[0,.07,-.03]);COL.solid(top,null,'meja lab');return g}
bench(lab,0,0,2.8,.78);bench(lab,0,-2.86,7.0,.6);
{const w=grp(lab,-1.05,1.78,-3.16);mk(new THREE.PlaneGeometry(m(1.5),m(1.0)),LUAR(.30,.44,.16,.20),w,[0,0,.01]).castShadow=false;
 for(const x of[-.76,0,.76])mk(box(.05,1.08,.06,.006),WHT,w,[x,0,.04]);for(const y of[-.52,.52])mk(box(1.57,.05,.06,.006),WHT,w,[0,y,.04]);
 const sh=grp(lab,.95,1.48,-3.02);for(let r=0;r<3;r++){mk(box(1.9,.025,.26,.004),Ms({color:0xcfd8dc,roughness:.5}),sh,[0,r*.36,0]);
  for(let i=0;i<15;i++){if(hash(i*3+r*7)<.2)continue;const c=[0x7a4a22,0xe9eef0,0x9cc4d8,0xf2f2ee][Math.floor(hash(i+r*9)*4)],h=.13+hash(i+r)*.1;mk(cyl(.034,.034,h,24),Ms({color:c,roughness:.3}),sh,[-.87+i*.124,r*.36+.0135+h/2,0]);mk(cyl(.02,.02,.03,18),i%2?BLUE:BLK,sh,[-.87+i*.124,r*.36+.0135+h+.015,0])}}
 for(const s of[-1,1])mk(box(.025,1.12,.26,.004),Ms({color:0xcfd8dc,roughness:.5}),sh,[s*.962,.47,0]);
 {const by=TOPY,AMB=rm('liquid',{color:0x5a2408,roughness:.10,sss:0xff8020}),CAP=rm('plastic',{color:0x20262a,roughness:.5}),KC=GLASS();
  for(let i=0;i<9;i++){const x=-2.75+i*.115+(i>4?.05:0),h=.13+.05*hash(i+3),r=.036+.008*hash(i),z=-2.98+.10*hash(i+.4);lathe([[0,0],[r,0],[r,h*.62],[r*.42,h*.82],[r*.42,h],[0,h]],i%3===2?rm('plastic',{color:0xe9ecea,roughness:.4}):AMB,lab,[x,by,z]);mk(cyl(r*.52,r*.52,.026,20),CAP,lab,[x,by+h+.012,z]);mk(new THREE.CylinderGeometry(m(r*1.01),m(r*1.01),m(h*.36),24,1,true,-.9,1.8),rm('cloth',{color:0xf1efe6,roughness:.9,k:[2600,0,.3,0]}),lab,[x,by+h*.32,z])}
  for(const [x,c,k] of[[-1.45,0x2f7fb0,1],[-1.28,0xc98a2a,.85],[1.45,0x3a9a6a,1],[1.63,0x9a3a3a,.8]]){const g=grp(lab,x,by,-2.93);g.scale.setScalar(k);lathe([[0,0],[.060,0],[.062,.006],[.020,.115],[.020,.150],[.024,.153]],KC,g).renderOrder=6;lathe([[0,.003],[.057,.003],[.041,.055],[0,.055]],rm('liquid',{color:c,roughness:.08}),g)}
  {const g=grp(lab,-.55,by,-2.90),W=rm('plastic',{color:0xdadfdd,roughness:.4}),D=rm('plastic',{color:0x1c2023,roughness:.45});mk(box(.16,.030,.22,.010),W,g,[0,.015,0]);mk(box(.055,.26,.055,.012),W,g,[0,.16,-.075]);mk(box(.055,.050,.17,.012),W,g,[0,.285,-.01]);mk(box(.13,.012,.13,.003),D,g,[0,.135,.02]);mk(cyl(.030,.030,.022,24),D,g,[0,.262,.05]);for(let i=0;i<3;i++){const a=i*2.1;mk(cyl(.009,.011,.050,16),rm('metal',{color:0xbfc5c8,roughness:.3,metalness:.9}),g,[Math.cos(a)*.016,.225,.05+Math.sin(a)*.016])}mk(cyl(.014,.014,.10,18),D,g,[0,.345,-.02],[-.75,0,0])}
  {const g=grp(lab,.55,by,-2.95);mk(box(.50,.31,.022,.006),rm('plastic',{color:0x15181a,roughness:.4}),g,[0,.30,0]);mk(box(.05,.14,.03,.004),rm('plastic',{color:0x15181a,roughness:.4}),g,[0,.09,-.02]);mk(box(.20,.012,.14,.004),rm('plastic',{color:0x15181a,roughness:.4}),g,[0,.006,0]);mk(new THREE.PlaneGeometry(m(.476),m(.284)),new THREE.MeshBasicMaterial({map:ctex(512,300,(c,w,h)=>{c.fillStyle='#0c2430';c.fillRect(0,0,w,h);c.strokeStyle='#2b5566';c.lineWidth=2;for(let i=1;i<8;i++){c.beginPath();c.moveTo(0,i*h/8);c.lineTo(w,i*h/8);c.stroke()}c.strokeStyle='#ffc857';c.lineWidth=5;c.beginPath();for(let x=0;x<w;x+=4){const y=h*.85-h*.62*Math.exp(-Math.pow((x-w*.42)/38,2))-h*.35*Math.exp(-Math.pow((x-w*.68)/26,2));x?c.lineTo(x,y):c.moveTo(x,y)}c.stroke()}),color:new THREE.Color(1.6,1.6,1.6)}),g,[0,.30,.0125]).castShadow=false}
  {const g=grp(lab,2.6,0,-2.75);mk(box(.80,1.95,.70,.02),rm('metal',{color:0xb9c0c3,roughness:.34,metalness:.85,k:[5,0,0,0]}),g,[0,.98,0]);mk(box(.03,.60,.045,.01),rm('metal',{color:0x8a9195,roughness:.3,metalness:.9}),g,[-.33,1.25,.37])}}}
/* --- pemerahan bisa: ular digenggam di atas gelas bertutup lateks --- */
const PRH=grp(lab,0,TOPY,-.02);let PDROP;
{const gl=lathe([[0,0],[.042,0],[.045,.004],[.045,.085],[.0435,.085],[.0435,.006],[0,.004]],GLASS({opacity:.26}),PRH);gl.renderOrder=6;gl.castShadow=false;
 const mem=mk(cyl(.0455,.0455,.004,40),rm('organic',{color:0xd9c7a8,roughness:.6,k:[60,.3,.0006,0]}),PRH,[0,.087,0]);mk(new THREE.TorusGeometry(m(.0462),m(.0035),10,40).rotateX(PI/2),Ms({color:0xc9ccce,roughness:.5}),PRH,[0,.087,0]);
 mk(cyl(.0425,.0425,.012,36),Ms({color:0xd6b24e,roughness:.35,transparent:true,opacity:.85}),PRH,[0,.008,0]).castShadow=false;
 PDROP=dots(PRH,7,new THREE.SphereGeometry(m(.0035),12,10),rm('liquid',{color:0xe0b23f,roughness:.08}))/*butiran: tetes bisa ular*/}
/* --- vial serbuk bisa + suntikan --- */
const PWD=grp(lab,0,TOPY,.12);const DOSIS=[];let SBK;
{const v=vial(PWD,-.02,0,.02,0);SBK=v;v.scale.setScalar(1.7);mk(cyl(.0175,.0175,.012,32),rm('organic',{color:0xe6cf8e,roughness:.95,k:[240,.0,.0012,0]}),PWD,[-.02,.0045,.02]);SBK.userData.s=PWD.children[PWD.children.length-1];
 for(let i=0;i<3;i++){const s=buatSuntik([.014,.034,.066][i]);PWD.add(s);s.position.copy(Cm(.012,.0205,-.075+i*.062));s.rotation.y=PI+.10;s.userData.n=i;DOSIS.push(s)}}
/* --- sentrifus: rumah baja, tutup kaca, rotor miring --- */
const CEN=grp(lab,0,TOPY,.04);let ROT,CLID;
{lathe([[0,0],[.19,0],[.20,.012],[.20,.16],[.185,.175],[.0,.175]],Ms({color:0xdfe5e8,roughness:.45}),CEN);
 lathe([[.0,.175],[.185,.175],[.19,.185],[.19,.215],[0,.215]],Ms({color:0xc8d0d4,roughness:.5}),CEN);
 mk(box(.11,.05,.012,.004),BLK,CEN,[.0,.09,.198]);mk(cyl(.009,.009,.01,18).rotateX(PI/2),Ms({color:0x3bbf5e,roughness:.3,emissive:0x1f8f3e,emissiveIntensity:.7}),CEN,[-.04,.09,.206]);
 const bowl=lathe([[0,.185],[.16,.19],[.165,.30],[.158,.30],[.153,.195],[0,.19]],MET({color:0xb9c2c8,roughness:.3,metalness:.6,side:THREE.DoubleSide}),CEN);
 ROT=grp(CEN,0,.205,0);mk(cyl(.028,.034,.055,28),ALU,ROT,[0,.028,0]);
 for(let i=0;i<8;i++){const a=i/8*PI*2,r=.098;const h=grp(ROT,Math.cos(a)*r,.055,Math.sin(a)*r);h.rotation.set(0,-a,-.42);const t=lathe([[0,0],[.0135,0],[.0145,.004],[.0145,.082],[.013,.082],[.013,.005],[0,.003]],GLASS({opacity:.3}),h,[0,-.04,0]);t.renderOrder=6;t.castShadow=false;
  mk(cyl(.0128,.0128,.07,22),i%2?BLOOD:BLOOD,h,[0,-.004,0]);h.userData.k=i}
 CLID=grp(CEN,0,.215,-.21);const ld=mk(cyl(.205,.205,.016,48),Ms({color:0xd4dade,roughness:.4}),CLID,[0,.006,.21]);const gls=mk(cyl(.15,.15,.004,40),GLASS({opacity:.3}),CLID,[0,.016,.21]);gls.renderOrder=6;gls.castShadow=false;mk(box(.09,.026,.03,.008),DGREY,CLID,[0,.018,.405]);
 COL.solid(CEN,{t:'cyl',r:m(.21),y0:0,y1:m(.235)},'sentrifus')}
/* --- tabung hasil: plasma di atas, sel darah merah di bawah --- */
const TBS=grp(lab,0,TOPY,.14);const TBR=[];
{mk(box(.30,.055,.10,.012),Ms({color:0xe4e9eb,roughness:.5}),TBS,[0,.0275,0]);
 for(let i=0;i<5;i++){const x=(i-2)*.056,g=grp(TBS,x,.05,0);const t=lathe([[0,0],[.0145,0],[.0155,.004],[.0155,.105],[.014,.105],[.014,.005],[0,.003]],GLASS({opacity:.28}),g);t.renderOrder=6;t.castShadow=false;
  const pl=mk(cyl(.0131,.0131,.058,24),PLASMA,g,[0,.0665,0]);pl.castShadow=false;const rb=mk(cyl(.0131,.0131,.034,24),BLOOD,g,[0,.0205,0]);const bf=mk(cyl(.0131,.0131,.004,24),Ms({color:0xe8e3d2,roughness:.5}),g,[0,.0395,0]);
  mk(cyl(.011,.011,.012,20),i%2?BLUE:Ms({color:0xd8862a,roughness:.5}),g,[0,.111,0]);g.userData={pl,rb,bf};TBR.push(g)}}
/* --- enam botol plasma 1 liter --- */
const SIX=grp(lab,0,TOPY,.10);const SIXB=[];
{for(let i=0;i<6;i++){const x=(i%3-1)*.145,z=i<3?-.085:.085,g=grp(SIX,x,0,z);
  const gl=lathe([[0,0],[.052,0],[.056,.005],[.056,.145],[.044,.172],[.025,.196],[.025,.216],[.023,.216],[.023,.194],[.042,.17],[.052,.144],[.052,.006],[0,.004]],GLASS({opacity:.24}),g);gl.renderOrder=6;gl.castShadow=false;
  mk(cyl(.0515,.0515,.138,40),PLASMA,g,[0,.0735,0]).castShadow=false;lathe([[0,.142],[.0505,.142],[.040,.168],[.0235,.19],[0,.19]],PLASMA,g);
  mk(cyl(.028,.028,.018,28),BLUE,g,[0,.222,0]);mk(box(.058,.03,.002,.001),Ms({color:0xf4f4ee,roughness:.9}),g,[0,.075,.0565]);SIXB.push(g)}}
/* --- gelas kimia: enzim + garam → endapan --- */
const PPT=grp(lab,0,TOPY,.10);let PBAR,GRM,GGR,GPL;
{mk(box(.17,.05,.19,.012),WHT,PPT,[0,.0255,0]);mk(cyl(.068,.068,.004,48),DGREY,PPT,[0,.0525,-.005]);for(const s of[-1,1])mk(cyl(.011,.012,.012,24).rotateX(PI/2),DGREY,PPT,[s*.045,.026,.099]);
 const g=lathe([[0,0],[.052,0],[.056,.005],[.056,.15],[.0595,.154],[.0575,.156],[.0535,.15],[.0535,.007],[0,.005]],GLASS({opacity:.24}),PPT,[0,.055,-.005]);g.renderOrder=7;g.castShadow=false;
 GPL=Ms({color:0xe8c766,roughness:.2,transparent:true,opacity:.6,depthWrite:false});const lq=mk(cyl(.0528,.0528,.10,48),GPL,PPT,[0,.055+.0565,-.005]);lq.renderOrder=5;lq.castShadow=false;
 PBAR=mk(new THREE.CapsuleGeometry(m(.0045),m(.028),8,16).rotateZ(PI/2),WHT,PPT,[0,.0665,-.005]);
 mk(cyl(.006,.006,.40,16),STEEL,PPT,[-.105,.20,-.05]);mk(box(.06,.012,.10,.004),DGREY,PPT,[-.105,.006,-.03]);mk(box(.10,.009,.009,.002),STEEL,PPT,[-.055,.31,-.03]);mk(new THREE.TorusGeometry(m(.027),m(.0035),10,40).rotateX(PI/2),STEEL,PPT,[0,.31,-.005]);
 lathe([[.006,.245],[.006,.285],[.024,.305],[.045,.345],[.0465,.345],[.026,.303],[.0085,.284],[.0085,.245]],Ms({color:0xe9eef0,roughness:.35,side:THREE.DoubleSide}),PPT,[0,0,-.005]);
 const s=pile(.036,.012,7,Ms({color:0xffffff,roughness:.5}));s.position.copy(Cm(0,.328,-.005));PPT.add(s);
 GRM=dots(PPT,90,box(.0022,.0022,.0022,.0004),Ms({color:0xffffff,roughness:.2}));/*butiran: kristal garam jatuh*/
 GGR=dots(PPT,190,(()=>{const g=new THREE.IcosahedronGeometry(m(.0062),2),p=g.attributes.position;for(let i=0;i<p.count;i++){const k=1+.45*(vno(p.getX(i)/m(.004)+7,p.getY(i)/m(.004)+p.getZ(i)/m(.005)+7)-.5);p.setXYZ(i,p.getX(i)*k,p.getY(i)*k,p.getZ(i)*k)}g.computeVertexNormals();return g})(),rm('organic',{color:0xf3ead2,roughness:.7,k:[300,.4,.0006,0]}))/*butiran: gumpalan protein*/}
function pile(r,h,sd,mat){const N_=26,M_=56,P_=[],I=[];for(let i=0;i<=N_;i++)for(let j=0;j<=M_;j++){const k=i/N_,a=j/M_*PI*2,x=Math.cos(a)*r*k*(1+.08*Math.sin(a*3+sd)),z=Math.sin(a)*r*k*(1+.08*Math.sin(a*3+sd)),n=vno(x/r*4+sd*5+9,z/r*4+9)*.6+vno(x/r*11+sd+20,z/r*11+20)*.4;P_.push(m(x),m(h*Math.pow(1-k*k,.9)*(.72+.5*n)),m(z));if(i<N_&&j<M_){const q=i*(M_+1)+j;I.push(q,q+1,q+M_+1,q+1,q+M_+2,q+M_+1)}}
 const b=new THREE.BufferGeometry();b.setAttribute('position',new THREE.Float32BufferAttribute(P_,3));b.setIndex(I);b.computeVertexNormals();const o=new THREE.Mesh(b,mat||Ms({color:0xfaf8f0,roughness:.95,side:THREE.DoubleSide}));o.castShadow=o.receiveShadow=true;return o}
/* --- pengisian vial: saringan + jarum isi + baki vial --- */
const FIL=grp(lab,0,TOPY,.10);const FV=[];let FDROP;
{mk(box(.52,.014,.26,.004),ALU,FIL,[0,.007,0]);
 mk(cyl(.008,.008,.42,16),STEEL,FIL,[-.21,.22,-.06]);mk(box(.07,.014,.09,.004),DGREY,FIL,[-.21,.02,-.045]);
 const cap=grp(FIL,-.135,.30,0);mk(cyl(.034,.034,.085,34),Ms({color:0xe9eef0,roughness:.45}),cap);mk(cyl(.038,.038,.012,34),BLUE,cap,[0,.048,0]);mk(cyl(.012,.014,.03,20),WHT,cap,[0,-.055,0]);mk(box(.08,.012,.012,.003),DGREY,FIL,[-.175,.30,-.03]);
 const P_=[[-.135,.235,0],[-.135,.20,.01],[-.09,.185,.02],[-.02,.20,.02],[.02,.185,.012],[.02,.135,0]];tube(P_,.0055,HOSE,FIL,60).renderOrder=6;
 const q=new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(P_.map(p=>Cm(...p))),60,m(.0034),10,false),LQ.mat({color:0xf0dca0,opacity:.97,speed:1.4,rep:[1,7]}));FIL.add(q);
 mk(cyl(.004,.006,.03,14),ALU,FIL,[.02,.118,0]);
 for(let i=0;i<7;i++){const v=vial(FIL,-.06+i*.045,.014,.07,i<3?1:0);if(i>1)v.children.slice(-3).forEach(o=>o.visible=false);FV.push(v)}
 mk(box(.34,.012,.075,.003),Ms({color:0xcfd8dc,roughness:.5}),FIL,[.075,.014,.07]);
 FDROP=dots(FIL,16,new THREE.SphereGeometry(m(.0032),12,10),rm('liquid',{color:0xeacb74,roughness:.08}))/*butiran: tetes serum jatuh*/}
/* --- dus vial jadi --- */
const BOX=grp(lab,0,TOPY,.12);
{mk(box(.22,.075,.14,.004),Ms({color:0xf0f2f0,roughness:.75}),BOX,[0,.0375,0]);mk(box(.21,.002,.13),Ms({color:0x2f6fc0,roughness:.6}),BOX,[0,.0755,0]).castShadow=false;
 for(let i=0;i<8;i++){const v=vial(BOX,-.075+(i%4)*.05,.075,i<4?-.03:.03,.6);v.scale.setScalar(1)}}

