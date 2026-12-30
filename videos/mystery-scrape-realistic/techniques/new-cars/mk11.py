# version 21: new cars. Murphy '92 (a/murphy.glb, Daniel Zhabotinsky, CC BY 4.0) is the main car and the red parked car,
# the project's own unbranded car (a/own.glb) takes the places of the old blue and beige parked cars. Reads the version 20 scene.
import re
s=open('scene.js').read()
def r(a,b,n=1):
    global s;assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("const a=s.attributes[k],o=new Float32Array(a.count*n);for(","const a=s.attributes[k];if(!a){g.setAttribute(k,new T.BufferAttribute(new Float32Array(s.attributes.position.count*n),n));continue}const o=new Float32Array(a.count*n);for(")
a=s.index("const CARS={saab:");b=s.index("const CARM=[],LIT={};")
s=s[:a]+r"""const CARS={
 own:{f:'own',M:new T.Matrix4().makeRotationY(Math.PI/2).premultiply(new T.Matrix4().makeTranslation(1.72,0,0)),no:/^caliper/,body:'paint',sx:1.033,wz:.8,wh_:/^wheel_([FR])([LR])$/,hub:[2.71,.32,.8]},
 murphy:{f:'murphy',M:new T.Matrix4().makeTranslation(1.338,0,0),no:/Badges|Numberplate|Calipers|Suspension/,body:'Murphy92_Bodymat',sx:1.0043,dy:.016,wz:.775,wh_:/WheelStock_([FR])([LR])$/,hub:[2.788,.312,.759]}};
// panel gaps of the Murphy body: a gap is a groove of narrow faces that lean towards each other; they get a dark material
const split=(G,on)=>[0,1].map(q=>{const H_=new T.BufferGeometry();for(const n in G.attributes){const a=G.attributes[n],z=a.itemSize,o=[];for(let i=0;i<a.count/3;i++)if(!!on.has(i)==!!q)for(let e=i*3*z;e<(i+1)*3*z;e++)o.push(a.array[e]);H_.setAttribute(n,new T.Float32BufferAttribute(o,z))}return H_});
const grooves=G=>{const P=G.attributes.position,N=P.count/3,E={},F=[],v=i=>new T.Vector3().fromBufferAttribute(P,i),key=p=>p.toArray().map(q=>q.toFixed(4)).join();
 for(let i=0;i<N;i++){const p=[v(i*3),v(i*3+1),v(i*3+2)],n=p[1].clone().sub(p[0]).cross(p[2].clone().sub(p[0])),A=n.length(),L_=[0,1,2].map(e=>p[e].distanceTo(p[(e+1)%3])),ks=[0,1,2].map(e=>[key(p[e]),key(p[(e+1)%3])].sort().join('|'));F.push({n:n.multiplyScalar(1/Math.max(A,1e-12)),w:A/Math.max(...L_,1e-9),ks,L_,c:p[0].clone().add(p[1]).add(p[2]).divideScalar(3)});for(const k of ks)(E[k]??=[]).push(i)}
 let g=new Set();F.forEach((f,i)=>f.ks.forEach((k,e)=>{for(const j of E[k])if(j!=i&&Math.max(f.w,F[j].w)<.0105&&f.L_[e]>.008&&f.n.dot(F[j].n)<.75&&F[j].c.clone().sub(f.c).dot(f.n)>0){g.add(i);g.add(j)}}));
 for(let q=0;q<2;q++)for(const i of[...g])for(const k of F[i].ks)for(const j of E[k])if(F[j].w<.0105&&F[i].n.dot(F[j].n)>.97)g.add(j);
 console.log('INFO groove faces',g.size,'of',N);return split(G,g)};
for(const c of Object.values(CARS)){const g=await glb(c.f);c.parts={};c.wh=[{},{},{},{}];c.mats={};const put=(o,k,G)=>(o[k]??=[]).push(G);
 g.scene.traverse(m=>{if(!m.isMesh||named(m,c.no))return;let k=m.material.name;if(k=='lip')k='paint';c.mats[k]??=m.material;const G=bake(m,c.M);let w=null;for(let q=m;q&&!w;q=q.parent)w=q.name.match(c.wh_);
  if(k=='Murphy92_Bodymat'&&/Body_Murphy92_Bodymat/.test(m.name)){const[A,Z]=grooves(G);put(c.parts,'gap',Z.scale(c.sx,1,1).translate(0,c.dy,0));put(c.parts,k,A.scale(c.sx,1,1).translate(0,c.dy,0));return}
  if(w){const F=w[1]=='F',l=w[2]=='L';G.translate(F?-c.hub[0]:0,-c.hub[1],l?c.hub[2]:-c.hub[2]);put(c.wh[(F?2:0)+(l?0:1)],k,G)}else{G.scale(c.sx,1,1).translate(0,c.dy||0,0);put(c.parts,k,G)}});
 if(c.f=='own')for(const q of[-1,1])put(c.parts,'paint',new T.BoxGeometry(.075,.035,.17).rotateX(-q*.12).translate(2.075,.995,q*.85).toNonIndexed()); // painted mirror arms
 for(const o of new Set([c.parts,...c.wh]))for(const k in o)o[k]=mergeGeometries(o[k]);
 {const b=new T.Box3();for(const k in c.wh[0]){c.wh[0][k].computeBoundingBox();b.union(c.wh[0][k].boundingBox)}c.r=b.max.y}
 c.mats.gap=new T.MeshStandardMaterial({color:'#070707',roughness:.85,side:T.DoubleSide});const q=c.mats[c.body].color;c.pl=.3*q.r+.6*q.g+.1*q.b}
"""+s[b:]
r("if(kind=='saab'){m.metalness=.2;m.roughness=.26}else m.metalness=Math.min(1,.5);","m.metalness=.2;m.roughness=.26;m.metalnessMap=m.roughnessMap=null;")
r("if(/Glass/.test(k)){m.transparent=true;m.roughness=.05;if(kind=='cut')m.opacity=.8}if(kind=='saab'&&k=='M_Chrome')m.roughness=.2;","if(kind=='own'&&k=='rear lamp')m.color.setRGB(.13,.014,0); // deep red instead of pink")
r("tyre:kind=='cut'?.215:0","tyre:0")
s=re.sub(r"  if\(kind=='saab'\)w\.add\(.*\n","",s)
r("w.scale.setScalar(kind=='cut'?.33/.3132:.33/.32)","w.scale.setScalar(.33/c.r)")
r("V1=car('cut',null,true,3),V2=car('saab','#8f1d18',true,5),V3=car('cut','#cfc6ae',true,11),V=car('saab','#a89d84',false,2)","V1=car('own','#264a70',true,3),V2=car('murphy','#8f1d18',true,5),V3=car('own','#a89d84',true,11),V=car('murphy','#a89d84',false,2)")
assert "'saab'" not in s and "'cut'" not in s
open('scene.js','w').write(s)
