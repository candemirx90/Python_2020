# redraw a run of pictures into pb/: redo.py first last(not included)
import render as R,shoot,cv2,base64,sys,numpy as np
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b,g=shoot.open_(p,1);R.load_photos(g)
    for i in range(int(sys.argv[1]),int(sys.argv[2])):
        fr=cv2.imdecode(np.frombuffer(base64.b64decode(g.evaluate(f'frame({i/30})').split(',')[1]),np.uint8),1);cv2.imwrite(f'pb/{i}.png',R.deco(fr[:,:,::-1].copy(),i/30)[:,:,::-1])
    b.close()
