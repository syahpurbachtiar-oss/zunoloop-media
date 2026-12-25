<!DOCTYPE html>
<html lang="id"><head><meta charset="utf-8"><title>jantung-long</title>
<style>
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1920px;height:1080px;overflow:hidden;background:#e8eef2}
#st{position:relative;width:1920px;height:1080px;overflow:hidden;background:#e8eef2}
#c{position:absolute;left:0;top:0;width:1920px;height:1080px}
</style>
<script type="importmap">{"imports":{"three":"./node_modules/three/build/three.module.js","three/addons/":"./node_modules/three/examples/jsm/"}}</script>
</head><body><div id="st"><canvas id="c" width="1920" height="1080"></canvas></div>
<script type="module">
import * as THREE from 'three';
import {RoundedBoxGeometry as RBG} from 'three/addons/geometries/RoundedBoxGeometry.js';
import {makeCast} from './kit/mascot.js';
import {makeFX} from './kit/fx.js';
import {makeLiquid,autoNear} from './kit/water.js';
import {makeAssets} from './kit/assets.js';
import {checkCast} from './kit/physics.js';
import {makeCollide} from './kit/collide.js';
import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';
import {EARTH_LAND,earthTexture} from './kit/earth.js';

const D=await (await fetch("data.json?"+Date.now())).json();
const L=D.lines,N=L.length;
const ST=D.starts,DUR=D.durs,TOTAL=D.total;
const PI=Math.PI,cl=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,p)=>a+(b-a)*p,e3=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2,eo=x=>1-Math.pow(1-x,3);
const V=(x,y,z)=>new THREE.Vector3(x,y,z);
const hash=q=>{const x=Math.sin(q*127.1)*43758.5453;return x-Math.floor(x)};

/* ================= renderer ================= */
const W=1920,H=1080,canvas=document.getElementById('c');
const R=new THREE.WebGLRenderer({canvas,antialias:true,alpha:true,preserveDrawingBuffer:true});
R.setPixelRatio(1);R.setSize(W,H,false);R.setClearColor(0,0);R.toneMapping=THREE.NeutralToneMapping;R.toneMappingExposure=1.0;
R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFSoftShadowMap;
const cam=new THREE.PerspectiveCamera(40,W/H,.1,1e5);
const C=makeCast(THREE,RBG,cam);const A=C.ayah;const U=C.M;const m=v=>v*U;
cam.near=m(.05);cam.far=m(2000);cam.updateProjectionMatrix();
const FX=makeFX(THREE,document.getElementById('st'),cam,canvas);
const LQ=makeLiquid(THREE);
const AS=makeAssets(THREE,U,RBG);
const Cm=(x,y,z)=>V(m(x),m(y),m(z));
const COL=makeCollide(THREE,U);/* R28: benda tidak boleh tembus benda */

/* ================= helper ================= */
const ctex=(w,h,draw,rep=[1,1])=>{const c=document.createElement('canvas');c.width=w;c.height=h;draw(c.getContext('2d'),w,h);const t=new THREE.CanvasTexture(c);
 t.colorSpace=THREE.SRGBColorSpace;t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(...rep);t.anisotropy=R.capabilities.getMaxAnisotropy();return t};
const Ms=o=>new THREE.MeshStandardMaterial(o);
const PO={polygonOffset:true,polygonOffsetFactor:-1,polygonOffsetUnits:-4};
const mk=(g,mat,p,pos,rot,sc)=>{const o=new THREE.Mesh(g,mat);o.castShadow=o.receiveShadow=true;if(pos)o.position.set(...pos.map(m));if(rot)o.rotation.set(...rot);if(sc)o.scale.set(...sc);if(p)p.add(o);return o};
const box=(w,h,d,r=0)=>r?new RBG(m(w),m(h),m(d),3,m(r)):new THREE.BoxGeometry(m(w),m(h),m(d));
const cyl=(rt,rb,h,s=24,open=false)=>new THREE.CylinderGeometry(m(rt),m(rb),m(h),s,1,open);
function sky(top,bot){return ctex(4,256,(c,w,h)=>{const g=c.createLinearGradient(0,0,0,h);g.addColorStop(0,top);g.addColorStop(.62,bot);g.addColorStop(1,bot);c.fillStyle=g;c.fillRect(0,0,w,h)})}
function outdoor(top,bot,fn,ff){const s=new THREE.Scene();s.background=sky(top,bot);s.fog=new THREE.Fog(new THREE.Color(bot),m(fn),m(ff));s.add(new THREE.HemisphereLight(0xdff0ff,0x7f8a66,1.35));return s}
const ENV=new THREE.PMREMGenerator(R).fromScene(new RoomEnvironment(),.04).texture;const MET=o=>Ms({envMap:ENV,envMapIntensity:1,...o});
const STEEL=MET({color:0xc9d0d6,roughness:.28,metalness:.85}),DSTEEL=MET({color:0x3a4048,roughness:.4,metalness:.7});
const GLASS=o=>Ms({color:0xdfeaf2,roughness:.05,metalness:.1,transparent:true,opacity:.28,depthWrite:false,side:THREE.DoubleSide,...o});
const gw=(g,x,y,z)=>{g.updateMatrixWorld(true);return g.localToWorld(Cm(x,y,z))};
const rp=v=>'Rp'+Math.round(v).toString().replace(/\B(?=(\d{3})+(?!\d))/g,'.');
const FONT='Inter,Arial';
// ruangan tertutup: dinding BackSide + lantai ber-polygonOffset (R14)
function room(w,d,h,wallCol,floorTex,ceilCol=0xf4f4f0){const s=new THREE.Scene();s.background=new THREE.Color(0xdfe4e8);s.add(new THREE.HemisphereLight(0xffffff,0x9aa3ab,1.15));
 const walls=mk(box(w,h,d),Ms({color:wallCol,roughness:.9,side:THREE.BackSide}),s,[0,h/2,0]);walls.castShadow=false;
 mk(new THREE.PlaneGeometry(m(w-.02),m(d-.02)).rotateX(-PI/2),Ms({...PO,color:0xffffff,roughness:.6,map:floorTex}),s,[0,.02,0]).castShadow=false;
 mk(new THREE.PlaneGeometry(m(w-.02),m(d-.02)).rotateX(PI/2),Ms({...PO,color:ceilCol,roughness:.9}),s,[0,h-.02,0]).castShadow=false;
 return s}
const tileTex=(base,line,n=8,sz=512)=>ctex(sz,sz,(c,w,h)=>{c.fillStyle=base;c.fillRect(0,0,w,h);for(let i=0;i<n*n;i++){c.fillStyle=`rgba(${hash(i)*30|0},${hash(i+.3)*25|0},10,${.04+hash(i+.7)*.05})`;c.fillRect((i%n)*w/n,(i/n|0)*h/n,w/n,h/n)}
 c.strokeStyle=line;c.lineWidth=4;for(let i=0;i<=n;i++){c.beginPath();c.moveTo(i*w/n,0);c.lineTo(i*w/n,h);c.stroke();c.beginPath();c.moveTo(0,i*h/n);c.lineTo(w,i*h/n);c.stroke()}
 c.filter='blur(1.5px)';c.drawImage(c.canvas,0,0)});
const softTex=ctex(64,64,(c,w,h)=>{const g=c.createRadialGradient(32,32,0,32,32,32);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.5,'rgba(255,255,255,.35)');g.addColorStop(1,'rgba(255,255,255,0)');c.fillStyle=g;c.fillRect(0,0,w,h)});
// kanvas dinamis (layar) — digambar ulang hanya saat kunci berubah
function dynTex(w,h){const cv=document.createElement('canvas');cv.width=w;cv.height=h;const t=new THREE.CanvasTexture(cv);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return {cv,t,key:'',x:cv.getContext('2d'),draw(k,fn){if(k===this.key)return;this.key=k;fn(this.x,w,h);this.t.needsUpdate=true}}}
const scrMat=t=>new THREE.MeshBasicMaterial({map:t,toneMapped:false});
function rr(x,X,Y,w,h,r){x.beginPath();x.moveTo(X+r,Y);x.arcTo(X+w,Y,X+w,Y+h,r);x.arcTo(X+w,Y+h,X,Y+h,r);x.arcTo(X,Y+h,X,Y,r);x.arcTo(X,Y,X+w,Y,r);x.closePath()}

