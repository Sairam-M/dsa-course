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
            if pg.locator('.fnext.gated').count(): pg.locator('.fskip').click()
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

# round 2: soft lock on the slider screen, quiz one card at a time
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    for W, scheme in ((360, 'dark'), (390, 'light')):
        ctx = b.new_context(viewport={'width': W, 'height': 780}, color_scheme=scheme, device_scale_factor=2); pg = ctx.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto(U + '/preview/index.html#/p/1.1'); pg.wait_for_timeout(400)
        pg.locator('.fgo').click(); pg.wait_for_timeout(350)
        print(f'== {W} {scheme} slider screen: Continue disabled', pg.locator('.fgo').is_disabled(), '| gate:', pg.locator('.fwhy').inner_text())
        pg.screenshot(path=f'/tmp/shots/flow/gate_{W}_{scheme}.png')
        pg.locator('.slider').fill('3'); pg.wait_for_timeout(200)
        print(' after tie: disabled', pg.locator('.fgo').is_disabled(), '|', pg.locator('.coach').inner_text()[:60])
        pg.locator('.fgo').click(); pg.wait_for_timeout(300); pg.locator('.fnext .btn').first.click(); pg.wait_for_timeout(300)
        print(' back on slider screen, still unlocked:', not pg.locator('.fgo').is_disabled())
        pg.get_by_role('tab', name='Quiz').click(); pg.wait_for_timeout(300)
        print(' quiz:', pg.locator('.fprog .small').inner_text(), '| Continue disabled', pg.locator('.fgo').is_disabled())
        pg.screenshot(path=f'/tmp/shots/flow/quiz_{W}_{scheme}_1.png')
        pg.locator('.opt').first.click(); pg.wait_for_timeout(200); pg.locator('.opt').nth(1).click(); pg.wait_for_timeout(200); pg.locator('.opt').nth(2).click()
        pg.locator('.opt').nth(3).click(); pg.locator('.opt').nth(4).click(); pg.locator('.q button.btn.pri').click(); pg.wait_for_timeout(200)
        print(' q1 answered:', pg.locator('.msg').inner_text()[:50], '| disabled', pg.locator('.fgo').is_disabled())
        pg.screenshot(path=f'/tmp/shots/flow/quiz_{W}_{scheme}_2.png')
        pg.locator('.fgo').click(); pg.wait_for_timeout(300); pg.locator('.fskip').click(); pg.locator('.fgo').click(); pg.wait_for_timeout(300)
        pg.locator('.opt', has_text='N²').first.click(); pg.wait_for_timeout(200); pg.locator('.fgo').click(); pg.wait_for_timeout(300)
        print(' end:', pg.locator('.fpane .card').first.inner_text().replace('\n', ' / '), '| button', pg.locator('.fgo').inner_text(), '| overflow', pg.evaluate('document.documentElement.scrollWidth > innerWidth'))
        pg.screenshot(path=f'/tmp/shots/flow/quiz_{W}_{scheme}_end.png')
        pg.locator('.fgo').click(); pg.wait_for_timeout(300); print(' went to', pg.url.split('#')[1], '| errors', errs)

# round 3: guided mystery challenge
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    for W, scheme in ((360, 'dark'), (390, 'light')):
        ctx = b.new_context(viewport={'width': W, 'height': 780}, color_scheme=scheme, device_scale_factor=2); pg = ctx.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto(U + '/preview/index.html#/p/1.1'); pg.wait_for_timeout(400)
        pg.get_by_role('tab', name='Challenge').click(); pg.wait_for_timeout(300)
        print(f'== {W} {scheme} challenge:', pg.locator('.fprog .small').inner_text(), '| locked', pg.locator('.fgo').is_disabled())
        pg.screenshot(path=f'/tmp/shots/flow/mys_{W}_{scheme}_0.png')
        pg.locator('.opt', has_text='They roughly double').click(); pg.wait_for_timeout(200); pg.locator('.fgo').click(); pg.wait_for_timeout(350)
        pg.screenshot(path=f'/tmp/shots/flow/mys_{W}_{scheme}_1.png')
        fam = ['log N', 'N', 'N log N', 'N²']
        for k in range(4):
            bt = lambda t: pg.locator('.mfams button', has_text=t).filter(has_text=t)
            print(f' m{k+1} chips disabled before doubling:', pg.locator('.mfams button').first.is_disabled(), '|', pg.locator('.fpane .small.muted').last.inner_text())
            for _ in range(2): pg.get_by_role('button', name='Double N').click()
            print('  ', pg.locator('.mgrew').inner_text())
            wrong = fam[(k + 1) % 4]
            pg.locator('.mfams button').filter(has_text=__import__('re').compile('^' + __import__('re').escape(wrong) + '$')).click(); print('   wrong:', pg.locator('.coach').inner_text()[:80], '| locked', pg.locator('.fgo').is_disabled())
            pg.locator('.mfams button').filter(has_text=__import__('re').compile('^' + __import__('re').escape(fam[k]) + '$')).click(); print('   right:', pg.locator('.coach').inner_text()[:70], '| locked', pg.locator('.fgo').is_disabled())
            if k == 0: pg.screenshot(path=f'/tmp/shots/flow/mys_{W}_{scheme}_2.png')
            pg.locator('.fgo').click(); pg.wait_for_timeout(350)
        print(' end:', pg.locator('.fpane .card').first.inner_text().replace('\n', ' '), '| tab ticked', pg.locator('.ftabs button.done').count(), '| overflow', pg.evaluate('document.documentElement.scrollWidth > innerWidth'))
        pg.screenshot(path=f'/tmp/shots/flow/mys_{W}_{scheme}_end.png'); print(' errors', errs)
