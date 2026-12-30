import sys,subprocess,time,cv2,numpy as np
from playwright.sync_api import sync_playwright
P=int(sys.argv[1]);out=sys.argv[2];F=[float(x) for x in sys.argv[3:]] if out=='test' else [i/30 for i in range(int(sys.argv[3]),int(sys.argv[4]))]
s=subprocess.Popen([sys.executable,'-m','http.server',str(P),'--bind','127.0.0.1'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(.5)
w=None if out=='test' else subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 30 -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -crf 10 -preset veryfast -threads 1 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv {out}'.split(),stdin=subprocess.PIPE);L=[]
try:
  with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium');g=b.new_page(viewport={'width':1080,'height':1920});g.on('pageerror',lambda e:print('PE',e));g.goto(f'http://127.0.0.1:{P}/outro4.html');g.wait_for_function('window.ready',timeout=15000)
    for t in F:
        g.evaluate(f'set({t})');a=cv2.imdecode(np.frombuffer(g.screenshot(),np.uint8),1);w.stdin.write(a.tobytes()) if w else L.append(cv2.resize(a,(432,768),interpolation=3))
  if w:w.stdin.close();print(out,'exit',w.wait())
  else:n=len(L)//2;cv2.imwrite('t4.jpg',np.vstack([np.hstack(L[:n]),np.hstack(L[n:])]))
finally:s.kill()
