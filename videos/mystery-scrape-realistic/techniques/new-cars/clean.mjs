import{NodeIO}from'@gltf-transform/core';import{ALL_EXTENSIONS}from'@gltf-transform/extensions';import{prune}from'@gltf-transform/functions';import fs from'fs';
const io=new NodeIO().registerExtensions(ALL_EXTENSIONS),d=await io.read(process.argv[2]),r=d.getRoot(),S={753:0};
for(const t of r.listTextures()){for(const[n,e]of[[7,'jpg'],[8,'png'],[9,'png']])if(Buffer.compare(Buffer.from(t.getImage()),fs.readFileSync(`../imgm/img${n}.${e}`))==0){t.setImage(fs.readFileSync(`../imgm/new${n}.png`)).setMimeType('image/png');console.log('tyre texture',n)}}
for(const n of r.listNodes())if(/Badges|Numberplate|Calipers|Suspension/.test(n.getName())){console.log('off',n.getName());n.dispose()}
await d.transform(prune());r.getAsset().extras={...r.getAsset().extras,changes:'badges, number plates, calipers and suspension removed; tyre lettering smoothed'};await io.write(process.argv[3],d);
