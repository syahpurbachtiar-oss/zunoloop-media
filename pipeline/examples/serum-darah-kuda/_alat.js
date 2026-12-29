/* ================= alat bersama realistis ================= */
const smst=(a,b,x)=>{x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x)};
const vno=(x,y)=>{const i=Math.floor(x),j=Math.floor(y),fx=smst(0,1,x-i),fy=smst(0,1,y-j),h=(a,b)=>hash(a*1.17+b*7.31+3.1);return lerp(lerp(h(i,j),h(i+1,j),fx),lerp(h(i,j+1),h(i+1,j+1),fx),fy)};
const RM={};const rm=(k,o={})=>{const key=k+JSON.stringify(o);return RM[key]||(RM[key]=RL.mat(k,o))};
const grp=(p,x=0,y=0,z=0)=>{const g=new THREE.Group();g.position.copy(Cm(x,y,z));p.add(g);return g};
/* papan kayu: serat mengikuti sisi terpanjang */
const wood=(p,w,h,d,pos,col=0x8a6440,o={},rot)=>{const ax=w>=h&&w>=d?[1,0,0]:h>=d?[0,1,0]:[0,0,1];return mk(box(w,h,d,Math.min(.008,Math.min(w,h,d)*.2)),rm('wood',{color:col,roughness:.82,axis:ax,...o}),p,pos,rot)};
const inst=(p,geo,mat,n,fn,sh=true)=>{const im=new THREE.InstancedMesh(geo,mat,n),o=new THREE.Object3D();o.rotation.order='YXZ';for(let i=0;i<n;i++){o.position.set(0,0,0);o.rotation.set(0,0,0);o.scale.set(1,1,1);fn(i,o);o.updateMatrix();im.setMatrixAt(i,o.matrix)}im.castShadow=sh;im.receiveShadow=true;im.frustumCulled=false;p.add(im);return im};
const leafG=(()=>{const n=7,P=[],I=[];for(let i=0;i<=n;i++){const k=i/n,w=.30*Math.pow(Math.sin(Math.PI*Math.pow(k,.82)),.85)*(1-.12*(i%2)),y=.16*Math.sin(k*2.6)-.10*k*k;P.push(-w,y+w*.38,k,0,y,k,w,y+w*.38,k)}for(let i=0;i<n;i++){const q=i*3;I.push(q,q+1,q+3,q+1,q+4,q+3,q+1,q+2,q+4,q+2,q+5,q+4)}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setIndex(I);g.computeVertexNormals();return g})();
/* pohon rindang: batang bercabang + ribuan daun instanced */
const BARK=rm('wood',{color:0x5b4a38,roughness:.95,axis:[0,1,0],k:[30,.35,2.2,1]});
function pohon(p,x,z,{h=6,r=2.2,n=2600,ls=.13,col=0x5f7a2c,sd=1,trunk=.16}={}){const g=grp(p,x,0,z),pt=[];
 mk(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([[0,-.1,0],[.05,h*.25,.03],[-.04,h*.5,.06],[.08,h*.82,0]].map(a=>Cm(...a))),16,m(trunk),10,false),BARK,g);
 for(let i=0;i<9;i++){const a=i*2.4+sd,y0=h*(.38+.05*i),R_=r*(.65+.4*hash(i+sd)),e=[Math.cos(a)*R_*.8,y0+h*(.10+.22*hash(i*3+sd)),Math.sin(a)*R_*.8];pt.push(e);mk(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([[0,y0,0],[e[0]*.5,y0+(e[1]-y0)*.35,e[2]*.5],e].map(q=>Cm(...q))),10,m(trunk*.30),7,false),BARK,g)}
 pt.push([0,h*.92,0],[r*.3,h*.8,-r*.2]);
 const M_=rm('leaf',{color:col,roughness:.55,side:THREE.DoubleSide});
 inst(g,leafG,M_,n,(i,o)=>{const c=pt[i%pt.length],a=hash(i+sd)*PI*2,b=Math.acos(2*hash(i+.3+sd)-1),q=r*.52*Math.pow(hash(i+.6),.42);o.position.copy(Cm(c[0]+q*Math.sin(b)*Math.cos(a),c[1]+q*Math.cos(b)*.72,c[2]+q*Math.sin(b)*Math.sin(a)));o.rotation.set(.5+hash(i+.1)*1.1,a,(hash(i+.8)-.5)*1.6);o.scale.setScalar(m(ls*(.7+.6*hash(i+.4))))});return g}
/* bukit berhutan pinus (jauh, larut dalam kabut) */
function bukit(p,z,x0,x1,h,sd,col,n){const NX=90,g=new THREE.PlaneGeometry(1,1,NX,8),q=g.attributes.position,Y=x=>h*(.45+.55*vno(x/38+sd,1.3)+.22*vno(x/11+sd,4.1));for(let i=0;i<q.count;i++){const x=lerp(x0,x1,q.getX(i)+.5),k=q.getY(i)+.5;q.setXYZ(i,m(x),m(Y(x)*k-1),m(z-34*k))}g.computeVertexNormals();mk(g,rm('organic',{color:col,roughness:1,k:[.5,0,0,0]}),p).castShadow=false;
 const cn=new THREE.IcosahedronGeometry(1,2),v_=cn.attributes.position;for(let i=0;i<v_.count;i++){const x=v_.getX(i),y=v_.getY(i),z_=v_.getZ(i),n=.78+.44*vno(x*2.6+9,y*2.6+z_*2.1+9);v_.setXYZ(i,x*n,y*n,z_*n)}cn.computeVertexNormals();inst(p,cn,rm('organic',{color:col,roughness:1,k:[.9,.45,.25,0]}),n,(i,o)=>{const x=lerp(x0,x1,hash(i+sd)),k=.15+.85*Math.sqrt(hash(i+.5+sd)),s=1.7+1.9*hash(i+.2);o.position.copy(Cm(x,Y(x)*k-1+s*.35,z-34*k));o.scale.set(m(s*.85),m(s*(.8+.5*hash(i+.9))),m(s*.85));o.rotation.y=hash(i)*6},false)}
