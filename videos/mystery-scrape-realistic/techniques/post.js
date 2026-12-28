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
