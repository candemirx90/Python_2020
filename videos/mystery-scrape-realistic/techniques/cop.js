()=>{const{HM,S,T,CW,NX}=DBG;
// triangles of different materials lying on the same plane, facing the same way and overlapping
function chk(list){const P=new Map(),v=new T.Vector3(),pt=i=>v.clone();let nt=0;
 list.forEach(([g,m,mw],mi)=>{const p=g.attributes.position,ix=g.index,n=(ix?ix.count:p.count);const V=i=>new T.Vector3().fromBufferAttribute(p,ix?ix.getX(i):i).applyMatrix4(mw);
  for(let i=0;i<n;i+=3){const a=V(i),b=V(i+1),c=V(i+2),N=b.clone().sub(a).cross(c.clone().sub(a)),A=N.length()/2;if(A<2e-4)continue;N.divideScalar(2*A);nt++;const d=N.dot(a);
   const e=[a,b,c,mi,A];for(const dd of[Math.round(d/8e-4)]){const k=[Math.round(N.x*200),Math.round(N.y*200),Math.round(N.z*200),dd].join();(P.get(k)||P.set(k,[]).get(k)).push([...e,N,d])}}});
 const ins=(p,t)=>{const[a,b,c,,,N]=t;for(const[u,w]of[[a,b],[b,c],[c,a]])if(w.clone().sub(u).cross(p.clone().sub(u)).dot(N)<-1e-9)return false;return true};
 const out={};
 for(const L of P.values()){if(L.length>4000||new Set(L.map(t=>t[3])).size<2)continue;const seen=new Set();
  for(const t of L){let hit=0,o=null;const[a,b,c]=t;const K=7;let tot=0,at=null;for(let i=0;i<K;i++)for(let j=0;j<K-i;j++){const u=(i+.33)/K,w=(j+.33)/K,p=a.clone().multiplyScalar(1-u-w).addScaledVector(b,u).addScaledVector(c,w);tot++;for(const q of L)if(q[3]<t[3]&&ins(p,q)){hit++;o=q;at=p;break}}
   if(hit){const k=list[t[3]][1]+' / '+list[o[3]][1]+' n='+[t[5].x,t[5].y,t[5].z].map(x=>x.toFixed(1)).join();const r=out[k]??={n:0,area:0,ex:[]};r.n++;r.area+=t[4]*hit/tot;if(r.ex.length<3)r.ex.push([at.x,at.y,at.z].map(x=>+x.toFixed(3)).join())}}}
 return Object.entries(out).map(([k,r])=>`${k}  x${r.n} area ${r.area.toFixed(3)}  ${r.ex.join(' | ')}`)}
const id=new T.Matrix4(),nm=new Map();for(const k in window.MATS||{})nm.set(MATS[k],k);let R=[];
for(const k in HM)R.push('== '+k+(HM[k].q?'':''),...chk(HM[k].L.map(([g,m],i)=>[g,(m.name||nm.get(m)||('#'+i+(m.color?m.color.getHexString():''))),id])));return R}
