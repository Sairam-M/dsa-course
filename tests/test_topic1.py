from playwright.sync_api import sync_playwright
import os; S=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'shots') + os.sep; os.makedirs(S, exist_ok=True)
U='file://' + os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'dist')) + '/index.html#/p/'
with sync_playwright() as p:
  b=p.chromium.launch()
  for w,lang in ((360,'Python'),(390,'C++')):
    pg=b.new_page(viewport={'width':w,'height':800});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    ov=lambda t:print('  OVERFLOW',w,t) if pg.evaluate("document.documentElement.scrollWidth>innerWidth") else None
    bo=lambda t:pg.get_by_role('button',name=t,exact=True)
    pg.goto(U+'1.3');pg.wait_for_timeout(300);pg.locator('.langbar button',has_text=lang).click()
    gv=pg.locator('.board').nth(1)
    for t in ['Two inputs','Values, not length','A condition','Fixed size']:
        gv.get_by_role('button',name=t,exact=True).click();btns=gv.locator('.tabs').nth(1).locator('button')
        for k in range(btns.count()): btns.nth(k).click()
        print(' 1.3',t,'|',gv.locator('pre').inner_text().split('\n')[0][:36],'|',gv.locator('.coach').inner_text()[:60])
    ov('1.3 learn');bo('Quiz').click();ov('1.3 quiz');print(' 1.3 quiz qs:',pg.locator('.q, .qitem, .quiz > div').count())
    pg.goto(U+'1.4');pg.wait_for_timeout(300)
    bd=pg.locator('.board').nth(1)
    for _ in range(6):
        n=bd.get_by_role('button',name='Next step')
        if n.is_enabled(): n.click()
    print(' runs:',bd.locator('.coach').inner_text()[:170])
    if w==360: bd.screenshot(path=S+'runs.png')
    ov('1.4 learn');bo('Challenge').click()
    print(' spot tabs:',pg.locator('.board .tabs').first.inner_text().replace('\n',' | '))
    bo('Three passes').click();L=pg.locator('.lcrow.pick');L.nth(0).click();bo('O(n)').click();bo('Check').click();print(' three passes:',pg.locator('.tests').inner_text().replace('\n',' '))
    ov('1.4 chal');bo('Quiz').click();ov('1.4 quiz')
    pg.goto(U+'1.6');pg.wait_for_timeout(300)
    print(' 1.6 boards:',pg.locator('.board').count(),'| caps:',[c.inner_text() for c in pg.locator('.board .cap').all()])
    for i in range(pg.locator('.board').count()):
        bd=pg.locator('.board').nth(i)
        for _ in range(9):
            n=bd.get_by_role('button',name='Next step')
            if n.count() and n.is_enabled(): n.click()
    if w==360: pg.screenshot(path=S+'a16b.png',full_page=True)
    ov('1.6 learn');bo('Quiz').click();ov('1.6 quiz')
    print(' errors',errs)
