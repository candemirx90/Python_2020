import sys,base64,time,json,subprocess
from playwright.sync_api import sync_playwright
def open_(p,ss=1,port=8123):
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files'])
    g=b.new_page();g.on('console',lambda m:print('>',m.text[:600]) if 'GPU stall' not in m.text else None);g.on('pageerror',lambda e:print('PE',str(e)[:600]))
    g.goto(f'http://127.0.0.1:{port}/index.html?ss={ss}');g.wait_for_function('window.ready',timeout=60000);return b,g
if __name__=='__main__':
    srv=subprocess.Popen([sys.executable,'-m','http.server','8123','--bind','127.0.0.1'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(.7)
    try:
        with sync_playwright() as p:
            b,g=open_(p);e=json.load(open('ev.json'))['ev']
            T=[eval(a,{},e) for a in sys.argv[1:]]
            for i,t in enumerate(T):
                s=time.time();d=g.evaluate(f'frame({t})');open(f'p{i:02d}.jpg','wb').write(base64.b64decode(d.split(',')[1]));print(i,round(t,2),round(time.time()-s,2),'s')
            b.close()
    finally:srv.kill()
    n=len(T);subprocess.run(f'ffmpeg -y -loglevel error -i p%02d.jpg -vf scale=400:-1,tile={min(5,n)}x{(n+4)//5} -frames:v 1 sheet.jpg'.split())
