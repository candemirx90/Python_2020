import sys,base64,threading,functools,http.server
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory='b4'));threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);g=b.new_page(viewport=dict(width=1080,height=1920));g.on('pageerror',lambda e:print('ERR',e));g.on('console',lambda m:print(m.text) if m.type=='error' else 0)
    g.goto(f'http://127.0.0.1:{srv.server_port}/film.html?look=2');g.wait_for_function('window.ready',timeout=60000)
    for a in sys.argv[1:]:
        n,js=a.split('=',1);u=g.evaluate('()=>{'+js+';return document.getElementById("o").toDataURL("image/jpeg",.93)}');open(f'E/{n}.jpg','wb').write(base64.b64decode(u.split(',')[1]))
