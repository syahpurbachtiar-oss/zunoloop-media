TITLE = "5 Teknologi yang Kerja Diam-Diam Tiap Hari"
SLUG = "long-tekno-hub"
HOOK = "KERJA DIAM-DIAM?!"
N = 5
GAP = 1.05
MAQ = r"""
// 1 HP + kode QR di dudukan kasir
{const g=PEDS[0];mk(box(.12,.16,.012,.006),Ms({color:0xf4f6f8,roughness:.5}),g,[.06,TOP+.09,-.05],[-.15,-.3,0]);
 for(let i=0;i<7;i++)for(let j=0;j<7;j++)if(hash(i*7+j+.3)>.45||((i<2||i>4)&&(j<2||j>4)))mk(box(.011,.011,.002),Ms({color:0x111214}),g,[.06+(i-3)*.012*Math.cos(-.3),TOP+.11+(3-j)*.012*Math.cos(.15),-.05+.008+(i-3)*.012*Math.sin(.3)],[-.15,-.3,0]);
 mk(box(.008,.08,.04),Ms({color:0x6d7279}),g,[.06,TOP+.03,-.07]);
 COL.item(mk(box(.065,.012,.13,.008),Ms({color:0x1b1d21,roughness:.3}),g,[-.12,TOP+.006,.06],[0,.4,0]),[0,0,0],[0,0,0],m(.06),'hp-maket');mk(box(.058,.002,.115,.004),Ms({color:0x2a8a5a,emissive:0x0a3a22,emissiveIntensity:.6}),g,[-.12,TOP+.0125,.06],[0,.4,0])}
// 2 rak server cache + rumah
{const g=PEDS[1];COL.solid(mk(box(.12,.26,.1,.006),Ms({color:0x22262b,roughness:.4}),g,[-.07,TOP+.13,-.03]),null,'rak-maket');
 for(let i=0;i<8;i++){mk(box(.1,.004,.002),Ms({color:0x4a5058}),g,[-.07,TOP+.03+i*.028,.021]);mk(box(.006,.006,.002),Ms({color:0x3ddc84,emissive:0x2bbd6e,emissiveIntensity:1}),g,[-.03,TOP+.04+i*.028,.022])}
 mk(box(.1,.06,.08),Ms({color:0xf1e3c6,roughness:.8}),g,[.14,TOP+.03,.08]);mk(new THREE.ConeGeometry(m(.08),m(.05),4).rotateY(PI/4),Ms({color:0xb5523b,roughness:.8}),g,[.14,TOP+.085,.08])}
// 3 kereta cepat (hidung panjang) + menara BTS
{const g=PEDS[2];const wh=Ms({color:0xf2f4f6,roughness:.3});const tr=new THREE.Group();tr.position.set(m(-.03),m(TOP),m(.05));tr.rotation.y=-.3;g.add(tr);
 mk(box(.22,.05,.055,.01),wh,tr,[-.03,.035,0]);mk(new THREE.SphereGeometry(m(.03),16,10),wh,tr,[.09,.035,0],null,[2.4,.85,.95]);mk(box(.22,.012,.057),Ms({color:0xd23a2a}),tr,[-.03,.022,0]);
 mk(box(.2,.014,.056),Ms({color:0x2a3340,roughness:.2}),tr,[-.03,.048,0]);const tw=Ms({color:0x9aa3aa,roughness:.4,metalness:.5});
 mk(cyl(.004,.02,.32,4),tw,g,[.17,TOP+.16,-.1]);for(const a of[0,2.1,4.2])mk(box(.02,.045,.006),Ms({color:0xe9ecef}),g,[.17+.018*Math.cos(a),TOP+.29,-.1+.018*Math.sin(a)],[0,-a,0])}
// 4 kereta MRT di peron dengan pintu kaca
{const g=PEDS[3];mk(box(.3,.012,.14),Ms({color:0x4a4f55,roughness:.8}),g,[0,TOP+.006,.06]);mk(box(.3,.03,.08),Ms({color:0xc9c4b8,roughness:.8}),g,[0,TOP+.015,-.1]);
 mk(box(.26,.07,.06,.008),Ms({color:0xdfe5ea,roughness:.3,metalness:.3}),g,[0,TOP+.05,.04]);mk(box(.24,.018,.062),Ms({color:0x2a3340,roughness:.2}),g,[0,TOP+.063,.04]);mk(box(.26,.008,.062),Ms({color:0x2a6fd6}),g,[0,TOP+.036,.04]);
 for(let i=0;i<4;i++)mk(box(.05,.06,.004),new THREE.MeshStandardMaterial({color:0xcfe8f5,roughness:.05,transparent:true,opacity:.4,depthWrite:false}),g,[-.1+i*.067,TOP+.06,-.058])}
// 5 landasan + pesawat + kabut tipis
{const g=PEDS[4];mk(box(.12,.006,.5),Ms({color:0x3a3d42,roughness:.9}),g,[0,TOP+.003,0]);for(let i=0;i<6;i++)mk(box(.008,.002,.04),Ms({color:0xf4f6f8}),g,[0,TOP+.007,-.2+i*.08]);
 const pl=new THREE.Group();pl.position.set(0,m(TOP+.06),m(.06));pl.rotation.set(-.08,PI,0);g.add(pl);const wt=Ms({color:0xf2f4f6,roughness:.35});
 mk(cyl(.016,.014,.2,14).rotateX(PI/2),wt,pl,[0,0,0]);mk(box(.24,.006,.05),wt,pl,[0,-.004,.01]);mk(box(.08,.005,.025),wt,pl,[0,.004,-.09]);mk(box(.004,.04,.03),Ms({color:0x2a4fb0}),pl,[0,.02,-.09]);
 mk(new THREE.SphereGeometry(m(.016),12,8),wt,pl,[0,0,.1],null,[1,1,1.6]);
 for(let i=0;i<5;i++)mk(new THREE.SphereGeometry(m(.06),12,8),new THREE.MeshStandardMaterial({color:0xffffff,transparent:true,opacity:.18,depthWrite:false,roughness:1}),g,[(hash(i)-.5)*.3,TOP+.05+hash(i+.4)*.05,(hash(i+.7)-.5)*.35],null,[1.6,.6,1.2])}
"""
ANIM = " // (tanpa animasi maket tambahan)"
QZ = [['100 ribu', '1 juta', 0], ['diisi duluan', 'ikut yang ramai', 1], ['±10 detik', '1 menit', 0], ['masinis', 'komputer', 1], ['75 meter', '750 meter', 0]]
LINES = [
 "Scan QRIS langsung lunas, video YouTube langsung muncul… sampai pesawat mendarat sendiri dalam kabut tebal!",
 "Di video ini kita bongkar lima teknologi yang kerja diam-diam tiap hari. Yang terakhir paling bikin merinding!",
 "Nomor satu: bayar pakai QRIS.",
 "Tebak dulu: sejak Oktober 2026, bayar QRIS sampai berapa bebas potongan biaya buat semua penjual? 100 ribu, atau 1 juta?",
 "100 ribu! Nomor dua: video YouTube yang dititip dekat rumahmu.",
 "Tebak: server di dekatmu diisi video duluan, atau ikut yang lagi ramai ditonton?",
 "Ikut yang lagi ramai ditonton! Kalau sampai sini kamu kaget, subscribe dulu… masih ada tiga lagi, makin seru.",
 "Nomor tiga: kereta cepat Whoosh. Tebak: di 350 kilometer per jam, satu kilometer lewat dalam berapa lama? 10 detik, atau 1 menit?",
 "Cuma sekitar 10 detik! Nomor empat: MRT Jakarta.",
 "Tebak: yang ngerem kereta MRT waktu masuk stasiun itu masinis, atau komputer?",
 "Komputer! Dan nomor lima, yang paling bikin merinding…",
 "Tebak: saat kabut tebal di Heathrow, jarak pandang bisa tinggal berapa? 75 meter, atau 750 meter?",
 "Cuma 75 meter! Lima teknologi, semuanya kerja diam-diam buat kita.",
 "Selamat, kamu sekarang tahu rahasia yang nggak diketahui kebanyakan orang!",
 "Tonton video berikutnya di layar ini, dan subscribe biar nggak ketinggalan!"]
TTS = [
 "Scan QRIS langsung lunas, video YouTube langsung muncul… sampai pesawat mendarat sendiri dalam kabut tebal!",
 "Di video ini kita bongkar lima teknologi yang kerja diam-diam tiap hari. Yang terakhir paling bikin merinding!",
 "Nomor satu: bayar pakai QRIS.",
 "Tebak dulu: sejak Oktober dua ribu dua puluh enam, bayar QRIS sampai berapa bebas potongan biaya buat semua penjual? Seratus ribu, atau satu juta?",
 "Seratus ribu! Nomor dua: video YouTube yang dititip dekat rumahmu.",
 "Tebak: server di dekatmu diisi video duluan, atau ikut yang lagi ramai ditonton?",
 "Ikut yang lagi ramai ditonton! Kalau sampai sini kamu kaget, subscribe dulu… masih ada tiga lagi, makin seru.",
 "Nomor tiga: kereta cepat Whoosh. Tebak: di tiga ratus lima puluh kilometer per jam, satu kilometer lewat dalam berapa lama? Sepuluh detik, atau satu menit?",
 "Cuma sekitar sepuluh detik! Nomor empat: MRT Jakarta.",
 "Tebak: yang ngerem kereta MRT waktu masuk stasiun itu masinis, atau komputer?",
 "Komputer! Dan nomor lima, yang paling bikin merinding…",
 "Tebak: saat kabut tebal di Heathrow, jarak pandang bisa tinggal berapa? Tujuh puluh lima meter, atau tujuh ratus lima puluh meter?",
 "Cuma tujuh puluh lima meter! Lima teknologi, semuanya kerja diam-diam buat kita.",
 "Selamat, kamu sekarang tahu rahasia yang nggak diketahui kebanyakan orang!",
 "Tonton video berikutnya di layar ini, dan subscribe biar nggak ketinggalan!"]
CHIPS = ["KERJA DIAM-DIAM?!", "5 TEKNOLOGI", "#1 QRIS", "TEBAK DULU", "#2 YOUTUBE DI DEKATMU", "TEBAK DULU", "MASIH ADA 3 LAGI",
         "#3 SINYAL KERETA CEPAT", "#4 MRT JAKARTA", "TEBAK DULU", "#5 MENDARAT DALAM KABUT", "TEBAK DULU", "5 TEKNOLOGI", "", ""]
KEYS = ["QRIS", "lima", "Nomor satu", "Tebak", "Nomor dua", "Tebak", "subscribe", "Nomor tiga", "Nomor empat", "Tebak", "nomor lima", "Tebak",
        "diam-diam", "Selamat", "subscribe"]
SHOTS = r"""// K0 pembuka markas (cuplikan maket) + K1
const fW=(i,word)=>{const w=L[i].split(/\s+/);const j=w.findIndex(x=>x.toLowerCase().startsWith(word));return j<0?.5:j/w.length};
S(0,0,{a:1,cam:(u)=>{pointAt(0,u);const p=tgtM(0);return[orb(p,lerp(1.6,.9,cl(u/2,0,1)),lerp(.25,.5,cl(u/2,0,1)),-.9+u*.45),p,36]}});
S(0,fW(0,'video'),{a:1,cam:(u)=>{pointAt(1,u);const p=tgtM(1);return[orb(p,.95+u*.05,.22+u*.06,.9-u*.5),p.clone().add(Cm(0,.06,0)),36]}});
S(0,fW(0,'sampai'),{a:1,cam:(u)=>{pointAt(4,u);const p=tgtM(4);const e=e3(cl(u/2.2,0,1));return[orb(p,lerp(2.4,1.5,e),lerp(.9,.55,e),lerp(-.15,-.55,e)),p.clone().add(Cm(.15,.32,0)),40]}});
S(1,0,{a:1,cam:(u,T)=>{sweep(u,T);const e=e3(cl(u/(T*.95),0,1));return[Cm(lerp(-2.6,.4,e),lerp(1.05,2.3,e),lerp(1.4,5.1,e)),Cm(lerp(-1.6,.6,e),lerp(.95,1.05,e),lerp(0,-.3,e)),lerp(36,46,e)]}});
S(1,fW(1,'yang')>.5?fW(1,'yang'):.62,{a:1,cam:(u,T)=>{pointAt(4,u);A.gaze=null;const h=headW(),e=e3(cl(u/(T*.9),0,1));return[h.clone().add(Cm(lerp(-1.8,-.9,e),lerp(-.2,-.25,e),lerp(3.6,2.0,e))),h.clone().add(Cm(-.3,-.35,0)),38]}});
const BAB=[[2,3],[4,5],[7,7],[8,9],[10,11]];const SPK=2;
BAB.forEach(([ln,lq],k)=>{
 if(k>0&&k!==SPK){S(ln,0,{a:1,cam:(u)=>{pointAt(k-1,u);return closeM(k-1,u)},fx:(u)=>quiz(k-1,u,true)});S(ln,fN(ln),{a:1,cam:(u)=>{pointAt(k,u);return medM(k,u)}})}
 else if(k===0)S(ln,0,{a:1,cam:(u,T)=>{pointAt(k,u);A.root.updateMatrixWorld(true);const r=A.root.position.clone(),e=e3(cl(u/T,0,1));return[r.clone().add(Cm(lerp(-2.2,-1.2,e),1.45,lerp(2.9,2.6,e))),r.clone().add(Cm(-.3,1.05,.1)),42]}});
 if(k===SPK){S(ln,0,{a:1,cam:(u)=>{pointAt(k,u);return medM(k,u)}});S(ln,.3,{a:1,cam:(u)=>{pointAt(k,u);return closeM(k,u)},fx:(u)=>quiz(k,u,false)})}
 else S(lq,0,{a:1,cam:(u)=>{pointAt(k,u);return closeM(k,u)},fx:(u)=>quiz(k,u,false)})});
S(6,0,{a:1,cam:(u)=>{pointAt(1,u);return closeM(1,u)},fx:(u)=>quiz(1,u,true)});
S(6,.35,{a:1,cam:(u)=>{aK();A.gaze=null;A.act('wave',u+1,'happy');return faceCU()},fx:(u)=>FX.boom('SUBSCRIBE!',{x:1380,y:420},u-.3,'#ff3b3b',2.2,110)});
S(12,0,{a:1,cam:(u)=>{pointAt(4,u);return closeM(4,u)},fx:(u)=>quiz(4,u,true)});
S(12,.3,{a:1,cam:(u,T)=>{sweep(u,T);const p=e3(cl(u/T,0,1));return[Cm(lerp(-2.4,1.4,p),1.7,3.4),Cm(lerp(-2.2,.9,p),1.0,0),40]}});
S(13,0,{a:1,cam:(u)=>{aK();A.gaze=null;A.act('celebrate',u,'happy');return faceCU()},fx:(u)=>{FX.confetti(u);FX.boom('SELAMAT!',{x:1300,y:380},nsh(u-.2),'#2f6bff',2.76,130)}});
S(14,0,{a:1,cam:(u)=>{aK();A.gaze=null;A.act('wave',u+1,'happy');const [p,t,f]=camA();return[p.clone().add(Cm(-.6+u*.18,-.2+u*.04,-.4+u*.12)),t,f]}});
BAB.forEach(([ln],k)=>MOVES.push({t0:k===0||k===SPK?ST[ln]:ST[ln]+fN(ln)*DUR[ln],k}));MOVES.push({t0:ST[12]+.3*DUR[12],k:-1});MOVES.sort((a,b)=>a.t0-b.t0);"""
CUTS = [4, 6, 8, 10, 12]
CHAPTERS = ["Pembuka: 5 teknologi yang kerja diam-diam tiap hari", "#1 Bayar QRIS ternyata lewat 4 pihak", "#2 Video YouTube dititip di dekat rumahmu (Google Global Cache)",
            "#3 Sinyal HP dioper estafet di kereta cepat Whoosh", "#4 MRT Jakarta berhenti pas tanpa masinis ngerem", "#5 Pesawat mendarat otomatis dalam kabut (Heathrow)",
            "Rangkuman & penutup"]
SEGS = ["s1_qris", "s5_cdn", "s4_hov", "s3_mrt", "s2_ils"]
