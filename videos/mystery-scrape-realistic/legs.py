import subprocess,sys,time,json
from playwright.sync_api import sync_playwright
s=subprocess.Popen([sys.executable,'-m','http.server','8151','--bind','127.0.0.1'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(.8)
try:
  with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();g.on('pageerror',lambda e:print(e));g.goto('http://127.0.0.1:8151/legs.html');g.wait_for_function('window.ok',timeout=40000);d=g.evaluate('window.out');json.dump(d,open('legs.json','w'));b.close()
finally:s.kill()
import numpy as np
for m in d:
  a=np.array(m['a']);print(m['name'],m['mats'],m['groups'],m['index'],m['morphs'],len(a),a.min(0),a.max(0))
