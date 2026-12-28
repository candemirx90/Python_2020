import sys,subprocess,time,base64
from playwright.sync_api import sync_playwright
n,js=sys.argv[1],sys.argv[2];P=8400+int(sys.argv[3])
s=subprocess.Popen([sys.executable,'-m','http.server',str(P),'--bind','127.0.0.1'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(.5)
try:
  with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page();g.on('pageerror',lambda e:print('PE',e));g.on('console',lambda m:print(m.text[:500]) if m.type=='error' else 0)
    g.goto(f'http://127.0.0.1:{P}/fx.html');g.wait_for_function('window.ready',timeout=15000);z=time.time();open(n+'.png','wb').write(base64.b64decode(g.evaluate(js).split(',')[1]));print(n,round(time.time()-z,1))
finally:s.kill()
