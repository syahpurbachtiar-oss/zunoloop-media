TITLE = "3 Alat Dapur yang Diam-Diam Pakai Fisika"
SLUG = "long-dapur-hub"
HOOK = "FISIKA DI DAPUR?!"
N = 3
GAP = 1.5
MAQ = r"""
// 1 magic com mini
{const g=PEDS[0];const mc=new THREE.Group();mc.position.set(0,m(TOP),0);g.add(mc);mk(cyl(.035,.035,.05,24),Ms({color:0xf3ece6,metalness:.25,roughness:.4}),mc,[0,.025,0]);
 mk(new THREE.SphereGeometry(m(.036),24,10,0,PI*2,0,PI*.32),Ms({color:0xf3ece6,metalness:.25,roughness:.4}),mc,[0,.027,0]);mk(box(.02,.016,.004),Ms({color:0x2f3236}),mc,[0,.018,.035]);
 COL.solid(mc.children[0],null,'magiccom-maket');
 const cup=new THREE.Group();cup.position.set(m(.06),m(TOP),m(.03));g.add(cup);mk(cyl(.012,.009,.012,16),Ms({color:0xf4f4f1,roughness:.6}),cup,[0,.006,0]);COL.item(cup,[0,m(.003),0],[0,m(.009),0],m(.008),'centong-maket')}
// 2 kulkas mini
{const g=PEDS[1];const k=new THREE.Group();k.position.set(0,m(TOP),0);g.add(k);mk(box(.06,.07,.06,.004),Ms({color:0xf6f6f3,roughness:.45}),k,[0,.035,0]);mk(box(.003,.022,.004),Ms({color:0xb9bec4,metalness:.5}),k,[.024,.045,.031]);
 for(let i=0;i<5;i++)mk(box(.05,.0015,.0015),Ms({color:0x1c1d1f}),k,[0,.012+i*.012,-.031]);COL.solid(k.children[0],null,'kulkas-maket');
 const b=new THREE.Group();b.position.set(m(-.06),m(TOP),m(.03));g.add(b);mk(cyl(.007,.007,.03,12),Ms({color:0x2f8f4e,roughness:.3}),b,[0,.015,0]);COL.item(b,[0,m(.006),0],[0,m(.024),0],m(.006),'botol-maket')}
// 3 microwave mini
{const g=PEDS[2];const w=new THREE.Group();w.position.set(0,m(TOP),0);g.add(w);mk(box(.08,.046,.06,.004),Ms({color:0xb9bec4,metalness:.55,roughness:.35}),w,[0,.023,0]);mk(box(.052,.032,.002),Ms({color:0x1c1f22,metalness:.4,roughness:.3}),w,[-.01,.023,.031]);
 mk(box(.016,.036,.002),Ms({color:0x1d2024}),w,[.028,.023,.031]);COL.solid(w.children[0],null,'microwave-maket');
 const bw=new THREE.Group();bw.position.set(m(.065),m(TOP),m(.035));g.add(bw);mk(cyl(.012,.008,.01,16),Ms({color:0xf2e6cf,roughness:.5}),bw,[0,.005,0]);COL.item(bw,[0,m(.002),0],[0,m(.008),0],m(.008),'mangkuk-maket')}
"""
ANIM = " // (tanpa animasi maket tambahan)"
QZ = [['timer', 'magnet', 1], ['membuat dingin', 'memindahkan panas', 1], ['dari dalam', 'dari luar', 1]]
LINES = [
 "Fisika diam-diam bekerja di dapurmu: di magic com, kulkas, sampai microwave!",
 "Di video ini kita bongkar tiga alat itu. Yang terakhir paling sering disalahpahami!",
 "Nomor satu: magic com yang tahu kapan nasi matang.",
 "Tebak dulu: yang membuatnya berhenti memasak itu timer, atau magnet?",
 "Magnet! Nomor dua: kulkas di dapur.",
 "Tebak: kulkas itu membuat dingin, atau memindahkan panas?",
 "Memindahkan panas! Kalau kamu suka dibongkar begini, subscribe dulu… masih ada satu lagi.",
 "Nomor tiga: microwave. Tebak: makanannya panas dari dalam, atau dari luar dulu?",
 "Dari luar dulu! Tiga alat dapur, tiga trik fisika yang nggak kelihatan.",
 "Selamat, kamu sekarang tahu rahasia alat-alat dapurmu!",
 "Tonton video berikutnya di layar ini, dan subscribe biar nggak ketinggalan!"]
TTS = list(LINES)
CHIPS = ["FISIKA DI DAPUR?!", "3 ALAT DAPUR", "#1 MAGIC COM", "TEBAK DULU", "#2 KULKAS", "TEBAK DULU", "MASIH ADA 1 LAGI",
         "#3 MICROWAVE", "3 ALAT DAPUR", "", ""]
KEYS = ["Fisika", "tiga", "Nomor satu", "Tebak", "Nomor dua", "Tebak", "subscribe", "Nomor tiga", "Dari luar", "Selamat", "subscribe"]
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
CHAPTERS = ["Pembuka: 3 alat dapur yang diam-diam pakai fisika", "#1 Magic com & magnet titik Curie", "#2 Kulkas memindahkan panas (R600a)",
            "#3 Microwave memanaskan dari luar dulu", "Rangkuman & penutup"]
SEGS = ["s1_magiccom", "s2_kulkas", "s3_microwave"]
