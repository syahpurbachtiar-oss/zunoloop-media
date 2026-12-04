TITLE = "3 Mesin yang Diam-Diam Membaca Barangmu"
SLUG = "long-baca-hub"
HOOK = "DIBACA MESIN?!"
N = 3
GAP = 1.5
MAQ = r"""
// 1 kartu e-toll di depan pembaca kecil
{const g=PEDS[0];const rd=new THREE.Group();rd.position.set(m(.04),m(TOP),m(-.03));g.add(rd);mk(box(.07,.1,.05,.006),Ms({color:0x2f3a46,roughness:.5}),rd,[0,.05,0]);mk(box(.05,.03,.002),Ms({color:0x0d2a18,emissive:0x2bd16a,emissiveIntensity:.6}),rd,[0,.08,.026]);
 COL.solid(rd.children[0],null,'pembaca-maket');
 const cd=new THREE.Group();cd.position.set(m(-.06),m(TOP+.004),m(.03));cd.rotation.y=.4;g.add(cd);mk(box(.0856,.003,.054,.002),Ms({color:0x1d6fc4,roughness:.45}),cd,[0,0,0]);mk(box(.0856,.0031,.008),Ms({color:0xffd23f,roughness:.45}),cd,[0,0,.017]);COL.item(cd,[-m(.03),0,0],[m(.03),0,0],m(.02),'kartu-maket')}
// 2 kamera ETLE di tiang kecil + plat
{const g=PEDS[1];const p=new THREE.Group();p.position.set(m(.05),m(TOP),0);g.add(p);mk(cyl(.004,.005,.16,10),Ms({color:0x4d545b,metalness:.6}),p,[0,.08,0]);mk(box(.006,.006,.08),Ms({color:0x4d545b,metalness:.6}),p,[0,.158,-.04]);
 mk(box(.03,.014,.016,.003),Ms({color:0xf4f4f1,roughness:.55}),p,[0,.148,-.075]);COL.solid(p.children[0],null,'tiang-maket');
 const pl=new THREE.Group();pl.position.set(m(-.05),m(TOP),m(.02));pl.rotation.y=-.3;g.add(pl);mk(box(.064,.022,.004),Ms({color:0xfbfbf8,roughness:.5}),pl,[0,.012,0]);mk(box(.05,.008,.0042),Ms({color:0x111111,roughness:.5}),pl,[0,.012,0])}
// 3 mesin X-ray mini + tas
{const g=PEDS[2];const xr=new THREE.Group();xr.position.set(0,m(TOP),0);g.add(xr);const W=Ms({color:0xeef0f1,roughness:.55});
 for(const s of[-1,1])mk(box(.1,.06,.012),W,xr,[0,.05,s*.03]);mk(box(.1,.012,.072),W,xr,[0,.086,0]);mk(box(.101,.004,.073),Ms({color:0x1f5aa6}),xr,[0,.094,0]);mk(box(.18,.004,.05),Ms({color:0x2a2c2f}),xr,[0,.02,0]);mk(box(.1,.018,.072),Ms({color:0xa9b0b6}),xr,[0,.009,0]);
 COL.solid(xr.children[2],null,'mesin-maket');const b=mk(box(.03,.018,.022,.004),Ms({color:0x2c3e5c,roughness:.85}),xr,[-.07,.031,0])}
"""
ANIM = " // (tanpa animasi maket tambahan)"
QZ = [['baterai kecil', 'medan pembaca', 1], ['surat tilang', 'surat konfirmasi', 1], ['oranye', 'biru', 1]]
LINES = [
 "Kartu tol, plat nomor, sampai tas di bandara… semuanya diam-diam dibaca mesin!",
 "Di video ini kita bongkar tiga mesin pembaca itu. Yang terakhir bisa lihat isi tasmu!",
 "Nomor satu: kartu e-toll yang nggak punya baterai.",
 "Tebak dulu: listrik untuk chip kartu itu datang dari mana? Baterai kecil, atau medan dari pembaca?",
 "Dari medan pembaca! Nomor dua: kamera ETLE di Sudirman–Thamrin.",
 "Tebak: yang dikirim ke rumah pelanggar itu apa? Surat tilang, atau surat konfirmasi?",
 "Surat konfirmasi! Kalau kamu suka dibongkar begini, subscribe dulu… masih ada satu lagi.",
 "Nomor tiga: mesin sinar-X di bandara. Tebak: di layarnya, logam diberi warna apa? Oranye, atau biru?",
 "Biru! Tiga mesin, tiga cara membaca tanpa perlu membuka atau menyentuh.",
 "Selamat, kamu sekarang tahu cara mesin-mesin ini membaca barangmu!",
 "Tonton video berikutnya di layar ini, dan subscribe biar nggak ketinggalan!"]
TTS = list(LINES)
TTS[4] = "Dari medan pembaca! Nomor dua: kamera E T L E di Sudirman Thamrin."
TTS[0] = "Kartu tol, plat nomor, sampai tas di bandara… semuanya diam-diam dibaca mesin!"
CHIPS = ["DIBACA MESIN?!", "3 MESIN PEMBACA", "#1 KARTU E-TOLL", "TEBAK DULU", "#2 KAMERA ETLE", "TEBAK DULU", "MASIH ADA 1 LAGI",
         "#3 SINAR-X BANDARA", "3 MESIN", "", ""]
KEYS = ["dibaca mesin", "tiga", "Nomor satu", "Tebak", "Nomor dua", "Tebak", "subscribe", "Nomor tiga", "Biru", "Selamat", "subscribe"]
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
CHAPTERS = ["Pembuka: 3 mesin yang diam-diam membaca barangmu", "#1 Kartu e-toll tanpa baterai (gerbang tol otomatis)", "#2 Kamera ETLE membaca plat nomor (Sudirman–Thamrin)",
            "#3 Mesin sinar-X bagasi (Bandara Soekarno-Hatta)", "Rangkuman & penutup"]
SEGS = ["s1_etoll", "s2_etle", "s3_xray"]
