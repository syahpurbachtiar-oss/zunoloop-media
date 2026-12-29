/* bal jerami pembuka + vial serum di atasnya */
const HOOKG=grp(kandang,0,0,1.0);bal(HOOKG,0,0,0,.05,9,1.0,.46,.50);bal(HOOKG,.03,.47,.01,-.06,12,.92,.44,.48);
const HV=vial(HOOKG,.075,.925,.13,.66);HV.scale.setScalar(2.7);COL.item(HV,[0,0,0],[0,m(.045),0],m(.012),'vial serum');
/* ================= orang realistis: petugas kandang (seragam biru, emblem Z) + perawat ================= */
const PS=OR.make('p_suntik'),PD=OR.make('p_diri'),PL=OR.make('p_lambai'),PP=OR.make('p_perah'),PB=OR.make('m_baring');
const ORG={suntik:PS,diri:PD,lambai:PL,perah:PP,pasien:PB};for(const [k,o] of Object.entries(ORG))COL.orang(o.g,o.sampel,'orang-'+k);
for(const [h,n] of[[H1,'kuda'],[H2,'kuda2'],[H3,'kuda3']])COL.hewan(h,v=>HK.jarak(h,v),n);
/* suntikan 20 ml: skala nyata, piston tertekan sebagian; jarum menghadap +x lokal */
const buatSuntik=(isi_=.062)=>{const g=new THREE.Group(),L_=.115,W=rm('plastic',{color:0xe6ebec,roughness:.28});const gl=mk(new THREE.CylinderGeometry(m(.0115),m(.0115),m(L_),34,1,true).rotateZ(PI/2),RL.patch(Ms({color:0xe8f1f4,roughness:.06,transparent:true,opacity:.20,side:THREE.DoubleSide}),'glass'),g);gl.renderOrder=6;gl.castShadow=false;
 const isi=mk(cyl(.0103,.0103,isi_,28).rotateZ(PI/2),rm('liquid',{color:0xdcc684,roughness:.08,transparent:true,opacity:.82,depthWrite:false,sss:0xffe08a}),g,[.057-isi_/2,0,0]);isi.castShadow=false;const xp=.057-isi_-.005;mk(cyl(.0105,.0105,.010,26).rotateZ(PI/2),rm('plastic',{color:0x17191b,roughness:.7}),g,[xp,0,0]);
 for(const [w,h] of[[.0022,.0150],[.0150,.0022]])mk(box(.104,w,h),W,g,[xp-.057,0,0]);mk(cyl(.0125,.0125,.0025,30).rotateZ(PI/2),W,g,[xp-.110,0,0]);mk(box(.0025,.040,.016,.001),W,g,[-L_/2,0,0]);
 mk(cyl(.0045,.0085,.008,24).rotateZ(-PI/2),W,g,[L_/2+.004,0,0]);mk(cyl(.0036,.0052,.012,20).rotateZ(-PI/2),rm('plastic',{color:0x2f9a6a,roughness:.35}),g,[L_/2+.013,0,0]);const nd=mk(cyl(.0006,.0006,.038,10).rotateZ(PI/2),rm('metal',{color:0xd6dadd,roughness:.18,metalness:1}),g,[L_/2+.019+.017,0,0]);
 for(let i=0;i<=10;i++){const t=mk(new THREE.TorusGeometry(m(.01165),m(.00022),6,30,i%5?1.2:2.0).rotateY(PI/2),rm('plastic',{color:0x15181a,roughness:.6}),g,[-.012+i*.0062,0,0],[.6,0,0]);t.castShadow=false} return g};
const SYR=buatSuntik(.008);COL.item(SYR,[m(-.055),0,0],[m(.055),0,0],m(.0115),'badan suntikan');
{const a=V(...PS.meta.arah),c=V(...PS.meta.tengah);SYR.position.copy(c);SYR.quaternion.setFromUnitVectors(V(1,0,0),a);PS.g.add(SYR)}
/* titik suntik: sisi kiri leher (tanpa surai), dicari dengan bidang jarak kuda */
const sisi=(x,y,s=1)=>{let z=.45;while(z>0&&HK.sdf(x,y,s*z)>0)z-=.001;return s*z};
const STK=(()=>{const y=PS.meta.jarum[1]/U,x=.555;return [x,y,sisi(x,y)]})();
/* taruh orang supaya ujung jarum tepat di titik suntik; ry = arah orang relatif kuda (0 = tegak lurus leher) */
function tempelSuntik(ry=0,dalam=0){const g=PS.g;g.rotation.y=H1.rotation.y+PI+ry;const T=V(...PS.meta.jarum).applyAxisAngle(V(0,1,0),g.rotation.y),q=HK.maju(H1,STK);const D_=V(...PS.meta.arah).applyAxisAngle(V(0,1,0),g.rotation.y).multiplyScalar(m(dalam));g.position.set(q.x-T.x+D_.x,0,q.z-T.z+D_.z)}
/* alat plasmaferesis di samping kuda (ikut kerangka kuda): tiang, mesin pompa, kantong, selang ke urat leher */
const DON=new THREE.Group();H1.add(DON);let DBAG,DRBC;const DX=.16,DZ=.86;
{pole(DON,DX,DZ,1.72);const C_=grp(DON,DX,1.16,DZ+.02);mk(box(.25,.30,.17,.016),rm('plastic',{color:0xdfe4e2,roughness:.42}),C_);mk(box(.19,.10,.006,.003),new THREE.MeshBasicMaterial({map:ctex(256,136,(c,w,h)=>{c.fillStyle='#06202a';c.fillRect(0,0,w,h);c.strokeStyle='#4fe0a0';c.lineWidth=3;c.beginPath();for(let i=0;i<w;i++){const y=h*.62-16*Math.max(0,Math.sin(i*.09))**6-3*Math.sin(i*.05);i?c.lineTo(i,y):c.moveTo(i,y)}c.stroke();c.fillStyle='#9fd8ea';c.font='700 34px Arial';c.fillText('PLASMA',14,38)})}),C_,[0,.075,.0855]);
 const r=grp(C_,0,-.055,.090);mk(cyl(.044,.044,.014,44).rotateX(PI/2),rm('metal',{color:0x9aa2a6,roughness:.35,metalness:.8,k:[6,0,0,0]}),r);for(let i=0;i<3;i++){const a=i/3*PI*2;mk(cyl(.011,.011,.022,18).rotateX(PI/2),rm('plastic',{color:0x24282b,roughness:.5}),r,[Math.cos(a)*.030,Math.sin(a)*.030,.006])}DON.userData={r};
 DBAG=bag(DON,DX,1.585,DZ+.03,PLASMA,.72);DRBC=bag(DON,DX,1.585,DZ+.03,BLOOD,.55,.10,.15);DRBC.visible=false;
 /* kateter di alur leher + selang darah masuk mesin */const cx=.672,cy=1.235,cz=sisi(cx,cy);mk(box(.050,.030,.0016,.0006),rm('cloth',{color:0xe9e4d6,roughness:.9,k:[2600,0,1,0]}),DON,[cx+.004,cy+.004,cz+.0035],[-.25,.42,.95]);
 const P_=[[cx,cy,cz+.002],[cx+.006,cy-.022,cz+.020],[cx-.005,cy-.10,cz+.070],[cx-.06,cy-.27,cz+.21],[cx-.18,cy-.36,cz+.42],[DX+.20,.94,DZ+.10],[DX+.115,1.05,DZ+.125],[DX+.035,1.105,DZ+.116]];const cc_=new THREE.CatmullRomCurve3(P_.map(a=>Cm(...a)));mk(new THREE.TubeGeometry(cc_,90,m(.0042),10,false),rm('liquid',{color:0x5a070a,roughness:.16,sss:0xd01515}),DON);
 tube([[DX-.035,1.105,DZ+.116],[DX-.09,1.10,DZ+.12],[DX-.150,1.18,DZ+.10],[DX-.150,1.36,DZ+.08],[DX-.07,1.45,DZ+.05],[DX-.022,1.488,DZ+.03]],.0040,rm('liquid',{color:0xd9a93c,roughness:.14,sss:0xffd060}),DON);
 COL.item(DON,[m(DX),m(.2),m(DZ)],[m(DX),m(1.65),m(DZ)],m(.03),'tiang alat')}
