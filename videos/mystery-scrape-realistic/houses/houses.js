// ---------- houses: every one is built here from boxes and outlines; the surfaces are CC0 photographs (see tex/records.json)
const HM={},HSTYLE=new URLSearchParams(location.search).get('hs')||window.HS_||'1';
const WIN_T=(()=>{ // what is seen through the panes: dark rooms, curtains, blinds, a plant. Drawn here
 const c=document.createElement('canvas');c.width=2048;c.height=1024;const x=c.getContext('2d');let s=77;const r=()=>(s=(s*16807)%2147483647)/2147483647;
 for(let i=0;i<8;i++){const X=i%4*512,Y=(i>>2)*512;x.save();x.beginPath();x.rect(X,Y,512,512);x.clip();x.translate(X,Y);
  const g=x.createLinearGradient(0,0,0,512);g.addColorStop(0,'#0c0e11');g.addColorStop(.6,'#1b1a19');g.addColorStop(1,'#262019');x.fillStyle=g;x.fillRect(0,0,512,512);
  x.fillStyle='rgba(120,96,66,.20)';x.fillRect(300,150,120,190);x.fillStyle='rgba(150,130,100,.16)';x.fillRect(90,210,130,90);x.fillStyle='rgba(8,8,8,.6)';x.fillRect(60,380,390,132);
  const cur=(x0,x1,col,a,pin)=>{const n=Math.abs(x1-x0)/13|0;for(let k=0;k<n;k++){const u=k/n,w=(x1-x0)/n,l=.55+.45*Math.sin(k*1.9+r()*.9);x.globalAlpha=a;x.fillStyle=`rgb(${col.map(v=>v*l|0)})`;x.beginPath();x.moveTo(x0+u*(x1-x0),0);x.lineTo(x0+u*(x1-x0)+w*1.15,0);if(pin){const q=x0+(u*.45)*(x1-x0);x.quadraticCurveTo(x0+(u+.05)*(x1-x0),260,q+w*.6,340);x.lineTo(q,340);x.quadraticCurveTo(x0+u*(x1-x0),260,x0+u*(x1-x0),0);x.fill();x.beginPath();x.rect(q,335,w*.8,180)}else x.rect(x0+u*(x1-x0),0,w*1.15,512);x.fill()}x.globalAlpha=1};
  if(i==0){cur(0,120,[214,206,190],.95);cur(512,392,[214,206,190],.95)}
  if(i==1){cur(0,230,[222,218,208],.95,1);cur(512,282,[222,218,208],.95,1)}
  if(i==2)cur(0,512,[205,203,196],.62);
  if(i==3){x.fillStyle='#cfc6b2';x.fillRect(0,0,512,215);x.fillStyle='rgba(0,0,0,.25)';x.fillRect(0,207,512,8);cur(0,60,[140,120,96],.9);cur(512,452,[140,120,96],.9)}
  if(i==4){cur(0,95,[112,58,48],.95);cur(512,417,[112,58,48],.95);x.fillStyle='rgba(255,196,110,.5)';x.beginPath();x.moveTo(330,250);x.lineTo(390,250);x.lineTo(410,320);x.lineTo(310,320);x.fill()}
  if(i==5){for(let k=0;k<26;k++){x.fillStyle=k%2?'#b9b7ae':'#8f8d86';x.fillRect(0,k*11,512,9)}}
  if(i==6){cur(0,80,[190,190,186],.9);cur(512,432,[190,190,186],.9);x.fillStyle='#8a4b32';x.fillRect(214,430,84,82);for(let k=0;k<60;k++){x.fillStyle=['#2f4a26','#3f6132','#24391f'][k%3];x.beginPath();x.ellipse(256+(r()-.5)*170,370+(r()-.5)*150,26,9,r()*3,0,7);x.fill()}}
  if(i==7){ // the shop: lit shelves with loaves
   const g=x.createLinearGradient(0,0,0,512);g.addColorStop(0,'#7a5a34');g.addColorStop(1,'#3a2716');x.fillStyle=g;x.fillRect(0,0,512,512);for(let k=0;k<4;k++){const y=120+k*118;x.fillStyle='#2b1a0e';x.fillRect(0,y,512,12);x.fillStyle='rgba(255,214,140,.22)';x.fillRect(0,y-96,512,20);for(let j=0;j<11;j++){const X=24+j*47+r()*8,h=16+r()*13;const q=x.createRadialGradient(X-5,y-h-6,2,X,y-h,30);q.addColorStop(0,'#eab873');q.addColorStop(.6,'#b8742f');q.addColorStop(1,'#6d3d17');x.fillStyle=q;x.beginPath();x.ellipse(X,y-h*.9,22,h,0,0,7);x.fill();x.strokeStyle='rgba(250,225,170,.55)';x.lineWidth=2;for(let m=-1;m<2;m++){x.beginPath();x.moveTo(X+m*11-4,y-h*1.4);x.lineTo(X+m*11+4,y-h*.7);x.stroke()}}}}
  x.restore()}
 const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return t})();
const hs_=async(n,o)=>surf(n,o);
const HMt={};const HT={ // name: file, metres across the picture, options
 ...window.HTEX};
for(const k in HT){const[f,s,o]=HT[k];HMt[k]={m:await surf(f,o),s}}
const flat=(k,c,rough,metal=0)=>HMt[k]={m:patch(new T.MeshStandardMaterial({color:c,roughness:rough,metalness:metal}),{macro:.04}),s:1};
flat('glass','#fff',.06);HMt.glass.m.map=WIN_T;HMt.glass.m.envMapIntensity=1.25;flat('iron','#17191b',.5,.4);flat('brass','#b08a3a',.3,.8);flat('zinc','#7d8488',.45,.6);flat('pot','#9a5a3c',.9);
class HB{constructor(){this.p={}}
 put(k,g,M,keep){g=g.index?g.toNonIndexed():g;const s=HMt[k].s,p=g.attributes.position;if(!keep){g.computeVertexNormals();const n=g.attributes.normal,u=new Float32Array(p.count*2);for(let i=0;i<p.count;i+=3){let a=0,b=0,c=0;for(let j=0;j<3;j++){a+=Math.abs(n.getX(i+j));b+=Math.abs(n.getY(i+j));c+=Math.abs(n.getZ(i+j))}for(let j=i;j<i+3;j++){const x=p.getX(j),y=p.getY(j),z=p.getZ(j);u[j*2]=(b>a&&b>=c?x:a>c?z:x)/s+this.ox;u[j*2+1]=(b>a&&b>=c?-z:y)/s}}g.setAttribute('uv',new T.BufferAttribute(u,2))}
  for(const q of Object.keys(g.attributes))if(!['position','normal','uv'].includes(q))g.deleteAttribute(q);if(M)g.applyMatrix4(M);(this.p[k]??=[]).push(g);return this}
 ox=0;
 box(k,x,y,z,w,h,d){return this.put(k,new T.BoxGeometry(w,h,d).translate(x,y,z))}
 cyl(k,x,y,z,r,h,ax='y',n=10){const g=new T.CylinderGeometry(r,r,h,n);if(ax=='x')g.rotateZ(Math.PI/2);if(ax=='z')g.rotateX(Math.PI/2);return this.put(k,g.translate(x,y,z))}
 end(w){return{w,L:Object.entries(this.p).map(([k,g])=>[mergeGeometries(g),HMt[k].m])}}}
const gate=(x0,x1,y0,y1,r)=>{const s=new T.Path();s.moveTo(x0,y0);s.lineTo(x1,y0);s.lineTo(x1,y1-r);if(r)s.quadraticCurveTo((x0+x1)/2,y1+r,x0,y1-r);else s.lineTo(x0,y1);s.lineTo(x0,y0);return s};
function house(k,o){const b=new HB(),w=o.w,X=w/2,TH=.32,D=8.5,Fh=o.fl,H=Fh.reduce((a,c)=>a+c,0);let sd=[...k].reduce((a,c)=>a*31+c.charCodeAt(0)|0,7);sd=Math.abs(sd)%2147483000+1;const r=()=>(sd=(sd*16807)%2147483647)/2147483647;b.ox=r();
 const W=o.wall,Tm=o.trim,Fr=o.frame||'white',S_=new T.Shape();S_.moveTo(-X,0);S_.lineTo(X,0);S_.lineTo(X,H);S_.lineTo(-X,H);const ops=[];
 const pane=(x,y,z,a,h,c)=>{const g=new T.PlaneGeometry(a,h),u=g.attributes.uv,f=r()<.5;for(let i=0;i<4;i++){const U=f?1-u.getX(i):u.getX(i);u.setXY(i,(c%4+.01+.98*U)/4,(1-(c>>2)+.01+.98*u.getY(i))/2)}g.translate(x,y,z);b.put('glass',g,null,1)};
 const win=(x,y,a,h,q={})=>{const z=-.15,x0=x-a/2,x1=x+a/2,rr=q.arch||0;S_.holes.push(gate(x0,x1,y,y+h,rr));
  pane(x,y+h/2,z-.035,a,h,q.c??[0,1,2,3,4,0,1,6,5,2][r()*10|0]);
  const f=.065;for(const s of[-1,1])b.box(Fr,x+s*(a/2-f/2),y+h/2,z,f,h,.08);b.box(Fr,x,y+f/2,z,a,f,.08).box(Fr,x,y+h-f/2-(rr?rr*.35:0),z,a,f+rr*.9,.08);
  if(q.sash){b.box(Fr,x,y+h*.52,z+.015,a,.06,.08);for(let i=1;i<(q.nx||2);i++)b.box(Fr,x0+a*i/(q.nx||2),y+h/2,z,.028,h,.05);for(const v of[.26,.77])b.box(Fr,x,y+h*v,z,a,.026,.045)}
  else{b.box(Fr,x,y+h*.36,z,.09,h*.72,.09).box(Fr,x,y+h*.72,z+.01,a,.085,.1);for(const s of[-1,1]){b.box(Fr,x+s*a/4,y+h*.36,z,a/2,.028,.05)}b.box(Fr,x,y+h*.86,z,.05,h*.28,.06)}
  b.box(Tm,x,y-.055,.03,a+.26,.11,.42);
  if(o.sur){const j=o.sur;for(const s of[-1,1]){if(o.quoin){let n=Math.round(h/.32),e=h/n;for(let i=0;i<n;i++)b.box(Tm,x+s*(a/2+(i%2?.16:.11)),y+(i+.5)*e,.0,i%2?.32:.22,e-.008,.06)}else b.box(Tm,x+s*(a/2+j/2),y+h/2,-.0,j,h,.07)}}
  if(rr){const g=new T.Shape(),t=.24;g.moveTo(x0-.02,y+h-rr);g.quadraticCurveTo(x,y+h+rr,x1+.02,y+h-rr);g.lineTo(x1+.1,y+h-rr+t);g.quadraticCurveTo(x,y+h+rr+t,x0-.1,y+h-rr+t);b.put(o.arc||Tm,new T.ExtrudeGeometry(g,{depth:.06,bevelEnabled:false,curveSegments:9}).translate(0,0,-.03))}
  else{b.box(Tm,x,y+h+.12,.005,a+(o.sur?o.sur*2:.3),.24,.08);if(o.hood)b.box(Tm,x,y+h+.285,.07,a+.5,.09,.2).box(Tm,x,y+h+.215,.045,a+.4,.06,.13)}
  if(rr||o.hood)b.box(Tm,x,y+h+(rr?rr*.12:0)+.12,.05,.17,.3,.09);
  if(q.shut)for(const s of[-1,1]){const cx=x+s*(a/2+a*.25+.05),sw=a*.5;b.box(q.shut,cx-s*0-sw/2+.03,y+h/2,.055,.06,h,.045).box(q.shut,cx+sw/2-.03,y+h/2,.055,.06,h,.045);for(const v of[0,.5,1])b.box(q.shut,cx,y+.035+(h-.07)*v,.055,sw,.07,.045);const n=Math.round(h/.075);for(let i=0;i<n;i++)b.put(q.shut,new T.BoxGeometry(sw-.1,.062,.012).rotateX(.6).translate(cx,y+(i+.5)*h/n,.05));for(const v of[.15,.85])b.box('iron',cx-s*sw*.3,y+h*v,.08,sw*.45,.03,.012)}
  if(q.rail){const n=Math.round(a/.11),yy=y+.02;for(let i=0;i<=n;i++)b.box('iron',x0+a*i/n,yy+.38,.12,.016,.72,.016);b.box('iron',x,yy+.75,.12,a+.1,.03,.035).box('iron',x,yy+.06,.12,a+.06,.022,.022);for(const s of[-1,1])b.box('iron',x+s*a/2,yy+.75,.05,.02,.02,.16)}
  if(q.box){b.box(q.box,x,y+.1,.13,a*.92,.18,.2);const cl=r()<.5?'bloomA':'bloomB';for(let i=0;i<34;i++){const g=new T.IcosahedronGeometry(.045+.05*r(),0);g.translate(x+(r()-.5)*a*.9,y+.2+.12*r(),.13+(r()-.5)*.2);b.put(i%3?'leaf':cl,g)}}};
 const door=(x,q)=>{const a=1.02,h=2.12,y=.17,z=-.2,tr=q.light??.46,A=h+tr;S_.holes.push(gate(x-a/2,x+a/2,0,y+A,q.arch||0));const P=q.p;b.box(P,x,y+h/2,z,a,h,.05);
  for(const s of[-1,1])for(const[u,v,e]of q.glz?[[.18,.36,0]]:[[.2,.5,0],[.62,.34,1],[1.02,.0,0]].slice(0,2).concat([[.88,.1,1]])){const y0=y+h*u*.98+.0,hh=h*(q.glz?.28:e?(u<.7?.22:.09):.36);const g=new T.ExtrudeGeometry(new T.Shape().moveTo(-.17,-hh/2).lineTo(.17,-hh/2).lineTo(.17,hh/2).lineTo(-.17,hh/2),{depth:.012,bevelEnabled:true,bevelSize:.02,bevelThickness:.014,bevelSegments:2});g.translate(x+s*.235,y0+(q.glz?0:hh*.18),z+.025);b.put(P,g)}
  if(q.glz){pane(x,y+h*.68,z+.03,.72,.98,2);for(const s of[-1,0,1])b.box(P,x+s*.36,y+h*.68,z+.04,s?.05:.025,1.0,.035);for(const s of[-1,-.33,.33,1])b.box(P,x,y+h*.68+s*.49,z+.04,.74,Math.abs(s)==1?.05:.022,.035)}
  b.box(P,x,y+h+.035,z+.02,a,.08,.1);pane(x,y+h+tr/2+.03,z-.01,a,tr,0);b.box(P,x,y+h+tr/2,z+.005,.03,tr,.04);
  for(const s of[-1,1])b.box(P,x+s*(a/2-.025),y+A/2,z+.02,.05,A,.1);b.put('brass',new T.SphereGeometry(.034,10,8).translate(x+.4,y+1.02,z+.085)).box('brass',x,y+1.13,z+.04,.22,.045,.012);
  b.box('step',x,.085,.12,a+.5,.17,.62);
  const s0=o.pil??.2;for(const s of[-1,1])b.box(Tm,x+s*(a/2+s0/2),y+A/2,.01,s0,A+.0,.1).box(Tm,x+s*(a/2+s0/2),.27,.03,s0+.06,.24,.13);b.box(Tm,x,y+A+.13,.02,a+2*s0+.06,.26,.13).box(Tm,x,y+A+.29,.09,a+2*s0+.26,.08,.28)};
 // ground floor
 const n=o.n,bay=w/n,cx=i=>-X+bay*(i+.5);
 if(o.shop){const y1=2.45,a=w-1.1;S_.holes.push(gate(-a/2,a/2,0,y1,0));const P=o.shop,z=-.08;b.box(P,0,.3,z-.03,a,.6,.1);
  const g=1.25;for(const s of[-1,1]){const c=s*(a/4+g/4),ww=a/2-g/2;pane(c,.6+(y1-.6)/2,z-.05,ww,y1-.6,7);for(let i=0;i<=3;i++)b.box(P,s*(g/2)+s*ww*i/3,.6+(y1-.6)/2,z,i%3?.05:.1,y1-.6,.1);b.box(P,c,1.98,z,ww,.05,.08).box(P,c,.63,z+.04,ww,.07,.16);for(let i=0;i<3;i++){const e=new T.ExtrudeGeometry(new T.Shape().moveTo(-ww/6+.12,-.17).lineTo(ww/6-.12,-.17).lineTo(ww/6-.12,.17).lineTo(-ww/6+.12,.17),{depth:.01,bevelEnabled:true,bevelSize:.02,bevelThickness:.015,bevelSegments:2});b.put(P,e.translate(s*g/2+s*ww*(i+.5)/3,.32,z+.02))}}
  b.box(P,0,.32,z-.0,g-.12,.62,.07);pane(0,1.28,z+.02,g-.3,1.2,7);for(const s of[-1,1])b.box(P,s*(g/2-.1),1.15,z+.02,.12,2.1,.09);b.box(P,0,2.0,z+.02,g,.14,.09).box('brass',.42,1.1,z+.1,.03,.32,.03).box('step',0,.05,.12,g+.3,.1,.5);pane(0,2.26,z-.02,g,.34,7);
  for(const s of[-1,1])b.box(P,s*(a/2+.16),1.6,.05,.34,3.2,.16).box(P,s*(a/2+.16),.2,.07,.4,.4,.2).box(P,s*(a/2+.16),3.12,.12,.4,.24,.32);b.box(P,0,2.86,.08,a+.1,.82,.16).box(P,0,3.32,.16,a+.8,.1,.42).box(P,0,3.24,.12,a+.7,.07,.3).box('zinc',0,3.38,.15,a+.8,.02,.42)}
 else for(let i=0;i<n;i++){if(i==o.door)door(cx(i),{p:o.dp,arch:o.arch&&0,glz:o.glz});else win(cx(i),.95,o.gw||o.ww,Fh[0]-1.42-(o.arch?.1:0),{sash:o.sash,nx:o.nx,arch:o.arch,shut:o.gshut&&o.shut,box:o.boxes&&r()<.5?'dark':0})}
 // upper floors
 let y=Fh[0];for(let f=1;f<Fh.length;f++){const h=Math.min(Fh[f]-1.05,f==1?1.85:1.6)*(o.hk||1);for(let i=0;i<n;i++)win(cx(i),y+(o.rail&&f==1?.42:.58),o.ww,h,{sash:o.sash,nx:o.nx,arch:o.arch,shut:o.shut,rail:o.rail&&f==1,box:o.boxes&&!o.rail&&r()<.35?'dark':0});if(o.band&&!(o.shop&&f==1))b.box(Tm,0,y+.06,.02,w,.17,.12);y+=Fh[f]}
 b.put(W,new T.ExtrudeGeometry(S_,{depth:TH,bevelEnabled:false,curveSegments:9}).translate(0,0,-TH));
 // dark box behind the panes
 // plinth in two or more pieces, left and right of the door
 if(!o.shop){const c=cx(o.door),q=.51+(o.pil??.2);for(const[a,e]of[[-X,c-q],[c+q,X]])if(e-a>.05)b.box(o.base||Tm,(a+e)/2,.28,.02,e-a,.56,.1).box(o.base||Tm,(a+e)/2,.575,.01,e-a,.05,.07)}
 if(o.corner){let N=Math.round(H/.34),e=H/N;for(const s of[-1,1])for(let i=0;i<N;i++){const q=i%2?.42:.28;b.box(Tm,s*(X-q/2),(i+.5)*e,-.01,q,e-.008,.06)}}
 // eaves
 const cz=.0;b.box(Tm,0,H-.16,.04,w,.32,.12).box(Tm,0,H+.04,.12,w,.09,.3).box(Tm,0,H+.12,.17,w,.08,.42);if(o.dent)for(let i=0,m=Math.round(w/.26);i<m;i++)b.box(Tm,-X+(i+.5)*w/m,H-.05,.12,.12,.1,.12);
 b.cyl('zinc',0,H+.17,.36,.065,w-.02,'x',10).cyl('zinc',X-.14,H/2+.05,.09,.045,H,'y',8);for(let i=1;i<4;i++)b.box('zinc',X-.14,H*i/4,.05,.13,.035,.1);
 // roof, gable walls, chimneys, dormers
 const rise=o.rise??3,z0=.38,zr=-D/2,ln=Math.hypot(z0-zr,rise),an=Math.atan2(rise,z0-zr);for(const s of[1,-1]){const g=new T.BoxGeometry(w+.02,.07,ln+.02);const M=new T.Matrix4().makeTranslation(0,H+.16+rise/2,(zr+(s>0?z0:-D-z0))/2).multiply(new T.Matrix4().makeRotationX(s*an));b.put(o.roof,g,M)}
 b.cyl('ridge',0,H+.2+rise,zr,.11,w,'x',8);
 for(const s of[-1,1]){const p=new T.Shape();p.moveTo(0,0);p.lineTo(D,0);p.lineTo(D,H+.1);p.lineTo(D/2,H+.1+rise);p.lineTo(0,H+.1);const g=new T.ExtrudeGeometry(p,{depth:.2,bevelEnabled:false});g.rotateY(Math.PI/2);g.translate(s>0?X-.2:-X,0,0);g.translate(0,0,0);b.put(o.side||W,g)}
 b.box(o.side||W,0,H/2,-D+.1,w-.4,H,.2);
 for(const s of o.chim||[1]){const c=s*(X-.5);b.box(o.cb||W,c,H+rise+.1,zr+.1,.62,2.1,1.1).box(Tm,c,H+rise+1.17,zr+.1,.76,.1,1.24);for(const e of[-.3,.1,.5])b.cyl('pot',c,H+rise+1.42,zr+e,.11,.42,'y',10)}
 for(const dx of o.dorm||[]){const zf=-.55,yb=H+.16+rise*(z0-zf)/(z0-zr)-.05,dw=1.15,dh=1.45;b.box('zinc',dx-dw/2,yb+dh/2-.1,zf-.9,.06,dh,1.8).box('zinc',dx+dw/2,yb+dh/2-.1,zf-.9,.06,dh,1.8);pane(dx,yb+dh/2,zf-.02,dw,dh-.1,r()*4|0);for(const s of[-1,1])b.box(Fr,dx+s*(dw/2-.06),yb+dh/2,zf+.02,.14,dh,.1);b.box(Fr,dx,yb+dh/2,zf+.01,.05,dh,.06).box(Fr,dx,yb+dh*.62,zf+.01,dw,.045,.06).box(Fr,dx,yb+dh-.04,zf+.03,dw+.1,.16,.12).box(Tm,dx,yb+.02,zf+.08,dw+.14,.09,.24);const gp=new T.Shape().moveTo(-dw/2-.12,0).lineTo(dw/2+.12,0).lineTo(0,.52);b.put(Fr,new T.ExtrudeGeometry(gp,{depth:.06,bevelEnabled:false}).translate(dx,yb+dh+.03,zf));for(const s of[-1,1]){const L=Math.hypot(dw/2+.2,.6),g=new T.BoxGeometry(L,.05,2.6);b.put(o.roof,g,new T.Matrix4().makeTranslation(dx+s*(dw/4+.08),yb+dh+.32,zf-1.15).multiply(new T.Matrix4().makeRotationZ(-s*Math.atan2(.56,dw/2+.12))))}}
 HM[k]=b.end(w)}
