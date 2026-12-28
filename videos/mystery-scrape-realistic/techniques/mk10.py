# version 17: film9/scene.js plus volumetric haze, street reflections, weathered and damp road, glowing lights, 3D crash debris, fuller smoke, leaves
s=open('../film9/scene.js').read()
def r(a,b,n=1):
    global s;assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("const J=async","const FX=Object.assign({wet:0,haze:0,refl:1,far:.12},window.FX_||{},Object.fromEntries([...new URLSearchParams(location.search)].filter(([k])=>['wet','haze','refl','far'].includes(k)).map(([k,v])=>[k,+v])));\nconst J=async")
s=s.replace("LX=-2.22,RX=2.19,FX=4.1","LX=-2.22,RX=2.19,FXx=4.1").replace("['9304c869','8d8c5341']],FX+.12","['9304c869','8d8c5341']],FXx+.12")
# --- procedural road: cracks, stains, worn tracks, damp patches that mirror the street
r("uTy:{value:o.tyre||0}};","uTy:{value:o.tyre||0},uRoad:{value:o.road||0},...o.road?RU:{}};")
r("const mats=[],NOISE=","const RU={uWet:{value:FX.wet},uRef:{value:null},uRM:{value:new T.Matrix4()},uPassR:{value:0}};\nconst mats=[],NOISE=")
r("uniform float uPl,uMac,uTy;'+NOISE)","uniform float uPl,uMac,uTy,uRoad;float gWet=0.;'+(o.road?'uniform float uWet,uPassR;uniform sampler2D uRef;uniform mat4 uRM;':'')+NOISE+VORO)")
r("diffuseColor.rgb*=1.+uMac*(mm-.5)*2.;}`)","diffuseColor.rgb*=1.+uMac*(mm-.5)*2.;}`+(o.road?ROADF:''))")
r("vec3 nKeep=normal;\\n#include <normal_fragment_maps>\\n","vec3 nKeep=normal;\\n#include <normal_fragment_maps>\\nif(gWet>0.)normal=normalize(mix(normal,nKeep,gWet*.93));\\n")
r("replace('#include <metalnessmap_fragment>','#include <metalnessmap_fragment>\\n","replace('#include <metalnessmap_fragment>','#include <metalnessmap_fragment>\\nroughnessFactor=mix(roughnessFactor,.10,gWet);")
r("   float gm=max(uGlow.r","`+(o.road?ROADR:'')+`\n   float gm=max(uGlow.r")
r("'p8'","'p10'+(o.road?'r':'')")
r("// adds: painted-graphic","""const VORO=`float crk(vec2 p){vec2 n=floor(p),f=fract(p),mr=vec2(0.);float md=8.;for(int j=-1;j<=1;j++)for(int i=-1;i<=1;i++){vec2 g=vec2(i,j),o=vec2(h2(n+g),h2(n+g+17.3)),q=g+o-f;float d=dot(q,q);if(d<md){md=d;mr=q;}}
 md=8.;for(int j=-2;j<=2;j++)for(int i=-2;i<=2;i++){vec2 g=vec2(i,j),o=vec2(h2(n+g),h2(n+g+17.3)),q=g+o-f;if(dot(mr-q,mr-q)>1e-5)md=min(md,dot(.5*(mr+q),normalize(q-mr)));}return md;}`;
const ROADF=`{vec2 p=vWp.xz;vec2 w=p+vec2(fb(p*1.3),fb(p*1.3+9.))*.9;float ck=crk(w*.62),m=smoothstep(.50,.66,fb(p*.33+21.));float c=(1.-smoothstep(.004,.016,ck))*m;
 float st=smoothstep(.58,.80,fb(p*.8+40.));diffuseColor.rgb*=1.-.55*c-.20*st;
 float g=fb(p*.42+3.)*.72+fb(p*2.1+12.)*.28;gWet=uWet>.0?smoothstep(1.-uWet,1.-uWet+.13,g+.12*c):0.;diffuseColor.rgb*=1.-.5*gWet;}`;
const ROADR=`outgoingLight=mix(outgoingLight,min(outgoingLight,vec3(.10)),gWet);
 if(uPassR>.5&&gWet>.01){vec4 q=uRM*vec4(vWp,1.);vec2 u=q.xy/q.w+(fb(vWp.xz*9.)-.5)*vec2(.006,.012);vec3 rf=vec3(0.);for(int i=-2;i<=2;i++)rf+=texture2D(uRef,u+vec2(0.,float(i)*.0022)).rgb;rf*=.2;
  float cs=clamp(dot(normalize(cameraPosition-vWp),vec3(0.,1.,0.)),0.,1.),fr=.045+.955*pow(1.-cs,4.);outgoingLight=mix(outgoingLight,rf,clamp(fr*1.25,0.,.85)*gWet);}`;
// adds: painted-graphic""")
r("surf('road',{tint:'#fff1e2',macro:.2})","surf('road',{tint:'#fff1e2',macro:.2,road:1})")
r("{macro:o.macro??.12})};","{macro:o.macro??.12,road:o.road})};")
# --- emissive: the bakery and a few rooms are lit
r("HMt.glass.m.map=WIN_T;","HMt.glass.m.map=WIN_T;{const c=document.createElement('canvas');c.width=2048;c.height=1024;const x=c.getContext('2d');x.fillStyle='#000';x.fillRect(0,0,2048,1024);x.drawImage(WIN_T.image,1536,512,512,512,1536,512,512,512);x.globalAlpha=.55;x.drawImage(WIN_T.image,0,512,512,512,0,512,512,512);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;HMt.glass.m.emissiveMap=t;HMt.glass.m.emissive=new T.Color('#ffe0b8');HMt.glass.m.emissiveIntensity=.7}")
# --- cars: a clear lacquer layer over the paint
r("const m=c.mats[k].clone();if(k==c.body){","let m=c.mats[k].clone();if(k==c.body){const q=new T.MeshPhysicalMaterial();T.MeshStandardMaterial.prototype.copy.call(q,m);q.defines={STANDARD:'',PHYSICAL:''};q.clearcoat=1;q.clearcoatRoughness=.04;m=q;")
r("const o=new T.Mesh(c.parts[k],m);o.castShadow","CARM.push(m);if(/Lights/.test(k))(LIT[kind]??=[]).push(m);const o=new T.Mesh(c.parts[k],m);o.castShadow")
r("function car(kind,paint,scar","const CARM=[],LIT={};\nfunction car(kind,paint,scar")
# --- post: haze with real sun shadows, bloom
a=s.index("function draw(){pM.uniforms.tf");b=s.index("// ---------- director")
s=s[:a]+open('post.js').read()+s[b:]
r("k*=ex;vec2 q=v-.5;","{vec2 g=vec2(4.)*px*sc;vec4 h=vec4(0.);float ws=0.;for(int i=0;i<4;i++){vec2 u=v+(vec2(float(i&1),float(i>>1))-.5)*g;vec4 f=texture(hz,u);float w=1./(.04+abs(f.a-z)/max(z,.5));h+=vec4(f.rgb,0.)*w;ws+=w;}h/=ws;k=k*exp(-hd*min(max(z-6.,0.),60.))+h.rgb;k+=texture(bl,v).rgb*bk;}\n  k*=ex;vec2 q=v-.5;")
r("uniform float foc,amt,sc,tf,ex;\n","uniform float foc,amt,sc,tf,ex,hd,bk;uniform sampler2D hz,bl;\n")
r("ex:{value:1.35}}","ex:{value:1.35},hz:{value:null},bl:{value:null},hd:{value:0},bk:{value:.0}}")
r(" drift(t);\n"," drift(t);\n");r("nx&&fv>58){pM.uniforms.amt.value=.05;pM.uniforms.foc.value=sp.distanceTo(MAN.g.position)}}draw()}","nx&&fv>58){pM.uniforms.amt.value=.05;pM.uniforms.foc.value=sp.distanceTo(MAN.g.position)}}window.fx_&&fx_(t,T0);draw()}")
r('window.EV=ev;window.ready=true;','window.EV=ev;');r("DirectionalLight('#ffe6c4',4.2)","DirectionalLight('#ffe6c4',4.8)");r("S.fog.density=nx?.003:.0045","S.fog.density=(nx?.003:.0045)*FX.far");r("new T.PerspectiveCamera(50,W/H,.2,900)","new T.PerspectiveCamera(50,W/H,+(Q.get('near')||.2),900)");# parts that lay exactly on the brick (flicker) are set apart by a few millimetres
for a,b in [('b.box(Tm,x,y-.055,.03,a+.26,.11,.42);', 'b.box(Tm,x,y-.05,.03,a+.26,.12,.42);'), ('else{b.box(Tm,x,y+h+.12,.005,a+(o.sur?o.sur*2:.3),.24,.08)', 'else{b.box(Tm,x,y+h+.116,.005,a+(o.sur?o.sur*2:.3),.248,.08)'), ('b.box(Tm,x+s*(a/2+s0/2),y+A/2,.01,s0,A+.0,.1)', 'b.box(Tm,x+s*(a/2+s0/2-.004),y+A/2,.01,s0+.008,A+.0,.1)'), ('b.box(Tm,x,y+A+.13,.02,a+2*s0+.06,.26,.13)', 'b.box(Tm,x,y+A+.126,.02,a+2*s0+.06,.268,.13)'), ('b.box(Tm,0,y+.06,.02,w,.17,.12);y+=Fh[f]', 'b.box(Tm,0,y+.06,.02,w-.012,.17,.12);y+=Fh[f]'), ('[[-X,c-q],[c+q,X]]', '[[-X+.006,c-q],[c+q,X-.006]]'), ('b.box(Tm,0,H-.16,.04,w,.32,.12).box(Tm,0,H+.04,.12,w,.09,.3).box(Tm,0,H+.12,.17,w,.08,.42)', 'b.box(Tm,0,H-.16,.04,w-.012,.32,.12).box(Tm,0,H+.04,.12,w-.012,.09,.3).box(Tm,0,H+.12,.17,w-.012,.08,.42)')]:r(a,b)
r('{depth:.06,bevelEnabled:false,curveSegments:9}).translate(0,0,-.03)','{depth:.06,bevelEnabled:false,curveSegments:9}).translate(0,-.008,-.03)')
r('run(pv,px,ph/2,pw,ph,a,e1)','run(pv,px,ph/2,pw,ph,a-.008,e1+.008)')
r('[[p,e1,e1+.09],[b,q,b-.09]]','[[p,e1,e1+.082],[b,q,b-.082]]')
r("R2=ribbon(PATH.P2,0,REDc),RG=ribbon(PATH.P1,0,'#f3a79c',.09)","R2=ribbon(PATH.P2,0,'#2fb34a'),RG=ribbon(PATH.P1,0,REDc,.09)") # the safe path is green, the old one red
s+='\nwindow.DBG={HM,S,T,CW,NX};\n'+open('extra.js').read()+'\nwindow.fx_=fx;window.ready=true;\n'
open('scene.js','w').write(s)
