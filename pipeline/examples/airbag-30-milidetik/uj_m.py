h=open('_head.html').read().replace("import {loadOrang}","import {loadAirbag} from './kit/airbag.js';import {loadMobil} from './kit/mobil.js';import {loadOrang}");a=open('_alat.js').read()
t=r'''
const sc=new THREE.Scene();RL.look(sc,{env:E_HALL,envI:.9,sun:[1.6,3.0,2.2],sunCol:0xfff0dc,sunI:3.0,sky:0xb8c8d8,shadow:{r:2.6,at:[0,.5,0],size:3072,soft:3,dist:9},exp:1.05,bloom:.2,thr:2,ao:1,aoR:.12,sat:1.05,vig:.1});sc.add(new THREE.HemisphereLight(0xeef2f6,0xc8b8a0,1.2));
mk(box(18,.02,18),rm('polish',{color:0x9a9c9c,roughness:.6}),sc,[0,-.01,0]);mk(box(18,6,.1),rm('plaster',{color:0xb9c2c6}),sc,[0,3,-5]);mk(box(.1,6,18),rm('plaster',{color:0xb9c2c6}),sc,[-6,3,0]);
const AB=await loadAirbag(THREE,RL,U,'kit/'),MB=await loadMobil(THREE,RL,U,'kit/');const P1=OR.make('m_sopir'),P2=OR.make('m_boneka');const b1=AB.make(rm('cloth',{color:0xe9e7e0,roughness:.9,side:THREE.DoubleSide}));
const K=new THREE.Group();sc.add(K);K.add(MB.kursi());const ST_=MB.setir(AB.J.c,AB.J.n3,AB.J.u);K.add(ST_,P1.g,P2.g,b1.g);{const vin=RL.mat('plastic',{vertexColors:true,roughness:.46});for(const k of['kepala','lengan','kaki'])P2.parts[k].o.material=vin}
const CAR=MB.mobil();sc.add(CAR.g);
window.__SH=[[0,1,0,'x']];window.__view=(o)=>{CAR.g.visible=!!o.car;K.position.copy(o.car?Cm(-.36,.27,0):Cm(0,0,0));CAR.remuk(o.r||0);P1.g.visible=!o.b;P2.g.visible=!!o.b;b1.g.visible=o.ms!==undefined;ST_.userData.buka(o.ms>1?1:0);if(o.ms!==undefined){b1.set(o.ms);P2.set(AB.pose(o.ms))}else P2.set(o.t||0);P1.set(0);cam.position.copy(Cm(...o.c));cam.fov=o.f||30;cam.near=m(.05);cam.far=m(40);cam.updateProjectionMatrix();cam.lookAt(Cm(...o.l));RL.frame(sc,cam,{focus:cam.position.distanceTo(Cm(...o.l))/U});return 1};window.__view({c:[.3,.6,3],l:[0,.4,0]});window.__ready=1;
</script></body></html>'''
open('uji.html','w').write(h+'\n'+a+t)
