import subprocess,sys,time
import shoot
from playwright.sync_api import sync_playwright
s=subprocess.Popen([sys.executable,'-m','http.server','8141','--bind','127.0.0.1'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(.8)
try:
  with sync_playwright() as p:
    b,g=shoot.open_(p,1,8141);R=g.evaluate("(()=>{const o=[];for(let i=0;i<2457;i+=2)o.push([i/30,feet(i/30)]);return o})()");b.close()
finally:s.kill()
# pavement: right-hand strip x 2.19..4.01, south of the wall step
on=lambda x,z,m=0:2.19+m<=x<=4.01-m and 1.54<=z<=31
bad=[(round(t,2),[round(c,2) for c in q]) for t,F in R if F for q in F[:4]+F[5:] if not on(q[0],q[2])]
low=min(q[1] for t,F in R if F for q in F[2:4]);print('checked',sum(1 for t,F in R if F),'moments; off the pavement:',len(bad),bad[:6]);print('lowest toe height',round(low,3))
# foot slide while the foot is planted
sl=[]
for (t,A),(u,B) in zip(R,R[1:]):
    if A and B and (5.4<t<9 or 20.2<t<22.5):
        d=[((A[k][0]-B[k][0])**2+(A[k][2]-B[k][2])**2)**.5*15 for k in(2,3)];sl.append(min(d))
import statistics as S;print('planted foot speed m/s: median',round(S.median(sl),3),'max',round(max(sl),3))
