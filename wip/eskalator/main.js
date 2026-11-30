
/* ================= SET: STASIUN MRT BAWAH TANAH — 1 ESKALATOR NAIK (skala nyata, meter) ================= */
const st=new THREE.Scene();st.background=new THREE.Color(0xc9ced3);st.add(new THREE.HemisphereLight(0xffffff,0x8d939a,1.35));
AS.sun(st,[-6,14,9],16,1.5);
// geometri lintasan as roda depan (rantai). Naik ke +x, sudut 30°, tinggi angkat 5 m.
const HR=5.0,ANG=PI/6,RT=1.6,LF=1.3,PITCH=.4,NST=72,TOPY=.07/* tapak di atas as */,TY=-.025/* tapak lebih rendah dari lantai: masuk bawah sisir */;
const YB=TY-TOPY,XB=0,ARC=RT*ANG,LI=(HR-2*RT*(1-Math.cos(ANG)))/Math.sin(ANG);
const X1=XB+LF,X2=X1+RT*Math.sin(ANG),X3=X2+LI*Math.cos(ANG),X4=X3+RT*Math.sin(ANG),XT=X4+LF,YT=YB+HR;
const LC=LF+ARC+LI+ARC+LF,RS=(NST*PITCH-2*LC)/(2*PI),LOOP=NST*PITCH;
const XCT=XT-.45,XCB=XB+.45;/* ujung gigi sisir atas & bawah */
// titik lintasan angkut (u = 0..LC dari puncak sproket bawah)
function carry(u){if(u<LF)return[XB+u,YB,0];u-=LF;
 if(u<ARC){const f=u/RT;return[X1+RT*Math.sin(f),YB+RT*(1-Math.cos(f)),f]}u-=ARC;
 if(u<LI)return[X2+u*Math.cos(ANG),YB+RT*(1-Math.cos(ANG))+u*Math.sin(ANG),ANG];u-=LI;
 if(u<ARC){const f=ANG-u/RT;return[X4-RT*Math.sin(f),YT-RT*(1-Math.cos(f)),f]}u-=ARC;return[X4+u,YT,0]}
// posisi as + rotasi anak tangga di sepanjang loop (s = 0..LOOP)
function pathAt(s){s=((s%LOOP)+LOOP)%LOOP;
 if(s<LC){const[x,y,f]=carry(s);return{x,y,r:0,f}}s-=LC;
 const LS=PI*RS;if(s<LS){const a=PI/2-s/RS;return{x:XT+RS*Math.cos(a),y:YT-RS+RS*Math.sin(a),r:a-PI/2,f:a-PI}}s-=LS;
 if(s<LC){const[x,y,f]=carry(LC-s);return{x,y:y-2*RS,r:-PI,f:f+PI}}s-=LC;
 const a=-PI/2-s/RS;return{x:XB+RS*Math.cos(a),y:YB-RS+RS*Math.sin(a),r:a-PI/2-PI,f:a-PI}}
const treadY=x=>{/* tinggi tapak di x (lintasan angkut) */let lo=0,hi=LC;for(let i=0;i<40;i++){const mi=(lo+hi)/2;if(carry(mi)[0]<x)lo=mi;else hi=mi}return carry(lo)[1]+TOPY};
// gerak: 0,5 m/s; berhenti saat botol menekan sisir (K12)
const V0=.5;let T_STOP=1e9,T_GO=1e9;const DEC=.45,ACC=.7;
function S_(t){let s=V0*Math.min(t,T_STOP);if(t>T_STOP)s+=V0*(Math.min(t-T_STOP,DEC)-Math.min(t-T_STOP,DEC)**2/(2*DEC));
 if(t>T_GO){const d=Math.min(t-T_GO,ACC);s+=V0*(d*d/(2*ACC))+V0*Math.max(0,t-T_GO-ACC)}return s}
/* ---------- material ---------- */
const STL=MET({color:0xb9bec4,roughness:.32,metalness:.85}),DSTL=MET({color:0x6e747b,roughness:.45,metalness:.7}),BLK=Ms({color:0x16181b,roughness:.55}),
 YEL=Ms({color:0xf2c21b,roughness:.5}),CHAIN=MET({color:0x4a4f55,roughness:.4,metalness:.8}),WHL=Ms({color:0x2b2d30,roughness:.6}),CONC=Ms({color:0xa9a7a1,roughness:.9}),
 GRAN=Ms({...PO,color:0xffffff,roughness:.55,map:ctex(256,256,(c,w,h)=>{c.fillStyle='#8f9296';c.fillRect(0,0,w,h);for(let i=0;i<4000;i++){c.fillStyle=['#868a8e','#9a9da1','#7f8387'][i%3];c.fillRect(Math.floor(hash(i*1.3)*w),Math.floor(hash(i*2.1+.4)*h),2,2)}c.strokeStyle='#7a7e82';c.lineWidth=2;c.strokeRect(0,0,w,h)},[1,1])}),
 TREAD=MET({color:0xffffff,roughness:.35,metalness:.75,map:ctex(64,64,(c,w,h)=>{for(let y=0;y<h;y++){const v=Math.round(172+5*Math.cos(y/h*8*2*PI));c.fillStyle=`rgb(${v},${v+4},${v+9})`;c.fillRect(0,y,w,1)}},[1,4])}),/* alur searah gerak ±3 cm, sinus kontras rendah (R30: tanpa moiré saat bergerak) */
 GL=new THREE.MeshStandardMaterial({color:0xd8eef2,roughness:.05,metalness:.1,transparent:true,opacity:.22,side:THREE.DoubleSide,depthWrite:false}),
 RAIL_A=MET({color:0x8a8f96,roughness:.4,metalness:.7}),RAIL_B=MET({color:0x8a8f96,roughness:.4,metalness:.7});
/* ---------- lantai & stasiun ---------- */
// lantai bawah (peron/concourse) y=0, berlubang di atas pit bawah [-.75,.45]×[-.8,.8]
const flr=(x0,x1,z0,z1,y,mat=GRAN)=>{const g=new THREE.PlaneGeometry(m(x1-x0),m(z1-z0)).rotateX(-PI/2);const o=mk(g,mat,st,[(x0+x1)/2,y,(z1+z0)/2]);o.castShadow=false;
 if(o.material.map){o.material=o.material.clone();o.material.map=o.material.map.clone();o.material.map.needsUpdate=true;o.material.map.repeat.set((x1-x0)/.8,(z1-z0)/.8)}return o};
const FRONT=[];/* benda yang disembunyikan saat potongan (cutaway) */
flr(-9,-.75,-7,7,0);FRONT.push(flr(-.75,2.4,.8,7,0));flr(-.75,2.4,-7,-.8,0);flr(2.4,XT-.6,-7,7,0);
// lantai atas (mezanin) y=HR, mulai di tepi x=XT-.6, berlubang di atas pit atas
const slab=(x0,x1,z0,z1)=>{const o=mk(box(x1-x0,.45,z1-z0),CONC,st,[(x0+x1)/2,HR-.225,(z0+z1)/2]);flr(x0,x1,z0,z1,HR+.0005);return o};
slab(XT-.6,XT+9,-7,-.85);const SLF=slab(XT-.6,XT+9,.85,7);slab(XT+1.25,XT+9,-.85,.85);
// dinding belakang, dinding samping, plafon
mk(box(26,12,.3),Ms({color:0xd9d2c3,roughness:.9}),st,[3,4,-7.2]).castShadow=false;
for(let i=0;i<7;i++)mk(box(.06,12,.32),Ms({color:0xb8ae9b}),st,[-8+i*3.6,4,-7.2]);
mk(box(.3,12,14),Ms({color:0xe1dbcd,roughness:.9}),st,[-9.2,4,0]).castShadow=false;
mk(box(26,.2,14),Ms({color:0xeef0f2,roughness:.9,emissive:0x8a8e92}),st,[3,HR+3.4,0]).castShadow=false;
for(let x=-7;x<20;x+=3.2)mk(box(1.8,.05,.18),Ms({color:0xffffff,emissive:0xffffff,emissiveIntensity:1}),st,[x,HR+3.27,-2.5]),mk(box(1.8,.05,.18),Ms({color:0xffffff,emissive:0xffffff,emissiveIntensity:1}),st,[x,HR+3.27,2.5]);
// pagar kaca tepi mezanin
for(const z of[-1,1]){const zz=z*3.9;mk(box(.03,1.05,6),GL,st,[XT-.62,HR+.52,zz]);mk(cyl(.025,.025,6,12).rotateX(PI/2),STL,st,[XT-.62,HR+1.06,zz])}
// pilar
for(const x of[-5,6.5])mk(box(.7,HR+3.3,.7),Ms({color:0xd6d0c2,roughness:.85}),st,[x,(HR+3.3)/2,-4.5]);
/* ---------- rangka (truss), skirt, balustrade, pegangan ---------- */
// profil sepanjang jalur angkut: titik (x, yTapak)
const PROF=[];for(let u=0;u<=LC+1e-6;u+=.1){const[x,y]=carry(Math.min(u,LC));PROF.push([x,y+TOPY])}
function band(z,dy0,dy1,mat,x0=-1,x1=1e9){const s=new THREE.Shape();const P=PROF.filter(p=>p[0]>=x0&&p[0]<=x1);
 s.moveTo(m(P[0][0]),m(P[0][1]+dy0));P.forEach(p=>s.lineTo(m(p[0]),m(p[1]+dy0)));for(let i=P.length-1;i>=0;i--)s.lineTo(m(P[i][0]),m(P[i][1]+dy1));
 const o=mk(new THREE.ShapeGeometry(s),mat,st,[0,0,z]);o.material.side=THREE.DoubleSide;return o}
// panel penutup rangka (sisi), bawah lintasan balik
const CLAD=Ms({color:0xc4c8cc,roughness:.6,side:THREE.DoubleSide});
const TRB=band(-.7,-1.15,-.06,CLAD,XB-.2,XT+.2),TRF=band(.7,-1.15,-.06,CLAD,XB-.2,XT+.2);FRONT.push(TRF);
// alas rangka (soffit) di bawah
{const P=PROF;for(let i=0;i<P.length-1;i++){const a=P[i],b=P[i+1],dx=b[0]-a[0],dy=b[1]-a[1],L_=Math.hypot(dx,dy);const o=mk(box(L_+.01,.02,1.4),CLAD,st,[(a[0]+b[0])/2,(a[1]+b[1])/2-1.15,0],[0,0,Math.atan2(dy,dx)]);o.castShadow=false}}
// skirt baja tahan karat (antara anak tangga & balustrade)
for(const z of[-1,1])band(z*.515,-.045,.14,STL,XCB-.3,XCT+.3);
// dek (deck) atas skirt: tutup datar selebar 9 cm + sisi tegak
for(const z of[-1,1]){band(z*.6,.14,.2,DSTL,XCB-.6,XCT+.6);const P=PROF.filter(p=>p[0]>=XCB-.6&&p[0]<=XCT+.6);for(let i=0;i<P.length-1;i++){const a=P[i],b=P[i+1],dx=b[0]-a[0],dy=b[1]-a[1];mk(box(Math.hypot(dx,dy)+.004,.012,.09),DSTL,st,[(a[0]+b[0])/2,(a[1]+b[1])/2+.146,z*.5575],[0,0,Math.atan2(dy,dx)]).castShadow=false}}
// balustrade kaca
const GLS=[];for(const z of[-1,1])GLS.push(band(z*.6,.2,.92,GL,XCB-.75,XCT+.75));
// pegangan tangan: loop karet hitam (atas +.96, ujung melengkung di newel, balik di dalam dek)
const HRY=.97;let HRC;{const P=PROF.filter(p=>p[0]>=XCB-.75&&p[0]<=XCT+.75),pts=[];P.forEach(p=>pts.push(V(m(p[0]),m(p[1]+HRY),0)));
 const e1=P[P.length-1],e0=P[0],NR=(HRY-.08)/2;/* newel: setengah lingkaran besar, pegangan balik di bawah dek (tersembunyi) */for(let k=1;k<16;k++){const a=PI/2-k/16*PI;pts.push(V(m(e1[0]+NR*Math.cos(a)),m(e1[1]+HRY-NR+NR*Math.sin(a)),0))}
 for(let i=P.length-1;i>=0;i--)pts.push(V(m(P[i][0]),m(P[i][1]+.08),0));for(let k=1;k<16;k++){const a=-PI/2-k/16*PI;pts.push(V(m(e0[0]+NR*Math.cos(a)),m(e0[1]+HRY-NR+NR*Math.sin(a)),0))}
 HRC=new THREE.CatmullRomCurve3(pts,true);for(const z of[-1,1]){const g=new THREE.TubeGeometry(HRC,700,m(.035),10,true);mk(g,BLK,st,[0,0,z*.6])}}
const HRL=HRC.getLength()/U;/* panjang loop pegangan (m) */
// tanda putih kecil di pegangan (supaya geraknya terlihat)
const HMK=new THREE.InstancedMesh(new THREE.BoxGeometry(m(.012),m(.073),m(.075)),Ms({color:0xf2f2f2,roughness:.5}),2*40);HMK.frustumCulled=false;st.add(HMK);
// penutup samping bawah dek (pegangan balik lewat dalam)
for(const z of[-1,1])band(z*.64,-.06,.145,STL,XCB-.75,XCT+.75);
/* ---------- pelat sisir & pelat lantai ---------- */
function combAt(xt,dir,yt){/* dir=+1: gigi menghadap -x (atas, anak tangga datang dari -x) */const g=new THREE.Group();st.add(g);
 const yTip=yt+TOPY+.004;// gigi kuning
 const teeth=new THREE.InstancedMesh(new THREE.BoxGeometry(m(.06),m(.008),m(.009)),YEL,48);teeth.castShadow=true;const o=new THREE.Object3D();
 for(let i=0;i<48;i++){o.position.set(m(xt+dir*.03),m(yTip+.004),m(-.47+i*.02));o.rotation.set(0,0,dir*.18);o.updateMatrix();teeth.setMatrixAt(i,o.matrix)}g.add(teeth);
 // badan pelat sisir (aluminium) miring naik ke lantai
 const L_=.26,ang=Math.atan2((dir>0?HR:0)-yTip,L_);const b=mk(box(L_,.012,1.0),STL,g,[xt+dir*(.06+L_/2),yTip+.006+((dir>0?HR:0)-yTip)/2,0],[0,0,dir*ang]);
 return{g,teeth,body:b,yTip}}
const CB_T=combAt(XCT,1,YT),CB_B=combAt(XCB,-1,YB);
// pelat lantai atas (menutup pit) & bawah
const FPT=mk(box(XT+1.25-(XCT+.32),.012,1.7),MET({color:0xa8adb3,roughness:.35,metalness:.8,map:ctex(128,128,(c,w,h)=>{c.fillStyle='#a6abb1';c.fillRect(0,0,w,h);c.fillStyle='#8c9197';for(let y=4;y<h;y+=16)for(let x=4;x<w;x+=16)c.fillRect(x,y,8,3)},[6,6])}),st,[(XT+1.25+XCT+.32)/2,HR-.006,0]);
const FPB=mk(box(XCB-.32+.75,.012,1.6),FPT.material,st,[(XCB-.32-.75)/2,-.006,0]);
// garis kuning di lantai depan ujung (penanda)
mk(box(.06,.002,1.2),YEL,st,[XT+1.35,HR+.002,0]);mk(box(.06,.002,1.2),YEL,st,[-.85,.002,0]);
/* ---------- pit atas: dinding, sproket, motor, gearbox, rantai penggerak ---------- */
const PIT=new THREE.Group();st.add(PIT);
const PW=Ms({color:0xbab6ad,roughness:.95,side:THREE.DoubleSide});
mk(box(XT+1.25-(XT-.75),.05,1.7),PW,PIT,[(XT+1.25+XT-.75)/2,HR-1.35,0]);mk(box(.05,1.35,1.7),PW,PIT,[XT+1.25,HR-.675,0]);mk(box(XT+1.25-(XT-.75),1.35,.05),PW,PIT,[(XT+1.25+XT-.75)/2,HR-.675,-.85]);
const PITF=mk(box(XT+1.25-(XT-.75),1.35,.05),PW,PIT,[(XT+1.25+XT-.75)/2,HR-.675,.85]);FRONT.push(PITF);
const PITB=new THREE.Group();st.add(PITB);
mk(box(1.4,.05,1.6),PW,PITB,[-.05,-1.3,0]);mk(box(.05,1.3,1.6),PW,PITB,[-.75,-.65,0]);mk(box(1.4,1.3,.05),PW,PITB,[-.05,-.65,-.8]);const PITBF=mk(box(1.4,1.3,.05),PW,PITB,[-.05,-.65,.8]);FRONT.push(PITBF);
// sproket roda gigi (2 sisi) + poros
function sprocket(cx,cy,teeth){const g=new THREE.Group();g.position.set(m(cx),m(cy),0);st.add(g);
 for(const z of[-1,1]){mk(cyl(RS-.01,RS-.01,.04,40).rotateX(PI/2),DSTL,g,[0,0,z*.56]);for(let i=0;i<teeth;i++){const a=i/teeth*2*PI;mk(box(.05,.035,.04),DSTL,g,[(RS+.008)*Math.cos(a),(RS+.008)*Math.sin(a),z*.56],[0,0,a])}
  mk(cyl(.07,.07,.06,20).rotateX(PI/2),STL,g,[0,0,z*.56])}
 mk(cyl(.045,.045,1.5,20).rotateX(PI/2),STL,g,[0,0,0]);return g}
const SPT=sprocket(XT,YT-RS,24),SPB=sprocket(XB,YB-RS,24);
// motor + gearbox + sproket kecil + rantai penggerak (sisi +z, di luar)
const MOT=new THREE.Group();st.add(MOT);MOT.position.set(m(XT+.78),m(HR-1.05),m(.25));
const MB=mk(box(.36,.3,.32,.02),Ms({color:0x2f5f8f,roughness:.45}),MOT,[0,0,0]);for(let i=0;i<6;i++)mk(box(.37,.012,.33),Ms({color:0x2a5582,roughness:.5}),MOT,[0,-.12+i*.048,0]);
const GB=mk(box(.26,.34,.24,.02),Ms({color:0x5d6670,roughness:.5,metalness:.3}),MOT,[0,.05,.33]);COL.solid(MB,null,'motor');COL.solid(GB,null,'gearbox');
const MSP=new THREE.Group();MOT.add(MSP);MSP.position.set(0,m(.05),m(.5));mk(cyl(.07,.07,.025,24).rotateX(PI/2),DSTL,MSP,[0,0,0]);for(let i=0;i<12;i++){const a=i/12*2*PI;mk(box(.025,.02,.025),DSTL,MSP,[.075*Math.cos(a),.075*Math.sin(a),0],[0,0,a])}
const BSP=new THREE.Group();SPT.add(BSP);BSP.position.set(0,0,m(.75));mk(cyl(.16,.16,.025,36).rotateX(PI/2),DSTL,BSP,[0,0,0]);for(let i=0;i<24;i++){const a=i/24*2*PI;mk(box(.03,.02,.025),DSTL,BSP,[.165*Math.cos(a),.165*Math.sin(a),0],[0,0,a])}
// rantai penggerak: loop dua lingkaran (motor r=.075 ↔ poros r=.165), dibuat sebagai titik-titik mata rantai yang berjalan
const DC0=V(XT+.78,HR-1.0,.75),DC1=V(XT,YT-RS,.75),DR0=.08,DR1=.17;
const DCH=new THREE.InstancedMesh(new THREE.BoxGeometry(m(.03),m(.012),m(.02)),CHAIN,90);DCH.frustumCulled=false;st.add(DCH);
const DCL=(()=>{/* loop rantai = selubung cembung dua lingkaran */const P=[];for(let i=0;i<96;i++){const a=i/96*2*PI;P.push([DC0.x+DR0*Math.cos(a),DC0.y+DR0*Math.sin(a)]);P.push([DC1.x+DR1*Math.cos(a),DC1.y+DR1*Math.sin(a)])}
 P.sort((a,b)=>a[0]-b[0]||a[1]-b[1]);const cr=(o,a,b)=>(a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0]);const lo=[],up=[];for(const p of P){while(lo.length>=2&&cr(lo[lo.length-2],lo[lo.length-1],p)<=0)lo.pop();lo.push(p)}
 for(let i=P.length-1;i>=0;i--){const p=P[i];while(up.length>=2&&cr(up[up.length-2],up[up.length-1],p)<=0)up.pop();up.push(p)}const H_=lo.slice(0,-1).concat(up.slice(0,-1));
 return new THREE.CatmullRomCurve3(H_.map(p=>V(m(p[0]),m(p[1]),m(.75))),true,'centripetal')})(),DCLL=DCL.getLength()/U;
function dchain(sh){const o=new THREE.Object3D();for(let i=0;i<90;i++){const v=(((i/90)+sh/DCLL)%1+1)%1;const p=DCL.getPointAt(v),tg=DCL.getTangentAt(v);o.position.copy(p);o.rotation.set(0,0,Math.atan2(tg.y,tg.x));o.updateMatrix();DCH.setMatrixAt(i,o.matrix)}DCH.instanceMatrix.needsUpdate=true}
/* ---------- rel ---------- */
// rel roda depan (rantai) & rel roda belakang (trailer) di dua sisi; lokus dihitung dari pathAt
const TR_OFF=[-.30,-.115];/* roda belakang relatif as (lokal anak tangga) */
function railPts(off,yo){const pts=[];for(let s=0;s<=LOOP;s+=.08){const p=pathAt(s),c=Math.cos(p.r),sn=Math.sin(p.r);pts.push(V(m(p.x+off[0]*c-off[1]*sn),m(p.y+off[0]*sn+off[1]*c+yo),0))}return new THREE.CatmullRomCurve3(pts,true)}
const RA=railPts([0,0],-.05),RB=railPts(TR_OFF,-.05);
const RAILS=[];for(const z of[-1,1]){RAILS.push(mk(new THREE.TubeGeometry(RA,900,m(.012),6,true),RAIL_A,st,[0,0,z*.56]));RAILS.push(mk(new THREE.TubeGeometry(RB,900,m(.012),6,true),RAIL_B,st,[0,0,z*.535]))}
/* ---------- anak tangga (instanced) ---------- */
const Gtr=box(.395,.045,1.0);Gtr.translate(m(-.1855),m(TOPY-.0225),0);
const Gri=new THREE.CylinderGeometry(m(.405),m(.405),m(.99),24,1,true,3*PI/2,PI/6).rotateX(PI/2);Gri.translate(m(.012),m(.048),0);
const Gyl=box(.395,.003,.05),Gyb=box(.03,.003,.9);/* garis kuning tepi samping & belakang */
const Gbr=box(.32,.03,.012);/* rangka samping */
const Gwh=cyl(.0375,.0375,.025,16).rotateX(PI/2);
const mkI=(g,mat,n)=>{const im=new THREE.InstancedMesh(g,mat,n);im.castShadow=im.receiveShadow=true;im.frustumCulled=false;st.add(im);return im};
const I_TR=mkI(Gtr,TREAD,NST),I_RI=mkI(Gri,Ms({color:0xa3a9b0,roughness:.4,metalness:.6,side:THREE.DoubleSide}),NST),I_YL=mkI(Gyl,YEL,NST*2),I_YB=mkI(Gyb,YEL,NST),I_BR=mkI(Gbr,DSTL,NST*2),I_WA=mkI(Gwh,WHL,NST*2),I_WB=mkI(Gwh,WHL,NST*2),I_AX=mkI(cyl(.012,.012,1.14,10).rotateX(PI/2),STL,NST);
for(let i=0;i<NST;i++)I_TR.setColorAt(i,new THREE.Color(0xffffff));
const I_CH=mkI(new THREE.BoxGeometry(m(.1),m(.03),m(.012)),CHAIN,NST*4*2);/* pelat rantai: 4 per anak tangga per sisi */
let HILITE=-1;const _o=new THREE.Object3D(),_m=new THREE.Matrix4();
function stepMat(p,dx,dy,dz,extraRz=0){const c=Math.cos(p.r),sn=Math.sin(p.r);_o.position.set(m(p.x+dx*c-dy*sn),m(p.y+dx*sn+dy*c),m(dz));_o.rotation.set(0,0,p.r+extraRz);_o.updateMatrix();return _o.matrix}
function placeSteps(S){
 for(let i=0;i<NST;i++){const p=pathAt(i*PITCH+S);
  I_TR.setMatrixAt(i,stepMat(p,0,0,0));I_RI.setMatrixAt(i,stepMat(p,0,0,0));I_AX.setMatrixAt(i,stepMat(p,0,0,0));
  I_YL.setMatrixAt(i*2,stepMat(p,-.1855,TOPY+.0015,.475));I_YL.setMatrixAt(i*2+1,stepMat(p,-.1855,TOPY+.0015,-.475));
  I_YB.setMatrixAt(i,stepMat(p,-.365,TOPY+.0015,0));
  for(const[k,z]of[[0,-.5],[1,.5]]){I_BR.setMatrixAt(i*2+k,stepMat(p,-.15,-.03,z,-.36));
   I_WA.setMatrixAt(i*2+k,stepMat(p,0,0,z*1.12));I_WB.setMatrixAt(i*2+k,stepMat(p,TR_OFF[0],TR_OFF[1],z*1.07))}
  I_TR.setColorAt(i,new THREE.Color(i===HILITE?0xffa040:0xffffff))}
 // pelat rantai: 4 mata per pitch, tiap mata di antara dua titik lintasan
 for(let j=0;j<NST*4;j++){const s0=j*.1+S,a=pathAt(s0),b=pathAt(s0+.1);const ang=Math.atan2(b.y-a.y,b.x-a.x);for(const[k,z]of[[0,-.56],[1,.56]]){_o.position.set(m((a.x+b.x)/2),m((a.y+b.y)/2),m(z+(j%2?.012:-.012)*Math.sign(z)));_o.rotation.set(0,0,ang);_o.updateMatrix();I_CH.setMatrixAt(j*2+k,_o.matrix)}}
 for(const im of[I_TR,I_RI,I_YL,I_YB,I_BR,I_WA,I_WB,I_AX,I_CH]){im.instanceMatrix.needsUpdate=true;if(im.instanceColor)im.instanceColor.needsUpdate=true}}
/* ---------- botol (K12): benda yang menekan sisir ---------- */
const BOT=new THREE.Group();st.add(BOT);{const pet=Ms({color:0x9fd6ee,roughness:.1,transparent:true,opacity:.7});
 mk(cyl(.032,.032,.17,20).rotateZ(PI/2),pet,BOT,[0,0,0]);mk(cyl(.014,.028,.04,16).rotateZ(PI/2),pet,BOT,[.105,0,0]);mk(cyl(.015,.015,.02,12).rotateZ(PI/2),Ms({color:0x1f6fd6}),BOT,[.135,0,0]);
 mk(cyl(.0325,.0325,.07,20).rotateZ(PI/2),Ms({color:0x2a9d5c,roughness:.5}),BOT,[-.01,0,0])}
COL.item(BOT,[-m(.085),0,0],[m(.145),0,0],m(.032),'botol');
const LAMP=mk(new THREE.SphereGeometry(m(.03),16,12),Ms({color:0x5a1010,emissive:0xff2020,emissiveIntensity:0}),st,[XCT+.85,HR+.95,.62]);mk(cyl(.035,.035,.03,16),STL,st,[XCT+.85,HR+.915,.62]);
/* ---------- maskot ---------- */
const AX0=XT+.25,AZ0=-1.4;
const aK=()=>{A.root.position.set(m(AX0),m(HR),m(AZ0));A.root.rotation.y=-PI/2+.35};/* di mezanin, samping ujung eskalator, menghadap eskalator */
const aKF=()=>{A.root.position.set(m(AX0),m(HR),m(AZ0));A.root.rotation.y=PI/2-.25};/* menghadap +x (ke mezanin), tanpa pagar di depan kamera */
const _q=V(0,0,0);
function pointArm(p,u,ex='happy',side=0){aK();A.gaze=p;A.act('idle',u+1,ex);A.root.updateMatrixWorld(true);
 const lp=A.root.worldToLocal(p.clone());const sd=side||(lp.x>=0?1:-1);const a=A.arms.find(q=>q.sd===sd);A.torso.updateMatrixWorld(true);
 const sp=a.sh.getWorldPosition(_q.set(0,0,0)).clone();const d=A.torso.worldToLocal(p.clone()).sub(A.torso.worldToLocal(sp)).normalize();
 const out=Math.asin(cl(sd*d.x,-.25,1)),fwd=cl(Math.atan2(d.z,-d.y),-.6,2.9);const e=eo(cl((u+1)/.45,0,1));
 a.sh.rotation.set(-lerp(.06,fwd,e),0,sd*lerp(.12,out,e));a.el.rotation.set(-lerp(.2,.06,e),0,0)}
const faceCU=()=>{const h=A.root.position.clone().add(V(0,m(1.62),0)),ry=A.root.rotation.y,f=V(Math.sin(ry),0,Math.cos(ry)),r=V(Math.cos(ry),0,-Math.sin(ry));return[h.clone().addScaledVector(f,m(3.4)).addScaledVector(r,m(.3)).add(V(0,-m(.25),0)),V(h.x,h.y-m(.35),h.z),39]};
const COMB=()=>Cm(XCT,HR,0);
/* ================= SAMPUL ================= */
const cov=new THREE.Scene();cov.add(new THREE.HemisphereLight(0xffffff,0x8a94a0,1.6));{const l=new THREE.DirectionalLight(0xffffff,2.3);l.position.set(m(2),m(4),m(5));cov.add(l)}
const CV=new THREE.Group();cov.add(CV);{// eskalator mini: 2 anak tangga datar + 6 berundak, pelat sisir & pelat lantai di ujung atas, kaca + pegangan hitam
 const rm=Ms({color:0xa3a9b0,roughness:.4,metalness:.6,side:THREE.DoubleSide});const P_=[];
 for(let i=0;i<8;i++){const x=i<2?-i*.4:-.4-(i-1)*.346,y=i<2?0:-(i-1)*.2;P_.push([x,y]);const g=new THREE.Group();CV.add(g);g.position.set(m(x),m(y),0);
  mk(Gtr,TREAD,g,[0,0,0]);mk(Gri,rm,g,[0,0,0]);mk(Gyl,YEL,g,[-.1855,TOPY+.0015,.475]);mk(Gyl,YEL,g,[-.1855,TOPY+.0015,-.475]);mk(Gyb,YEL,g,[-.365,TOPY+.0015,0])}
 for(let i=0;i<48;i++)mk(box(.06,.008,.009),YEL,CV,[.05,TOPY+.008,-.47+i*.02],[0,0,.18]);
 mk(box(.26,.012,1.0),STL,CV,[.21,TOPY+.025,0],[0,0,.06]);mk(box(.9,.012,1.1),STL,CV,[.78,TOPY+.035,0]);
 const sh=new THREE.Shape(),top=[[1.1,.95],[-.4,.95],...P_.slice(2).map(p=>[p[0],p[1]+.95])],bot=[[1.1,.2],[-.4,.2],...P_.slice(2).map(p=>[p[0],p[1]+.2])];
 sh.moveTo(m(top[0][0]),m(top[0][1]));top.forEach(p=>sh.lineTo(m(p[0]),m(p[1])));for(let i=bot.length-1;i>=0;i--)sh.lineTo(m(bot[i][0]),m(bot[i][1]));
 mk(new THREE.ShapeGeometry(sh),new THREE.MeshStandardMaterial({color:0xc9d2da,roughness:.35,metalness:.5,side:THREE.DoubleSide}),CV,[0,0,-.6]);/* balustrade sampul padat (kaca tak terlihat di sampul transparan) */
 mk(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(top.map(p=>V(m(p[0]),m(p[1]+.04),0))),60,m(.04),10),BLK,CV,[0,0,-.6]);
 const sk=new THREE.Shape(),t2=top.map(p=>[p[0],p[1]-.81]),b2=bot.map(p=>[p[0],p[1]-.3]);sk.moveTo(m(t2[0][0]),m(t2[0][1]));t2.forEach(p=>sk.lineTo(m(p[0]),m(p[1])));for(let i=b2.length-1;i>=0;i--)sk.lineTo(m(b2[i][0]),m(b2[i][1]));
 mk(new THREE.ShapeGeometry(sk),STL,CV,[0,0,-.52]).material.side=THREE.DoubleSide}
CV.rotation.set(.1,.62,0);CV.position.set(m(.6),m(.5),0);
function coverPose(){cam.position.copy(Cm(-.4,1.0,8.4));cam.fov=36;cam.near=m(.05);cam.far=m(30);cam.updateProjectionMatrix();cam.lookAt(Cm(-.45,-.05,0))}

/* ================= shot ================= */
const SETS={st};const GR={st:()=>m(HR)};
function useSet(name,withA){const s=SETS[name];if(withA&&A.root.parent!==s)s.add(A.root);if(!withA&&A.root.parent)A.root.parent.remove(A.root);return s}
const SHL=[];const S=(i,f,o)=>SHL.push(Object.assign({i,f},o));
const camA=()=>[Cm(XT-4.3,HR+2.7,-3.6),Cm(XT+.05,HR+.35,-.75),48];/* pembuka: dari mezanin, ujung atas + maskot kanan bawah */
// K1 hook
S(0,0,{a:1,cam:(u)=>{pointArm(COMB(),u,'happy');return camA()}});
S(0,.5,{cam:(u)=>[Cm(XCT-.9+u*.05,HR+.55,.75),Cm(XCT+.05,HR-.05,0),40]});
// K2 eskalator utuh di stasiun
S(1,0,{cam:(u)=>[Cm(-3.2+u*.12,1.7,6.2),Cm(4.8,2.9,0),52],fx:(u)=>{FX.label('Eskalator naik',Cm(6.6,treadY(6.6)+1.2,.6),u-.4,150,-110);FX.label('30°',Cm(3.2,treadY(3.2)-.4,.7),u-1.4,-150,110)}});
// K3 potongan: dua pasang roda, dua rel
S(2,0,{cut:1,hl:1,cam:(u)=>[Cm(5.2-u*.08,treadY(5.4)+.25,2.6),Cm(5.4,treadY(5.4)-.25,0),36],fx:(u)=>{FX.label('Roda depan',Cm(5.95,treadY(5.95)-TOPY,.56),u-.5,150,-110);FX.label('Roda belakang',Cm(5.35,treadY(5.35)-.19,.535),u-1.6,-150,110)}});
// K4 rantai menarik roda depan
S(3,0,{cut:1,hl:1,cam:(u)=>[Cm(6.4,treadY(6.4)-.05,1.45),Cm(6.6,treadY(6.6)-.12,.5),34],fx:(u)=>{FX.label('Rantai',Cm(6.75,treadY(6.75)-TOPY,.58),u-.4,150,-110)}});
// K5 bagian miring: rel beda tinggi → undakan
S(4,0,{cut:1,hl:1,cam:(u)=>[Cm(6.2+u*.1,treadY(6.2)+.4,3.4),Cm(6.2,treadY(6.2)-.15,0),40],fx:(u)=>{FX.label('Rel roda depan',Cm(5.6,treadY(5.6)-TOPY-.05,.62),u-.4,-150,110);FX.label('Rel roda belakang',Cm(6.9,treadY(7.2)-TOPY-.17,.535),u-1.6,150,-110)}});
// K6 ujung atas: rel sejajar → datar
S(5,0,{cut:1,hl:1,cam:(u)=>[Cm(X4-.3+u*.08,YT+.45,3.0),Cm(X4+.2,YT-.05,0),40]});
// K7 pelat sisir: gigi di alur
S(6,0,{cam:(u)=>[Cm(XCT-.55+u*.03,HR+.32,.55),Cm(XCT+.02,HR-.02,.1),34],fx:(u)=>{FX.label('Pelat sisir',Cm(XCT+.05,HR,.35),u-.4,150,-110)}});
// K8 pit atas: motor + roda gigi
S(7,0,{cut:1,cam:(u)=>[Cm(XT+.45+u*.04,HR-.45,3.3),Cm(XT+.4,HR-.8,.4),46],fx:(u)=>{FX.label('Motor',Cm(XT+.78,HR-.9,.4),u-.4,150,-110);FX.label('Roda gigi',Cm(XT-.2,YT-RS+.1,.6),u-1.3,-150,-110)}});
// K9 terbalik di sproket atas (sorot 1 anak tangga)
S(8,0,{cut:1,hlStep:'top',cam:(u)=>[Cm(XT-.4,HR-.45,3.2),Cm(XT-.6,HR-.6,0),44]});
// K10 sproket bawah: muncul lagi
S(9,0,{cut:1,hlStep:'bot',cam:(u)=>[Cm(.2,-.15,3.3),Cm(.35,-.35,0),44]});
// K11 pegangan tangan
S(10,0,{cam:(u)=>[Cm(6.8-u*.06,treadY(6.8)+1.55,2.0),Cm(5.6,treadY(5.6)+.9,.6),40],fx:(u)=>{FX.label('Pegangan tangan',Cm(5.9,treadY(5.9)+HRY,.6),u-.4,150,-110)}});
// K12 botol menekan sisir → berhenti
S(11,0,{bot:1,cam:(u)=>[Cm(XCT-.75,HR+.45,.95),Cm(XCT,HR-.03,.05),36],fx:(u,T,t)=>{if(t>T_STOP)FX.chip('Eskalator berhenti',Cm(XCT,HR+.25,0),t-T_STOP,'bad')}});
// K13 garis kuning (maskot menunjuk)
S(12,0,{a:1,cam:(u)=>{pointArm(Cm(XCT-1.2,HR-.1,.45),u,'normal');return camA()},fx:(u)=>{FX.label('Garis kuning',Cm(XCT-1.0,treadY(XCT-1.0),.47),u-.5,-150,-110)}});
// K14 SELAMAT
S(13,0,{a:1,cam:(u)=>{aKF();A.gaze=null;A.act('celebrate',u,'happy');return faceCU()},fx:(u)=>{FX.confetti(u);FX.boom('SELAMAT!',{x:540,y:620},nsh(u-.2),'#2f6bff',2.76,140)}});
S(13,.5,{a:1,cam:(u)=>{aKF();A.gaze=null;A.act('celebrate',u+1.4,'happy');return[Cm(AX0+3.9,HR+1.5,AZ0-1.4),Cm(AX0,HR+.9,AZ0),46]},fx:(u)=>{FX.confetti(u+1.4)}});
// K15 CTA (komposisi = pembuka)
S(14,0,{a:1,loop:1,cam:(u)=>{pointArm(COMB(),u,'happy');return camA()}});

/* ================= render(t) ================= */
SHL.forEach(s=>{s.t0=s.f?ST[s.i]+s.f*DUR[s.i]:(s.i===0?0:ST[s.i])});SHL.forEach((s,k)=>{s.t1=k<SHL.length-1?SHL[k+1].t0:TOTAL});
const lineAt=t=>{for(let i=N-1;i>=0;i--)if(t>=ST[i]-.03)return i;return 0};
const nsh=v=>v<0?v:v+.36;
// waktu berhenti: botol (tengah tapak anak tangga BI) menyentuh ujung sisir tepat pada T_STOP (dalam jendela 1,6–2,6 s shot K12)
const K12=SHL.find(s=>s.bot);const BDX=-.2;/* pusat botol relatif as; depan botol = BDX+.145 */
const sC=(()=>{let lo=0,hi=LC;for(let i=0;i<50;i++){const mi=(lo+hi)/2;if(carry(mi)[0]<XCT-(BDX+.145)-.004)lo=mi;else hi=mi}return lo})();
let BI=0;{const w0=(K12.t0+1.6)*V0;for(let i=0;i<NST;i++){let d=((sC-i*PITCH-w0)%LOOP+LOOP)%LOOP;if(d<=PITCH+1e-9){BI=i;T_STOP=(w0+d)/V0;break}}}
T_GO=SHL.find(s=>s.i===12).t0+.2;
// anak tangga yang disorot: yang sedang di sproket atas / bawah di tengah shot
function hlIndex(which,tm){const S0=S_(tm),target=which==='top'?LC+PI*RS*.5:2*LC+PI*RS+PI*RS*.5;return((Math.round((target-S0)/PITCH)%NST)+NST)%NST}
function render(t){t=cl(t,0,TOTAL-1e-3);
 let k=SHL.findIndex(s=>t>=s.t0&&t<s.t1);if(k<0)k=SHL.length-1;const sh_=SHL[k],T=sh_.t1-sh_.t0;let u=t-sh_.t0;if(sh_.loop)u=.4-(T-u);
 const sc=useSet('st',!!sh_.a);A.gaze=null;
 const Sx=Math.round(S_(t)*2000)/2000;/* kuantisasi 0,5 mm (determinisme) */
 HILITE=sh_.hlStep?hlIndex(sh_.hlStep,sh_.t0+T*.55):-1;placeSteps(Sx);
 // pegangan: tanda bergerak (sama cepat)
 {let j=0;for(const z of[-1,1])for(let i=0;i<40;i++){const v_=((i/40+Sx/HRL)%1+1)%1;const p=HRC.getPointAt(v_),tg=HRC.getTangentAt(v_);_o.position.set(p.x,p.y,m(z*.6));_o.rotation.set(0,0,Math.atan2(tg.y,tg.x));_o.updateMatrix();HMK.setMatrixAt(j++,_o.matrix)}HMK.instanceMatrix.needsUpdate=true}
 // sproket & motor berputar sesuai gerak rantai
 SPT.rotation.z=-Sx/RS;SPB.rotation.z=-Sx/RS;MSP.rotation.z=-Sx/RS*(.165/.075);dchain(Sx*(.165/RS));
 // potongan (cutaway): sembunyikan panel depan
 const cut=!!sh_.cut;FRONT.forEach(o=>o.visible=!cut);SLF.visible=true;
 // sorot rel
 RAIL_A.color.set(sh_.hl?0xff8a1e:0x8a8f96);RAIL_B.color.set(sh_.hl?0x1ec8ff:0x8a8f96);RAIL_A.emissive.set(sh_.hl?0x552200:0);RAIL_B.emissive.set(sh_.hl?0x003a55:0);
 // botol
 BOT.visible=!!sh_.bot;if(sh_.bot){const p=pathAt(BI*PITCH+Sx);BOT.position.set(m(p.x+BDX),m(p.y+TOPY+.032),m(.05));BOT.rotation.set(0,0,0)}
 const stopped=t>T_STOP+.05&&t<T_GO;LAMP.material.emissiveIntensity=stopped&&sh_.bot?Math.round((.6+.4*Math.sin(t*12))*20)/20*2:0;
 CB_T.body.rotation.z=Math.atan2(HR-CB_T.yTip,.26)+(stopped&&sh_.bot?.025:0);
 let [pos,tg,fov]=sh_.cam(u,T);cam.position.copy(pos);cam.fov=fov||40;cam.near=m(.02);cam.far=m(400);cam.updateProjectionMatrix();cam.lookAt(tg);autoNear(cam,tg,U);
 sh_.cam(u,T);
 LQ.update(t);
 if(window.__cover){coverPose();R.setClearColor(0,0);R.render(cov,cam);FX.begin();FX.end();return}
 R.render(sc,cam);
 FX.begin();
 checkCast(THREE,C,sc,GR.st,{U,t,shot:k});
 COL.check(sc,cam,{t,shot:k,ground:(x,z)=>{const X=x/U,Z=z/U;if(Math.abs(Z)<.7&&X>XB-1&&X<XT+1.3)return m(Math.min(treadY(cl(X,XB,XT))-.01,X>XT-.6?HR:0)-.2);return m(X>XT-.6?HR:0)}});
 if(A.root.parent===sc){const tp=[];for(const x_ of[-8,8])for(const y_ of[2,21])for(const z_ of[-5,5])tp.push(A.torso.localToWorld(V(x_,y_,z_)));FX.avoidPts(tp,6);
 const hc=A.H.head.localToWorld(V(0,0,0)),Rw=A.H.head.localToWorld(V(A.H.R,0,0)).distanceTo(hc),cr=V(1,0,0).applyQuaternion(cam.quaternion),cu=V(0,1,0).applyQuaternion(cam.quaternion);
 FX.avoidPts([hc.clone().addScaledVector(cr,-1.2*Rw),hc.clone().addScaledVector(cr,1.2*Rw),hc.clone().addScaledVector(cu,1.45*Rw),hc.clone().addScaledVector(cu,-1.3*Rw)],18,true);const ep=[];for(const x_ of[-7,-1.5])for(const y_ of[13,19])ep.push(A.torso.localToWorld(V(x_,y_,5)));FX.avoidPts(ep,8,true)}
 const li=lineAt(t),lu=t-ST[li];
 FX.stage(D.problems[li],li===0?D.hook:D.chips[li],li===0?'*':D.stageKeys[li],lu,DUR[li]+.3);
 FX.karaoke(L[li],D.keys[li],cl(lu/DUR[li],0,1));
 if(sh_.fx)sh_.fx(u,T,t);
 FX.flash(u,k>0?.18:0);FX.end()}
window.__dbg={A,C,U,pathAt,S_,BI,T_STOP};window.__COL=COL;window.__C=C;window.__SH=SHL.map(s=>[s.t0,s.t1,s.i,'st']);window.__render=render;window.__TOTAL=TOTAL;render(0);window.__ready=1;
</script></body></html>
