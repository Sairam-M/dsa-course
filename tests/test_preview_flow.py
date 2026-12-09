"""Preview of the one-card-at-a-time 1.1 (docs/preview/). Walks every Learn card at 360 and 390px, light and dark. Screenshots in /tmp/shots/flow."""
import os
from playwright.sync_api import sync_playwright
U = 'file://' + os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'docs')) 
os.makedirs('/tmp/shots/flow', exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(**({'executable_path': '/opt/pw-browsers/chromium'} if os.path.exists('/opt/pw-browsers/chromium') else {}))
    for W, scheme in ((360, 'dark'), (390, 'light')):
        ctx = b.new_context(viewport={'width': W, 'height': 780}, color_scheme=scheme, device_scale_factor=2)
        pg = ctx.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: m.type == 'error' and errs.append(m.text))
        over = lambda: pg.evaluate('document.documentElement.scrollWidth > window.innerWidth')
        # old page for comparison
        pg.goto(U + '/index.html#/p/1.1'); pg.wait_for_timeout(500); pg.screenshot(path=f'/tmp/shots/flow/old_{W}_{scheme}.png')
        pg.goto(U + '/preview/index.html#/p/1.1'); pg.wait_for_timeout(500)
        n = int(pg.locator('.fprog .small').inner_text().split(' of ')[1])
        print(f'== {W}px {scheme}: {n} cards, tabs', pg.locator('.ftabs').inner_text().replace('\n', ' | '), 'langbar', pg.locator('.langbar').count())
        for k in range(n):
            pg.wait_for_timeout(350)
            print(f' card {k+1}:', pg.locator('.fpane').inner_text()[:90].replace('\n', ' / '), '| overflow', over())
            pg.screenshot(path=f'/tmp/shots/flow/new_{W}_{scheme}_{k+1}.png')
            if k < n - 1: pg.locator('.fgo').click()
        print(' last button:', pg.locator('.fgo').inner_text(), '| learn ticked', pg.locator('.ftabs button.done').count())
        pg.locator('.fnext .btn').first.click(); pg.wait_for_timeout(350); print(' back ->', pg.locator('.fprog .small').inner_text())
        pg.locator('.ftitle + .icon').click(); print(' goal shown:', pg.locator('.fgoal').is_visible()); pg.screenshot(path=f'/tmp/shots/flow/goal_{W}_{scheme}.png')
        pg.reload(); pg.wait_for_timeout(400); print(' after reload at', pg.locator('.fprog .small').inner_text())
        pg.locator('.fgo').click(); pg.wait_for_timeout(300); pg.locator('.fgo').click(); pg.wait_for_timeout(400)
        print(' went to:', pg.locator('.ftabs button.on').inner_text(), '| mystery board', pg.locator('.board').count(), '| overflow', over())
        pg.screenshot(path=f'/tmp/shots/flow/chal_{W}_{scheme}.png')
        pg.goto(U + '/preview/index.html#/p/1.2'); pg.wait_for_timeout(300); print(' 1.2 old layout:', pg.locator('.steps').count() == 1, '| live key untouched', pg.evaluate("localStorage.getItem('dsa-m1s1-v1')"))
        print(' errors:', errs)
