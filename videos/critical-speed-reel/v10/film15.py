"""film.py i0 i1 step : draws frames i0..i1 that are missing into N/"""
import sys,threading,functools,http.server,base64,time,os
from playwright.sync_api import sync_playwright
a,b,st=map(int,sys.argv[1:4]);D=sys.argv[4] if len(sys.argv)>4 else 'N'
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory='b15'));threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    B=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=B.new_page();g.on('console',lambda m:print('LOG',m.text[:600],flush=True) if m.type in('error','warning') else 0);g.on('pageerror',lambda e:print('ERR',e,flush=True));g.goto(f'http://127.0.0.1:{srv.server_port}/film.html?look=2');g.wait_for_function('window.ready',timeout=60000);t=time.time();n=0
    for i in range(a,b,st):
        f=f'{D}/{i:04d}.jpg'
        if os.path.exists(f):continue
        d=g.evaluate(f"(draw({i}/30),[document.getElementById('o').toDataURL('image/jpeg',.96),window.BASE])")
        with open(f+'.t','wb') as h:h.write(base64.b64decode(d[0].split(',')[1]))
        with open(f'{D}b/{i:04d}.jpg','wb') as h:h.write(base64.b64decode(d[1].split(',')[1]))
        os.rename(f+'.t',f);n+=1
    print(a,'done',n,round((time.time()-t)/max(n,1),2),'s/frame',flush=True)
