
/* ================= pdam-lantai-30: air bersih Pakuwon Amor Residences Bekasi, 31 lantai 143 m (skala nyata, meter) ================= */
const gw=(g,x,y,z)=>{g.updateMatrixWorld(true);return g.localToWorld(Cm(x,y,z))};
const STEEL=Ms({color:0xc9ced3,metalness:.6,roughness:.35}),DSTEEL=Ms({color:0x4d545b,metalness:.6,roughness:.45}),BLK=Ms({color:0x202326,roughness:.7}),
 WHT=Ms({color:0xf4f4f1,roughness:.6}),CONC=Ms({color:0xb9b5ad,roughness:.9}),PIPEM=Ms({color:0x2f6fb8,metalness:.3,roughness:.45}),PIPEG=Ms({color:0x3aa35a,metalness:.3,roughness:.45}),
 PIPEO=Ms({color:0xe08a2a,metalness:.3,roughness:.45}),MOTM=Ms({color:0x2c5aa0,metalness:.4,roughness:.4}),WATM=Ms({color:0x5fb0e0,roughness:.08,metalness:.1,transparent:true,opacity:.6,depthWrite:false});
const DRM=Ms({...PO,color:0x9fe0ff,emissive:0x3aa8ff,emissiveIntensity:1.3});
const tube=(par,pts,r,mat)=>{for(let i=0;i<pts.length-1;i++){const a=Cm(...pts[i]),b=Cm(...pts[i+1]),d=b.clone().sub(a);const L=d.length();const c=mk(new THREE.CylinderGeometry(m(r),m(r),L,12),mat,par);c.position.copy(a).add(b).multiplyScalar(.5);c.quaternion.setFromUnitVectors(V(0,1,0),d.normalize());c.castShadow=false}};
const path=(pts)=>{const P=pts.map(p=>Cm(...p));const L=[0];for(let i=1;i<P.length;i++)L.push(L[i-1]+P[i].distanceTo(P[i-1]));return{P,L,at(f){f=cl(f,0,1);const d=f*L[L.length-1];let i=1;while(i<L.length-1&&L[i]<d)i++;return P[i-1].clone().lerp(P[i],(d-L[i-1])/Math.max(L[i]-L[i-1],1e-9))}}};
function drops(par,n,r){const a=[];for(let i=0;i<n;i++){const s=mk(new THREE.SphereGeometry(m(r),8,6),DRM,par);s.castShadow=false;s.visible=false;a.push(s)}return a}
function flow(arr,pth,t,sp,on,rev){arr.forEach((s,i)=>{s.visible=on;if(!on)return;let f=((i/arr.length)+t*sp)%1;if(rev)f=1-f;s.position.copy(par2loc(s.parent,pth.at(f)))})}
const par2loc=(p,v)=>v;// path dibuat di koordinat lokal induk yang sama
/* ---------- kanvas manometer ---------- */
function gauge(par,pos,r){const C_=document.createElement('canvas');C_.width=C_.height=256;const X=C_.getContext('2d');const T=new THREE.CanvasTexture(C_);T.colorSpace=THREE.SRGBColorSpace;
 const g=new THREE.Group();par.add(g);g.position.set(...pos.map(m));mk(cyl(r+.01,r+.01,.03,24),STEEL,g,[0,0,0],[PI/2,0,0]);mk(new THREE.CircleGeometry(m(r),32),Ms({map:T,roughness:.4}),g,[0,0,.016]);
 g.userData.draw=(v,mx)=>{X.fillStyle='#f7f7f2';X.fillRect(0,0,256,256);X.strokeStyle='#222';X.lineWidth=4;X.beginPath();X.arc(128,128,118,0,7);X.stroke();X.fillStyle='#222';X.font='bold 22px sans-serif';X.textAlign='center';
  for(let k=0;k<=5;k++){const a=PI*.75+k/5*PI*1.5;X.fillText(String(Math.round(k*mx/5)),128+88*Math.cos(a),136+88*Math.sin(a))}X.font='16px sans-serif';X.fillText('kg/cm²',128,190);
  const a=PI*.75+cl(v/mx,0,1)*PI*1.5;X.strokeStyle='#c8102e';X.lineWidth=6;X.beginPath();X.moveTo(128,128);X.lineTo(128+80*Math.cos(a),128+80*Math.sin(a));X.stroke();T.needsUpdate=true};return g}

/* =================== SET KOTA (menara 31 lantai, potongan) =================== */
const kota=outdoor('#9cc9ee','#e8f3fb',300,2500);AS.sun(kota,[-160,220,160],180,2.4);AS.ground(kota,3000,'grass');AS.road(kota,-200,30,200,30,12);
AS.houseRow(kota,{x0:-120,z:70,n:24,w:9,d:9,palette:['#f1d9a8','#e9c98a','#c9d7a5','#efe2c4','#d98a5f']});for(let i=0;i<10;i++)AS.tree(kota,-90+i*20,48,1.2);
const NF=31,FLH=4.5,TW=32,TD=22,TOPY=NF*FLH;
const TWR=new THREE.Group();kota.add(TWR);
const FAC=ctex(256,512,(c,w,h)=>{c.fillStyle='#ece3d3';c.fillRect(0,0,w,h);for(let y=0;y<16;y++)for(let x=0;x<8;x++){c.fillStyle=(x+y)%5?'#6f8fa8':'#89a9c2';c.fillRect(6+x*31,6+y*32,22,20)}});
FAC.wrapS=FAC.wrapT=THREE.RepeatWrapping;FAC.repeat.set(4,NF/16*2);
const FACM=Ms({map:FAC,roughness:.6});const SIDEM=Ms({color:0xe6dccb,roughness:.7});
const FRONT=mk(box(TW,TOPY,.3),FACM,TWR,[0,TOPY/2,TD/2]);const BACKW=mk(box(TW,TOPY,.3),SIDEM,TWR,[0,TOPY/2,-TD/2]);
const RIGHT=mk(box(.3,TOPY,TD),FACM,TWR,[TW/2,TOPY/2,0]);mk(box(.3,TOPY,TD),SIDEM,TWR,[-TW/2,TOPY/2,0]);
for(let i=0;i<=NF;i++){mk(box(TW,.3,TD),Ms({color:i===NF?0xbdb7aa:0xd8d2c6,roughness:.85}),TWR,[0,i*FLH+.15,0]);if(i<NF)for(const x of[-8,0])mk(box(.25,FLH-.3,TD-1),Ms({color:0xefe9dd,roughness:.8}),TWR,[x,i*FLH+FLH/2+.15,-.5])}
const CUT=[FRONT,RIGHT];
// tangki bawah di lantai dasar (LG)
const GWT=mk(box(6,3,4),CONC,TWR,[-11,1.8,-6]);
// tangki atap + set booster
const RT=new THREE.Group();TWR.add(RT);RT.position.set(m(7),m(TOPY+.3),m(-4));
const PANT=ctex(256,256,(c,w,h)=>{c.fillStyle='#5f86a8';c.fillRect(0,0,w,h);c.strokeStyle='#3e6286';c.lineWidth=6;for(let k=0;k<=4;k++){c.beginPath();c.moveTo(k*64,0);c.lineTo(k*64,h);c.stroke();c.beginPath();c.moveTo(0,k*64);c.lineTo(w,k*64);c.stroke()}});
const PANM=Ms({map:PANT,roughness:.5});mk(box(3.5,2,3),PANM,RT,[0,1.4,0]);for(const x of[-1.5,0,1.5])mk(box(.15,.4,3.2),DSTEEL,RT,[x,.2,0]);
const BOOST=new THREE.Group();TWR.add(BOOST);BOOST.position.set(m(11),m(TOPY+.3),m(-4));
for(const z of[-.6,.6]){mk(cyl(.16,.16,.7,16),MOTM,BOOST,[0,1.05,z]);mk(cyl(.12,.12,.5,16),STEEL,BOOST,[0,.45,z])}mk(box(1,.15,2),CONC,BOOST,[0,.075,0]);mk(cyl(.25,.25,.9,16),Ms({color:0xc8302e,roughness:.4}),BOOST,[.8,.6,0]);
// pipa: transfer naik (biru), gravitasi turun (hijau), booster (oranye)
const XT=8.5,XG=9.5,XB=11,ZP=4;
const PT=[[-8,1.2,-6],[-8,1.2,ZP],[XT,1.2,ZP],[XT,TOPY+1.5,ZP],[XT,TOPY+1.5,-2.5],[7,TOPY+2.6,-2.5]];tube(TWR,PT,.18,PIPEM);
const PG=[[8.2,TOPY+.6,-4],[XG,TOPY-.2,-4],[XG,TOPY-.2,ZP],[XG,1.0,ZP]];tube(TWR,PG,.18,PIPEG);
const PB=[[8.75,TOPY+.6,-4],[XB,TOPY+.8,-4],[XB,TOPY-.4,-4],[XB,TOPY-.4,ZP+1],[XB,25*FLH+1,ZP+1]];tube(TWR,PB,.15,PIPEO);
for(let i=0;i<NF;i++){const y=i*FLH+1.0,b=i>=25;tube(TWR,[[b?XB:XG,y,b?ZP+1:ZP],[-12,y,b?ZP+1:ZP]],.08,b?PIPEO:PIPEG)}
const pthT=path(PT),pthG=path(PG),pthB=path(PB);
const DT=drops(TWR,90,.32),DG=drops(TWR,90,.32),DB=drops(TWR,40,.3);
const DBR=[];for(let i=0;i<NF;i++){const b=i>=25,y=i*FLH+1.0;const p=path([[b?XB:XG,y,b?ZP+1:ZP],[-12,y,b?ZP+1:ZP]]);const d=drops(TWR,6,.2);DBR.push({p,d,b})}
/* =================== SET RUANG POMPA (LG) =================== */
const pompa=hall(14,10,4.5,0xc9ccd0);mk(box(14,.02,10),Ms({color:0x8d9196,roughness:.9}),pompa,[0,.01,0]).castShadow=false;
const TK=new THREE.Group();pompa.add(TK);TK.position.set(m(-3.5),0,m(-2.5));
mk(box(6,.25,4),CONC,TK,[0,.125,0]);mk(box(6,3.2,.25),CONC,TK,[0,1.6,-1.875]);mk(box(.25,3.2,4),CONC,TK,[-2.875,1.6,0]);mk(box(.25,3.2,4),CONC,TK,[2.875,1.6,0]);mk(box(6,.25,1.6),CONC,TK,[0,3.3,-1.2]);
const TKW=mk(box(5.5,1,3.5),WATM,TK,[0,.75,0]);TKW.geometry.translate(0,m(.5),0);TKW.position.y=m(.25);TKW.castShadow=false;
COL.solid(TK.children[0],null,'tangki-bawah');
// pipa PDAM + meter + pelampung
tube(pompa,[[-7,3.7,-3.2],[-5.6,3.7,-3.2],[-5.6,3.1,-3.2]],.08,DSTEEL);mk(box(.3,.25,.25),Ms({color:0x2f2f33}),pompa,[-6.5,3.7,-3.2]);mk(new THREE.CircleGeometry(m(.08),20),Ms({color:0xf2f2ea}),pompa,[-6.5,3.7,-3.07]);
const PDT=drops(pompa,10,.05);const pthP=path([[-5.6,3.05,-3.2],[-5.6,1.4,-3.2]]);
// pompa transfer x2
const PMP=[];for(const z of[-1.2,0]){const g=new THREE.Group();pompa.add(g);g.position.set(m(2.5),0,m(1.5+z));mk(box(1.6,.3,.6),CONC,g,[0,.15,0]);
 mk(cyl(.2,.2,.65,20),MOTM,g,[-.35,.55,0],[0,0,PI/2]);mk(cyl(.16,.16,.55,20),STEEL,g,[.32,.55,0],[0,0,PI/2]);for(let k=0;k<4;k++)mk(cyl(.18,.18,.03,20),DSTEEL,g,[.1+k*.14,.55,0],[0,0,PI/2]);
 mk(cyl(.05,.05,.25,12),DSTEEL,g,[.62,.55,0],[0,0,PI/2]);PMP.push(g)}
PMP.forEach(g=>COL.solid(g.children[0],null,'pompa'));
tube(pompa,[[-.6,.9,-2.5],[1.6,.9,-2.5],[1.6,.55,-2.5],[1.6,.55,1.5],[2.0,.55,1.5]],.1,PIPEM);
tube(pompa,[[3.2,.55,1.5],[3.6,.55,1.5],[3.6,4.5,1.5]],.1,PIPEM);
const GA=gauge(pompa,[3.75,1.6,1.5],.12);GA.rotation.y=PI/2;
const pthPU=path([[-.6,.9,-2.5],[1.6,.9,-2.5],[1.6,.55,-2.5],[1.6,.55,1.5],[3.6,.55,1.5],[3.6,4.5,1.5]]);const DPU=drops(pompa,40,.04);
COL.intake(TK,{min:[m(-2.7),m(.2),m(-1.7)],max:[m(2.7),m(3.1),m(1.9)]},'tangki-bawah');
/* =================== SET ATAP =================== */
const atap=outdoor('#9cc9ee','#e8f3fb',300,2500);AS.sun(atap,[-160,220,160],180,2.4);
mk(box(4000,.1,4000),Ms({color:0x6f8f5a,roughness:1}),atap,[0,-TOPY,0]).castShadow=false;
for(let i=0;i<14;i++){const h=40+hash(i*3.3)*80;mk(box(18+hash(i)*14,h,18),Ms({color:[0xd9d2c4,0xc9d2da,0xe2d6c0][i%3],roughness:.7}),atap,[-300+i*48,-TOPY+h/2,-220-hash(i*5.1)*120])}
mk(box(32,.3,22),Ms({color:0xbdb7aa,roughness:.85}),atap,[0,-.15,0]);for(const z of[-11,11])mk(box(32,1.1,.25),Ms({color:0xe6dccb}),atap,[0,.55,z]);for(const x of[-16,16])mk(box(.25,1.1,22),Ms({color:0xe6dccb}),atap,[x,.55,0]);
const RT2=new THREE.Group();atap.add(RT2);RT2.position.set(m(-1),0,m(-3));mk(box(3.5,2,3),PANM,RT2,[0,1.4,0]);for(const x of[-1.5,0,1.5])mk(box(.15,.4,3.2),DSTEEL,RT2,[x,.2,0]);
for(let k=0;k<6;k++)mk(box(.05,.05,.5),STEEL,RT2,[1.8,.5+k*.3,-1.2]);mk(box(.05,1.9,.05),STEEL,RT2,[1.8,1.25,-1.45]);mk(box(.05,1.9,.05),STEEL,RT2,[1.8,1.25,-.95]);
COL.solid(RT2.children[0],null,'tangki-atap');
const BS2=new THREE.Group();atap.add(BS2);BS2.position.set(m(3.2),0,m(-2));
for(const z of[-.6,.6]){mk(cyl(.16,.16,.7,16),MOTM,BS2,[0,1.05,z]);mk(cyl(.12,.12,.5,16),STEEL,BS2,[0,.45,z]);for(let k=0;k<3;k++)mk(cyl(.135,.135,.03,16),DSTEEL,BS2,[0,.3+k*.12,z])}
mk(box(1,.15,2),CONC,BS2,[0,.075,0]);mk(cyl(.25,.25,.9,16),Ms({color:0xc8302e,roughness:.4}),BS2,[.8,.6,0]);COL.solid(BS2.children[0],null,'booster');
tube(atap,[[.75,.4,-3],[2.6,.4,-3],[2.6,.4,-2.6]],.08,PIPEO);tube(atap,[[3.4,.3,-2],[3.4,.3,0],[3.4,-.3,0]],.08,PIPEO);tube(atap,[[-1,.4,-1.5],[-1,-.3,-1.5]],.1,PIPEG);
tube(atap,[[-2.75,1.8,-3],[-4,1.8,-3],[-4,-.3,-3]],.1,PIPEM);
const GB=gauge(atap,[3.55,.75,-.6],.08);GB.rotation.y=PI/2;
const pthBO=path([[.75,.4,-3],[2.6,.4,-3],[2.6,.4,-2.6],[3.2,.3,-2],[3.4,.3,-2],[3.4,.3,0],[3.4,-.3,0]]);const DBO=drops(atap,30,.035);
/* =================== SET UNIT LANTAI 31 =================== */
const unit=hall(5,4.5,2.8,0xf0ebe2);mk(box(5,.02,4.5),Ms({color:0xd8cfc0,roughness:.8}),unit,[0,.01,0]).castShadow=false;
const WIN=ctex(512,384,(c,w,h)=>{const g=c.createLinearGradient(0,0,0,h);g.addColorStop(0,'#8cc3ef');g.addColorStop(1,'#e6f2fb');c.fillStyle=g;c.fillRect(0,0,w,h);for(let i=0;i<12;i++){c.fillStyle=['#cfc7b8','#bcc6cf','#d8ccb6'][i%3];const x=i*44,hh=60+((i*37)%90);c.fillRect(x,h-hh,32,hh)}c.fillStyle='#7d9b6a';c.fillRect(0,h-20,w,20)});
mk(new THREE.PlaneGeometry(m(1.8),m(1.3)),Ms({map:WIN,emissive:0xffffff,emissiveMap:WIN,emissiveIntensity:.5}),unit,[-1.2,1.6,-2.24]);
const CNT=new THREE.Group();unit.add(CNT);CNT.position.set(m(1),0,m(-1.9));
mk(box(1.6,.04,.6),Ms({color:0xe8e4dc,roughness:.3}),CNT,[0,.88,0]);mk(box(1.6,.86,.56),Ms({color:0x8a6a48,roughness:.7}),CNT,[0,.43,-.01]);
mk(box(.5,.15,.38),Ms({color:0xcfd4d8,metalness:.6,roughness:.25}),CNT,[0,.83,.02]);
const FAU=new THREE.Group();CNT.add(FAU);FAU.position.set(0,m(.9),m(-.2));mk(cyl(.018,.022,.25,12),STEEL,FAU,[0,.125,0]);
const SPT=mk(cyl(.012,.012,.18,12),STEEL,FAU,[0,.24,.09],[PI/2,0,0]);const HND=mk(box(.02,.02,.1),STEEL,FAU,[0,.27,-.03]);
const STRM=mk(cyl(.006,.006,1,10),WATM,FAU,[0,0,0]);STRM.castShadow=false;const DRP=drops(FAU,8,.006);
mk(box(1.6,.6,.02),Ms({color:0xffffff,roughness:.3}),CNT,[0,1.2,-.29]);
COL.solid(CNT.children[1],null,'lemari');
const GLS=new THREE.Group();CNT.add(GLS);GLS.position.set(m(.45),m(.9),m(.05));mk(cyl(.035,.03,.11,16),Ms({color:0xdff3ff,roughness:.05,transparent:true,opacity:.45,depthWrite:false}),GLS,[0,.055,0]);
COL.item(GLS,[0,m(.01),0],[0,m(.1),0],m(.03),'gelas');
const SETS={kota,pompa,atap,unit};const GR={kota:()=>0,pompa:()=>0,atap:()=>0,unit:()=>0};
const aY=(x,z,ry,y=0)=>{A.root.position.set(m(x),m(y),m(z));A.root.rotation.y=ry};
const aK=()=>aY(.1,-.95,.35);
const headW=()=>{A.root.updateMatrixWorld(true);return A.head.localToWorld(V(0,m(.32),0))};
const _q=V(0,0,0);
function pointArm(p,u,ex='happy'){aK();A.gaze=p;A.act('idle',u+1,ex);A.root.updateMatrixWorld(true);
 const lp=A.root.worldToLocal(p.clone());const sd=lp.x>=0?1:-1;const a=A.arms.find(q=>q.sd===sd);A.torso.updateMatrixWorld(true);
 const sp=a.sh.getWorldPosition(_q.set(0,0,0)).clone();const d=A.torso.worldToLocal(p.clone()).sub(A.torso.worldToLocal(sp)).normalize();
 const out=Math.asin(cl(sd*d.x,-.25,1)),fwd=cl(Math.atan2(d.z,-d.y),-.6,2.9);const e=eo(cl((u+1)/.45,0,1));
 a.sh.rotation.set(-lerp(.06,fwd,e),0,sd*lerp(.12,out,e));a.el.rotation.set(-lerp(.2,.06,e),0,0)}
const faceCU=()=>{const h=headW(),ry=A.root.rotation.y,f=V(Math.sin(ry),0,Math.cos(ry)),r=V(Math.cos(ry),0,-Math.sin(ry));return[h.clone().addScaledVector(f,m(3.2)).addScaledVector(r,m(.3)).add(V(0,-m(.2),0)),V(h.x,h.y-m(.25),h.z),39]};
const FAUW=()=>gw(FAU,0,.2,.12);
const camA=()=>[Cm(-.6,1.5,1.9),Cm(.7,1.05,-1.7),46];
/* =================== SAMPUL =================== */
const cov=new THREE.Scene();cov.add(new THREE.HemisphereLight(0xffffff,0x8a94a0,1.4));{const l=new THREE.DirectionalLight(0xffffff,2.4);l.position.set(m(80),m(160),m(120));cov.add(l)}
function coverPose(){cam.near=m(1);cov.add(TWR);TWR.position.set(0,0,0);CUT.forEach(x=>x.visible=false);cam.position.copy(Cm(70,95,150));cam.fov=40;cam.far=m(3000);cam.updateProjectionMatrix();cam.lookAt(Cm(0,72,0))}
/* =================== keadaan =================== */
function water(o){const t=o.t||0;flow(DT,pthT,t,.08,!!o.up);flow(DG,pthG,t,.12,!!o.down);flow(DB,pthB,t,.18,!!o.boost);
 DBR.forEach((r,i)=>{const on=(r.b?o.boost:o.down)&&o.br;flow(r.d,r.p,t+i*.07,.5,!!on)});
 flow(PDT,pthP,t,.6,!!o.pdam);flow(DPU,pthPU,t,.35,!!o.pump);flow(DBO,pthBO,t,.5,!!o.bo);
 TKW.scale.y=o.lvl==null?2.2:o.lvl;GA.userData.draw(o.pump?17.6:0,20);GB.userData.draw(o.bo?(o.boP||2.2):.4,5);
 const s=o.tap||0;STRM.visible=s>.5;const sp=gw(FAU,0,.24,.18);const L=sp.y-m(.95);STRM.position.copy(FAU.worldToLocal(sp.clone().add(V(0,-L/2,0))));STRM.scale.set(s>1.5?1.6:1,L/m(1),s>1.5?1.6:1);
 DRP.forEach((d,i)=>{d.visible=s>0&&s<1.5;if(!d.visible)return;const ph=(t*1.3+i/DRP.length)%1;d.position.copy(FAU.worldToLocal(sp.clone().add(V(0,-ph*L,0))))});HND.rotation.y=s>0?.6:0}
/* =================== shot =================== */
const SHL=[];const S=(i,f,o)=>SHL.push(Object.assign({i,f},o));
const TWW=(x,y,z)=>gw(TWR,x,y,z);
const wide=(u=0)=>[Cm(140+u*2,70,230),Cm(0,70,0),44];
const cutV=(y,d=60,fov=46)=>[Cm(38,y+8,d),Cm(0,y,0),fov];
// K1 hook
S(0,0,{set:'unit',a:1,st:{tap:2},cam:(u)=>{pointArm(FAUW(),u,'happy');return camA()},fx:(u)=>FX.emote('!',headW().add(Cm(.3,.35,0)),u-.3)});
S(0,.5,{set:'kota',st:{},cam:(u)=>wide(u),fx:(u)=>FX.label('lantai 31',TWW(-TW/2,TOPY-2,TD/2),u-.3,-150,-90)});
// K2 Pakuwon Amor 143 m, pipa jalan nggak sampai
S(1,0,{set:'kota',st:{},cam:(u)=>[Cm(-60+u*3,8,120),Cm(0,60,0),50],fx:(u)=>FX.label('143 m',TWW(-TW/2,TOPY,TD/2),u-.5,-140,60)});
S(1,.55,{set:'pompa',st:{pdam:1,lvl:1.8},cam:(u)=>[Cm(-2.6,3.9,1.2),Cm(-5.8,3.1,-3.0),46],fx:(u)=>FX.label('pipa PDAM',Cm(-6.5,3.75,-3.1),u-.3,150,-90)});
// K3 tangki bawah 69 m3
S(2,0,{set:'pompa',st:{pdam:1,lvl:2.2},cam:(u)=>[Cm(-1.5-u*.1,3.6,5.5),Cm(-3.5,1.4,-2.5),46],fx:(u)=>FX.label('tangki bawah 69 m³',gw(TK,0,1.6,1.9),u-.4,150,-160)});
// K4 pompa transfer 176 m
S(3,0,{set:'pompa',st:{pump:1,lvl:2.2},cam:(u)=>[Cm(5.6,1.8,4.4-u*.1),Cm(2.6,.8,1),44],fx:(u)=>FX.label('pompa transfer',gw(PMP[1],0,.8,0),u-.3,-150,-120)});
S(3,.55,{set:'kota',cut:1,st:{up:1},cam:(u,T)=>{const y=lerp(20,TOPY-10,cl(u/T*2.2,0,1));return cutV(y,55,46)}});
// K5 tangki atap 21 m3
S(4,0,{set:'atap',st:{},cam:(u)=>[Cm(-6+u*.2,4,9),Cm(-.5,1.3,-3),46],fx:(u)=>FX.label('tangki atap 21 m³',gw(RT2,0,2.4,0),u-.4,-140,-120)});
// K6 gravitasi lantai 26 ke bawah
S(5,0,{set:'kota',cut:1,st:{down:1,br:1},cam:(u,T)=>{const y=lerp(TOPY-25,40,cl(u/T,0,1));return cutV(y,70,48)}});
// K7 tiap 10 m +1 kg/cm2
S(6,0,{set:'kota',cut:1,st:{down:1,br:1},cam:(u)=>[Cm(75,60,150),Cm(0,70,0),48],fx:(u)=>{const L_=[[30,'≈0,6'],[25,'≈2,7'],[15,'≈7'],[5,'≈11']];L_.forEach(([f,v],k)=>FX.label(v+' kg/cm²',TWW(-6,(f-1)*FLH+1,ZP),u-.3-k*.35,-150,0))}});
// K8 lantai teratas terlalu dekat tangki
S(7,0,{set:'kota',cut:1,st:{down:1,br:1},cam:(u)=>[Cm(30,TOPY-4,42-u*.5),Cm(2,TOPY-8,0),46],fx:(u)=>{FX.label('tangki atap',gw(RT,0,2.2,0),u-.3,140,-110);FX.label('lantai 31',TWW(-6,TOPY-FLH+1,ZP),u-.8,-140,60)}});
// K9 tekanan kurang
S(8,0,{set:'unit',a:1,st:{tap:1},cam:(u)=>{aK();A.gaze=FAUW();A.act('idle',u,'sad');const p=FAUW();return[p.clone().add(Cm(-.35,.12,.75)),p.clone().add(Cm(0,-.1,0)),42]},fx:(u)=>FX.label('< 1 kg/cm²',gw(FAU,0,.1,.18),u-.4,150,-90)});
// K10 pompa booster 6 lantai teratas
S(9,0,{set:'atap',st:{bo:1,boP:2.4},cam:(u)=>[Cm(6.8,2.2,3.5-u*.1),Cm(3.2,.7,-2),44],fx:(u)=>FX.label('pompa booster',gw(BS2,0,1.5,.6),u-.3,-140,-120)});
S(9,.5,{set:'kota',cut:1,st:{boost:1,br:1,down:1},cam:(u)=>[Cm(36,TOPY-14,62),Cm(0,TOPY-14,0),46],fx:(u)=>FX.label('lantai 26–31',TWW(-8,TOPY-12,ZP+1),u-.3,-140,-80)});
// K11 menambah tekanan begitu keran dibuka
S(10,0,{set:'atap',st:{bo:1,boP:2.4},cam:(u)=>{const p=gw(GB,0,0,0);return[p.clone().add(Cm(.55,.1,.15)),p,38]}});
S(10,.5,{set:'unit',a:1,st:{tap:2},cam:(u)=>{aK();A.gaze=FAUW();A.act('idle',u,'happy');const p=FAUW();return[p.clone().add(Cm(-.35,.12,.75)),p.clone().add(Cm(0,-.1,0)),42]}});
// K12 didorong dua kali
S(11,0,{set:'kota',cut:1,st:{up:1,boost:1,br:1},cam:(u)=>[Cm(85,75,175-u*2),Cm(0,72,0),50],fx:(u)=>{FX.label('① pompa transfer',TWW(XT,40,ZP),u-.3,150,40);FX.label('② pompa booster',TWW(XB,TOPY+1,-4),u-1.3,150,-60)}});
// K13 SELAMAT
S(12,0,{set:'unit',a:1,st:{tap:2},cam:(u)=>{aK();A.gaze=null;A.act('celebrate',u,'happy');return faceCU()},fx:(u)=>{FX.confetti(u);FX.boom('SELAMAT!',{x:540,y:620},nsh(u-.2),'#2f6bff',2.76,140);FX.emote('love',headW().add(Cm(.35,.3,0)),u-1.2)}});
S(12,.55,{set:'unit',a:1,st:{tap:2},cam:(u)=>{aK();A.gaze=null;A.act('celebrate',u+1.6,'happy');return[Cm(-.8,1.5,1.8),Cm(.4,1.0,-1.2),46]},fx:(u)=>FX.confetti(u+1.6)});
// K14 CTA = pembuka
S(13,0,{set:'unit',a:1,loop:1,st:{tap:2},cam:(u)=>{pointArm(FAUW(),u,'happy');return camA()}});
/* =================== render(t) =================== */
SHL.forEach(s=>{s.t0=s.f?ST[s.i]+s.f*DUR[s.i]:(s.i===0?0:ST[s.i])});SHL.forEach((s,k)=>{s.t1=k<SHL.length-1?SHL[k+1].t0:TOTAL});
const lineAt=t=>{for(let i=N-1;i>=0;i--)if(t>=ST[i]-.03)return i;return 0};
const nsh=v=>v<0?v:v+.36;
function render(t){t=cl(t,0,TOTAL-1e-3);
 let k=SHL.findIndex(s=>t>=s.t0&&t<s.t1);if(k<0)k=SHL.length-1;const sh_=SHL[k],T=sh_.t1-sh_.t0;let u=t-sh_.t0;if(sh_.loop)u=.4-(T-u);
 const sc=SETS[sh_.set];if(sh_.a&&A.root.parent!==sc)sc.add(A.root);if(!sh_.a&&A.root.parent)A.root.parent.remove(A.root);A.gaze=null;
 if(TWR.parent!==kota){kota.add(TWR);TWR.position.set(0,0,0)}
 CUT.forEach(x=>x.visible=!sh_.cut);
 water(Object.assign({t},sh_.st||{}));
 let [pos,tg,fov]=sh_.cam(u,T,t);cam.position.copy(pos);cam.fov=fov||40;cam.near=m(.002);cam.far=m(4000);cam.updateProjectionMatrix();cam.lookAt(tg);autoNear(cam,tg,U);
 sh_.cam(u,T,t);
 if(window.__cover){coverPose();water({t:2,up:1,down:1,boost:1,br:1});R.setClearColor(0,0);R.render(cov,cam);FX.begin();FX.end();return}
 R.render(sc,cam);
 FX.begin();
 checkCast(THREE,C,sc,GR[sh_.set],{U,t,shot:k});
 COL.check(sc,cam,{t,shot:k,ground:GR[sh_.set]});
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
