// A realistic man (Microsoft Rocketbox, MIT licence) drawn in the film's style, with a face that moves.
import * as T from 'three';
import {FBXLoader} from 'three/addons/loaders/FBXLoader.js';
const soft=new T.DataTexture(new Uint8Array([128,140,172,212,240,255,255,255].flatMap(v=>[v,v,v,255])),8,1);soft.minFilter=soft.magFilter=T.LinearFilter;soft.needsUpdate=true;
const tex=async(u,srgb)=>{const t=await new T.TextureLoader().loadAsync(u);if(srgb)t.colorSpace=T.SRGBColorSpace;t.wrapS=t.wrapT=T.RepeatWrapping;t.anisotropy=8;return t};
// each emotion is a set of face movements (ARKit names)
const both=(k,v)=>({[k+'Left']:v,[k+'Right']:v});
export const FACE={
 neutral:{},
 curious:{BrowInnerUp:.5,BrowOuterUpLeft:1.7,BrowDownRight:1.3,EyeSquintRight:.75,EyeWideLeft:.6,MouthPucker:.35,MouthRight:.7,MouthSmileRight:.35},
 surprised:{BrowInnerUp:1.9,...both('BrowOuterUp',2.2),...both('EyeWide',1.6),JawOpen:.8,MouthFunnel:.45},
 scared:{BrowInnerUp:1.8,...both('BrowDown',.45),...both('EyeWide',1.4),JawOpen:.42,...both('MouthStretch',1.3),...both('MouthLowerDown',1),...both('MouthFrown',.7),...both('MouthUpperUp',.45)},
 uneasy:{BrowInnerUp:.9,...both('BrowDown',.5),EyeSquintLeft:.2,...both('MouthPress',.6),MouthRight:.4,...both('MouthFrown',.4)},
 cheeky:{BrowOuterUpLeft:1.7,BrowInnerUp:.5,BrowDownRight:.6,EyeSquintRight:.5,MouthSmileLeft:1.5,MouthSmileRight:.7,JawOpen:.08},
 happy:{MouthSmile:1.1,...both('MouthSmile',.8),...both('CheekSquint',.8),BrowInnerUp:.7,...both('BrowOuterUp',.9),JawOpen:.12},
 worried:{BrowInnerUp:1,...both('MouthFrown',.6),...both('EyeWide',.3),MouthShrugLower:.4}};
const BODY=/^Bip01(_(Pelvis|Spine\d?|Neck|Head|[LR]_(Clavicle|UpperArm|Forearm|Hand|Finger\d+|Thigh|Calf|Foot|Toe\d)))?$/;
export async function loadMan(dir,mat,anim=[]){
 const [root,bc,hc,bn,hn,op]=await Promise.all([new FBXLoader().loadAsync(dir+'/a.fbx'),tex(dir+'/body_color.jpg',1),tex(dir+'/head_color.jpg',1),tex(dir+'/body_normal.jpg'),tex(dir+'/head_normal.jpg'),tex(dir+'/opacity_color.png',1).catch(()=>null)]);
 const g=new T.Group(),bones={};let mesh=[];root.traverse(n=>{if(n.isBone)bones[n.name]??=n;if(n.isMesh)mesh.push(n)});
 const used=new Set(Object.values(FACE).flatMap(o=>Object.keys(o)).concat(['EyeBlinkLeft','EyeBlinkRight','EyeLookInLeft','EyeLookInRight','EyeLookOutLeft','EyeLookOutRight','EyeLookUpLeft','EyeLookUpRight','EyeLookDownLeft','EyeLookDownRight']));
 for(const m of mesh){const G=m.geometry,n=G.attributes.position.count;for(const k of Object.keys(G.attributes))if(!['position','normal','uv','skinIndex','skinWeight'].includes(k))G.deleteAttribute(k);
  G.setAttribute('aK',new T.BufferAttribute(new Float32Array(n).fill(9),1));G.setAttribute('aI',new T.BufferAttribute(new Float32Array(n),1));
  // keep only the face movements that are used
  const keep=[];for(const[k,i]of Object.entries(m.morphTargetDictionary||{})){const q=k.match(/(?:AK|HB)_\d+_(.+)$/)?.[1];if(q&&used.has(q))keep.push([q,i])}
  if(G.morphAttributes.position){G.morphAttributes={position:keep.map(([q,i])=>G.morphAttributes.position[i])};m.morphTargetDictionary=Object.fromEntries(keep.map(([q],j)=>[q,j]));m.morphTargetInfluences=keep.map(()=>0)}
  const list=Array.isArray(m.material)?m.material:[m.material];
  const M=list.map(q=>{const kind=/opac/i.test(q.name)?'o':/head/i.test(q.name)?'h':'b',map=kind=='o'?op:kind=='h'?hc:bc,x=mat({map:map||hc,matte:kind=='b'?0:.12});x.gradientMap=soft;x.normalMap=kind=='b'?bn:kind=='h'?hn:null;x.normalScale=new T.Vector2(.8,.8);if(kind=='o'){x.alphaTest=.45;x.side=T.DoubleSide}else x.side=T.FrontSide;x.userData.u.uId.value=.37;if(kind!='b')x.userData.flat=true;return x});
  m.material=Array.isArray(m.material)?M:M[0];m.castShadow=m.receiveShadow=true;m.frustumCulled=false}
 root.updateMatrixWorld(true);const bb=new T.Box3().setFromObject(root),h=bb.max.y-bb.min.y,sc=h>20?.01:1;const inner=new T.Group();inner.add(root);root.scale.multiplyScalar(sc);inner.rotation.y=Math.PI/2;g.add(inner);
 const rest={};for(const k in bones)rest[k]=bones[k].quaternion.clone();
 const face=(a,b,u=0,blink=0,look=[0,0])=>{const A=FACE[a]||{},Bq=FACE[b]||A;for(const m of mesh)if(m.morphTargetDictionary)for(const[k,i]of Object.entries(m.morphTargetDictionary)){let v=(A[k]||0)*(1-u)+(Bq[k]||0)*u;if(/EyeBlink/.test(k))v=Math.max(v,blink);
   const L=look[0],U=look[1];if(k=='EyeLookOutLeft'||k=='EyeLookInRight')v=Math.max(0,L);if(k=='EyeLookInLeft'||k=='EyeLookOutRight')v=Math.max(0,-L);if(/EyeLookUp/.test(k))v=Math.max(0,U);if(/EyeLookDown/.test(k))v=Math.max(0,-U);m.morphTargetInfluences[i]=v}};
 // turn a bone about axes given in the man's own frame: x forward, y up, z to his right
 const q=new T.Quaternion(),pq=new T.Quaternion(),gq=new T.Quaternion(),ax=new T.Vector3();
 const reset=()=>{for(const k in bones)bones[k].quaternion.copy(rest[k])};
 const turn=(name,axis,ang)=>{const b=bones[name];if(!b||!ang)return;g.updateMatrixWorld(true);g.getWorldQuaternion(gq);ax.set(...axis).applyQuaternion(gq);b.parent.getWorldQuaternion(pq);ax.applyQuaternion(pq.invert());q.setFromAxisAngle(ax.normalize(),ang);b.quaternion.premultiply(q)};
 // point a limb: bone -> child bone along a direction in the man's own frame
 const p1=new T.Vector3(),p2=new T.Vector3(),want=new T.Vector3(),qq=new T.Quaternion();
 const aim=(name,child,dir)=>{const b=bones[name],c=bones[child];g.updateMatrixWorld(true);g.getWorldQuaternion(gq);b.getWorldPosition(p1);c.getWorldPosition(p2);p2.sub(p1).normalize();want.set(...dir).normalize().applyQuaternion(gq);qq.setFromUnitVectors(p2,want);b.parent.getWorldQuaternion(pq);b.quaternion.premultiply(pq.clone().invert().multiply(qq).multiply(pq))};
 // recorded movements: name -> {d, tracks}
 const clips={};await Promise.all(anim.map(async a=>{const o=await new FBXLoader().loadAsync('anim/'+a+'.max.fbx'),c=o.animations[0];clips[a]={d:c.duration,q:c.tracks.filter(t=>/quaternion$/.test(t.name)&&BODY.test(t.name.split('.')[0])&&bones[t.name.split('.')[0]]).map(t=>[t.name.split('.')[0],t.createInterpolant()]),p:c.tracks.find(t=>t.name=='Bip01.position')?.createInterpolant()}}));
 const rp=bones.Bip01.position.clone(),tq=new T.Quaternion(),tp=new T.Vector3();
 // blend movements: [[name,seconds,weight],...]
 const play=list=>{reset();bones.Bip01.position.copy(rp);let W=0;for(const[n,t,w]of list){if(w<=0)continue;W+=w;const c=clips[n],k=w/W,tt=((t%c.d)+c.d)%c.d;for(const[b,i]of c.q){tq.fromArray(i.evaluate(tt)).normalize();bones[b].quaternion.slerp(tq,k)}if(c.p){tp.fromArray(c.p.evaluate(tt));if(/walk/.test(n))tp.z-=121.404*tt/c.d;bones.Bip01.position.lerp(tp,k)}}};
 return{g,bones,mesh,face,reset,turn,aim,clips,play,height:h*sc}}
