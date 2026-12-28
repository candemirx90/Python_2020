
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
