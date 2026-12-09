"""Optional quizzes (Sairam, 9 Dec): Learn + Challenge finish a part, the Quiz tab says it is optional,
the try link sits beside "Check yourself", 1.q and 2.q are tagged optional. Run after python3 build.py."""
import os, json
from playwright.sync_api import sync_playwright
U = 'file://' + os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'dist')) + '/index.html#/'
os.makedirs('/tmp/shots', exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    for W in (360, 390):
        ctx_ = b.new_context(viewport={'width': W, 'height': 800}); pg = ctx_.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: m.type == 'error' and errs.append(m.text))
        over = lambda: pg.evaluate('document.documentElement.scrollWidth > window.innerWidth')
        pg.goto(U + 'p/5.1'); pg.wait_for_timeout(300)
        pg.get_by_role('button', name='Code', exact=True).click(); pg.wait_for_timeout(200)
        row = pg.locator('.row', has=pg.get_by_role('button', name='Check yourself →'))
        print(W, 'code tab row:', row.inner_text().replace('\n', ' | '), '| overflow', over())
        pg.screenshot(path=f'/tmp/shots/optional_code_{W}.png', full_page=True)
        pg.get_by_role('button', name='Quiz', exact=True).click(); pg.wait_for_timeout(200)
        print('  quiz note:', pg.locator('p.small.muted').first.inner_text())
        pg.screenshot(path=f'/tmp/shots/optional_quiz_{W}.png')
        # 1.5 has no try part: no extra link
        pg.goto(U + 'p/1.5'); pg.wait_for_timeout(300)
        print('  1.5 try links:', pg.locator('a', has_text='Now try it yourself').count())
        # Learn + Challenge ticked, no quiz answers -> finished
        pg.evaluate("""()=>{const k='dsa-m1s1-v1';const m=JSON.parse(localStorage.getItem(k)||'{"q":{}}');
          m.q={};m.sd={'1.1:learn':1,'1.1:challenge':1,'1.2:learn':1};localStorage.setItem(k,JSON.stringify(m))}""")
        pg.goto(U + 's/1'); pg.reload(); pg.wait_for_timeout(300)
        dot = lambda pid: pg.locator(f'a.part[href="#/p/{pid}"] .dot').get_attribute('class')
        print('  dots 1.1/1.2/1.3:', dot('1.1'), '/', dot('1.2'), '/', dot('1.3'))
        print('  continue:', pg.locator('a.btn.pri').first.inner_text())
        print('  1.q row:', pg.locator('a.part[href="#/p/1.q"]').inner_text().replace('\n', ' '), '| S.q row:', pg.locator('a.part[href="#/p/S.q"]').inner_text().replace('\n', ' '))
        pg.screenshot(path=f'/tmp/shots/optional_home_{W}.png', full_page=True)
        print(' errors:', errs, '| overflow', over()); ctx_.close()
    b.close()
