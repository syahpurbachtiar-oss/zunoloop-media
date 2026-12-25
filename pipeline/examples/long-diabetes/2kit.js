/* ================= alat umum ================= */
const bk=q=>{q=cl(q,0,1);return q<=0?0:1+2.70158*Math.pow(q-1,3)+1.70158*Math.pow(q-1,2)};
const pop=(o,u,d=.35)=>{const s=Math.max(.0001,bk(u/d));o.scale.setScalar(s*(o.userData.s0||1));o.visible=u>0};
const sph=(r,a=28,b=20)=>new THREE.SphereGeometry(m(r),a,b);const capg=(r,l)=>new THREE.CapsuleGeometry(m(r),m(l),8,18);
const PH=o=>new THREE.MeshPhysicalMaterial({envMap:ENV,envMapIntensity:.7,...o});
const G=(p,x=0,y=0,z=0)=>{const g=new THREE.Group();g.position.set(m(x),m(y),m(z));if(p)p.add(g);return g};
const lathe=(pts,s=40)=>new THREE.LatheGeometry(pts.map(p=>new THREE.Vector2(m(p[0]),m(p[1]))),s);
const tubeG=(pts,r,n=40,cl_=false)=>new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.map(a=>Cm(...a)),cl_),n,m(r),12,cl_);
const pic=(w,h,draw,pw,ph)=>new THREE.MeshStandardMaterial({map:ctex(pw||512,ph||512,draw),roughness:.75});
function txt(x,s,X,Y,size,fill,max,weight=900,align='center'){do{x.font=`${weight} ${size}px ${FONT}`;size-=2}while(max&&x.measureText(s).width>max&&size>8);x.textAlign=align;x.textBaseline='middle';x.fillStyle=fill;x.fillText(s,X,Y)}
/* ================= tokoh ginjal & nefron (mainan 3D) ================= */
const kgeo=(sg,k=5)=>{const g=new THREE.SphereGeometry(1,56,40),p=g.attributes.position;for(let i=0;i<p.count;i++){let x=p.getX(i),y=p.getY(i),z=p.getZ(i);const w=Math.exp(-(y*y)/.10);if(x<0)x+=.62*w*(-x);x+=-.30*y*y+.10;p.setXYZ(i,sg*m(x*.055*k),m(y*.088*k),m(z*.036*k))}
 if(sg<0){const ix=g.index.array;for(let i=0;i<ix.length;i+=3){const a=ix[i];ix[i]=ix[i+1];ix[i+1]=a}}g.computeVertexNormals();return g};
const KG={1:kgeo(1),'-1':kgeo(-1)};
const kmat=c=>PH({color:c,roughness:.36,clearcoat:.55,clearcoatRoughness:.35});
const eyeW=PH({color:0xffffff,roughness:.15}),eyeB=PH({color:0x17100e,roughness:.12}),mDark=new THREE.MeshBasicMaterial({color:0x4a1512}),mTongue=new THREE.MeshBasicMaterial({color:0xe0736d}),mBrow=Ms({color:0x3d1511,roughness:.7});
function face(g,cx,ey,gap,r,zE,zM,k=1){const f={g:G(g)};
 f.eyes=[-1,1].map(s=>{const e=G(f.g,cx+s*gap,ey,zE);mk(sph(r),eyeW,e);const l=G(e);mk(sph(r*.5,20,14),eyeB,l,[0,0,r*.64]);mk(sph(r*.16,10,8),eyeW,l,[-r*.14,r*.2,r*1.06]);return {e,l,s}});
 f.brows=[-1,1].map(s=>{const b=G(f.g,cx+s*gap,ey+r*1.55,zE+r*.75);mk(capg(r*.16,r*.95),mBrow,b,null,[0,0,PI/2]);return b});
 const M=G(f.g,cx,ey-r*2.15,zM);const sh=(fn,mat,z=0)=>{const s=new THREE.Shape();fn(s);const o=new THREE.Mesh(new THREE.ShapeGeometry(s,20),mat);o.position.z=m(z);return o};const w=m(r*1.0);
 f.M={happy:G(M),worried:G(M),shock:G(M),flat:G(M)};
 f.M.happy.add(sh(s=>{s.moveTo(-w,0);s.quadraticCurveTo(0,-w*.18,w,0);s.quadraticCurveTo(w*.7,-w*1.05,0,-w*1.05);s.quadraticCurveTo(-w*.7,-w*1.05,-w,0)},mDark));f.M.happy.add(sh(s=>s.absellipse(0,-w*.74,w*.36,w*.17,0,PI*2),mTongue,.002));
 f.M.worried.add(sh(s=>{s.moveTo(-w*.75,-w*.55);s.quadraticCurveTo(0,w*.3,w*.75,-w*.55);s.quadraticCurveTo(0,w*.0,-w*.75,-w*.55)},mDark));
 f.M.shock.add(sh(s=>s.absellipse(0,-w*.35,w*.42,w*.6,0,PI*2),mDark));f.M.flat.add(sh(s=>{s.moveTo(-w*.6,-w*.2);s.lineTo(w*.6,-w*.2);s.lineTo(w*.6,-w*.32);s.lineTo(-w*.6,-w*.32)},mDark));
 f.set=(ex,t=0,lx=0,ly=0)=>{for(const q in f.M)f.M[q].visible=q===ex;const bl=((t+cx*7+ey*3)%3.1)<.12&&ex!=='shock';f.eyes.forEach(o=>{o.e.scale.set(1,bl?.12:ex==='shock'?1.18:1,1);o.l.rotation.set(-ly,lx,0)});
  f.brows.forEach((b,i)=>{const s=i?1:-1;b.rotation.z=ex==='worried'?-s*.38:ex==='shock'?-s*.2:ex==='flat'?s*.05:s*-.08;b.position.y=m(ey+r*(ex==='shock'?1.95:1.55))})};f.set('happy');return f}
function limb(p,x,y,z,len,r,mat,hand,foot){const a=G(p,x,y,z);mk(capg(r,len),mat,a,[0,-len/2,0]);const e=G(a,0,-len,0);if(foot)mk(new RBG(m(r*2.7),m(r*1.7),m(r*4),4,m(r*.8)),foot,e,[0,-r*.7,r*.9]);else mk(sph(r*1.65),hand,e);a.userData.end=e;return a}
function kidneyGuy(p,sg=1,col=0xb8483b,k=1){const g=G(p);g.userData.s0=k;g.scale.setScalar(k);const b=G(g,0,.74,0);const mat=kmat(col),mL=kmat(new THREE.Color(col).multiplyScalar(.72));mk(KG[sg],mat,b);
 const f=face(b,sg*.055,.1,.088,.062,.142,.186);
 const ax=sg>0?[-.225,.27]:[-.27,.225];const L=limb(b,ax[0]+.03,-.03,.02,.2,.03,mL,mat),R_=limb(b,ax[1]-.03,-.03,.02,.2,.03,mL,mat);
 const SHOE=Ms({color:0x2a5fb8,roughness:.5});const l1=limb(g,-.1,.38,0,.3,.036,mL,null,SHOE),l2=limb(g,.1,.38,0,.3,.036,mL,null,SHOE);
 return {g,b,f,L,R:R_,legs:[l1,l2],mat,arm(l,r,lx=0,rx=0){L.rotation.set(lx,0,-l);R_.rotation.set(rx,0,r)},drops:sweat(b,.17,.33,.16)}}
const SWM=PH({color:0x8fd4ff,roughness:.08,transparent:true,opacity:.85});
function sweat(p,w,y,z){const a=[-1,1].map(s=>{const o=mk(sph(.022,14,10),SWM,p,[s*w,y,z],null,[.75,1.25,.75]);o.visible=false;o.userData={s,y};return o});return (t,on)=>a.forEach((o,i)=>{const q=((t*.9+i*.5)%1);o.visible=on;o.position.y=m(o.userData.y-.26*q);o.position.x=m(o.userData.s*(w+.05*q));o.scale.set(.75*(1-q*.4),1.25*(1-q*.4),.75)})}
const CAPM=Ms({color:0x2c6fd6,roughness:.6}),NEFM=()=>PH({color:0xf2b9a0,roughness:.4,clearcoat:.4});
function nefron(p,k=1){const g=G(p);g.scale.setScalar(k);const mat=NEFM();const b=G(g,0,.42,0);mk(new THREE.CapsuleGeometry(m(.17),m(.16),12,30),mat,b);
 const f=face(b,0,.1,.07,.05,.135,.1735);mk(new THREE.SphereGeometry(m(.182),30,14,0,PI*2,0,PI*.42),CAPM,b,[0,.1,0]);mk(new THREE.CylinderGeometry(m(.13),m(.13),m(.018),28,1,false,-PI/2,PI),CAPM,b,[0,.185,.1],[.12,0,0],[1,1,1.2]);
 mk(new RBG(m(.3),m(.145),m(.05),3,m(.02)),Ms({color:0x2c6fd6,roughness:.75}),b,[0,-.158,.142]);
 const L=limb(b,-.17,-.02,.03,.13,.026,mat,mat),R_=limb(b,.17,-.02,.03,.13,.026,mat,mat);const S_=Ms({color:0x333b46,roughness:.6});const l1=limb(g,-.075,.2,0,.14,.03,mat,null,S_),l2=limb(g,.075,.2,0,.14,.03,mat,null,S_);
 return {g,b,f,L,R:R_,legs:[l1,l2],arm(l,r,lx=0,rx=0){L.rotation.set(lx,0,-l);R_.rotation.set(rx,0,r)}}}
/* ================= benda ================= */
function teh(p,x,y,z){const g=G(p,x,y,z);mk(lathe([[0,0],[.036,0],[.043,.13],[.040,.13],[.034,.008],[0,.008]]),GLASS({opacity:.32}),g);mk(cyl(.0385,.033,.105,32),PH({color:0xa8480f,roughness:.1,transparent:true,opacity:.9}),g,[0,.062,0]);
 mk(cyl(.004,.004,.17,10),STEEL,g,[.012,.1,0],[0,0,-.22]);for(const [a,b,c] of[[.012,.108,.01],[-.014,.11,-.006]])mk(new RBG(m(.02),m(.018),m(.02),2,m(.004)),GLASS({opacity:.6}),g,[a,b,c],[.4,a*60,.2]);return g}
const MIC=0xf3cf6b;
function mie(p,x,y,z){const g=G(p,x,y,z);mk(lathe([[0,0],[.05,0],[.055,.012],[.1,.075],[.108,.095],[.102,.095],[.094,.075],[.05,.018],[0,.016]],56),PH({color:0xd8382c,roughness:.25,clearcoat:.6}),g);mk(cyl(.095,.09,.01,48),PH({color:0xd98a35,roughness:.2}),g,[0,.076,0]);
 const nm=Ms({color:MIC,roughness:.55});for(let i=0;i<16;i++){const r=.022+.055*hash(i),a=hash(i+9)*6.3,pts=[];for(let j=0;j<=10;j++){const q=j/10*6.283;pts.push([Math.cos(a)*.03*hash(i+3)+Math.cos(q)*r,.082+.009*Math.sin(q*3+i)+.012*hash(i+20),Math.sin(a)*.03*hash(i+4)+Math.sin(q)*r])}mk(tubeG(pts,.0042,46),nm,g)}
 const eg=G(g,.03,.098,.03);mk(sph(.026,24,16),Ms({color:0xfffbf0,roughness:.4}),eg,null,null,[1.25,.35,1]);mk(sph(.014,18,12),Ms({color:0xf6a21c,roughness:.3}),eg,[0,.005,0],null,[1,.6,1]);
 for(let i=0;i<9;i++)mk(cyl(.0055,.0055,.004,10),Ms({color:0x4c9a3a,roughness:.6}),g,[-.04+.06*hash(i+50),.1,-.03+.06*hash(i+60)],[hash(i),0,hash(i+1)]);
 g.userData.steam=[0,1,2].map(i=>{const s=new THREE.Sprite(new THREE.SpriteMaterial({map:softTex,color:0xffffff,transparent:true,opacity:.0,depthWrite:false}));g.add(s);s.userData.i=i;return s});g.userData.tick=t=>g.userData.steam.forEach(s=>{const q=((t*.45+s.userData.i/3)%1);s.position.set(m(-.04+.04*s.userData.i+.015*Math.sin(t*2+s.userData.i)),m(.12+.17*q),0);s.scale.setScalar(m(.06+.08*q));s.material.opacity=.34*Math.sin(q*PI)});return g}
function kopi(p,x,y,z){const g=G(p,x,y,z);const c=ctex(8,256,(q,w,h)=>{const a=q.createLinearGradient(0,0,0,h);a.addColorStop(0,'#5a2f17');a.addColorStop(.35,'#8a5530');a.addColorStop(.7,'#d9ae7c');a.addColorStop(1,'#efd9b6');q.fillStyle=a;q.fillRect(0,0,w,h)});
 mk(cyl(.043,.032,.125,40),PH({map:c,roughness:.15}),g,[0,.066,0]);mk(lathe([[0,0],[.035,0],[.048,.152],[.0455,.152],[.033,.004],[0,.004]]),GLASS({opacity:.28}),g);mk(cyl(.05,.05,.008,40),PH({color:0xffffff,roughness:.2,transparent:true,opacity:.8}),g,[0,.154,0]);mk(new THREE.SphereGeometry(m(.047),32,14,0,PI*2,0,PI/2),GLASS({opacity:.25}),g,[0,.157,0],null,[1,.7,1]);
 mk(cyl(.0055,.0055,.2,14),Ms({color:0xe23c55,roughness:.4}),g,[.008,.165,0],[0,0,-.12]);for(let i=0;i<5;i++)mk(new RBG(m(.022),m(.02),m(.022),2,m(.004)),GLASS({opacity:.55}),g,[-.02+.04*hash(i+5),.13+.008*hash(i),-.018+.036*hash(i+8)],[hash(i)*2,hash(i+2)*3,0]);
 mk(new THREE.CylinderGeometry(m(.0445),m(.0405),m(.045),40,1,true,-.9,1.8),new THREE.MeshStandardMaterial({map:ctex(512,200,(q,w,h)=>{q.fillStyle='#fff7e8';q.fillRect(0,0,w,h);txt(q,'KOPI SUSU',w/2,h*.4,80,'#6b3a1c',w*.9);txt(q,'gula: iya',w/2,h*.76,44,'#c2402f',w*.8,700)}),roughness:.6,side:THREE.DoubleSide}),g,[0,.08,0]);return g}
function obat(p,x,y,z,ry=0,c=0xe2433a){const g=G(p,x,y,z);g.rotation.y=ry;mk(new RBG(m(.11),m(.004),m(.055),2,m(.002)),MET({color:0xcfd5da,roughness:.32,metalness:.8}),g,[0,.004,0]);for(let i=0;i<10;i++){const X=-.042+.021*(i%5),Z=i<5?-.014:.014;mk(sph(.0085,16,12),PH({color:i===7?0xcfd5da:c,roughness:.3,clearcoat:.6}),g,[X,.006,Z],null,[1,.55,1])}return g}
const SWT=(c,t)=>Ms({color:c,roughness:.8,...t});

/* ================= tangan (R36) ================= */
/* siap(): pose lengan dihitung SEKALI dari badan diam (dipanggil sebelum act → sama di semua browser); pasang(): dipakai tiap frame setelah act+hold */
const TGN={};const _qa=a=>[a.sh,a.el,a.wr];
const siap=(key,c,fn)=>{if(TGN[key])return;c.act('idle',1,'normal');c.root.updateMatrixWorld(true);fn();TGN[key]=c.arms.map(a=>({q:_qa(a).map(o=>o.quaternion.clone()),S:a.hand.userData.S}));[1,-1].forEach(s=>c.hold(s,null))};
const pasang=(key,c,k=1,sides=[1,-1])=>c.arms.forEach((a,i)=>{if(!sides.includes(a.sd))return;const z=TGN[key][i];_qa(a).forEach((o,j)=>o.quaternion.slerp(z.q[j],k));if(k>.5)a.hand.userData.set(z.S)});
const _rc=new THREE.Raycaster();const kena=(o,from,dir)=>{o.updateWorldMatrix(true,true);_rc.camera=cam;_rc.set(from,dir.clone().normalize());const h=_rc.intersectObject(o,true).filter(q=>q.object.isMesh&&q.object.visible&&q.face)[0];if(!h)throw Error('kena: tidak kena '+from.toArray());const n=h.face.normal.clone().transformDirection(h.object.matrixWorld);if(n.dot(dir)>0)n.negate();return {p:h.point,n}};
const X1=V(1,0,0),X0_=V(-1,0,0),Y1=V(0,1,0),O0=V(0,0,0);
/* dua telapak menahan perut */
const perut=(key,c)=>siap(key,c,()=>[1,-1].forEach(s=>{const y=s>0?-9.6:-12.4,f=c.torso.localToWorld(V(s*2.2*c.k,(c.arms[0].sh.position.y)+y*c.k,30*c.k)),d=c.torso.localToWorld(V(0,0,-1)).sub(c.torso.localToWorld(O0.clone()));const h=kena(c.torso,f,d);c.press(s,h.p,h.n,V(-s,.12,0).applyQuaternion(c.root.quaternion),[.9,-.8,-.5])}));
