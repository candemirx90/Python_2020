# redraw only the moments with the Polaroid blink and put them into the finished film
import render as R,shoot,cv2,base64,subprocess,sys,time,numpy as np
from playwright.sync_api import sync_playwright
srv=subprocess.Popen([sys.executable,'-m','http.server','8123','--bind','127.0.0.1'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(.8)
e=R.e
try:
    with sync_playwright() as p:
        b,g=shoot.open_(p,1);R.load_photos(g)
        for a in(e['snap']+.8,e['clue']+1.0):
            for i in range(int(a*30)-1,int((a+.3)*30)+2):
                fr=cv2.imdecode(np.frombuffer(base64.b64decode(g.evaluate(f'frame({i/30})').split(',')[1]),np.uint8),1);cv2.imwrite(f'pb/{i}.png',R.deco(fr[:,:,::-1].copy(),i/30)[:,:,::-1])
        b.close()
finally:srv.kill()
