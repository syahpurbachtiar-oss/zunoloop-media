TITLE = "4 Hal Jorok yang Ternyata Berguna"
SLUG = "long-jorok-hub"
HOOK = "JOROK TAPI BERGUNA?!"
N = 4
GAP = 1.2
MAQ = r"""
// 1 sapi + ransel tabung di punggung
{const g=PEDS[0];const cw=new THREE.Group();cw.position.set(m(-.04),m(TOP),0);cw.rotation.y=.5;g.add(cw);const wt=Ms({color:0xf2efe8,roughness:.8}),bk=Ms({color:0x2a2a2c,roughness:.8});
 mk(new THREE.SphereGeometry(m(.08),20,14),wt,cw,[0,.13,0],null,[1.5,.95,.9]);mk(new THREE.SphereGeometry(m(.035),12,8),bk,cw,[-.03,.16,.06],null,[1.3,1,.4]);mk(box(.07,.06,.055,.012),wt,cw,[.15,.15,0]);
 for(const x of[-.08,.08])for(const z of[-.04,.04])mk(cyl(.014,.012,.09,8),wt,cw,[x,.045,z]);
 COL.solid(mk(new THREE.CapsuleGeometry(m(.022),m(.09),4,10).rotateZ(PI/2),Ms({color:0xd9dde2,roughness:.4,metalness:.3}),cw,[-.01,.22,0]),null,'ransel-maket');mk(cyl(.004,.004,.06,6),Ms({color:0x3b6ea5}),cw,[.03,.19,.03],[.6,0,0])}
// 2 popok + butiran & serat hasil olahan
{const g=PEDS[1];const dp=Ms({color:0xf4f6f8,roughness:.8});mk(box(.12,.03,.16,.012),dp,g,[-.08,TOP+.015,0],[0,.3,0]);mk(box(.1,.004,.05),Ms({color:0x9fd0f3}),g,[-.08,TOP+.032,0],[0,.3,0]);
 mk(cyl(.04,.045,.03,16),Ms({color:0xf6f3ea,roughness:1}),g,[.12,TOP+.015,-.08]);mk(cyl(.035,.04,.025,16),Ms({color:0x6aa9cf,roughness:.6}),g,[.14,TOP+.013,.07]);mk(cyl(.035,.04,.022,16),Ms({color:0x9aa1a8,roughness:.6}),g,[.03,TOP+.011,.12])}
// 3 kantong jaring berisi belatung + perban
{const g=PEDS[2];mk(box(.18,.01,.12,.004),Ms({color:0xf4ead8,roughness:.9}),g,[0,TOP+.005,0]);
 mk(box(.11,.014,.07,.006),new THREE.MeshStandardMaterial({color:0xe9e4d4,roughness:.9,transparent:true,opacity:.7}),g,[0,TOP+.017,0]);
 for(let i=0;i<14;i++)mk(new THREE.CapsuleGeometry(m(.003),m(.009),3,6).rotateZ(PI/2),Ms({color:0xf2e9cf,roughness:.5}),g,[-.045+hash(i)*.09,TOP+.017,-.025+hash(i+.5)*.05],[0,hash(i+.2)*3,0])}
// 4 bus merah + karung ampas kopi + cangkir
{const g=PEDS[3];const bus=new THREE.Group();bus.position.set(m(-.05),m(TOP),0);bus.rotation.y=-.35;g.add(bus);COL.item(bus,[-m(.13),m(.08),0],[m(.13),m(.08),0],m(.05),'bus-maket');const rd=Ms({color:0xc8202a,roughness:.5});
 mk(box(.28,.09,.09,.01),rd,bus,[0,.06,0]);mk(box(.28,.07,.09,.01),rd,bus,[0,.14,0]);mk(box(.26,.025,.092),Ms({color:0x22303c,roughness:.2}),bus,[0,.085,0]);mk(box(.26,.025,.092),Ms({color:0x22303c,roughness:.2}),bus,[0,.155,0]);
 for(const x of[-.09,.09])for(const z of[-.045,.045])mk(cyl(.02,.02,.012,14).rotateX(PI/2),Ms({color:0x15171a}),bus,[x,.02,z]);
 mk(cyl(.04,.045,.08,14),Ms({color:0x8a6a44,roughness:1}),g,[.17,TOP+.04,.1]);mk(cyl(.042,.042,.01,14),Ms({color:0x3a2212,roughness:1}),g,[.17,TOP+.082,.1])}
"""
ANIM = " // (tanpa animasi maket tambahan)"
QZ = [['kentut', 'sendawa', 1], ['300 kilo', '700 kilo', 0], ['4 hari', '14 hari', 0], ['1 bus setahun', '100 bus sehari', 0]]
LINES = [
 "Gas perut sapi ditampung pakai ransel, popok bekas didaur ulang… sampai belatung sengaja ditaruh di luka!",
 "Di video ini kita bongkar empat hal jorok yang ternyata berguna. Yang terakhir dari kebiasaan pagi kita!",
 "Nomor satu: sapi berransel di Argentina.",
 "Tebak dulu: gas metana sapi kebanyakan keluar lewat kentut, atau sendawa?",
 "Lewat sendawa! Nomor dua: pabrik popok bekas di Italia.",
 "Tebak: dari 1 ton popok bekas, yang tersisa jadi bahan kering berapa? 300 kilo, atau 700 kilo?",
 "Cuma 300 kilo! Kalau sampai sini kamu jijik tapi penasaran, subscribe dulu… masih ada dua lagi.",
 "Nomor tiga: belatung medis dari Wales. Tebak: kantong belatung boleh menempel di luka paling lama berapa hari? 4 hari, atau 14 hari?",
 "Paling lama 4 hari! Dan nomor empat, dari kebiasaan pagi kita…",
 "Tebak: 6.000 liter minyak dari ampas kopi cukup buat apa? 1 bus setahun, atau 100 bus sehari?",
 "1 bus setahun! Empat hal jorok, empat cara jadi berguna.",
 "Selamat, kamu sekarang tahu rahasia yang nggak diketahui kebanyakan orang!",
 "Tonton video berikutnya di layar ini, dan subscribe biar nggak ketinggalan!"]
TTS = [
 "Gas perut sapi ditampung pakai ransel, popok bekas didaur ulang… sampai belatung sengaja ditaruh di luka!",
 "Di video ini kita bongkar empat hal jorok yang ternyata berguna. Yang terakhir dari kebiasaan pagi kita!",
 "Nomor satu: sapi berransel di Argentina.",
 "Tebak dulu: gas metana sapi kebanyakan keluar lewat kentut, atau sendawa?",
 "Lewat sendawa! Nomor dua: pabrik popok bekas di Italia.",
 "Tebak: dari satu ton popok bekas, yang tersisa jadi bahan kering berapa? Tiga ratus kilo, atau tujuh ratus kilo?",
 "Cuma tiga ratus kilo! Kalau sampai sini kamu jijik tapi penasaran, subscribe dulu… masih ada dua lagi.",
 "Nomor tiga: belatung medis dari Wales. Tebak: kantong belatung boleh menempel di luka paling lama berapa hari? Empat hari, atau empat belas hari?",
 "Paling lama empat hari! Dan nomor empat, dari kebiasaan pagi kita…",
 "Tebak: enam ribu liter minyak dari ampas kopi cukup buat apa? Satu bus setahun, atau seratus bus sehari?",
 "Satu bus setahun! Empat hal jorok, empat cara jadi berguna.",
 "Selamat, kamu sekarang tahu rahasia yang nggak diketahui kebanyakan orang!",
 "Tonton video berikutnya di layar ini, dan subscribe biar nggak ketinggalan!"]
CHIPS = ["JOROK TAPI BERGUNA?!", "4 HAL JOROK", "#1 GAS PERUT SAPI", "TEBAK DULU", "#2 POPOK BEKAS", "TEBAK DULU", "MASIH ADA 2 LAGI",
         "#3 BELATUNG DI LUKA", "#4 AMPAS KOPI → BUS", "TEBAK DULU", "4 HAL JOROK", "", ""]
KEYS = ["sapi", "empat", "Nomor satu", "Tebak", "Nomor dua", "Tebak", "subscribe", "Nomor tiga", "nomor empat", "Tebak", "berguna", "Selamat", "subscribe"]
SHOTS = r"""// K0 pembuka markas (cuplikan maket) + K1
const fW=(i,word)=>{const w=L[i].split(/\s+/);const j=w.findIndex(x=>x.toLowerCase().startsWith(word));return j<0?.5:j/w.length};
S(0,0,{a:1,cam:(u)=>{pointAt(0,u);const p=tgtM(0);return[orb(p,lerp(1.6,.9,cl(u/2,0,1)),lerp(.25,.5,cl(u/2,0,1)),-.9+u*.45),p,36]}});
S(0,fW(0,'popok'),{a:1,cam:(u)=>{pointAt(1,u);const p=tgtM(1);return[orb(p,.95+u*.05,.22+u*.06,.9-u*.5),p.clone().add(Cm(0,.04,0)),36]}});
S(0,fW(0,'sampai'),{a:1,cam:(u)=>{pointAt(2,u);const p=tgtM(2);const e=e3(cl(u/2.2,0,1));return[orb(p,lerp(2.4,1.5,e),lerp(.9,.55,e),lerp(-.15,-.55,e)),p.clone().add(Cm(.15,.32,0)),40]}});
S(1,0,{a:1,cam:(u,T)=>{sweep(u,T);const e=e3(cl(u/(T*.95),0,1));return[Cm(lerp(-2.6,.4,e),lerp(1.05,2.3,e),lerp(1.4,5.1,e)),Cm(lerp(-1.6,.6,e),lerp(.95,1.05,e),lerp(0,-.3,e)),lerp(36,46,e)]}});
S(1,fW(1,'yang')>.5?fW(1,'yang'):.62,{a:1,cam:(u,T)=>{pointAt(3,u);A.gaze=null;const h=headW(),e=e3(cl(u/(T*.9),0,1));return[h.clone().add(Cm(lerp(-1.8,-.9,e),lerp(-.2,-.25,e),lerp(3.6,2.0,e))),h.clone().add(Cm(-.3,-.35,0)),38]}});
const BAB=[[2,3],[4,5],[7,7],[8,9]];const SPK=2;
BAB.forEach(([ln,lq],k)=>{
 if(k>0&&k!==SPK){S(ln,0,{a:1,cam:(u)=>{pointAt(k-1,u);return closeM(k-1,u)},fx:(u)=>quiz(k-1,u,true)});S(ln,fN(ln),{a:1,cam:(u)=>{pointAt(k,u);return medM(k,u)}})}
 else if(k===0)S(ln,0,{a:1,cam:(u,T)=>{pointAt(k,u);A.root.updateMatrixWorld(true);const r=A.root.position.clone(),e=e3(cl(u/T,0,1));return[r.clone().add(Cm(lerp(-2.2,-1.2,e),1.45,lerp(2.9,2.6,e))),r.clone().add(Cm(-.3,1.05,.1)),42]}});
 if(k===SPK){S(ln,0,{a:1,cam:(u)=>{pointAt(k,u);return medM(k,u)}});S(ln,.3,{a:1,cam:(u)=>{pointAt(k,u);return closeM(k,u)},fx:(u)=>quiz(k,u,false)})}
 else S(lq,0,{a:1,cam:(u)=>{pointAt(k,u);return closeM(k,u)},fx:(u)=>quiz(k,u,false)})});
S(6,0,{a:1,cam:(u)=>{pointAt(1,u);return closeM(1,u)},fx:(u)=>quiz(1,u,true)});
S(6,.25,{a:1,cam:(u)=>{aK();A.gaze=null;A.act('wave',u+1,'happy');return faceCU()},fx:(u)=>FX.boom('SUBSCRIBE!',{x:1380,y:420},u-.3,'#ff3b3b',2.2,110)});
S(10,0,{a:1,cam:(u)=>{pointAt(3,u);return closeM(3,u)},fx:(u)=>quiz(3,u,true)});
S(10,.3,{a:1,cam:(u,T)=>{sweep(u,T);const p=e3(cl(u/T,0,1));return[Cm(lerp(-2.4,1.4,p),1.7,3.4),Cm(lerp(-2.2,.9,p),1.0,0),40]}});
S(11,0,{a:1,cam:(u)=>{aK();A.gaze=null;A.act('celebrate',u,'happy');return faceCU()},fx:(u)=>{FX.confetti(u);FX.boom('SELAMAT!',{x:1300,y:380},nsh(u-.2),'#2f6bff',2.76,130)}});
S(12,0,{a:1,cam:(u)=>{aK();A.gaze=null;A.act('wave',u+1,'happy');const [p,t,f]=camA();return[p.clone().add(Cm(-.6+u*.18,-.2+u*.04,-.4+u*.12)),t,f]}});
BAB.forEach(([ln],k)=>MOVES.push({t0:k===0||k===SPK?ST[ln]:ST[ln]+fN(ln)*DUR[ln],k}));MOVES.push({t0:ST[10]+.3*DUR[10],k:-1});MOVES.sort((a,b)=>a.t0-b.t0);"""
CUTS = [4, 6, 8, 10]
CHAPTERS = ["Pembuka: 4 hal jorok yang ternyata berguna", "#1 Gas perut sapi ditampung pakai ransel (Argentina)", "#2 Popok bekas didaur ulang (Treviso, Italia)",
            "#3 Belatung sengaja ditaruh di luka (BioMonde, Wales)", "#4 Bus London jalan pakai ampas kopi", "Rangkuman & penutup"]
SEGS = ["s1_cow", "s2_diap", "s3_magg", "s4_kopibus"]
