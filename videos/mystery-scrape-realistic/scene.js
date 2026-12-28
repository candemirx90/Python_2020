import * as T from 'three';
import {loadMan} from './man.js';
import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {FBXLoader} from 'three/addons/loaders/FBXLoader.js';
import {DecalGeometry} from 'three/addons/geometries/DecalGeometry.js';
const FX=Object.assign({wet:0,haze:0,refl:1,far:.12},window.FX_||{},Object.fromEntries([...new URLSearchParams(location.search)].filter(([k])=>['wet','haze','refl','far'].includes(k)).map(([k,v])=>[k,+v])));
const J=async f=>(await fetch(f)).json();
const {ev,caps}=await J('ev.json'),PATH=await J('path.json');
const Q=new URLSearchParams(location.search),SS=+(Q.get('ss')||1),W=1080,H=1920;
const R=new T.WebGLRenderer({antialias:false,preserveDrawingBuffer:true});R.setSize(W*SS,H*SS,false);R.setPixelRatio(1);document.body.append(R.domElement);
R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;R.toneMapping=T.NoToneMapping;
const S=new T.Scene(),cam=new T.PerspectiveCamera(50,W/H,+(Q.get('near')||.2),900);
S.fog=new T.FogExp2('#b9cbd8',.0045);
let ID=1;const nid=()=>(ID=(ID*73+31)%1021)/1021+.0004;
// ---------- materials: photographic surfaces, lit by the sun and a real sky
const RU={uWet:{value:FX.wet},uRef:{value:null},uRM:{value:new T.Matrix4()},uPassR:{value:0}};
const mats=[],NOISE=`float h2(vec2 p){p=fract(p*vec2(.1031,.1030));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x);}
 float n2(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y);}
 float fb(vec2 p){return n2(p)*.55+n2(p*2.3+7.)*.3+n2(p*5.1+3.)*.15;}`;
const VORO=`float crk(vec2 p){vec2 n=floor(p),f=fract(p),mr=vec2(0.);float md=8.;for(int j=-1;j<=1;j++)for(int i=-1;i<=1;i++){vec2 g=vec2(i,j),o=vec2(h2(n+g),h2(n+g+17.3)),q=g+o-f;float d=dot(q,q);if(d<md){md=d;mr=q;}}
 md=8.;for(int j=-2;j<=2;j++)for(int i=-2;i<=2;i++){vec2 g=vec2(i,j),o=vec2(h2(n+g),h2(n+g+17.3)),q=g+o-f;if(dot(mr-q,mr-q)>1e-5)md=min(md,dot(.5*(mr+q),normalize(q-mr)));}return md;}`;
const ROADF=`{vec2 p=vWp.xz;vec2 w=p+vec2(fb(p*1.3),fb(p*1.3+9.))*.9;float ck=crk(w*.62),m=smoothstep(.50,.66,fb(p*.33+21.));float c=(1.-smoothstep(.004,.016,ck))*m;
 float st=smoothstep(.58,.80,fb(p*.8+40.));diffuseColor.rgb*=1.-.55*c-.20*st;
 float g=fb(p*.42+3.)*.72+fb(p*2.1+12.)*.28;gWet=uWet>.0?smoothstep(1.-uWet,1.-uWet+.13,g+.12*c):0.;diffuseColor.rgb*=1.-.5*gWet;}`;
const ROADR=`outgoingLight=mix(outgoingLight,min(outgoingLight,vec3(.10)),gWet);
 if(uPassR>.5&&gWet>.01){vec4 q=uRM*vec4(vWp,1.);vec2 u=q.xy/q.w+(fb(vWp.xz*9.)-.5)*vec2(.006,.012);vec3 rf=vec3(0.);for(int i=-2;i<=2;i++)rf+=texture2D(uRef,u+vec2(0.,float(i)*.0022)).rgb;rf*=.2;
  float cs=clamp(dot(normalize(cameraPosition-vWp),vec3(0.,1.,0.)),0.,1.),fr=.045+.955*pow(1.-cs,4.);outgoingLight=mix(outgoingLight,rf,clamp(fr*1.25,0.,.85)*gWet);}`;
// adds: painted-graphic parts (kind 8), worn road paint (10), wheel highlight, repainting, large-scale variation
function patch(m,o={}){const u=m.userData.u={uId:{value:0},uFlat:{value:0},uTint:{value:new T.Color(1,1,1)},uGlow:o.glow||{value:new T.Color(0,0,0)},uPaint:{value:new T.Vector4(...(o.paint||[0,0,0]),o.paint?1:0)},uPl:{value:o.pl||.1},uMac:{value:o.macro||0},uTy:{value:o.tyre||0},uRoad:{value:o.road||0},...o.road?RU:{}};
 m.onBeforeCompile=s=>{Object.assign(s.uniforms,u);
  s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nattribute float aK;varying float vK;varying vec3 vO;varying vec3 vWp;').replace('#include <project_vertex>','#include <project_vertex>\nvK=aK;vO=position;vWp=(modelMatrix*vec4(transformed,1.)).xyz;');
  s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying float vK;varying vec3 vO;varying vec3 vWp;uniform vec3 uGlow;uniform vec4 uPaint;uniform float uPl,uMac,uTy,uRoad;float gWet=0.;'+(o.road?'uniform float uWet,uPassR;uniform sampler2D uRef;uniform mat4 uRM;':'')+NOISE+VORO)
  .replace('#include <color_fragment>',`#include <color_fragment>
   if(vK>9.5&&vK<10.5){float w=fb(vWp.xz*7.)*.6+fb(vWp.xz*31.)*.4;if(w>.69)discard;diffuseColor.rgb*=.8+.3*w;}
   if(uPaint.a>0.){float l=dot(diffuseColor.rgb,vec3(.3,.6,.1))/uPl;diffuseColor.rgb=uPaint.rgb*clamp(.35+.65*l,.25,1.25);}
   if(uTy>0.&&length(vO.xy)>uTy)diffuseColor.rgb=vec3(.011);
   if(uMac>0.){float mm=fb(vWp.xz*.23+vWp.y*.3);diffuseColor.rgb*=1.+uMac*(mm-.5)*2.;}`+(o.road?ROADF:''))
  .replace('#include <metalnessmap_fragment>','#include <metalnessmap_fragment>\nroughnessFactor=mix(roughnessFactor,.10,gWet);if(uTy>0.&&length(vO.xy)>uTy){metalnessFactor=0.;roughnessFactor=.92;}').replace('#include <emissivemap_fragment>','#include <emissivemap_fragment>\nif(uTy>0.&&length(vO.xy)>uTy)totalEmissiveRadiance=vec3(0.);').replace('#include <normal_fragment_maps>','vec3 nKeep=normal;\n#include <normal_fragment_maps>\nif(gWet>0.)normal=normalize(mix(normal,nKeep,gWet*.93));\nif(uTy>0.&&length(vO.xy)>uTy)normal=nKeep;').replace('#include <opaque_fragment>',`if(vK>7.5&&vK<8.5)outgoingLight=diffuseColor.rgb*.95;
`+(o.road?ROADR:'')+`
   float gm=max(uGlow.r,max(uGlow.g,uGlow.b));if(gm>.001)outgoingLight=mix(outgoingLight,uGlow/gm*(.30+1.2*dot(outgoingLight,vec3(.33))),clamp(gm*1.9,0.,.8));
   #include <opaque_fragment>`)};
 m.customProgramCacheKey=()=>'p10'+(o.road?'r':'');mats.push(m);return m}
function mat(o={}){return patch(new (o.matte?T.MeshPhysicalMaterial:T.MeshStandardMaterial)({...o.matte?{specularIntensity:o.matte}:{},vertexColors:!o.map,side:T.DoubleSide,roughness:o.rough??.78,metalness:o.metal??0,...o.map?{map:o.map}:{}}),o)}
const TL=new T.TextureLoader(),tx=async(f,srgb,rep=1)=>{const t=await TL.loadAsync('t/'+f+'.jpg');t.wrapS=t.wrapT=T.RepeatWrapping;if(srgb)t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return t};
const surf=async(n,o={})=>{const[b,m,r]=await Promise.all([tx(n+'_b',1),o.noN?null:tx(n+'_n'),o.noR?null:tx(n+'_r')]);return patch(new T.MeshStandardMaterial({map:b,normalMap:m,roughnessMap:r,roughness:o.rough??1,metalness:0,color:new T.Color(o.tint||'#fff'),normalScale:new T.Vector2(o.ns||1,o.ns||1)}),{macro:o.macro??.12,road:o.road})};
const [ROAD,PAVE,WALL,KERB_,COPE,GRASS]=await Promise.all([surf('road',{tint:'#fff1e2',macro:.2,road:1}),surf('pave',{tint:'#d9d3c8',macro:.14}),surf('wall',{tint:'#c9c9c9'}),surf('kerb',{noR:1,rough:.85,tint:'#c9c5be'}),surf('kerb',{noR:1,rough:.85,tint:'#a9a7a2'}),surf('grass',{noN:1,noR:1,rough:.95,tint:'#d8e0b8',macro:.25})]);
const col=h=>new T.Color(h);
const CW=new T.Group();S.add(CW);// everything that belongs to the corner with the gatepost
class B{constructor(){this.g=[]}
 add(g,c,k=0,id){g=g.index?g.toNonIndexed():g;for(const n of Object.keys(g.attributes))if(!['position','normal'].includes(n))g.deleteAttribute(n);
  const n=g.attributes.position.count,C=col(c),a=new Float32Array(n*3),K=new Float32Array(n).fill(k),I=new Float32Array(n).fill(id??nid());
  for(let i=0;i<n;i++)a.set([C.r,C.g,C.b],i*3);
  g.setAttribute('color',new T.BufferAttribute(a,3));g.setAttribute('aK',new T.BufferAttribute(K,1));g.setAttribute('aI',new T.BufferAttribute(I,1));this.g.push(g);return this}
 box(x,y,z,w,h,d,c,k,id,ry=0,rx=0,rz=0){const g=new T.BoxGeometry(w,h,d);if(rx)g.rotateX(rx);if(rz)g.rotateZ(rz);if(ry)g.rotateY(ry);g.translate(x,y,z);return this.add(g,c,k,id)}
 cyl(x,y,z,r1,r2,h,c,ax='y',k=0,seg=16,id){const g=new T.CylinderGeometry(r1,r2,h,seg);if(ax=='z')g.rotateX(Math.PI/2);if(ax=='x')g.rotateZ(Math.PI/2);g.translate(x,y,z);return this.add(g,c,k,id)}
 sph(x,y,z,r,c,k=0,sx=1,sy=1,sz=1,seg=14,id){const g=new T.SphereGeometry(r,seg,Math.round(seg*.7));g.scale(sx,sy,sz);g.computeVertexNormals();g.translate(x,y,z);return this.add(g,c,k,id)}
 poly(pts,c,k=0,id){// flat fan of 3D points
  const v=[];for(let i=1;i<pts.length-1;i++)v.push(...pts[0],...pts[i],...pts[i+1]);const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(v,3));g.computeVertexNormals();return this.add(g,c,k,id)}
 mesh(o){const m=new T.Mesh(mergeGeometries(this.g),mat(o));m.castShadow=m.receiveShadow=true;return m}}
function sign(txt,w,h,bg,fg,fs=.62){const c=document.createElement('canvas');c.width=1024;c.height=Math.round(1024*h/w);const x=c.getContext('2d');x.fillStyle=bg;x.fillRect(0,0,c.width,c.height);x.strokeStyle=fg;x.lineWidth=10;x.strokeRect(16,16,c.width-32,c.height-32);x.fillStyle=fg;x.textAlign='center';x.textBaseline='middle';let s=c.height*fs;do{x.font=`700 ${s}px Poppins`;s*=.95}while(x.measureText(txt).width>c.width*.88);x.fillText(txt,c.width/2,c.height*.54);
 const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=4;const g=new T.PlaneGeometry(w,h),n=g.attributes.position.count;g.setAttribute('aK',new T.BufferAttribute(new Float32Array(n).fill(9),1));g.setAttribute('aI',new T.BufferAttribute(new Float32Array(n).fill(nid()),1));return new T.Mesh(g,mat({map:t,rough:.6}))}
let seed=5;const rnd=()=>{seed=(seed*16807)%2147483647;return seed/2147483647};
// ---------- world: x east, z = -north
const INK='#23262e';
// photographic surfaces mapped by position in metres
class TX{constructor(m,s){this.m=m;this.s=s;this.g=[]}
 add(g){g=g.index?g.toNonIndexed():g;g.computeVertexNormals();const p=g.attributes.position,n=g.attributes.normal,u=new Float32Array(p.count*2);for(let i=0;i<p.count;i++){const a=Math.abs(n.getX(i)),b=Math.abs(n.getY(i)),c=Math.abs(n.getZ(i)),x=p.getX(i),y=p.getY(i),z=p.getZ(i);u[i*2]=(b>a&&b>c?x:a>c?z:x)/this.s;u[i*2+1]=(b>a&&b>c?-z:y)/this.s}g.setAttribute('uv',new T.BufferAttribute(u,2));for(const k of Object.keys(g.attributes))if(!['position','normal','uv'].includes(k))g.deleteAttribute(k);this.g.push(g);return this}
 box(x,y,z,w,h,d){return this.add(new T.BoxGeometry(w,h,d).translate(x,y,z))}
 mesh(to=CW){const m=new T.Mesh(mergeGeometries(this.g),this.m);m.castShadow=m.receiveShadow=true;to.add(m);return m}}
const road=new TX(ROAD,3.6),pave=new TX(PAVE,1.95),kerb=new TX(KERB_,1.7),E=new B();
road.box(.35,-.05,11.7,4.1,.1,38.6).box(16.65,-.05,-5.0,36.7,.1,5.2).box(.35,-.052,-5,4.1,.1,5.4);
{const bx=PATH.bol[0]-.28,by=PATH.bol[1]+.28,r=.85;
 const shp=(o,ex)=>{const s=new T.Shape();s.moveTo(bx+o,-30);s.lineTo(bx+o,by-o-r);s.absarc(bx+o+r,by-o-r,r,Math.PI,Math.PI/2,true);s.lineTo(35,by-o);s.lineTo(35,-30);const g=new T.ExtrudeGeometry(s,{depth:ex,bevelEnabled:false,curveSegments:14});g.rotateX(-Math.PI/2);return g};
 kerb.add(shp(0,.12));pave.add(shp(.16,.135))}
pave.box(-3.4,.06,11.7,3.4,.12,38.6).box(14.9,.06,-9.2,40,.12,3.2);
for(let i=0;i<42;i++)kerb.box(-1.78,.062,-7.6+(i+.5)*.92,.18,.13,.908);for(let i=0;i<40;i++)kerb.box(-1.87+(i+.5)*.92,.062,-7.68,.908,.13,.18);
const YL='#d9a520';for(const o of[.12,.26]){E.box(-1.69+o,.004,11,.07,.012,37,YL,10);E.box(-1.69+o,.004,-3.6+o,.07,.012,7.8,YL,10);E.box(17,.004,-7.59+o,37.4-o,.012,.07,YL,10)}
for(let i=0;i<9;i++)E.box(5+i*2.4,.004,-5.1,1.2,.01,.1,'#d9dad6',10);
road.mesh();pave.mesh();kerb.mesh();new TX(GRASS,2.2).box(-20,-.3,-20,160,.2,160).mesh();
// models
const gloss=P=>({name:'KHR_materials_pbrSpecularGlossiness',getMaterialType:i=>P.json.materials[i].extensions?.KHR_materials_pbrSpecularGlossiness?T.MeshStandardMaterial:null,extendMaterialParams:async(i,q)=>{const e=P.json.materials[i].extensions?.KHR_materials_pbrSpecularGlossiness;if(!e)return;q.metalness=0;q.roughness=.85;if(e.diffuseFactor)q.color=new T.Color().setRGB(...e.diffuseFactor.slice(0,3));if(e.diffuseTexture)await P.assignTexture(q,'map',e.diffuseTexture,T.SRGBColorSpace)}});
const GL=new GLTFLoader();GL.register(gloss);const glb=async i=>{const g=await GL.loadAsync('a/'+i+'.glb');g.scene.updateMatrixWorld(true);return g};
// a mesh's geometry baked into place; skips anything whose own or parent's name matches `no`
const bake=(m,M)=>{const g=new T.BufferGeometry(),s=m.geometry;for(const[k,n]of[['position',3],['normal',3],['uv',2]]){const a=s.attributes[k],o=new Float32Array(a.count*n);for(let i=0;i<a.count;i++){o[i*n]=a.getX(i);o[i*n+1]=a.getY(i);if(n>2)o[i*n+2]=a.getZ(i)}g.setAttribute(k,new T.BufferAttribute(o,n))}if(s.index)g.setIndex([...s.index.array]);g.applyMatrix4(M.clone().multiply(m.matrixWorld));return g.index?g.toNonIndexed():g};
const named=(n,re)=>{for(;n;n=n.parent)if(re.test(n.name))return true;return false};
window.HTEX={brickR:['h/brick_red',1.4,{tint:'#f0dcd2'}],brickD:['h/brick_dark',1.0,{tint:'#ffeee4'}],brickB:['h/brick_brown',1.5,{tint:'#fff0e2'}],stoneO:['h/stone_old',2.0,{tint:'#fff4e2'}],stoneR:['h/stone_rubble',2.5,{tint:'#f3ebdc'}],stoneB:['h/stone_blocks',2.0,{tint:'#fff3e0'}],
 plCream:['h/plast',1.8,{tint:'#e6d6b2'}],plSage:['h/plast',1.8,{tint:'#a9b79c'}],plBlue:['h/plast',1.8,{tint:'#a3b9c6'}],plRose:['h/plast',1.8,{tint:'#d2a08c'}],plOchre:['h/plast',1.8,{tint:'#d6b06a'}],plWhite:['h/plast',1.8,{tint:'#e4e0d6'}],
 trimS:['kerb',1.7,{noR:1,rough:.85,tint:'#fffaf0'}],trimW:['h/plast',1.8,{tint:'#ece9e2',ns:.4}],step:['kerb',1.7,{noR:1,rough:.85,tint:'#c9c5be'}],
 slate:['h/roof_slate',1.5,{tint:'#c6c9d0'}],clay:['h/roof_clay',2.6,{tint:'#f2dfd2'}],
 white:['h/paint',1,{tint:'#ebe8df',ns:.3}],pGreen:['h/paint',1,{tint:'#1f4a33',ns:.5}],pBlue:['h/paint',1,{tint:'#20405e',ns:.5}],pRed:['h/paint',1,{tint:'#7c1f1d',ns:.5}],pBlack:['h/paint',1,{tint:'#1c1e21',ns:.5}],pGrey:['h/paint',1,{tint:'#7f959f',ns:.5}],pSage:['h/paint',1,{tint:'#5f7a66',ns:.5}],wood:['h/wood_shop',2,{tint:'#a98a72'}]};
// ---------- houses: every one is built here from boxes and outlines; the surfaces are CC0 photographs (see tex/records.json)
const HM={},HSTYLE=new URLSearchParams(location.search).get('hs')||window.HS_||'1';
const WIN_T=(()=>{ // what is seen through the panes: dark rooms, curtains, blinds, a plant. Drawn here
 const c=document.createElement('canvas');c.width=2048;c.height=1024;const x=c.getContext('2d');let s=77;const r=()=>(s=(s*16807)%2147483647)/2147483647;
 for(let i=0;i<8;i++){const X=i%4*512,Y=(i>>2)*512;x.save();x.beginPath();x.rect(X,Y,512,512);x.clip();x.translate(X,Y);
  const g=x.createLinearGradient(0,0,0,512);g.addColorStop(0,'#0c0e11');g.addColorStop(.6,'#1b1a19');g.addColorStop(1,'#262019');x.fillStyle=g;x.fillRect(0,0,512,512);
  x.fillStyle='rgba(120,96,66,.20)';x.fillRect(300,150,120,190);x.fillStyle='rgba(150,130,100,.16)';x.fillRect(90,210,130,90);x.fillStyle='rgba(8,8,8,.6)';x.fillRect(60,380,390,132);
  const cur=(x0,x1,col,a,pin)=>{const n=Math.abs(x1-x0)/13|0;for(let k=0;k<n;k++){const u=k/n,w=(x1-x0)/n,l=.55+.45*Math.sin(k*1.9+r()*.9);x.globalAlpha=a;x.fillStyle=`rgb(${col.map(v=>v*l|0)})`;x.beginPath();x.moveTo(x0+u*(x1-x0),0);x.lineTo(x0+u*(x1-x0)+w*1.15,0);if(pin){const q=x0+(u*.45)*(x1-x0);x.quadraticCurveTo(x0+(u+.05)*(x1-x0),260,q+w*.6,340);x.lineTo(q,340);x.quadraticCurveTo(x0+u*(x1-x0),260,x0+u*(x1-x0),0);x.fill();x.beginPath();x.rect(q,335,w*.8,180)}else x.rect(x0+u*(x1-x0),0,w*1.15,512);x.fill()}x.globalAlpha=1};
  if(i==0){cur(0,120,[214,206,190],.95);cur(512,392,[214,206,190],.95)}
  if(i==1){cur(0,230,[222,218,208],.95,1);cur(512,282,[222,218,208],.95,1)}
  if(i==2)cur(0,512,[205,203,196],.62);
  if(i==3){x.fillStyle='#cfc6b2';x.fillRect(0,0,512,215);x.fillStyle='rgba(0,0,0,.25)';x.fillRect(0,207,512,8);cur(0,60,[140,120,96],.9);cur(512,452,[140,120,96],.9)}
  if(i==4){cur(0,95,[112,58,48],.95);cur(512,417,[112,58,48],.95);x.fillStyle='rgba(255,196,110,.5)';x.beginPath();x.moveTo(330,250);x.lineTo(390,250);x.lineTo(410,320);x.lineTo(310,320);x.fill()}
  if(i==5){for(let k=0;k<26;k++){x.fillStyle=k%2?'#b9b7ae':'#8f8d86';x.fillRect(0,k*11,512,9)}}
  if(i==6){cur(0,80,[190,190,186],.9);cur(512,432,[190,190,186],.9);x.fillStyle='#8a4b32';x.fillRect(214,430,84,82);for(let k=0;k<60;k++){x.fillStyle=['#2f4a26','#3f6132','#24391f'][k%3];x.beginPath();x.ellipse(256+(r()-.5)*170,370+(r()-.5)*150,26,9,r()*3,0,7);x.fill()}}
  if(i==7){ // the shop: lit shelves with loaves
   const g=x.createLinearGradient(0,0,0,512);g.addColorStop(0,'#7a5a34');g.addColorStop(1,'#3a2716');x.fillStyle=g;x.fillRect(0,0,512,512);for(let k=0;k<4;k++){const y=120+k*118;x.fillStyle='#2b1a0e';x.fillRect(0,y,512,12);x.fillStyle='rgba(255,214,140,.22)';x.fillRect(0,y-96,512,20);for(let j=0;j<11;j++){const X=24+j*47+r()*8,h=16+r()*13;const q=x.createRadialGradient(X-5,y-h-6,2,X,y-h,30);q.addColorStop(0,'#eab873');q.addColorStop(.6,'#b8742f');q.addColorStop(1,'#6d3d17');x.fillStyle=q;x.beginPath();x.ellipse(X,y-h*.9,22,h,0,0,7);x.fill();x.strokeStyle='rgba(250,225,170,.55)';x.lineWidth=2;for(let m=-1;m<2;m++){x.beginPath();x.moveTo(X+m*11-4,y-h*1.4);x.lineTo(X+m*11+4,y-h*.7);x.stroke()}}}}
  x.restore()}
 const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return t})();
const hs_=async(n,o)=>surf(n,o);
const HMt={};const HT={ // name: file, metres across the picture, options
 ...window.HTEX};
for(const k in HT){const[f,s,o]=HT[k];HMt[k]={m:await surf(f,o),s}}
const flat=(k,c,rough,metal=0)=>HMt[k]={m:patch(new T.MeshStandardMaterial({color:c,roughness:rough,metalness:metal}),{macro:.04}),s:1};
flat('glass','#fff',.06);HMt.glass.m.map=WIN_T;{const c=document.createElement('canvas');c.width=2048;c.height=1024;const x=c.getContext('2d');x.fillStyle='#000';x.fillRect(0,0,2048,1024);x.drawImage(WIN_T.image,1536,512,512,512,1536,512,512,512);x.globalAlpha=.55;x.drawImage(WIN_T.image,0,512,512,512,0,512,512,512);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;HMt.glass.m.emissiveMap=t;HMt.glass.m.emissive=new T.Color('#ffe0b8');HMt.glass.m.emissiveIntensity=.7}HMt.glass.m.envMapIntensity=1.25;flat('iron','#17191b',.5,.4);flat('brass','#b08a3a',.3,.8);flat('zinc','#7d8488',.45,.6);flat('pot','#9a5a3c',.9);
class HB{constructor(){this.p={}}
 put(k,g,M,keep){g=g.index?g.toNonIndexed():g;const s=HMt[k].s,p=g.attributes.position;if(!keep){g.computeVertexNormals();const n=g.attributes.normal,u=new Float32Array(p.count*2);for(let i=0;i<p.count;i+=3){let a=0,b=0,c=0;for(let j=0;j<3;j++){a+=Math.abs(n.getX(i+j));b+=Math.abs(n.getY(i+j));c+=Math.abs(n.getZ(i+j))}for(let j=i;j<i+3;j++){const x=p.getX(j),y=p.getY(j),z=p.getZ(j);u[j*2]=(b>a&&b>=c?x:a>c?z:x)/s+this.ox;u[j*2+1]=(b>a&&b>=c?-z:y)/s}}g.setAttribute('uv',new T.BufferAttribute(u,2))}
  for(const q of Object.keys(g.attributes))if(!['position','normal','uv'].includes(q))g.deleteAttribute(q);if(M)g.applyMatrix4(M);(this.p[k]??=[]).push(g);return this}
 ox=0;
 box(k,x,y,z,w,h,d){return this.put(k,new T.BoxGeometry(w,h,d).translate(x,y,z))}
 cyl(k,x,y,z,r,h,ax='y',n=10){const g=new T.CylinderGeometry(r,r,h,n);if(ax=='x')g.rotateZ(Math.PI/2);if(ax=='z')g.rotateX(Math.PI/2);return this.put(k,g.translate(x,y,z))}
 end(w){return{w,L:Object.entries(this.p).map(([k,g])=>[mergeGeometries(g),HMt[k].m])}}}
const gate=(x0,x1,y0,y1,r)=>{const s=new T.Path();s.moveTo(x0,y0);s.lineTo(x1,y0);s.lineTo(x1,y1-r);if(r)s.quadraticCurveTo((x0+x1)/2,y1+r,x0,y1-r);else s.lineTo(x0,y1);s.lineTo(x0,y0);return s};
function house(k,o){const b=new HB(),w=o.w,X=w/2,TH=.32,D=8.5,Fh=o.fl,H=Fh.reduce((a,c)=>a+c,0);let sd=[...k].reduce((a,c)=>a*31+c.charCodeAt(0)|0,7);sd=Math.abs(sd)%2147483000+1;const r=()=>(sd=(sd*16807)%2147483647)/2147483647;b.ox=r();
 const W=o.wall,Tm=o.trim,Fr=o.frame||'white',S_=new T.Shape();S_.moveTo(-X,0);S_.lineTo(X,0);S_.lineTo(X,H);S_.lineTo(-X,H);const ops=[];
 const pane=(x,y,z,a,h,c)=>{const g=new T.PlaneGeometry(a,h),u=g.attributes.uv,f=r()<.5;for(let i=0;i<4;i++){const U=f?1-u.getX(i):u.getX(i);u.setXY(i,(c%4+.01+.98*U)/4,(1-(c>>2)+.01+.98*u.getY(i))/2)}g.translate(x,y,z);b.put('glass',g,null,1)};
 const win=(x,y,a,h,q={})=>{const z=-.15,x0=x-a/2,x1=x+a/2,rr=q.arch||0;S_.holes.push(gate(x0,x1,y,y+h,rr));
  pane(x,y+h/2,z-.035,a,h,q.c??[0,1,2,3,4,0,1,6,5,2][r()*10|0]);
  const f=.065;for(const s of[-1,1])b.box(Fr,x+s*(a/2-f/2),y+h/2,z,f,h,.08);b.box(Fr,x,y+f/2,z,a,f,.08).box(Fr,x,y+h-f/2-(rr?rr*.35:0),z,a,f+rr*.9,.08);
  if(q.sash){b.box(Fr,x,y+h*.52,z+.015,a,.06,.08);for(let i=1;i<(q.nx||2);i++)b.box(Fr,x0+a*i/(q.nx||2),y+h/2,z,.028,h,.05);for(const v of[.26,.77])b.box(Fr,x,y+h*v,z,a,.026,.045)}
  else{b.box(Fr,x,y+h*.36,z,.09,h*.72,.09).box(Fr,x,y+h*.72,z+.01,a,.085,.1);for(const s of[-1,1]){b.box(Fr,x+s*a/4,y+h*.36,z,a/2,.028,.05)}b.box(Fr,x,y+h*.86,z,.05,h*.28,.06)}
  b.box(Tm,x,y-.05,.03,a+.26,.12,.42);
  if(o.sur){const j=o.sur;for(const s of[-1,1]){if(o.quoin){let n=Math.round(h/.32),e=h/n;for(let i=0;i<n;i++)b.box(Tm,x+s*(a/2+(i%2?.16:.11)),y+(i+.5)*e,.0,i%2?.32:.22,e-.008,.06)}else b.box(Tm,x+s*(a/2+j/2),y+h/2,-.0,j,h,.07)}}
  if(rr){const g=new T.Shape(),t=.24;g.moveTo(x0-.02,y+h-rr);g.quadraticCurveTo(x,y+h+rr,x1+.02,y+h-rr);g.lineTo(x1+.1,y+h-rr+t);g.quadraticCurveTo(x,y+h+rr+t,x0-.1,y+h-rr+t);b.put(o.arc||Tm,new T.ExtrudeGeometry(g,{depth:.06,bevelEnabled:false,curveSegments:9}).translate(0,-.008,-.03))}
  else{b.box(Tm,x,y+h+.116,.005,a+(o.sur?o.sur*2:.3),.248,.08);if(o.hood)b.box(Tm,x,y+h+.285,.07,a+.5,.09,.2).box(Tm,x,y+h+.215,.045,a+.4,.06,.13)}
  if(rr||o.hood)b.box(Tm,x,y+h+(rr?rr*.12:0)+.12,.05,.17,.3,.09);
  if(q.shut)for(const s of[-1,1]){const cx=x+s*(a/2+a*.25+.05),sw=a*.5;b.box(q.shut,cx-s*0-sw/2+.03,y+h/2,.055,.06,h,.045).box(q.shut,cx+sw/2-.03,y+h/2,.055,.06,h,.045);for(const v of[0,.5,1])b.box(q.shut,cx,y+.035+(h-.07)*v,.055,sw,.07,.045);const n=Math.round(h/.075);for(let i=0;i<n;i++)b.put(q.shut,new T.BoxGeometry(sw-.1,.062,.012).rotateX(.6).translate(cx,y+(i+.5)*h/n,.05));for(const v of[.15,.85])b.box('iron',cx-s*sw*.3,y+h*v,.08,sw*.45,.03,.012)}
  if(q.rail){const n=Math.round(a/.11),yy=y+.02;for(let i=0;i<=n;i++)b.box('iron',x0+a*i/n,yy+.38,.12,.016,.72,.016);b.box('iron',x,yy+.75,.12,a+.1,.03,.035).box('iron',x,yy+.06,.12,a+.06,.022,.022);for(const s of[-1,1])b.box('iron',x+s*a/2,yy+.75,.05,.02,.02,.16)}
  if(q.box){b.box(q.box,x,y+.1,.13,a*.92,.18,.2);const cl=r()<.5?'bloomA':'bloomB';for(let i=0;i<34;i++){const g=new T.IcosahedronGeometry(.045+.05*r(),0);g.translate(x+(r()-.5)*a*.9,y+.2+.12*r(),.13+(r()-.5)*.2);b.put(i%3?'leaf':cl,g)}}};
 const door=(x,q)=>{const a=1.02,h=2.12,y=.17,z=-.2,tr=q.light??.46,A=h+tr;S_.holes.push(gate(x-a/2,x+a/2,0,y+A,q.arch||0));const P=q.p;b.box(P,x,y+h/2,z,a,h,.05);
  for(const s of[-1,1])for(const[u,v,e]of q.glz?[[.18,.36,0]]:[[.2,.5,0],[.62,.34,1],[1.02,.0,0]].slice(0,2).concat([[.88,.1,1]])){const y0=y+h*u*.98+.0,hh=h*(q.glz?.28:e?(u<.7?.22:.09):.36);const g=new T.ExtrudeGeometry(new T.Shape().moveTo(-.17,-hh/2).lineTo(.17,-hh/2).lineTo(.17,hh/2).lineTo(-.17,hh/2),{depth:.012,bevelEnabled:true,bevelSize:.02,bevelThickness:.014,bevelSegments:2});g.translate(x+s*.235,y0+(q.glz?0:hh*.18),z+.025);b.put(P,g)}
  if(q.glz){pane(x,y+h*.68,z+.03,.72,.98,2);for(const s of[-1,0,1])b.box(P,x+s*.36,y+h*.68,z+.04,s?.05:.025,1.0,.035);for(const s of[-1,-.33,.33,1])b.box(P,x,y+h*.68+s*.49,z+.04,.74,Math.abs(s)==1?.05:.022,.035)}
  b.box(P,x,y+h+.035,z+.02,a,.08,.1);pane(x,y+h+tr/2+.03,z-.01,a,tr,0);b.box(P,x,y+h+tr/2,z+.005,.03,tr,.04);
  for(const s of[-1,1])b.box(P,x+s*(a/2-.025),y+A/2,z+.02,.05,A,.1);b.put('brass',new T.SphereGeometry(.034,10,8).translate(x+.4,y+1.02,z+.085)).box('brass',x,y+1.13,z+.04,.22,.045,.012);
  b.box('step',x,.085,.12,a+.5,.17,.62);
  const s0=o.pil??.2;for(const s of[-1,1])b.box(Tm,x+s*(a/2+s0/2-.004),y+A/2,.01,s0+.008,A+.0,.1).box(Tm,x+s*(a/2+s0/2),.27,.03,s0+.06,.24,.13);b.box(Tm,x,y+A+.126,.02,a+2*s0+.06,.268,.13).box(Tm,x,y+A+.29,.09,a+2*s0+.26,.08,.28)};
 // ground floor
 const n=o.n,bay=w/n,cx=i=>-X+bay*(i+.5);
 if(o.shop){const y1=2.45,a=w-1.1;S_.holes.push(gate(-a/2,a/2,0,y1,0));const P=o.shop,z=-.08;b.box(P,0,.3,z-.03,a,.6,.1);
  const g=1.25;for(const s of[-1,1]){const c=s*(a/4+g/4),ww=a/2-g/2;pane(c,.6+(y1-.6)/2,z-.05,ww,y1-.6,7);for(let i=0;i<=3;i++)b.box(P,s*(g/2)+s*ww*i/3,.6+(y1-.6)/2,z,i%3?.05:.1,y1-.6,.1);b.box(P,c,1.98,z,ww,.05,.08).box(P,c,.63,z+.04,ww,.07,.16);for(let i=0;i<3;i++){const e=new T.ExtrudeGeometry(new T.Shape().moveTo(-ww/6+.12,-.17).lineTo(ww/6-.12,-.17).lineTo(ww/6-.12,.17).lineTo(-ww/6+.12,.17),{depth:.01,bevelEnabled:true,bevelSize:.02,bevelThickness:.015,bevelSegments:2});b.put(P,e.translate(s*g/2+s*ww*(i+.5)/3,.32,z+.02))}}
  b.box(P,0,.32,z-.0,g-.12,.62,.07);pane(0,1.28,z+.02,g-.3,1.2,7);for(const s of[-1,1])b.box(P,s*(g/2-.1),1.15,z+.02,.12,2.1,.09);b.box(P,0,2.0,z+.02,g,.14,.09).box('brass',.42,1.1,z+.1,.03,.32,.03).box('step',0,.05,.12,g+.3,.1,.5);pane(0,2.26,z-.02,g,.34,7);
  for(const s of[-1,1])b.box(P,s*(a/2+.16),1.6,.05,.34,3.2,.16).box(P,s*(a/2+.16),.2,.07,.4,.4,.2).box(P,s*(a/2+.16),3.12,.12,.4,.24,.32);b.box(P,0,2.86,.08,a+.1,.82,.16).box(P,0,3.32,.16,a+.8,.1,.42).box(P,0,3.24,.12,a+.7,.07,.3).box('zinc',0,3.38,.15,a+.8,.02,.42)}
 else for(let i=0;i<n;i++){if(i==o.door)door(cx(i),{p:o.dp,arch:o.arch&&0,glz:o.glz});else win(cx(i),.95,o.gw||o.ww,Fh[0]-1.42-(o.arch?.1:0),{sash:o.sash,nx:o.nx,arch:o.arch,shut:o.gshut&&o.shut,box:o.boxes&&r()<.5?'dark':0})}
 // upper floors
 let y=Fh[0];for(let f=1;f<Fh.length;f++){const h=Math.min(Fh[f]-1.05,f==1?1.85:1.6)*(o.hk||1);for(let i=0;i<n;i++)win(cx(i),y+(o.rail&&f==1?.42:.58),o.ww,h,{sash:o.sash,nx:o.nx,arch:o.arch,shut:o.shut,rail:o.rail&&f==1,box:o.boxes&&!o.rail&&r()<.35?'dark':0});if(o.band&&!(o.shop&&f==1))b.box(Tm,0,y+.06,.02,w-.012,.17,.12);y+=Fh[f]}
 b.put(W,new T.ExtrudeGeometry(S_,{depth:TH,bevelEnabled:false,curveSegments:9}).translate(0,0,-TH));
 // dark box behind the panes
 // plinth in two or more pieces, left and right of the door
 if(!o.shop){const c=cx(o.door),q=.51+(o.pil??.2);for(const[a,e]of[[-X+.006,c-q],[c+q,X-.006]])if(e-a>.05)b.box(o.base||Tm,(a+e)/2,.28,.02,e-a,.56,.1).box(o.base||Tm,(a+e)/2,.575,.01,e-a,.05,.07)}
 if(o.corner){let N=Math.round(H/.34),e=H/N;for(const s of[-1,1])for(let i=0;i<N;i++){const q=i%2?.42:.28;b.box(Tm,s*(X-q/2),(i+.5)*e,-.01,q,e-.008,.06)}}
 // eaves
 const cz=.0;b.box(Tm,0,H-.16,.04,w-.012,.32,.12).box(Tm,0,H+.04,.12,w-.012,.09,.3).box(Tm,0,H+.12,.17,w-.012,.08,.42);if(o.dent)for(let i=0,m=Math.round(w/.26);i<m;i++)b.box(Tm,-X+(i+.5)*w/m,H-.05,.12,.12,.1,.12);
 b.cyl('zinc',0,H+.17,.36,.065,w-.02,'x',10).cyl('zinc',X-.14,H/2+.05,.09,.045,H,'y',8);for(let i=1;i<4;i++)b.box('zinc',X-.14,H*i/4,.05,.13,.035,.1);
 // roof, gable walls, chimneys, dormers
 const rise=o.rise??3,z0=.38,zr=-D/2,ln=Math.hypot(z0-zr,rise),an=Math.atan2(rise,z0-zr);for(const s of[1,-1]){const g=new T.BoxGeometry(w+.02,.07,ln+.02);const M=new T.Matrix4().makeTranslation(0,H+.16+rise/2,(zr+(s>0?z0:-D-z0))/2).multiply(new T.Matrix4().makeRotationX(s*an));b.put(o.roof,g,M)}
 b.cyl('ridge',0,H+.2+rise,zr,.11,w,'x',8);
 for(const s of[-1,1]){const p=new T.Shape();p.moveTo(0,0);p.lineTo(D,0);p.lineTo(D,H+.1);p.lineTo(D/2,H+.1+rise);p.lineTo(0,H+.1);const g=new T.ExtrudeGeometry(p,{depth:.2,bevelEnabled:false});g.rotateY(Math.PI/2);g.translate(s>0?X-.2:-X,0,0);g.translate(0,0,0);b.put(o.side||W,g)}
 b.box(o.side||W,0,H/2,-D+.1,w-.4,H,.2);
 for(const s of o.chim||[1]){const c=s*(X-.5);b.box(o.cb||W,c,H+rise+.1,zr+.1,.62,2.1,1.1).box(Tm,c,H+rise+1.17,zr+.1,.76,.1,1.24);for(const e of[-.3,.1,.5])b.cyl('pot',c,H+rise+1.42,zr+e,.11,.42,'y',10)}
 for(const dx of o.dorm||[]){const zf=-.55,yb=H+.16+rise*(z0-zf)/(z0-zr)-.05,dw=1.15,dh=1.45;b.box('zinc',dx-dw/2,yb+dh/2-.1,zf-.9,.06,dh,1.8).box('zinc',dx+dw/2,yb+dh/2-.1,zf-.9,.06,dh,1.8);pane(dx,yb+dh/2,zf-.02,dw,dh-.1,r()*4|0);for(const s of[-1,1])b.box(Fr,dx+s*(dw/2-.06),yb+dh/2,zf+.02,.14,dh,.1);b.box(Fr,dx,yb+dh/2,zf+.01,.05,dh,.06).box(Fr,dx,yb+dh*.62,zf+.01,dw,.045,.06).box(Fr,dx,yb+dh-.04,zf+.03,dw+.1,.16,.12).box(Tm,dx,yb+.02,zf+.08,dw+.14,.09,.24);const gp=new T.Shape().moveTo(-dw/2-.12,0).lineTo(dw/2+.12,0).lineTo(0,.52);b.put(Fr,new T.ExtrudeGeometry(gp,{depth:.06,bevelEnabled:false}).translate(dx,yb+dh+.03,zf));for(const s of[-1,1]){const L=Math.hypot(dw/2+.2,.6),g=new T.BoxGeometry(L,.05,2.6);b.put(o.roof,g,new T.Matrix4().makeTranslation(dx+s*(dw/4+.08),yb+dh+.32,zf-1.15).multiply(new T.Matrix4().makeRotationZ(-s*Math.atan2(.56,dw/2+.12))))}}
 HM[k]=b.end(w)}
flat('leaf','#3d5f2e',.9);flat('bloomA','#c8324a',.8);flat('bloomB','#e9d8ea',.8);flat('dark','#2a2c2f',.7);flat('ridge','#70706e',.85);
{const G={'9a6bbcb6':{w:9.4,n:4,door:1,fl:[3.3,3.0,2.7],ww:1.0,dorm:[-2.2,2.2]},'c833292d':{w:7,n:3,door:0,fl:[3.2,3.0,2.6],ww:1.02},'813d5deb':{w:8,n:3,shop:1,fl:[3.55,3.0,2.6],ww:1.05,chim:[-1]},'e837c48d':{w:6.2,n:2,door:1,fl:[3.2,2.9],ww:1.1,dorm:[0]},'bfc66126':{w:6.2,n:2,door:0,fl:[3.3,3.0,2.6],ww:1.1,chim:[-1,1]},'65523e6f':{w:12,n:5,door:2,fl:[3.4,3.0,2.6],ww:1.02,dorm:[-3.4,0,3.4],chim:[-1,1]},'592cc589':{w:10,n:4,door:3,fl:[3.2,2.8],ww:1.05,dorm:[-2.5,2.5]},'6b4c99fc':{w:8,n:3,door:1,fl:[3.3,3.1,2.7],ww:1.1,rail:1},'8d8c5341':{w:8,n:3,door:2,fl:[3.2,2.9],ww:1.08,dorm:[-1.7,1.7]},'9304c869':{w:8,n:3,door:0,fl:[3.1,2.8],ww:1.05,dorm:[0]},'b75d4fbb':{w:6.3,n:2,door:1,fl:[3.2,2.9,2.5],ww:1.08}};
 const D_=['pGreen','pBlue','pRed','pBlack'];
 const br=(W,i)=>({wall:W,trim:'trimS',frame:'white',arch:i%2?.13:0,hood:i%2?0:1,sash:1,nx:2,band:1,roof:'slate',dent:i%2,dp:D_[i%4],shop:'pGreen',cb:W,side:W});
 const pl=(W,i)=>({wall:W,trim:'trimW',frame:'white',sur:.13,shut:['pGrey','pSage','pBlue','pGreen'][i%4],gshut:1,boxes:1,band:i%2,roof:'clay',dp:['pBlue','wood','pGreen','pRed'][i%4],shop:'pBlue',cb:'brickR',side:'plWhite',glz:i%2});
 const st=(W,i)=>({wall:W,trim:'trimS',frame:i%2?'white':'pGrey',sur:.15,quoin:1,corner:1,arch:i%3==1?.12:0,shut:i%3==1?0:['pGrey','pSage','wood'][i%3],gshut:0,roof:'slate',dp:['wood','pGrey','pGreen'][i%3],shop:'pBlack',cb:W,side:W,boxes:i%2,glz:i%2});
 const P=['plCream','plBlue','plOchre','plRose','plSage','plWhite'],Q=['stoneO','stoneB','stoneR'],K=['brickR','brickD','brickB'];
 // order in which they stand on the main street, so that neighbours differ
 const O=['bfc66126','9304c869','813d5deb','c833292d','9a6bbcb6','6b4c99fc','592cc589','e837c48d','65523e6f','8d8c5341','b75d4fbb'];
 O.forEach((k,i)=>{let s;if(HSTYLE=='1')s=br(K[i%3],i);else if(HSTYLE=='2')s=pl(P[i%6],i);else if(HSTYLE=='3')s=st(Q[i%3],i);else s=[()=>br(K[i%3],i),()=>pl(P[(i*5+1)%6],i),()=>st(Q[(i>>1)%3],i),()=>br(K[(i+1)%3],i),()=>pl(P[(i+3)%6],i)][i%5]();
  const g={...G[k]};s.shop=g.shop?s.shop:0;if(s.shut&&g.w/g.n<g.ww*2+.22)g.ww=(g.w/g.n-.22)/2;house(k,{...s,...g,shop:s.shop})})}
const place=(k,x,z,ry,to=CW)=>{const g=new T.Group();for(const[a,m]of HM[k].L){const q=new T.Mesh(a,m);q.castShadow=q.receiveShadow=true;g.add(q)}g.position.set(x,.12,z);g.rotation.y=ry;to.add(g);
 if(k=='813d5deb'){const s=sign('BAKERY',6.55,.66,'#1f4a33','#f1e3b6',.66);s.position.set(0,2.86,.2);g.add(s)}return HM[k].w};
{let z=-9.4;for(const k of['bfc66126','9304c869','813d5deb','c833292d','9a6bbcb6','6b4c99fc']){const w=HM[k].w;place(k,-3.3,z+w/2,Math.PI/2);z+=w}
 place('65523e6f',.5,31.2,Math.PI);place('6b4c99fc',10.6,31.2,Math.PI);
 let x=-3.3;for(const k of['592cc589','e837c48d','65523e6f','8d8c5341']){const w=HM[k].w;place(k,x+w/2,-9.4,0);x+=w}}
// street lamps
const LAMP=[],LAMP_H=4.4;
{const g=await glb('4a53d586'),L_=LAMP,M={},bx=new T.Box3().setFromObject(g.scene,true),k=LAMP_H/(bx.max.y-bx.min.y),c=bx.getCenter(new T.Vector3()),F=new T.Matrix4().makeScale(k,k,k).multiply(new T.Matrix4().makeTranslation(-c.x,-bx.min.y,-c.z));
 // iron, glass and bulb: one mesh each
 g.scene.traverse(m=>{if(m.isMesh)(M[m.material.name]??={m:m.material,g:[]}).g.push(bake(m,F))});
 for(const q of Object.values(M)){const m=q.m;if(m.transparent){m.depthWrite=false;m.emissiveIntensity=.12;m.userData.glass=true}L_.push([mergeGeometries(q.g),m.transparent?m:patch(m)])}
 for(const[x,z,r]of[[-2.02,3.6,0],[-2.02,14.9,0],[-2.0,-3.9,0],[6.2,-7.98,1],[14.5,-7.98,1]])for(const[a,m]of L_){const q=new T.Mesh(a,m);q.position.set(x,.1,z);q.rotation.y=r?0:Math.PI/2;q.receiveShadow=true;q.castShadow=!m.userData.glass;CW.add(q)}}
CW.add(E.mesh({rough:.8}));
// sky
let SKY;
{const m=SKY=new T.ShaderMaterial({uniforms:{cl:{value:1}},side:T.BackSide,depthWrite:false,fog:false,vertexShader:'varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying vec3 d;uniform float cl;'+NOISE+`void main(){vec3 v=normalize(d);float h=max(v.y,0.);vec3 k=mix(mix(vec3(.42,.64,.92),vec3(.62,.74,.84),cl),vec3(.13,.32,.66),pow(h,.55));vec2 p=v.xz/(h+.18);float c=fb(p*1.1+4.)*.65+fb(p*3.3)*.35;c=smoothstep(.50,.74,c)*smoothstep(.0,.16,h);k=mix(k,vec3(1.02,1.0,.98)*(.86+.3*fb(p*2.+9.)),c*.85*cl);gl_FragColor=vec4(k*1.05,1.);}`});const s=new T.Mesh(new T.SphereGeometry(700,32,20),m);s.frustumCulled=false;
 // the same sky, with sunlit ground and house fronts below it, lights everything
 const es=new T.Scene(),s2=new T.Mesh(new T.SphereGeometry(50,32,20),m);es.add(s2);const gd=new T.Mesh(new T.CircleGeometry(49,32).rotateX(-Math.PI/2),new T.MeshBasicMaterial({color:new T.Color(.42,.38,.33)}));gd.position.y=-1;es.add(gd);
 const wl=new T.Mesh(new T.CylinderGeometry(30,30,11,32,1,true),new T.MeshBasicMaterial({color:new T.Color(.40,.34,.29),side:T.BackSide}));wl.position.y=4;es.add(wl);
 S.environment=new T.PMREMGenerator(R).fromScene(es,.02,.1,100).texture;S.environmentIntensity=1.0;S.add(s)}
// soft contact shadow under things that touch the ground
const blobT=(()=>{const c=document.createElement('canvas');c.width=c.height=128;const x=c.getContext('2d'),g=x.createRadialGradient(64,64,8,64,64,64);g.addColorStop(0,'rgba(0,0,0,.85)');g.addColorStop(.55,'rgba(0,0,0,.5)');g.addColorStop(1,'rgba(0,0,0,0)');x.fillStyle=g;x.fillRect(0,0,128,128);return new T.CanvasTexture(c)})();
const blob=(w,d,x,y,to,op=.8)=>{const m=new T.Mesh(new T.PlaneGeometry(w,d).rotateX(-Math.PI/2),new T.MeshBasicMaterial({map:blobT,transparent:true,opacity:op,depthWrite:false,fog:false,polygonOffset:true,polygonOffsetFactor:-2}));m.position.set(x,y,0);m.renderOrder=1;to.add(m);return m};
// scraped paint, drawn once per car: bare metal, primer, long scratches
const worn=(x,r,n,big)=>{x.globalCompositeOperation='destination-out';for(let i=0;i<n;i++){x.globalAlpha=.35+.65*r();x.beginPath();x.ellipse(r()*x.canvas.width,r()*x.canvas.height,.6+big*r()*r()*2.4,.5+big*r()*r()*.8,0,0,7);x.fill()}x.globalCompositeOperation='source-over';x.globalAlpha=1};
const scratch=(sd,rust)=>{let s=sd;const r=()=>(s=(s*16807)%2147483647)/2147483647,c=document.createElement('canvas');c.width=1024;c.height=320;const x=c.getContext('2d');
 const st=(X,Y,w,h,k,a)=>{x.globalAlpha=a;x.fillStyle=k;x.beginPath();const n=14;for(let i=0;i<=n;i++){const u=i/n,e=Math.sin(Math.PI*Math.pow(u,.7));x.lineTo(X+u*w,Y+h*e*(.5+.5*r()))}for(let i=n;i>=0;i--){const u=i/n,e=Math.sin(Math.PI*Math.pow(u,.7));x.lineTo(X+u*w,Y-h*e*(.5+.5*r()))}x.fill()};
 for(let i=0;i<9;i++)st(40+r()*260,90+r()*150,380+r()*330,14+r()*26,'#23262b',.55);
 for(let i=0;i<26;i++)st(30+r()*420,70+r()*190,220+r()*420,4+r()*17,['#8d9298','#a9adb1','#6f747a','#b9b6ae'][i%4],.8);
 if(rust)for(let i=0;i<9;i++)st(120+r()*480,100+r()*130,60+r()*170,5+r()*13,['#7a4428','#93552f','#5f3520'][i%3],.75);
 for(let i=0;i<120;i++)st(60+r()*640,60+r()*205,30+r()*r()*340,.5+r()*1.3,['#c9ccce','#b4b8bb','#17181b','#dcdcd8','#3a3d42'][i%5],.35+.45*r());worn(x,r,5200,2.2);
 const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return t};
const decal=(meshes,pos,rot,size,tex,to)=>{const G=[];for(const m of meshes){m.updateMatrixWorld(true);const g=new DecalGeometry(m,new T.Vector3(...pos),new T.Euler(...rot),new T.Vector3(...size));if(g.attributes.position.count)G.push(g)}const o=new T.Mesh(mergeGeometries(G),new T.MeshStandardMaterial({map:tex,transparent:true,roughness:.5,metalness:.25,polygonOffset:true,polygonOffsetFactor:-4,polygonOffsetUnits:-4,depthWrite:false}));o.receiveShadow=true;to.add(o);return o};
// ---------- cars. local: x forward, y up, z to its right; origin = rear axle on the ground
const L=2.8,HWd=.9,TR=1.5;
const CARS={saab:{f:'4db0bcbc',M:new T.Matrix4().makeRotationY(Math.PI/2).premultiply(new T.Matrix4().makeTranslation(1.72,0,0)),no:/Logo|Number_Plane|Wheel_Brakes/,body:'M_Body',sx:1.033,wr:.33/.32,wz:.8},
 cut:{f:'78f76d38',M:new T.Matrix4().makeRotationY(-Math.PI/2).premultiply(new T.Matrix4().makeTranslation(183.05,34.84,0)).premultiply(new T.Matrix4().makeScale(.020428,.020428,.020428)),no:/^badge|^Circle|^ground|^plate/,body:'M_Paint',sx:1,wr:1,wz:.78}};
for(const c of Object.values(CARS)){const g=await glb(c.f);c.parts={};c.wh=[{},{},{},{}];c.mats={};const put=(o,k,G)=>(o[k]??=[]).push(G);
 g.scene.traverse(m=>{if(!m.isMesh||named(m,c.no))return;const k=m.material.name;c.mats[k]=m.material;const G=bake(m,c.M);
  if(c.f=='4db0bcbc'){let q=m,w=null;for(;q;q=q.parent){const z=q.name.match(/^#Wheel_(Tire|Rim)_([FB])([LR])$/);if(z){w=z;break}}if(w){G.translate(w[2]=='F'?-2.71:0,-.32,w[3]=='L'?.8:-.8);put(c.wh[(w[2]=='F'?2:0)+(w[3]=='L'?0:1)],k,G)}else{G.scale(c.sx,1,1);put(c.parts,k,G)}}
  else if(k=='M_Wheel'){const P=G.attributes.position,I=[[],[],[],[]];for(let i=0;i<P.count;i+=3)I[(P.getX(i)+P.getX(i+1)+P.getX(i+2)>L*1.5?2:0)+(P.getZ(i)+P.getZ(i+1)+P.getZ(i+2)>0?1:0)].push(i,i+1,i+2);
   I.forEach((L_,j)=>{const H_=new T.BufferGeometry();for(const n in G.attributes){const a=G.attributes[n],z=a.itemSize,o=new Float32Array(L_.length*z);L_.forEach((v,q)=>{for(let e=0;e<z;e++)o[q*z+e]=a.array[v*z+e]});H_.setAttribute(n,new T.BufferAttribute(o,z))}H_.translate(j>1?-2.8:0,-.3132,j%2?-.78:.78);put(c.wh[j],k,H_)})}
  else put(c.parts,k,G)});
 if(c.f!='4db0bcbc'){c.wh[2]=c.wh[0];c.wh[3]=c.wh[1]} // the model's front wheels are slightly turned: use the straight ones
 for(const o of new Set([c.parts,...c.wh]))for(const k in o)o[k]=mergeGeometries(o[k]);
 // average brightness of the original paint, so that a repaint keeps its shading
 const im=c.mats[c.body].map.image,q=document.createElement('canvas');q.width=q.height=32;const x=q.getContext('2d');x.drawImage(im,0,0,32,32);const d=x.getImageData(0,0,32,32).data;let s=0;for(let i=0;i<d.length;i+=4)s+=.3*(d[i]/255)**2.2+.6*(d[i+1]/255)**2.2+.1*(d[i+2]/255)**2.2;c.pl=s/1024}
const CARM=[],LIT={};
function car(kind,paint,scar,seed_=7){const c=CARS[kind],G=new T.Group(),body=new T.Group(),ch=new T.Group();G.add(ch,body);const pc=paint&&col(paint),panels=[];
 for(const k in c.parts){let m=c.mats[k].clone();if(k==c.body){const q=new T.MeshPhysicalMaterial();T.MeshStandardMaterial.prototype.copy.call(q,m);q.defines={STANDARD:'',PHYSICAL:''};q.clearcoat=1;q.clearcoatRoughness=.04;m=q;if(kind=='saab'){m.metalness=.2;m.roughness=.26}else m.metalness=Math.min(1,.5);patch(m,{paint:pc?[pc.r,pc.g,pc.b]:null,pl:c.pl})}else patch(m);if(/Glass/.test(k)){m.transparent=true;m.roughness=.05;if(kind=='cut')m.opacity=.8}if(kind=='saab'&&k=='M_Chrome')m.roughness=.2;
  CARM.push(m);if(/Lights/.test(k))(LIT[kind]??=[]).push(m);const o=new T.Mesh(c.parts[k],m);o.castShadow=o.receiveShadow=true;body.add(o);if(k==c.body)panels.push(o)}
 const W4=[];[[0,-1],[0,1],[L,-1],[L,1]].forEach(([x,z],j)=>{const p=new T.Group(),w=new T.Group(),glow={value:new T.Color(0,0,0)};w.material={userData:{u:{uGlow:glow}}};mats.push(w.material);
  for(const k in c.wh[j]){const m=patch(c.mats[k].clone(),{glow,tyre:kind=='cut'?.215:0});if(k=='M_Wheel_Chrome'){m.metalness=.85;m.roughness=.3}const o=new T.Mesh(c.wh[j][k],m);o.castShadow=o.receiveShadow=true;w.add(o)}
  if(kind=='saab')w.add(new B().cyl(0,0,z*.055,.05,.05,.02,'#9a9ea3','z',0,20).mesh({rough:.35,metal:.8}));
  w.scale.setScalar(kind=='cut'?.33/.3132:.33/.32);p.add(w);p.position.set(x,.33,z*c.wz);ch.add(p);W4.push({p,w,x,z})});
 // the frame that shows when the body is lifted off
 const f=new B();for(const q of[-1,1])f.box(1.38,.45,q*.42,4.1,.11,.09,'#d99a1c');for(const x of[-.6,.55,1.4,2.1,3.35])f.box(x,.45,0,.1,.09,.84,'#d99a1c');
 f.cyl(0,.33,0,.05,.05,1.42,'#3c4047','z').sph(0,.33,0,.16,'#3c4047').cyl(1.1,.40,0,.04,.04,2.0,'#8b9199','x').cyl(L,.33,0,.045,.045,1.42,'#3c4047','z').cyl(.4,.31,.26,.035,.035,2.4,'#8f959c','x');
 f.box(2.25,.48,0,.5,.26,.36,'#5d636b').box(2.85,.56,0,.62,.30,.42,'#4a4f56').box(2.85,.735,0,.54,.06,.3,'#a62c22').cyl(3.2,.55,0,.13,.13,.05,'#222428','x').box(3.36,.56,0,.05,.38,.8,'#1f2125');for(let i=0;i<4;i++)f.cyl(2.64+i*.14,.62,.25,.028,.028,.16,'#8b9199','z');
 for(const x of[0,L])for(const q of[-1,1]){for(let i=0;i<5;i++)f.add(new T.TorusGeometry(.055,.011,6,16).rotateX(Math.PI/2).translate(x,.42+i*.045,q*.56),'#2a2d33')}
 const frame=f.mesh({rough:.42,metal:.35});frame.visible=false;ch.add(frame);
 const fresh=decal(panels,[.62,.68,.9],[0,0,0],[1.75,.56,.7],scratch(seed_*7919,scar),body);
 blob(5.6,2.5,1.4,.02,ch,.75);G.userData={body,ch,W4,fresh,frame};S.add(G);return G}
const V1=car('cut',null,true,3),V2=car('saab','#8f1d18',true,5),V3=car('cut','#cfc6ae',true,11),V=car('saab','#a89d84',false,2);
function pose(v,x,n,h,d,roll){v.position.set(x,0,-n);v.rotation.y=Math.PI/2-h;for(const k of v.userData.W4){k.w.rotation.z=-roll/.33;if(k.x)k.p.rotation.y=d?-Math.atan(L/(L/Math.tan(d)-k.z*TR/2)):0}}
const lerp=(a,b,u)=>a+(b-a)*u,cl=u=>Math.min(1,Math.max(0,u)),ez=u=>{u=cl(u);return u*u*(3-2*u)};
const onPath=(v,P,i,dOver)=>{i=Math.max(0,Math.min(P.length-1.001,i));const a=Math.floor(i),u=i-a,p=P[a].map((q,k)=>lerp(q,P[a+1][k],u));pose(v,p[0],p[1],p[2],dOver??p[3],i*.02);return p};
// ---------- tracks on the ground
function ribbon(P,f,c,w=.17,to=P.length-1){const v=[];const pt=i=>{const[x,n,h]=P[i];return[x+Math.sin(h)*f+Math.cos(h)*TR/2,n+Math.cos(h)*f-Math.sin(h)*TR/2]};let pr;for(let i=0;i<=to;i+=6){const a=pt(i),b=pt(Math.min(i+4,P.length-1));let dx=b[0]-a[0],dn=b[1]-a[1],l=Math.hypot(dx,dn)||1;const q=[[a[0]-dn/l*w/2,a[1]+dx/l*w/2],[a[0]+dn/l*w/2,a[1]-dx/l*w/2]];if(pr){const y=w<.1?.012:f?.022:.042,A=[pr[0][0],y,-pr[0][1]],B_=[pr[1][0],y,-pr[1][1]],C=[q[1][0],y,-q[1][1]],D=[q[0][0],y,-q[0][1]];v.push(...A,...B_,...C,...A,...C,...D)}pr=q}
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(v,3));g.computeVertexNormals();const m=new B().add(g,c,8).mesh();m.castShadow=false;S.add(m);m.userData.set=i=>{m.visible=i>6;m.geometry.setDrawRange(0,Math.max(0,Math.floor(i/6)*6))};return m}
const BLU='#1f9fd6',REDc='#f0402c',F1=ribbon(PATH.P1,L,BLU),R1=ribbon(PATH.P1,0,REDc),F2=ribbon(PATH.P2,L,BLU),R2=ribbon(PATH.P2,0,REDc),RG=ribbon(PATH.P1,0,'#f3a79c',.09);
// steering diagram drawn on the street: every wheel's axle line meets at the turning centre
const DG=(()=>{const q=P1C(),g=new T.Group();S.add(g);
 const bar=c=>{const m=new B().box(.5,0,0,1,.05,.085,c,8).mesh();m.castShadow=false;g.add(m);return m};
 const ring=(r,c)=>{const v=[],N=150,a0=-.52,a1=1.75,p=(a,R)=>[q.C[0]+R*(-q.r[0]*Math.cos(a)+q.u[0]*Math.sin(a)),.94,q.C[1]+R*(-q.r[1]*Math.cos(a)+q.u[1]*Math.sin(a))];
  for(let i=0;i<N;i++){const a=a0+(a1-a0)*i/N,b=a0+(a1-a0)*(i+1)/N,A=p(a,r-.075),B_=p(a,r+.075),C=p(b,r+.075),D=p(b,r-.075);v.push(...A,...B_,...C,...A,...C,...D)}
  const G=new T.BufferGeometry();G.setAttribute('position',new T.Float32BufferAttribute(v,3));G.computeVertexNormals();const m=new B().add(G,c,8).mesh();m.castShadow=false;m.material.side=T.DoubleSide;g.add(m);return{m,set:w=>{m.visible=w>.01;m.geometry.setDrawRange(0,Math.floor(cl(w)*N)*6)}}};
 const dot=new B().cyl(0,0,0,.24,.24,.12,'#f5c93c','y',8,28).cyl(0,.08,0,.1,.1,.06,INK,'y',8,20).mesh();dot.position.set(q.C[0],.98,q.C[1]);g.add(dot);
 return{g,q,dot,lines:[REDc,REDc,BLU,BLU].map(bar),blue:ring(Math.hypot(L,q.R-TR/2),BLU),red:ring(q.R-TR/2,REDc)}})();
function P1C(){const p=PATH.P1[PATH.ic],R=L/Math.tan(p[3]),r=[Math.cos(p[2]),Math.sin(p[2])],u=[Math.sin(p[2]),-Math.cos(p[2])];return{R,r,u,C:[p[0]+r[0]*R,-p[1]+r[1]*R]}}
const at=(f,r,y)=>[DG.q.C[0]+DG.q.u[0]*f+DG.q.r[0]*r,y,DG.q.C[1]+DG.q.u[1]*f+DG.q.r[1]*r];
window.proj=(f,r)=>{const c=new T.PerspectiveCamera(50,W/H,.1,300);c.position.set(...at(-1.5,-2.35,15.2));c.lookAt(...at(1.45,-2.35,0));c.updateMatrixWorld();c.updateProjectionMatrix();const v=new T.Vector3(...at(f,r,.95)).project(c);return[(v.x+1)*W/2,(1-v.y)*H/2]};
// arrows pointing at wheels
function arrow(c){const s=new T.Shape();[[0,0],[.26,.34],[.11,.34],[.11,.95],[-.11,.95],[-.11,.34],[-.26,.34]].forEach((p,i)=>i?s.lineTo(...p):s.moveTo(...p));const m=new B().add(new T.ExtrudeGeometry(s,{depth:.14,bevelEnabled:false}).translate(0,0,-.07),c,8).mesh();S.add(m);m.visible=false;return m}
const aB=arrow(BLU),aR=arrow(REDc),aS=arrow(REDc);
// ---------- "you": a realistic man with a face that moves (see man.js). faces +x; stays on the pavement
const MAN=await loadMan('m/01',mat,['m_walk_neutral_01','m_idle_neutral_01','m_idle_breathe_01','m_gestic_talk_neutral_01','m_idle_nervous_01']);S.add(MAN.g);for(const x of mats)if(x.userData.flat)x.userData.u.uFlat.value=1;
// a dog that refuses to walk: flat on its belly, pulled along by the lead. local +x = nose
// the dog that refuses to walk: dragged along on its belly, and sitting at the end (Microsoft Rocketbox, MIT). local +x = nose
const DOGK='Beagle',LIE=Object.assign({gap:.3,sink:.6,th:[.62,-.05,-.55],ca:[.30,-.05,-.95],fo:[.10,-.05,-1],toe:2.5,ua:[.75,-.12,.45],fa:[.12,-.10,1],ha:[.05,-.06,1],fin:-1.0,n:[[0,.62,.78],[0,.8,.6],[0,.75,.66]],hd:.05,t:[[.1,-.25,-.97],[.2,-.2,-.96],[.35,.0,-.94]]},window.LIE_||{});
const DOG=await(async()=>{const BG=DOGK=='Beagle',P=BG?'beagle_':'dog_',SC=BG?.0128:.0094,r=await new FBXLoader().loadAsync('d/'+DOGK+'.fbx'),g=new T.Group(),inner=new T.Group();inner.add(r);inner.rotation.y=Math.PI/2;g.add(inner);
 const tl=new T.TextureLoader(),map=await tl.loadAsync('d/'+DOGK+'.jpg'),bmp=await tl.loadAsync('d/'+DOGK+'_bump.jpg');map.colorSpace=T.SRGBColorSpace;map.anisotropy=8;let sk;const b={};
 r.traverse(n=>{if(n.isBone)b[n.name.replace(P,'')]=n;if(n.isMesh){n.castShadow=n.receiveShadow=true;n.frustumCulled=false;n.material=new T.MeshStandardMaterial({map,bumpMap:bmp,bumpScale:1.2,roughness:.88});patch(n.material);sk=n}});
 r.updateMatrixWorld(true);
 // all directions below are in the dog's own frame: y up, z forward
 const V=(...a)=>new T.Vector3(...a),wq=n=>n.getWorldQuaternion(new T.Quaternion()),wp=n=>n.getWorldPosition(new T.Vector3()),setW=(n,q)=>{n.quaternion.copy(wq(n.parent).invert().multiply(q));n.updateMatrixWorld(true)};
 g.remove(inner);inner.remove(r);r.updateMatrixWorld(true);
 const aim=(n,c,d)=>{const q=new T.Quaternion().setFromUnitVectors(wp(b[c]).sub(wp(b[n])).normalize(),V(...d).normalize());setW(b[n],q.multiply(wq(b[n])))};
 const headQ=wq(b.Head),X=V(1,0,0);
 const Q0={},P0={};for(const k in b){Q0[k]=b[k].quaternion.clone()}const toe0=wq(b.L_Toe0),toeR=wq(b.R_Toe0),fi0=wq(b.L_Finger0),fiR=wq(b.R_Finger0),dy0=wp(b.L_Toe0).y-wp(b.L_Finger0).y,bip=b.Bip01.quaternion.clone();
 const reset=()=>{for(const k in b)b[k].quaternion.copy(Q0[k]);r.updateMatrixWorld(true)},snap=()=>Object.fromEntries(Object.entries(b).map(([k,n])=>[k,n.quaternion.clone()])),paws=()=>{for(const[s,t,f]of[['L',toe0,fi0],['R',toeR,fiR]]){setW(b[s+'_Toe0'],t);setW(b[s+'_Finger0'],f)}},turn=(ax,a)=>new T.Quaternion().setFromAxisAngle(V(...ax),a);
 // sitting: braced front legs; the body leans back until all four paws are level
 const sit=pit=>{reset();setW(b.Bip01,turn([1,0,0],-pit).multiply(wq(b.Bip01)));
 for(const[s,x]of[['L',1],['R',-1]]){aim(s+'_Thigh',s+'_Calf',[.34*x,-.10,.94]);aim(s+'_Calf',s+'_Foot',[.05*x,-.66,-.74]);aim(s+'_Foot',s+'_Toe0',[.12*x,-.12,.98]);
  aim(s+'_UpperArm',s+'_Forearm',[.10*x,-.96,.10]);aim(s+'_Forearm',s+'_Hand',[.06*x,-.92,.40]);aim(s+'_Hand',s+'_Finger0',[.04*x,-.80,.60])}
 paws();return wp(b.L_Toe0).y-wp(b.L_Finger0).y-dy0};
 let lo=0,hi=1.2;for(let i=0;i<18;i++){const m=(lo+hi)/2;sit(m)>0?lo=m:hi=m}sit(lo);
 aim('Neck','Neck1',[0,.86,.5]);aim('Neck1','Neck2',[0,.9,.42]);aim('Neck2','Head',[0,.86,.5]);setW(b.Head,turn([0,1,0],-.32).multiply(turn([1,0,0],.10)).multiply(headQ));
 aim('Tail','Tail1',[.1,-.30,-.95]);aim('Tail1','Tail2',[.25,-.12,-.96]);aim('Tail2','Tail3',[.4,.02,-.9]);const Q={sit:snap()};
 // lying: flat on its belly, back legs trailing, front legs stretched towards the man who pulls
 // each part's lowest skin point decides the angles, so chest, belly, knees, elbows, paws, chin and ears all rest on the ground
 const SI=sk.geometry.attributes.skinIndex,SW=sk.geometry.attributes.skinWeight,part={};
 for(let i=0;i<SI.count;i++){let m=0;for(let k=1;k<4;k++)if(SW.getComponent(i,k)>SW.getComponent(i,m))m=k;const n=sk.skeleton.bones[SI.getComponent(i,m)].name.replace(P,''),q=/Forearm/.test(n)?'elbow':/(Hand|Finger)/.test(n)?'paw':/Calf/.test(n)?'knee':/(Foot|Toe)/.test(n)?'foot':/Ear_?[LR]/.test(n)?'ear':/(Head|Xtra)/.test(n)?'chin':/^(Spine1|Spine2|Neck|._Clavicle)$/.test(n)?'chest':/^(Spine|Pelvis|Bip01)$/.test(n)?'rear':'';if(q)(part[q]??=[]).push(i)}
 const low=q=>{r.updateMatrixWorld(true);sk.skeleton.update();const v=V();let m=1e9;for(const i of part[q]){sk.getVertexPosition(i,v).applyMatrix4(sk.matrixWorld);if(v.y<m)m=v.y}return m};
 const solve=(f,lo,hi)=>{for(let i=0;i<14;i++){const m=(lo+hi)/2;f(m)>0?lo=m:hi=m}f((lo+hi)/2);return(lo+hi)/2},rep_={},both=f=>{f('L',1);f('R',-1)};
 const seg=(n,c,d,y)=>both((s,x)=>aim(s+'_'+n,s+'_'+c,[d[0]*x,-y,d[2]])),flat=(n,a,l,q)=>both(s=>setW(b[s+n],turn([1,0,0],a).multiply(s=='L'?l:q)));
 rep_.pit=solve(p=>{reset();setW(b.Bip01,turn([1,0,0],-p).multiply(wq(b.Bip01)));return low('rear')-low('chest')-LIE.gap},0,.5);
 const gnd=Math.max(low('chest'),low('rear'))+LIE.sink,to=q=>low(q)-gnd;
 solve(y=>{seg('Thigh','Calf',LIE.th,y);seg('Calf','Foot',LIE.ca,0);return to('knee')},-.5,2);
 solve(y=>{seg('Calf','Foot',LIE.ca,y);seg('Foot','Toe0',LIE.fo,.05);flat('_Toe0',LIE.toe,toe0,toeR);return to('foot')},-1,2);
 solve(y=>{seg('UpperArm','Forearm',LIE.ua,y);seg('Forearm','Hand',LIE.fa,0);return to('elbow')},-2,2);
 solve(y=>{seg('Forearm','Hand',LIE.fa,y);seg('Hand','Finger0',LIE.ha,.05);flat('_Finger0',LIE.fin,fi0,fiR);return to('paw')},-1.5,2);
 rep_.neck=solve(y=>{aim('Neck1','Neck2',[-.05,-y,1]);aim('Neck2','Head',[-.10,-y,1]);setW(b.Head,turn([0,1,0],-.22).multiply(turn([1,0,0],LIE.hd)).multiply(headQ));return to('chin')},-1.5,2.5);
 const eL=wq(b.Ear_L),eR=wq(b.EarR);rep_.ear=solve(a=>{setW(b.Ear_L,turn([0,0,1],1.5-a).multiply(eL));setW(b.EarR,turn([0,0,1],a-1.5).multiply(eR));return to('ear')},0,1.5);
 for(const q in part)rep_[q]=+to(q).toFixed(2);window.LIEr=rep_;
 aim('Tail','Tail1',LIE.t[0]);aim('Tail1','Tail2',LIE.t[1]);aim('Tail2','Tail3',LIE.t[2]);Q.lie=snap();
 r.scale.setScalar(SC);inner.add(r);g.add(inner);S.add(g);
 const R0=.088,col_=new T.Mesh(new T.TorusGeometry(R0,.011,10,40),mat({}));col_.material.vertexColors=false;col_.material.color.set('#b3201b');col_.material.roughness=.5;col_.castShadow=true;g.add(col_);
 const tie=new T.Object3D();g.add(tie);const axis=V(),PO={};
 for(const k in Q){for(const n in b)b[n].quaternion.copy(Q[k][n]);inner.position.set(0,0,0);g.updateMatrixWorld(true);const bx=new T.Box3().setFromObject(sk,true),c=bx.getCenter(V());inner.position.set(-c.x,k=='lie'?-gnd*SC-.002:-bx.min.y-.004,-c.z);g.updateMatrixWorld(true);const n1=wp(b.Neck1),n2=wp(b.Neck2),d=n2.clone().sub(n1).normalize(),sh=new T.Group();g.add(sh);blob((bx.max.x-bx.min.x)*1.25,k=='lie'?.62:.55,0,.006,sh,k=='lie'?.85:.7);window['BB_'+k]=[bx.min.y+inner.position.y,bx.max.x-bx.min.x];PO[k]={q:Q[k],p:inner.position.clone(),c:n1.lerp(n2,.55),d,sh}}
 let now='';const pose=k=>{if(now==k)return;now=k;for(const n in b)b[n].quaternion.copy(PO[k].q[n]);inner.position.copy(PO[k].p);col_.position.copy(PO[k].c);axis.copy(PO[k].d);col_.quaternion.setFromUnitVectors(V(0,0,1),axis);for(const j in PO)PO[j].sh.visible=j==k;g.updateMatrixWorld(true)};pose('sit');
 const lead=new B().cyl(.5,0,0,.0085,.0085,1,'#b3201b','x',0,8).mesh();S.add(lead);
 // the lead is tied where the collar faces the hand; when he pulls from the front it runs past the side of the head
 const aimTie=h=>{window.LZ=g.worldToLocal(h.clone()).toArray().map(x=>+x.toFixed(2));const k_=now;const v=g.worldToLocal(h.clone()).sub(col_.position),f=v.x>0;v.addScaledVector(axis,-v.dot(axis)).normalize();if(f){const u=k_=='lie'?V(0,1,0):V(.1,0,-1);v.copy(u).addScaledVector(axis,-u.dot(axis)).normalize()}tie.position.copy(col_.position).addScaledVector(v,R0+.008);tie.updateMatrixWorld(true)};
 return{g,pose,lead,tie,aimTie,bones:b,col:col_}})();
// the corner on the pavement: he walks round it, the dog slides after him and cuts it
const PY=.127,CORN=(()=>{ // he walks up the right-hand pavement and steers round; the dog slides after him and cuts the bend
 const o=[],st=.01;let x=3.55,z=12.4,dg=[3.55,14.05];for(let s=0;s<9;s+=st){const u=Math.min(1,Math.max(0,(s-3.6)/2.2)),h=Math.PI/2+.95*Math.sin(Math.PI*u)*Math.sin(Math.PI*u)*(.55);x+=Math.cos(h)*st;z-=Math.sin(h)*st;
  let dx=x-dg[0],dz=z-dg[1],l=Math.hypot(dx,dz);if(l>1.65)dg=[dg[0]+dx/l*(l-1.65),dg[1]+dz/l*(l-1.65)];o.push([x,z,h,dg[0],dg[1],Math.atan2(-(z-dg[1]),x-dg[0])])}return o})();
const gulls=[];for(let i=0;i<0;i++){const g=new T.Group();for(const s of[-1,1]){const w=new T.Group();w.add(new B().poly([[.12,0,0],[-.12,0,0],[-.05,.02,s*.75],[.05,.02,s*.7]],'#ffffff',8).mesh());g.add(w)}g.add(new B().sph(0,0,0,.12,'#fff',8,2,.8,.8,8).mesh());S.add(g);gulls.push(g)}
// debris
const deb=[];for(let i=0;i<16;i++){const m=new B().box(0,0,0,.09+.05*(i%3),.02,.06,['#f4f3ee','#f4f3ee','#8c929b','#f5c93c'][i%4]).mesh();S.add(m);deb.push(m)}
// ---------- light, buffers, final picture
const sun=new T.DirectionalLight('#ffe6c4',4.8);sun.position.set(13,17,9);sun.castShadow=true;sun.shadow.mapSize.set(4096,4096);Object.assign(sun.shadow.camera,{left:-15,right:15,top:15,bottom:-15,near:1,far:60});sun.shadow.bias=-.0004;sun.shadow.normalBias=.025;sun.shadow.radius=2;S.add(sun,sun.target);const fill=new T.DirectionalLight('#fff0e0',0);S.add(fill,fill.target);
const RT=new T.WebGLRenderTarget(W*SS,H*SS,{type:T.HalfFloatType,samples:+(Q.get('aa')||4),depthTexture:new T.DepthTexture(W*SS,H*SS,T.FloatType)});
const pS=new T.Scene(),pC=new T.OrthographicCamera(-1,1,1,-1,0,1),pM=new T.ShaderMaterial({glslVersion:T.GLSL3,uniforms:{c:{value:RT.texture},d:{value:RT.depthTexture},px:{value:new T.Vector2(1/W/SS,1/H/SS)},foc:{value:5},amt:{value:0},sc:{value:SS},tf:{value:.5},ex:{value:1.35},hz:{value:null},bl:{value:null},hd:{value:0},bk:{value:.0}},vertexShader:'out vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0,1);}',fragmentShader:`in vec2 v;out vec4 o;uniform sampler2D c,d;uniform vec2 px;uniform float foc,amt,sc,tf,ex,hd,bk;uniform sampler2D hz,bl;
 float Z(vec2 u){float q=texture(d,u).r;return .2*900./(900.-q*(900.-.2));}
 float coc(float z){return clamp(amt*abs(1./foc-1./z)*foc,0.,1.)*15.*sc;}
 vec3 neutral(vec3 k){float s=.8-.04,ds=.15,x=min(k.r,min(k.g,k.b)),f=x<.08?x-6.25*x*x:.04;k-=f;float p=max(k.r,max(k.g,k.b));if(p<s)return k;float dd=1.-s,np=1.-dd*dd/(p+dd-s);k*=np/p;float g=1.-1./(ds*(p-np)+1.);return mix(k,vec3(np),g);}
 float ao(vec2 u,float z){float s=0.;float r=.42/(z*tf*2.);if(z>45.)return 1.;float a0=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))))*6.283;
  for(int i=0;i<10;i++){float a=a0+float(i)*2.39996,q=sqrt((float(i)+.5)/10.)*r;vec2 e=vec2(cos(a)*1.7778,sin(a))*q;float z1=Z(u+e),z2=Z(u-e);float dz=z-.5*(z1+z2);float k1=z-z1,k2=z-z2;if(k1<.7&&k2<.7&&k1>-1.2&&k2>-1.2)s+=clamp((dz-.004*z*.3)/.09,0.,1.);}
  return 1.-.55*s/10.*1.6;}
 void main(){float z=Z(v);vec3 k=texture(c,v).rgb;float R0=coc(z);
  if(amt>0.){float w=1.;for(int i=0;i<40;i++){float a=float(i)*2.39996,q=sqrt((float(i)+.5)/40.)*15.*sc;vec2 u=v+vec2(cos(a),sin(a))*q*px;float zs=Z(u),r=coc(zs);if(zs>z)r=min(r,R0);float m=smoothstep(q-1.5,q+1.5,r);k+=min(texture(c,u).rgb,vec3(3.))*m;w+=m;}k/=w;}
  k*=mix(1.,clamp(ao(v,z),0.,1.),1.-clamp(R0/6.,0.,1.));
  {vec2 g=vec2(4.)*px*sc;vec4 h=vec4(0.);float ws=0.;for(int i=0;i<4;i++){vec2 u=v+(vec2(float(i&1),float(i>>1))-.5)*g;vec4 f=texture(hz,u);float w=1./(.04+abs(f.a-z)/max(z,.5));h+=vec4(f.rgb,0.)*w;ws+=w;}h/=ws;k=k*exp(-hd*min(max(z-6.,0.),60.))+h.rgb;k+=texture(bl,v).rgb*bk;}
  k*=ex;vec2 q=v-.5;k*=1.-.22*dot(q,q)*1.6;k=neutral(max(k,0.));k=mix(k,k*k*(3.-2.*k),.25);
  o=vec4(mix(k*12.92,1.055*pow(k,vec3(1./2.4))-.055,step(.0031308,k)),1.);}`});pS.add(new T.Mesh(new T.PlaneGeometry(2,2),pM));
const Q4=4,mkRT=(d,o={})=>new T.WebGLRenderTarget(Math.round(W*SS/d),Math.round(H*SS/d),{type:T.HalfFloatType,...o}),HZ=mkRT(Q4),B1=mkRT(Q4),B2=mkRT(Q4),RF=mkRT(2,{samples:2});
const full=(fs,u)=>{const m=new T.ShaderMaterial({glslVersion:T.GLSL3,uniforms:u,depthTest:false,depthWrite:false,vertexShader:'out vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0,1);}',fragmentShader:fs}),s=new T.Scene();s.add(new T.Mesh(new T.PlaneGeometry(2,2),m));return{m,s,u,go(rt){R.setRenderTarget(rt);R.render(s,pC)}}};
// haze: walks along each line of sight and asks the sun's shadow map, step by step, whether the air there is lit
const hazeP=full(`in vec2 v;out vec4 o;uniform sampler2D d;uniform highp sampler2DShadow sh;uniform mat4 iPV,sm;uniform vec3 cp,sunD,sunC,amb;uniform float den,far_,tm;
 ${NOISE}
 float Z(vec2 u){float q=texture(d,u).r;return .2*900./(900.-q*(900.-.2));}
 void main(){float z=Z(v);vec4 h=iPV*vec4(v*2.-1.,1.,1.);vec3 rd=h.xyz/h.w-cp;vec3 fw=normalize(rd);float L_=min(z*length(rd)/900.,far_);
  float n0=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715)))),g=.55,mu=dot(fw,sunD),ph=.30+.70*(1.-g*g)/pow(1.+g*g-2.*g*mu,1.5);
  vec3 a=vec3(0.);float T_=1.;const int N=28;float st=L_/float(N);
  for(int i=0;i<N;i++){vec3 p=cp+fw*(float(i)+n0)*st;float dn=den*smoothstep(1.5,11.,(float(i)+n0)*st)*exp(-max(p.y,0.)*.10)*(.45+1.1*fb(p.xz*.35+p.y*.3+tm*.10));vec4 q=sm*vec4(p,1.);vec3 c=q.xyz/q.w;float l=1.;
   if(all(greaterThan(c,vec3(0.)))&&all(lessThan(c,vec3(1.))))l=texture(sh,vec3(c.xy,c.z-.0008));
   a+=T_*dn*st*(sunC*l*ph+amb);T_*=exp(-dn*st);}
  o=vec4(a,z);}`,{d:{value:RT.depthTexture},sh:{value:null},iPV:{value:new T.Matrix4()},sm:{value:new T.Matrix4()},cp:{value:new T.Vector3()},sunD:{value:new T.Vector3()},sunC:{value:new T.Color(.80,.62,.42)},amb:{value:new T.Color(.03,.04,.055)},den:{value:.03},far_:{value:46},tm:{value:0}});
const brightP=full('in vec2 v;out vec4 o;uniform sampler2D c;uniform vec2 px;void main(){vec3 k=vec3(0.);for(int i=0;i<4;i++)k+=min(texture(c,v+(vec2(float(i&1),float(i>>1))-.5)*px*2.).rgb,vec3(8.));k*=.25;float l=max(k.r,max(k.g,k.b));o=vec4(k*smoothstep(1.0,2.2,l),1.);}',{c:{value:RT.texture},px:{value:new T.Vector2(1/W/SS,1/H/SS)}});
const blurP=full('in vec2 v;out vec4 o;uniform sampler2D c;uniform vec2 px;void main(){vec3 k=vec3(0.);float w=0.;for(int i=-9;i<=9;i++){float g=exp(-float(i*i)/32.);k+=texture(c,v+px*float(i)).rgb*g;w+=g;}o=vec4(k/w,1.);}',{c:{value:null},px:{value:new T.Vector2()}});
pM.uniforms.hz.value=HZ.texture;pM.uniforms.bl.value=B1.texture;pM.uniforms.bk.value=.35;
// the street mirrored in wet asphalt: the scene drawn once more from below the road
const RC=new T.PerspectiveCamera();
function mirror(){if(!(FX.wet>0))return;cam.updateMatrixWorld();const e=cam.matrixWorld.elements,p=new T.Vector3().setFromMatrixPosition(cam.matrixWorld),f=new T.Vector3(-e[8],-e[9],-e[10]),t=p.clone().add(f);p.y*=-1;t.y*=-1;RC.position.copy(p);const up=new T.Vector3(e[4],-e[5],e[6]).negate();RC.up.copy(up);RC.lookAt(t);RC.near=cam.near;RC.far=cam.far;RC.updateMatrixWorld();RC.projectionMatrix.copy(cam.projectionMatrix);RC.matrixWorldInverse.copy(RC.matrixWorld).invert();
 RU.uRM.value.set(.5,0,0,.5,0,.5,0,.5,0,0,.5,.5,0,0,0,1).multiply(RC.projectionMatrix).multiply(RC.matrixWorldInverse);
 // tilt the near plane onto the road so nothing under it shows (Lengyel's method, as in three.js' own Reflector)
 const pl=new T.Plane(new T.Vector3(0,1,0),-.004).applyMatrix4(RC.matrixWorldInverse),c=new T.Vector4(pl.normal.x,pl.normal.y,pl.normal.z,pl.constant),m=RC.projectionMatrix.elements,q=new T.Vector4((Math.sign(c.x)+m[8])/m[0],(Math.sign(c.y)+m[9])/m[5],-1,(1+m[10])/m[14]);c.multiplyScalar(2/c.dot(q));m[2]=c.x;m[6]=c.y;m[10]=c.z+1;m[14]=c.w;RC.projectionMatrixInverse.copy(RC.projectionMatrix).invert();
 const hid=[im_].filter(x=>x&&x.visible);hid.forEach(x=>x.visible=false);RU.uPassR.value=0;RU.uRef.value=null;R.setRenderTarget(RF);R.setClearColor(0,1);R.clear();R.render(S,RC);hid.forEach(x=>x.visible=true);RU.uRef.value=RF.texture;RU.uPassR.value=1}
let im_=null,NOW=0;
function draw(){pM.uniforms.tf.value=Math.tan(cam.fov*Math.PI/360);mirror();const au=R.shadowMap.autoUpdate;if(FX.wet>0)R.shadowMap.autoUpdate=false;R.setRenderTarget(RT);R.setClearColor(0,1);R.clear();R.render(S,cam);R.shadowMap.autoUpdate=au;
 const u=hazeP.u,on=FX.haze>0&&sun.castShadow&&sun.shadow.map;pM.uniforms.hd.value=on?u.den.value*.55:0;if(on){u.sh.value=sun.shadow.map.depthTexture;u.den.value=.022*FX.haze;pM.uniforms.hd.value=u.den.value*.5;cam.updateMatrixWorld();u.iPV.value.copy(cam.projectionMatrix).multiply(cam.matrixWorldInverse).invert();u.sm.value.copy(sun.shadow.matrix);u.cp.value.copy(cam.position);u.sunD.value.copy(sun.position).sub(sun.target.position).normalize();u.tm.value=NOW;hazeP.go(HZ)}else{R.setRenderTarget(HZ);R.setClearColor(0,0);R.clear()}
 brightP.go(B2);for(let i=0;i<2;i++){blurP.u.c.value=B2.texture;blurP.u.px.value.set((1+i)/B1.width,0);blurP.go(B1);blurP.u.c.value=B1.texture;blurP.u.px.value.set(0,(1+i)/B1.height);blurP.go(B2)}pM.uniforms.bl.value=B2.texture;
 R.setRenderTarget(null);R.render(pS,pC)}
// ---------- director
const P1=PATH.P1,P2=PATH.P2,IC=PATH.ic,e=ev;
const lz=(f,r,y)=>{const p=P1[IC];return[p[0]+Math.sin(p[2])*f+Math.cos(p[2])*r,y,-(p[1]+Math.cos(p[2])*f-Math.sin(p[2])*r)]};
const shots=[];// [t0,t1,posA,tgtA,fovA,posB,tgtB,fovB]
const shot=(...a)=>shots.push(a);
shot(-1,e.v1-.05,[.75,3.9,22],[1.0,2.7,4],50,[.8,2.9,18.8],[1.1,2.3,2],50);
shot(e.v1-.05,e.v2-.08,[7.9,3.3,6.9],[.1,1.0,6.15],54,[7.9,3.2,6.3],[.1,.95,6.05],53);
shot(e.v2-.08,e.v3-.08,[7.9,3.2,6.3],[.1,.95,6.05],53,[7.8,3.1,6.2],[.1,.95,6.05],53);
shot(e.v3-.08,e.why-.02,[7.8,3.1,6.2],[.1,.95,6.05],53,[6.6,2.8,6.1],[.1,.95,6.0],49);
shot(e.why-.02,e.follow-.05,[6.6,2.8,6.1],[.1,.95,6.0],49,[3.9,2.0,6.1],[.6,.8,6.1],45);
shot(e.follow-.05,e.front-.1,[1.25,3.9,9.0],[1.35,.9,-1.5],50,[1.0,2.7,6.0],[1.75,.95,-2.6],48);
shot(e.front-.1,e.back,lz(7.9,2.5,2.0),lz(1.2,.7,.75),46,lz(7.0,2.5,1.8),lz(.9,.75,.7),45);
shot(e.back,e.HIT+.1,lz(-6.6,3.9,2.7),lz(-.2,.4,.7),50,lz(-5.3,3.55,2.2),lz(.3,.55,.8),48);
shot(e.HIT+.1,e.but-.1,lz(-5.3,3.55,2.2),lz(.3,.55,.8),48,lz(-4.9,3.5,2.15),lz(.4,.6,.85),48);
shot(e.but-.1,e.lift-.05,lz(-4.9,3.5,2.2),lz(.5,.6,.9),48,lz(-4.4,3.3,2.0),lz(.45,.7,.85),46);
shot(e.lift-.05,e.steer,lz(6.9,3.5,2.6),lz(1.6,.0,1.4),60,lz(7.8,3.5,3.4),lz(1.7,.0,1.55),61);
shot(e.steer,e.stuck,lz(7.8,3.5,3.4),lz(1.7,.0,1.55),61,lz(7.2,2.6,2.7),lz(2.6,.2,.6),44);
const RP=P1[IC],loc=(f,r,y)=>[RP[0]+Math.sin(RP[2])*f+Math.cos(RP[2])*r,y,-(RP[1]+Math.cos(RP[2])*f-Math.sin(RP[2])*r)];
shot(e.line-.05,e.cut,at(-1.5,-2.35,15.2),at(1.45,-2.35,0),50,at(-1.5,-2.35,15.2),at(1.45,-2.35,0),50);
shot(e.dog-.05,e.line-.05,[4.7,9.2,-.4],[1.5,.2,-3.4],46,[5.3,8.8,-1.6],[2.9,.2,-4.1],44);
shot(e.take-.05,e.END+1,[1.05,1.85,11.6],[1.15,1.35,5],48,[1.05,1.8,11.1],[1.15,1.35,5],48);
shot(e.stuck,e.dog-.05,loc(-4.6,1.9,2.3),loc(.5,.05,.55),46,loc(-3.9,1.3,1.9),loc(.4,.0,.5),46);
shot(e.cut,e.drag,[6.4,9.0,3.0],[2.0,0,-2.0],54,[5.6,10.8,1.2],[2.3,0,-2.7],54);
shot(e.drag,e.fix-.05,lz(-5.2,3.6,2.5),lz(.5,.5,.8),48,lz(-4.2,3.2,1.9),lz(.4,.7,.8),44);
shot(e.fix-.05,e.miss-.05,[6.6,9.2,5.4],[1.3,.2,-1.6],50,[6.8,8.6,3.0],[2.2,.3,-3.4],50);
shot(e.miss-.05,e.fast-.08,[6.8,8.6,3.0],[2.2,.3,-3.4],50,[6.6,6.6,1.4],[2.8,.4,-3.7],50);
shot(e.fast-.08,e.ZOOM+.45,[1.35,1.75,12.4],[1.15,1.3,4],46,[1.4,1.7,11.4],[1.25,1.3,4],44);
shot(e.ZOOM+.45,e.dont-.06,[5.4,12.0,2.9],[.35,0,-3.0],56,[6.6,11.2,2.0],[2.5,0,-4.6],55);
shot(e.dont-.06,e.take-.05,[1.4,1.7,11.4],[1.25,1.3,4],44,[1.45,1.6,10.2],[1.45,1.4,4],42);
const lz_=0;const v3=(a,b,u)=>new T.Vector3(...a.map((q,i)=>lerp(q,b[i],u)));
const pass=(v,t,a,b,stop)=>{// drive north along the street, slowest in the middle of the frame
 const u=(t-a)/(b-a);v.visible=u>-.15&&u<(stop?9:1.2);if(!v.visible)return;const w=2*u-1;const n=stop?lerp(-20,stop,1-Math.pow(1-cl(u),2.6)):-6.6+15*(.10*w+.9*Math.pow(w,7));pose(v,0,n,0,0,n)};
const NF=P1.findIndex(p=>{const dx=PATH.bol[0]-p[0],dn=PATH.bol[1]-p[1];return p[1]>-3&&dx*Math.sin(p[2])+dn*Math.cos(p[2])<L-.1});
// ---------- the man: where he is, what he does, what he feels
const step=(t,a,d=.25)=>ez((t-a)/d),ST=1.214; // ST = metres per walk cycle
const wx=z=>3.2,SPOT=[3.12,2.5],HOME=[3.2,8.2],SH=1.62,SEE=7.1;
const feel=(t,list)=>{let a=list[0][1],b=a,u=0;for(const[k,m,d]of list)if(t>=k){a=b;b=m;u=step(t,k,d||.22);if(u>=1)a=m}const bl=t%3.1;MAN.face(a,b,u,bl<.16?Math.sin(bl/.16*Math.PI):0,MAN.eye||[0,0])};
// head and eyes turn to a point in the world
const look=(x,y,z,k=1)=>{const p=MAN.g.position,h=MAN.g.rotation.y;let w=Math.atan2(-(z-p.z),x-p.x)-h;w=Math.atan2(Math.sin(w),Math.cos(w));w=Math.max(-1.35,Math.min(1.35,w))*k;const v=Math.max(-.5,Math.min(.4,Math.atan2(y-1.75,Math.hypot(x-p.x,z-p.z))))*k;
 MAN.turn('Bip01_Spine2',[0,1,0],w*.18);MAN.turn('Bip01_Neck',[0,1,0],w*.3);MAN.turn('Bip01_Head',[0,1,0],w*.32);MAN.turn('Bip01_Head',[0,0,1],v*.6);MAN.eye=[w*.45,v*.5]};
const nOf=(t,a,b)=>{const u=(t-a)/(b-a),w=2*u-1;return-6.6+15*(.10*w+.9*Math.pow(w,7))};
const arm=(q,u,up,fo)=>{if(u<=0)return;const z=q=='L'?-1:1,B=['UpperArm','Forearm'].map(k=>MAN.bones[`Bip01_${q}_${k}`]),o=B.map(b=>b.quaternion.clone());MAN.aim(`Bip01_${q}_UpperArm`,`Bip01_${q}_Forearm`,[up[0],up[1],up[2]*z]);const A=B[0].quaternion.clone();B[0].quaternion.copy(o[0]).slerp(A,u);MAN.aim(`Bip01_${q}_Forearm`,`Bip01_${q}_Hand`,[fo[0],fo[1],fo[2]*z]);const F=B[1].quaternion.clone();B[1].quaternion.copy(o[1]).slerp(F,u)};
const lead=()=>{MAN.g.updateMatrixWorld(true);DOG.g.updateMatrixWorld(true);const h=new T.Vector3();MAN.bones.Bip01_R_Finger1.getWorldPosition(h);DOG.aimTie(h);const n=DOG.tie.getWorldPosition(new T.Vector3()),d=h.sub(n);DOG.lead.visible=true;DOG.lead.position.copy(n);DOG.lead.scale.x=d.length();DOG.lead.quaternion.setFromUnitVectors(new T.Vector3(1,0,0),d.normalize())};
const put=(x,z,h)=>{MAN.g.position.set(x,PY,z);MAN.g.rotation.y=h};
const WK='m_walk_neutral_01',IDL='m_idle_neutral_01',TK='m_gestic_talk_neutral_01',NV='m_idle_nervous_01',CY=()=>MAN.clips[WK].d;
const walkAt=t=>16.4-1.22*(t-e.walk);
function actor(t,opening){
 MAN.g.visible=!opening&&!(t>=e.line-.05&&t<e.drag-.05);if(!MAN.g.visible)return;MAN.eye=[0,0];
 if(t<e.v1-.05){ // strolling; something catches his eye
  const z=walkAt(t);put(wx(z),z,Math.PI/2);MAN.play([[WK,(16.4-z)/ST*CY(),1]]);const u=step(t,7.55,.5);look(wx(z)-1.6,1.0,z+1.1,u);feel(t,[[0,'neutral'],[7.6,'curious',.35]])}
 else if(t<e.follow-.05){ // watching the scraped cars go by
  put(3.1,SEE,Math.PI);MAN.play([[IDL,t,1]]);
  const c=t<12.3?nOf(t,e.v1-.6,e.v2+.3):t<14.35?nOf(t,e.v2-.35,e.v3+.25):-6.0;const z0=t<9.4?Math.min(-c-1.2,13):Math.max(-6,Math.min(13,-c-1.2));look(0,.9,lerp(z0,6.4,t>14.35?step(t,14.35,.4):0),t<12.55||t>13.3?.85:.5);
  if(t>12.5&&t<13.35)MAN.turn('Bip01_Head',[1,0,0],.16*step(t,12.55,.3));if(t>e.why){MAN.turn('Bip01_Spine',[0,0,1],-.22*step(t,e.why,.6));MAN.turn('Bip01_Head',[1,0,0],.18*step(t,e.why+.2,.4))}
  feel(t,[[0,'curious'],[10.35,'surprised'],[12.45,'curious'],[13.55,'surprised',.18],[e.why-.1,'curious',.3]])}
 else if(t<e.dog-.05){
  if(t<e.clue-.09){const z=5.65-1.22*(t-e.follow);put(3.15,z,Math.PI/2);MAN.play([[WK,(16.4-z)/ST*CY(),1]]);look(0,1,z-2,.6);feel(t,[[0,'curious']])}
  else{put(...SPOT,SH);MAN.play([[IDL,t+3,1]]);const cl_=t<e.front;look(PATH.bol[0],cl_?1.3:.9,-PATH.bol[1],.9);
   if(cl_)arm('R',step(t,e.clue+.2,.3),[.75,-.35,.12],[.95,.05,-.1]);
   if(t>e.HIT&&t<e.lift){const k=step(t,e.HIT,.15)*(1-step(t,32.35,.4));arm('L',k,[.5,-.6,.35],[.35,.9,-.3]);arm('R',k,[.5,-.6,.35],[.35,.9,-.3]);MAN.turn('Bip01_Head',[1,0,0],.2*step(t,32.5,.3))}
   feel(t,[[0,'curious'],[e.clue+.05,'surprised',.18],[e.front,'curious'],[e.HIT-.02,'scared',.1],[31.95,'surprised',.1],[32.42,'curious',.3],[e.lift,'surprised'],[e.steer,'curious']])}}
 else if(t<e.line-.05){ // the dog that won't walk, dragged round the corner
  const s=lerp(2.75,6.9,(t-e.dog+.05)/(e.line-e.dog)),p=CORN[Math.floor(s*100)];put(p[0],p[1],p[2]);MAN.play([[WK,s/ST*CY(),1]]);MAN.turn('Bip01_Spine',[0,0,1],-.16);arm('R',1,[-.55,-.75,.3],[-.75,-.5,.1]);look(p[3],.2,p[4],.75);feel(t,[[0,'uneasy']]);
  V.visible=aR.visible=aB.visible=false;DOG.g.visible=true;DOG.pose('lie');DOG.g.position.set(p[3],PY,p[4]);DOG.g.rotation.set(0,p[5]+.05*Math.sin(t*11),0);lead()}
 else if(t<e.fast-.08){put(...SPOT,SH);MAN.play([[IDL,t+3,1]]);const p=V.position;look(p.x,.9,p.z,.9);feel(t,[[0,'surprised'],[e.fix,'curious'],[e.miss,'happy']])}
 else if(t<e.take-.05){ // the bad idea, the fast car, the plea
  put(...HOME,-1.79);MAN.play([[NV,t+2,.25],[IDL,t,.75]]);const Zc=22-(t-e.ZOOM+.05)*46-1.5,z=t-e.ZOOM;
  const q=step(t,e.ZOOM-.42,.2),r=step(t,e.dont-.3,.05);if(z<-.42)look(2.84,1.9,HOME[1]+2.45,.95);else if(!r)look(0,1.1,Math.max(-9,Math.min(20,Zc)),.95);else{look(2.34,1.66,HOME[1]+2.85,.9);MAN.turn('Bip01_Head',[0,1,0],.2*Math.sin((t-e.dont)*9))}
  const k=step(t,e.ZOOM-.2,.16);if(k){arm('L',k,[.42,-.7,.35],[.4,.9,.05]);arm('R',k,[.42,-.7,.35],[.4,.9,.05]);if(!r){MAN.g.position.x+=.10*k;MAN.turn('Bip01_Spine',[0,0,1],.16*k)}}
  feel(t,[[0,'curious'],[67.15,'cheeky',.3],[e.ZOOM-.45,'surprised',.12],[e.ZOOM-.18,'scared',.12]])}
 else{ // calm again, the dog beside him
  put(...HOME,-2.01);MAN.play([[IDL,t,.55],[TK,t-e.take+4,.45]]);arm('R',1,[.25,-1,.2],[.55,-.55,.15]);if(t>e.take3)arm('L',step(t,e.take3,.25),[.5,-.45,.35],[.25,1,.05]);look(2.29,1.7,HOME[1]+4.05,.9);
  feel(t,[[0,'worried'],[e.take+.35,'happy',.5]]);DOG.g.visible=true;DOG.pose('sit');DOG.g.position.set(2.92,PY,HOME[1]+.75);DOG.g.rotation.set(0,-1.99,0);lead()}
}
// cameras that belong to him
const V_3=(a,b,u)=>a.map((q,i)=>lerp(q,b[i],u));
const TRACK=[
 [e.walk-.05,7.42,(u,t)=>{const z=walkAt(t);return[[1.6,3.1,z+7.2-.5*u],[1.8,2.75,z-20],60]}],
 [7.42,e.v1-.05,(u,t)=>{const z=walkAt(t);return[[2.5,1.72,z-1.65+.25*u],[wx(z)+.03,1.6,z],35-3*u]}],
 [12.5,13.34,u=>[[1.88-.06*u,1.72,SEE-.33],[3.02,1.66,SEE],35-4*u]],
 [e.follow-.05,e.clue-.09,(u,t)=>{const z=5.65-1.22*(t-e.follow);return[[1.5,2.75,z+4.9-.6*u],[2.45,1.25,z],50]}],
 [e.clue-.09,e.clue+1.12,u=>[[SPOT[0]-.55+.05*u,1.72,SPOT[1]-1.65],[SPOT[0]-.03,1.6,SPOT[1]],37-4*u]],
 [31.97,e.lift-.05,u=>[[SPOT[0]-.5+.05*u,1.72,SPOT[1]-1.5],[SPOT[0]-.02,1.64,SPOT[1]],34-4*u]],
 [e.dog-.05,e.line-.05,u=>[V_3([-.5,4.1,6.6],[-.7,4.0,3.4],u),V_3([3.2,.5,9.8],[2.9,.5,6.2],u),46]],
 [e.fast-.08,e.ZOOM+.45,u=>[[3.02,1.74,HOME[1]+2.5-.35*u],[3.11,1.6,HOME[1]],36-3*u]],
 [e.dont-.06,e.take-.05,u=>[[2.59,1.72,HOME[1]+2.1-.25*u],[3.16,1.63,HOME[1]],33-3*u]],
 [e.take-.05,e.END+1,u=>[[2.34,1.95,HOME[1]+4.2-.35*u],[2.96,1.3,HOME[1]],49.5-1.5*u]]];
function show(t){
 const T0=t,HERO=t<e.open2-.08;if(HERO)t=e.but+.7+t*.4;else if(t<e.walk-.05)t=e.cut+.95+t*1.2/e.walk;DOG.g.visible=DOG.lead.visible=false;
 for(const v of[V1,V2,V3,V])v.visible=false;for(const r of[F1,R1,F2,R2,RG])r.visible=false;aB.visible=aR.visible=aS.visible=false;
 V.userData.body.position.set(0,0,0);V.userData.body.rotation.set(0,0,0);V.userData.fresh.visible=false;for(const v of mats)v.userData.u.uGlow.value.set(0,0,0);
 DG.g.visible=false;let shake=0;const glow=(k,c,a)=>k.w.material.userData.u.uGlow.value.set(c).multiplyScalar(a),tint=()=>{};
 if(t<e.follow-.05){pass(V1,t,e.v1-.6,e.v2+.3);pass(V2,t,e.v2-.35,e.v3+.25);pass(V3,t,e.v3-.7,e.v3+1.0,-6.7)
  if(t>e.why){aS.visible=true;aS.position.set(1.02,1.0+.06*Math.sin(t*9),6.0);aS.rotation.y=Math.PI/2;aS.scale.setScalar(.6*ez((t-e.why)/.25))}}
 const V_=V.userData,setTracks=(a,b,i)=>{a.userData.set(i);b.userData.set(i)};
 if(t>=e.follow-.05&&t<e.lift-.05){V.visible=true;let i;if(t<e.front)i=lerp(0,NF-70,1-Math.pow(1-cl((t-e.follow)/(e.front-e.follow)),1.25));else if(t<e.back)i=lerp(NF-70,NF+110,cl((t-e.front)/(e.back-e.front)));else i=lerp(NF+110,IC,Math.pow(cl((t-e.back)/(e.HIT-e.back)),.9));
  onPath(V,P1,i);if(t>e.front-.2){setTracks(F1,R1,i)}
  if(t>e.front&&t<e.back)glow(V_.W4[3],BLU,.35);if(t>e.back)glow(V_.W4[1],REDc,.4);
  const h=t-e.HIT;V_.fresh.visible=h>-.02;if(h>0&&h<.5)shake=(1-h/.5)}
 const h=t-e.HIT;deb.forEach((m,i)=>{m.visible=h>0&&h<.95;if(m.visible){const a=i*2.4,s=1+.9*((i*37)%10)/10;m.position.set(PATH.bol[0]+Math.cos(a)*s*h*1.3,.95+h*(2+s)-4.5*h*h,-PATH.bol[1]+Math.sin(a)*s*h*1.3);m.position.y=Math.max(.15,m.position.y);m.rotation.set(h*9+i,h*7,i)}});
 if(t>=e.lift-.05&&t<e.fix-.05){V.visible=true;const up=ez((t-e.lift)/1.0)*(1-ez((t-e.drag+.1)/.5));V_.body.position.y=up*(t<e.stuck?2.35:t<e.cut?2.35+1.6*ez((t-e.stuck+.3)/.3):6);V_.body.visible=!(t>=e.line-.05&&t<e.drag-.05);V_.fresh.visible=true;V_.body.rotation.x=.06*up*Math.sin(t*2);
  const wig=t>e.steer&&t<e.stuck?.5*Math.sin((t-e.steer)*7)*(1-ez((t-e.stuck+.3)/.3)):0;let i=IC;
  if(t>=e.cut&&t<e.drag){const u=ez((t-e.cut)/(e.drag-e.cut-.35));i=lerp(IC-420,IC+60,u);setTracks(F1,R1,i);if(t>e.cut+1.1){glow(V_.W4[1],REDc,.4)}glow(V_.W4[3],BLU,.35)}
  else if(t>=e.drag){i=IC;setTracks(F1,R1,IC);glow(V_.W4[1],REDc,.4);aS.visible=t>e.drag+.7&&t<e.solve;{const q=lz(.32,.8,1.5+.08*Math.sin(t*9));aS.position.set(...q);aS.rotation.y=-2.4+Math.PI*0}aS.scale.setScalar(.7)}
  onPath(V,P1,i,t<e.cut?P1[IC][3]+wig:undefined);
  const near=(A,k)=>{const p=new T.Vector3();k.p.getWorldPosition(p);A.visible=true;A.position.set(p.x,.74+.07*Math.sin(t*9),p.z);A.rotation.y=.6;A.scale.setScalar(.75)};
  if(t>e.steer&&t<e.stuck){V.updateMatrixWorld(true);near(aB,V_.W4[3]);glow(V_.W4[3],BLU,.35);glow(V_.W4[2],BLU,.35)}
  if(t>=e.line-.05&&t<e.cut){V.updateMatrixWorld(true);DG.g.visible=true;const w=new T.Vector3();
   V_.W4.forEach((k,j)=>{k.p.getWorldPosition(w);const dx=DG.q.C[0]-w.x,dz=DG.q.C[1]-w.z,len=Math.hypot(dx,dz)*ez((t-e.line-.15-(j%2)*.1)/(e.meet-e.line+.55)),m=DG.lines[j];m.visible=len>.02;m.position.set(w.x,.96,w.z);m.rotation.y=-Math.atan2(dz,dx);m.scale.x=Math.max(.02,len)});
   const pz=cl((t-e.meet-.95)/.3);DG.dot.visible=pz>0;DG.dot.scale.setScalar(Math.max(.01,pz*(1+.5*Math.sin(pz*Math.PI))));
   DG.red.set(ez((t-e.closer-.1)/1.5));DG.blue.set(ez((t-e.closer-1.0)/1.5));glow(V_.W4[0],REDc,.4);glow(V_.W4[1],REDc,.4);glow(V_.W4[2],BLU,.35);glow(V_.W4[3],BLU,.35)}
  if(t>e.stuck&&t<e.line-.05){V.updateMatrixWorld(true);near(aR,V_.W4[1]);glow(V_.W4[1],REDc,.4);glow(V_.W4[0],REDc,.4)}}
 else V_.body.visible=true;
 if(t>=e.fix-.05&&t<e.fast-.08){V.visible=true;RG.userData.set(IC);const u=(t-e.fix)/(e.fast-e.fix);const i=lerp(150,P2.findIndex(p=>p[0]>3.1),1-Math.pow(1-cl(u*1.02),1.3));onPath(V,P2,i);setTracks(F2,R2,i)}
 if(t>=e.fast-.08){const z=t-(e.ZOOM-.05);V.visible=z>-.1&&z<.52;const n=-22+z*46;pose(V,0,n,0,0,n)}
 drift(t);
 actor(t,T0<e.walk-.05);
 gulls.forEach((g,i)=>{const a=t*.35+i*1.3;g.position.set(-14+i*5+3*Math.cos(a),9.5+i*1.1+.4*Math.sin(t+i),-14+i*2.2+3*Math.sin(a));g.rotation.y=-a;g.scale.setScalar(1.1);g.children[0].rotation.x=-.4*Math.sin(t*6+i);g.children[1].rotation.x=.4*Math.sin(t*6+i)});
 const s=shots.find(s=>t>=s[0]&&t<s[1])||shots.at(-1),u=ez((t-s[0])/(s[1]-s[0])*.92+.04);
 const tr=T0<e.walk-.05?null:TRACK.find(s=>t>=s[0]&&t<s[1]);let sp=v3(s[2],s[5],u),tg=v3(s[3],s[6],u),fv=lerp(s[4],s[7],u);if(tr){const q=tr[2]((t-tr[0])/(tr[1]-tr[0]),t);sp=new T.Vector3(...q[0]);tg=new T.Vector3(...q[1]);fv=q[2]}
 if(HERO){const h=window.HC||[[-5.0,6.5,8.6],[1.6,-.1,.8],46],k=1-.035*T0/2.3,b=new T.Vector3(...loc(...h[1]));sp=new T.Vector3(...loc(...h[0])).sub(b).multiplyScalar(k).add(b);tg=b;fv=h[2]}
 cam.position.copy(sp);if(!HERO&&T0<e.walk-.05){tg.x-=1.15;tg.z-=1.25}if(shake){cam.position.x+=.09*shake*Math.sin(t*95);cam.position.y+=.07*shake*Math.cos(t*113)}cam.fov=fv;cam.lookAt(tg);cam.updateProjectionMatrix();
 for(const A of[aB,aR,aS])A.rotation.y=Math.atan2(cam.position.x-A.position.x,cam.position.z-A.position.z);
 back.visible=cam.position.y<7&&(cam.position.x<4.6||cam.position.z<-2.9);
 const nx=t>=e.walk-.05&&t<e.follow-.05;NX.visible=nx;CW.rotation.y=nx?Math.PI/2:0;CW.position.set(nx?5.38:0,0,nx?59.9:0);if(nx)back.visible=true;SKY.uniforms.cl.value=nx?0:1;NR.visible=cam.position.x<3.9;S.fog.density=(nx?.003:.0045)*FX.far;S.fog.color.set(nx?'#8fbbe8':'#b9cbd8');
 sun.target.position.copy(tg);sun.position.copy(tg).add(new T.Vector3(12,17.5,13));
 V.userData.frame.visible=!V.userData.body.visible||V.userData.body.position.y>.01;{const near=tr&&fv<40;fill.intensity=near?1.5:0;fill.position.copy(cam.position).add(new T.Vector3(0,1.2,0));fill.target.position.copy(tg);pM.uniforms.amt.value=near?1.1:.22;pM.uniforms.foc.value=near?sp.distanceTo(MAN.g.position.clone().setY(1.6)):sp.distanceTo(tg);if(nx&&fv>58){pM.uniforms.amt.value=.05;pM.uniforms.foc.value=sp.distanceTo(MAN.g.position)}}window.fx_&&fx_(t,T0);draw()}
const RPc=PATH.P1[PATH.ic],lc=(f,r)=>[RPc[0]+Math.sin(RPc[2])*f+Math.cos(RPc[2])*r,-(RPc[1]+Math.cos(RPc[2])*f-Math.sin(RPc[2])*r)];
let back;const CX=2.41,CZ=-2.97;
{const x=CX+.27,z=CZ+.27,wall=new TX(WALL,1.9),cope=new TX(COPE,1.3),lawn=new TX(GRASS,2.2),path=new TX(PAVE,1.95);
 const post=await(async()=>{const g=await glb('d82c30f8'),L_=[];g.scene.traverse(m=>{if(m.isMesh){m.material.roughness=.95;L_.push([bake(m,new T.Matrix4().makeScale(.82,.86,.82).premultiply(new T.Matrix4().makeTranslation(0,.98,0))),patch(m.material)])}});return(x,z)=>L_.map(([a,m])=>{const q=new T.Mesh(a,m);q.position.set(x,0,z);q.castShadow=q.receiveShadow=true;CW.add(q);return q})})();
 const P0=post(x,z);post(x+2.5,z);
 // the wall steps back from the street to leave a pavement on the right; the post still stands out at the corner
 const XW=4.15,ZJ=1.4;wall.box(x,.48,(z+ZJ)/2+.1,.28,.74,ZJ-z+.08).box((x+XW)/2,.48,ZJ,XW-x+.28,.74,.28).box(XW,.48,ZJ+14.2,.28,.74,28.6).box(x+18,.48,z,30.4,.74,.28);for(let i=0;i<4;i++)cope.box(x,.88,z+.72+i*.98,.42,.09,.965);cope.box(x+.52,.88,ZJ,1.45,.09,.42);for(let i=0;i<29;i++)cope.box(XW,.88,ZJ+.29+i,.42,.09,.985);for(let i=0;i<30;i++)cope.box(x+3.3+i,.88,z,.985,.09,.42);
 lawn.box(x+16.2,.1,(z+ZJ)/2,32,.1,ZJ-z).box(XW+15,.1,ZJ+15,30,.1,30);path.box(x+1.25,.118,z+1.9,1.35,.1,3.6).box(x+3.25,.118,z+3.05,2.65,.1,1.3);for(const t of[wall,cope,lawn,path])t.mesh();
 const G=new B(),I='#17191c';for(let i=0;i<13;i++){const h=1.1+.24*Math.sin(i/12*Math.PI);G.cyl(x+.36+i*.148,.22+h/2,z,.011,.011,h,I,'y',0,8);G.add(new T.ConeGeometry(.022,.075,8).translate(x+.36+i*.148,.25+h,z),I)}for(const y of[.3,1.18])G.box(x+1.25,y,z,1.94,.035,.022,I);G.box(x+1.25,.76,z,.035,1.06,.03,I).sph(x+1.25,.8,z-.035,.026,'#b08d3c');CW.add(G.mesh({rough:.45,metal:.6}));
 // paint from other cars, left on the post
 const tex=sd=>{let s=sd;const r=()=>(s=(s*16807)%2147483647)/2147483647,c=document.createElement('canvas');c.width=512;c.height=512;const q=c.getContext('2d');for(let i=0;i<190;i++){q.globalAlpha=.25+.5*r();q.fillStyle=['#1f4f8f','#9c1d18','#d8cfb6','#1d2c55','#e6e6e2','#2b2d30','#1f4f8f','#d8cfb6'][i%8];const y=70+r()*r()*370,X=r()*190,w=50+r()*r()*270,h=.8+r()*r()*r()*15;q.beginPath();for(let j=0;j<=12;j++)q.lineTo(X+w*j/12,y-h*Math.sin(Math.PI*j/12)*(.4+.6*r()));for(let j=12;j>=0;j--)q.lineTo(X+w*j/12,y+h*Math.sin(Math.PI*j/12)*(.4+.6*r()));q.fill()}worn(q,r,5200,2.6);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return t};
 decal(P0,[x-.27,.80,z],[0,-Math.PI/2,0],[.56,.62,.3],tex(77),CW);decal(P0,[x,.80,z-.27],[0,Math.PI,0],[.56,.62,.3],tex(991),CW);
 // grass blades
 const bl=new T.BufferGeometry();bl.setAttribute('position',new T.Float32BufferAttribute([-.007,0,0,.007,0,0,.005,.5,.03,-.007,0,0,.005,.5,.03,-.004,.5,.03,-.004,.5,.03,.005,.5,.03,0,1,.12],3));bl.computeVertexNormals();for(let i=0;i<9;i++)bl.attributes.normal.setXYZ(i,0,1,.25);
 const n=26000,im=new T.InstancedMesh(bl,new T.MeshLambertMaterial({side:T.DoubleSide}),n),o=new T.Object3D(),c=new T.Color();for(let i=0;i<n;i++){let X,Z;do{X=x+.2+Math.pow(rnd(),1.3)*13;Z=z+.2+Math.pow(rnd(),1.2)*24}while((Math.abs(X-x-1.25)<.72&&Z<z+3.75)||(X>x+1.2&&X<x+4.6&&Math.abs(Z-z-3.05)<.68)||(X<XW+.2&&Z>ZJ-.2));o.position.set(X,.14,Z);o.rotation.set((rnd()-.5)*.5,rnd()*6.3,(rnd()-.5)*.5);o.scale.set(1.2,.07+.09*rnd(),1);o.updateMatrix();im.setMatrixAt(i,o.matrix);im.setColorAt(i,c.setHSL(.235+.05*rnd(),.42+.15*rnd(),.17+.13*rnd()))}im.receiveShadow=true;im.frustumCulled=false;CW.add(im);
 back=new T.Group();CW.add(back);let zz=-.5;for(const k of['65523e6f','8d8c5341','6b4c99fc']){const w=HM[k].w;place(k,7.6,zz+w/2,-Math.PI/2,back);zz+=w}
 back.traverse(o=>o.castShadow=false)}
// ---------- the handbrake turn: the nose points right, the locked back wheels slide out to the left
const puffT=(()=>{const c=document.createElement('canvas');c.width=c.height=128;const x=c.getContext('2d');let s=9;const r=()=>(s=(s*16807)%2147483647)/2147483647;for(let i=0;i<46;i++){const a=r()*6.3,d=r()*30,q=14+r()*18,X=64+Math.cos(a)*d,Y=64+Math.sin(a)*d,g=x.createRadialGradient(X,Y,0,X,Y,q);g.addColorStop(0,'rgba(255,255,255,.17)');g.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=g;x.fillRect(0,0,128,128)}return new T.CanvasTexture(c)})();
const DR=(()=>{const x0=.4,r=3.6,nc=1.2,bm=50*Math.PI/180,on=1.4,A=nc+9,arc=r*Math.PI/2,tot=A+arc+7,sm=(a,b,x)=>ez((x-a)/(b-a));
 const at=s=>{let x,n,th;if(s<A){x=x0;n=nc-A+s;th=0}else if(s<A+arc){th=(s-A)/r;x=x0+r-r*Math.cos(th);n=nc+r*Math.sin(th)}else{x=x0+r+s-A-arc;n=nc+r;th=Math.PI/2}
  const b=bm*sm(A+on,A+arc*.42+on+1.2,s)*(1-sm(A+arc*.72,A+arc+3.4,s)),h=th+b;return{x:x-L*Math.sin(h),n:n-L*Math.cos(h),h,b,th}};
 const S0=A-3.6,S1=tot,sOf=u=>S0+(S1-S0)*(u+.075*Math.sin(2*Math.PI*u)),a0=A+on+.25,a1=A+arc+2.6,N=110,wheelAt=(s,q)=>{const p=at(s);return[p.x+Math.cos(p.h)*q*TR/2,p.n-Math.sin(p.h)*q*TR/2,p]};
 const marks=[-1,1].map(q=>{const v=[];let pr;for(let i=0;i<=N;i++){const s=a0+(a1-a0)*i/N,a=wheelAt(s,q),c=wheelAt(s+.03,q);let dx=c[0]-a[0],dn=c[1]-a[1],l=Math.hypot(dx,dn)||1;const w=.13*Math.min(1,i/8,(N-i)/14)+.012,A_=[a[0]-dn/l*w,a[1]+dx/l*w],B_=[a[0]+dn/l*w,a[1]-dx/l*w];
   if(pr){const y=.011,P=(k)=>[k[0],y,-k[1]];v.push(...P(pr[0]),...P(pr[1]),...P(B_),...P(pr[0]),...P(B_),...P(A_))}pr=[A_,B_]}
  const G=new T.BufferGeometry();G.setAttribute('position',new T.Float32BufferAttribute(v,3));G.computeVertexNormals();const m=new B().add(G,'#121217',8).mesh();m.material.side=T.DoubleSide;m.castShadow=false;S.add(m);return m});
 const puffs=[];for(let i=0;i<34;i++){const m=new T.Sprite(new T.SpriteMaterial({map:puffT,color:i%2?'#e9eaec':'#d3d6da',transparent:true,depthWrite:false,rotation:i*1.7}));S.add(m);puffs.push(m)}
 return{at,sOf,a0,a1,N,marks,puffs,wheelAt}})();
function drift(t){const T0=e.ZOOM+.45,T1=e.dont-.06,D=T1-T0,u=(t-T0)/D;DR.puffs.forEach(m=>m.visible=false);DR.marks.forEach(m=>m.visible=false);if(u<0)return;
 const s=DR.sOf(Math.min(1,u)),g=cl((s-DR.a0)/(DR.a1-DR.a0));for(const m of DR.marks){m.visible=g>.01;m.geometry.setDrawRange(0,Math.floor(g*DR.N)*6)}
 if(u>=1)return;const p=DR.at(s);V.visible=true;pose(V,p.x,p.n,p.h,-.75*p.b+(p.th>0&&p.b<.12?.12:0)||0,s);
 const lock=cl(p.b/.12);for(const k of V.userData.W4)if(!k.x)k.w.rotation.z=-(lock>0?DR.a0:s)/.33;V.userData.body.rotation.x=-.10*Math.sin(p.b)/Math.sin(.87);V.rotation.y+=.012*lock*Math.sin(t*38);
 if(lock>0)for(const k of V.userData.W4)if(!k.x)k.w.material.userData.u.uGlow.value.set(REDc).multiplyScalar(.45*lock);
 // smoke left hanging where the back tyres were
 DR.puffs.forEach((m,i)=>{const q=i%2?1:-1,si=DR.a0+(DR.a1-.9-DR.a0)*(i>>1)/16;let lo=0,hi=1;for(let k=0;k<18;k++){const c=(lo+hi)/2;if(DR.sOf(c)<si)lo=c;else hi=c}const age=(u-lo)*D/.75;if(age<0||age>1)return;const a=DR.wheelAt(si,q);m.visible=true;m.position.set(a[0]-.25*age,.12+.75*age,-a[1]);m.scale.setScalar(.5+2.3*Math.sqrt(age));m.material.opacity=.55*Math.min(1,age*8)*(1-age)})}
window.photo=k=>{const o=shots.map(q=>q);show(k?e.follow+.3:e.why+.05);MAN.g.visible=false;aS.visible=aB.visible=aR.visible=false;gulls.forEach(g=>g.visible=false);
 if(k){V.visible=false;back.visible=true;for(const r of[F1,R1,F2,R2,RG])r.visible=false;cam.position.set(.1,1.55,-5.3);cam.lookAt(2.75,.98,-2.55);cam.fov=46}
 else{pose(V3,0,-6.7,0,0,0);V3.visible=true;V1.visible=V2.visible=false;back.visible=false;back.visible=true;cam.position.set(2.15,1.45,9.0);cam.lookAt(.72,.72,5.75);cam.fov=54}
 cam.updateProjectionMatrix();const tg=k?new T.Vector3(2,0,-3):new T.Vector3(0,1,6.5);sun.target.position.copy(tg);sun.castShadow=!k;sun.position.copy(tg).add(k?new T.Vector3(-7,11,-12):new T.Vector3(13,19,9));
 pM.uniforms.amt.value=0;draw();sun.castShadow=true;MAN.g.visible=true;gulls.forEach(g=>g.visible=true);return R.domElement.toDataURL('image/jpeg',.95)};
window.feet=t=>{MAN.g.visible=false;actor(t,t<e.walk-.05);if(!MAN.g.visible)return null;MAN.g.updateMatrixWorld(true);const v=new T.Vector3(),o=[];for(const b of['Bip01_L_Foot','Bip01_R_Foot','Bip01_L_Toe0','Bip01_R_Toe0','Bip01_Head']){MAN.bones[b].getWorldPosition(v);o.push([v.x,v.y,v.z])}if(DOG.g.visible)o.push([DOG.g.position.x,DOG.g.position.y,DOG.g.position.z]);DOG.g.visible=false;return o};
window.frame=t=>{show(t);return R.domElement.toDataURL('image/jpeg',.94)};window.EV=ev;
// ---------- the next street: where the cars drive on after the corner. Built in the walk's own coordinates (north = away);
// while it is on screen the corner set (CW) is turned so that it lies behind the man, one street back.
// Buildings on both sides with side streets between them, and the road runs dead straight to the horizon under a clear sky
const NX=new T.Group(),NR=new T.Group();NX.visible=false;S.add(NX);NX.add(NR);
{const LX=-2.22,RX=2.19,FXx=4.1,Z0=24.6,ZH=-125,ZF=-860,GAP=8,SP=1.0; // GAP: house to house across a side street, SP: its own narrow pavements
 const rd=new TX(ROAD,3.6),pv=new TX(PAVE,1.95),kb=new TX(KERB_,1.7),gr=new TX(GRASS,2.2),L=new B();
 // terraces: each house model drawn many times over; a side street follows every block
 const row=(blocks,x,ry,z,G,sh)=>{const M={},o=new T.Object3D(),gaps=[];for(let i=0;z>ZH;i++){for(const k of blocks[i%blocks.length]){const w=HM[k].w;if(k=='813d5deb'&&i==0)place(k,x,z-w/2,ry,G);else{o.position.set(x,.12,z-w/2);o.rotation.set(0,ry,0);o.updateMatrix();(M[k]??=[]).push(o.matrix.clone())}z-=w}gaps.push([z,z-GAP]);z-=GAP}
  for(const k in M)for(const[a,m]of HM[k].L){const q=new T.InstancedMesh(a,m,M[k].length);M[k].forEach((c,i)=>q.setMatrixAt(i,c));q.castShadow=sh;q.receiveShadow=true;q.frustumCulled=false;G.add(q)}return gaps};
 const gl=row([['9304c869','e837c48d','813d5deb','c833292d'],['9a6bbcb6','b75d4fbb'],['592cc589','6b4c99fc'],['e837c48d','9304c869'],['c833292d','8d8c5341']],-4.02,Math.PI/2,27,NX,true);
 const gr_=row([['8d8c5341','c833292d','e837c48d','b75d4fbb'],['9a6bbcb6','6b4c99fc'],['592cc589','e837c48d'],['65523e6f','c833292d'],['9304c869','8d8c5341']],FXx+.12,-Math.PI/2,31.8,NR,false);
 const run=(t,x,y,w,h,a,b)=>{for(let z=a;z>b+.01;z-=24){const l=Math.min(24,z-b);t.box(x,y,z-l/2,w,h,l)}};
 run(rd,(LX+RX)/2,-.05,RX-LX+.3,.1,Z0,ZF);gr.box(0,-.32,-430,900,.2,900);
 for(const[s,g]of[[-1,gl],[1,gr_]]){const kx=s<0?LX-.09:RX+.09,px=s<0?LX-1.75:RX+3.6,pw=s<0?3.2:7,ph=s<0?.12:.135,lines=z=>{if(s<0)for(const o of[.12,.26])L.box(LX+o,.004,(z[0]+z[1])/2,.07,.012,z[0]-z[1],'#d9a520',10)};
  let a=Z0;for(const[p,q]of[...g,[ZF,ZF]]){const e1=Math.max(ZF,p-(p>ZF?SP:0));run(pv,px,ph/2,pw,ph,a-.008,e1+.008);for(let z=a;z>e1+.02;){const l=Math.min(z>-70?.92:24,z-e1);kb.box(kx,.062,z-l/2,.18,.13,l-(z>-70?.012:0));z-=l}lines([a,e1]);
   if(p>ZF){const b=q+SP,m=(p+q)/2;rd.box(s*32.1,-.051,m,60.4,.1,e1-b+.1); // the side street, its kerbs and its narrow pavements
    for(const[z0,z1,zk]of[[p,e1,e1+.082],[b,q,b-.082]]){const x0=s<0?px-pw/2:px+pw/2;pv.box(x0+s*27,.06,(z0+z1)/2,54,.12,Math.abs(z0-z1));for(let i=0;i<14;i++)kb.box(kx+s*(.6+i*.92),.066,zk,.908,.142,.18)}a=b}}}
 for(const t of[rd,pv,kb,gr])t.mesh(NX);NX.add(L.mesh({rough:.8}));
 for(let zz=14.9;zz>ZH;zz-=11.5){let y=zz;for(const[p,q]of gl)if(y<p+.6&&y>q-.6)y=q-.9;for(const[a,m]of LAMP){const q=new T.Mesh(a,m);q.position.set(LX-.36,.1,y);q.rotation.y=Math.PI/2;q.receiveShadow=true;q.castShadow=!m.userData.glass;NX.add(q)}}
 window.GAPS=[gl,gr_]}
window.carPaint=h=>{const c=new T.Color(h);V.traverse(o=>{const u=o.isMesh&&o.material.userData.u;if(u&&u.uPaint&&u.uPaint.value.w>0){u.uPaint.value.set(c.r,c.g,c.b,1);if(window.carMetal!=null)o.material.metalness=window.carMetal}})};
window.seen=t=>{const r=R.render,d=R.domElement.toDataURL;let v=0;R.domElement.toDataURL=()=>'';R.render=(s,c)=>{if(s!==S||v)return;const b=V.userData.body;let q=b,ok=true;for(;q;q=q.parent)if(!q.visible)ok=false;if(!ok)return;S.updateMatrixWorld();c.updateMatrixWorld();const f=new T.Frustum().setFromProjectionMatrix(new T.Matrix4().multiplyMatrices(c.projectionMatrix,c.matrixWorldInverse));if(f.intersectsBox(new T.Box3().setFromObject(b)))v=1};try{frame(t)}finally{R.render=r;R.domElement.toDataURL=d}return v};
window.pick=(x,y)=>{const r=new T.Raycaster();r.setFromCamera(new T.Vector2(x/540-1,1-y/960),cam);const h=r.intersectObject(V.userData.body,true)[0];window.HITP=h&&h.point.clone();return h?h.point.toArray():null};
window.where=()=>{const q=HITP.clone().project(cam);return[(q.x+1)*540,(1-q.y)*960]};

window.eye=(p,q,f)=>{NX.visible=false;CW.rotation.y=0;CW.position.set(0,0,0);back.visible=true;cam.position.set(...p);cam.fov=f;cam.updateProjectionMatrix();cam.lookAt(...q);cam.updateMatrixWorld();sun.target.position.set(q[0],0,q[2]);pM.uniforms.amt.value=0;draw();return R.domElement.toDataURL("image/jpeg",.94)};
window.DBG={HM,S,T,CW,NX};

// ---------- crash debris, leaves and smoke. Stone, paint flakes and leaf were modelled in Blender (bl/chips.py)
const CHP={};(await GL.loadAsync('chips.glb')).scene.traverse(m=>{if(m.isMesh)CHP[m.name]=m.geometry});
let sr=4242;const rr=()=>(sr=(sr*16807)%2147483647)/2147483647;const O3=new T.Object3D(),C3=new T.Color();
deb.forEach(m=>m.scale.setScalar(0));
const HITS=(()=>{const P=[],M={};const add=(k,mt,n,f)=>{const im=new T.InstancedMesh(CHP[k],mt,n);im.castShadow=im.receiveShadow=true;im.frustumCulled=false;im.visible=false;S.add(im);const a=[];for(let i=0;i<n;i++)a.push(f(i,im));P.push({im,a})};
 const st=new T.MeshStandardMaterial({color:'#8d8a84',roughness:.95}),pt=new T.MeshStandardMaterial({color:'#d9cba8',roughness:.35,side:T.DoubleSide});
 // the car's side meets the post's west face: debris flies out towards the road and the camera
 const f=(s0,s1,v,dr)=>(i,im)=>{const a=Math.PI*(.62+.95*rr()),sp=v*(.35+rr()),l=.72+.35*rr();im.setColorAt(i,C3.setHSL(.1,.05*rr(),.55+.4*rr()));return{a,sp,y:l,vy:.6+2.6*rr(),s:s0+(s1-s0)*rr()**2.5,r:[rr()*6,rr()*6,rr()*6],w:[(rr()-.5)*22,(rr()-.5)*22,(rr()-.5)*22],dr,d:rr()*.10}};
 for(let k=0;k<5;k++)add('stone'+k,st,26,f(.012,.10,2.2,0));add('flake',pt,60,f(.018,.06,1.9,2.2));
 return P})();
const bounce=(y,vy,t,dr)=>{const G=dr?4.2:9.81;let T0=(vy+Math.sqrt(vy*vy+2*G*(y-.01)))/G;if(t<T0)return[y+vy*t-G*t*t/2,1,0];let v=Math.sqrt(vy*vy+2*G*y)*(dr?0:.32),u=t-T0;for(let k=0;k<3&&v>.15;k++){const d=2*v/G;if(u<d)return[.01+v*u-G*u*u/2,1,0];u-=d;v*=.3}return[.012,0,u]};
// soft smoke puffs, lit from the sun's side and textured in code
const PUF=[0,1,2].map(k=>{const n=192,c=document.createElement('canvas');c.width=c.height=n;const x=c.getContext('2d'),I=x.createImageData(n,n);const h=(a,b)=>{const q=Math.sin(a*127.1+b*311.7+k*74.7)*43758.5453;return q-Math.floor(q)},N=(a,b)=>{const i=Math.floor(a),j=Math.floor(b),f=a-i,g=b-j,u=f*f*(3-2*f),v=g*g*(3-2*g);return(h(i,j)*(1-u)+h(i+1,j)*u)*(1-v)+(h(i,j+1)*(1-u)+h(i+1,j+1)*u)*v},F=(a,b)=>{let s=0,w=.5;for(let o=0;o<5;o++){s+=w*N(a,b);a*=2.03;b*=2.03;w*=.5}return s};
 const D=(X,Y)=>{const a=(X/n-.5)*2,b=(Y/n-.5)*2,r=Math.hypot(a,b);return Math.max(0,1-r*r*1.05)*Math.max(0,F(X/34+k*9,Y/34)*2.1-.45)};
 for(let Y=0;Y<n;Y++)for(let X=0;X<n;X++){const d=Math.min(1,D(X,Y)),s=Math.min(1,Math.max(0,.72+1.1*(d-D(X-9,Y+0)-(0))+.9*(d-D(X,Y-10)))),i=(Y*n+X)*4,l=150+105*s;I.data[i]=l;I.data[i+1]=l;I.data[i+2]=l*1.01;I.data[i+3]=255*Math.min(1,d*1.15)}x.putImageData(I,0,0);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;return t});
const mkP=(n,c)=>Array.from({length:n},(_,i)=>{const m=new T.Sprite(new T.SpriteMaterial({map:PUF[i%3],color:c,transparent:true,depthWrite:false}));m.visible=false;m.userData={a:rr(),b:rr(),c:rr(),d:rr()};S.add(m);return m});
const DUST=mkP(22,'#d9cfc0'),SMK=mkP(96,'#eceded');DR.puffs.forEach(m=>m.material.opacity=0);
// leaves: gathered along the kerbs (instanced) and a few drifting down
const lfM=patch(new T.MeshStandardMaterial({roughness:.8,side:T.DoubleSide}));lfM.vertexColors=false;for(const g of Object.values(CHP))g.setAttribute('aK',new T.BufferAttribute(new Float32Array(g.attributes.position.count),1));
const lc_=()=>C3.setHSL(.045+.075*rr(),.55+.3*rr(),.16+.22*rr());
const LF=(n,to,at)=>{const im=new T.InstancedMesh(CHP.leaf,lfM,n);for(let i=0;i<n;i++){const[x,y,z]=at(i);O3.position.set(x,y,z);O3.rotation.set((rr()-.5)*.7,rr()*6.3,(rr()-.5)*.7);O3.scale.setScalar(.045+.05*rr());O3.updateMatrix();im.setMatrixAt(i,O3.matrix);im.setColorAt(i,lc_())}im.castShadow=im.receiveShadow=true;im.frustumCulled=false;to.add(im);return im};
const cl_=()=>{const q=Math.floor(rr()*9);return q*3.7+rr()*rr()*2.4};
LF(520,CW,i=>i%5==0?[-1.6+rr()*3.6,.012,-7+rr()*34]:i%2?[-1.62+.24*rr()**2,.015,-6+cl_()]:[2.32-.0-.24*rr()**2,.015,-1.6+cl_()]);LF(620,NX,i=>i%6==0?[-2+rr()*4,.012,22-rr()*45]:i%2?[-2.12+.26*rr()**2,.015,22-cl_()*1.3]:[2.08-.26*rr()**2,.015,22-cl_()*1.3]);
const FALL=new T.InstancedMesh(CHP.leaf,lfM,26);{const a=[];for(let i=0;i<26;i++){FALL.setColorAt(i,lc_());a.push([rr(),rr(),rr(),rr(),rr()])}FALL.userData.a=a;FALL.frustumCulled=false;FALL.castShadow=true;S.add(FALL)}
function fx(t,T0){NOW=T0;const h=t-e.HIT,on=T0>=e.walk&&h>0&&t<e.lift+.2;
 for(const{im,a}of HITS){im.visible=on;if(!on)continue;a.forEach((p,i)=>{const q=Math.max(0,h-p.d),[y,mv,st]=bounce(p.y,p.vy,q,p.dr),tr=q-st,dist=p.sp*(p.dr?(1-Math.exp(-p.dr*tr))/p.dr:tr*(1-.12*tr))+.02;O3.position.set(PATH.bol[0]-.30+Math.cos(p.a)*dist,q>0?y:-5,-PATH.bol[1]+Math.sin(p.a)*dist);O3.rotation.set(p.r[0]+p.w[0]*tr*.5,p.r[1]+p.w[1]*tr*.5,p.r[2]+p.w[2]*tr*.5);O3.scale.setScalar(p.s);O3.updateMatrix();im.setMatrixAt(i,O3.matrix)});im.instanceMatrix.needsUpdate=true}
 DUST.forEach((m,i)=>{const u=m.userData,q=h-u.a*.16,L_=.8+.7*u.b,g=q/L_;m.visible=on&&q>0&&g<1;if(!m.visible)return;const an=Math.PI*(.5+1.1*u.c),d=.15+(.35+.7*u.d)*(1-Math.exp(-2.6*q));m.position.set(PATH.bol[0]-.32+Math.cos(an)*d,.55+.5*u.b+.28*q,-PATH.bol[1]+Math.sin(an)*d);m.scale.setScalar(.3+1.05*Math.sqrt(g));m.material.rotation=u.c*6+q*(u.a-.5);m.material.opacity=.42*Math.min(1,g*9)*(1-g)**1.4});
 // tyre smoke of the handbrake turn
 {const A=e.ZOOM+.45,D=e.dont-.06-A,u=(t-A)/D;SMK.forEach((m,i)=>{m.visible=false;if(u<=0||u>=1)return;const q=i%2?1:-1,w=m.userData,si=DR.a0+(DR.a1-.7-DR.a0)*((i>>1)+w.a*.8)/48;let lo=0,hi=1;for(let k=0;k<16;k++){const c=(lo+hi)/2;if(DR.sOf(c)<si)lo=c;else hi=c}const s=(u-lo)*D,L_=.75+.55*w.b,g=s/L_;if(s<0||g>1)return;const a=DR.wheelAt(si,q);m.visible=true;m.position.set(a[0]-(.35+.3*w.c)*s+(w.d-.5)*.35,.14+(.45+.6*w.c)*s,-a[1]+(w.b-.5)*.35+.2*s);m.scale.setScalar(.38+1.75*Math.sqrt(g)*(.7+.6*w.d));m.material.rotation=w.a*6.3+(w.c-.5)*1.6*s;m.material.opacity=.50*Math.min(1,g*7)*(1-g)**1.25})}
 // drifting leaves around the camera's target
 {const c=sun.target.position;FALL.userData.a.forEach((p,i)=>{const T_=5+4*p[3],q=((T0/T_+p[0])%1),y=5.2*(1-q);O3.position.set(c.x+(p[1]-.5)*9+.5*Math.sin(T0*1.3+i)+.6*q,y+.02,c.z+(p[2]-.5)*11+.4*Math.cos(T0*1.1+i*2));if(O3.position.distanceTo(cam.position)<4.2)O3.position.y=-9;O3.rotation.set(T0*(1+p[4])+i,T0*.8+i*2,Math.sin(T0*2+i));O3.scale.setScalar(.055+.035*p[4]);O3.updateMatrix();FALL.setMatrixAt(i,O3.matrix)});FALL.instanceMatrix.needsUpdate=true;FALL.visible=cam.position.y<3.4&&cam.fov>40}
 // lamps: brake lights while the driver slows down, side lights otherwise
}
// what the cars mirror: the real street around the corner, captured once
if(FX.refl>0){const hid=[V1,V2,V3,V,MAN.g,DOG.g,DOG.lead,F1,R1,F2,R2,RG,aB,aR,aS,DG.g],was=hid.map(o=>o.visible);hid.forEach(o=>o.visible=false);NX.visible=false;back.visible=true;const cr=new T.WebGLCubeRenderTarget(256,{type:T.HalfFloatType}),cc=new T.CubeCamera(.2,900,cr);cc.position.set(.2,1.25,1.2);S.add(cc);sun.target.position.set(0,0,0);sun.position.set(12,17.5,13);cc.update(R,S);const env=new T.PMREMGenerator(R).fromCubemap(cr.texture).texture;S.remove(cc);for(const m of CARM){m.envMap=env;m.envMapIntensity=1.25*FX.refl}hid.forEach((o,i)=>o.visible=was[i])}

window.fx_=fx;window.ready=true;
