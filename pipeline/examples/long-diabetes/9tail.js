/* ================= render(t) ================= */
SH.sort((a,b)=>a.t0-b.t0);window.__gap=SH.map((s,i)=>i&&Math.abs(s.t0-SH[i-1].t1)>.002?[+SH[i-1].t1.toFixed(3),+s.t0.toFixed(3)]:0).filter(Boolean);
const DOKM=[];C.wanita.root.traverse(o=>{if(o.isMesh&&o.material.color){const h=o.material.color.getHex();if((h===0xc97f8c||h===0xa96472)&&!DOKM.some(q=>q[0]===o.material))DOKM.push([o.material,h])}});const dokter=on=>DOKM.forEach(([mt,h])=>mt.color.setHex(on?0xf7fafc:h));
function render(t){t=cl(t,0,TOTAL-1e-3);X.clearRect(0,0,W,H);const sh=SH.find(s=>t>=s.t0&&t<s.t1)||SH[SH.length-1];const u=t-sh.t0,T=sh.t1-sh.t0,sc=SETS[sh.set],who=sh.who||[];
 for(const [k,c] of Object.entries(CAST)){if(who.includes(k)){if(c.root.parent!==sc)sc.add(c.root);c.root.visible=true}else if(c.root.parent)c.root.parent.remove(c.root)}
 for(const k of who){const c=CAST[k];if(true){c.root.scale.setScalar(c.root.userData.k0||(c.root.userData.k0=c.root.scale.x));c.root.rotation.set(0,0,0);c.root.position.set(0,0,0);if(!sh.pegang)[1,-1].forEach(s=>c.hold(s,null))}}
 dokter(sh.dok);const cs=sh.cam(u,T,t);for(const k of who)CAST[k].gaze=cs[0].clone();cam.position.copy(cs[0]);cam.fov=cs[2];cam.near=m(.05);cam.far=m(200);cam.updateProjectionMatrix();cam.lookAt(cs[1]);cam.updateMatrixWorld(true);
 BUN.forEach(b=>b.o.visible=false);sh.st(u,T,t);FX.begin();if(!sh.logo)R.render(sc,cam);FX.end();if(sh.fx)sh.fx(u,T,t);
 for(const [a,c] of[...WIPES])wipe(t-a,c)}
let __t=0,EVT=[],__on=false;const evw=(k,f,i)=>function(...a){const u=a[i];if(__on&&u>0&&u<=1/30+1e-6)EVT.push([+__t.toFixed(3),k,String(a[0]).slice(0,40)]);if(!__on)f(...a)};
KW=evw('kw',KW,4);kotak=evw('kotak',kotak,4);balon=evw('balon',balon,4);stempel=evw('stempel',stempel,4);silang=evw('silang',silang,3);
window.__ev=()=>{EVT=[];__on=true;for(let i=0;i<TOTAL*30;i++){__t=i/30;const sh=SH.find(s=>__t>=s.t0&&__t<s.t1);if(sh&&sh.fx)try{sh.fx(__t-sh.t0,sh.t1-sh.t0,__t)}catch(e){}}__on=false;return [EVT,SH.map(s=>s.t0),WIPES.map(w=>w[0])]};
const CP=document.createElement('canvas');CP.width=W;CP.height=H;const CX=CP.getContext('2d',{alpha:false});
window.__jpg=(t,q=.94)=>{render(t);CX.fillStyle='#e8eef2';CX.fillRect(0,0,W,H);CX.drawImage(canvas,0,0);CX.drawImage(OV,0,0);return CP.toDataURL('image/jpeg',q).slice(23)};
window.__SH=SH.map(s=>[s.t0,s.t1,s.set]);window.__render=render;window.__TOTAL=TOTAL;window.__ready=1;
</script></body></html>
