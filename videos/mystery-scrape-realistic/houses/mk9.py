s=open('../film8/scene.js').read()
i=s.index('// houses: file -> front wall z');j=s.index("const place=(k,x,z,ry,to=CW)=>")
s=s[:i]+open('hstyles.js').read()+open('houses.js').read()+open('hset.js').read()+s[j:]
open('scene.js','w').write(s)
s=open('scene.js').read()+'\nwindow.eye=(p,q,f)=>{NX.visible=false;CW.rotation.y=0;CW.position.set(0,0,0);back.visible=true;cam.position.set(...p);cam.fov=f;cam.updateProjectionMatrix();cam.lookAt(...q);cam.updateMatrixWorld();sun.target.position.set(q[0],0,q[2]);pM.uniforms.amt.value=0;draw();return R.domElement.toDataURL("image/jpeg",.94)};'
open('scene.js','w').write(s)
