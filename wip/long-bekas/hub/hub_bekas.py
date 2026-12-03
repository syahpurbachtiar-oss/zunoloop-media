TITLE = "5 Barang Buangan yang Ternyata Berharga"
SLUG = "long-bekas-hub"
HOOK = "BUANGAN JADI BERHARGA?!"
N = 5
GAP = 1.05
MAQ = r"""
// 1 HP bekas + medali emas berpita
{const g=PEDS[0];mk(box(.075,.012,.15,.01),Ms({color:0x1b1d21,roughness:.3}),g,[-.1,TOP+.006,.02],[0,.35,0]);mk(box(.065,.002,.13,.004),Ms({color:0x2a4a7a,roughness:.15,emissive:0x0a1a33,emissiveIntensity:.5}),g,[-.1,TOP+.0125,.02],[0,.35,0]);
 mk(box(.075,.012,.15,.01),Ms({color:0xb9bdc2,roughness:.35,metalness:.5}),g,[-.02,TOP+.006,-.1],[0,-.5,0]);
 const md=new THREE.Group();md.position.set(m(.13),m(TOP+.07),m(.06));md.rotation.y=-.4;g.add(md);mk(cyl(.055,.055,.01,32).rotateX(PI/2),Ms({color:0xe2b43a,roughness:.25,metalness:.85}),md,[0,0,0]);
 mk(box(.03,.08,.004),Ms({color:0x2a4fb0,roughness:.7}),md,[0,.085,-.004]);mk(box(.008,.07,.008),DSTEEL,g,[.13,TOP+.035,.04])}
// 2 bus gas hijau, tangki di atap
{const g=PEDS[1];const bus=new THREE.Group();bus.position.set(0,m(TOP),0);bus.rotation.y=-.35;g.add(bus);COL.item(bus,[-m(.15),m(.07),0],[m(.15),m(.07),0],m(.05),'bus-maket');
 mk(box(.34,.12,.1,.012),Ms({color:0x3a9a5a,roughness:.5}),bus,[0,.075,0]);mk(box(.3,.035,.102),Ms({color:0x22303c,roughness:.2}),bus,[.01,.1,0]);mk(box(.2,.03,.08,.008),Ms({color:0xe9ecef,roughness:.4}),bus,[0,.15,0]);
 for(const x of[-.11,.11])for(const z of[-.05,.05])mk(cyl(.022,.022,.014,14).rotateX(PI/2),Ms({color:0x15171a}),bus,[x,.022,z])}
// 3 bak larva + lalat dewasa
{const g=PEDS[2];mk(box(.3,.03,.2,.006),Ms({color:0x2a2c30,roughness:.6}),g,[-.02,TOP+.015,0]);mk(box(.28,.008,.18),Ms({color:0x5a4630,roughness:1}),g,[-.02,TOP+.031,0]);
 for(let i=0;i<22;i++)mk(new THREE.CapsuleGeometry(m(.004),m(.012),3,6).rotateZ(PI/2),Ms({color:0xefe6d0,roughness:.6}),g,[-.15+hash(i)*.26,TOP+.038,-.08+hash(i+.5)*.16],[0,hash(i+.2)*3,0]);
 const fl=new THREE.Group();fl.position.set(m(.17),m(TOP+.004),m(.12));fl.rotation.y=.6;g.add(fl);mk(new THREE.CapsuleGeometry(m(.008),m(.03),4,8).rotateZ(PI/2),Ms({color:0x121316,roughness:.35}),fl,[0,.009,0]);
 for(const z of[-1,1])mk(box(.028,.001,.012),new THREE.MeshStandardMaterial({color:0x8a9aa8,transparent:true,opacity:.45,roughness:.2,depthWrite:false}),fl,[-.01,.019,z*.009],[0,z*.4,0])}
// 4 gajah + cangkir kopi
{const g=PEDS[3];const el=new THREE.Group();el.position.set(m(-.07),m(TOP),0);el.rotation.y=.5;g.add(el);const gr=Ms({color:0x8a8f96,roughness:.8});
 mk(new THREE.SphereGeometry(m(.08),20,14),gr,el,[0,.13,0],null,[1.3,1,1]);mk(new THREE.SphereGeometry(m(.05),16,12),gr,el,[.11,.16,0]);mk(cyl(.012,.018,.1,10),gr,el,[.15,.1,0],[0,0,.3]);
 for(const z of[-.025,.025])mk(new THREE.SphereGeometry(m(.035),12,8),gr,el,[.1,.17,z*1.9],null,[.3,1,1]);for(const x of[-.06,.06])for(const z of[-.04,.04])mk(cyl(.018,.018,.08,10),gr,el,[x,.04,z]);
 mk(cyl(.035,.03,.05,20),Ms({color:0xf6f4ee}),g,[.16,TOP+.025,.1]);mk(cyl(.031,.031,.004,20),Ms({color:0x3a2212}),g,[.16,TOP+.049,.1]);mk(cyl(.055,.055,.006,24),Ms({color:0xf6f4ee}),g,[.16,TOP+.003,.1])}
// 5 laut biru tua + kapal induk di dasar + ikan
{const g=PEDS[4];mk(cyl(.27,.27,.02,32),Ms({color:0x14528f,roughness:.2}),g,[0,TOP+.01,0]);const sh=Ms({color:0x6d747b,roughness:.6});
 mk(box(.36,.03,.07,.006),sh,g,[0,TOP+.035,0],[0,.3,0]);mk(box(.05,.05,.025),sh,g,[.03,TOP+.075,.035],[0,.3,0]);mk(box(.006,.04,.006),sh,g,[.03,TOP+.12,.035]);
 for(let i=0;i<6;i++)mk(new THREE.ConeGeometry(m(.008),m(.026),8).rotateZ(-PI/2),Ms({color:[0xe76f51,0xe9c46a,0x2a9d8f][i%3],roughness:.5}),g,[-.15+i*.06,TOP+.08+hash(i)*.05,-.09+hash(i+.3)*.04],[0,hash(i)*2,0])}
"""
ANIM = " // (tanpa animasi maket tambahan)"
QZ = [['emas murni', 'isinya perak', 1], ['5 orang', '500 orang', 0], ['bisa makan', 'tidak bisa makan', 1], ['3 kilo', '33 kilo', 1], ['37 menit', '5 jam', 0]]
LINES = [
 "HP bekas jadi medali Olimpiade, kotoran jadi bahan bakar bus… sampai kapal induk sengaja ditenggelamkan!",
 "Di video ini kita bongkar lima barang buangan yang ternyata berharga. Yang terakhir paling nggak masuk akal!",
 "Nomor satu: medali Olimpiade Tokyo.",
 "Tebak dulu: medali emasnya emas murni, atau isinya perak?",
 "Isinya perak, cuma dilapisi emas! Nomor dua: bus di kota Bristol, Inggris.",
 "Tebak: gas satu tangki bus itu setara kotoran berapa orang setahun? 5 orang, atau 500 orang?",
 "Cuma 5 orang! Kalau sampai sini kamu kaget, subscribe dulu… masih ada tiga lagi, makin aneh.",
 "Nomor tiga: pabrik larva dekat Jakarta. Tebak: lalat dewasanya bisa makan, atau nggak punya mulut yang berfungsi?",
 "Nggak punya mulut yang berfungsi! Nomor empat: kopi termahal dari Thailand.",
 "Tebak: butuh berapa kilo buah kopi untuk 1 kilo kopinya? 3 kilo, atau 33 kilo?",
 "33 kilo! Dan nomor lima, yang paling nggak masuk akal…",
 "Tebak: kapal induk sepanjang 271 meter ini tenggelam berapa lama? 37 menit, atau 5 jam?",
 "Cuma 37 menit! Lima barang buangan, lima cara jadi berharga.",
 "Selamat, kamu sekarang tahu rahasia yang nggak diketahui kebanyakan orang!",
 "Tonton video berikutnya di layar ini, dan subscribe biar nggak ketinggalan!"]
TTS = [
 "HP bekas jadi medali Olimpiade, kotoran jadi bahan bakar bus… sampai kapal induk sengaja ditenggelamkan!",
 "Di video ini kita bongkar lima barang buangan yang ternyata berharga. Yang terakhir paling nggak masuk akal!",
 "Nomor satu: medali Olimpiade Tokyo.",
 "Tebak dulu: medali emasnya emas murni, atau isinya perak?",
 "Isinya perak, cuma dilapisi emas! Nomor dua: bus di kota Bristol, Inggris.",
 "Tebak: gas satu tangki bus itu setara kotoran berapa orang setahun? Lima orang, atau lima ratus orang?",
 "Cuma lima orang! Kalau sampai sini kamu kaget, subscribe dulu… masih ada tiga lagi, makin aneh.",
 "Nomor tiga: pabrik larva dekat Jakarta. Tebak: lalat dewasanya bisa makan, atau nggak punya mulut yang berfungsi?",
 "Nggak punya mulut yang berfungsi! Nomor empat: kopi termahal dari Thailand.",
 "Tebak: butuh berapa kilo buah kopi untuk satu kilo kopinya? Tiga kilo, atau tiga puluh tiga kilo?",
 "Tiga puluh tiga kilo! Dan nomor lima, yang paling nggak masuk akal…",
 "Tebak: kapal induk sepanjang dua ratus tujuh puluh satu meter ini tenggelam berapa lama? Tiga puluh tujuh menit, atau lima jam?",
 "Cuma tiga puluh tujuh menit! Lima barang buangan, lima cara jadi berharga.",
 "Selamat, kamu sekarang tahu rahasia yang nggak diketahui kebanyakan orang!",
 "Tonton video berikutnya di layar ini, dan subscribe biar nggak ketinggalan!"]
CHIPS = ["BUANGAN JADI BERHARGA?!", "5 BARANG BUANGAN", "#1 HP BEKAS → MEDALI", "TEBAK DULU", "#2 KOTORAN → BUS", "TEBAK DULU",
         "MASIH ADA 3 LAGI", "#3 SAMPAH DAPUR → LARVA", "#4 KOTORAN GAJAH → KOPI", "TEBAK DULU", "#5 KAPAL INDUK → TERUMBU", "TEBAK DULU",
         "5 BARANG BUANGAN", "", ""]
KEYS = ["kotoran", "lima", "Nomor satu", "Tebak", "Nomor dua", "Tebak", "subscribe", "Nomor tiga", "Nomor empat", "Tebak", "nomor lima", "Tebak",
        "berharga", "Selamat", "subscribe"]
SHOTS = r"""// K0 pembuka markas (cuplikan maket) + K1
const fW=(i,word)=>{const w=L[i].split(/\s+/);const j=w.findIndex(x=>x.toLowerCase().startsWith(word));return j<0?.5:j/w.length};
S(0,0,{a:1,cam:(u)=>{pointAt(0,u);const p=tgtM(0);return[orb(p,lerp(1.6,.9,cl(u/2,0,1)),lerp(.25,.5,cl(u/2,0,1)),-.9+u*.45),p,36]}});
S(0,fW(0,'kotoran'),{a:1,cam:(u)=>{pointAt(1,u);const p=tgtM(1);return[orb(p,.95+u*.05,.22+u*.06,.9-u*.5),p.clone().add(Cm(0,.04,0)),36]}});
S(0,fW(0,'sampai'),{a:1,cam:(u)=>{pointAt(4,u);const p=tgtM(4);const e=e3(cl(u/2.2,0,1));return[orb(p,lerp(2.4,1.5,e),lerp(.9,.55,e),lerp(-.15,-.55,e)),p.clone().add(Cm(.15,.32,0)),40]}});
S(1,0,{a:1,cam:(u,T)=>{sweep(u,T);const e=e3(cl(u/(T*.95),0,1));return[Cm(lerp(-2.6,.4,e),lerp(1.05,2.3,e),lerp(1.4,5.1,e)),Cm(lerp(-1.6,.6,e),lerp(.95,1.05,e),lerp(0,-.3,e)),lerp(36,46,e)]}});
S(1,fW(1,'yang')>.5?fW(1,'yang'):.62,{a:1,cam:(u,T)=>{pointAt(4,u);A.gaze=null;const h=headW(),e=e3(cl(u/(T*.9),0,1));return[h.clone().add(Cm(lerp(-1.8,-.9,e),lerp(-.2,-.25,e),lerp(3.6,2.0,e))),h.clone().add(Cm(-.3,-.35,0)),38]}});
const BAB=[[2,3],[4,5],[7,7],[8,9],[10,11]];const SPK=2;
BAB.forEach(([ln,lq],k)=>{
 if(k>0&&k!==SPK){S(ln,0,{a:1,cam:(u)=>{pointAt(k-1,u);return closeM(k-1,u)},fx:(u)=>quiz(k-1,u,true)});S(ln,fN(ln),{a:1,cam:(u)=>{pointAt(k,u);return medM(k,u)}})}
 else if(k===0)S(ln,0,{a:1,cam:(u,T)=>{pointAt(k,u);A.root.updateMatrixWorld(true);const r=A.root.position.clone(),e=e3(cl(u/T,0,1));return[r.clone().add(Cm(lerp(-2.2,-1.2,e),1.45,lerp(2.9,2.6,e))),r.clone().add(Cm(-.3,1.05,.1)),42]}});
 if(k===SPK){S(ln,0,{a:1,cam:(u)=>{pointAt(k,u);return medM(k,u)}});S(ln,.4,{a:1,cam:(u)=>{pointAt(k,u);return closeM(k,u)},fx:(u)=>quiz(k,u,false)})}
 else S(lq,0,{a:1,cam:(u)=>{pointAt(k,u);return closeM(k,u)},fx:(u)=>quiz(k,u,false)})});
S(6,0,{a:1,cam:(u)=>{pointAt(1,u);return closeM(1,u)},fx:(u)=>quiz(1,u,true)});
S(6,.3,{a:1,cam:(u)=>{aK();A.gaze=null;A.act('wave',u+1,'happy');return faceCU()},fx:(u)=>FX.boom('SUBSCRIBE!',{x:1380,y:420},u-.3,'#ff3b3b',2.2,110)});
S(12,0,{a:1,cam:(u)=>{pointAt(4,u);return closeM(4,u)},fx:(u)=>quiz(4,u,true)});
S(12,.3,{a:1,cam:(u,T)=>{sweep(u,T);const p=e3(cl(u/T,0,1));return[Cm(lerp(-2.4,1.4,p),1.7,3.4),Cm(lerp(-2.2,.9,p),1.0,0),40]}});
S(13,0,{a:1,cam:(u)=>{aK();A.gaze=null;A.act('celebrate',u,'happy');return faceCU()},fx:(u)=>{FX.confetti(u);FX.boom('SELAMAT!',{x:1300,y:380},nsh(u-.2),'#2f6bff',2.76,130)}});
S(14,0,{a:1,cam:(u)=>{aK();A.gaze=null;A.act('wave',u+1,'happy');const [p,t,f]=camA();return[p.clone().add(Cm(-.6+u*.18,-.2+u*.04,-.4+u*.12)),t,f]}});
BAB.forEach(([ln],k)=>MOVES.push({t0:k===0||k===SPK?ST[ln]:ST[ln]+fN(ln)*DUR[ln],k}));MOVES.push({t0:ST[12]+.3*DUR[12],k:-1});MOVES.sort((a,b)=>a.t0-b.t0);"""
CUTS = [4, 6, 8, 10, 12]
CHAPTERS = ["Pembuka: 5 barang buangan yang ternyata berharga", "#1 HP bekas jadi medali Olimpiade (Tokyo)", "#2 Bus jalan pakai gas kotoran (Bristol)",
            "#3 Sampah dapur jadi pakan ikan lewat larva lalat (dekat Jakarta)", "#4 Kopi termahal dari kotoran gajah (Thailand)", "#5 Kapal induk sengaja ditenggelamkan jadi terumbu (Florida)",
            "Rangkuman & penutup"]
