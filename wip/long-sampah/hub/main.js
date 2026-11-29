
/* ================= MARKAS ZUNOLOOP (16:9): meja 8 maket "Sampah Jadi Berguna" ================= */
const hub=new THREE.Scene();hub.background=new THREE.Color(0x2a3550);hub.add(new THREE.HemisphereLight(0xfff2e0,0x6a5a4a,1.2));
{const l=new THREE.DirectionalLight(0xffe8cc,1.4);l.position.set(m(2),m(4.5),m(4));l.castShadow=true;l.shadow.mapSize.set(2048,2048);Object.assign(l.shadow.camera,{left:-m(7),right:m(7),top:m(6),bottom:-m(6)});hub.add(l)}
mk(box(14,4,11),Ms({color:0xe4d8c4,roughness:.9,side:THREE.BackSide}),hub,[0,2,0]).castShadow=false;
mk(new THREE.PlaneGeometry(m(13.8),m(10.8)).rotateX(-PI/2),Ms({...PO,color:0xffffff,roughness:.8,map:ctex(256,256,(c,w,h)=>{c.fillStyle='#a8825c';c.fillRect(0,0,w,h);c.strokeStyle='rgba(70,45,25,.28)';for(let i=0;i<8;i++){c.beginPath();c.moveTo(0,i*32);c.lineTo(w,i*32);c.stroke()}},[5,4])}),hub,[0,.02,0]);
// dinding belakang: rak + poster logo-less + jendela senja
for(const y of[1.3,2.0,2.7])mk(box(4.2,.05,.35),Ms({color:0x6a4a32}),hub,[-3.6,y,-5.3]);
for(let i=0;i<9;i++)mk(box(.18+hash(i)*.1,.3+hash(i+.3)*.2,.25),Ms({color:[0x2f6bd6,0xe76f51,0xe9c46a,0x2a9d8f,0x8a5cd6][i%5]}),hub,[-5.4+i*.42,1.47+(i%3)*.7,-5.3]);
mk(new THREE.PlaneGeometry(m(2.6),m(1.5)),new THREE.MeshBasicMaterial({map:sky('#3a4a7a','#e89a6a'),toneMapped:false}),hub,[3.2,2.2,-5.48]);
for(const y of[1.43,2.97])mk(box(2.8,.08,.1),Ms({color:0xf4f4f0}),hub,[3.2,y,-5.44]);mk(box(.08,1.6,.1),Ms({color:0xf4f4f0}),hub,[3.2,2.2,-5.44]);
for(let i=0;i<3;i++)mk(box(1.2,.04,.04),Ms({color:0xffffff,emissive:0xfff2d0,emissiveIntensity:.9}),hub,[-3+i*3,3.9,-1]);
// meja panjang
const TABLE=mk(box(6.6,.08,1.5,.02),Ms({color:0x7a5236,roughness:.55}),hub,[0,.86,0]);COL.solid(TABLE,null,'meja');
for(const x of[-3.1,3.1])for(const z of[-.6,.6])mk(box(.08,.82,.08),DSTEEL,hub,[x,.41,z]);
// 8 alas maket bernomor
const MX=i=>-2.8+i*.8;const PEDS=[];
const numTex=n=>ctex(128,64,(c,w,h)=>{c.fillStyle='#0b1b33';c.fillRect(0,0,w,h);c.fillStyle='#ffd23a';c.font='bold 48px Inter,Arial';c.textAlign='center';c.textBaseline='middle';c.fillText('#'+n,w/2,h/2+2)});
for(let i=0;i<8;i++){const g=new THREE.Group();g.position.set(m(MX(i)),m(.9),0);hub.add(g);mk(cyl(.3,.32,.06,32),Ms({color:0xf2efe8,roughness:.6}),g,[0,.03,0]);
 const pl=mk(new THREE.PlaneGeometry(m(.16),m(.08)),new THREE.MeshBasicMaterial({map:numTex(i+1),toneMapped:false}),g,[0,.03,.317]);pl.rotation.x=-.25;PEDS.push(g)}
const TOP=.06; /* tinggi permukaan alas di atas grup */
const C_SEA_H=0x14528f;/* laut biru tua (R11) */
// 1 bukit sampah + pipa + pembangkit
{const g=PEDS[0];const hill=mk(new THREE.SphereGeometry(m(.24),32,16,0,2*PI,0,PI/2),Ms({color:0x8f9a5a,roughness:1}),g,[0,TOP,0],null,[1,.5,1]);
 mk(cyl(.012,.012,.12,8),DSTEEL,g,[-.06,TOP+.14,.02]);mk(box(.12,.07,.08),Ms({color:0xe4ded0}),g,[.18,TOP+.035,.12]);mk(cyl(.012,.012,.14,8),Ms({color:0xbfc4c8}),g,[.22,TOP+.14,.12]);
 mk(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([Cm(-.06,TOP+.08,.02),Cm(.06,TOP+.06,.1),Cm(.13,TOP+.03,.12)]),16,m(.008),6),Ms({color:0xe6b422}),g)}
// 2 jalan plastik
{const g=PEDS[1];mk(box(.44,.03,.18),Ms({color:0x4a4c50,roughness:.9}),g,[0,TOP+.015,0]);for(let i=0;i<3;i++)mk(box(.06,.004,.012),Ms({color:0xf2f2f2}),g,[-.14+i*.14,TOP+.032,0]);
 for(let i=0;i<9;i++)mk(box(.03,.012,.03),Ms({color:[0xe23a3a,0x2f8ad6,0xf2c230,0x3a9a4a,0xf2f2f2][i%5]}),g,[-.18+hash(i)*.36,TOP+.006,.12+hash(i+.7)*.06],[0,i,0])}
// 3 botol kaca + pasir
{const g=PEDS[2];const gl=Ms({color:0x3f8a4a,roughness:.15,metalness:.1});mk(cyl(.045,.045,.16,20),gl,g,[-.07,TOP+.08,0]);mk(cyl(.018,.04,.05,20),gl,g,[-.07,TOP+.185,0]);mk(cyl(.016,.016,.04,12),gl,g,[-.07,TOP+.23,0]);
 mk(new THREE.ConeGeometry(m(.11),m(.08),24),Ms({color:0xe6d6b4,roughness:1}),g,[.1,TOP+.04,.02])}
// 4 styrofoam + ulat
{const g=PEDS[3];mk(box(.22,.1,.15),Ms({color:0xf6f6f2,roughness:.9}),g,[0,TOP+.05,0]);for(let i=0;i<7;i++)mk(new THREE.SphereGeometry(m(.014),10,8),Ms({color:0xc99a52,roughness:.6}),g,[-.05+i*.017,TOP+.112,.02+Math.sin(i*.8)*.012])}
// 5 cangkir kopi + bus merah
{const g=PEDS[4];mk(cyl(.045,.04,.07,20),Ms({color:0xf6f4ee}),g,[-.12,TOP+.035,.04]);mk(cyl(.04,.04,.005,20),Ms({color:0x4a2c18}),g,[-.12,TOP+.068,.04]);
 const bus=new THREE.Group();bus.position.set(m(.08),m(TOP),m(-.02));g.add(bus);COL.item(bus,[-m(.1),m(.07),0],[m(.1),m(.07),0],m(.04),'bus-maket');mk(box(.24,.13,.09,.01),Ms({color:0xd23a2a,roughness:.5}),bus,[0,.075,0]);for(const y of[.06,.115])mk(box(.2,.025,.092),Ms({color:0x2a3a4a}),bus,[0,y,0]);for(const x of[-.08,.08])for(const z of[-.046,.046])mk(cyl(.02,.02,.012,12).rotateX(PI/2),Ms({color:0x15171a}),bus,[x,.02,z])}
// 6 piring laut + tabung rambut + minyak
{const g=PEDS[5];mk(cyl(.26,.26,.02,32),Ms({color:C_SEA_H,roughness:.2}),g,[0,TOP+.01,0]);const tb=mk(new THREE.CapsuleGeometry(m(.025),m(.26),6,12).rotateZ(PI/2),Ms({color:0x5a3a22,roughness:1}),g,[0,TOP+.035,.02]);
 mk(new THREE.SphereGeometry(m(.07),20,10),Ms({color:0x15171a,roughness:.15}),g,[-.1,TOP+.018,-.1],null,[1.4,.08,1])}
// 7 piring laut + gumpalan minyak + bakteri
{const g=PEDS[6];mk(cyl(.26,.26,.02,32),Ms({color:C_SEA_H,roughness:.2}),g,[0,TOP+.01,0]);mk(new THREE.SphereGeometry(m(.09),20,10),Ms({color:0x15171a,roughness:.15}),g,[0,TOP+.03,0],null,[1.3,.35,1])}
/*butiran: bakteri (mikroba) di sekitar gumpalan minyak*/const BAC=dots(hub,24,new THREE.CapsuleGeometry(m(.006),m(.014),4,8),Ms({color:0x3fbf5f,roughness:.4}));
// 8 gajah + tumpukan kertas
{const g=PEDS[7];const el=new THREE.Group();el.position.set(m(-.06),m(TOP),0);el.rotation.y=.5;g.add(el);const gr=Ms({color:0x8a8f96,roughness:.8});
 mk(new THREE.SphereGeometry(m(.08),20,14),gr,el,[0,.13,0],null,[1.3,1,1]);mk(new THREE.SphereGeometry(m(.05),16,12),gr,el,[.11,.16,0]);mk(cyl(.012,.018,.1,10),gr,el,[.15,.1,0],[0,0,.3]);
 for(const z of[-.025,.025])mk(new THREE.SphereGeometry(m(.035),12,8),gr,el,[.1,.17,z*1.9],null,[.3,1,1]);for(const x of[-.06,.06])for(const z of[-.04,.04])mk(cyl(.018,.018,.08,10),gr,el,[x,.04,z]);
 for(let i=0;i<5;i++)mk(box(.12,.004,.09),Ms({color:0xd8c6a0,roughness:1}),g,[.15,TOP+.002+i*.005,.06],[0,i*.08,0])}
// maskot di ujung kanan meja (semua maket di sebelah kanannya → tangan kanan menunjuk)
/* maskot berdiri di ujung meja dekat maket #8, badan serong ke arah meja (revisi Ari 29 Nov: posisi & tunjukan harus mendukung narasi) */
/* Maskot berpindah ke maket yang sedang dibahas (berjalan di belakang meja), lalu menunjuk. Posisi = fungsi waktu video (deterministik). */
let curT=0;const SP=1.9/* m/s */;
const STN=k=>k<0?[3.65,-.55,-.55]:[MX(k)+.42,-1.15,.15];/* [x,z,hadap] ; -1 = ujung meja dekat #8 */
const MOVES=[];/* {t0,k} berpindah ke stasiun k mulai t0 — diisi setelah naskah dibaca */
function placeA(t){let k=-1,from=-1,t0=-1e9;for(const mv of MOVES){if(t>=mv.t0){from=k;k=mv.k;t0=mv.t0}}
 const a=STN(from),b=STN(k),dist=Math.hypot(b[0]-a[0],b[1]-a[1]),dur=Math.max(1.2,dist/SP*(dist>3?1.05:1.5)),u=t-t0;
 if(u<dur&&dist>.05){const sm=q=>{q=cl(q,0,1);return q*q*(3-2*q)},x=u/dur,f=sm(x),v=Math.max(dist*(f-sm((u-1/15)/dur))*15,dist*(f-sm((u-1/30)/dur))*30);/* kecepatan mundur 2 frame = cara cek render *//* mulai & berhenti pelan; pose jalan hanya saat benar-benar bergerak (R26) */A.root.position.set(m(lerp(a[0],b[0],f)),0,m(lerp(a[1],b[1],f)));A.root.rotation.y=Math.atan2(b[0]-a[0],b[1]-a[1]);return{walk:v>.3?1:0,turn:1}}
 const yw=Math.atan2(b[0]-a[0],b[1]-a[1]),tu=cl((u-dur)/.35,0,1);A.root.position.set(m(b[0]),0,m(b[1]));A.root.rotation.y=dist>.05?lerp(yw,b[2],e3(tu)):b[2];return{walk:0,turn:dist>.05&&tu<1?1:0,k}}
const aK=()=>placeA(curT);
/* tunjuk benda: pilih lengan yang di sisi benda, lengan lurus tepat mengarah ke benda (bukan pose tetap) */
const _q=V(0,0,0);
function pointArm(p,u,ex='happy'){const st=aK();if(st.walk){A.gaze=null;A.act('walk',curT,ex);return}if(st.turn){A.gaze=p;A.act('idle',curT,ex);return}A.gaze=p;A.act('idle',u+1,ex);A.root.updateMatrixWorld(true);
 const lp=A.root.worldToLocal(p.clone());const sd=lp.x>=0?1:-1;const a=A.arms.find(q=>q.sd===sd);
 A.torso.rotation.y+=cl(Math.atan2(lp.x,lp.z)*.25,-.3,.3);A.torso.updateMatrixWorld(true);
 const sp=a.sh.getWorldPosition(_q.set(0,0,0)).clone();const tl=A.torso.worldToLocal(p.clone()),sl=A.torso.worldToLocal(sp);const d=tl.sub(sl).normalize();
 if(d.z<-.15){A.act('idle',u+1,ex);return}/* benda di belakang badan: jangan memaksa sendi */
 const out=Math.asin(cl(sd*d.x,-.25,1)),fwd=cl(Math.atan2(d.z,-d.y),-.6,2.6);const e=eo(cl((u+1)/.45,0,1));
 a.sh.rotation.set(-lerp(.06,fwd,e),0,sd*lerp(.12,out,e));a.el.rotation.set(-lerp(.2,.06,e),0,0)}
const camA=()=>[Cm(.5,1.9,6.2),Cm(.5,1.05,-.3),46];
const tgtM=i=>gwL(PEDS[i],0,TOP+.1,0);
const pointAt=(i,u)=>pointArm(tgtM(i),u);
const sweep=(u,T)=>{const f=cl(u/(T*.85),0,1);const a=tgtM(0),b=tgtM(7);pointArm(a.clone().lerp(b,e3(f)),u)};

/* ================= render ================= */
const SETS={hub};const GR={hub:()=>m(.02)};
function useSet(name,withA){const s=SETS[name];if(withA&&A.root.parent!==s)s.add(A.root);if(!withA&&A.root.parent)A.root.parent.remove(A.root);return s}
const headW=()=>{A.root.updateMatrixWorld(true);return A.head.localToWorld(V(0,m(.32),0))};
const faceCU=()=>{const h=headW(),ry=A.root.rotation.y,f=V(Math.sin(ry),0,Math.cos(ry));return[h.clone().addScaledVector(f,m(3.2)).add(V(0,-m(.25),0)),V(h.x,h.y-m(.4),h.z),36]};
const gwL=(g,x,y,z)=>{g.updateMatrixWorld(true);return g.localToWorld(Cm(x,y,z))};
const SHL=[];const S=(i,f,o)=>SHL.push(Object.assign({i,f},o));
const QZ=[['4.000 rumah','40.000 rumah',1],['10 kilo','1 ton',1],['30 kilo','1,4 ton',1],['1 pil','1 gelas',0],['1 bus setahun','100 bus sehari',0],['0,8 gram','8 kilo',0],['3 hari','3 tahun',0],['10 lembar','100 lembar',1]];
/* kamera selalu bergerak (revisi Ari 29 Nov): orbit pelan + dorong masuk */
const orb=(p,r,h,a)=>p.clone().add(Cm(Math.sin(a)*r,h,Math.cos(a)*r));
/* dua-subjek: maket di depan, maskot utuh di belakangnya menunjuk */
const closeM=(i,u=0)=>{const p=tgtM(i);return[orb(p,2.15-u*.07,.62,-.28+u*.06),p.clone().add(Cm(.15,.2,-.35)),40]};
const medM=(i,u)=>{const p=tgtM(i);const e=e3(cl(u/1.6,0,1));return[p.clone().add(Cm(lerp(1.6,.7,e),lerp(1.3,.8,e),lerp(3.4,2.3,e))),p.clone().add(Cm(lerp(.6,.2,e),.05,0)),40]};
const quiz=(k,u,ans)=>{const q=QZ[k];FX.chip(q[0],{x:430,y:250},u-.3,ans?(q[2]===0?'good':'bad'):'info');FX.chip(q[1],{x:1490,y:250},u-.6,ans?(q[2]===1?'good':'bad'):'info')};
// fraksi kata "Nomor …" dalam kalimat jawaban → pindah ke maket berikutnya
const fN=i=>{const w=L[i].split(/\s+/);const j=w.findIndex(x=>/^nomor$/i.test(x)||/^Kalau$/.test(x));return j<0?.5:Math.max(.25,j/w.length)};
// K0 cuplikan (diganti montase saat perakitan) + K1 pembuka markas
const fW=(i,word)=>{const w=L[i].split(/\s+/);const j=w.findIndex(x=>x.toLowerCase().startsWith(word));return j<0?.5:j/w.length};
S(0,0,{a:1,cam:(u)=>{pointAt(0,u);const p=tgtM(0);return[orb(p,lerp(1.6,.9,cl(u/2,0,1)),lerp(.25,.5,cl(u/2,0,1)),-.9+u*.45),p,36]}});
S(0,fW(0,'botol'),{a:1,cam:(u)=>{pointAt(2,u);const p=tgtM(2);return[orb(p,.9+u*.05,.18+u*.06,.9-u*.5),p.clone().add(Cm(0,.04,0)),36]}});
S(0,fW(0,'sampai'),{a:1,cam:(u)=>{pointAt(7,u);const p=tgtM(7);const e=e3(cl(u/2.2,0,1));return[orb(p,lerp(2.4,1.5,e),lerp(.9,.55,e),lerp(-.15,-.55,e)),p.clone().add(Cm(.15,.32,0)),40]}});
S(1,0,{a:1,cam:(u,T)=>{sweep(u,T);const e=e3(cl(u/(T*.95),0,1));return[Cm(lerp(-2.6,.4,e),lerp(1.05,2.3,e),lerp(1.4,6.4,e)),Cm(lerp(-1.6,.6,e),lerp(.95,1.05,e),lerp(0,-.3,e)),lerp(36,46,e)]}});
S(1,fW(1,'yang')>.5?fW(1,'yang'):.62,{a:1,cam:(u,T)=>{pointAt(7,u);A.gaze=null;const h=headW(),e=e3(cl(u/(T*.9),0,1));return[h.clone().add(Cm(lerp(-1.8,-.9,e),lerp(-.2,-.25,e),lerp(3.6,2.0,e))),h.clone().add(Cm(-.3,-.35,0)),38]}});
// tiap bab: "Nomor k" → tunjuk maket k; tebakan → close-up + 2 pilihan; jawaban di awal kalimat berikutnya
const BAB=[[2,3],[4,5],[6,7],[9,9],[10,11],[12,13],[14,15],[16,17]];/* [kalimat 'Nomor', kalimat tebakan] */
BAB.forEach(([ln,lq],k)=>{
 if(k>0&&k!==3){S(ln,0,{a:1,cam:(u)=>{pointAt(k-1,u);return closeM(k-1,u)},fx:(u)=>quiz(k-1,u,true)});S(ln,fN(ln),{a:1,cam:(u)=>{pointAt(k,u);return medM(k,u)}})}
 else if(k===0)S(ln,0,{a:1,cam:(u,T)=>{pointAt(k,u);A.root.updateMatrixWorld(true);const r=A.root.position.clone(),e=e3(cl(u/T,0,1));return[r.clone().add(Cm(lerp(-2.2,-1.2,e),1.45,lerp(2.9,2.6,e))),r.clone().add(Cm(-.3,1.05,.1)),42]}});
 if(k===3){S(ln,0,{a:1,cam:(u)=>{pointAt(k,u);return medM(k,u)}});S(ln,.45,{a:1,cam:(u)=>{pointAt(k,u);return closeM(k,u)},fx:(u)=>quiz(k,u,false)})}
 else S(lq,0,{a:1,cam:(u)=>{pointAt(k,u);return closeM(k,u)},fx:(u)=>quiz(k,u,false)})});
// subscribe di tengah (kalimat 8): jawaban #3 lalu ajakan
S(8,0,{a:1,cam:(u)=>{pointAt(2,u);return closeM(2,u)},fx:(u)=>quiz(2,u,true)});
S(8,.42,{a:1,cam:(u)=>{aK();A.gaze=null;A.act('wave',u+1,'happy');return faceCU()},fx:(u)=>FX.boom('SUBSCRIBE!',{x:1380,y:420},u-.3,'#ff3b3b',2.2,110)});
// penutup: jawaban #8 → rangkuman semua maket → Selamat → ajakan
S(18,0,{a:1,cam:(u)=>{pointAt(7,u);return closeM(7,u)},fx:(u)=>quiz(7,u,true)});
S(18,.35,{a:1,cam:(u,T)=>{sweep(u,T);const p=e3(cl(u/T,0,1));return[Cm(lerp(-2.6,1.6,p),1.7,3.4),Cm(lerp(-2.4,1.0,p),1.0,0),40]}});
S(19,0,{a:1,cam:(u)=>{aK();A.gaze=null;A.act('celebrate',u,'happy');return faceCU()},fx:(u)=>{FX.confetti(u);FX.boom('SELAMAT!',{x:1300,y:380},nsh(u-.2),'#2f6bff',2.76,130)}});
S(20,0,{a:1,cam:(u)=>{aK();A.gaze=null;A.act('wave',u+1,'happy');const [p,t,f]=camA();return[p.clone().add(Cm(-.6+u*.18,-.2+u*.04,-.4+u*.12)),t,f]}});
BAB.forEach(([ln],k)=>MOVES.push({t0:k===0||k===3?ST[ln]:ST[ln]+fN(ln)*DUR[ln],k}));MOVES.push({t0:ST[18]+.35*DUR[18],k:-1});MOVES.sort((a,b)=>a.t0-b.t0);
SHL.sort((a,b)=>(a.i+a.f)-(b.i+b.f));
SHL.forEach(s=>{s.t0=s.f?ST[s.i]+s.f*DUR[s.i]:(s.i===0?0:ST[s.i])});SHL.forEach((s,k)=>{s.t1=k<SHL.length-1?SHL[k+1].t0:TOTAL});
const lineAt=t=>{for(let i=N-1;i>=0;i--)if(t>=ST[i]-.03)return i;return 0};
const nsh=v=>v<0?v:v+.36;
const FOVK=1;
function render(t){t=cl(t,0,TOTAL-1e-3);
 let k=SHL.findIndex(s=>t>=s.t0&&t<s.t1);if(k<0)k=SHL.length-1;const sh_=SHL[k],u=t-sh_.t0,T=sh_.t1-sh_.t0;
 const sc=useSet('hub',!!sh_.a);A.gaze=null;
 // bakteri berkerumun di sekitar gumpalan minyak (maket 7)
 const c7=gwL(PEDS[6],0,TOP+.03,0);BAC.set(q=>{const a=q*2.399+t*.4*(q%2?1:-1),r=.1+.05*hash(q);const v=c7.clone().add(Cm(Math.cos(a)*r*1.3,.012+.01*hash(q+.5),Math.sin(a)*r));v.r=a;return v});
 curT=t;let [pos,tg,fov]=sh_.cam(u,T);cam.position.copy(pos);cam.fov=(fov||40)*FOVK;cam.near=m(.02);cam.far=m(60);cam.updateProjectionMatrix();cam.lookAt(tg);autoNear(cam,tg,U);
 sh_.cam(u,T);
 LQ.update(t);
 R.render(sc,cam);
 FX.begin();
 checkCast(THREE,C,sc,GR.hub,{U,t,shot:k});
 COL.check(sc,cam,{t,shot:k,ground:GR.hub});
 if(A.root.parent===sc){const tp=[];for(const x_ of[-8,8])for(const y_ of[2,21])for(const z_ of[-5,5])tp.push(A.torso.localToWorld(V(x_,y_,z_)));FX.avoidPts(tp,6);
 const hc=A.H.head.localToWorld(V(0,0,0)),Rw=A.H.head.localToWorld(V(A.H.R,0,0)).distanceTo(hc),cr=V(1,0,0).applyQuaternion(cam.quaternion),cu=V(0,1,0).applyQuaternion(cam.quaternion);
 FX.avoidPts([hc.clone().addScaledVector(cr,-1.2*Rw),hc.clone().addScaledVector(cr,1.2*Rw),hc.clone().addScaledVector(cu,1.45*Rw),hc.clone().addScaledVector(cu,-1.3*Rw)],18,true);const ep=[];for(const x_ of[-7,-1.5])for(const y_ of[13,19])ep.push(A.torso.localToWorld(V(x_,y_,5)));FX.avoidPts(ep,8,true)}
 const li=lineAt(t),lu=t-ST[li];
 FX.stage(D.problems[li],li===0?D.hook:D.chips[li],li===0?'*':D.stageKeys[li],lu,DUR[li]+.3);
 FX.karaoke(L[li],D.keys[li],cl(lu/DUR[li],0,1));
 if(sh_.fx)sh_.fx(u,T);
 FX.flash(u,k>0?.18:0);FX.end()}
window.__dbg={A,C,U};window.__COL=COL;window.__C=C;window.__SH=SHL.map(s=>[s.t0,s.t1,s.i,'hub']);window.__render=render;window.__TOTAL=TOTAL;render(0);window.__ready=1;
</script></body></html>
