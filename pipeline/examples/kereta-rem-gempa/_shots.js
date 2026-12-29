/* ================= daftar set ================= */
const SETS={luar,peta,pantai,kolam,gardu,roda,stasiun};const GR={luar:()=>m(GY),peta:()=>-100,pantai:()=>-m(20),kolam:()=>-m(2),gardu:()=>0,roda:()=>-m(1),stasiun:()=>m(PY)};
for(const s of Object.values(SETS))RL.realize(s);
/* sampul: kereta 3/4 depan */
const cov=new THREE.Scene();RL.look(cov,{env:E_SORE,envI:1.25,sun:[2.4,2.6,2.4],sunCol:0xffe6c4,sunI:5.4,sky:0xb4cbe4,shadow:{r:20,at:[0,1,0],size:4096,dist:60},exp:1.10,bloom:.35,thr:2,ao:1,aoR:.8,sat:1.08,vig:0,grain:0,alpha:1});cov.add(new THREE.HemisphereLight(0x1a222a,0xd8c8a8,.9));const CT=TR.clone();for(const q of[...CT.children])if(q.position.x<-m(1))CT.remove(q);cov.add(CT);
{mk(box(27,.45,4.6,.06),BETON,cov,[.6,-.40,0]);for(const s of[-1,1])mk(box(27,.17,.08),rm('metal',{color:0x6d5a4c,roughness:.6,metalness:.6,k:[8,.5,0,0]}),cov,[.6,-.09,s*.75]);
 for(const x of[-8,8.5]){mk(box(1.5,4.2,2.2,.08),BETON,cov,[x,-2.7,0]);mk(box(3.6,.5,3.6,.08),BETON2,cov,[x,-4.95,0])}
 [3.2,5.6,8.0,10.4].forEach((r,i)=>mk(new THREE.TorusGeometry(m(r),m(.30-i*.035),14,120).rotateX(PI/2),new THREE.MeshBasicMaterial({color:new THREE.Color(...[[1.5,.42,.10],[1.5,.55,.14],[1.4,.66,.2],[1.3,.76,.28]][i])}),cov,[8.5,-5.1,0]))}
const P=(a,b,c,d,e,f,fov=40)=>[Cm(a,b,c),Cm(d,e,f),fov];const W_=(o,x=0,y=0,z=0)=>gw(o,x,y,z);
const org=(o,x,z,ry,y=0)=>{o.g.visible=true;o.g.position.copy(Cm(x,y,z));o.g.rotation.y=ry;return o};const ambil=(o,sc)=>{if(o.g.parent!==sc)sc.add(o.g);return o};
const SH=[];const S=(i,f,o)=>SH.push(Object.assign({i,f},o));
const mode=k=>{TR.visible=k==='tr';KAB.visible=k==='kab';RP.visible=k==='rp'};
const isi=(a,b)=>{LK.intensity=a;LK.position.copy(Cm(4,2.6,-1.4));LK2.intensity=b;LK2.position.copy(Cm(-1,-3,1))};
const gc=(t,a,s=0)=>a*(Math.sin(t*23+s)*.5+Math.sin(t*37.7+s*2.1)*.32+Math.sin(t*61+s*.7)*.18);/* guncangan */
/* ================= reset ================= */
function reset(t){VJ=62;mode('tr');isi(0,0);jalan(t*62);TR.position.set(0,0,0);TR.rotation.set(0,0,0);KAB.position.set(0,0,0);RP.position.set(0,0,0);JAL.position.y=JAL.position.z=0;SW.position.y=0;KT2.visible=false;layar(270,'');SBD.position.set(0,m(.27),0);SBD.rotation.set(0,0,0);SBD.userData.lp.material.color.setRGB(.4,5,1);garduSt(0,t);rodaSt(t*40,0,0);petaSt(0);PL.g.visible=PD.g.visible=false;LAUT.o.visible=true}
/* ================= pembuka = penutup ================= */
const camA=(u=0)=>P(25.5-u*.55,2.9-u*.10,9.6-u*.35,8.9,1.5,0,42);
const hookSt=(u,t)=>{reset(t);jalan(2.6+u*62)};
/* ================= shot list ================= */
S(0,0,{set:'luar',st:(u,T,t)=>hookSt(u,t),cam:u=>camA(u)});
S(0,.50,{set:'roda',near:.05,st:(u,T,t)=>{reset(t);const k=smst(.1,.45,u);rodaSt(-34*u+5.2*u*u*k,k,smst(.4,1.9,u))},cam:u=>P(-.35-u*.10,.92,2.75-u*.10,-1.22,.50,.9,42),fx:u=>{FX.label('Cakram rem',W_(BOG,-1.05,.62,.90),u-.2,190,-330)}});
S(1,0,{set:'luar',near:.05,st:(u,T,t)=>{reset(t);mode('kab');isi(1.5,.6)},cam:u=>P(1.34-u*.05,2.20,-.78,-.05,2.19,.02,45),fx:u=>{FX.label('Masinis',KPL(PM,-.02),u-.3,230,-130)}});
S(1,.52,{set:'luar',near:.05,st:(u,T,t)=>{reset(t);mode('rp');isi(1.7,.9);const a=smst(.15,.5,u)*.022;RP.position.set(0,m(gc(t,a,1)),m(gc(t,a*1.5,4)));JAL.position.y=m(gc(t,.03,2));SW.position.y=m(gc(t,.05,3))},cam:(u)=>{const a=smst(.15,.5,u);return P(3.45-u*.05,2.62+gc(u,.016*a,7),-.15+gc(u,.024*a,9),.6,2.12+gc(u,.018*a,5),-.15,64)},fx:u=>{if(u>.35)FX.boom('DRRRT!',Cm(.1,3.2,-.1),u-.35,'#c8472a',1.1,110)}});
S(2,0,{set:'luar',st:(u,T,t)=>{reset(t);jalan(t*62-u*u*4)},cam:u=>P(66+u*2.2,30+u*1.2,58,-14,-1,-2,40),fx:u=>{FX.chip('BUTUH ±4 KM BUAT BERHENTI',W_(TR,-22,9,0),u-.6,'bad')}});
S(2,.55,{set:'luar',near:.05,st:(u,T,t)=>{reset(t);mode('kab');isi(1.3,.6);layar(Math.round(300-u*26),'rem')},cam:u=>P(.42+u*.05,2.58,.0,1.75,2.37,.09,50)});
S(3,0,{set:'peta',near:.02,st:(u,T,t)=>{reset(t);petaSt(.18+u*.19,{noK:1})},cam:u=>P(.66,2.6-u*.03,1.95,.74,0,.08,55),fx:u=>{FX.label('Rel kereta',kurvaRel.getPoint(.66),u-.3,150,60);FX.label('Pusat gempa',W_(PE,0,.07,0),u-.7,40,-210)}});
S(3,.56,{set:'luar',st:(u,T,t)=>{reset(t);TRX(-46+u*19);jalan(8)},cam:u=>P(26,.55,1.75,-14,1.4,-.1,32)});
S(4,0,{set:'kolam',near:.02,st:(u,T,t)=>{reset(t);kolamSt(u-.55)},cam:u=>P(.12,1.05-u*.02,1.95-u*.04,.02,.02,.05,44),fx:u=>{if(u>.55)FX.boom('PLUNG!',Cm(0,.22,0),u-.55,'#2f6fc0',.9,105)}});
S(4,.44,{set:'kolam',near:.02,dof:.4,st:(u,T,t)=>{reset(t);kolamSt(1.0+u*.92)},cam:u=>P(.95-u*.03,1.15,2.3,.2,.0,.72,44),fx:u=>{FX.label('Kena duluan',DAUN[0].position,u-.4,150,-210);FX.label('Kena belakangan',DAUN[3].position,u-.9,-60,190)}});
S(5,0,{set:'pantai',st:(u,T,t)=>{reset(t);LAUT.set(t)},cam:u=>P(-3.3+u*.10,3.0-u*.05,8.2-u*.18,1.0,.35,-3.2,46),fx:u=>{FX.label('Sensor gempa',W_(SNS,0,.62,0),u-.5,-120,-240);FX.label('Rumah alat',Cm(3.1,1.7,-.8),u-.9,30,-300)}});
S(5,.52,{set:'pantai',near:.02,dof:.5,st:(u,T,t)=>{reset(t);LAUT.set(t)},cam:u=>P(-.55+u*.05,.98,1.62-u*.05,.42,.46,0,40),fx:u=>{FX.label('Kabel kabar',Cm(.86,.29,.62),u-.5,-40,170)}});
S(6,0,{set:'peta',near:.02,st:(u,T,t)=>{reset(t);petaSt(.70+u*.105,{pulsa:-1})},cam:u=>P(.78-u*.02,.92,.98,.34,0,.06,44),fx:u=>{FX.label('Guncangan ±4 km/detik',RH([142.02,38.22],.01),u-.25,20,230);FX.label('Sensor',W_(PK,0,.10,0),u-.6,-70,-190)}});
S(6,.53,{set:'peta',near:.02,st:(u,T,t)=>{reset(t);const r=1.02+u*.028;petaSt(r,{pulsa:cl(u/1.35,0,1)})},cam:u=>P(.34-u*.03,.86,.86,-.08,0,-.02,44),fx:u=>{FX.label('Kabar lewat kabel',PLS.visible?PLS.position:RH([140.95,38.46],.01),u-.15,60,-250);if(u>1.4)FX.chip('KABAR SAMPAI DULUAN',RH([140.95,38.46],.03),u-1.4,'good')}});
S(7,0,{set:'luar',near:.05,st:(u,T,t)=>{reset(t);mode('kab');isi(1.5,.6)},cam:u=>P(1.02-u*.02,2.30,.62,-.10,2.27,.0,40),fx:u=>{FX.emote('?',W_(KAB,-.12,2.78,.0),u-.5,2.0)}});
S(7,.52,{set:'luar',near:.05,st:(u,T,t)=>{reset(t);mode('kab');isi(1.4,.6)},cam:u=>P(-.55,2.98,.64,1.25,1.85,.05,58),fx:u=>{FX.label('Tuas rem',gw(PM.g.userData.tuas,0,.06,0),u-.3,150,-230);if(u>1.0)FX.chip('TELAT KALAU MIKIR DULU',W_(KAB,1.2,2.75,.1),u-1.0,'bad')}});
S(8,0,{set:'gardu',st:(u,T,t)=>{reset(t);garduSt(smst(1.2,2.3,u),t)},cam:u=>P(-7.8+u*.12,2.0,9.6-u*.12,.1,3.15,-1,48),fx:u=>{FX.label('Pemutus listrik',Cm(0,3.88,-2.28),u-.2,40,-330);if(u>1.25)FX.boom('CETREK!',Cm(-1.2,5.6,-1.2),u-1.25,'#c8472a',.95,105)}});
S(8,.52,{set:'luar',st:(u,T,t)=>{reset(t)},cam:u=>P(-46.0+u*.10,5.85,2.55,-54.2,4.75,-.1,42),fx:u=>{FX.label('Kabel listrik',Cm(-52,5.0,0),u-.2,120,-240);FX.chip('LISTRIK MATI',Cm(-53,6.6,0),u-.9,'bad')}});
S(9,0,{set:'luar',near:.05,st:(u,T,t)=>{reset(t);mode('kab');isi(1.4,.6);layar(270,u>.8?'rem':'')},cam:u=>P(.52+u*.04,2.52,.02,1.75,2.37,.09,48)});
S(9,.42,{set:'roda',near:.05,st:(u,T,t)=>{reset(t);const k=smst(.25,.6,u);rodaSt(-46*u+6.0*u*u*k,k,smst(.6,2.4,u))},cam:u=>P(2.7-u*.12,.98,2.55-u*.05,1.12,.48,.9,40),fx:u=>{FX.label('Kampas rem',W_(BOG,.82,.56,1.0),u-.1,-40,-300);if(u>.9)FX.chip('REM NYALA ±3 DETIK KEMUDIAN',W_(BOG,1.0,1.05,1.2),u-.9,'good')}});
S(10,0,{set:'luar',st:(u,T,t)=>{reset(t)},cam:u=>P(-8+u*1.6,17+u*.3,74,2,-1.5,-10,40),fx:u=>{}});
S(10,.50,{set:'peta',near:.02,st:(u,T,t)=>{reset(t);petaSt(.02+u*.17)},cam:u=>P(.86,1.95,1.7-u*.02,.88,0,.14,54),fx:u=>{FX.label('Magnitudo 9,0',W_(PE,0,.07,0),u-.3,-40,-260)}});
S(11,0,{set:'pantai',near:.02,dof:.35,st:(u,T,t)=>{reset(t);LAUT.set(t);const a=smst(.25,.7,u);SBD.position.set(m(gc(t,.006*a,1)),m(.27),m(gc(t,.005*a,5)));SBD.rotation.set(gc(t,.014*a,2),0,gc(t,.016*a,3));if(a>.4)SBD.userData.lp.material.color.setRGB(8,.35,.2)},cam:u=>{const a=smst(.25,.7,u);return P(-.62+gc(u,.007*a,3),1.02+gc(u,.006*a,8),1.72,.42+gc(u,.008*a,1),.46,0,41)},fx:u=>{if(u>.5)FX.boom('TERDETEKSI!',W_(SNS,0,1.02,0),u-.5,'#c8472a',1.2,100)}});
S(11,.42,{set:'peta',near:.02,st:(u,T,t)=>{reset(t);petaSt(1.03+u*.03,{mati:smst(.5,1.0,u),ttk:[UA+(UB-UA)*.30,UA+(UB-UA)*.72]})},cam:u=>P(-.14,1.95-u*.05,.42,-.20,0,-.28,46),fx:u=>{FX.label('±170 km tanpa listrik',kurvaRel.getPoint((UA+UB)/2),u-.9,150,-60)}});
S(12,0,{set:'luar',st:(u,T,t)=>{reset(t);KT2.visible=true;KT2.position.set(m(-62+(u+(window.__dt||0))*30),0,m(-4.3))},cam:u=>P(58-u*1.2,13,30,2,0,-2,40),fx:u=>{FX.chip('270 KM/JAM',W_(TR,2,7.5,0),u-.5,'info')}});
S(13,0,{set:'luar',st:(u,T,t)=>{reset(t);VJ=55;jalan(400+u*57.5-u*u*.8)},cam:u=>P(20.5-u*.25,1.0,5.4,10.6,1.5,0,48),fx:u=>{if(u>.5)FX.chip('NGEREM 10 DETIK LEBIH AWAL',W_(TR,4,4.6,0),u-.5,'good')}});
S(14,0,{set:'luar',st:(u,T,t)=>{reset(t);const a=smst(.2,.8,u);jalan(700+u*20);const y=gc(t,.05*a,1),z=gc(t,.11*a,3);JAL.position.y=m(y);JAL.position.z=m(z);TR.position.set(0,m(y),m(z));SW.position.y=m(gc(t,.05*a,6))},cam:u=>{const a=smst(.2,.8,u);return P(36+gc(u,.10*a,2),5.2+gc(u,.09*a,5),17,3+gc(u,.12*a,1),.6+gc(u,.12*a,9),0,42)},fx:u=>{if(u>.5)FX.boom('GRUDUK!',Cm(6,8,0),u-.5,'#c8472a',1.2,110)}});
S(14,.52,{set:'luar',near:.05,st:(u,T,t)=>{reset(t);jalan(800+u*24);mode('kab');isi(1.3,.6);layar(Math.round(104-u*3),'rem');KAB.position.set(0,m(gc(t,.006,1)),m(gc(t,.009,3)))},cam:u=>P(.48+gc(u,.006,3),2.56+gc(u,.007,1),.02+gc(u,.008,6),1.75,2.37,.09,48)});
S(15,0,{set:'peta',near:.02,st:(u,T,t)=>{reset(t);petaSt(.02+u*.20,{e:[141.28,38.02],noK:1})},cam:u=>P(.10,1.55,1.45-u*.03,-.10,0,.10,42),fx:u=>{FX.label('Pusat gempa dekat',W_(PE,0,.07,0),u-.2,60,220);if(u>1.5)FX.chip('WAKTUNYA NGGAK CUKUP',kurvaRel.getPoint(.50),u-1.5,'bad')}});
S(16,0,{set:'roda',near:.05,st:(u,T,t)=>{reset(t);rodaSt(0,0,0)},cam:u=>P(2.55-u*.10,.42,2.35-u*.06,1.22,.06,.92,38),fx:u=>{FX.label('Besi huruf L',W_(BOG,1.25,.13,.965),u-.3,-250,190);FX.label('Rel',Cm(2.1,-.02,.78),u-.8,30,190)}});
S(16,.50,{set:'roda',near:.05,st:(u,T,t)=>{reset(t);const k=smst(.45,1.0,u),d=smst(1.0,1.22,u),naik=.037*smst(0,.05,k)*(1-d);const g=u<1.15?gc(t,.004,1)*smst(.1,.4,u):gc(t,.0015,1)*Math.exp(-(u-1.15)*2);rodaSt(0,0,0,-.138*k,-.070*d+naik+Math.max(0,g));},cam:u=>P(2.55-u*.05,.34,1.95,1.24,-.06,.86,38),fx:u=>{if(u>1.05)FX.boom('TAK!',Cm(1.25,.52,1.0),u-1.05,'#c8472a',.9,110);if(u>1.7)FX.chip('NYANGKUT DI REL',Cm(1.25,.40,1.1),u-1.7,'good')}});
S(17,0,{set:'luar',st:(u,T,t)=>{reset(t);jalan(1210);TR.position.set(0,m(-.03),m(-.10))},cam:u=>P(33-u*.5,8.5,24-u*.3,4,.4,0,40),fx:u=>{FX.label('Kereta uji, kosong',W_(TR,2,3.6,0),u-.4,40,-250)}});
S(17,.52,{set:'roda',near:.05,st:(u,T,t)=>{reset(t);rodaSt(0,0,0,-.138,-.070)},cam:u=>P(3.35-u*.10,.42,1.55-u*.03,.6,-.02,.62,40),fx:u=>{FX.label('Roda keluar rel',W_(BOG,1.25,.05,.70),u-.3,-230,-330);FX.label('Ditahan besi L',W_(BOG,1.4,.05,.95),u-.8,60,210)}});
S(18,0,{set:'luar',near:.05,st:(u,T,t)=>{reset(t);jalan(1330);mode('rp');isi(1.8,.9)},cam:u=>P(2.95-u*.04,2.52,.62,1.0,2.22,-.44,53)});
S(18,.50,{set:'luar',st:(u,T,t)=>{reset(t);jalan(1452);KT2.visible=true;KT2.position.set(m(-30),0,m(-4.3))},cam:u=>P(46-u*.8,15,36-u*.3,2,0,-2,40),fx:u=>{FX.chip('0 PENUMPANG LUKA',W_(TR,2,8,0),u-.4,'good')}});
S(19,0,{set:'stasiun',near:.05,st:(u,T,t)=>{reset(t);org(ambil(PL,stasiun),1.2,4.3,.10,PY).set(.5+.5*Math.sin(u*7.5),-.03,-.02)},cam:u=>P(1.75-u*.02,2.72,7.6-u*.05,1.12,2.55,2.5,40),fx:u=>{FX.confetti(u);FX.boom('SELAMAT!',Cm(1.2,3.62,4.2),u-.1,'#3c6bff',1.3,118)}});
S(19,.50,{set:'stasiun',near:.05,st:(u,T,t)=>{reset(t);org(ambil(PL,stasiun),1.2,4.3,.10,PY).set(.5+.5*Math.sin((u+2.4)*7.5),-.03,-.02)},cam:u=>P(3.6+u*.05,2.95,9.6+u*.08,1.05,2.1,2.2,42),fx:u=>{FX.confetti(u+2.4)}});
S(20,0,{set:'luar',loop:1,st:(u,T,t)=>hookSt(u-.301333,t),cam:u=>u===.301333?camA():camA(u-.301333)});
