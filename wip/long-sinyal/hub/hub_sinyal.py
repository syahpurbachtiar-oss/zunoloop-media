TITLE = "3 Sinyal Tak Terlihat yang Bekerja Tiap Hari"
SLUG = "long-sinyal-hub"
HOOK = "TAK TERLIHAT?!"
N = 3
GAP = 1.5
MAQ = r"""
// 1 parabola mini di atap kecil
{const g=PEDS[0];const d=new THREE.Group();d.position.set(0,m(TOP),0);g.add(d);const ST_=Ms({color:0xd9dcdf,metalness:.4,roughness:.4});
 mk(box(.12,.006,.09),Ms({color:0x7a3b2e,roughness:.7}),d,[0,.003,0]);mk(cyl(.003,.004,.07,10),ST_,d,[0,.04,0]);
 const dish=mk(new THREE.SphereGeometry(m(.05),24,12,0,PI*2,0,.6),Ms({color:0xeef0f1,roughness:.45,side:THREE.DoubleSide}),d,[0,.11,0]);dish.rotation.x=-PI/2-.6;
 mk(cyl(.002,.002,.06,8),ST_,d,[0,.1,.03],[.9,0,0]);mk(box(.012,.012,.016),Ms({color:0x2a2c2f}),d,[0,.115,.055]);COL.solid(d.children[0],null,'atap-maket');
 const rc=new THREE.Group();rc.position.set(m(.06),m(TOP),m(.04));g.add(rc);mk(box(.04,.012,.03,.003),Ms({color:0x202326}),rc,[0,.006,0]);COL.item(rc,[-m(.015),m(.006),0],[m(.015),m(.006),0],m(.005),'receiver-maket')}
// 2 HP dengan peta macet + mobil kecil
{const g=PEDS[1];const ph=new THREE.Group();ph.position.set(m(-.02),m(TOP+.004),0);ph.rotation.y=.3;g.add(ph);mk(box(.075,.008,.16,.006),Ms({color:0x202326,roughness:.6}),ph,[0,0,0]);
 mk(box(.068,.0085,.15),Ms({color:0xebe7df,roughness:.5}),ph,[0,.0005,0]);for(const [x,c] of[[-.015,0x34a853],[.0,0xf29900],[.015,0xea4335]])mk(box(.006,.009,.14),Ms({color:c,emissive:c,emissiveIntensity:.4}),ph,[x,.001,0]);
 COL.item(ph,[0,m(.002),-m(.07)],[0,m(.002),m(.07)],m(.004),'hp-maket');
 const car=new THREE.Group();car.position.set(m(.07),m(TOP),m(.03));g.add(car);mk(box(.045,.014,.02,.004),Ms({color:0xb02a2a,metalness:.4,roughness:.4}),car,[0,.011,0]);mk(box(.024,.012,.018,.004),Ms({color:0xb02a2a,metalness:.4,roughness:.4}),car,[-.003,.022,0]);
 for(const x of[-.014,.014])for(const s of[-1,1])mk(cyl(.005,.005,.004,12),Ms({color:0x1c1d1f}),car,[x,.005,s*.011],[PI/2,0,0]);COL.solid(car.children[0],null,'mobil-maket')}
// 3 jam atom mini (kotak rak) + HP berjam
{const g=PEDS[2];const ck=new THREE.Group();ck.position.set(m(.02),m(TOP),m(-.02));g.add(ck);mk(box(.11,.035,.08,.004),Ms({color:0xb9bec4,metalness:.4,roughness:.5}),ck,[0,.0175,0]);
 mk(box(.04,.014,.002),Ms({color:0x0b0c0d,emissive:0xff3b2f,emissiveIntensity:.5}),ck,[.02,.02,.041]);COL.solid(ck.children[0],null,'jam-atom-maket');
 const p=new THREE.Group();p.position.set(m(-.06),m(TOP+.004),m(.04));p.rotation.y=-.4;g.add(p);mk(box(.075,.008,.16,.006),Ms({color:0x202326,roughness:.6}),p,[0,0,0]);mk(box(.068,.0085,.15),Ms({color:0x1d4f7a,emissive:0x1d4f7a,emissiveIntensity:.4}),p,[0,.0005,0]);
 COL.item(p,[0,m(.002),-m(.07)],[0,m(.002),m(.07)],m(.004),'hp-jam-maket')}
"""
ANIM = " // (tanpa animasi maket tambahan)"
QZ = [['diam', 'ikut berputar seirama Bumi', 1], ['kamera di jalan', 'HP pengendara', 1], ['menara BTS', 'jam atom', 1]]
LINES = [
 "Sinyal tak terlihat bekerja tiap hari: di parabola, peta macet, sampai jam HP-mu!",
 "Di video ini kita bongkar tiga sinyal itu. Yang terakhir nyambung sampai ke jam atom!",
 "Nomor satu: parabola yang cukup menghadap satu titik di langit.",
 "Tebak dulu: satelitnya diam di langit, atau ikut berputar seirama Bumi?",
 "Ikut berputar seirama Bumi, makanya kelihatan diam! Nomor dua: peta macet Google Maps di Jakarta.",
 "Tebak: data macetnya datang dari mana? Kamera di jalan, atau HP para pengendara?",
 "Dari HP para pengendara! Kalau kamu suka dibongkar begini, subscribe dulu… masih ada satu lagi.",
 "Nomor tiga: jam di HP-mu. Tebak: jamnya disamakan ke mana? Menara BTS, atau jam atom?",
 "Jam atom, lewat server yang berantai! Tiga sinyal, tiga cara kerja yang nggak kelihatan.",
 "Selamat, kamu sekarang tahu ke mana sinyal-sinyal ini pergi!",
 "Tonton video berikutnya di layar ini, dan subscribe biar nggak ketinggalan!"]
TTS = list(LINES)
TTS[0] = "Sinyal tak terlihat bekerja tiap hari: di parabola, peta macet, sampai jam H P-mu!"
TTS[5] = "Tebak: data macetnya datang dari mana? Kamera di jalan, atau H P para pengendara?"
TTS[6] = "Dari H P para pengendara! Kalau kamu suka dibongkar begini, subscribe dulu… masih ada satu lagi."
TTS[7] = "Nomor tiga: jam di H P-mu. Tebak: jamnya disamakan ke mana? Menara B T S, atau jam atom?"
CHIPS = ["TAK TERLIHAT?!", "3 SINYAL", "#1 PARABOLA", "TEBAK DULU", "#2 PETA MACET", "TEBAK DULU", "MASIH ADA 1 LAGI",
         "#3 JAM HP", "3 SINYAL", "", ""]
KEYS = ["Sinyal", "tiga", "Nomor satu", "Tebak", "Nomor dua", "Tebak", "subscribe", "Nomor tiga", "Jam atom", "Selamat", "subscribe"]
SHOTS = r"""// K0 pembuka markas (cuplikan maket) + K1
const fW=(i,word)=>{const w=L[i].split(/\s+/);const j=w.findIndex(x=>x.toLowerCase().startsWith(word));return j<0?.5:j/w.length};
S(0,0,{a:1,cam:(u)=>{pointAt(0,u);const p=tgtM(0);return[orb(p,lerp(1.6,.9,cl(u/2,0,1)),lerp(.25,.5,cl(u/2,0,1)),-.9+u*.45),p,36]}});
S(0,fW(0,'kotak'),{a:1,cam:(u)=>{pointAt(1,u);const p=tgtM(1);return[orb(p,.95+u*.05,.22+u*.06,.9-u*.5),p.clone().add(Cm(0,.04,0)),36]}});
S(0,fW(0,'sampai'),{a:1,cam:(u)=>{pointAt(2,u);const p=tgtM(2);const e=e3(cl(u/2.2,0,1));return[orb(p,lerp(2.4,1.5,e),lerp(.9,.55,e),lerp(-.15,-.55,e)),p.clone().add(Cm(.15,.32,0)),40]}});
S(1,0,{a:1,cam:(u,T)=>{sweep(u,T);const e=e3(cl(u/(T*.95),0,1));return[Cm(lerp(-2.6,.4,e),lerp(1.05,2.3,e),lerp(1.4,5.1,e)),Cm(lerp(-1.6,.6,e),lerp(.95,1.05,e),lerp(0,-.3,e)),lerp(36,46,e)]}});
S(1,fW(1,'yang')>.5?fW(1,'yang'):.62,{a:1,cam:(u,T)=>{pointAt(2,u);A.gaze=null;const h=headW(),e=e3(cl(u/(T*.9),0,1));return[h.clone().add(Cm(lerp(-1.8,-.9,e),lerp(-.2,-.25,e),lerp(3.6,2.0,e))),h.clone().add(Cm(-.3,-.35,0)),38]}});
const BAB=[[2,3],[4,5],[7,7]];const SPK=2;
BAB.forEach(([ln,lq],k)=>{
 if(k>0&&k!==SPK){S(ln,0,{a:1,cam:(u)=>{pointAt(k-1,u);return closeM(k-1,u)},fx:(u)=>quiz(k-1,u,true)});S(ln,fN(ln),{a:1,cam:(u)=>{pointAt(k,u);return medM(k,u)}})}
 else if(k===0)S(ln,0,{a:1,cam:(u,T)=>{pointAt(k,u);A.root.updateMatrixWorld(true);const r=A.root.position.clone(),e=e3(cl(u/T,0,1));return[r.clone().add(Cm(lerp(-2.2,-1.2,e),1.45,lerp(2.9,2.6,e))),r.clone().add(Cm(-.3,1.05,.1)),42]}});
 if(k===SPK){S(ln,0,{a:1,cam:(u)=>{pointAt(k,u);return medM(k,u)}});S(ln,.3,{a:1,cam:(u)=>{pointAt(k,u);return closeM(k,u)},fx:(u)=>quiz(k,u,false)})}
 else S(lq,0,{a:1,cam:(u)=>{pointAt(k,u);return closeM(k,u)},fx:(u)=>quiz(k,u,false)})});
S(6,0,{a:1,cam:(u)=>{pointAt(1,u);return closeM(1,u)},fx:(u)=>quiz(1,u,true)});
S(6,.25,{a:1,cam:(u)=>{aK();A.gaze=null;A.act('wave',u+1,'happy');return faceCU()},fx:(u)=>FX.boom('SUBSCRIBE!',{x:1380,y:420},u-.3,'#ff3b3b',2.2,110)});
S(8,0,{a:1,cam:(u)=>{pointAt(2,u);return closeM(2,u)},fx:(u)=>quiz(2,u,true)});
S(8,.3,{a:1,cam:(u,T)=>{sweep(u,T);const p=e3(cl(u/T,0,1));return[Cm(lerp(-2.4,1.4,p),1.7,3.4),Cm(lerp(-2.2,.9,p),1.0,0),40]}});
S(9,0,{a:1,cam:(u)=>{aK();A.gaze=null;A.act('celebrate',u,'happy');return faceCU()},fx:(u)=>{FX.confetti(u);FX.boom('SELAMAT!',{x:1300,y:380},nsh(u-.2),'#2f6bff',2.76,130)}});
S(10,0,{a:1,cam:(u)=>{aK();A.gaze=null;A.act('wave',u+1,'happy');const [p,t,f]=camA();return[p.clone().add(Cm(-.6+u*.18,-.2+u*.04,-.4+u*.12)),t,f]}});
BAB.forEach(([ln],k)=>MOVES.push({t0:k===0||k===SPK?ST[ln]:ST[ln]+fN(ln)*DUR[ln],k}));MOVES.push({t0:ST[8]+.3*DUR[8],k:-1});MOVES.sort((a,b)=>a.t0-b.t0);"""
CUTS = [4, 6, 8]
CHAPTERS = ["Pembuka: 3 sinyal tak terlihat yang bekerja tiap hari", "#1 Parabola & satelit Merah Putih (Telkom-4)", "#2 Peta macet Google Maps (Jakarta)",
            "#3 Jam HP disamakan ke jam atom (SNSU-BSN Serpong)", "Rangkuman & penutup"]
SEGS = ["s1_parabola", "s2_maps", "s3_jam"]
