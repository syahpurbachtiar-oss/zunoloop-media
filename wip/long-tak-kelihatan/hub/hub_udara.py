TITLE = "6 Hal Tak Kelihatan yang Ternyata Berguna"
SLUG = "long-udara-hub"
HOOK = "TAK KELIHATAN TAPI BERGUNA?!"
N = 6
GAP = .9
MAQ = r"""
// 1 hydropanel (2 panel miring di rangka) + tangki air
{const g=PEDS[0];const pan=Ms({color:0x1d3047,roughness:.25,metalness:.35});
 for(const x of[-.11,.11]){mk(box(.18,.014,.26,.004),pan,g,[x,TOP+.115,-.01],[.5,0,0]);mk(box(.012,.075,.012),DSTEEL,g,[x,TOP+.0375,.1]);mk(box(.012,.17,.012),DSTEEL,g,[x,TOP+.085,-.12])}
 mk(box(.4,.012,.012),DSTEEL,g,[0,TOP+.07,.1]);COL.solid(mk(cyl(.045,.045,.11,20),Ms({color:0xe9eef2,roughness:.5}),g,[.2,TOP+.055,.15]),null,'tangki-maket');mk(cyl(.012,.012,.02,10),Ms({color:0x2f8ad6}),g,[.2,TOP+.12,.15])}
// 2 mesin Orca (kotak kipas) + batu basal berkristal kalsit putih
{const g=PEDS[1];const ct=Ms({color:0x9aa3aa,roughness:.6});for(const y of[.045,.135]){mk(box(.22,.085,.1,.006),ct,g,[-.07,TOP+y,-.07]);for(const x of[-.12,-.07,-.02])mk(cyl(.019,.019,.006,16).rotateX(PI/2),Ms({color:0x2a2e33}),g,[x,TOP+y,-.017])}
 mk(new THREE.DodecahedronGeometry(m(.085)),Ms({color:0x34373c,roughness:1}),g,[.14,TOP+.07,.09],null,[1.2,.8,1]);
 for(let i=0;i<7;i++)mk(new THREE.OctahedronGeometry(m(.012)),Ms({color:0xf6f6f2,roughness:.4}),g,[.14+(hash(i)-.5)*.13,TOP+.115+hash(i+.4)*.012,.09+(hash(i+.8)-.5)*.1],[i,i*.7,0])}
// 3 menara penyedot polusi (sirip aluminium) + cincin berbatu hitam
{const g=PEDS[2];const al=Ms({color:0xc9ced3,roughness:.3,metalness:.5});mk(box(.08,.34,.08),Ms({color:0x8d949b,roughness:.5}),g,[-.06,TOP+.17,-.02]);
 for(let i=0;i<9;i++)mk(box(.12,.008,.12),al,g,[-.06,TOP+.03+i*.036,-.02]);
 COL.item(mk(new THREE.TorusGeometry(m(.035),m(.008),12,32).rotateX(PI/2),Ms({color:0xd9b24a,roughness:.25,metalness:.8}),g,[.15,TOP+.008,.12]),[0,0,0],[0,0,0],m(.03),'cincin-maket');mk(box(.016,.016,.016),Ms({color:0x111214,roughness:.6}),g,[.15,TOP+.024,.085])}
// 4 knalpot + tabung penangkap jelaga + spidol
{const g=PEDS[3];const ex=Ms({color:0x5d6268,roughness:.4,metalness:.6});mk(cyl(.022,.022,.2,16).rotateZ(PI/2),ex,g,[-.1,TOP+.05,-.05]);mk(cyl(.042,.042,.12,20).rotateZ(PI/2),Ms({color:0xb9bfc5,roughness:.3,metalness:.6}),g,[.05,TOP+.05,-.05]);
 mk(box(.03,.012,.012),Ms({color:0x2f8ad6,emissive:0x1a5aa8,emissiveIntensity:.6}),g,[.05,TOP+.096,-.05]);
 mk(cyl(.013,.013,.2,14).rotateZ(PI/2),Ms({color:0x15171a,roughness:.5}),g,[.02,TOP+.013,.13],[0,.3,0]);mk(cyl(.014,.014,.05,14).rotateZ(PI/2),Ms({color:0x2a2c30}),g,[.13,TOP+.014,.1],[0,.3,0])}
// 5 stasiun + gedung kantor, pipa air hangat
{const g=PEDS[4];mk(box(.24,.08,.14),Ms({color:0xd8c9a8,roughness:.8}),g,[-.07,TOP+.04,0]);mk(cyl(.07,.07,.24,20,1,false,0,PI).rotateZ(PI/2).rotateX(-PI/2),Ms({color:0x6f7f8e,roughness:.5}),g,[-.07,TOP+.08,0],null,[1,.6,1]);
 mk(box(.09,.24,.09),Ms({color:0x5f86a8,roughness:.2,metalness:.3}),g,[.17,TOP+.12,-.02]);for(let i=0;i<6;i++)mk(box(.092,.004,.092),Ms({color:0xdde3e8}),g,[.17,TOP+.03+i*.035,-.02]);
 mk(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([Cm(.05,TOP+.012,.06),Cm(.09,TOP+.012,.07),Cm(.13,TOP+.012,.04)]),12,m(.008),8),Ms({color:0xe4572e,roughness:.5}),g)}
// 6 kaus keringat + gelas kecil berisi air
{const g=PEDS[5];const ts=Ms({color:0x3a7bd5,roughness:.9});mk(box(.15,.012,.17,.005),ts,g,[-.06,TOP+.006,0],[0,.25,0]);
 for(const s of[-1,1])mk(box(.07,.012,.06,.005),ts,g,[-.06+s*.1*Math.cos(.25),TOP+.006,-.06+s*.1*Math.sin(-.25)],[0,.25+s*.5,0]);
 mk(cyl(.03,.026,.08,20,1,true),new THREE.MeshStandardMaterial({color:0xdff2ff,roughness:.05,transparent:true,opacity:.35,side:THREE.DoubleSide,depthWrite:false}),g,[.15,TOP+.04,.08]);mk(cyl(.026,.025,.012,20),Ms({color:0x7cc4ef,roughness:.1}),g,[.15,TOP+.007,.08])}
"""
ANIM = " // (tanpa animasi maket tambahan)"
QZ = [['3 liter', '30 liter', 0], ['2 tahun', '200 tahun', 0], ['saringan biasa', 'listrik statis', 1], ['1 tetes', '1 spidol', 1], ['±15 persen', '90 persen', 0], ['1 gelas', 'seteguk', 1]]
LINES = [
 "Air minum dari udara gurun, polusi jadi cincin… sampai keringat orang jadi air minum!",
 "Di video ini kita bongkar enam hal yang nggak kelihatan, tapi ternyata berguna. Yang terakhir paling bikin geli!",
 "Nomor satu: panel ajaib di gurun Arizona.",
 "Tebak dulu: satu panel bikin berapa air minum sehari? 3 liter, atau 30 liter?",
 "Jawabannya sekitar 3 liter! Nomor dua: mesin penyedot karbon di Islandia.",
 "Tebak: berapa lama sampai CO₂-nya jadi batu? 2 tahun, atau 200 tahun?",
 "Cuma sekitar 2 tahun! Kalau sampai sini kamu kaget, subscribe dulu… masih ada empat lagi, makin aneh.",
 "Nomor tiga: menara penyedot polusi di Belanda. Tebak: debunya ditangkap pakai saringan biasa, atau listrik statis?",
 "Listrik statis! Nomor empat: tabung ajaib di ujung knalpot India.",
 "Tebak: 45 menit asap knalpot jadi tinta berapa banyak? 1 tetes, atau 1 spidol?",
 "Satu spidol penuh! Nomor lima: stasiun kereta di Swedia.",
 "Tebak: panas tubuh penumpang menyumbang berapa persen pemanas gedung sebelah? Sekitar 15 persen, atau 90 persen?",
 "Cuma sekitar 5 sampai 25 persen! Dan nomor enam, yang paling bikin geli…",
 "Tebak: satu kaus keringatan jadi air minum berapa banyak? 1 gelas, atau cuma seteguk?",
 "Cuma seteguk! Enam hal yang nggak kelihatan, enam cara jadi berguna.",
 "Selamat, kamu sekarang tahu rahasia yang nggak diketahui kebanyakan orang!",
 "Tonton video berikutnya di layar ini, dan subscribe biar nggak ketinggalan!"]
TTS = [
 "Air minum dari udara gurun, polusi jadi cincin… sampai keringat orang jadi air minum!",
 "Di video ini kita bongkar enam hal yang nggak kelihatan, tapi ternyata berguna. Yang terakhir paling bikin geli!",
 "Nomor satu: panel ajaib di gurun Arizona.",
 "Tebak dulu: satu panel bikin berapa air minum sehari? Tiga liter, atau tiga puluh liter?",
 "Jawabannya sekitar tiga liter! Nomor dua: mesin penyedot karbon di Islandia.",
 "Tebak: berapa lama sampai CO dua-nya jadi batu? Dua tahun, atau dua ratus tahun?",
 "Cuma sekitar dua tahun! Kalau sampai sini kamu kaget, subscribe dulu… masih ada empat lagi, makin aneh.",
 "Nomor tiga: menara penyedot polusi di Belanda. Tebak: debunya ditangkap pakai saringan biasa, atau listrik statis?",
 "Listrik statis! Nomor empat: tabung ajaib di ujung knalpot India.",
 "Tebak: empat puluh lima menit asap knalpot jadi tinta berapa banyak? Satu tetes, atau satu spidol?",
 "Satu spidol penuh! Nomor lima: stasiun kereta di Swedia.",
 "Tebak: panas tubuh penumpang menyumbang berapa persen pemanas gedung sebelah? Sekitar lima belas persen, atau sembilan puluh persen?",
 "Cuma sekitar lima sampai dua puluh lima persen! Dan nomor enam, yang paling bikin geli…",
 "Tebak: satu kaus keringatan jadi air minum berapa banyak? Satu gelas, atau cuma seteguk?",
 "Cuma seteguk! Enam hal yang nggak kelihatan, enam cara jadi berguna.",
 "Selamat, kamu sekarang tahu rahasia yang nggak diketahui kebanyakan orang!",
 "Tonton video berikutnya di layar ini, dan subscribe biar nggak ketinggalan!"]
CHIPS = ["TAK KELIHATAN TAPI BERGUNA?!", "6 HAL TAK KELIHATAN", "#1 UDARA → AIR MINUM", "TEBAK DULU", "#2 CO₂ → BATU", "TEBAK DULU",
         "MASIH ADA 4 LAGI", "#3 POLUSI → CINCIN", "#4 ASAP KNALPOT → TINTA", "TEBAK DULU", "#5 PANAS TUBUH → PEMANAS", "TEBAK DULU",
         "#6 KERINGAT → AIR MINUM", "TEBAK DULU", "6 HAL TAK KELIHATAN", "", ""]
KEYS = ["udara", "enam", "Nomor satu", "Tebak", "Nomor dua", "Tebak", "subscribe", "Nomor tiga", "Nomor empat", "Tebak", "Nomor lima", "Tebak",
        "nomor enam", "Tebak", "berguna", "Selamat", "subscribe"]
SHOTS = r"""// K0 pembuka markas (cuplikan maket) + K1
const fW=(i,word)=>{const w=L[i].split(/\s+/);const j=w.findIndex(x=>x.toLowerCase().startsWith(word));return j<0?.5:j/w.length};
S(0,0,{a:1,cam:(u)=>{pointAt(0,u);const p=tgtM(0);return[orb(p,lerp(1.6,.9,cl(u/2,0,1)),lerp(.25,.5,cl(u/2,0,1)),-.9+u*.45),p,36]}});
S(0,fW(0,'polusi'),{a:1,cam:(u)=>{pointAt(2,u);const p=tgtM(2);return[orb(p,.95+u*.05,.22+u*.06,.9-u*.5),p.clone().add(Cm(0,.06,0)),36]}});
S(0,fW(0,'sampai'),{a:1,cam:(u)=>{pointAt(5,u);const p=tgtM(5);const e=e3(cl(u/2.2,0,1));return[orb(p,lerp(2.4,1.5,e),lerp(.9,.55,e),lerp(-.15,-.55,e)),p.clone().add(Cm(.15,.32,0)),40]}});
S(1,0,{a:1,cam:(u,T)=>{sweep(u,T);const e=e3(cl(u/(T*.95),0,1));return[Cm(lerp(-2.6,.4,e),lerp(1.05,2.3,e),lerp(1.4,5.1,e)),Cm(lerp(-1.6,.6,e),lerp(.95,1.05,e),lerp(0,-.3,e)),lerp(36,46,e)]}});
S(1,fW(1,'yang')>.5?fW(1,'yang'):.62,{a:1,cam:(u,T)=>{pointAt(5,u);A.gaze=null;const h=headW(),e=e3(cl(u/(T*.9),0,1));return[h.clone().add(Cm(lerp(-1.8,-.9,e),lerp(-.2,-.25,e),lerp(3.6,2.0,e))),h.clone().add(Cm(-.3,-.35,0)),38]}});
// tiap bab: "Nomor k" → tunjuk maket k; tebakan → close-up + 2 pilihan; jawaban di awal kalimat berikutnya
const BAB=[[2,3],[4,5],[7,7],[8,9],[10,11],[12,13]];const SPK=2;/* [kalimat 'Nomor', kalimat tebakan]; SPK = bab yang 'Nomor' & tebakan satu kalimat */
BAB.forEach(([ln,lq],k)=>{
 if(k>0&&k!==SPK){S(ln,0,{a:1,cam:(u)=>{pointAt(k-1,u);return closeM(k-1,u)},fx:(u)=>quiz(k-1,u,true)});S(ln,fN(ln),{a:1,cam:(u)=>{pointAt(k,u);return medM(k,u)}})}
 else if(k===0)S(ln,0,{a:1,cam:(u,T)=>{pointAt(k,u);A.root.updateMatrixWorld(true);const r=A.root.position.clone(),e=e3(cl(u/T,0,1));return[r.clone().add(Cm(lerp(-2.2,-1.2,e),1.45,lerp(2.9,2.6,e))),r.clone().add(Cm(-.3,1.05,.1)),42]}});
 if(k===SPK){S(ln,0,{a:1,cam:(u)=>{pointAt(k,u);return medM(k,u)}});S(ln,.42,{a:1,cam:(u)=>{pointAt(k,u);return closeM(k,u)},fx:(u)=>quiz(k,u,false)})}
 else S(lq,0,{a:1,cam:(u)=>{pointAt(k,u);return closeM(k,u)},fx:(u)=>quiz(k,u,false)})});
// subscribe (kalimat 6): jawaban #2 lalu ajakan
S(6,0,{a:1,cam:(u)=>{pointAt(1,u);return closeM(1,u)},fx:(u)=>quiz(1,u,true)});
S(6,.4,{a:1,cam:(u)=>{aK();A.gaze=null;A.act('wave',u+1,'happy');return faceCU()},fx:(u)=>FX.boom('SUBSCRIBE!',{x:1380,y:420},u-.3,'#ff3b3b',2.2,110)});
// penutup: jawaban #6 → rangkuman semua maket → Selamat → ajakan
S(14,0,{a:1,cam:(u)=>{pointAt(5,u);return closeM(5,u)},fx:(u)=>quiz(5,u,true)});
S(14,.3,{a:1,cam:(u,T)=>{sweep(u,T);const p=e3(cl(u/T,0,1));return[Cm(lerp(-2.4,1.4,p),1.7,3.4),Cm(lerp(-2.2,.9,p),1.0,0),40]}});
S(15,0,{a:1,cam:(u)=>{aK();A.gaze=null;A.act('celebrate',u,'happy');return faceCU()},fx:(u)=>{FX.confetti(u);FX.boom('SELAMAT!',{x:1300,y:380},nsh(u-.2),'#2f6bff',2.76,130)}});
S(16,0,{a:1,cam:(u)=>{aK();A.gaze=null;A.act('wave',u+1,'happy');const [p,t,f]=camA();return[p.clone().add(Cm(-.6+u*.18,-.2+u*.04,-.4+u*.12)),t,f]}});
BAB.forEach(([ln],k)=>MOVES.push({t0:k===0||k===SPK?ST[ln]:ST[ln]+fN(ln)*DUR[ln],k}));MOVES.push({t0:ST[14]+.3*DUR[14],k:-1});MOVES.sort((a,b)=>a.t0-b.t0);"""
CUTS = [4, 6, 8, 10, 12, 14]  # kalimat hub tempat segmen bab k disisipkan (sebelum kalimat ini)
CHAPTERS = ["Pembuka: 6 hal tak kelihatan yang ternyata berguna", "#1 Air minum dari udara gurun (Arizona)", "#2 CO₂ disedot lalu jadi batu (Islandia)",
            "#3 Polusi udara jadi cincin (Rotterdam)", "#4 Asap knalpot jadi tinta spidol (Bengaluru)", "#5 Panas tubuh menghangatkan gedung (Stockholm)",
            "#6 Keringat jadi air minum (Gothenburg)", "Rangkuman & penutup"]
