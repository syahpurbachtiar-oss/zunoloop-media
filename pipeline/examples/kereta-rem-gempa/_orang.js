/* ================= orang realistis: masinis (duduk, tangan di tuas rem), penumpang, petugas peron ================= */
const PM=OR.make('p_masinis'),PG=[0,1,2,3].map(()=>OR.make('m_duduk')),PD=OR.make('p_diri'),PL=OR.make('p_lambai');
const ORG={masinis:PM,diri:PD,lambai:PL};PG.forEach((o,i)=>ORG['penumpang'+i]=o);
/* warna baju penumpang dibedakan (bahan digandakan) */
const BAJU=[[1,1,1],[.30,.46,.72],[.78,.30,.26],[.42,.58,.40]];PG.forEach((o,i)=>o.g.traverse(q=>{if(q.isMesh&&q.name==='kemeja'||(o.parts.kemeja&&q===o.parts.kemeja.o)){q.material=RL.mat('cloth',{vertexColors:true,color:new THREE.Color(...BAJU[i]).multiplyScalar(1.3),roughness:.92,side:THREE.DoubleSide,k:[2600,.35,.8,0]})}}));
for(const [k,o] of Object.entries(ORG))COL.orang(o.g,o.sampel,'orang-'+k);
const KPL=(o,y=.0)=>o.g.localToWorld(V(o.meta.kepala[0],o.meta.kepala[1]+m(.10+y),o.meta.kepala[2]+m(.02)));
