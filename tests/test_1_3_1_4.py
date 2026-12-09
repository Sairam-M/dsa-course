from playwright.sync_api import sync_playwright
import os; S=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'shots') + os.sep; os.makedirs(S, exist_ok=True)
U='file://' + os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'dist')) + '/index.html#/p/'
with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
  for w,lang in ((360,'Python'),(390,'Java')):
    pg=b.new_page(viewport={'width':w,'height':800})
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    ov=lambda t:print('  OVERFLOW',w,t) if pg.evaluate("document.documentElement.scrollWidth>innerWidth") else None
    bo=lambda t:pg.get_by_role('button',name=t,exact=True)
    pg.goto(U+'1.3');pg.wait_for_timeout(300);pg.locator('.langbar button',has_text=lang).click()
    gv=pg.locator('.board').filter(has_text='which variable grows').first
    for t in ['Two inputs','Values, not length','A condition','Fixed size']:
        gv.get_by_role('button',name=t,exact=True).click()
        btns=gv.locator('.tabs').nth(1).locator('button')
        for k in range(btns.count()): btns.nth(k).click()
        print(' ',t,'|',gv.locator('pre').inner_text().split('\n')[0][:40],'|',gv.locator('.coach').inner_text()[:70])
    if w==360: gv.screenshot(path=S+'gv.png')
    ov('1.3')
    pg.goto(U+'1.4');pg.wait_for_timeout(300)
    bd=pg.locator('.board').nth(1)
    for _ in range(9):
        n=bd.get_by_role('button',name='Next step')
        if n.is_enabled(): n.click()
    print(' window:',bd.locator('.coach').inner_text()[:230])
    if w==360: bd.screenshot(path=S+'win.png')
    ov('1.4 learn')
    bo('Challenge').click()
    L=pg.locator('.lcrow.pick')
    for name,key,ans in [('Remove duplicates',2,'O(n²)'),('Find in a loop',1,'O(n²)'),('Function in a loop',4,'O(n²)'),('Three passes',0,'O(n)'),('Two loops, one pass',0,'O(n)')]:
        bo(name).click()
        rows=L.all();idx=[i for i,r in enumerate(rows)]
        # map logical key to row: rows with None logical are braces; pick nth non-brace
        j=0;target=None
        for i,r in enumerate(rows):
            txt=r.inner_text().strip()
            if txt=='}': continue
            if j==key: target=i;break
            j+=1
        L.nth(target).click();bo(ans).click();bo('Check').click()
        print(' ',name,'|',pg.locator('.tests').inner_text().replace('\n',' '))
    print(' tabs',pg.locator('.steps').inner_text().replace('\n',' '))
    ov('1.4 chal');bo('Quiz').click();ov('1.4 quiz')
    print(' errors',errs)
