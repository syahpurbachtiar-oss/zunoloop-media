TITLE = "3 Perjalanan Rahasia Barang Belanjaanmu"
SLUG = "long-belanja-hub"
HOOK = "PERJALANAN RAHASIA?!"
N = 3
GAP = 1.5
MAQ = r"""
// 1 botol minyak goreng + tandan sawit
{const g=PEDS[0];const bt=new THREE.Group();bt.position.set(m(-.07),m(TOP),0);g.add(bt);const pet=Ms({color:0xe8d9a8,roughness:.1,transparent:true,opacity:.55,depthWrite:false});
 mk(cyl(.035,.035,.17,24),Ms({color:0xf0c53a,roughness:.2}),bt,[0,.085,0]);mk(cyl(.038,.038,.2,24),pet,bt,[0,.1,0]);mk(cyl(.016,.02,.04,16),pet,bt,[0,.22,0]);mk(cyl(.018,.018,.02,16),Ms({color:0xd23b2f,roughness:.5}),bt,[0,.25,0]);
 COL.solid(bt.children[1],null,'botol-maket');
 const tn=new THREE.Group();tn.position.set(m(.1),m(TOP),m(.02));g.add(tn);for(let i=0;i<22;i++){const a=i*2.4,r=.02+(i%5)*.008,y=.025+(i%4)*.018;mk(new THREE.SphereGeometry(m(.018),12,8),Ms({color:i%3?0x8a1e14:0xd9611c,roughness:.45}),tn,[Math.cos(a)*r,y,Math.sin(a)*r],null,[1,1.25,1])}}
// 2 peti kemas merah + spreader kuning
{const g=PEDS[1];const pk=new THREE.Group();pk.position.set(0,m(TOP),0);pk.rotation.y=.35;g.add(pk);COL.item(pk,[-m(.09),m(.05),0],[m(.09),m(.05),0],m(.035),'peti-maket');
 const rd=Ms({color:0xb8322a,roughness:.5,metalness:.25});mk(box(.24,.1,.1,.004),rd,pk,[0,.05,0]);for(let i=0;i<16;i++)for(const s of[-1,1])mk(box(.006,.086,.004),rd,pk,[-.11+i*.0147,.05,s*.051]);
 for(const x of[-.115,.115])for(const z of[-.045,.045])mk(box(.012,.012,.012),Ms({color:0x3a3e43}),pk,[x,.104,z]);
 const sp=Ms({color:0xf2b705,roughness:.45});mk(box(.25,.014,.02),sp,pk,[0,.135,0]);for(const x of[-.115,.115])mk(box(.012,.014,.1),sp,pk,[x,.135,0]);for(const s of[-1,1])mk(cyl(.002,.002,.12,6),Ms({color:0x3c3f44}),pk,[s*.03,.2,0])}
// 3 paket di sabuk mini (kereta sortir)
{const g=PEDS[2];const bl=Ms({color:0x2a2c30,roughness:.8}),st=Ms({color:0xc9ced3,metalness:.6,roughness:.35});
 for(let i=0;i<3;i++){const c=new THREE.Group();c.position.set(m(-.1+i*.1),m(TOP),0);g.add(c);mk(box(.085,.02,.11),st,c,[0,.01,0]);mk(box(.075,.008,.105),bl,c,[0,.024,0])}
 const pk=new THREE.Group();pk.position.set(0,m(TOP+.028),0);pk.rotation.y=.3;g.add(pk);mk(box(.06,.04,.05,.003),Ms({color:0xb98a55,roughness:.85}),pk,[0,.02,0]);mk(box(.035,.002,.022),Ms({color:0xfbfbf8}),pk,[0,.041,0]);
 COL.solid(pk.children[0],null,'paket-maket')}
"""
ANIM = " // (tanpa animasi maket tambahan)"
QZ = [['minyak bumi', 'buah sawit', 1], ['twistlock', 'pengait tali', 0], ['lengan robot', 'sabuk mini', 1]]
LINES = [
 "Minyak goreng, kotak besi di pelabuhan, sampai paket belanjaan… semuanya punya perjalanan rahasia!",
 "Di video ini kita bongkar tiga perjalanan barang belanjaanmu. Yang terakhir mungkin lagi menuju rumahmu!",
 "Nomor satu: minyak goreng di dapurmu.",
 "Tebak dulu: minyak goreng dibuat dari minyak bumi, atau dari buah sawit?",
 "Dari buah sawit! Nomor dua: kotak besi di pelabuhan Tanjung Priok.",
 "Tebak: crane mengunci peti kemas pakai apa? Twistlock yang diputar, atau pengait tali?",
 "Twistlock yang diputar! Kalau kamu suka dibongkar begini, subscribe dulu… masih ada satu lagi.",
 "Nomor tiga: paket belanja online. Tebak: siapa yang melempar paket ke saluran tujuannya? Lengan robot, atau sabuk mini?",
 "Sabuk mini yang berputar! Tiga barang, tiga perjalanan panjang sebelum sampai ke tanganmu.",
 "Selamat, kamu sekarang tahu perjalanan rahasia barang belanjaanmu!",
 "Tonton video berikutnya di layar ini, dan subscribe biar nggak ketinggalan!"]
TTS = list(LINES)
CHIPS = ["PERJALANAN RAHASIA?!", "3 PERJALANAN", "#1 MINYAK GORENG", "TEBAK DULU", "#2 PETI KEMAS", "TEBAK DULU", "MASIH ADA 1 LAGI",
         "#3 PAKET ONLINE", "3 PERJALANAN", "", ""]
KEYS = ["perjalanan rahasia", "tiga", "Nomor satu", "Tebak", "Nomor dua", "Tebak", "subscribe", "Nomor tiga", "Sabuk mini", "Selamat", "subscribe"]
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
CHAPTERS = ["Pembuka: 3 perjalanan rahasia barang belanjaanmu", "#1 Minyak goreng: dari buah sawit, bukan minyak bumi (Gresik)", "#2 Peti kemas di Tanjung Priok (JICT)",
            "#3 Paket dipilah mesin (Megahub JNE, Tangerang)", "Rangkuman & penutup"]
SEGS = ["s1_sawit", "s2_peti", "s3_paket"]
