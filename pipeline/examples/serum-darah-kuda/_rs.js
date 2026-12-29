/* ================= SET rumah sakit ================= */
const rs=ruang(5.4,4.6,2.8,0xdce6e2);
RL.look(rs,{env:E_HALL,envI:1.0,sun:[1.5,1.9,-2.2],sunCol:0xffe6c2,sunI:4.2,sky:0xdfe8f2,shadow:{r:2.4,at:[-.4,.9,-.5],size:2048,soft:2.4,dist:8},exp:1.0,bloom:.5,thr:1.4,ao:1,aoR:.22,sat:1.04,vig:.2,dof:.5,focus:2});
for(const x of[-1.2,1.0]){mk(box(1.2,.02,.30),LAMP,rs,[x,2.785,.1]).castShadow=false}
const BED=grp(rs,-.30,0,-.30);const BEDY=.62;
{const P_=GALV();mk(box(.95,.075,2.0,.012),Ms({color:0xe8ecee,roughness:.5}),BED,[0,BEDY,0]);
 mk(box(.90,.11,1.94,.03),Ms({color:0xf6f7f5,roughness:.85}),BED,[0,BEDY+.092,0]);
 mk(box(.52,.10,.30,.04),Ms({color:0xf8f8f4,roughness:.9}),BED,[0,BEDY+.20,-.72]);
 for(const x of[-.42,.42])for(const z of[-.88,.88])mk(box(.05,BEDY-.075,.05,.006),P_,BED,[x,(BEDY-.075)/2,z]);
 for(const z of[-.88,.88])mk(box(.84,.04,.04,.006),P_,BED,[0,.17,z]);
 for(const z of[-1.024,1.024]){const h=grp(BED,0,BEDY+.24,z);mk(box(.80,.045,.045,.008),P_,h,[0,.22,0]);mk(box(.72,.035,.030,.006),P_,h,[0,-.16,0]);for(const x of[-.38,.38])mk(box(.045,.52,.045,.008),P_,h,[x,-.04,0]);for(let i=0;i<5;i++)mk(cyl(.014,.014,.37,12),P_,h,[-.28+i*.14,.02,0])}
 for(const x of[-.36,.36])for(const z of[-.72,.72])mk(box(.42,.05,.045,.008),P_,BED,[x,BEDY+.12,z],[0,0,0]);
 COL.solid(BED,{t:'box',min:[m(-.48),0,m(-1.05)],max:[m(.48),m(BEDY+.26),m(1.05)]},'ranjang')}
const IVP=pole(rs,-1.08,-1.18,1.80);const IVB=bag(rs,-1.08,1.44,-1.125,SERUM,.62,.10,.15);
/* pasien berbaring: badan realistis, selimut mengikuti badan */
const PSX=-.30,PSY=.62+.147;{const o=PB;rs.add(o.g);o.g.rotation.set(-PI/2,0,0);o.g.position.copy(Cm(PSX,PSY+.115,.86))}
const TGN=(()=>{PB.g.updateMatrixWorld(true);const w=PB.g.localToWorld(V(...PB.meta.sendi['wrist.R']));return [w.x/U,w.y/U,w.z/U]})();
{const NX=70,NZ=90,g=new THREE.PlaneGeometry(1,1,NX,NZ),q=g.attributes.position,pt=PB.sampel().map(a=>a[0]);const G_=new Float32Array((NX+1)*(NZ+1)).fill(PSY-.02),x0=-.50,x1=.50,z0=-.28,z1=1.02;for(const v of pt){const x=v.x/U-PSX,z=v.z/U,ix=Math.round((x-x0)/(x1-x0)*NX),iz=Math.round((z-z0)/(z1-z0)*NZ);for(let a=-3;a<=3;a++)for(let b=-3;b<=3;b++){const i=ix+a,j=iz+b;if(i<0||j<0||i>NX||j>NZ||a*a+b*b>10)continue;const k=j*(NX+1)+i;G_[k]=Math.max(G_[k],v.y/U)}}
 for(let it=0;it<16;it++){const H_=G_.slice();for(let j=0;j<=NZ;j++)for(let i=0;i<=NX;i++){let s=0,n=0;for(const [a,b] of[[1,0],[-1,0],[0,1],[0,-1]]){const u=i+a,w=j+b;if(u<0||w<0||u>NX||w>NZ)continue;s+=H_[w*(NX+1)+u];n++}const k=j*(NX+1)+i;G_[k]=Math.max(it<9?H_[k]:0,s/n*.98+H_[k]*.02)}}
 for(let i=0;i<q.count;i++){const ix=i%(NX+1),iz=Math.floor(i/(NX+1)),x=lerp(x0,x1,ix/NX),z=lerp(z0,z1,iz/NZ),e=Math.max(0,Math.abs(x)-.44)/.06;q.setXYZ(i,m(PSX+x*(e>0?.985:1)),m(Math.max(G_[iz*(NX+1)+ix]+.012,PSY-.01)-e*.13+.006*(vno(x*9+5,z*7+5)-.5)),m(z))}g.computeVertexNormals();const o=mk(g,rm('cloth',{color:0x9cc3c6,roughness:.92,side:THREE.DoubleSide,k:[1800,.5,1.2,0]}),rs);o.geometry.setIndex([...g.index.array])}
let DRIP,IVLINE,IVFLOW;const IVP_=[[-1.08,1.25,-1.125],[-1.07,1.08,-1.10],[-1.00,.96,-.92],[-.92,.92,-.55],[TGN[0]-.10,TGN[1]+.07,TGN[2]-.10],[TGN[0]-.012,TGN[1]+.034,TGN[2]+.015]];
{const ch=grp(rs,-1.08,1.255,-1.125);const g=lathe([[0,0],[.016,0],[.017,.004],[.017,.055],[.015,.058],[0,.058]],GLASS({opacity:.3}),ch);g.renderOrder=6;g.castShadow=false;mk(cyl(.015,.015,.014,22),SERUM,ch,[0,.007,0]).castShadow=false;mk(cyl(.004,.006,.012,16),Ms({color:0xdfe6ea,roughness:.4}),ch,[0,.062,0]);
 DRIP=dots(ch,10,new THREE.SphereGeometry(m(.0035),12,10),rm('liquid',{color:0xeacb74,roughness:.08}));/*butiran: tetes infus*/
 const P_=IVP_;
 IVLINE=tube(P_,.0048,HOSE,rs,70);IVLINE.renderOrder=6;IVFLOW=new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(P_.map(p=>Cm(...p))),70,m(.0028),10,false),LQ.mat({color:0xf2e2a8,opacity:.95,speed:1.1,rep:[1,9]}));rs.add(IVFLOW);
 mk(box(.03,.012,.05,.004),Ms({color:0xf2f0ea,roughness:.9}),rs,[TGN[0],TGN[1]+.036,TGN[2]+.02])}
{const t=grp(rs,.95,0,-.55);mk(box(.46,.03,.36,.006),Ms({color:0xe9eef0,roughness:.5}),t,[0,.72,0]);for(const x of[-.19,.19])for(const z of[-.14,.14])mk(cyl(.014,.014,.72,12),GALV(),t,[x,.36,z]);
 const v=vial(t,.08,.735,.04,.5);v.scale.setScalar(1.3);mk(box(.16,.055,.10,.004),Ms({color:0xf0f2f0,roughness:.75}),t,[-.10,.7475,0])}
{const w=grp(rs,1.1,1.55,-2.26);mk(new THREE.PlaneGeometry(m(1.2),m(.9)),LUAR(.62,.46,.15,.16),w,[0,0,.01]).castShadow=false;
 for(const x of[-.61,0,.61])mk(box(.05,.96,.06,.006),WHT,w,[x,0,.04]);for(const y of[-.47,.47])mk(box(1.27,.05,.06,.006),WHT,w,[0,y,.04])}
