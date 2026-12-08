"""Every recap card at 360 and 390: no face or text wider than its card. Run after python3 build.py."""
from playwright.sync_api import sync_playwright
import json
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    for W in (360,390):
        pg=b.new_page(viewport={'width':W,'height':760});bad=[]
        for k in range(16):
            pg.goto('file://' + __import__('os').path.abspath('dist') + '/index.html#/p/S.r');pg.evaluate("k=>localStorage.setItem('dsa-flash-m1s1',JSON.stringify({q:[...Array(16).keys()],back:[],miss:[],knew:0,pos:k}))",k);pg.reload();pg.wait_for_timeout(150)
            r=pg.evaluate("[...document.querySelectorAll('.face, .ftext>div')].some(f=>f.scrollWidth>f.clientWidth+1) || document.documentElement.scrollWidth>innerWidth")
            if r: bad.append(k+1)
        print(W,'overflowing cards:',bad)
