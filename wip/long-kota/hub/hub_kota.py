TITLE = "7 Rahasia Kota yang Diam-Diam Bekerja"
SLUG = "long-kota-hub"
HOOK = "MESIN KOTA DIAM-DIAM?!"
N = 7
GAP = .8
MAQ = r"""
// 1 menara uji lift: rangka 4 tiang + kabin + tali baja
{const g=PEDS[0];const st=Ms({color:0x9aa3aa,roughness:.4,metalness:.5});for(const x of[-.06,.06])for(const z of[-.06,.06])mk(box(.012,.4,.012),st,g,[x,TOP+.2,z]);
 for(let i=1;i<=4;i++)mk(box(.13,.008,.13),st,g,[0,TOP+i*.095,0]);COL.solid(mk(box(.09,.08,.09,.008),Ms({color:0xd9a441,roughness:.4,metalness:.3}),g,[0,TOP+.17,0]),null,'kabin-maket');
 for(const x of[-.015,0,.015])mk(cyl(.002,.002,.19,6),DSTEEL,g,[x,TOP+.305,0]);mk(cyl(.03,.03,.02,16).rotateX(PI/2),DSTEEL,g,[0,TOP+.4,0])}
// 2 pembangkit + menara transmisi + rumah ber-AC
{const g=PEDS[1];mk(box(.12,.09,.1),Ms({color:0xb9bec4,roughness:.6}),g,[-.12,TOP+.045,-.05]);mk(cyl(.018,.022,.16,12),Ms({color:0xd0d3d6}),g,[-.15,TOP+.17,-.07]);
 const tw=Ms({color:0x8b9198,roughness:.4,metalness:.5});mk(cyl(.004,.03,.26,4),tw,g,[.03,TOP+.13,0]);mk(box(.12,.006,.006),tw,g,[.03,TOP+.23,0]);
 mk(box(.11,.06,.09),Ms({color:0xf1e3c6,roughness:.8}),g,[.15,TOP+.03,.08]);mk(new THREE.ConeGeometry(m(.085),m(.05),4).rotateY(PI/4),Ms({color:0xb5523b,roughness:.8}),g,[.15,TOP+.085,.08]);
 mk(box(.04,.025,.015),Ms({color:0xf4f6f8,roughness:.4}),g,[.15,TOP+.035,.13])}
// 3 polder: waduk biru + rumah pompa + pipa melewati tanggul ke laut
{const g=PEDS[2];mk(box(.22,.012,.16),Ms({color:0x2f7fc4,roughness:.15}),g,[-.07,TOP+.006,.02]);mk(box(.025,.06,.3),Ms({color:0x8a8a80,roughness:.9}),g,[.12,TOP+.03,0]);
 mk(box(.08,.07,.08),Ms({color:0xd9d4c8,roughness:.8}),g,[.02,TOP+.035,-.1]);mk(box(.09,.012,.09),Ms({color:0x6a7178}),g,[.02,TOP+.076,-.1]);
 mk(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([Cm(.05,TOP+.04,-.1),Cm(.12,TOP+.09,-.1),Cm(.2,TOP+.03,-.1)]),16,m(.01),8),Ms({color:0x3b6ea5,roughness:.4,metalness:.3}),g);
 mk(box(.08,.008,.3),Ms({color:0x1d4f80,roughness:.15}),g,[.19,TOP+.004,0])}
// 4 eskalator miring + pegangan
{const g=PEDS[3];const gr=Ms({color:0x9aa1a8,roughness:.4,metalness:.5});const e=new THREE.Group();e.position.set(0,m(TOP),0);e.rotation.y=-.5;g.add(e);
 for(let i=0;i<8;i++)mk(box(.08,.012,.03),Ms({color:0x3a3d42,roughness:.5}),e,[-.12+i*.034,.02+i*.02,0]);
 for(const z of[-.05,.05]){mk(box(.32,.012,.006),Ms({color:0x15171a}),e,[0,.12,z],[0,0,.53]);mk(box(.3,.05,.004),gr,e,[0,.085,z],[0,0,.53])}}
// 5 kloset + irisan gedung tinggi dengan pipa tegak
{const g=PEDS[4];const wt=Ms({color:0xf6f7f8,roughness:.2});mk(cyl(.03,.035,.05,16),wt,g,[-.1,TOP+.025,.05]);mk(cyl(.045,.04,.03,20),wt,g,[-.1,TOP+.065,.06]);mk(box(.08,.07,.03),wt,g,[-.1,TOP+.09,.02]);
 const bl=Ms({color:0xc9ced3,roughness:.6});for(let i=0;i<6;i++)mk(box(.14,.006,.1),bl,g,[.08,TOP+.02+i*.06,-.05]);mk(box(.004,.33,.1),bl,g,[.01,TOP+.165,-.05]);
 mk(cyl(.008,.008,.36,10),Ms({color:0x8a9096,roughness:.4}),g,[.1,TOP+.18,-.07])}
// 6 laut + pelampung kuning + sensor di dasar
{const g=PEDS[5];mk(cyl(.26,.26,.02,32),Ms({color:0x14528f,roughness:.2}),g,[0,TOP+.01,0]);const y=Ms({color:0xf2c12e,roughness:.4});
 COL.item(mk(cyl(.035,.04,.03,16),y,g,[0,TOP+.035,0]),[0,0,0],[0,0,0],m(.04),'pelampung-maket');mk(cyl(.004,.004,.07,8),DSTEEL,g,[0,TOP+.085,0]);mk(box(.025,.015,.004),Ms({color:0xd23a2a}),g,[.012,TOP+.11,0]);
 mk(cyl(.0015,.0015,.1,6),Ms({color:0x222222}),g,[.06,TOP+.02,.04],[0,0,1.2])}
// 7 tiang listrik + isolator + kawat
{const g=PEDS[6];const pl=Ms({color:0xbfc3c7,roughness:.7});const cu=Ms({color:0xa9b0b6,roughness:.3,metalness:.7});
 for(const x of[-.14,.14]){mk(cyl(.008,.012,.36,10),pl,g,[x,TOP+.18,0]);mk(box(.012,.012,.16),Ms({color:0x6d7279}),g,[x,TOP+.34,0]);for(const z of[-.06,0,.06])mk(cyl(.006,.008,.02,8),Ms({color:0x9ad0c0,roughness:.3}),g,[x,TOP+.357,z])}
 for(const z of[-.06,0,.06])mk(cyl(.0018,.0018,.28,6).rotateZ(PI/2),cu,g,[0,TOP+.368,z]);mk(box(.06,.04,.004),Ms({color:0xf2c12e}),g,[-.14,TOP+.22,.011])}
"""
ANIM = " // (tanpa animasi maket tambahan)"
QZ = [['115 persen', '150 persen', 0], ['49,8 hertz', '45 hertz', 0], ['390 liter', '39 ribu liter', 1], ['½ meter/detik', '2 meter/detik', 0],
      ['±4 meter/detik', '60 meter/detik', 0], ['1–2 meter', '10 meter', 0], ['kebal listrik', 'kaki di kawat sama', 1]]
LINES = [
 "Kabel lift putus kok nggak jatuh, sejuta AC nyala kok listrik nggak padam… sampai kabel dua puluh ribu volt yang aman dihinggapi burung!",
 "Di video ini kita bongkar tujuh mesin kota yang diam-diam bekerja tiap hari. Yang terakhir paling bikin kaget!",
 "Nomor satu: menara uji lift setinggi 246 meter di Jerman.",
 "Tebak dulu: rem darurat lift terpicu kalau melaju minimal berapa persen dari kecepatan normal? 115 persen, atau 150 persen?",
 "115 persen! Nomor dua: listrik Jawa-Bali jam 7 malam.",
 "Tebak: frekuensi listriknya nggak boleh turun di bawah berapa? 49,8 hertz, atau 45 hertz?",
 "49,8 hertz! Kalau sampai sini kamu kaget, subscribe dulu… masih ada lima lagi, makin seru.",
 "Nomor tiga: rumah pompa Waduk Pluit, Jakarta. Tebak: tiga pompa besarnya memindahkan berapa air tiap detik? 390 liter, atau 39 ribu liter?",
 "39 ribu liter tiap detik! Nomor empat: eskalator stasiun MRT.",
 "Tebak: eskalator stasiun jalan berapa cepat? Setengah meter per detik, atau 2 meter per detik?",
 "Cuma setengah meter per detik! Nomor lima: kloset di lantai 50.",
 "Tebak: air flush dari lantai 50 sampai bawah lajunya sekitar berapa? 4 meter per detik, atau 60 meter per detik?",
 "Cuma sekitar 4 meter per detik! Nomor enam: pelampung pendeteksi tsunami di Samudra Pasifik.",
 "Tebak: di laut dalam, tsunami 2011 bikin air naik berapa? 1 sampai 2 meter, atau 10 meter?",
 "Cuma 1 sampai 2 meter! Dan nomor tujuh, yang paling bikin kaget…",
 "Tebak: burung di kabel listrik aman karena kebal listrik, atau karena kedua kakinya di kawat yang sama?",
 "Karena kedua kakinya di kawat yang sama! Tujuh mesin kota, semuanya kerja diam-diam buat kita.",
 "Selamat, kamu sekarang tahu rahasia yang nggak diketahui kebanyakan orang!",
 "Tonton video berikutnya di layar ini, dan subscribe biar nggak ketinggalan!"]
TTS = [
 "Kabel lift putus kok nggak jatuh, sejuta AC nyala kok listrik nggak padam… sampai kabel dua puluh ribu volt yang aman dihinggapi burung!",
 "Di video ini kita bongkar tujuh mesin kota yang diam-diam bekerja tiap hari. Yang terakhir paling bikin kaget!",
 "Nomor satu: menara uji lift setinggi dua ratus empat puluh enam meter di Jerman.",
 "Tebak dulu: rem darurat lift terpicu kalau melaju minimal berapa persen dari kecepatan normal? Seratus lima belas persen, atau seratus lima puluh persen?",
 "Seratus lima belas persen! Nomor dua: listrik Jawa-Bali jam tujuh malam.",
 "Tebak: frekuensi listriknya nggak boleh turun di bawah berapa? Empat puluh sembilan koma delapan hertz, atau empat puluh lima hertz?",
 "Empat puluh sembilan koma delapan hertz! Kalau sampai sini kamu kaget, subscribe dulu… masih ada lima lagi, makin seru.",
 "Nomor tiga: rumah pompa Waduk Pluit, Jakarta. Tebak: tiga pompa besarnya memindahkan berapa air tiap detik? Tiga ratus sembilan puluh liter, atau tiga puluh sembilan ribu liter?",
 "Tiga puluh sembilan ribu liter tiap detik! Nomor empat: eskalator stasiun MRT.",
 "Tebak: eskalator stasiun jalan berapa cepat? Setengah meter per detik, atau dua meter per detik?",
 "Cuma setengah meter per detik! Nomor lima: kloset di lantai lima puluh.",
 "Tebak: air flush dari lantai lima puluh sampai bawah lajunya sekitar berapa? Empat meter per detik, atau enam puluh meter per detik?",
 "Cuma sekitar empat meter per detik! Nomor enam: pelampung pendeteksi tsunami di Samudra Pasifik.",
 "Tebak: di laut dalam, tsunami dua ribu sebelas bikin air naik berapa? Satu sampai dua meter, atau sepuluh meter?",
 "Cuma satu sampai dua meter! Dan nomor tujuh, yang paling bikin kaget…",
 "Tebak: burung di kabel listrik aman karena kebal listrik, atau karena kedua kakinya di kawat yang sama?",
 "Karena kedua kakinya di kawat yang sama! Tujuh mesin kota, semuanya kerja diam-diam buat kita.",
 "Selamat, kamu sekarang tahu rahasia yang nggak diketahui kebanyakan orang!",
 "Tonton video berikutnya di layar ini, dan subscribe biar nggak ketinggalan!"]
CHIPS = ["MESIN KOTA DIAM-DIAM?!", "7 MESIN KOTA", "#1 LIFT NGGAK JATUH", "TEBAK DULU", "#2 LISTRIK JAM 7", "TEBAK DULU", "MASIH ADA 5 LAGI",
         "#3 POMPA JAKARTA", "#4 ESKALATOR", "TEBAK DULU", "#5 FLUSH LANTAI 50", "TEBAK DULU", "#6 PELAMPUNG TSUNAMI", "TEBAK DULU",
         "#7 KABEL LISTRIK", "TEBAK DULU", "7 MESIN KOTA", "", ""]
KEYS = ["lift", "tujuh", "Nomor satu", "Tebak", "Nomor dua", "Tebak", "subscribe", "Nomor tiga", "Nomor empat", "Tebak", "Nomor lima", "Tebak",
        "Nomor enam", "Tebak", "nomor tujuh", "Tebak", "kawat", "Selamat", "subscribe"]
SHOTS = r"""// K0 pembuka markas (cuplikan maket) + K1
const fW=(i,word)=>{const w=L[i].split(/\s+/);const j=w.findIndex(x=>x.toLowerCase().startsWith(word));return j<0?.5:j/w.length};
S(0,0,{a:1,cam:(u)=>{pointAt(0,u);const p=tgtM(0);return[orb(p,lerp(1.6,.9,cl(u/2,0,1)),lerp(.25,.5,cl(u/2,0,1)),-.9+u*.45),p,36]}});
S(0,fW(0,'sejuta'),{a:1,cam:(u)=>{pointAt(1,u);const p=tgtM(1);return[orb(p,.95+u*.05,.22+u*.06,.9-u*.5),p.clone().add(Cm(0,.06,0)),36]}});
S(0,fW(0,'sampai'),{a:1,cam:(u)=>{pointAt(6,u);const p=tgtM(6);const e=e3(cl(u/2.2,0,1));return[orb(p,lerp(2.4,1.5,e),lerp(.9,.55,e),lerp(-.15,-.55,e)),p.clone().add(Cm(.15,.32,0)),40]}});
S(1,0,{a:1,cam:(u,T)=>{sweep(u,T);const e=e3(cl(u/(T*.95),0,1));return[Cm(lerp(-2.6,.4,e),lerp(1.05,2.3,e),lerp(1.4,5.1,e)),Cm(lerp(-1.6,.6,e),lerp(.95,1.05,e),lerp(0,-.3,e)),lerp(36,46,e)]}});
S(1,fW(1,'yang')>.5?fW(1,'yang'):.62,{a:1,cam:(u,T)=>{pointAt(6,u);A.gaze=null;const h=headW(),e=e3(cl(u/(T*.9),0,1));return[h.clone().add(Cm(lerp(-1.8,-.9,e),lerp(-.2,-.25,e),lerp(3.6,2.0,e))),h.clone().add(Cm(-.3,-.35,0)),38]}});
const BAB=[[2,3],[4,5],[7,7],[8,9],[10,11],[12,13],[14,15]];const SPK=2;
BAB.forEach(([ln,lq],k)=>{
 if(k>0&&k!==SPK){S(ln,0,{a:1,cam:(u)=>{pointAt(k-1,u);return closeM(k-1,u)},fx:(u)=>quiz(k-1,u,true)});S(ln,fN(ln),{a:1,cam:(u)=>{pointAt(k,u);return medM(k,u)}})}
 else if(k===0)S(ln,0,{a:1,cam:(u,T)=>{pointAt(k,u);A.root.updateMatrixWorld(true);const r=A.root.position.clone(),e=e3(cl(u/T,0,1));return[r.clone().add(Cm(lerp(-2.2,-1.2,e),1.45,lerp(2.9,2.6,e))),r.clone().add(Cm(-.3,1.05,.1)),42]}});
 if(k===SPK){S(ln,0,{a:1,cam:(u)=>{pointAt(k,u);return medM(k,u)}});S(ln,.3,{a:1,cam:(u)=>{pointAt(k,u);return closeM(k,u)},fx:(u)=>quiz(k,u,false)})}
 else S(lq,0,{a:1,cam:(u)=>{pointAt(k,u);return closeM(k,u)},fx:(u)=>quiz(k,u,false)})});
S(6,0,{a:1,cam:(u)=>{pointAt(1,u);return closeM(1,u)},fx:(u)=>quiz(1,u,true)});
S(6,.3,{a:1,cam:(u)=>{aK();A.gaze=null;A.act('wave',u+1,'happy');return faceCU()},fx:(u)=>FX.boom('SUBSCRIBE!',{x:1380,y:420},u-.3,'#ff3b3b',2.2,110)});
S(16,0,{a:1,cam:(u)=>{pointAt(6,u);return closeM(6,u)},fx:(u)=>quiz(6,u,true)});
S(16,.4,{a:1,cam:(u,T)=>{sweep(u,T);const p=e3(cl(u/T,0,1));return[Cm(lerp(-2.4,1.4,p),1.7,3.4),Cm(lerp(-2.2,.9,p),1.0,0),40]}});
S(17,0,{a:1,cam:(u)=>{aK();A.gaze=null;A.act('celebrate',u,'happy');return faceCU()},fx:(u)=>{FX.confetti(u);FX.boom('SELAMAT!',{x:1300,y:380},nsh(u-.2),'#2f6bff',2.76,130)}});
S(18,0,{a:1,cam:(u)=>{aK();A.gaze=null;A.act('wave',u+1,'happy');const [p,t,f]=camA();return[p.clone().add(Cm(-.6+u*.18,-.2+u*.04,-.4+u*.12)),t,f]}});
BAB.forEach(([ln],k)=>MOVES.push({t0:k===0||k===SPK?ST[ln]:ST[ln]+fN(ln)*DUR[ln],k}));MOVES.push({t0:ST[16]+.4*DUR[16],k:-1});MOVES.sort((a,b)=>a.t0-b.t0);"""
CUTS = [4, 6, 8, 10, 12, 14, 16]
CHAPTERS = ["Pembuka: 7 mesin kota yang diam-diam bekerja", "#1 Kabel lift putus, kok nggak jatuh? (Rottweil, Jerman)", "#2 Jam 7 malam, kok listrik nggak padam? (Jawa-Bali)",
            "#3 Jakarta lebih rendah dari laut, airnya dipompa (Pluit)", "#4 Ke mana hilangnya anak tangga eskalator? (MRT Jakarta)",
            "#5 Flush di lantai 50, kok pipanya nggak jebol?", "#6 Pelampung pendeteksi tsunami (Samudra Pasifik)", "#7 Kok burung di kabel listrik nggak kesetrum?",
            "Rangkuman & penutup"]
SEGS = ["s5_lift", "s1_grid", "s3_pompa", "s6_esk", "s4_flush", "s7_dart", "s2_bird"]
