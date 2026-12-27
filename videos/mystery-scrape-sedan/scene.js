import * as T from 'three';
import {loadMan} from './man.js';
import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js';
const J=async f=>(await fetch(f)).json();
const {ev,caps}=await J('ev.json'),PATH=await J('path.json');
const Q=new URLSearchParams(location.search),SS=+(Q.get('ss')||1),W=1080,H=1920;
const R=new T.WebGLRenderer({antialias:false,preserveDrawingBuffer:true});R.setSize(W*SS,H*SS,false);R.setPixelRatio(1);document.body.append(R.domElement);
R.shadowMap.enabled=true;R.shadowMap.type=T.PCFShadowMap;
const S=new T.Scene(),cam=new T.PerspectiveCamera(50,W/H,.2,900);
let ID=1;const nid=()=>(ID=(ID*73+31)%1021)/1021+.0004;
// ---------- comic material: 3 light steps, painted texture, second output for ink lines
const ramp=new T.DataTexture(new Uint8Array([120,120,215,255,255].flatMap(v=>[v,v,v,255])),5,1);ramp.minFilter=ramp.magFilter=T.NearestFilter;ramp.needsUpdate=true;
const mats=[];
function mat(o={}){
  const m=new T.MeshToonMaterial({vertexColors:!o.map,gradientMap:ramp,side:T.DoubleSide,...o.map?{map:o.map}:{}});
  m.userData.u={uId:{value:o.id||0},uGlow:{value:new T.Color(0,0,0)},uFlat:{value:0},uTint:{value:new T.Color(1,1,1)}};
  m.onBeforeCompile=s=>{Object.assign(s.uniforms,m.userData.u);
   s.vertexShader=s.vertexShader.replace('#include <common>',`#include <common>
    attribute float aK;attribute float aI;varying float vK;varying float vI;varying vec3 vO;varying vec3 vNo;varying vec3 vVN;varying float vD;`)
    .replace('#include <project_vertex>','#include <project_vertex>\nvK=aK;vI=aI;vO=position;vNo=normal;vVN=normalMatrix*normal;vD=-mvPosition.z;');
   s.fragmentShader=s.fragmentShader.replace('#include <common>',`#include <common>
    layout(location=1) out highp vec4 gB;varying float vK;varying float vI;varying vec3 vO;varying vec3 vNo;varying vec3 vVN;varying float vD;
    uniform float uId,uFlat;uniform vec3 uGlow,uTint;
    float h2(vec2 p){p=fract(p*vec2(.1031,.1030));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x);}
    float n2(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y);}
    float fb(vec2 p){return n2(p)*.55+n2(p*2.3+7.)*.3+n2(p*5.1+3.)*.15;}
    float ln(float x,float w){float a=abs(fract(x)-.5);float f=fwidth(x);return smoothstep(.5-w-f,.5-w+f*.2,a);}`)
    .replace('#include <color_fragment>',`#include <color_fragment>
     vec3 an=abs(vNo);vec2 q=an.y>.6?vO.xz:(an.x>an.z?vO.zy:vO.xy);int K=int(vK+.5);
     float m=fb(q*1.3+vI*50.);float far=clamp(1.-vD/60.,0.,1.);
     if(K!=8)diffuseColor.rgb*=uTint;
     if(K<=2)diffuseColor.rgb*=.90+.2*m;
     if(K==1){vec2 g=vec2(q.x/1.1,q.y/.8+.5*step(1.,mod(floor(q.x/1.1),2.)));float l=max(ln(g.x,.012),ln(g.y,.016));diffuseColor.rgb*=(.93+.14*h2(floor(g)))*(1.-.5*l);}
     if(K==2){vec2 g=vec2(q.x/.42+.5*mod(floor(q.y/.16),2.),q.y/.16);float s=step(.80,h2(floor(g)));float b=step(.62,fb(q*.5+vI*20.));diffuseColor.rgb*=1.-.10*s*b;float l=max(ln(g.x,.04),ln(g.y,.06));diffuseColor.rgb*=1.-.13*l*b*far;}
     if(K==3){float g=fb(q*vec2(1.,1.)*.8);diffuseColor.rgb*=g>.55?1.1:(g<.38?.88:1.);diffuseColor.rgb*=.95+.1*n2(q*9.);}
     if(K==4){float w=n2(vec2(q.x*.35,q.y*2.6));diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.55,.8,.86),smoothstep(.72,.76,w)*.7);}
     if(K==5){float d=fract((q.x+q.y*.8)*.55+vI*9.);diffuseColor.rgb*=.92+.28*step(.62,d)*step(d,.80)+.15*step(.86,d)*step(d,.9);}
     if(K==6){vec2 g=vec2(q.x/.5+.5*mod(floor(q.y/.28),2.),q.y/.28);diffuseColor.rgb*=(.9+.2*h2(floor(g)))*(1.-.25*max(ln(g.x,.03),ln(g.y,.05))*far);}
     if(K==7){diffuseColor.rgb*=.92+.16*fb(q*.6);diffuseColor.rgb*=.97+.06*n2(q*14.);}`)
    .replace('#include <opaque_fragment>',`if(K==8)outgoingLight=diffuseColor.rgb*.95;outgoingLight+=uGlow;
     #include <opaque_fragment>
     vec3 nn=normalize(vVN)*(gl_FrontFacing?1.:-1.);gB=vec4(nn.xy*(1.-uFlat),fract(vI+uId),vD);`)};
  mats.push(m);return m}
const col=h=>new T.Color(h);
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
 const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=4;const g=new T.PlaneGeometry(w,h),n=g.attributes.position.count;g.setAttribute('aK',new T.BufferAttribute(new Float32Array(n).fill(9),1));g.setAttribute('aI',new T.BufferAttribute(new Float32Array(n).fill(nid()),1));return new T.Mesh(g,mat({map:t}))}
let seed=5;const rnd=()=>{seed=(seed*16807)%2147483647;return seed/2147483647};
// ---------- world: x east, z = -north
const E=new B(),INK='#23262e';
// road + pavements
E.box(.35,-.05,11.7,4.1,.1,38.6,'#6a6d86',7,.31).box(16.65,-.05,-5.0,36.7,.1,5.2,'#6a6d86',7,.31).box(.35,-.052,-5,4.1,.1,5.4,'#6a6d86',7,.31);
const PAV='#d9c49c',KERB='#a99a86';
// inside corner (rounded)
{const bx=PATH.bol[0]-.28,by=PATH.bol[1]+.28,r=.85;
 const shp=(o,ex)=>{const s=new T.Shape();s.moveTo(bx+o,-30);s.lineTo(bx+o,by-o-r);s.absarc(bx+o+r,by-o-r,r,Math.PI,Math.PI/2,true);s.lineTo(35,by-o);s.lineTo(35,-30);const g=new T.ExtrudeGeometry(s,{depth:ex,bevelEnabled:false,curveSegments:14});g.rotateX(-Math.PI/2);return g};
 E.add(shp(0,.12),KERB,0);E.add(shp(.16,.135),PAV,1);E.add(shp(5.0,.19),'#8e7f70',0);E.add(shp(5.14,.24),'#7fc24b',3);}
E.box(-3.4,.06,11.7,3.4,.12,38.6,PAV,1).box(-1.78,.062,11.7,.18,.13,38.6,KERB);
E.box(14.9,.06,-9.2,40,.12,3.2,PAV,1).box(16.6,.062,-7.68,36.94,.13,.18,KERB);
for(const o of[.12,.26]){E.box(-1.69+o,.004,11,.07,.012,37,'#f5c93c',8);E.box(-1.69+o,.004,-3.6+o,.07,.012,7.8,'#f5c93c',8);E.box(17,.004,-7.59+o,37.4-o,.012,.07,'#f5c93c',8)}
for(let i=0;i<9;i++)E.box(5+i*2.4,.004,-5.1,1.2,.01,.1,'#eef0ee',8);
// houses facing +x (west row) or +z (north row)
function house(g,w,h,o){// local: front plane z=0, facing +z, x centred
 const d=5,c=o.c,tr=o.tr||'#f3e6c4';g.box(0,h/2,-d/2,w,h,d,c,o.blank?1:2);
 g.box(0,h+.08,.1,w+.12,.2,.5,tr);g.box(0,h-.22,.06,w,.1,.2,tr);
 const rh=1.7;g.poly([[-w/2-.05,h+.18,.25],[w/2+.05,h+.18,.25],[w/2+.05,h+rh,-d/2],[-w/2-.05,h+rh,-d/2]],o.r||'#5f6580',6);
 for(const s of[-1,1]){g.poly([[s*w/2,h+.18,.2],[s*w/2,h+rh,-d/2],[s*w/2,h+.18,-d]],c,2)}
 g.box(w/2-.5,h+1.5,-d/2+.4,.7,1.9,.9,'#b7835f',2);for(const q of[-.17,.17])g.cyl(w/2-.5+q,h+2.65,-d/2+.4,.09,.12,.45,'#c9683d');
 const n=o.n||2,fl=o.fl||2,y0=o.shop?3.75:1.5;
 for(let f=0;f<(o.shop?fl:fl+1);f++)for(let i=0;i<n;i++){
  if(!o.shop&&f==0&&(o.blank||i==(o.flip?n-1:0)))continue;
  const x=(i-(n-1)/2)*(w/n),y=y0+f*2.45,ww=1.05,wh=1.5;if(y+wh/2>h-.2)continue;
  g.box(x,y,.05,ww+.28,wh+.26,.1,tr);g.box(x,y,.08,ww,wh,.08,['#7fa3b8','#8fb0bd','#6f93ad'][Math.floor(rnd()*3)],5);
  const cu=['#c8463d','#e8a33d','#7a4f8d','#f2ead2','#3f8f8b'][Math.floor(rnd()*5)];for(const s of[-1,1])g.box(x+s*ww*.38,y,.1,ww*.22,wh,.06,cu,0);
  g.box(x,y,.13,ww,.07,.05,'#fff');g.box(x,y,.13,.05,wh,.05,'#fff');for(const s of[-1,1])g.box(x+s*ww/2,y,.13,.07,wh,.06,'#fff');for(const s of[-1,1])g.box(x,y+s*wh/2,.13,ww+.07,.07,.06,'#fff');
  g.box(x,y-wh/2-.16,.14,ww+.4,.1,.26,tr);
  if(rnd()>.5&&!(o.shop&&f==0)){g.box(x,y-wh/2+.02,.24,ww*.9,.2,.2,'#8a5236');for(let k=0;k<6;k++)g.sph(x-.4+k*.16,y-wh/2+.2,.25,.1,['#e2453c','#f6c93d','#e87ca0','#5aa33e'][k%4],0,1,1,1,6)}
 }
 if(o.shop){const s=o.shop;g.box(0,1.45,.06,w-.3,2.75,.14,s);g.box(.45,1.45,.12,w-1.75,1.75,.08,'#8db4c0',5);for(let i=0;i<4;i++)g.box(.45-(w-1.75)/2+i*(w-1.75)/3,1.45,.18,.08,1.8,.08,s);
  g.box(-w/2+.75,1.2,.13,.95,2.2,.08,INK);g.box(-w/2+.75,1.45,.17,.7,1.3,.06,'#8db4c0',5);
  const k=Math.round(w/.42);for(let i=0;i<k;i++)g.box(-w/2+.15+(i+.5)*(w-.3)/k,2.72,.62,(w-.3)/k,.07,1.15,i%2?'#fff6e2':s,0,undefined,0,.38);
  for(let i=0;i<8;i++){g.box(-.4+i*.33,.5,.55,.3,.42,.34,['#b5793f','#c98a49'][i%2]);for(let j=0;j<3;j++)g.sph(-.5+i*.33+j*.1,.76,.55,.09,o.goods||'#e8893b',0,1,1,1,6)}
 }else{const x=(o.flip?1:-1)*(w/n)/2*(n-1);g.box(x,1.25,.06,1.35,2.5,.12,tr);g.box(x,1.15,.12,1.0,2.15,.08,o.door||'#2f6f8f');g.box(x,2.05,.17,.7,.25,.04,'#8db4c0',5);g.sph(x+.36,1.1,.2,.05,'#f5c93c',0,1,1,1,6);g.box(x,.12,.4,1.5,.2,.5,'#c9b997')}
}
const place=(w,h,o,x,z,ry)=>{const g=new B();house(g,w,h,o);const m=new T.Matrix4().makeRotationY(ry).setPosition(x,0,z);for(const q of g.g){q.applyMatrix4(m);E.g.push(q)}
 if(o.sign){const s=sign(o.sign,w-.5,.55,o.shop,'#ffe9b0');const g2=new T.Group();s.position.set(0,3.13,.2);g2.add(s);g2.position.set(x,0,z);g2.rotation.y=ry;S.add(g2)}};
{let z=1.2;const row=[[4.6,7.9,{c:'#8fbf8b',shop:'#33519b',sign:'BOOKS',goods:'#d8433b'}],[4.0,8.6,{c:'#d9b98a',door:'#b23a34'}],[4.8,7.4,{c:'#e9a08c',shop:'#2c7a63',sign:'TOWN BAKERY',goods:'#e0a050'}],[4.1,8.9,{c:'#c9b48e',door:'#2f6f8f'}],[4.5,7.7,{c:'#9fc4d8',shop:'#b5402f',sign:'TOY SHOP',goods:'#cfd8dc'}],[4.2,8.4,{c:'#efd58d',door:'#4c7a3f'}],[4.6,7.8,{c:'#d99c86',shop:'#33519b',sign:'FLOWERS',goods:'#e87ca0'}]];
 for(const[w,h,o]of row){place(w,h,o,-3.3,z+w/2,Math.PI/2);z+=w}
 let x=1.6;for(const[w,h,o]of[[4.4,7.6,{c:'#efd58d',shop:'#8d3f55',sign:'TEA ROOM',goods:'#f0e0b0'}],[4.2,8.6,{c:'#9fc4d8',door:'#b23a34'}],[4.6,7.9,{c:'#e9a08c',door:'#2c7a63'}],[4.2,8.8,{c:'#d9b98a',door:'#33519b'}],[4.6,7.6,{c:'#8fbf8b',shop:'#b5402f',sign:'CAKES',goods:'#e0a050'}]]){place(w,h,o,x+w/2,-9.4,0);x+=w}}
// plain street: houses close off the outside of the corner
{let z=1.2;for(const[w,h,o]of[[3.54,8.3,{c:'#c98f74',door:'#33519b'}],[3.53,7.6,{c:'#e6cf9c',door:'#2c7a63'}],[3.53,8.5,{c:'#a9b9b0',door:'#b23a34'}]]){place(w,h,o,-3.3,z-w/2,Math.PI/2);z-=w}
 place(4.88,8.2,{c:'#d9a58c',door:'#4c7a3f'},-.85,-9.4,0)}
E.box(-20,-.3,-20,160,.2,160,'#8fa574',3);
// street furniture
const lamp=(x,z)=>{E.cyl(x,.35,z,.11,.15,.7,'#24463f').cyl(x,2.2,z,.05,.07,3.6,'#24463f').cyl(x,4.05,z,.2,.12,.12,'#24463f').cyl(x,4.33,z,.2,.13,.46,'#ffe79a','y',8,6);E.add(new T.ConeGeometry(.28,.26,6).translate(x,4.7,z),'#24463f')};
lamp(-2.05,4.6);lamp(-2.05,14.5);lamp(-2.0,-3.9);lamp(6.2,-8.0);lamp(14.5,-8.0);
// bunting over the street
const flag=['#e2453c','#f6c93d','#2f7fb5','#fff6e2','#4fa06a'];for(const z of[11.4,16.6,21.8]){let p;for(let i=0;i<=24;i++){const u=i/24,x=-3.3+u*8,y=6.1-1.1*Math.sin(Math.PI*u)+u*.4;if(p){const dx=x-p[0];E.box((x+p[0])/2,(y+p[1])/2,z,Math.hypot(dx,y-p[1]),.025,.025,INK,0,undefined,0,0,Math.atan2(y-p[1],dx));E.poly([[p[0]+.05,p[1]-.02,z],[x-.05,y-.02,z],[(x+p[0])/2,(y+p[1])/2-.42,z]],flag[i%5])}p=[x,y]}}
// foreground grass tufts, flowers
for(let i=0;i<420;i++){const x=7.9+rnd()*9,z=-1.5+(rnd())*26,h=.12+rnd()*.3;for(let j=0;j<3;j++){const a=rnd()*6;E.poly([[x-.03+j*.05,.24,z],[x+.03+j*.05,.24,z],[x+Math.cos(a)*.14+j*.05,.24+h,z+Math.sin(a)*.12]],['#5d9f36','#6fb440'][j%2],0,.5)}if(i%14==0){E.sph(x+.1,.42,z,.07,['#fff','#f6c93d','#e87ca0'][i%3],0,1,.6,1,7);E.cyl(x+.1,.32,z,.012,.012,.2,'#4d8a2d')}}
// bollards
const bol=(x,n,g=E)=>{g.cyl(x,.08,-n,.135,.135,.18,'#2a2d36','y',0,18).cyl(x,.55,-n,.09,.105,1.0,'#2a2d36','y',0,18).cyl(x,.2,-n,.125,.135,.18,'#2a2d36','y',0,18).cyl(x,.72,-n,.115,.115,.05,'#d9b44a','y',0,18).cyl(x,.98,-n,.12,.12,.06,'#d9b44a','y',0,18).sph(x,1.08,-n,.115,'#2a2d36')};
const env=E.mesh();S.add(env);
const Bm=new B();bol(0,0,Bm);const mainB=Bm.mesh();
const clouds=new T.Group();for(const[x,y,z,s]of[[-60,52,-120,1],[-95,66,-60,1.2],[-25,72,-140,1.1],[-110,48,-5,1],[-120,60,45,1.2]]){const b=new B(),i=nid();for(const[a,c,r]of[[0,0,7],[8,-1.5,5.5],[-8,-1.5,5.5],[3,3,5.5],[14,-3,3.5]])b.sph(a,c,0,r,'#fffdf6',8,1.2,.8,.5,14,i);const m=b.mesh();m.castShadow=false;m.position.set(x,y,z);m.scale.setScalar(s);m.lookAt(0,0,0);clouds.add(m)}S.add(clouds);
// ---------- van. local: x forward, y up, z to its right; origin = rear axle on the ground
const L=2.8,HWd=.9,TR=1.5;
function wheel(){const b=new B();b.cyl(0,0,0,.33,.33,.2,'#2b2d35','z',0,28).cyl(0,0,.0,.215,.215,.215,'#c9ced6','z',0,24).cyl(0,0,0,.07,.07,.24,'#8b93a1','z',0,12);for(let i=0;i<6;i++){const a=i*Math.PI/3;for(const s of[-1,1])b.box(Math.cos(a)*.13,Math.sin(a)*.13,s*.11,.05,.07,.02,'#555b68',0,undefined,0,0,a)}return b.mesh()}
function van(c,scar,stripe){
 const G=new T.Group(),body=new T.Group(),ch=new T.Group();G.add(ch,body);
 const s=new T.Shape();s.moveTo(-.85,.42);s.lineTo(-.43,.42);s.absarc(0,.35,.43,Math.PI-.16,.16,true);s.lineTo(L-.43,.42);s.absarc(L,.35,.43,Math.PI-.16,.16,true);s.lineTo(3.5,.42);s.quadraticCurveTo(3.6,.5,3.58,.9);s.quadraticCurveTo(3.5,1.1,2.95,1.2);s.lineTo(2.3,1.95);s.quadraticCurveTo(2.2,2.08,2.0,2.1);s.lineTo(-.7,2.1);s.quadraticCurveTo(-.85,2.08,-.85,1.9);
 const b=new B();b.add(new T.ExtrudeGeometry(s,{depth:1.68,bevelSize:.06,bevelThickness:.06,bevelSegments:2,curveSegments:16}).translate(0,0,-.84),c,0);
 const GL='#4f6d86',tz=.905;
 for(const q of[-1,1]){const z=q*tz;
  const pl=(pts,cc,k=0,o=0)=>b.poly(pts.map(p=>[p[0],p[1],z+q*o]),cc,k);
  pl([[1.35,1.28],[2.72,1.28],[2.2,1.88],[1.35,1.9]],GL,5,.004);
  const seam=(x,y,w,h)=>b.box(x,y,z,w,h,.012,'#30343e');seam(1.25,1.2,.01,1.5);seam(.45,1.2,.01,1.5);seam(2.62,.95,.01,.5);seam(-.1,1.42,1.05,.014);
  b.box(1.1,1.12,z+q*.02,.17,.045,.04,'#30343e').box(1.45,1.12,z+q*.02,.17,.045,.04,'#30343e');
  if(stripe)b.box(.2,1.72,z,1.75,.13,.012,stripe);
  b.box(1.4,.5,z,1.75,.13,.03,'#3a3e49');
  b.box(2.72,1.36,z+q*.12,.12,.24,.2,'#30343e');
 }
 b.poly([[2.98,1.215,-.74],[2.98,1.215,.74],[2.36,1.95,.68],[2.36,1.95,-.68]],GL,5);b.g.at(-1).translate(.012,.03,0);
 b.box(3.58,.52,0,.14,.22,1.74,'#3a3e49').box(-.87,.52,0,.14,.22,1.74,'#3a3e49');b.box(3.6,.72,0,.05,.13,.7,'#30343e');
 for(const q of[-1,1]){b.sph(3.5,.86,q*.66,.14,'#ffe79a',8,.7,.9,1.1,12);b.box(-.875,1.05,q*.82,.05,.42,.12,'#d8332c',8)}
 b.box(-.9,1.2,0,.02,1.5,.02,'#30343e').box(-.9,1.62,.4,.02,.5,.55,GL,5).box(-.9,1.62,-.4,.02,.5,.55,GL,5).box(-.93,.68,0,.02,.14,.5,'#f6e08a');
 if(scar){const z=.913,P=(a,cc,o)=>b.add(new T.ShapeGeometry((()=>{const h=new T.Shape(),v=a.map(p=>new T.Vector2(p[0],p[1]));h.moveTo(...a[0]);h.splineThru([...v.slice(1),v[0]]);return h})(),5).translate(0,0,z+o),cc,0);
  P([[-.05,.98],[-.62,.8],[-.72,.98],[-.55,1.06],[-.6,1.24],[-.36,1.14],[-.2,1.3],[0,1.12],[.2,1.18],[.42,1.08],[.72,1.12],[.86,.98],[.6,.9],[.52,.76],[.36,.88],[.2,.83]],'#8c929b',0);
  P([[.38,.98],[.36,1.05],[.66,1.09],[.78,1.0],[.58,.93],[.5,.84]],'#b8674a',.004);
  for(const[x,y,w,r]of[[-.35,1.02,.42,.2],[-.1,1.08,.35,-.1],[.1,.94,.5,.06],[-.45,.92,.2,.3],[-.2,.9,.3,.05],[-.55,1.0,.16,.1],[.25,1.1,.3,.02],[-.32,1.17,.2,.35],[.02,1.0,.6,-.02]])b.box(x,y,z+.006,w,.022,.006,'#e6e9ec',0,undefined,0,0,r);
  P([[-.52,1.1],[-.42,1.17],[-.28,1.1],[-.38,1.03]],'#5b616c',.004);P([[-.12,.98],[0,1.05],[.16,1.0],[.04,.93]],'#5b616c',.004)}
 body.add(b.mesh());
 // a fresh scrape that appears on impact
 let fresh=null;if(!scar){const f=new B(),z=.915,P=(a,cc,o)=>f.add(new T.ShapeGeometry((()=>{const h=new T.Shape(),v=a.map(p=>new T.Vector2(p[0],p[1]));h.moveTo(...a[0]);h.splineThru([...v.slice(1),v[0]]);return h})(),5).translate(0,0,z+o),cc,0);P([[.1,.9],[-.3,.8],[-.36,.98],[-.1,1.02],[.1,1.14],[.3,1.04],[.6,1.1],[.7,.98],[.45,.92],[.4,.78]],'#8c929b',0);f.box(.1,.98,z+.006,.5,.022,.006,'#e6e9ec');f.box(.2,1.04,z+.006,.3,.022,.006,'#e6e9ec');fresh=f.mesh();fresh.visible=false;body.add(fresh)}
 // chassis
 const f=new B();for(const q of[-1,1])f.box(1.4,.5,q*.42,4.2,.13,.09,'#e0a526');for(const x of[-.65,.55,1.4,2.1,3.4])f.box(x,.5,0,.1,.1,.84,'#e0a526');
 f.cyl(0,.35,0,.06,.06,1.3,'#59606e','z').sph(0,.35,0,.17,'#59606e').cyl(1.1,.44,0,.045,.045,2.0,'#8b93a1','x').box(2.25,.55,0,.5,.32,.36,'#6b7686').box(2.85,.72,0,.75,.5,.5,'#3f7d57').box(2.85,1.0,0,.6,.1,.3,'#c8463d');
 for(let i=0;i<4;i++)f.cyl(2.62+i*.15,1.08,0,.03,.03,.1,'#d9b44a');f.cyl(L,.35,0,.05,.05,1.2,'#59606e','z').box(3.3,.72,0,.08,.5,.8,'#2b2d35').cyl(.9,.34,.3,.09,.09,.8,'#a9b0bb','x').cyl(-.2,.36,.3,.03,.03,1.4,'#a9b0bb','x');
 for(const q of[-1,1])for(let i=0;i<4;i++)f.box(0,.44+i*.022,q*.42,1.2-i*.25,.018,.08,'#3a3e49');
 ch.add(f.mesh());const W4=[];for(const[x,z]of[[0,-1],[0,1],[L,-1],[L,1]]){const p=new T.Group(),w=wheel();w.scale.z=1;p.add(w);p.position.set(x,.33,z*(TR/2+.02));ch.add(p);W4.push({p,w,x,z})}
 G.userData={body,ch,W4,fresh};S.add(G);return G}
const V1=sedan('#f4f3ee',true),V2=sedan('#f2b83a',true),V3=sedan('#6fae8a',true),V=sedan('#f4f3ee',false);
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
const DOG=(()=>{const b=new B(),c='#c98d4e',d='#8a5a33',w='#fff1da';
 b.sph(0,.17,0,.24,c,0,1.65,.68,.95,18).sph(.2,.13,0,.17,w,0,1.2,.6,.9,14).sph(.52,.25,0,.17,c,0,1.05,.95,1,18).sph(.68,.2,0,.1,w,0,1.15,.75,1.05,14).sph(.78,.235,0,.04,INK,8);
 for(const q of[-1,1]){b.sph(.47,.24,q*.17,.1,d,0,.75,1.25,.45,12).sph(.625,.325,q*.075,.03,INK,8).box(.62,.362,q*.075,.075,.022,.075,d);
  b.cyl(.36,.06,q*.24,.055,.05,.36,c,'x').sph(.55,.06,q*.24,.065,w).cyl(-.52,.06,q*.17,.06,.05,.4,c,'x').sph(-.73,.06,q*.17,.065,w)}
 b.cyl(-.5,.17,0,.035,.02,.36,d,'x').cyl(.36,.22,0,.165,.165,.06,'#e2453c','x',0,18);const g=new T.Group();g.add(b.mesh());S.add(g);
 const lead=new B().box(.5,0,0,1,.028,.028,'#e2453c',8).mesh();S.add(lead);return{g,lead}})();
// the corner on the pavement: he walks round it, the dog slides after him and cuts it
const PY=.127,CORN=(()=>{const X=-2.42,Zc=-7.38,r=1.12,Z=Zc-r,st=.01,o=[];let dg=[X,-3.0];const A=Zc+4.4,arc=r*Math.PI/2;
 for(let s=0;s<9;s+=st){let x,z,h;const a0=4.4;if(s<a0){x=X;z=Zc+a0-s;h=Math.PI/2}else if(s<a0+arc){const a=(s-a0)/r;x=X+r*(1-Math.cos(a));z=Zc-r*Math.sin(a);h=Math.PI/2-a}else{x=X+r+s-a0-arc;z=Z;h=0}
  let dx=x-dg[0],dz=z-dg[1],l=Math.hypot(dx,dz);if(l>1.65)dg=[dg[0]+dx/l*(l-1.65),dg[1]+dz/l*(l-1.65)];o.push([x,z,h,dg[0],dg[1],Math.atan2(-(z-dg[1]),x-dg[0])])}return o})();
const gulls=[];for(let i=0;i<0;i++){const g=new T.Group();for(const s of[-1,1]){const w=new T.Group();w.add(new B().poly([[.12,0,0],[-.12,0,0],[-.05,.02,s*.75],[.05,.02,s*.7]],'#ffffff',8).mesh());g.add(w)}g.add(new B().sph(0,0,0,.12,'#fff',8,2,.8,.8,8).mesh());S.add(g);gulls.push(g)}
// debris
const deb=[];for(let i=0;i<16;i++){const m=new B().box(0,0,0,.09+.05*(i%3),.02,.06,['#f4f3ee','#f4f3ee','#8c929b','#f5c93c'][i%4]).mesh();S.add(m);deb.push(m)}
// ---------- light, buffers, ink pass
const sun=new T.DirectionalLight('#fff0d2',2.5);sun.position.set(13,17,9);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);Object.assign(sun.shadow.camera,{left:-15,right:15,top:15,bottom:-15,near:1,far:60});sun.shadow.bias=-.0006;sun.shadow.normalBias=.03;S.add(sun,sun.target);S.add(new T.HemisphereLight('#cfe4ff','#c9a987',1.25));
const RT=new T.WebGLRenderTarget(W*SS,H*SS,{count:2,type:T.HalfFloatType,minFilter:T.NearestFilter,magFilter:T.NearestFilter});
const pS=new T.Scene(),pC=new T.OrthographicCamera(-1,1,1,-1,0,1),pM=new T.ShaderMaterial({glslVersion:T.GLSL3,uniforms:{c:{value:RT.textures[0]},g:{value:RT.textures[1]},px:{value:new T.Vector2(1/W/SS,1/H/SS)},lw:{value:SS},hz:{value:.5},tl:{value:.4}},vertexShader:'out vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0,1);}',fragmentShader:`in vec2 v;out vec4 o;uniform sampler2D c,g;uniform vec2 px;uniform float lw,hz;
 float ed(vec2 d,vec4 m){vec4 a=texture(g,v+d*px),b=texture(g,v-d*px);float D=m.w;if(D<.01)D=999.;float A=a.w<.01?999.:a.w,Bq=b.w<.01?999.:b.w;
  float mn=min(A,Bq);float e=0.;e=max(e,step(.0008,abs(a.z-b.z))*step(.01,max(a.w,b.w)));
  vec3 na=vec3(a.xy,sqrt(max(0.,1.-dot(a.xy,a.xy)))),nb=vec3(b.xy,sqrt(max(0.,1.-dot(b.xy,b.xy))));e=max(e,smoothstep(.72,.55,dot(na,nb)));
  e=max(e,smoothstep(.035,.06,abs(A+Bq-2.*D)/min(D,mn)));return e*mix(1.,.28,clamp((mn-13.)/45.,0.,1.));}
 void main(){vec4 m=texture(g,v);vec3 k=texture(c,v).rgb;
  float dn=m.w<.01?200.:m.w;float w=lw*mix(1.45,.7,clamp((dn-5.)/22.,0.,1.));
  float e=max(max(ed(vec2(w,0),m),ed(vec2(0,w),m)),max(ed(vec2(w,w)*.7,m),ed(vec2(w,-w)*.7,m)));
  vec3 sky=mix(vec3(.80,.92,.95),vec3(.20,.53,.80),pow(clamp(v.y*1.15-.25,0.,1.),.8));if(m.w<.01)k=sky;else{k=mix(k,vec3(.62,.80,.90),clamp((m.w-28.)/190.,0.,.55));}
  k=mix(k,vec3(.035,.032,.05),e*.93);k=clamp(k,0.,1.);
  o=vec4(mix(k*12.92,1.055*pow(k,vec3(1./2.4))-.055,step(.0031308,k)),1.);}`});pS.add(new T.Mesh(new T.PlaneGeometry(2,2),pM));
// ---------- director
const P1=PATH.P1,P2=PATH.P2,IC=PATH.ic,e=ev;
const lz=(f,r,y)=>{const p=P1[IC];return[p[0]+Math.sin(p[2])*f+Math.cos(p[2])*r,y,-(p[1]+Math.cos(p[2])*f-Math.sin(p[2])*r)]};
const shots=[];// [t0,t1,posA,tgtA,fovA,posB,tgtB,fovB]
const shot=(...a)=>shots.push(a);
shot(-1,e.v1-.05,[.75,3.9,22],[1.0,2.7,4],50,[.8,2.9,18.8],[1.1,2.3,2],50);
shot(e.v1-.05,e.v2-.08,[7.6,3.6,8.4],[-.2,1.2,6.0],50,[7.8,3.3,6.2],[.1,1.05,5.8],46);
shot(e.v2-.08,e.v3-.08,[7.8,3.3,6.2],[.1,1.05,5.8],46,[7.5,3.2,5.8],[.1,1.0,5.8],46);
shot(e.v3-.08,e.why-.02,[7.5,3.2,5.8],[.1,1.0,5.8],46,[6.2,2.8,5.9],[.1,.95,5.9],45);
shot(e.why-.02,e.follow-.05,[6.2,2.8,5.9],[.1,.95,5.9],45,[3.9,2.0,6.1],[.6,.8,6.1],45);
shot(e.follow-.05,e.front-.1,[1.25,3.9,9.0],[1.35,.9,-1.5],50,[1.0,2.7,6.0],[1.75,.95,-2.6],48);
shot(e.front-.1,e.back,lz(7.9,2.5,2.0),lz(1.2,.7,.75),46,lz(7.0,2.5,1.8),lz(.9,.75,.7),45);
shot(e.back,e.HIT+.1,lz(-6.6,3.9,2.7),lz(-.2,.4,.7),50,lz(-5.3,3.55,2.2),lz(.3,.55,.8),48);
shot(e.HIT+.1,e.but-.1,lz(-5.3,3.55,2.2),lz(.3,.55,.8),48,lz(-4.9,3.5,2.15),lz(.4,.6,.85),48);
shot(e.but-.1,e.lift-.05,lz(-4.9,3.5,2.2),lz(.5,.6,.9),48,lz(-4.4,3.3,2.0),lz(.45,.7,.85),46);
shot(e.lift-.05,e.steer,lz(6.6,3.4,2.6),lz(1.5,.2,1.4),56,lz(7.6,3.4,3.4),lz(1.5,.2,1.5),56);
shot(e.steer,e.stuck,lz(7.6,3.4,3.4),lz(1.5,.2,1.5),56,lz(7.2,2.6,2.7),lz(2.6,.2,.6),44);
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
const wx=z=>-2.29-.16*Math.exp(-Math.pow((z-14.5)/.8,2)),SPOT=[-2.36,-1.35],HOME=[-2.36,6.35];
const feel=(t,list)=>{let a=list[0][1],b=a,u=0;for(const[k,m,d]of list)if(t>=k){a=b;b=m;u=step(t,k,d||.22);if(u>=1)a=m}const bl=t%3.1;MAN.face(a,b,u,bl<.16?Math.sin(bl/.16*Math.PI):0,MAN.eye||[0,0])};
// head and eyes turn to a point in the world
const look=(x,y,z,k=1)=>{const p=MAN.g.position,h=MAN.g.rotation.y;let w=Math.atan2(-(z-p.z),x-p.x)-h;w=Math.atan2(Math.sin(w),Math.cos(w));w=Math.max(-1.35,Math.min(1.35,w))*k;const v=Math.max(-.5,Math.min(.4,Math.atan2(y-1.75,Math.hypot(x-p.x,z-p.z))))*k;
 MAN.turn('Bip01_Spine2',[0,1,0],w*.18);MAN.turn('Bip01_Neck',[0,1,0],w*.3);MAN.turn('Bip01_Head',[0,1,0],w*.32);MAN.turn('Bip01_Head',[0,0,1],v*.6);MAN.eye=[w*.45,v*.5]};
const nOf=(t,a,b)=>{const u=(t-a)/(b-a),w=2*u-1;return-6.6+15*(.10*w+.9*Math.pow(w,7))};
const arm=(q,u,up,fo)=>{if(u<=0)return;const z=q=='L'?-1:1,B=['UpperArm','Forearm'].map(k=>MAN.bones[`Bip01_${q}_${k}`]),o=B.map(b=>b.quaternion.clone());MAN.aim(`Bip01_${q}_UpperArm`,`Bip01_${q}_Forearm`,[up[0],up[1],up[2]*z]);const A=B[0].quaternion.clone();B[0].quaternion.copy(o[0]).slerp(A,u);MAN.aim(`Bip01_${q}_Forearm`,`Bip01_${q}_Hand`,[fo[0],fo[1],fo[2]*z]);const F=B[1].quaternion.clone();B[1].quaternion.copy(o[1]).slerp(F,u)};
const lead=()=>{MAN.g.updateMatrixWorld(true);DOG.g.updateMatrixWorld(true);const h=new T.Vector3();MAN.bones.Bip01_R_Finger1.getWorldPosition(h);const n=new T.Vector3(.4,.24,0).applyMatrix4(DOG.g.matrixWorld),d=h.sub(n);DOG.lead.visible=true;DOG.lead.position.copy(n);DOG.lead.scale.x=d.length();DOG.lead.quaternion.setFromUnitVectors(new T.Vector3(1,0,0),d.normalize())};
const put=(x,z,h)=>{MAN.g.position.set(x,PY,z);MAN.g.rotation.y=h};
const WK='m_walk_neutral_01',IDL='m_idle_neutral_01',TK='m_gestic_talk_neutral_01',NV='m_idle_nervous_01',CY=()=>MAN.clips[WK].d;
const walkAt=t=>16.4-1.22*(t-e.walk);
function actor(t,opening){
 MAN.g.visible=!opening&&!(t>=e.line-.05&&t<e.drag-.05);if(!MAN.g.visible)return;MAN.eye=[0,0];
 if(t<e.v1-.05){ // strolling; something catches his eye
  const z=walkAt(t);put(wx(z),z,Math.PI/2);MAN.play([[WK,(16.4-z)/ST*CY(),1]]);const u=step(t,7.55,.5);look(wx(z)+1.6,1.0,z+1.1,u);feel(t,[[0,'neutral'],[7.6,'curious',.35]])}
 else if(t<e.follow-.05){ // watching the scraped cars go by
  put(HOME[0]+.02,HOME[1]+.45,0);MAN.play([[IDL,t,1]]);
  const c=t<12.3?nOf(t,e.v1-.6,e.v2+.3):t<14.35?nOf(t,e.v2-.35,e.v3+.25):-6.0;const z0=t<9.4?Math.min(-c-1.2,13):Math.max(-6,Math.min(13,-c-1.2));look(0,.9,lerp(z0,6.4,t>14.35?step(t,14.35,.4):0),t<12.55||t>13.3?.85:.5);
  if(t>12.5&&t<13.35)MAN.turn('Bip01_Head',[1,0,0],.16*step(t,12.55,.3));if(t>e.why){MAN.turn('Bip01_Spine',[0,0,1],-.22*step(t,e.why,.6));MAN.turn('Bip01_Head',[1,0,0],.18*step(t,e.why+.2,.4))}
  feel(t,[[0,'curious'],[10.35,'surprised'],[12.45,'curious'],[13.55,'surprised',.18],[e.why-.1,'curious',.3]])}
 else if(t<e.dog-.05){
  if(t<e.clue-.09){const z=3.75-1.22*(t-e.follow);put(-2.27,z,Math.PI/2);MAN.play([[WK,(16.4-z)/ST*CY(),1]]);look(0,1,z-2,.6);feel(t,[[0,'curious']])}
  else{put(...SPOT,.42);MAN.play([[IDL,t+3,1]]);const cl_=t<e.front;look(PATH.bol[0],cl_?1.3:.9,-PATH.bol[1],.9);
   if(cl_)arm('R',step(t,e.clue+.2,.3),[.75,-.35,.12],[.95,.05,-.1]);
   if(t>e.HIT&&t<e.lift){const k=step(t,e.HIT,.15)*(1-step(t,32.35,.4));arm('L',k,[.5,-.6,.35],[.35,.9,-.3]);arm('R',k,[.5,-.6,.35],[.35,.9,-.3]);MAN.turn('Bip01_Head',[1,0,0],.2*step(t,32.5,.3))}
   feel(t,[[0,'curious'],[e.clue+.05,'surprised',.18],[e.front,'curious'],[e.HIT-.02,'scared',.1],[31.95,'surprised',.1],[32.42,'curious',.3],[e.lift,'surprised'],[e.steer,'curious']])}}
 else if(t<e.line-.05){ // the dog that won't walk, dragged round the corner
  const s=lerp(2.75,6.9,(t-e.dog+.05)/(e.line-e.dog)),p=CORN[Math.floor(s*100)];put(p[0],p[1],p[2]);MAN.play([[WK,s/ST*CY(),1]]);MAN.turn('Bip01_Spine',[0,0,1],-.16);arm('R',1,[-.55,-.75,.3],[-.75,-.5,.1]);look(p[3],.2,p[4],.75);feel(t,[[0,'uneasy']]);
  V.visible=aR.visible=aB.visible=false;DOG.g.visible=true;DOG.g.position.set(p[3],PY,p[4]);DOG.g.rotation.set(0,p[5]+.05*Math.sin(t*11),0);lead()}
 else if(t<e.fast-.08){put(...SPOT,.42);MAN.play([[IDL,t+3,1]]);const p=V.position;look(p.x,.9,p.z,.9);feel(t,[[0,'surprised'],[e.fix,'curious'],[e.miss,'happy']])}
 else if(t<e.take-.05){ // the bad idea, the fast car, the plea
  put(...HOME,-1.35);MAN.play([[NV,t+2,.25],[IDL,t,.75]]);const Zc=22-(t-e.ZOOM+.05)*46-1.5,z=t-e.ZOOM;
  const q=step(t,e.ZOOM-.42,.2),r=step(t,e.dont-.3,.05);if(z<-.42)look(-2.0,1.9,8.8,.95);else if(!r)look(0,1.1,Math.max(-9,Math.min(20,Zc)),.95);else{look(-1.5,1.66,9.2,.9);MAN.turn('Bip01_Head',[0,1,0],.2*Math.sin((t-e.dont)*9))}
  const k=step(t,e.ZOOM-.2,.16);if(k){arm('L',k,[.42,-.7,.35],[.4,.9,.05]);arm('R',k,[.42,-.7,.35],[.4,.9,.05]);if(!r){MAN.g.position.x-=.10*k;MAN.turn('Bip01_Spine',[0,0,1],.16*k)}}
  feel(t,[[0,'curious'],[67.15,'cheeky',.3],[e.ZOOM-.45,'surprised',.12],[e.ZOOM-.18,'scared',.12]])}
 else{ // calm again, the dog beside him
  put(...HOME,-1.13);MAN.play([[IDL,t,.55],[TK,t-e.take+4,.45]]);arm('R',1,[.25,-1,.2],[.55,-.55,.15]);if(t>e.take3)arm('L',step(t,e.take3,.25),[.5,-.45,.35],[.25,1,.05]);look(-1.45,1.7,10.4,.9);
  feel(t,[[0,'worried'],[e.take+.35,'happy',.5]]);DOG.g.visible=true;DOG.g.position.set(-2.12,PY,7.1);DOG.g.rotation.set(0,-1.15,0);lead()}
}
// cameras that belong to him
const V_3=(a,b,u)=>a.map((q,i)=>lerp(q,b[i],u));
const TRACK=[
 [e.walk-.05,7.42,(u,t)=>{const z=walkAt(t);return[[-.75-.1*u,2.45,z+4.9-.5*u],[-1.72,1.62,z],48]}],
 [7.42,e.v1-.05,(u,t)=>{const z=walkAt(t);return[[-1.62,1.72,z-1.65+.25*u],[wx(z)-.05,1.6,z],35-3*u]}],
 [12.5,13.34,u=>[[-1.12+.06*u,1.72,HOME[1]+.12],[HOME[0]+.1,1.66,HOME[1]+.45],35-4*u]],
 [e.follow-.05,e.clue-.09,(u,t)=>{const z=3.75-1.22*(t-e.follow);return[[-.55,2.75,z+4.9-.6*u],[-1.25,1.25,z],50]}],
 [e.clue-.09,e.clue+1.12,u=>[[SPOT[0]+1.42-.1*u,1.72,SPOT[1]-1.0],[SPOT[0]+.1,1.6,SPOT[1]],37-4*u]],
 [31.97,e.lift-.05,u=>[[SPOT[0]+1.3-.12*u,1.72,SPOT[1]-.92],[SPOT[0]+.06,1.64,SPOT[1]],34-4*u]],
 [e.dog-.05,e.line-.05,u=>[V_3([1.9,5.0,-3.6],[2.3,5.2,-4.4],u),V_3([-2.1,.35,-6.5],[-1.2,.35,-7.9],u),44]],
 [e.fast-.08,e.ZOOM+.45,u=>[[-2.18,1.74,8.85-.35*u],[-2.27,1.6,HOME[1]],36-3*u]],
 [e.dont-.06,e.take-.05,u=>[[-1.75,1.72,8.45-.25*u],[-2.32,1.63,HOME[1]],33-3*u]],
 [e.take-.05,e.END+1,u=>[[-1.5,1.95,10.55-.35*u],[-2.12,1.3,HOME[1]],49.5-1.5*u]]];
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
  const near=(A,k)=>{const p=new T.Vector3();k.p.getWorldPosition(p);A.visible=true;A.position.set(p.x,.95+.07*Math.sin(t*9),p.z);A.rotation.y=.6;A.scale.setScalar(.75)};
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
 cam.position.copy(sp);if(!HERO&&T0<e.walk-.05){tg.x-=1.15;tg.z-=1.25}if(shake){cam.position.x+=.09*shake*Math.sin(t*95);cam.position.y+=.07*shake*Math.cos(t*113)}cam.fov=fv;cam.lookAt(tg);cam.updateProjectionMatrix();
 back.visible=!(t>=e.dog-.05&&t<e.line-.05)&&cam.position.y<7&&(cam.position.x<2.6||cam.position.z<-2.9);
 sun.target.position.copy(tg);sun.position.copy(tg).add(new T.Vector3(13,19,9));
 R.setRenderTarget(RT);R.setClearColor(0,0);R.clear();R.render(S,cam);R.setRenderTarget(null);R.render(pS,pC)}
function sedan(c,scar){
 const G=new T.Group(),body=new T.Group(),ch=new T.Group();G.add(ch,body);const GL='#4f6d86',b=new B();
 const s=new T.Shape();s.moveTo(-.93,.36);s.lineTo(-.42,.30);s.absarc(0,.33,.42,Math.PI,0,true);s.lineTo(L-.42,.30);s.absarc(L,.33,.42,Math.PI,0,true);s.lineTo(3.52,.30);s.quadraticCurveTo(3.66,.34,3.64,.58);s.quadraticCurveTo(3.6,.76,3.3,.80);s.lineTo(2.02,.94);s.lineTo(-.3,.96);s.lineTo(-.86,.93);s.quadraticCurveTo(-.99,.9,-.98,.7);s.lineTo(-.93,.36);
 b.add(new T.ExtrudeGeometry(s,{depth:1.68,bevelSize:.05,bevelThickness:.06,bevelSegments:3,curveSegments:18}).translate(0,0,-.84),c,0);
 const k=new T.Shape();k.moveTo(-.45,.93);k.lineTo(.1,1.34);k.quadraticCurveTo(.18,1.4,.34,1.415);k.quadraticCurveTo(.85,1.47,1.3,1.40);k.lineTo(2.12,.92);k.lineTo(-.45,.93);
 b.add(new T.ExtrudeGeometry(k,{depth:1.36,bevelSize:.03,bevelThickness:.05,bevelSegments:2,curveSegments:12}).translate(0,0,-.68),c,0);
 for(const q of[-1,1]){const z=q*.735,pl=(p,cc,k=0,o=0)=>b.poly(p.map(a=>[a[0],a[1],z+q*o]),cc,k);
  pl([[-.18,1.0],[.76,1.0],[.76,1.375],[.34,1.355],[.05,1.24]],GL,5,.006);pl([[.84,1.0],[1.86,1.0],[1.28,1.345],[.84,1.375]],GL,5,.006);
  const y=q*.905,seam=(x,h,yy)=>b.box(x,yy,y,.013,h,.012,'#30343e');seam(.8,.56,.65);seam(1.9,.56,.65);seam(.43,.22,.83);b.box(1.16,.36,y,1.48,.012,.012,'#30343e');
  b.box(.62,.80,y+q*.012,.17,.035,.035,'#30343e').box(1.7,.80,y+q*.012,.17,.035,.035,'#30343e').box(1.8,1.0,q*.87,.11,.11,.2,c);
  b.box(3.53,.66,q*.66,.2,.13,.32,'#ffe79a',8).box(-1.02,.76,q*.68,.08,.15,.36,'#d8332c',8)}
 b.poly([[2.1,.97,-.64],[2.1,.97,.64],[1.36,1.385,.56],[1.36,1.385,-.56]],GL,5);b.g.at(-1).translate(.035,.035,0);
 b.poly([[-.40,.985,-.62],[-.40,.985,.62],[.06,1.325,.56],[.06,1.325,-.56]],GL,5);b.g.at(-1).translate(-.045,.05,0);
 b.box(-1.035,.60,0,.03,.13,.5,'#f6e08a').box(3.655,.48,0,.03,.14,.8,'#30343e').box(-.99,.40,0,.04,.1,1.5,'#3a3e49');
 body.add(b.mesh());
 let fresh_;const mark=new B(),z=.906,P=(a,cc,o)=>mark.add(new T.ShapeGeometry((()=>{const h=new T.Shape(),v=a.map(p=>new T.Vector2(p[0],p[1]));h.moveTo(...a[0]);h.splineThru([...v.slice(1),v[0]]);return h})(),5).translate(0,0,z+o),cc,0);
 P([[.47,.5],[.45,.63],[.24,.79],[-.12,.79],[-.2,.86],[.2,.89],[.5,.84],[.78,.88],[1.0,.8],[1.36,.74],[1.12,.62],[1.0,.5],[.74,.56]],'#8c929b',0);
 fresh_=scar;if(scar)P([[.9,.6],[.84,.7],[1.1,.76],[1.24,.71],[1.05,.63]],'#b8674a',.004);
 for(const[x,y,w,r]of[[.55,.75,.5,.05],[.75,.66,.42,-.04],[.2,.84,.34,.03],[.62,.58,.22,.1],[1.0,.78,.3,-.12]])mark.box(x,y,z+.006,w,.02,.006,'#e6e9ec',0,undefined,0,0,r);
 const fresh=mark.mesh();body.add(fresh);
 const f=new B();for(const q of[-1,1])f.box(1.38,.45,q*.42,4.1,.11,.09,'#e0a526');for(const x of[-.6,.55,1.4,2.1,3.35])f.box(x,.45,0,.1,.09,.84,'#e0a526');
 f.cyl(0,.33,0,.06,.06,1.3,'#59606e','z').sph(0,.33,0,.16,'#59606e').cyl(1.1,.40,0,.045,.045,2.0,'#8b93a1','x').box(2.25,.48,0,.5,.26,.36,'#6b7686').box(2.85,.58,0,.7,.30,.5,'#3f7d57').box(2.85,.745,0,.56,.05,.3,'#c8463d').cyl(L,.33,0,.05,.05,1.2,'#59606e','z').box(3.35,.56,0,.08,.34,.8,'#2b2d35').cyl(.4,.31,.26,.035,.035,2.4,'#a9b0bb','x');ch.add(f.mesh());
 const W4=[];for(const[x,zz]of[[0,-1],[0,1],[L,-1],[L,1]]){const p=new T.Group(),w=wheel();p.add(w);p.position.set(x,.33,zz*(TR/2+.02));ch.add(p);W4.push({p,w,x,z:zz})}
 G.userData={body,ch,W4,fresh};S.add(G);return G}
const RPc=PATH.P1[PATH.ic],lc=(f,r)=>[RPc[0]+Math.sin(RPc[2])*f+Math.cos(RPc[2])*r,-(RPc[1]+Math.cos(RPc[2])*f-Math.sin(RPc[2])*r)];
let back;const ALT=[],CX=2.41,CZ=-2.97;
{const save=E.g,stone='#cbb892',dk='#a8987a';
 const grab=fn=>{const g0=E.g;E.g=[];const kids=new Set(S.children);fn(E);const g=new T.Group();if(E.g.length)g.add(E.mesh());for(const o of[...S.children])if(!kids.has(o))g.add(o);E.g=g0;S.add(g);return g};
 // inside-corner houses; X0,Z0 = the corner of the building
 const rowIn=(X0,Z0,c1)=>{place(4.6,7.6,{c:c1,door:'#33519b',flip:1,blank:X0<3},X0,Z0+2.3,-Math.PI/2);place(4.59,7.6,{c:c1,door:'#b23a34',blank:X0<3},X0+2.31,Z0+.01,Math.PI);
  let z=Z0+4.6;for(const[w,h,c,d]of[[4.2,8.3,'#a8bccb','#4c7a3f'],[4.4,7.7,'#efd58d','#b23a34'],[4.2,8.4,'#d99c86','#2c7a63']]){place(w,h,{c,door:d},X0,z+w/2,-Math.PI/2);z+=w}
  for(const[w,h,c,d]of[[4.4,7.8,'#9fc4d8','#33519b'],[4.6,8.3,'#e9a08c','#4c7a3f']]){place(w,h,{c,door:d},X0,z+w/2,-Math.PI/2);z+=w}
  let x=X0+4.6;for(const[w,h,c,d]of[[4.4,8.2,'#c98f74','#33519b'],[4.4,7.6,'#a9b9b0','#7a4f8d']]){place(w,h,{c,door:d},x+w/2,Z0,Math.PI);x+=w}};
 back=grab(()=>rowIn(4.7,-.75,'#d9b98a'));
 const paint=(E,x,z)=>{const WH='#f6f4ec',YE='#f2b83a',GR='#5fa47e';for(const[y,o,w,c,r]of[[.80,.0,.36,WH,.05],[.72,.05,.30,GR,-.04],[.66,0,.42,YE,.03],[.57,.02,.24,WH,-.07],[.88,.03,.2,YE,.06]])E.box(x-.012,y,z+o+w/2,.012,.03,w,c,8,undefined,0,r);for(const[y,o,w,c,r]of[[.79,0,.28,WH,-.06],[.70,.02,.4,YE,.04],[.62,0,.3,GR,-.03],[.86,.06,.26,GR,.05],[.54,.0,.18,WH,.08]])E.box(x+o+w/2,y,z-.012,w,.03,.012,c,8,undefined,0,0,r)};
 ALT.push(grab(E=>{const x=CX+.27,z=CZ+.27,post=(x,z)=>E.box(x,.8,z,.54,1.6,.54,'#c4b594',1).box(x,.2,z,.6,.26,.6,dk).box(x,1.62,z,.68,.12,.68,dk).sph(x,1.85,z,.19,'#c9b997');
  post(x,z);post(x+2.5,z);
  E.box(x,.48,z+16.2,.28,.74,31.9,'#c4b594',2).box(x,.86,z+16.2,.4,.09,31.9,dk);E.box(x+18,.48,z,30.4,.74,.28,'#c4b594',2).box(x+18,.86,z,30.4,.09,.4,dk);
  for(let i=0;i<13;i++)E.cyl(x+.36+i*.148,.78,z,.018,.018,1.1+.22*Math.sin(i/12*Math.PI),INK);for(const y of[.3,1.2])E.box(x+1.25,y,z,1.94,.05,.05,INK);E.box(x+1.25,.78,z,.05,1.1,.06,INK).sph(x+1.17,.8,z-.05,.045,'#d9b44a');
  E.box(x+16.2,.1,z+16.2,32,.1,32,'#86b85c',3);E.box(x+1.25,.115,z+2.6,1.3,.1,5,'#d9c49c',1);
  paint(E,x-.28,z-.28)}));back.traverse(o=>o.castShadow=false)}
// ---------- the handbrake turn: the nose points right, the locked back wheels slide out to the left
const DR=(()=>{const x0=.4,r=3.6,nc=1.2,bm=50*Math.PI/180,on=1.4,A=nc+9,arc=r*Math.PI/2,tot=A+arc+7,sm=(a,b,x)=>ez((x-a)/(b-a));
 const at=s=>{let x,n,th;if(s<A){x=x0;n=nc-A+s;th=0}else if(s<A+arc){th=(s-A)/r;x=x0+r-r*Math.cos(th);n=nc+r*Math.sin(th)}else{x=x0+r+s-A-arc;n=nc+r;th=Math.PI/2}
  const b=bm*sm(A+on,A+arc*.42+on+1.2,s)*(1-sm(A+arc*.72,A+arc+3.4,s)),h=th+b;return{x:x-L*Math.sin(h),n:n-L*Math.cos(h),h,b,th}};
 const S0=A-3.6,S1=tot,sOf=u=>S0+(S1-S0)*(u+.075*Math.sin(2*Math.PI*u)),a0=A+on+.25,a1=A+arc+2.6,N=110,wheelAt=(s,q)=>{const p=at(s);return[p.x+Math.cos(p.h)*q*TR/2,p.n-Math.sin(p.h)*q*TR/2,p]};
 const marks=[-1,1].map(q=>{const v=[];let pr;for(let i=0;i<=N;i++){const s=a0+(a1-a0)*i/N,a=wheelAt(s,q),c=wheelAt(s+.03,q);let dx=c[0]-a[0],dn=c[1]-a[1],l=Math.hypot(dx,dn)||1;const w=.13*Math.min(1,i/8,(N-i)/14)+.012,A_=[a[0]-dn/l*w,a[1]+dx/l*w],B_=[a[0]+dn/l*w,a[1]-dx/l*w];
   if(pr){const y=.011,P=(k)=>[k[0],y,-k[1]];v.push(...P(pr[0]),...P(pr[1]),...P(B_),...P(pr[0]),...P(B_),...P(A_))}pr=[A_,B_]}
  const G=new T.BufferGeometry();G.setAttribute('position',new T.Float32BufferAttribute(v,3));G.computeVertexNormals();const m=new B().add(G,'#121217',8).mesh();m.material.side=T.DoubleSide;m.castShadow=false;S.add(m);return m});
 const puffs=[];for(let i=0;i<34;i++){const m=new B().sph(0,0,0,1,i%2?'#eceef2':'#dcdfe6',8,1,.8,1,12).mesh();m.castShadow=false;S.add(m);puffs.push(m)}
 return{at,sOf,a0,a1,N,marks,puffs,wheelAt}})();
function drift(t){const T0=e.ZOOM+.45,T1=e.dont-.06,D=T1-T0,u=(t-T0)/D;DR.puffs.forEach(m=>m.visible=false);DR.marks.forEach(m=>m.visible=false);if(u<0)return;
 const s=DR.sOf(Math.min(1,u)),g=cl((s-DR.a0)/(DR.a1-DR.a0));for(const m of DR.marks){m.visible=g>.01;m.geometry.setDrawRange(0,Math.floor(g*DR.N)*6)}
 if(u>=1)return;const p=DR.at(s);V.visible=true;pose(V,p.x,p.n,p.h,-.75*p.b+(p.th>0&&p.b<.12?.12:0)||0,s);
 const lock=cl(p.b/.12);for(const k of V.userData.W4)if(!k.x)k.w.rotation.z=-(lock>0?DR.a0:s)/.33;V.userData.body.rotation.x=-.10*Math.sin(p.b)/Math.sin(.87);V.rotation.y+=.012*lock*Math.sin(t*38);
 if(lock>0)for(const k of V.userData.W4)if(!k.x)k.w.material.userData.u.uGlow.value.set(REDc).multiplyScalar(.45*lock);
 // smoke left hanging where the back tyres were
 DR.puffs.forEach((m,i)=>{const q=i%2?1:-1,si=DR.a0+(DR.a1-.9-DR.a0)*(i>>1)/16;let lo=0,hi=1;for(let k=0;k<18;k++){const c=(lo+hi)/2;if(DR.sOf(c)<si)lo=c;else hi=c}const age=(u-lo)*D/.75;if(age<0||age>1)return;const a=DR.wheelAt(si,q);m.visible=true;m.position.set(a[0]-.25*age,.12+.75*age,-a[1]);m.scale.setScalar(.10+.42*Math.sin(Math.PI*Math.min(1,age*1.05))*(1-.35*age))})}
window.photo=k=>{const o=shots.map(q=>q);show(k?e.follow+.3:e.why+.05);MAN.g.visible=false;aS.visible=aB.visible=aR.visible=false;gulls.forEach(g=>g.visible=false);
 if(k){V.visible=false;back.visible=true;for(const r of[F1,R1,F2,R2,RG])r.visible=false;cam.position.set(.1,1.55,-5.3);cam.lookAt(2.75,.98,-2.55);cam.fov=46}
 else{pose(V3,0,-6.7,0,0,0);V3.visible=true;V1.visible=V2.visible=false;back.visible=false;back.visible=true;cam.position.set(2.15,1.45,9.0);cam.lookAt(.72,.72,5.75);cam.fov=54}
 cam.updateProjectionMatrix();const tg=k?new T.Vector3(2,0,-3):new T.Vector3(0,1,6.5);sun.target.position.copy(tg);sun.castShadow=!k;sun.position.copy(tg).add(k?new T.Vector3(-7,11,-12):new T.Vector3(13,19,9));
 R.setRenderTarget(RT);R.setClearColor(0,0);R.clear();R.render(S,cam);R.setRenderTarget(null);R.render(pS,pC);sun.castShadow=true;MAN.g.visible=true;gulls.forEach(g=>g.visible=true);return R.domElement.toDataURL('image/jpeg',.95)};
window.feet=t=>{MAN.g.visible=false;actor(t,t<e.walk-.05);if(!MAN.g.visible)return null;MAN.g.updateMatrixWorld(true);const v=new T.Vector3(),o=[];for(const b of['Bip01_L_Foot','Bip01_R_Foot','Bip01_L_Toe0','Bip01_R_Toe0','Bip01_Head']){MAN.bones[b].getWorldPosition(v);o.push([v.x,v.y,v.z])}if(DOG.g.visible)o.push([DOG.g.position.x,DOG.g.position.y,DOG.g.position.z]);DOG.g.visible=false;return o};
window.frame=t=>{show(t);return R.domElement.toDataURL('image/jpeg',.94)};window.EV=ev;window.ready=true;
