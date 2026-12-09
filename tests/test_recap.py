"""Segment recap S.r: flip, Knew it / Not yet, the end screen, home list. Run after python3 build.py."""
import os
from playwright.sync_api import sync_playwright
U = 'file://' + os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'dist')) + '/index.html#/'
os.makedirs('/tmp/shots', exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    for W in (360, 390):
        ctx_ = b.new_context(viewport={'width': W, 'height': 800}); pg = ctx_.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: m.type == 'error' and errs.append(m.text))
        over = lambda: pg.evaluate('document.documentElement.scrollWidth > window.innerWidth')
        pg.goto(U + 'p/S.r'); pg.wait_for_timeout(400)
        print(W, pg.locator('h2').inner_text(), '|', pg.locator('.fprog').inner_text())
        pg.locator('.fcard').click(); pg.wait_for_timeout(50); pg.screenshot(path=f'/tmp/shots/recap_{W}.png', full_page=True)
        print('  back:', pg.locator('.face.back .ftext').inner_text())
        for k in range(28):
            if k > 0: pg.locator('.fcard').click(); pg.wait_for_timeout(50)
            pg.get_by_role('button', name='✗ Not yet' if k in (3, 9) else '✓ Knew it', exact=True).click(); pg.wait_for_timeout(320)
        print('  again:', pg.locator('.fprog').inner_text())
        for k in range(2): pg.locator('.fcard').click(); pg.wait_for_timeout(50); pg.get_by_role('button', name='✓ Knew it', exact=True).click(); pg.wait_for_timeout(320)
        pg.get_by_role('button', name='↶ Undo last card').click(); pg.wait_for_timeout(100); print('  undo from end:', pg.locator('.fprog').inner_text())
        pg.locator('.fcard').click(); pg.wait_for_timeout(50); pg.get_by_role('button', name='✓ Knew it', exact=True).click(); pg.wait_for_timeout(320)
        print('  end:', pg.locator('.board').inner_text().replace('\n', ' | ')[:300]); pg.screenshot(path=f'/tmp/shots/recap_end_{W}.png', full_page=True)
        pg.goto(U + 'p/1.2'); pg.go_back(); pg.wait_for_timeout(300); print('  after leaving:', 'knew it the first time' in pg.locator('.board').inner_text())
        pg.get_by_role('button', name='Start over').click(); pg.wait_for_timeout(100); print('  start over:', pg.locator('.fprog').inner_text(), '| undo enabled', pg.get_by_role('button', name='↶ Undo last card').is_enabled(), '| overflow', over())
        pg.screenshot(path=f'/tmp/shots/recap_tools_{W}.png', full_page=True)
        pg.get_by_role('button', name='↶ Undo last card').click(); pg.wait_for_timeout(100); print('  undo start over:', 'knew it the first time' in pg.locator('.board').inner_text())
        pg.get_by_role('button', name='Start over').click(); pg.wait_for_timeout(100)
        pg.goto(U + 's/1'); pg.wait_for_timeout(300)
        print('  home row:', pg.locator('a.part', has_text='Segment recap').inner_text().replace('\n', ' '), '| overflow', over())
        print(' errors:', errs)
