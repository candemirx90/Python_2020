import{NodeIO}from'@gltf-transform/core';import{ALL_EXTENSIONS}from'@gltf-transform/extensions';import{weld,dedup,prune,simplifyPrimitive}from'@gltf-transform/functions';import{MeshoptSimplifier}from'meshoptimizer';
await MeshoptSimplifier.ready;const io=new NodeIO().registerExtensions(ALL_EXTENSIONS),d=await io.read(process.argv[2]);await d.transform(weld(),dedup());
let a=0,b=0;const n=p=>p.getIndices().getCount()/3;
for(const m of d.getRoot().listMeshes())for(const p of m.listPrimitives()){const t=n(p),k=p.getMaterial()?.getName();if(k=='rubber')simplifyPrimitive(p,{simplifier:MeshoptSimplifier,ratio:k=='rubber'?.12:.3,error:k=='rubber'?.004:.0004,lockBorder:k!='rubber'});a+=t;b+=n(p);if(t>20000)console.log(m.getName(),k,t,'->',n(p))}
await d.transform(prune({keepAttributes:true}));await io.write(process.argv[3],d);console.log(a,'->',b);
