# version 21: the unbranded car (a/own.glb, made for this project) replaces the Saab. Reads the version 20 scene.
import sys
s=open('../film10/scene.js').read()
def r(a,b,n=1):
    global s;assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("const a=s.attributes[k],o=new Float32Array(a.count*n);for(","const a=s.attributes[k];if(!a){g.setAttribute(k,new T.BufferAttribute(new Float32Array(s.attributes.position.count*n),n));continue}const o=new Float32Array(a.count*n);for(")
r("const CARS={saab:{f:'4db0bcbc',","const CARS={own:{f:'own',")
r("no:/Logo|Number_Plane|Wheel_Brakes/,body:'M_Body'","no:/^caliper/,body:'paint'")
r("const k=m.material.name;c.mats[k]=m.material;","let k=m.material.name;if(c.f=='own'&&k=='lip')k='paint';c.mats[k]??=m.material;")
r("if(c.f=='4db0bcbc'){let q=m","if(c.f=='own'){let q=m");r(r"q.name.match(/^#Wheel_(Tire|Rim)_([FB])([LR])$/)",r"q.name.match(/^(wheel)_([FR])([LR])$/)")
r("if(c.f!='4db0bcbc')","if(c.f!='own')")
r("const im=c.mats[c.body].map.image,","const bc=c.mats[c.body].color;if(!c.mats[c.body].map){c.pl=.3*bc.r+.6*bc.g+.1*bc.b;continue}const im=c.mats[c.body].map.image,")
r("for(const o of new Set([c.parts,...c.wh]))","if(c.f=='own')for(const q of[-1,1])put(c.parts,'paint',(g=>{const n=g.toNonIndexed();return n})(new T.BoxGeometry(.075,.035,.17).rotateX(-q*.12).translate(2.075,.995,q*.85))); // painted mirror arms\n for(const o of new Set([c.parts,...c.wh]))")
r("CARM.push(m);if(/Lights/","if(kind=='own'&&k=='rear lamp'&&paint=='#8f1d18')m.color.setRGB(.07,.001,.001);CARM.push(m);if(/Lights/")
s=s.replace("if(kind=='saab')w.add(","if(0)w.add(").replace("kind=='saab'","kind=='own'").replace("car('saab'","car('own'")
open('scene.js','w').write(s)
