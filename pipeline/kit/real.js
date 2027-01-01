// ZunoLoop REAL — 11 teknik render realistis (permintaan Ari 29 Des 2026, contoh: Vespa hansukagadget).
// 01 procedural noise · 02 bump mapping · 03 roughness map · 04 ambient occlusion · 05 directional shadow · 06 subsurface scattering
// 07 planar reflection · 08 fresnel rim · 09 distance fog · 10 emissive bloom · 11 ACES tone mapping
// Pakai:
//   const RL=makeReal(THREE,R,{W,H,U});  await RL.env('env/park.exr')
//   RL.look(scene,{env,envI,sun:[x,y,z],sunCol,sunI,shadow:{r,at},fog:{col,sun,d,h},refl:{y},exp,bloom,ao,dof})   // sekali per scene
//   RL.mat('wood',{color,...})            // bahan baru berjenis; RL.realize(root) menambal bahan lama otomatis
//   RL.frame(scene,cam)                   // ganti R.render(scene,cam)
export function makeReal(THREE, R, { W, H, U }) {
  const m = v => v * U, C = c => new THREE.Color(c);
  const NOISE = /* glsl */`
float rh13(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}
float rh12(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
vec2 rh22(vec2 p){vec3 q=fract(vec3(p.xyx)*vec3(.1031,.1030,.0973));q+=dot(q,q.yzx+33.33);return fract((q.xx+q.yz)*q.zy);}
float rn3(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);
 return mix(mix(mix(rh13(i),rh13(i+vec3(1,0,0)),f.x),mix(rh13(i+vec3(0,1,0)),rh13(i+vec3(1,1,0)),f.x),f.y),mix(mix(rh13(i+vec3(0,0,1)),rh13(i+vec3(1,0,1)),f.x),mix(rh13(i+vec3(0,1,1)),rh13(i+vec3(1,1,1)),f.x),f.y),f.z);}
float rn2(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(rh12(i),rh12(i+vec2(1,0)),f.x),mix(rh12(i+vec2(0,1)),rh12(i+vec2(1,1)),f.x),f.y);}
float rf3(vec3 p){return rn3(p)*.55+rn3(p*2.13+7.1)*.28+rn3(p*4.41+3.7)*.17;}
float rf2(vec2 p){return rn2(p)*.55+rn2(p*2.13+7.1)*.28+rn2(p*4.41+3.7)*.17;}
`;
  const G = { uSunV: { value: new THREE.Vector3(0, 1, 0) }, uSunC: { value: C(0xffffff) }, uSkyC: { value: C(0x9fc0e6) }, uFogC: { value: C(0xcfd8e0) }, uFogS: { value: C(0xffe2b8) }, uFogD: { value: 0 }, uFogH: { value: 30 }, uRefl: { value: null }, uReflM: { value: new THREE.Matrix4() }, uReflOn: { value: 0 }, uPx: { value: 1 } };
  // ---- potongan per jenis bahan: isi rA (warna), rH (tinggi, meter), rR (kekasaran), rS (SSS), rRim, rWet ; masukan p (meter, lokal), wp (meter, dunia), nw (normal dunia)
  const KIND = {
    generic: `float a=rf3(p*uK.x);rA*=1.+uK.y*(a-.5)*2.;rH=(rn3(p*uK.x*9.)-.5)*uK.z;rR*=.75+.5*rf3(p*uK.x*2.3+5.);`,
    plastic: `float a=rf3(p*14.);rA*=.95+.1*a;rH=(rn3(p*420.)-.5)*.00006*uK.z;rR*=.85+.32*a;`,
    metal: `float a=rf3(p*11.),s=rn3(p*vec3(900.,40.,900.));rA*=.88+.2*a;rR*=.65+.55*a+.25*s;rH=(s-.5)*.00004;float ru=smoothstep(.60,.74,rf3(p*uK.x+3.))*uK.y;rA=mix(rA,vec3(.20,.075,.025)*(.6+.8*rn3(p*160.)),ru);rR=mix(rR,.95,ru);rMet*=1.-ru;rH+=ru*rn3(p*220.)*.0006;`,
    wood: `vec3 q=p*uAx.xyz;float g=dot(p,uAx.xyz);vec3 e=p-uAx.xyz*g;vec3 w=e*uK.x+uAx.xyz*g*uK.x*.045;float wv=rn3(w*.8+2.);float ring=sin((length(e.xz+e.y)*uK.x*1.7+wv*5.+rn3(w*2.)*1.5)*2.4);float fb=rn3(vec3(e*uK.x*14.+uAx.xyz*g*1.1));
 float big=rf3(p*2.1+9.);rA*=mix(.62,1.18,smoothstep(-1.,1.,ring)*.55+fb*.45)*(.78+.44*big);rA=mix(rA,vec3(dot(rA,vec3(.33)))*vec3(1.02,1.,.95),uK.y);rH=(ring*.0004+(fb-.5)*.0011)*uK.z;float cr=smoothstep(.80,.93,rn3(vec3(e*uK.x*3.1+uAx.xyz*g*.55)));rA*=1.-.65*cr*uK.w;rH-=cr*.0016*uK.w;rR*=.85+.25*fb;`,
    plaster: `float a=rf3(p*1.6),b=rf3(p*9.),c=rn3(p*130.);rA*=.86+.2*a+.08*(b-.5);float dr=smoothstep(.55,.0,wp.y-.05-.35*rf3(p*vec3(3.,.4,3.)))*uK.y;rA*=mix(vec3(1.),vec3(.52,.44,.36),dr);rH=((b-.5)*.0035+(c-.5)*.0009)*uK.z;rR*=.92+.1*c;`,
    cloth: `float a=rf3(p*9.),fd=rf3(p*vec3(13.,7.,13.)+4.);vec3 q=p*uK.x;float wv=sin(q.x+q.z)*sin(q.y);float px=length(fwidth(p))*uK.x;wv*=smoothstep(1.1,.35,px);rA*=.90+.16*a+.07*wv;rH=((fd-.5)*.0052*uK.y+wv*.00010)*uK.z;rR=min(1.,rR*(.95+.1*a));rFuzz=.35;`,
    skin: `float a=rf3(p*24.),po=rn3(p*620.);rA*=vec3(1.12,.88,.72)+vec3(.10,.03,.02)*(a-.5)*2.;rH=(po-.5)*.00012*uK.z+(a-.5)*.0005;rR*=.78+.45*rf3(p*42.);rS=uK.x;`,
    hair: `float s=rn3(p*vec3(520.,34.,520.));rA*=.7+.6*s;rH=(s-.5)*.0010*uK.z;rR*=.8+.3*s;rAniso=.7;`,
    leaf: `float a=rn3(wp*.9+1.),b=rn3(wp*7.);rA*=mix(vec3(.72,.86,.60),vec3(1.25,1.12,.72),a)*(.78+.44*b);rS=uK.x;rR*=.8+.3*b;`,
    straw: `float a=rn3(p*vec3(60.,420.,420.)),b=rf3(p*7.);rA*=.70+.35*a+.30*b;rH=(a-.5)*.0016*uK.z;rR*=.9+.15*a;rS=.12;`,
    soil: `vec2 g=wp.xz;float a=rf2(g*1.3),b=rf2(g*7.),c=rn2(g*60.),d=rn2(g*190.);rA*=(.66+.42*a+.28*b)*(.86+.28*c);rH=((b-.5)*.030+(c-.5)*.0065+(d-.5)*.0022)*uK.z;rR*=.92+.1*d;float wt=smoothstep(uK.y,uK.y+.10,rf2(g*.42+uAx.xy)+.10*(.5-b));rA*=mix(1.,.42,wt);rR=mix(rR,.05,smoothstep(.45,.95,wt));rH*=1.-smoothstep(.35,.9,wt);rWet=smoothstep(.45,.95,wt);`,
    paving: `vec2 g=wp.xz*mat2(.985,-.174,.174,.985);float row=floor(g.y/.21);vec2 ce=vec2((g.x+(mod(row,2.)*.5+.13*rh12(vec2(row,3.)))*.36)/.36,g.y/.21);ce+=.055*(vec2(rn2(g*5.),rn2(g*5.+9.))-.5);vec2 id=floor(ce),f=fract(ce);float r1=rh12(id+.5),r2=rh12(id+7.3);
 vec2 e=min(f,1.-f)*vec2(.36,.21);float ed=min(e.x,e.y)+.008*(rn2(g*38.)-.5);float j=smoothstep(.004,.021,ed);float b=rf2(g*9.+id*3.1),c=rn2(g*110.),d=rn2(g*31.+id);
 vec3 st=mix(vec3(.235,.205,.175),vec3(.40,.335,.265),r1)*mix(vec3(1.),vec3(1.12,.92,.80),r2*.6);st*=.70+.50*b+.16*(c-.5);st*=1.-.35*smoothstep(.66,.80,rn2(g*22.+id*5.));vec3 jt=mix(vec3(.085,.066,.047),vec3(.075,.095,.035),smoothstep(.45,.65,rf2(g*2.3)))*(.7+.6*c);rA=mix(jt,st,j);
 rH=(j*.013*(1.-.35*r1)+(b-.5)*.0052+(c-.5)*.0012+(d-.5)*.0022+(r2-.5)*.006*j)*uK.z;rR=mix(.98,.80+.12*c,j);
 float lv=rf2(g*.52+uAx.xy)+.055*(1.-j)-.05*r2*j;float damp=smoothstep(uK.y-.10,uK.y+.03,lv),pd=smoothstep(uK.y+.012,uK.y+.075,lv);rA*=mix(1.,.50,damp);rR=mix(rR,.38,damp*.8);rR=mix(rR,.03,pd);rH*=1.-pd;rWet=pd;rDamp=damp;`,
    polish: `float a=rf3(p*18.);rA*=.92+.16*a+.10*step(.78,rn3(p*260.));rR*=.75+.5*a;rH=(rn3(p*90.)-.5)*.00003;rWet=uK.x;`,
    tile: `vec2 g=wp.xz/uK.x;vec2 f=fract(g);vec2 e=min(f,1.-f)*uK.x;float j=smoothstep(.0015,.0045,min(e.x,e.y));float r1=rh12(floor(g));float a=rf2(wp.xz*3.);rA*=(.93+.07*r1)*(.92+.14*a);rA=mix(rA*.55,rA,j);rH=j*.0016;rR=mix(.9,rR*(.6+.8*rf2(wp.xz*6.)),j);rWet=uK.y*j;`,
    coat: `vec3 fl=normalize(vFlow+1e-5);float px=length(fwidth(p));float s=0.;for(int i=-2;i<=2;i++)s+=rn3((p+fl*float(i)*.0042)*560.);s*=.2;float s2=0.;for(int i=-1;i<=1;i++)s2+=rn3((p+fl*float(i)*.016)*150.);s2/=3.;/* dari dekat: helai bulu halus sepanjang arah tumbuh, bukan pola anyaman */if(px<.0011){float a=0.,b=0.;for(int i=-7;i<=7;i++){vec3 q=p+fl*float(i)*.0009;a+=rn3(q*1100.);b+=rn3((p+fl*float(i)*.0022)*430.+7.);}a=.5+(a/15.-.5)*1.7;b=.5+(b/15.-.5)*1.3;float kc=smoothstep(.0011,.0007,px);s=mix(s,a*.45+b*.55,kc);s2=mix(s2,b,kc*.8);}float vis=smoothstep(.0030,.0007,px),vis2=smoothstep(.011,.002,px);
 float dap=rf3(p*7.5),lo=rf3(p*2.2+3.);rA*=(1.+(s-.5)*1.5*vis+(s2-.5)*.62*vis2)*(.80+.40*lo)*(.90+.22*dap);rH=((s-.5)*.00070*vis+(s2-.5)*.00065*vis2+(rf3(p*22.)-.5)*.0010)*uK.z;rR*=.86+.34*dap;rAniso=1.;rS=.10+vThin*.35;rFuzz=.25;`,
    bulu: `vec3 fl=normalize(vFlow+1e-5);float px=min(length(dFdx(p)),length(dFdy(p)))*1.7;float h=uK.x;vec3 q=p;float fr=mix(2300.,1350.,smoothstep(.002,.0055,vFur));float n1=rn3(q*fr),n2=rn3(q*fr*.42+3.);float l1=smoothstep(1.25,.5,px*fr),l2=smoothstep(1.5,.6,px*fr*.42);float n=mix(.5,mix(n2,n1*.80+n2*.20,l1),l2);n=.5+(n-.5)*1.55;float s2=0.;for(int i=-2;i<=2;i++)s2+=rn3((p+fl*float(i)*.006)*210.);s2*=.2;float lo=rf3(p*3.2+3.),dap=rf3(p*13.);
 rA*=(.84+.30*lo)*(.90+.20*dap)*(1.+(s2-.5)*.50*smoothstep(.006,.0015,px))*(1.+(n-.5)*.34)*mix(.70,1.10,h);rH=(s2-.5)*.0006*uK.z*smoothstep(.006,.0015,px);rR=min(1.,rR*(.95+.2*dap));rAniso=.16;rS=.06+vThin*.35;rFuzz=.30+.25*h;rAOv*=mix(.80,1.,h);
 if(h>0.){float th=mix(.18,.86,pow(h,.8));diffuseColor.a*=smoothstep(th-.10,th+.12,n)*(vFur>.0004?1.:0.);if(diffuseColor.a<.03)discard;}`,
    strand: `float px=length(fwidth(p));float vs=smoothstep(.004,.0006,px);float s=mix(.5,rn3(p*vec3(300.,18.,300.)),vs);rA*=.6+.8*s;rAniso=.6;rS=.12;`,
    hoof: `float s=rn3(vec3(p.x*30.,p.y*520.,p.z*30.)),v=rn3(vec3(p.x*330.,p.y*18.,p.z*330.));rA*=.55+.5*v+.45*s;rH=((s-.5)*.0011+(v-.5)*.0009)*uK.z;rR*=.85+.4*v;float mud=smoothstep(.040,.004,wp.y-.02*rf3(p*40.));rA=mix(rA,vec3(.20,.14,.09)*(.6+.7*rn3(p*150.)),mud*.75);rR=mix(rR,.95,mud);`,
    scale: `vec2 g=vUv*uAx.xy;float row=floor(g.y);g.x+=.5*mod(row,2.);vec2 f=fract(g)-.5;float r1=rh12(vec2(floor(g.x),row));float d=length(f*vec2(1.,1.05));float px=max(fwidth(g.x),fwidth(g.y));float vis=smoothstep(.9,.25,px);rA*=mix(1.,(.70+.45*smoothstep(.55,.25,d))*(.88+.24*r1),vis);rH=(sqrt(max(0.,.33-d*d))*.0012)*uK.z*vis;rR*=mix(1.,.75+.5*smoothstep(.3,.55,d),vis);rS=.05;`,
    organic: `float a=rf3(p*uK.x);rA*=.72+.56*a;rH=(rf3(p*uK.x*2.6)-.5)*uK.z;rR*=.7+.6*rf3(p*uK.x*1.7+3.);rS=uK.y;`,
    glass: `rGlass=1.;rR*=.6+.8*rf3(p*30.);rA*=.25;diffuseColor.a*=.16;`,
    liquid: `rGlass=.35;rS=.35;`,
  };
  const DEF = { generic: [9, .10, .0009, 0], plastic: [0, 0, 1, 0], metal: [6, 0, 0, 0], wood: [26, .25, 1, 1], plaster: [0, 1, 1, 0], cloth: [2600, 1, 1, 0], skin: [.34, 0, 1, 0], hair: [0, 0, 1, 0], leaf: [.55, 0, 0, 0], straw: [0, 0, 1, 0], soil: [0, .62, 1, 0], paving: [0, .60, 1, 0], polish: [.5, 0, 0, 0], tile: [.6, .35, 0, 0], coat: [0, 0, 1, 0], bulu: [0, 0, 1, 0], strand: [0, 0, 1, 0], hoof: [0, 0, 1, 0], scale: [0, 0, 1, 0], organic: [30, .35, .004, 0], glass: [0, 0, 0, 0], liquid: [0, 0, 0, 0] };
  function patch(mt, kind = 'generic', o = {}) {
    if (mt.userData.real) return mt; mt.userData.real = kind; const k = (o.k || DEF[kind]).slice(); if (o.bump !== undefined) k[2] = (DEF[kind][2] || 1) * o.bump;
    const uK = { value: new THREE.Vector4(...k) }, uAx = { value: new THREE.Vector4(...(o.axis || (kind === 'wood' ? [1, 0, 0] : [0, 0, 0])), 0) }, uSSS = { value: C(o.sss || (kind === 'leaf' ? 0xa8d040 : kind === 'liquid' ? mt.color.getHex() : 0xff5a36)) }, uRim = { value: o.rim ?? (kind === 'coat' || kind === 'strand' ? .55 : .28) };
    const baked = !!o.baked; mt.userData.u = { uK, uAx, uSSS, uRim };
    if (kind === 'scale') mt.defines = { ...mt.defines, USE_UV: '' };
    if (kind === 'glass') { mt.transparent = true; mt.depthWrite = false; }
    mt.onBeforeCompile = s => {
      Object.assign(s.uniforms, G, { uK, uAx, uSSS, uRim });
      const vs = s.vertexShader, inst = '#ifdef USE_INSTANCING\n rwp=instanceMatrix*rwp;\n#endif\n';
      s.vertexShader = vs.replace('#include <common>', `#include <common>\nvarying vec3 vRP;varying vec3 vRW;varying vec3 vRNw;\n${baked ? 'attribute vec3 flow;attribute vec3 aCol;attribute float ao;attribute float thin;varying vec3 vFlow;varying vec3 vFlowV;varying vec3 vACol;varying float vAO;varying float vThin;' : ''}${kind === 'bulu' ? 'attribute float aFur;varying float vFur;uniform vec4 uK;' : ''}`)
        .replace('#include <begin_vertex>', `#include <begin_vertex>${kind === 'bulu' ? `\n vFur=aFur;transformed+=(normal*uK.x*(1.-.35*uK.x)*.55+flow*pow(uK.x,1.35)*.95)*aFur*${U.toFixed(6)};` : ''}`)
        .replace('#include <project_vertex>', `#include <project_vertex>\n vRP=position/${U.toFixed(6)};${kind === 'wood' || kind === 'plaster' ? '\n vRP+=modelMatrix[3].xyz*' + (1.37 / U).toFixed(6) + ';' : ''}${kind === 'leaf' || kind === 'straw' || kind === 'organic' ? '\n#ifdef USE_INSTANCING\n vRP=(instanceMatrix*vec4(position,1.)).xyz/' + U.toFixed(6) + ';\n#endif\n' : ''}
 vec4 rwp=vec4(transformed,1.);\n${inst} vRW=(modelMatrix*rwp).xyz/${U.toFixed(6)};vRNw=normalize((vec4(transformedNormal,0.)*viewMatrix).xyz);${baked ? `
 vec3 rfl=flow;\n#ifdef USE_SKINNING\n rfl=(bindMatrixInverse*skinMatrix*bindMatrix*vec4(flow,0.)).xyz;\n#endif\n vFlow=flow;vFlowV=normalize(normalMatrix*rfl);vACol=aCol*aCol;vAO=ao;vThin=thin;` : ''}`);
      let f = s.fragmentShader;
      f = f.replace('#include <common>', `#include <common>\nuniform vec4 uK;uniform vec4 uAx;uniform vec3 uSSS;uniform float uRim;uniform vec3 uSunV,uSunC,uSkyC,uFogC,uFogS;uniform float uFogD,uFogH,uReflOn;uniform sampler2D uRefl;uniform mat4 uReflM;
varying vec3 vRP;varying vec3 vRW;varying vec3 vRNw;${baked ? 'varying vec3 vFlow;varying vec3 vFlowV;varying vec3 vACol;varying float vAO;varying float vThin;' : ''}${kind === 'bulu' ? 'varying float vFur;' : ''}
float rS=0.,rAniso=0.,rWet=0.,rDamp=0.,rFuzz=0.,rGlass=0.,rMet=1.,rAOv=1.,rThinV=0.;vec3 rTan=vec3(0.);${NOISE}`);
      f = f.replace('#include <color_fragment>', `#include <color_fragment>\n vec3 rA=diffuseColor.rgb;float rH=0.;float rR=1.;{vec3 p=vRP,wp=vRW,nw=vRNw;${baked ? 'rA*=vACol;rAOv=vAO;rThinV=vThin;rTan=vFlowV;' : 'rTan=normalize((viewMatrix*vec4(0.,-1.,.12,0.)).xyz);'}
${kind === 'hair' || kind === 'strand' || baked ? '' : ''} rR=roughness; ${KIND[kind]} }
 diffuseColor.rgb=max(rA,vec3(0.));`);
      f = f.replace('#include <roughnessmap_fragment>', `float roughnessFactor=clamp(rR,.025,1.);`);
      f = f.replace('#include <metalnessmap_fragment>', `#include <metalnessmap_fragment>\n metalnessFactor*=rMet;`);
      f = f.replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>
{ float hh=rH*${U.toFixed(6)};vec2 dH=vec2(dFdx(hh),dFdy(hh));vec3 sx=dFdx(-vViewPosition),sy=dFdy(-vViewPosition);vec3 R1=cross(sy,normal),R2=cross(normal,sx);float det=dot(sx,R1);
 vec3 gr=sign(det)*(dH.x*R1+dH.y*R2);float lim=abs(det)*1.6;float gl=length(gr);if(gl>lim)gr*=lim/gl;normal=normalize(abs(det)*normal-gr); }`);
      const phys = THREE.ShaderChunk.lights_physical_pars_fragment.replace('reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );', `
	vec3 rlam=BRDF_Lambert( material.diffuseColor );float rdr=dot(geometryNormal,directLight.direction);
	reflectedLight.directDiffuse += irradiance * rlam * mix(1.,rAOv,.45);
	if(rS>0.){ vec3 wr=saturate((vec3(rdr)+uSSS*.55*rS)/(1.+uSSS*.55*rS));reflectedLight.directDiffuse+=directLight.color*rlam*max(wr-dotNL,0.)*rAOv; }
	if(rAniso>0.){ vec3 hv=normalize(directLight.direction+geometryViewDir);vec3 t1=normalize(rTan+geometryNormal*.10),t2=normalize(rTan-geometryNormal*.16);float a1=dot(t1,hv),a2=dot(t2,hv);float s1=pow(max(1.-a1*a1,0.),90.),s2=pow(max(1.-a2*a2,0.),22.);
	 reflectedLight.directSpecular+=irradiance*rAniso*rAOv*(vec3(.055)*s1+(material.diffuseColor*.55+vec3(.012))*s2*.5); }`);
      f = f.replace('#include <lights_physical_pars_fragment>', phys);
      f = f.replace('#include <aomap_fragment>', `
 reflectedLight.indirectDiffuse*=rAOv;reflectedLight.indirectSpecular*=mix(rAOv*rAOv,1.,rGlass);
 { vec3 V_=normalize(vViewPosition);float nv=saturate(dot(normal,V_));float fr=pow(1.-nv,4.);
  if(rS>0.){ float tr=pow(saturate(dot(V_,-normalize(uSunV+normal*.35))),3.)*rS*(${kind === 'leaf' ? '1.' : 'rThinV'});tr+=${kind === 'leaf' ? 'saturate(-dot(normal,uSunV))*.55*rS' : 'saturate(-dot(normal,uSunV))*.22*rS*rThinV'};reflectedLight.directDiffuse+=uSunC*uSSS*diffuseColor.rgb*tr*${kind === 'leaf' ? '1.1' : '.42'}; }
  float up=.5+.5*dot(normal,(viewMatrix*vec4(0.,1.,0.,0.)).xyz);float sd=pow(saturate(dot(-V_,uSunV)*.5+.5),3.);
  reflectedLight.indirectSpecular+=fr*uRim*rAOv*(uSkyC*.35*up+uSunC*.30*sd*saturate(dot(normal,uSunV)+.45))*(1.-rGlass)*(1.-rWet);
  if(rFuzz>0.)reflectedLight.indirectDiffuse+=rFuzz*pow(1.-nv,2.5)*diffuseColor.rgb*(uSkyC*.5*up+uSunC*.16*saturate(dot(normal,uSunV)+.3))*rAOv;
 }`);
      f = f.replace('#include <opaque_fragment>', `
 if(rWet>0.&&uReflOn>.5){ vec4 rc=uReflM*vec4(vRW*${U.toFixed(6)},1.);vec2 ruv=rc.xy/rc.w;vec3 V_=normalize(vViewPosition);vec3 nW=normalize((vec4(normal,0.)*viewMatrix).xyz);ruv+=nW.xz*.035;float fr=.03+.97*pow(1.-saturate(dot(normal,V_)),5.);
  vec3 rf=vec3(0.);float rb=.0008+roughnessFactor*.022;for(int i=0;i<5;i++){vec2 o=vec2(cos(float(i)*2.4),sin(float(i)*2.4))*rb*sqrt(float(i)*.25);rf+=texture2D(uRefl,ruv+o*vec2(1.,.5625)).rgb;}rf*=.2;
  ${kind === 'paving' || kind === 'soil' ? 'outgoingLight=mix(outgoingLight*.75,rf,saturate(fr*1.9+.10)*rWet);' : 'outgoingLight=mix(outgoingLight,rf,saturate(fr*1.3+.035)*rWet);'} }
 if(rGlass>0.){ vec3 V_=normalize(vViewPosition);float fr=pow(1.-abs(dot(normal,V_)),2.6);diffuseColor.a=mix(diffuseColor.a,1.,saturate(fr*.85*rGlass+dot(reflectedLight.directSpecular+reflectedLight.indirectSpecular,vec3(.33))*.8*rGlass)); }
#include <opaque_fragment>`);
      f = f.replace('#include <tonemapping_fragment>', '').replace('#include <fog_fragment>', '').replace('#include <colorspace_fragment>', `
 if(uFogD>0.){ vec3 vd=vRW-cameraPosition/${U.toFixed(6)};float L=length(vd);float hf=exp(-max(vRW.y,0.)/uFogH);float fg=1.-exp(-pow(L*uFogD,1.35)*mix(.35,1.,hf));float s_=pow(saturate(dot(normalize(-vViewPosition),uSunV)),5.);gl_FragColor.rgb=mix(gl_FragColor.rgb,mix(uFogC,uFogS,s_),fg); }`);
      s.fragmentShader = f;
    };
    mt.customProgramCacheKey = () => 'real-' + kind + (baked ? 'b' : ''); mt.needsUpdate = true; return mt;
  }
  const mat = (kind, o = {}) => { const { k, axis, sss, rim, bump, baked, ...p } = o; return patch(new THREE.MeshStandardMaterial({ roughness: .8, ...p }), kind, { k, axis, sss, rim, bump, baked }); };
  // tambal otomatis bahan lama. rule(mt,obj) boleh mengembalikan [jenis,opsi]; default ditebak dari sifat bahan
  function realize(root, rule) { root.traverse(o => { if (!o.isMesh && !o.isInstancedMesh) return; for (const mt of Array.isArray(o.material) ? o.material : [o.material]) { if (!mt || !mt.isMeshStandardMaterial || mt.userData.real) continue;
    const r = rule && rule(mt, o); if (r) { patch(mt, r[0], r[1] || {}); continue; }
    if (mt.transparent && mt.opacity < .6) patch(mt, 'glass'); else if (mt.transparent) patch(mt, 'liquid'); else if (mt.metalness > .4) patch(mt, 'metal'); else patch(mt, mt.roughness < .55 ? 'plastic' : 'generic'); } }); return root; }

  // ---------- lingkungan ----------
  const pm = new THREE.PMREMGenerator(R), envs = {};
  async function env(url, o = {}) { if (envs[url]) return envs[url]; const { EXRLoader } = await import('three/addons/loaders/EXRLoader.js'); const t = await new EXRLoader().loadAsync(url); const d = t.image.data, fr = THREE.DataUtils.fromHalfFloat, to = THREE.DataUtils.toHalfFloat, cl = o.clamp || 5, st = o.sat ?? .72;
    // titik matahari di peta sering rusak (satu kanal saja) -> diredam; warna dipucatkan sedikit supaya bayangan tidak biru
    for (let i = 0; i < d.length; i += 4) { let r = fr(d[i]), g = fr(d[i + 1]), b = fr(d[i + 2]); const M = Math.max(r, g, b); if (M > cl) r = g = b = cl; const l = r * .3 + g * .55 + b * .15; d[i] = to(l + (r - l) * st); d[i + 1] = to(l + (g - l) * st); d[i + 2] = to(l + (b - l) * st); }
    t.needsUpdate = true; t.mapping = THREE.EquirectangularReflectionMapping; const x = pm.fromEquirectangular(t).texture; x.userData = { eq: t }; return envs[url] = x; }
  function look(sc, o = {}) { const L = sc.userData.real = Object.assign({ envI: 1, sun: [-4, 5, -3], sunCol: 0xffdcae, sunI: 4, sky: 0x9fc0e6, exp: 1, bloom: .5, thr: 1.1, ao: 1, aoR: .30, dof: 0, sat: 1.04, grain: .012, vig: .20 }, o);
    if (L.env) { sc.environment = L.env; sc.environmentIntensity = L.envI; sc.environmentRotation.set(0, L.envYaw || 0, 0); if (L.sky2) { sc.background = L.env.userData.eq; sc.backgroundRotation.set(0, L.envYaw || 0, 0); sc.backgroundIntensity = L.sky2; } }
    const s = L.light = new THREE.DirectionalLight(L.sunCol, L.sunI); const a = (L.shadow && L.shadow.at) || [0, 0, 0], r = (L.shadow && L.shadow.r) || 5, d = new THREE.Vector3(...L.sun).normalize().multiplyScalar(m((L.shadow && L.shadow.dist) || 22));
    s.position.set(m(a[0]), m(a[1]), m(a[2])).add(d); s.target.position.set(m(a[0]), m(a[1]), m(a[2])); sc.add(s.target); s.castShadow = true; const c = s.shadow.camera; c.left = c.bottom = -m(r); c.right = c.top = m(r); c.near = m(.5); c.far = m(((L.shadow && L.shadow.dist) || 22) * 2); s.shadow.mapSize.set((L.shadow && L.shadow.size) || 3072, (L.shadow && L.shadow.size) || 3072); s.shadow.bias = -.0004; s.shadow.normalBias = m(.004) ; s.shadow.radius = (L.shadow && L.shadow.soft) || 2.2; sc.add(s); return sc; }

  // ---------- target ----------
  const HF = THREE.HalfFloatType, main = new THREE.WebGLRenderTarget(W, H, { type: HF, samples: 4, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter }); main.depthTexture = new THREE.DepthTexture(W, H, THREE.UnsignedIntType);
  const rt = (w, h, o) => new THREE.WebGLRenderTarget(w, h, { type: HF, depthBuffer: false, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter, ...o });
  const refl = new THREE.WebGLRenderTarget(W >> 1, H >> 1, { type: HF, samples: 0, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter });
  const aoA = rt(W >> 1, H >> 1), aoB = rt(W >> 1, H >> 1), bl = [1, 2, 3, 4, 5].map(i => rt(W >> i, H >> i)), up = [1, 2, 3, 4].map(i => rt(W >> i, H >> i));
  const fsS = new THREE.Scene(), fsC = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1), fq = new THREE.Mesh(new THREE.PlaneGeometry(2, 2)); fq.frustumCulled = false; fsS.add(fq);
  const VS = 'varying vec2 vUv;void main(){vUv=uv;gl_Position=vec4(position.xy,0.,1.);}';
  const sh = (u, f) => new THREE.ShaderMaterial({ uniforms: Object.fromEntries(Object.entries(u).map(([k, v]) => [k, { value: v }])), vertexShader: VS, fragmentShader: 'varying vec2 vUv;' + f, depthTest: false, depthWrite: false, toneMapped: false });
  const run = (mt, tgt) => { fq.material = mt; R.setRenderTarget(tgt); R.render(fsS, fsC); };
  const mAO = sh({ tD: null, iP: new THREE.Matrix4(), P: new THREE.Matrix4(), rad: 1, res: new THREE.Vector2(W, H) }, `uniform sampler2D tD;uniform mat4 iP,P;uniform float rad;uniform vec2 res;
vec3 vp(vec2 u){float d=texture2D(tD,u).x;vec4 q=iP*vec4(vec3(u,d)*2.-1.,1.);return q.xyz/q.w;}
void main(){float d0=texture2D(tD,vUv).x;if(d0>=.99999){gl_FragColor=vec4(1.);return;}vec2 e=1.5/res;vec3 p=vp(vUv),px=vp(vUv+vec2(e.x,0.)),mx=vp(vUv-vec2(e.x,0.)),py=vp(vUv+vec2(0.,e.y)),my=vp(vUv-vec2(0.,e.y));
 vec3 dx=abs(px.z-p.z)<abs(mx.z-p.z)?px-p:p-mx,dy=abs(py.z-p.z)<abs(my.z-p.z)?py-p:p-my;vec3 n=normalize(cross(dx,dy));vec2 c=floor(mod(gl_FragCoord.xy,4.));float r0=fract((c.x*4.+c.y)*.4377+.13)*6.2832;float oc=0.;
 for(int i=0;i<14;i++){float t=(float(i)+.5)/14.;float a=r0+float(i)*2.399;float R_=rad*(i<7?mix(.10,.35,t*2.):mix(.3,1.,t));vec2 o=vec2(cos(a),sin(a))*R_*.5*vec2(P[0][0],P[1][1])/max(-p.z,1e-4)*.7;vec3 q=vp(vUv+o)-p;float L=length(q);float w=max(0.,1.-L/(R_*1.8));oc+=max(0.,dot(n,q/max(L,1e-5))-.12)*w;}
 gl_FragColor=vec4(clamp(1.-oc/14.*2.6,0.,1.));}`);
  const mBl = sh({ t: null, tD: null, px: new THREE.Vector2(2 / W, 2 / H), nf: new THREE.Vector2() }, `uniform sampler2D t,tD;uniform vec2 px,nf;float ld(vec2 u){float z=texture2D(tD,u).x*2.-1.;return 2.*nf.x*nf.y/(nf.y+nf.x-z*(nf.y-nf.x));}
void main(){float c=ld(vUv),s=0.,w=0.;for(int x=-2;x<2;x++)for(int y=-2;y<2;y++){vec2 u=vUv+(vec2(float(x),float(y))+.5)*px;float k=exp(-abs(ld(u)-c)/c*60.)+1e-4;s+=texture2D(t,u).x*k;w+=k;}gl_FragColor=vec4(s/w);}`);
  const DN = `vec3 S(vec2 o){return min(texture2D(t,vUv+o*px).rgb,vec3(30.));}`;
  const mDn = sh({ t: null, px: new THREE.Vector2() }, `uniform sampler2D t;uniform vec2 px;${DN}void main(){vec3 a=S(vec2(-1.,-1.))+S(vec2(1.,-1.))+S(vec2(-1.,1.))+S(vec2(1.,1.));vec3 b=S(vec2(0.));gl_FragColor=vec4(a*.19+b*.24,1.);}`);
  const mUp = sh({ t: null, a: null, px: new THREE.Vector2(), w: .6 }, `uniform sampler2D t,a;uniform vec2 px;uniform float w;${DN}void main(){vec3 s=S(vec2(-1.,0.))+S(vec2(1.,0.))+S(vec2(0.,-1.))+S(vec2(0.,1.))+S(vec2(-.7,-.7))+S(vec2(.7,-.7))+S(vec2(-.7,.7))+S(vec2(.7,.7));gl_FragColor=vec4(mix(texture2D(a,vUv).rgb,s*.125,w),1.);}`);
  const mFin = sh({ tC: null, tA: null, tB: null, tH: null, tQ: null, tD: null, ao: 1, bloom: .5, thr: 1, exp: 1, sat: 1, grain: 0, vig: .2, dof: new THREE.Vector2(), al: 0, nf: new THREE.Vector2(), res: new THREE.Vector2(W, H) }, `uniform sampler2D tC,tA,tB,tH,tQ,tD;uniform float ao,bloom,thr,exp,sat,grain,vig,al;uniform vec2 dof,nf,res;
vec3 aces(vec3 c){const mat3 a=mat3(.59719,.07600,.02840,.35458,.90834,.13383,.04823,.01566,.83777),b=mat3(1.60475,-.10208,-.00327,-.53108,1.10813,-.07276,-.07367,-.00605,1.07602);c=a*c;c=(c*(c+.0245786)-.000090537)/(c*(.983729*c+.4329510)+.238081);return clamp(b*c,0.,1.);}
float h(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
void main(){vec3 c=texture2D(tC,vUv).rgb;float z=texture2D(tD,vUv).x*2.-1.;float d=2.*nf.x*nf.y/(nf.y+nf.x-z*(nf.y-nf.x));float A=mix(1.,texture2D(tA,vUv).x,ao);c*=A;
 if(dof.y>0.){float co=clamp(abs(1.-dof.x/max(d,1e-3))*dof.y,0.,1.);co=smoothstep(.12,1.,co);vec3 b1=texture2D(tH,vUv).rgb,b2=texture2D(tQ,vUv).rgb;c=mix(c,mix(b1,b2,smoothstep(.35,1.,co)),smoothstep(0.,.35,co));}
 vec3 b=texture2D(tB,vUv).rgb;c+=max(b-thr*.55,0.)*bloom+b*bloom*.045;c*=exp;c=aces(c);float l=dot(c,vec3(.2126,.7152,.0722));c=mix(vec3(l),c,sat);vec2 q=vUv-.5;c*=1.-vig*smoothstep(.25,.95,length(q*vec2(1.,1.15))*1.35);
 c=mix(c*12.92,1.055*pow(max(c,vec3(1e-5)),vec3(1./2.4))-.055,step(.0031308,c));c+=(h(gl_FragCoord.xy)-.5)*grain;gl_FragColor=vec4(c,mix(1.,texture2D(tC,vUv).a,al));}`);
  const rc = new THREE.PerspectiveCamera(), pl = new THREE.Plane(), v = new THREE.Vector3(), v2 = new THREE.Vector3(), cp = new THREE.Vector4(), qv = new THREE.Vector4(), bias = new THREE.Matrix4().set(.5, 0, 0, .5, 0, .5, 0, .5, 0, 0, .5, .5, 0, 0, 0, 1);
  function reflect(sc, cam, L) { const y = m(L.refl.y); cam.updateMatrixWorld(); const wp = v.setFromMatrixPosition(cam.matrixWorld).clone(); if (wp.y <= y) { G.uReflOn.value = 0; return; }
    const dir = cam.getWorldDirection(v2).clone(), tg = wp.clone().add(dir); wp.y = 2 * y - wp.y; tg.y = 2 * y - tg.y; rc.position.copy(wp); rc.up.set(0, -1, 0); rc.lookAt(tg); rc.projectionMatrix.copy(cam.projectionMatrix); rc.near = cam.near; rc.far = cam.far; rc.updateMatrixWorld();
    G.uReflM.value.copy(bias).multiply(rc.projectionMatrix).multiply(rc.matrixWorldInverse);
    // bidang potong miring (Lengyel)
    pl.set(new THREE.Vector3(0, 1, 0), -y - m(.004)); pl.applyMatrix4(rc.matrixWorldInverse); cp.set(pl.normal.x, pl.normal.y, pl.normal.z, pl.constant); const p = rc.projectionMatrix; qv.x = (Math.sign(cp.x) + p.elements[8]) / p.elements[0]; qv.y = (Math.sign(cp.y) + p.elements[9]) / p.elements[5]; qv.z = -1; qv.w = (1 + p.elements[10]) / p.elements[14]; cp.multiplyScalar(2 / cp.dot(qv)); p.elements[2] = cp.x; p.elements[6] = cp.y; p.elements[10] = cp.z + 1; p.elements[14] = cp.w; rc.projectionMatrixInverse.copy(p).invert();
    const hid = []; (L.refl.hide || []).forEach(o => { if (o.visible) { o.visible = false; hid.push(o); } }); G.uReflOn.value = 0; G.uRefl.value = null; const sv = R.shadowMap.autoUpdate; R.setRenderTarget(refl); R.setClearColor(0x000000, 1); R.clear(); R.render(sc, rc); R.shadowMap.autoUpdate = sv; hid.forEach(o => o.visible = true); G.uRefl.value = refl.texture; G.uReflOn.value = 1; }
  function frame(sc, cam, o = {}) { const L = Object.assign({}, sc.userData.real, o); cam.updateMatrixWorld(); if (window.__cekSaja) { sc.updateMatrixWorld(); return; } const tm = R.toneMapping; R.toneMapping = THREE.NoToneMapping;
    const sd = new THREE.Vector3(...L.sun).normalize(); G.uSunV.value.copy(sd).transformDirection(cam.matrixWorldInverse); G.uSunC.value.set(L.sunCol).multiplyScalar(L.sunI); G.uSkyC.value.set(L.sky).multiplyScalar(L.envI);
    const F = L.fog; G.uFogD.value = F ? F.d : 0; if (F) { G.uFogC.value.set(F.col).multiplyScalar(F.i ?? 1); G.uFogS.value.set(F.sun).multiplyScalar(F.si ?? 1.4); G.uFogH.value = F.h || 30; }
    if (L.refl) { const sv = G.uSunV.value.clone(); reflect(sc, cam, L); G.uSunV.value.copy(sv); } else G.uReflOn.value = 0;
    R.setRenderTarget(main); R.setClearColor(0x000000, L.alpha ? 0 : 1); R.clear(); R.shadowMap.autoUpdate = !G.uReflOn.value; R.render(sc, cam); R.shadowMap.autoUpdate = true;
    const nf = [cam.near, cam.far]; mAO.uniforms.tD.value = main.depthTexture; mAO.uniforms.iP.value.copy(cam.projectionMatrixInverse); mAO.uniforms.P.value.copy(cam.projectionMatrix); mAO.uniforms.rad.value = m(L.aoR); run(mAO, aoA);
    mBl.uniforms.t.value = aoA.texture; mBl.uniforms.tD.value = main.depthTexture; mBl.uniforms.nf.value.set(...nf); run(mBl, aoB);
    let src = main; bl.forEach((t, i) => { mDn.uniforms.t.value = src.texture; mDn.uniforms.px.value.set(1 / src.width, 1 / src.height); run(mDn, t); src = t; });
    for (let i = 3; i >= 0; i--) { mUp.uniforms.t.value = src.texture; mUp.uniforms.a.value = bl[i].texture; mUp.uniforms.px.value.set(1.2 / src.width, 1.2 / src.height); mUp.uniforms.w.value = .62; run(mUp, up[i]); src = up[i]; }
    const u = mFin.uniforms; u.tC.value = main.texture; u.tA.value = aoB.texture; u.tB.value = up[0].texture; u.tH.value = bl[0].texture; u.tQ.value = bl[1].texture; u.tD.value = main.depthTexture; u.ao.value = L.ao; u.bloom.value = L.bloom; u.thr.value = L.thr; u.exp.value = L.exp; u.sat.value = L.sat; u.grain.value = L.grain; u.vig.value = L.vig; u.nf.value.set(...nf); u.dof.value.set(m(L.focus || 2), L.dof); u.al.value = L.alpha ? 1 : 0; run(mFin, null); R.toneMapping = tm; }
  return { mat, patch, realize, env, look, frame, G, KIND, NOISE, main };
}
