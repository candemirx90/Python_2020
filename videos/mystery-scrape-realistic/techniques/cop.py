import sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page();g.on('pageerror',lambda e:print('PE',e))
    g.goto('http://127.0.0.1:8124/index.html?ss=1');g.wait_for_function('window.ready',timeout=60000)
    for l in g.evaluate(open(sys.argv[1]).read()):print(l)
