/* ================= SET kandang Cisarua: halaman batu basah, kandang kayu, pagi berkabut tipis ================= */
const kandang=new THREE.Scene();
const PAVE=mk(new THREE.PlaneGeometry(m(70),m(50)).rotateX(-PI/2),rm('paving',{roughness:.9,k:[0,.655,1.15,0],axis:[3.1,1.7,0]}),kandang,[0,0,8]);PAVE.castShadow=false;
RL.look(kandang,{env:E_PAGI,envI:1.85,envYaw:1.15,sky2:1.25,sun:[-3.4,2.5,-.55],sunCol:0xffcf98,sunI:6.2,sky:0xaec6e2,shadow:{r:4.6,at:[.2,1.0,-.2],size:4096,soft:2.6},fog:{col:0xa9b6bf,sun:0xffd6a0,d:.0052,h:30,i:.62,si:1.05},refl:{y:.002,hide:[PAVE]},exp:1.06,bloom:.55,thr:1.25,ao:1,aoR:.42,sat:1.04,vig:.22});
/* pantulan hangat dari batu & isian lembut dari arah kamera (tanpa bayangan) supaya sisi teduh tidak abu-abu */
kandang.add(new THREE.HemisphereLight(0x1a1410,0xffa45c,1.5));{const f=new THREE.DirectionalLight(0xffd9b0,.75);f.position.copy(Cm(2,2.2,5));kandang.add(f)}
const HAY=rm('straw',{color:0xcdaa62,roughness:.95}),IRON=rm('metal',{color:0x34363a,roughness:.55,metalness:.75,k:[9,.55,0,0]}),PLES=rm('plaster',{color:0xd8c8a8,roughness:.95,k:[0,1,1.4,0]}),STONE=rm('organic',{color:0x7d756a,roughness:.95,k:[11,0,.012,0]});
const batu=(w,h,d,sd)=>{const g=new RBG(m(w),m(h),m(d),4,m(.035)),q=g.attributes.position;for(let i=0;i<q.count;i++){const x=q.getX(i)/U,y=q.getY(i)/U,n=vno(x*13+sd*3+9,y*13+q.getZ(i)/U*9+sd);q.setXYZ(i,q.getX(i)*(.92+.16*n),q.getY(i)*(.90+.2*vno(x*9+sd,sd+3)),q.getZ(i)*(.85+.3*n))}g.computeVertexNormals();return g};
{ /* bangunan kandang: alas batu, dinding plester, tiang kayu, 5 pintu belah, atap genteng tanah */
 const B=grp(kandang,-.4,0,-4.3),W0=12.6;const DR=[-4.8,-2.4,0,2.4,4.8];
 for(let i=0;i<=5;i++){const x=-6+i*2.4;mk(box(1.17,2.7,.24),PLES,B,[x,1.35,-.02]);mk(box(1.17,.60,.05),rm('organic',{color:0x6a6154,roughness:1,k:[16,0,.006,0]}),B,[x,.30,.115]);for(const y of[0,1,2])for(let k=0;k<4;k++){const w=.24+.10*(hash(i*7+y*3+k)-.5),h=.17+.03*(hash(i+y*5+k)-.5);mk(batu(w,h,.09,i*13+y*4+k),STONE,B,[x-.435+k*.29+(y%2?.06:-.03),.10+y*.195,.135],[0,0,(hash(i+k*3+y)-.5)*.10])}}
 mk(box(W0,.36,.24),PLES,B,[0,2.62,-.02]);mk(new THREE.PlaneGeometry(m(W0),m(3.6)),rm('plaster',{color:0x2a211a,roughness:1}),B,[0,1.8,-2.2]);mk(new THREE.PlaneGeometry(m(W0),m(2.3)).rotateX(-PI/2),rm('straw',{color:0x5f4b2c,roughness:1}),B,[0,.03,-1.1]);
 for(const x of DR){ /* kusen + pintu belah dua: bawah tertutup, atas terbuka ke samping */
  for(const s of[-1,1])wood(B,.11,2.36,.30,[x+s*.655,1.18,.01],0x5d4029);wood(B,1.42,.13,.32,[x,2.40,.015],0x5d4029);
  for(let k=0;k<8;k++)wood(B,.143,1.12,.035,[x-.515+k*.147,.62,.10],[0x7a5434,0x855d3a,0x73502f][k%3]);
  for(const y of[.22,1.03])wood(B,1.14,.11,.03,[x,y,.133],0x6a482c);wood(B,.10,.02+1.22,.028,[x,.625,.132],0x6a482c,{},[0,0,-.93]);
  for(const y of[.22,1.03]){mk(box(.34,.035,.008,.003),IRON,B,[x-.42,y,.153]);for(const q of[-.55,-.45,-.33])mk(new THREE.SphereGeometry(m(.0085),10,8),IRON,B,[x+q,y,.158])}
  mk(new THREE.TorusGeometry(m(.032),m(.006),8,22),IRON,B,[x+.44,.94,.165]);
  const D=grp(B,x-.665,1.78,.16);D.rotation.y=-2.72;for(let k=0;k<8;k++)wood(D,.143,1.04,.033,[.075+k*.147,0,0],[0x7a5434,0x855d3a,0x73502f][(k+1)%3]);for(const y of[-.38,.38])wood(D,1.14,.10,.028,[.59,y,-.03],0x6a482c)}
 /* kuda-kuda + genteng */
 const RF=grp(B,0,3.17,-.55),AN=.40;RF.rotation.x=AN;for(let i=0;i<22;i++)wood(RF,.07,.11,3.9,[-6.2+i*.59,-.10,.10],0x55402b);wood(RF,13.0,.16,.035,[0,-.06,2.06],0x5a4029);
 const tg=new THREE.CylinderGeometry(m(.085),m(.10),m(.36),9,1,true,-PI/2,PI);tg.rotateX(PI/2).rotateY(PI);const nx=76,nz=14;
 inst(RF,tg,rm('organic',{color:0x9a5a3c,roughness:.92,side:THREE.DoubleSide,k:[7,0,.006,0]}),nx*nz,(i,o)=>{const a=i%nx,b=(i/nx)|0;o.position.copy(Cm(-6.45+a*.172+(hash(i)-.5)*.008,.005+(hash(i+.3))*.010,-1.95+b*.292));o.rotation.set(-.035,(hash(i+.6)-.5)*.05,0);o.scale.setScalar(1)});
 mk(box(13.0,.03,4.0),rm('organic',{color:0x6d3f2b,roughness:1}),RF,[0,-.035,.05]);
 /* lentera di samping pintu (bloom) */
 for(const x of[-1.2,3.6]){const l=grp(B,x,1.98,.30);mk(cyl(.006,.006,.20,8).rotateX(PI/2),IRON,l,[0,.17,-.09]);mk(cyl(.055,.075,.03,6),IRON,l,[0,.10,0]);mk(cyl(.055,.055,.012,6),IRON,l,[0,-.095,0]);for(let k=0;k<6;k++){const a=k/6*PI*2;mk(cyl(.004,.004,.19,6),IRON,l,[Math.cos(a)*.052,0,Math.sin(a)*.052])}
  mk(new THREE.CapsuleGeometry(m(.018),m(.05),6,12),new THREE.MeshBasicMaterial({color:new THREE.Color(9,4.6,1.5)}),l,[0,-.02,0]).castShadow=false}
 COL.solid(mk(box(12.6,2.7,.40),new THREE.MeshBasicMaterial({visible:false}),B,[0,1.35,0]),null,'dinding kandang')}
/* bal jerami */
function bal(p,x,y,z,ry=0,sd=1,w=.92,h=.40,d=.46){const g=grp(p,x,y,z);g.rotation.y=ry;const b=new RBG(m(w),m(h),m(d),5,m(.035)),q=b.attributes.position;for(let i=0;i<q.count;i++){const n=vno(q.getX(i)/U*14+sd*3,q.getY(i)/U*14+q.getZ(i)/U*9+sd);q.setXYZ(i,q.getX(i)*(1+.02*(n-.5)),q.getY(i)*(1+.07*(n-.5)),q.getZ(i)*(1+.06*(n-.5)))}b.computeVertexNormals();mk(b,HAY,g,[0,h/2,0]);
 for(const s of[-.24,.24])mk(box(.007,h*1.03,d*1.035,.002),rm('cloth',{color:0xb8552c,roughness:.9}),g,[s*w/.92,h/2,0]);
 inst(g,new THREE.CylinderGeometry(m(.0016),m(.0013),m(.13),4),rm('straw',{color:0xe0c27e,roughness:.9}),420,(i,o)=>{const f=i%4,x_=(hash(i+sd)-.5)*w*.98;if(f<2){o.position.copy(Cm(x_,h*(1.0+.018*hash(i+.3)),(hash(i+.5)-.5)*d*.95));o.rotation.set((hash(i+.4)-.5)*.5+PI/2,hash(i+.8)*6.3,0)}else if(f===2){o.position.copy(Cm(x_,h*(.06+.9*hash(i+.3)),d*.508));o.rotation.set((hash(i+.8)-.5)*.6,0,hash(i+.4)*3.1)}else{o.position.copy(Cm((i%8<4?1:-1)*w*.506,h*(.06+.9*hash(i+.3)),(hash(i+.5)-.5)*d*.95));o.rotation.set(hash(i+.4)*3.1,0,(hash(i+.8)-.5)*.6)}});
 return g}
const BALS=[bal(kandang,-3.05,0,-3.45,.12,1),bal(kandang,-2.05,0,-3.40,-.06,2),bal(kandang,-2.6,.41,-3.45,.05,3)];
/* tong & ember kayu, sapu garpu */
{const T=grp(kandang,3.15,0,-3.42);for(let k=0;k<18;k++){const a=k/18*PI*2;const o=mk(box(.102,.78,.030,.006),rm('wood',{color:[0x6d4b2e,0x7a5637,0x634429][k%3],roughness:.85,axis:[0,1,0]}),T,[Math.cos(a)*.285,.40,Math.sin(a)*.285],[0,PI/2-a,0])}
 for(const y of[.14,.42,.68])mk(new THREE.CylinderGeometry(m(.306),m(.306),m(.040),40,1,true),rm('metal',{color:0x4b4d50,roughness:.5,metalness:.8,side:THREE.DoubleSide,k:[8,.7,0,0]}),T,[0,y,0]);mk(cyl(.272,.272,.012,36),rm('liquid',{color:0x33424a,roughness:.04,metalness:.0}),T,[0,.70,0]);
 const E=grp(kandang,2.45,0,-3.30);mk(new THREE.LatheGeometry([[0,.01],[.105,.01],[.145,.27],[.152,.275],[.139,.268],[.10,.02],[0,.018]].map(q=>new THREE.Vector2(m(q[0]),m(q[1]))),36),rm('metal',{color:0xa9b0b4,roughness:.42,metalness:.85,side:THREE.DoubleSide,k:[7,.35,0,0]}),E);mk(new THREE.TorusGeometry(m(.146),m(.004),8,36,PI),IRON,E,[0,.27,0],[.35,.4,0])
 const F=grp(kandang,-1.62,0,-3.98);F.rotation.set(-.10,0,.10);mk(cyl(.015,.017,1.35,12),rm('wood',{color:0xa07a4c,roughness:.7,axis:[0,1,0]}),F,[0,.95,0]);for(let k=0;k<4;k++)mk(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([[0,.30,0],[(k-1.5)*.05,.22,.01],[(k-1.5)*.055,.02,.03]].map(q=>Cm(...q))),8,m(.005),7,false),IRON,F)}
/* pagar kayu di kanan + kebun, pohon, bukit */
{for(let i=0;i<8;i++)wood(kandang,.12,1.35,.12,[7.2,.67,-5+i*2.1],0x6b5136,{k:[26,.45,1.6,1]});for(const y of[.45,.82,1.18])wood(kandang,.045,.13,15,[7.12,y,2.2],0x745a3d,{k:[26,.45,1.4,1]});
 const gr=mk(new THREE.PlaneGeometry(m(60),m(160)).rotateX(-PI/2),rm('organic',{color:0x5c6b2c,roughness:1,k:[2.2,0,.05,0]}),kandang,[37.4,.02,-30]);gr.castShadow=false;const g2=mk(new THREE.PlaneGeometry(m(140),m(60)).rotateX(-PI/2),rm('organic',{color:0x5c6b2c,roughness:1,k:[2.2,0,.05,0]}),kandang,[-20,.015,-47]);g2.castShadow=false;
 inst(kandang,(()=>{const g=new THREE.PlaneGeometry(1,1,1,3);g.translate(0,.5,0);const p=g.attributes.position;for(let i=0;i<p.count;i++){const k=p.getY(i);p.setX(i,p.getX(i)*(1-k*.92));p.setZ(i,k*k*.45)}g.computeVertexNormals();return g})(),rm('leaf',{color:0x6d8a34,roughness:.8,side:THREE.DoubleSide}),2600,(i,o)=>{const f=i%5<3,x=f?7.0+hash(i)*3.6:-6.6+hash(i)*13,z=f?-5+hash(i+.3)*14:-4.02+hash(i+.3)*.10;o.position.copy(Cm(x,0,z));o.rotation.set((hash(i+.5)-.5)*.5,hash(i+.7)*6.3,0);const s=(f?.20:.075)*(.5+hash(i+.9));o.scale.set(m(.010),m(s),m(s))},false);
 pohon(kandang,8.6,-6.2,{h:7,r:3.0,n:4200,ls:.17,sd:2,col:0x5f7a2c});pohon(kandang,11.5,-1.0,{h:6,r:2.6,n:2600,ls:.17,sd:5,col:0x7f7f2c});pohon(kandang,-9.4,-9,{h:8,r:3.4,n:3000,ls:.20,sd:7,col:0x56702a});
 bukit(kandang,-75,-120,130,15,1,0x46603a,900);bukit(kandang,-140,-220,230,34,5,0x4a6250,900);
 /* dahan di luar layar kiri-atas: bayangan daun jatuh di halaman (teknik 05) */
 const c=[-3.0,4.6,3.9];inst(kandang,leafG,rm('leaf',{color:0x5f7a2c,roughness:.55,side:THREE.DoubleSide}),1500,(i,o)=>{const a=hash(i)*6.3,r_=1.5*Math.sqrt(hash(i+.2)),k=i%6;o.position.copy(Cm(c[0]+Math.cos(a)*r_*.8,c[1]+(hash(i+.4)-.5)*.9+Math.sin(k)*.3,c[2]+Math.sin(a)*r_*1.7));o.rotation.set(hash(i+.1)*3,a,hash(i+.8)*3);o.scale.setScalar(m(.075*(.7+.6*hash(i+.6))))});
 /* daun gugur + serpih jerami di batu */
 inst(kandang,leafG,rm('leaf',{color:0xa8662a,roughness:.7,side:THREE.DoubleSide,sss:0xffa040}),260,(i,o)=>{o.position.copy(Cm(-5+hash(i)*11,.010+.012*hash(i+.7),-3.6+hash(i+.3)*8.2));o.rotation.set((hash(i+.5)-.5)*.35,hash(i+.8)*6.3,(hash(i+.2)-.5)*.5);o.scale.setScalar(m(.055+.05*hash(i+.6)))});
 inst(kandang,new THREE.CylinderGeometry(m(.0016),m(.0014),m(.12),4).rotateZ(PI/2),rm('straw',{color:0xd9bb76,roughness:.9}),700,(i,o)=>{const q=i%3;o.position.copy(Cm(q?-3.6+hash(i)*7.4:-3.2+hash(i)*2.2,.006+.004*hash(i+.7),q?-4.0+1.8*Math.pow(hash(i+.3),2):-3.1+hash(i+.3)*.8));o.rotation.set(0,hash(i+.8)*6.3,(hash(i+.2)-.5)*.08)})}
/* tiga kuda: satu detail penuh, dua ringan di latar */
const H1=HK.make();kandang.add(H1);const H2=HK.make({lod:1,tint:0xc9a48a});kandang.add(H2);const H3=HK.make({lod:1,tint:0x8f8078});kandang.add(H3);
const horsePose=(g,t,o)=>HK.pose(g,t,o);
