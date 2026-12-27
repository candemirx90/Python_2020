import subprocess,sys,time
import shoot
from playwright.sync_api import sync_playwright
s=subprocess.Popen([sys.executable,'-m','http.server','8141','--bind','127.0.0.1'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(.8)
try:
  with sync_playwright() as p:
    b,g=shoot.open_(p,1,8141);R=g.evaluate("(()=>{const o=[];for(let i=0;i<2457;i+=2)o.push([i/30,feet(i/30)]);return o})()");b.close()
finally:s.kill()
# pavement: west strip x -3.3..-1.87 , north strip z -9.4..-7.77 ; kerb outer edge at -1.69 / -7.6
on=lambda x,z,m=0:(-3.3<=x<=-1.69-m) or (-9.4<=z<=-7.6-m and x>-3.3)
bad=[(round(t,2),[round(c,2) for c in q]) for t,F in R if F for q in F[:4]+F[5:] if not on(q[0],q[2])]
low=min(q[1] for t,F in R if F for q in F[2:4]);print('checked',sum(1 for t,F in R if F),'moments; off the pavement:',len(bad),bad[:6]);print('lowest toe height',round(low,3))
# foot slide while the foot is planted
sl=[]
for (t,A),(u,B) in zip(R,R[1:]):
    if A and B and (5.4<t<9 or 20.2<t<22.5):
        d=[((A[k][0]-B[k][0])**2+(A[k][2]-B[k][2])**2)**.5*15 for k in(2,3)];sl.append(min(d))
import statistics as S;print('planted foot speed m/s: median',round(S.median(sl),3),'max',round(max(sl),3))
