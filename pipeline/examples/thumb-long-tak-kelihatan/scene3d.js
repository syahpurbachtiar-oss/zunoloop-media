const {R,cam,arena,A,Cm,gw,V,gK2,heldShirt,autoNear,U,render}=T;
render(9.6);
const g=gw(gK2,0,.1,0);
const tg=g.clone().add(Cm(.5,.33,.2));
cam.position.copy(g.clone().add(Cm(-.35,.42,-1.5)));cam.fov=38;cam.aspect=1280/720;cam.updateProjectionMatrix();cam.lookAt(tg);autoNear(cam,tg,U);
A.gaze=cam.position.clone();A.act('drop',9,'shock');
R.render(arena,cam);
