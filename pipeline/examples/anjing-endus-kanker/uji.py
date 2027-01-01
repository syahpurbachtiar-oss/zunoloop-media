import re
h=open('_head.html').read();a=open('_alat.js').read()
t=r'''
const sc=new THREE.Scene();RL.look(sc,{env:E_HALL,envI:.9,sun:[1.6,3.0,2.2],sunCol:0xfff0dc,sunI:3.0,sky:0xb8c8d8,shadow:{r:1.2,at:[0,.3,0],size:2048,soft:3,dist:8},exp:1.05,bloom:.2,thr:2,ao:1,aoR:.12,sat:1.05,vig:.1});sc.add(new THREE.HemisphereLight(0xeef2f6,0xc8b8a0,1.2));
mk(box(8,.02,8),rm('plaster',{color:0xb9b4a8,roughness:.8}),sc,[0,-.01,0]);const d=DK.make();sc.add(d);
window.__SH=[[0,1,0,'x']];window.__view=(o)=>{DK.pose(d,o.t||0,o.p||{});cam.position.copy(Cm(...o.c));cam.fov=o.f||30;cam.near=m(.02);cam.far=m(40);cam.updateProjectionMatrix();cam.lookAt(Cm(...o.l));RL.frame(sc,cam,{focus:1});return d.userData.regang};window.__view({c:[.3,.6,3],l:[0,.4,0]});window.__ready=1;
</script></body></html>'''
open('uji.html','w').write(h+'\n'+a+t)
