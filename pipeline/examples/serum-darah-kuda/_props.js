/* ================= warna & alat bersama ================= */
const WHT=Ms({color:0xf3f4f3,roughness:.45}),GREY=Ms({color:0x8b949c,roughness:.6}),DGREY=Ms({color:0x3b434b,roughness:.6}),BLK=Ms({color:0x202327,roughness:.7}),BLUE=Ms({color:0x2f6fc0,roughness:.5}),RED=Ms({color:0xb4242a,roughness:.5}),ALU=MET({color:0xc3cad0,roughness:.38,metalness:.7}),HOSE=Ms({color:0xe9f0f2,roughness:.2,transparent:true,opacity:.5,depthWrite:false});
const PLASMA=rm('liquid',{color:0xd9a93c,roughness:.12,transparent:true,opacity:.86,depthWrite:false,sss:0xffd060}),BLOOD=rm('liquid',{color:0x4d0508,roughness:.14,sss:0xc01010}),SERUM=rm('liquid',{color:0xeacb74,roughness:.08,transparent:true,opacity:.72,depthWrite:false,sss:0xffe08a});
const tube=(pts,r,mat,p,n=48)=>mk(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.map(a=>Cm(...a))),n,m(r),10,false),mat,p);
const lathe=(a,mat,p,pos,s=44)=>mk(new THREE.LatheGeometry(a.map(q=>new THREE.Vector2(m(q[0]),m(q[1]))),s),mat,p,pos);
const GALV=()=>MET({color:0xaab4bb,roughness:.42,metalness:.6});
/* vial 5 ml: kaca bening, tutup karet abu + segel aluminium, cairan bening kekuningan */
const VPROF=[[0,0],[.0115,0],[.0125,.0015],[.0125,.030],[.0105,.0335],[.0068,.0365],[.0068,.0415],[.0062,.0415],[.0062,.0368],[.0098,.0338],[.0115,.0302],[.0115,.0018],[0,.0006]];
function vial(p,x,y,z,isi=.6){const g=grp(p,x,y,z);const gl=lathe(VPROF,GLASS({opacity:.22}),g);gl.renderOrder=6;gl.castShadow=false;
 const h=.027*isi;if(isi>0)mk(cyl(.0113,.0113,h,32),SERUM,g,[0,.0016+h/2,0]);
 mk(cyl(.0082,.0082,.006,24),Ms({color:0x7d8489,roughness:.8}),g,[0,.0425,0]);const s=mk(cyl(.0092,.0092,.0075,24),ALU,g,[0,.0405,0]);mk(new THREE.TorusGeometry(m(.0088),m(.0016),8,24).rotateX(PI/2),ALU,g,[0,.0372,0]);return g}
/* kantong plasma/darah: kantong plastik pipih berisi cairan, dua selang */
function bag(p,x,y,z,mat,isi=.8,w=.11,h=.17){const g=grp(p,x,y,z);const sh=new THREE.Shape();const r=.014;
 sh.moveTo(m(-w/2+r),m(-h/2));sh.lineTo(m(w/2-r),m(-h/2));sh.quadraticCurveTo(m(w/2),m(-h/2),m(w/2),m(-h/2+r));sh.lineTo(m(w/2),m(h/2-r));sh.quadraticCurveTo(m(w/2),m(h/2),m(w/2-r),m(h/2));sh.lineTo(m(-w/2+r),m(h/2));sh.quadraticCurveTo(m(-w/2),m(h/2),m(-w/2),m(h/2-r));sh.lineTo(m(-w/2),m(-h/2+r));sh.quadraticCurveTo(m(-w/2),m(-h/2),m(-w/2+r),m(-h/2));
 const bg=mk(new THREE.ExtrudeGeometry(sh,{depth:m(.028),bevelEnabled:true,bevelSize:m(.008),bevelThickness:m(.008),bevelSegments:3,curveSegments:8}),GLASS({opacity:.18}),g,[0,0,-.014]);bg.renderOrder=6;bg.castShadow=false;
 const lh=h*isi;mk(box(w-.012,lh,.030,.012),mat,g,[0,-h/2+lh/2+.004,0]).castShadow=false;
 mk(box(.03,.012,.034,.004),Ms({color:0xd8dee2,roughness:.5}),g,[0,h/2+.006,0]);for(const s of[-1,1])mk(cyl(.006,.006,.03,16),Ms({color:0xdfe6ea,roughness:.4}),g,[s*.022,-h/2-.013,0]);
 g.userData.isi=isi;return g}
/* tiang infus beroda */
function pole(p,x,z,h=1.75){const g=grp(p,x,0,z),P_=GALV();mk(cyl(.018,.018,h,20),P_,g,[0,h/2,0]);mk(cyl(.026,.026,.05,20),P_,g,[0,.05,0]);
 for(let i=0;i<5;i++){const a=i/5*PI*2;const o=mk(cyl(.009,.009,.21,12).rotateZ(PI/2),P_,g,[Math.cos(a)*.105,.035,Math.sin(a)*.105],[0,-a,0]);mk(new THREE.SphereGeometry(m(.021),16,12),DGREY,g,[Math.cos(a)*.20,.022,Math.sin(a)*.20])}
 mk(cyl(.014,.014,.16,14).rotateZ(PI/2),P_,g,[0,h-.01,0]);for(const s of[-1,1])mk(new THREE.TorusGeometry(m(.016),m(.004),8,22).rotateY(PI/2),P_,g,[s*.075,h-.022,0]);return g}
/* suntikan: tabung bening, piston, jarum */
function syringe(p,len=.12){const g=grp(p);const gl=mk(cyl(.011,.011,len,26,true),GLASS({opacity:.3}),g,[0,0,0],[0,0,PI/2]);gl.renderOrder=6;gl.castShadow=false;
 mk(cyl(.0135,.0135,.004,26).rotateZ(PI/2),Ms({color:0xdfe6ea,roughness:.4}),g,[-len/2,0,0]);mk(box(.004,.044,.016,.002),Ms({color:0xdfe6ea,roughness:.4}),g,[-len/2+.002,0,0]);
 const pis=grp(g,len*.18,0,0);mk(cyl(.0105,.0105,.012,24).rotateZ(PI/2),Ms({color:0x2b2f33,roughness:.7}),pis);mk(cyl(.004,.004,len*.6,14).rotateZ(PI/2),Ms({color:0xdfe6ea,roughness:.4}),pis,[len*.3,0,0]);mk(box(.004,.03,.03,.002),Ms({color:0xdfe6ea,roughness:.4}),pis,[len*.6,0,0]);
 mk(cyl(.0075,.0075,.016,20).rotateZ(PI/2),Ms({color:0xe0bf3e,roughness:.4}),g,[len/2+.008,0,0]);
 const nd=mk(cyl(.0012,.0018,.042,12).rotateZ(PI/2),MET({color:0xcfd6db,roughness:.18,metalness:.85}),g,[len/2+.037,0,0]);
 g.userData={pis,tipX:len/2+.058};return g}

