/* ================= daftar set ================= */
const SETS={kandang,tiga,lab,makro,rs};
const GR={kandang:()=>0,tiga:()=>0,lab:()=>0,rs:()=>0,makro:()=>-100};
/* bahan lama ditambal ke bahan realistis (11 teknik) */
for(const s of[lab,rs,kandang])RL.realize(s,mt=>{if(mt===WHT)return['plastic'];if(mt===HOSE)return['glass'];return null});
/* sampul: kepala kuda + vial serum */
const cov=new THREE.Scene();RL.look(cov,{env:E_PAGI,envI:1.9,envYaw:.6,sun:[2.0,2.2,1.6],sunCol:0xffe2b8,sunI:5.5,sky:0xaec6e2,shadow:{r:1.3,at:[0,0,0],size:2048,dist:8},exp:1.08,bloom:.25,thr:2,ao:1,aoR:.2,sat:1.08,vig:0,grain:0,alpha:1});
const CH=HK.make();cov.add(CH);CH.rotation.y=-PI/2+.34;CH.scale.setScalar(1.08);CH.position.copy(Cm(-.10,-1.50,-.92));HK.pose(CH,.6,{yaw:-.10});window.__CH=CH;
{const B=grp(cov,0,-.86,.10);for(let k=0;k<6;k++)wood(B,.128,.27,.035,[-.3225+k*.129,.40,0],[0x7a5434,0x855d3a,0x73502f][k%3]);wood(B,.775,.07,.03,[0,.31,.034],0x6a482c);wood(B,.82,.045,.30,[0,.56,.04],0x7a5434)}
const CV_=vial(cov,0,0,0,.65);CV_.scale.setScalar(8);CV_.position.copy(Cm(-.26,-.278,.12));
/* sampul transparan: kaca perlu isi pekat di belakangnya */mk(new THREE.CylinderGeometry(m(.0119),m(.0119),m(.0265),40,1,true,PI/2,PI),new THREE.MeshStandardMaterial({color:0x9fb6c6,roughness:.6,side:THREE.DoubleSide}),CV_,[0,.0147,0]);RL.realize(cov);
const P=(a,b,c,d,e,f,fov=40)=>[Cm(a,b,c),Cm(d,e,f),fov];const W_=(o,x=0,y=0,z=0)=>gw(o,x,y,z);
/* tokoh maskot kartun tidak dipakai di video ini: orang memakai badan realistis (kit/orang.js) */
const org=(o,x,z,ry)=>{o.g.visible=true;o.g.position.copy(Cm(x,0,z));o.g.rotation.y=ry;return o};
const ambil=(o,sc)=>{if(o.g.parent!==sc)sc.add(o.g);return o};
const KPL=(o,y=.0)=>o.g.localToWorld(V(o.meta.kepala[0],o.meta.kepala[1]+m(.10+y),o.meta.kepala[2]+m(.02)));
const SH=[];const S=(i,f,o)=>SH.push(Object.assign({i,f},o));
const put=(g,x,z,ry,y=0)=>{g.visible=true;g.position.copy(Cm(x,y,z));g.rotation.set(0,ry,0)};
const LABP=[PRH,PWD,CEN,TBS,SIX,PPT,FIL,BOX];const KOS=()=>{const p=Cm(0,.3,0);p.s=.001;return p};
/* ================= reset ================= */
/* isian lembut dari arah kamera untuk wajah di lab (tanpa bayangan) */const LF=new THREE.DirectionalLight(0xfff0de,0);LF.position.copy(Cm(.5,1.2,3));lab.add(LF);
function reset(t){LF.intensity=0;[H1,H2,H3,HOOKG,DON].forEach(o=>o.visible=false);for(const o of Object.values(ORG)){if(o!==PB)o.g.visible=false}
 horsePose(H1,t);horsePose(H2,t,{o:2.3});horsePose(H3,t,{o:4.1});DBAG.visible=true;DRBC.visible=false;DON.userData.r.rotation.z=0;LABP.forEach(o=>o.visible=false);DOSIS.forEach(o=>o.visible=false);SBK.visible=SBK.userData.s.visible=false;PDROP.set(KOS);
 ROT.rotation.y=0;CLID.rotation.x=0;TBR.forEach(g=>{const d=g.userData;d.pl.scale.y=1;d.pl.position.y=m(.0665);d.rb.scale.y=1;d.rb.position.y=m(.0205);d.bf.visible=true;d.bf.position.y=m(.0395)});
 PBAR.rotation.set(0,0,0);GPL.opacity=.6;GRM.set(KOS);GGR.set(()=>{const p=Cm(0,.09,0);p.s=.001;return p});FDROP.set(KOS);
 VEN.forEach(o=>{o.visible=false});ANT.forEach(o=>{o.visible=false});RBCS.forEach(o=>{o.visible=false});DRIP.set(()=>{const p=Cm(0,0,0);p.s=.001;return p})}
const latar=(t)=>{put(H2,-3.3,-2.0,.55);put(H3,3.9,-2.4,PI+.45)};
/* ================= pembuka = penutup ================= */
const camA=(u=0)=>P(.12-u*.004,1.005,2.36-u*.010,-.01,1.15,.40,45);
function hookState(u,t){HOOKG.visible=true;HOOKG.position.copy(Cm(.13,0,1.42));put(H1,-.60,-.95,-1.00);horsePose(H1,2+u,{yaw:-.12});put(H2,-3.2,-2.2,.35);horsePose(H2,2+u,{o:2.3})}
/* K8: menyuntik. Kuda diam (leher dibekukan), orang ditempel dari titik jarum */
function K8(t,dalam=0){put(H1,.22,-.30,-1.16);horsePose(H1,t,{diam:1,yaw:.42});latar(t);ambil(PS,kandang).g.visible=true;tempelSuntik(.10,dalam)}
function K10(t){put(H1,.12,-.30,-.86);horsePose(H1,t,{diam:1});latar(t);DON.visible=true;DON.userData.r.rotation.z=-t*3.4}
/* ================= shot list ================= */
S(0,0,{set:'kandang',dof:.55,st:(u,T,t)=>{reset(t);hookState(u,t)},cam:(u)=>u>0?camA(u):camA()});
S(0,.54,{set:'kandang',dof:1.0,near:.02,st:(u,T,t)=>{reset(t);hookState(2.1+u,t)},cam:(u)=>P(.42-u*.012,1.12,2.20-u*.02,.185,1.015,1.45,30),fx:(u)=>{FX.label('Serum antibisa ular',W_(HV,0,.047,0),u-.35,-30,-190)}});
S(1,0,{set:'makro',near:.02,st:(u,T,t)=>{reset(t);arus(t);VEN.forEach((o,i)=>{o.visible=true;const a=i/VEN.length*PI*2+t*.42,r=.42+.2*hash(i);o.position.copy(Cm(Math.cos(a)*r*.74,Math.sin(a*1.3+i)*.46,Math.sin(a)*r));o.rotation.set(t*.5+i,t*.4+i*2,0)});
  RBCS.forEach((o,i)=>{o.visible=true;const a=i/RBCS.length*PI*2+2.1-t*.3;o.position.copy(Cm(Math.cos(a)*.62,Math.sin(a*1.7+i)*.5-.05,Math.sin(a)*.8-.55));o.rotation.set(.5+Math.sin(t+i),t*.3+i,.3*Math.cos(t*.7+i))})},
 cam:(u)=>P(.08-u*.02,.18,1.72-u*.04,0,-.02,0,42),fx:(u)=>{FX.label('Molekul bisa',Cm(-.45,.42,.3),u-.3,-50,-200);FX.label('Sel darah',Cm(.62,-.22,.2),u-.7,60,150)}});
S(2,0,{set:'makro',near:.02,st:(u,T,t)=>{reset(t);arus(t);const k=e3(cl((u-.6)/1.6,0,1));VEN[0].visible=true;VEN[0].position.copy(Cm(.02,-.02,0));VEN[0].rotation.set(.4,t*.25,0);
  ANT[0].visible=true;ANT[0].position.copy(Cm(lerp(-.92,-.190,k),lerp(-.22,-.03,k),0));ANT[0].rotation.set(0,0,lerp(-.9,-1.05,k)+(1-k)*.08*Math.sin(t*3))},
 cam:(u)=>P(-.14,.10,1.30-u*.03,-.12,-.02,0,42),fx:(u)=>{FX.label('Antibodi',Cm(-.50,.20,.2),u-.25,-60,-170);if(u>2.0)FX.boom('PAS!',Cm(-.05,.36,.2),u-2.0,'#2f6fc0',.9,110)}});
S(3,0,{set:'lab',near:.01,dof:.35,st:(u,T,t)=>{reset(t);CEN.visible=true;LF.intensity=1.6;org(ambil(PD,lab),-.10,-.68,.10).set(0,.05,.16)},cam:(u)=>P(.42,1.50,1.78-u*.03,-.04,1.30,-.20,47),fx:(u)=>{FX.chip('DICETAK DI PABRIK',KPL(PD,.42),u-.3,'bad')}});
S(3,.52,{set:'kandang',st:(u,T,t)=>{reset(t);put(H1,.05,-.20,-.62);horsePose(H1,t,{yaw:-.22});put(H3,-3.6,-2.3,.35)},cam:(u)=>P(2.0-u*.04,1.50,2.95-u*.05,.36,1.12,-.02,38),fx:(u)=>{FX.label('Tubuh hidup',W_(H1,-.1,1.30,.1),u-.4,-90,-330)}});
S(4,0,{set:'kandang',st:(u,T,t)=>{reset(t);put(H1,.02,-.10,-.42);horsePose(H1,t,{yaw:.16});put(H2,-4.2,-2.4,-.3)},cam:(u)=>P(2.55,1.42,3.35-u*.05,.10,.92,-.05,38),fx:(u)=>{FX.label('Badan besar',W_(H1,-.28,1.08,.20),u-.3,-150,-330);FX.label('Plasma banyak',W_(H1,.22,.98,.26),u-1.3,-330,-150)}});
S(5,0,{set:'kandang',st:(u,T,t)=>{reset(t);put(H1,-.35,-.6,-1.20);horsePose(H1,t,{yaw:-.25});put(H2,2.2,-1.9,-1.9);put(H3,-3.6,-2.1,.45);org(ambil(PD,kandang),1.15,-.5,-.75).set(0,0,.05)},cam:(u)=>P(3.6-u*.10,2.35,7.4-u*.12,-.25,1.45,-1.5,42)});
S(5,.52,{set:'kandang',near:.02,st:(u,T,t)=>{reset(t);put(H1,.02,-.05,-.82);horsePose(H1,t,{yaw:-.16});put(H3,-3.4,-2.2,.3)},cam:(u)=>P(1.75-u*.04,1.60,3.15-u*.04,.08,1.20,.05,38),fx:(u)=>{FX.chip('KUDA LOKAL ±250 KG',W_(H1,-1.05,1.56,0),u-.3,'good')}});
S(6,0,{set:'lab',near:.008,st:(u,T,t)=>{reset(t);PRH.visible=true;perahPose();PDROP.set(q=>{const w=((t*.55+hash(q)*1.4)%1.4+1.4)%1.4;if(w>1){const p=Cm(0,0,0);p.s=.001;return p}const p=Cm(PRX+.003*(hash(q)-.5),.079-.066*w*w,PRZ+.003*(hash(q+.3)-.5));p.s=(w<.04?w*25:1)*.8+.001;return p})},
 cam:(u)=>P(.34-u*.02,TOPY+.27,.66-u*.015,-.035,TOPY+.115,-.02,36),fx:(u)=>{FX.label('Bisa ular',W_(PRH,.01,.02,.03),u-.4,190,120)}});
S(6,.56,{set:'lab',near:.01,st:(u,T,t)=>{reset(t);PWD.visible=true;SBK.visible=SBK.userData.s.visible=true},cam:(u)=>P(.12-u*.02,TOPY+.20,.50-u*.02,-.01,TOPY+.045,.13,34),fx:(u)=>{FX.label('Serbuk bisa',W_(PWD,-.02,.012,.035),u-.3,190,-150)}});
S(7,0,{set:'kandang',near:.03,dof:.5,st:(u,T,t)=>{reset(t);K8(t)},cam:(u)=>P(.74-u*.03,1.48,3.65-u*.05,.12,1.14,.30,37),fx:(u)=>{FX.label('Dosis kecil',W_(SYR,.052,0,0),u-.5,190,-250)}});
S(7,.5,{set:'kandang',near:.02,dof:1.0,st:(u,T,t)=>{reset(t);K8(t,-.004+.018*smst(0,.7,u))},cam:(u)=>[H1.localToWorld(Cm(-.28+u*.015,1.61,.40)),W_(SYR,.035,0,0),29]});
S(8,0,{set:'lab',near:.01,st:(u,T,t)=>{reset(t);PWD.visible=true;DOSIS.forEach(o=>o.visible=true)},cam:(u)=>P(.06-u*.015,TOPY+.36,.52-u*.02,.01,TOPY+.02,.10,36),fx:(u)=>{FX.label('Minggu 1',W_(DOSIS[0],.05,.012,0),u-.3,-60,-150);FX.label('Minggu 4',W_(DOSIS[1],.03,.012,0),u-.8,230,-120);FX.label('Minggu 8',W_(DOSIS[2],.02,.012,0),u-1.3,190,150)}});
S(9,0,{set:'kandang',dof:.4,st:(u,T,t)=>{reset(t);K10(t);H1.updateMatrixWorld(true);const q=H1.localToWorld(Cm(-.40,0,1.02));org(ambil(PD,kandang),q.x/U,q.z/U,.75).set(0,.32,.14)},cam:(u)=>P(.62-u*.05,1.50,4.75-u*.05,-.06,1.10,.30,40),fx:(u)=>{FX.label('Urat besar di leher',HK.maju(H1,[.672,1.235,.11]),u-.5,-230,-330)}});
S(9,.56,{set:'kandang',near:.02,dof:.8,st:(u,T,t)=>{reset(t);K10(t)},cam:(u)=>{const q=H1.localToWorld(Cm(1.42-u*.03,1.45,1.05));return [q,H1.localToWorld(Cm(.60,1.17,.20)),32]}});
S(10,0,{set:'lab',near:.01,dof:.5,st:(u,T,t)=>{reset(t);CEN.visible=true;ROT.rotation.y=-t*26},cam:(u)=>P(.34-u*.04,TOPY+.56,1.30-u*.04,0,TOPY+.12,.02,40),fx:(u)=>{FX.label('Sentrifus',W_(CEN,0,.24,.18),u-.3,120,-230)}});
S(10,.50,{set:'lab',near:.008,st:(u,T,t)=>{reset(t);TBS.visible=true;const k=e3(cl(u/1.6,0,1));TBR.forEach((g,i)=>{const d=g.userData,sr=lerp(2.68,1,k),sp=lerp(.03,1,k);d.rb.scale.y=sr;d.rb.position.y=m(.0035+.017*sr);d.pl.scale.y=sp;d.pl.position.y=m(.0955-.029*sp);d.bf.visible=k>.92;d.bf.position.y=m(.0035+.034*sr+.002)})},cam:(u)=>P(.04-u*.02,TOPY+.20,.56-u*.02,0,TOPY+.085,.12,36),fx:(u)=>{FX.label('Plasma',Cm(.0,TOPY+.118,.14),u-.35,130,-200);FX.label('Sel darah merah',Cm(-.056,TOPY+.065,.14),u-.75,-30,160)}});
S(11,0,{set:'kandang',near:.02,dof:.7,st:(u,T,t)=>{reset(t);K10(t);DBAG.visible=false;DRBC.visible=true},cam:(u)=>{const q=H1.localToWorld(Cm(1.35-u*.04,1.50,2.95));return [q,H1.localToWorld(Cm(.56,1.30,.45)),44]},fx:(u)=>{FX.label('Sel darah merah balik',W_(DRBC,0,.05,.02),u-.4,-120,-230)}});
S(12,0,{set:'lab',near:.01,st:(u,T,t)=>{reset(t);SIX.visible=true},cam:(u)=>P(.22-u*.03,TOPY+.50,1.20-u*.04,0,TOPY+.10,.10,38),fx:(u)=>{FX.chip('±6 LITER PLASMA',Cm(0,TOPY+.44,.10),u-.4,'good')}});
S(13,0,{set:'lab',near:.01,st:(u,T,t)=>{reset(t);PPT.visible=true;PBAR.rotation.y=-t*5;
  GRM.set(q=>{const w=((t*1.1+hash(q))%1+1)%1,a=hash(q+.4)*PI*2,r=.004*hash(q+.7);const p=Cm(Math.cos(a)*r*(1+w),.242-.082*w*w,-.005+Math.sin(a)*r*(1+w));p.rx=q+t*1.5;p.ry=q*2;p.s=.7+.6*hash(q+.2);return p});clump(cl(u/2.2,0,1)*.5,1.5*u)},
 cam:(u)=>P(.10-u*.015,TOPY+.36,.78-u*.03,0,TOPY+.20,.09,40),fx:(u)=>{FX.label('Garam',W_(PPT,.0,.336,.02),u-.3,130,-120)}});
S(13,.54,{set:'lab',near:.01,st:(u,T,t)=>{reset(t);PPT.visible=true;clump(lerp(.5,1,e3(cl(u/1.5,0,1))),3.6+1.3*(1-Math.exp(-u*1.4)));GPL.opacity=lerp(.5,.24,cl(u/1.6,0,1))},cam:(u)=>P(-.07+u*.01,TOPY+.20,.58-u*.02,0,TOPY+.088,.095,36),fx:(u)=>{FX.label('Antibodi mengendap',W_(PPT,.012,.075,.03),u-.4,40,-330)}});
function clump(k,ph){GGR.set(q=>{const a=hash(q)*PI*2+ph*(.75+.25*hash(q+.5)),r=.045*Math.sqrt(hash(q+.3)),y0=.066+.085*hash(q+.7),y1=.0665+.020*Math.pow(hash(q+.7),1.4)*(1-r/.075);const p=Cm(Math.cos(a)*r,lerp(y0,y1,smst(.45,1,k)),-.005+Math.sin(a)*r);p.rx=q;p.ry=q*1.7;p.s=smst(0,.4,k)*(.65+.6*hash(q+.9))+.001;return p})}
S(14,0,{set:'lab',near:.008,st:(u,T,t)=>{reset(t);FIL.visible=true;FDROP.set(q=>{const w=((t*1.3+hash(q))%1+1)%1;const p=Cm(.02,.112-.096*w*w,0);p.s=(w<.06?w*16:1)*.85+.001;return p})},cam:(u)=>P(.22-u*.02,TOPY+.32,.94-u*.03,.0,TOPY+.085,.02,40),fx:(u)=>{FX.label('Disaring steril',Cm(-.135,TOPY+.35,.0),u-.35,-40,-180)}});
S(14,.56,{set:'lab',near:.006,st:(u,T,t)=>{reset(t);BOX.visible=true},cam:(u)=>P(.10-u*.02,TOPY+.20,.46-u*.02,0,TOPY+.045,.0,36),fx:(u)=>{FX.chip('VIAL 5 MILILITER',Cm(0,TOPY+.20,0),u-.35,'good')}});
S(15,0,{set:'rs',dof:.35,st:(u,T,t)=>{reset(t);DRIP.set(q=>{const w=((t*1.1+hash(q))%1+1)%1;const p=Cm(0,.052-.046*w*w,0);p.s=(w<.08?w*12:1)*.9+.001;return p})},
 cam:(u)=>P(.52+u*.03,1.86,1.35-u*.04,-.62,1.04,-.80,46),fx:(u)=>{FX.label('Diinfus pelan',W_(IVB,0,-.04,.02),u-.4,150,-160)}});
S(15,.58,{set:'rs',near:.02,dof:.8,st:(u,T,t)=>{reset(t);DRIP.set(q=>{const w=((t*1.1+hash(q))%1+1)%1;const p=Cm(0,.052-.046*w*w,0);p.s=(w<.08?w*12:1)*.9+.001;return p})},cam:(u)=>P(-.62+u*.02,1.55,-.02-u*.03,-1.05,1.34,-1.12,40),fx:(u)=>{FX.label('Bukan ke bekas gigitan',Cm(-1.08,1.27,-1.12),u-.4,60,220)}});
S(16,0,{set:'makro',near:.02,st:(u,T,t)=>{reset(t);arus(t);const k=e3(cl(u/2.2,0,1));
  for(let i=0;i<5;i++){const a=i/5*PI*2+1.1,r=.29;VEN[i].visible=true;VEN[i].position.copy(Cm(Math.cos(a)*r,Math.sin(a*2.1+.6)*.36,Math.sin(a)*r*.6));VEN[i].rotation.set(.3*i,t*.22+i,0);
   const q=ANT[i],v=VEN[i].position,d=1-k,sg=i%2?1:-1;q.visible=true;q.position.set(v.x+m(sg*.03+d*sg*.55),v.y+m(.195+d*.42),v.z+m(.05+d*.25));q.rotation.set(.12*Math.sin(t*1.3+i)*d,.25*sg,PI+sg*(.14+.5*d))}},
 cam:(u)=>P(.10-u*.03,.30,2.05-u*.05,0,.03,0,42),fx:(u)=>{FX.label('Bisa dilumpuhkan',Cm(.0,.62,.3),u-1.6,0,-230)}});
S(17,0,{set:'tiga',st:(u,T,t)=>{reset(t)},cam:(u)=>P(.03-u*.015,.66,1.52-u*.02,0,.155,.05,40),fx:(u)=>{FX.label('Kobra',Cm(0,.38,.05),u-.3,-190,-120);FX.label('Welang',Cm(-.16,.05,.25),u-.7,-40,-120);FX.label('Ular tanah',Cm(.16,.05,.26),u-1.1,60,-120)}});
S(17,.62,{set:'tiga',near:.02,st:(u,T,t)=>{reset(t)},cam:(u)=>P(.14-u*.02,.42,.92-u*.03,.0,.20,.02,38),fx:(u)=>{FX.chip('ULAR LAIN, SERUM LAIN',Cm(.16,.16,.0),u-.3,'bad')}});
S(18,0,{set:'kandang',near:.02,dof:.35,st:(u,T,t)=>{reset(t);put(H1,-.48,-.55,-1.12);horsePose(H1,t,{yaw:.0});put(H3,3.4,-2.4,PI+.3);org(ambil(PL,kandang),.52,.42,-.06).set(.5+.5*Math.sin(u*7.5),-.05,-.03)},cam:(u)=>P(.40,1.42,3.80-u*.03,.10,1.10,.0,42),fx:(u)=>{FX.confetti(u);FX.boom('SELAMAT!',Cm(.1,2.20,.25),u-.1,'#3c6bff',1.3,120)}});
S(19,0,{set:'kandang',loop:1,dof:.55,st:(u,T,t)=>{reset(t);hookState(u,t)},cam:(u)=>camA(u)});
/* ular dipegang di atas gelas perah: petugas berdiri di belakang meja */
const PRX=.004,PRZ=.010;let PSNK=null;
function perahPose(){const o=ambil(PP,lab);o.g.visible=true;/* titik jepit → .5 cm di belakang leher ular */const T=o.meta.tengah;o.g.rotation.y=.12;const q=V(T[0],0,T[2]).applyAxisAngle(V(0,1,0),.12);o.g.position.set(PRH.position.x+m(PRX-.004)-q.x,0,PRH.position.z+m(PRZ-.050)-q.z);if(!PSNK)buatUlarPerah(o)}
function buatUlarPerah(o){o.g.updateMatrixWorld(true);const inv=p=>{const q=PRH.worldToLocal(p.clone()).divideScalar(U);return [q.x,q.y,q.z]},md=o.meta,T=V(...md.tengah),d=V(...md.arah),w=v=>inv(o.g.localToWorld(v)),J=md.sendi,web=V(...J['finger1-2.R']).add(V(...J['finger2-1.R'])).multiplyScalar(.5);
 const a=T.clone().addScaledVector(d,m(.071)),b=T.clone().addScaledVector(d,m(.030)),c=T.clone(),e=T.clone().addScaledVector(d,-m(.040));const wr=V(...J['wrist.R']);const up=V(0,1,0);
 const P=[a,b,c,e].map(w);const g1=w(web.clone().addScaledVector(d,-m(.012)).addScaledVector(up,m(.026))),g2=w(wr.clone().lerp(web,.35).addScaledVector(up,m(.060)).add(V(m(.03),0,0)));P.push(g1,g2,[g2[0]+.075,g2[1]-.050,g2[2]+.010],[.165,.075,-.045],[.190,.016,.010],[.165,.0125,.065],[.200,.0125,.105],[.260,.0125,.080],[.300,.0125,.020],[.350,.0125,.000]);
 PSNK=ular(PRH,P,{r:.0122,hw:.0150,cat:POLA.tanah,rough:.46,eye:0xb98c3c});taring(PSNK,.009,1);window.__pr=P}
