"""Closing scene (STEM page, then Follow / Like / Send), drawn frame by frame in Chromium.
still:  python closing.py still OUT.png SECOND [follow like send]
film:   python closing.py film OUT.mp4 SECONDS [follow like send]     (1080x1920, 30 fps, no sound)
follow, like, send = seconds at which the voice says each word (default 1.85 4.99 5.55). Needs playwright, ffmpeg."""
import sys,subprocess,threading,functools,http.server,os
from playwright.sync_api import sync_playwright
mode,out,sec=sys.argv[1],sys.argv[2],float(sys.argv[3]); T=(sys.argv[4:]+['1.85','4.99','5.55'][len(sys.argv)-4:])[:3]
root=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=root)); threading.Thread(target=srv.serve_forever,daemon=True).start()
exe=os.environ.get('CHROME') or ('/opt/pw-browsers/chromium' if os.path.exists('/opt/pw-browsers/chromium') else None)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=exe); g=b.new_page(viewport={'width':1080,'height':1920}); g.on('pageerror',lambda e:sys.exit(f'page error: {e}'))
    g.goto(f'http://127.0.0.1:{srv.server_port}/closing/closing.html?follow={T[0]}&like={T[1]}&send={T[2]}'); g.wait_for_function('window.ready',timeout=20000)
    if mode=='still': g.evaluate(f'set({sec})'); g.screenshot(path=out)
    else:
        w=subprocess.Popen(['ffmpeg','-y','-v','error','-f','image2pipe','-c:v','png','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','12','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv',out],stdin=subprocess.PIPE)
        for i in range(round(sec*30)): g.evaluate(f'set({i/30})'); w.stdin.write(g.screenshot())
        w.stdin.close(); sys.exit(w.wait())
